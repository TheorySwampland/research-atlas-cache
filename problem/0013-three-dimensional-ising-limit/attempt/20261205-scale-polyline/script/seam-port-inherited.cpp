// Pilot of two physical seam scales on the same three-dimensional torus.
#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

#include <numeric>
#include <string>

namespace {

constexpr double critical = .221654626;
constexpr double child_seam = critical / 2;
constexpr double target = .275;
constexpr int burn = 512;
constexpr int reference_blocks = 16;
constexpr int calibration_steps = 7;
constexpr int calibration_draws = 1536;
constexpr int endpoint_draws = 4096;
constexpr int block_draws = 512;

std::uint64_t threshold(double probability) {
    return static_cast<std::uint64_t>(probability * 0x1p53);
}

int mirror(int v, int layers, int plane) {
    return (layers - 1 - v / plane) * plane + v % plane;
}

struct Domain {
    int side, layers, plane, n;
    // Each included edge is native or belongs to a selected physical seam.
    std::vector<Edge> edges;
    std::vector<double> coupling;

    Domain(int length, int depth, bool wrap_x, int split, double seam,
           const std::vector<unsigned char>& live)
        : side(length), layers(depth), plane(side * side), n(layers * plane) {
        const auto add = [&](int a, int b, double strength) {
            if (live[a] && live[b] && strength > 0) {
                edges.emplace_back(a, b);
                coupling.push_back(strength);
            }
        };
        for (int x = 0; x < layers; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int v = x * plane + y * side + z;
                    add(v, x * plane + (y + 1) % side * side + z, critical);
                    add(v, x * plane + y * side + (z + 1) % side, critical);
                    if (x + 1 < layers) add(v, v + plane, x + 1 == split ? seam : critical);
                    else if (wrap_x) add(v, v % plane, seam);
                }
            }
        }
    }
};

struct SourceWindow {
    int side, plane, half;
    std::array<std::vector<int>, 4> sites;

    explicit SourceWindow(int length) : side(length), plane(side * side), half(side / 2 * plane) {
        const auto band = [this](int i, int low, int high) {
            const int center = 4 * (2 * i + 1);
            return low * side <= center && center < high * side;
        };
        for (int v = 0; v < half; ++v) {
            const int x = v / plane, y = v / side % side, z = v % side;
            if (!band(x, 1, 3) || !band(z, 3, 5)) continue;
            const int label = band(y, 1, 3) ? 0 : (band(y, 5, 7) ? 1 : -1);
            if (label < 0) continue;
            sites[label].push_back(v);
            sites[label + 2].push_back(mirror(v, side, plane));
        }
        const auto mass = sites[0].size();
        for (const auto& window : sites) {
            if (mass == 0 || window.size() != mass) throw std::logic_error("unequal source windows");
        }
    }
};

class FK {
public:
    FK(const Domain& g, std::uint64_t seed)
        : graph(g), rng(seed), components(g.n), spin(g.n), color(g.n), cutoff(g.edges.size()) {
        for (std::size_t e = 0; e < cutoff.size(); ++e) {
            cutoff[e] = threshold(-std::expm1(-2 * graph.coupling[e]));
        }
        for (auto& s : spin) s = rng() >> 63;
    }

    void set_spin(const std::vector<signed char>& configuration) {
        for (int v = 0; v < graph.n; ++v) spin[v] = configuration[v] > 0;
    }

    void sweep() {
        components.reset();
        tree.clear();
        extra.clear();
        for (std::size_t e = 0; e < graph.edges.size(); ++e) {
            const auto [a, b] = graph.edges[e];
            if (spin[a] == spin[b] && (rng() >> 11) < cutoff[e]) {
                (components.join(a, b) ? tree : extra).push_back(static_cast<int>(e));
            }
        }
        for (int v = 0; v < graph.n; ++v) {
            if (components.is_root(v)) color[v] = rng() >> 63;
        }
        for (int v = 0; v < graph.n; ++v) spin[v] = color[components.root(v)];
    }

    void skip(int count) {
        for (int t = 0; t < count; ++t) sweep();
    }

    int root(int v) { return components.root(v); }

    std::vector<int> tree, extra;

private:
    const Domain& graph;
    Rng rng;
    Components components;
    std::vector<unsigned char> spin, color;
    std::vector<std::uint64_t> cutoff;
};

class Support {
public:
    explicit Support(const Domain& g)
        : components(g.n), graph(g), parity(g.n, g.edges), odd(g.edges.size()), even_open(g.edges.size()) {
        for (std::size_t e = 0; e < even_open.size(); ++e) {
            even_open[e] = threshold(std::tanh(graph.coupling[e] / 2));
        }
    }

    void draw(const FK& fk, int a, int b, Rng& rng) {
        parity.sample(fk.tree, fk.extra, a, b, rng);
        components.reset();
        positive.clear();
        std::fill(odd.begin(), odd.end(), 0);
        for (int e : parity.odd) {
            odd[e] = 1;
            add(e);
        }
        // Exact conditional current support given the spin-FK coupling.
        for (const auto* opened : {&fk.tree, &fk.extra}) {
            for (int e : *opened) {
                if (!odd[e] && (rng() >> 11) < even_open[e]) add(e);
            }
        }
        if (components.root(a) != components.root(b)) throw std::logic_error("source support disconnected");
    }

    Components components;
    std::vector<int> positive;

private:
    const Domain& graph;
    Parity parity;
    std::vector<unsigned char> odd;
    std::vector<std::uint64_t> even_open;

    void add(int e) {
        positive.push_back(e);
        const auto [a, b] = graph.edges[e];
        components.join(a, b);
    }
};

class ChildSampler {
public:
    explicit ChildSampler(const Domain& g)
        : graph(g), neighbors(g.n), update(g.n), low(g.n), high(g.n),
          folded(g.n / 2), ports(g.n / 2), selected(g.n / 2) {
        for (std::size_t e = 0; e < g.edges.size(); ++e) {
            const auto [a, b] = g.edges[e];
            neighbors[a].emplace_back(b, g.coupling[e]);
            neighbors[b].emplace_back(a, g.coupling[e]);
        }
        for (int v = 0; v < g.n; ++v) {
            const auto degree = neighbors[v].size();
            for (std::size_t mask = 0; mask < (1U << degree); ++mask) {
                double field = 0;
                for (std::size_t j = 0; j < degree; ++j) {
                    field += ((mask >> j) & 1U ? 1 : -1) * neighbors[v][j].second;
                }
                update[v][mask] = threshold(1 / (1 + std::exp(-2 * field)));
            }
        }
    }

    int child_mask(std::vector<unsigned char>& live, Rng& rng) {
        const int horizon = exact_spin(rng);
        FK chain(graph, rng());
        chain.set_spin(low);
        chain.sweep();
        Support support(graph);
        support.draw(chain, 0, 0, rng);

        // Fold the physical, positive, non-seam vacuum edges before tossing
        // whole-component coins. Deleting the seam's mirror self-loops is exact.
        folded.reset();
        for (int e : support.positive) {
            const auto [a, b] = graph.edges[e];
            folded.join(fold(a), fold(b));
        }
        std::fill(ports.begin(), ports.end(), 0);
        std::fill(selected.begin(), selected.end(), 0);
        const int first_port = graph.n / 2 - graph.plane;
        for (int v = first_port; v < graph.n / 2; ++v) ++ports[folded.root(v)];
        for (int v = 0; v < graph.n / 2; ++v) {
            if (ports[v]) selected[v] = uniform(rng) < std::tanh(child_seam * ports[v]);
        }
        for (int v = 0; v < graph.n; ++v) live[v] = !selected[folded.root(fold(v))];
        return horizon;
    }

private:
    const Domain& graph;
    std::vector<std::vector<std::pair<int, double>>> neighbors;
    std::vector<std::array<std::uint64_t, 64>> update;
    std::vector<signed char> low, high;
    Components folded;
    std::vector<int> ports;
    std::vector<unsigned char> selected;

    int fold(int v) const { return std::min(v, mirror(v, graph.layers, graph.plane)); }

    std::size_t local_signs(int v, const std::vector<signed char>& configuration) const {
        std::size_t mask = 0;
        for (std::size_t j = 0; j < neighbors[v].size(); ++j) {
            if (configuration[neighbors[v][j].first] > 0) mask |= 1U << j;
        }
        return mask;
    }

    int exact_spin(Rng& rng) {
        // A single future shared by both extremal states. Doubling prepends
        // new independent maps and replays the exact old suffix.
        std::vector<std::uint64_t> history;
        for (std::size_t horizon = 8;; horizon *= 2) {
            while (history.size() < horizon) history.push_back(rng());
            std::fill(low.begin(), low.end(), -1);
            std::fill(high.begin(), high.end(), 1);
            for (auto it = history.rbegin(); it != history.rend(); ++it) {
                Rng map(*it);
                for (int v = 0; v < graph.n; ++v) {
                    const auto quantile = map() >> 11;
                    low[v] = quantile < update[v][local_signs(v, low)] ? 1 : -1;
                    high[v] = quantile < update[v][local_signs(v, high)] ? 1 : -1;
                }
            }
            if (low == high) return static_cast<int>(horizon);
            if (horizon >= 65536) throw std::runtime_error("CFTP horizon cap exhausted");
        }
    }
};

using Mass = std::array<int, 4>;
constexpr std::array<std::pair<int, int>, 6> pair_labels{
    std::pair{0, 1}, std::pair{0, 2}, std::pair{0, 3}, std::pair{1, 2}, std::pair{1, 3}, std::pair{2, 3}};

struct Moments {
    std::array<double, 6> pair{};
    double same_cluster_four = 0;
    double square = 0;

    double cross() const { return (pair[2] + pair[3]) / 2; }
};

class WindowReader {
public:
    WindowReader(const SourceWindow& windows, const std::vector<unsigned char>& live)
        : sites(windows.sites), mass(live.size()) {
        for (auto& window : sites) {
            window.erase(std::remove_if(window.begin(), window.end(), [&](int v) { return !live[v]; }), window.end());
        }
        for (int label = 0; label < 2; ++label) {
            for (std::size_t i = 0; i < windows.sites[label].size(); ++i) {
                const int a = windows.sites[label][i], b = windows.sites[label + 2][i];
                if (live[a] && live[b]) mirrors[label].emplace_back(a, b);
            }
        }
    }

    Moments read(FK& chain) {
        for (int root : roots) mass[root] = Mass{};
        roots.clear();
        for (int label = 0; label < 4; ++label) {
            for (int v : sites[label]) {
                const int r = chain.root(v);
                if (mass[r] == Mass{}) roots.push_back(r);
                ++mass[r][label];
            }
        }
        Moments out;
        for (int root : roots) {
            const auto& m = mass[root];
            for (std::size_t k = 0; k < pair_labels.size(); ++k) {
                const auto [i, j] = pair_labels[k];
                out.pair[k] += m[i] * m[j];
            }
            const double total = std::accumulate(m.begin(), m.end(), 0);
            out.square += total * total;
            out.same_cluster_four += static_cast<double>(m[0]) * m[1] * m[2] * m[3];
        }
        return out;
    }

    Edge pick_pair(FK& chain, int label, int weight, Rng& rng) {
        int chosen = std::uniform_int_distribution<int>(0, weight - 1)(rng);
        for (int a : sites[label]) {
            const int r = chain.root(a);
            const int count = mass[r][label + 2];
            if (chosen >= count) {
                chosen -= count;
                continue;
            }
            for (int b : sites[label + 2]) {
                if (chain.root(b) == r && chosen-- == 0) return {a, b};
            }
        }
        throw std::logic_error("window source selection exhausted");
    }

    int mirror_candidates(FK& chain, int label, std::vector<Edge>& candidates) {
        candidates.clear();
        for (auto pair : mirrors[label]) {
            const auto [a, b] = pair;
            if (chain.root(a) == chain.root(b)) candidates.push_back(pair);
        }
        return static_cast<int>(candidates.size());
    }

private:
    std::array<std::vector<int>, 4> sites;
    std::array<std::vector<Edge>, 2> mirrors;
    std::vector<Mass> mass;
    std::vector<int> roots;
};

double fk_cumulant(const Moments& a, const Moments& b) {
    double ordinary = -a.same_cluster_four - b.same_cluster_four;
    double wick = 0;
    for (int p = 0; p < 3; ++p) {
        const int q = 5 - p;
        ordinary += (a.pair[p] * a.pair[q] + b.pair[p] * b.pair[q]) / 2;
        wick += (a.pair[p] * b.pair[q] + b.pair[p] * a.pair[q]) / 2;
    }
    return wick - ordinary;
}

struct Estimate {
    double b = 0, se = 0;
};

Estimate budget(const SourceWindow& w, const std::vector<unsigned char>& mask, double seam,
                double scale, int draws, std::uint64_t seed) {
    Domain torus(w.side, w.side, true, w.side / 2, seam, mask);
    FK chain(torus, seed);
    WindowReader reader(w, mask);
    chain.skip(burn);
    double sum = 0, square = 0;
    constexpr int chunks = 16;
    for (int k = 0; k < chunks; ++k) {
        double b = 0;
        for (int t = 0; t < draws / chunks; ++t) {
            chain.sweep();
            b += reader.read(chain).cross();
        }
        const double mean = b / (draws / chunks) / scale;
        sum += mean;
        square += mean * mean;
    }
    const double mean = sum / chunks;
    return {mean, std::sqrt(std::max(0., square / chunks - mean * mean) / (chunks - 1))};
}

struct Tuning {
    double seam, fitted_b, cap_b, cap_se;
    bool eligible;
};

Tuning tune(const SourceWindow& w, const std::vector<unsigned char>& mask, double scale, Rng& rng) {
    const auto cap = budget(w, mask, critical, scale, endpoint_draws, rng());
    if (cap.b < target) return {critical, cap.b, cap.b, cap.se, false};
    double left_s = 0, left_b = 0, right_s = critical, right_b = cap.b;
    for (int step = 0; step < calibration_steps; ++step) {
        // Interpolate but leave room to correct a noisy bracket.
        const double fraction = std::clamp((target - left_b) / (right_b - left_b), .25, .75);
        const double seam = left_s + fraction * (right_s - left_s);
        const auto b = budget(w, mask, seam, scale, calibration_draws, rng());
        if (b.b < target) {
            left_s = seam;
            left_b = b.b;
        } else {
            right_s = seam;
            right_b = b.b;
        }
        if (std::abs(b.b - target) < .004 && step >= 3) {
            return {seam, b.b, cap.b, cap.se, true};
        }
    }
    const double fraction = (target - left_b) / (right_b - left_b);
    return {left_s + fraction * (right_s - left_s), target, cap.b, cap.se, true};
}

struct SourceStats {
    double q_u = 0, q_v = 0, products = 0, square = 0, direct = 0, full = 0;
    int eligible = 0;
};

class SourceMeasure {
public:
    explicit SourceMeasure(const Domain& g)
        : graph(g), first(g), second(g), merged(g.n) {}

    void record(FK& a, FK& b, Edge u, Edge v, int q_u, int q_v, Rng& rng, SourceStats& s) {
        ++s.eligible;
        first.draw(a, u.first, u.second, rng);
        second.draw(b, v.first, v.second, rng);
        const double weight = static_cast<double>(q_u) * q_v;
        s.products += weight;
        s.square += weight * weight;
        const auto i = first.components.root(u.first), j = second.components.root(v.first);
        bool direct = false;
        for (int x = 0; x < graph.n; ++x) {
            if (first.components.root(x) == i && second.components.root(x) == j) {
                direct = true;
                break;
            }
        }
        merged = first.components;
        for (int e : second.positive) {
            const auto [x, y] = graph.edges[e];
            merged.join(x, y);
        }
        const bool full = merged.root(u.first) == merged.root(v.first);
        if (direct && !full) throw std::logic_error("direct hit without four-source union connectivity");
        s.direct += weight * direct;
        s.full += weight * full;
    }

private:
    const Domain& graph;
    Support first, second;
    Components merged;
};

void source_header(const std::string& prefix) {
    for (const auto* field : {"qu", "qv", "products", "square", "direct", "full", "eligible"}) {
        std::cout << '\t' << prefix << '_' << field;
    }
}

void source_row(const SourceStats& s) {
    std::cout << '\t' << s.q_u << '\t' << s.q_v << '\t' << s.products << '\t' << s.square
              << '\t' << s.direct << '\t' << s.full << '\t' << s.eligible;
}

void holdout(const SourceWindow& w, const std::vector<unsigned char>& mask, double scale, double variance,
             const Tuning& tune, std::uint64_t seed, int row, const char* arm, int blocks, int cftp,
             int removed, int lost_u, int lost_v) {
    Rng rng(seed);
    Domain torus(w.side, w.side, true, w.side / 2, tune.seam, mask);
    FK first(torus, rng()), second(torus, rng());
    Rng mirror_rng(rng());
    WindowReader reader(w, mask);
    SourceMeasure test(torus);
    std::vector<Edge> u_sites, v_sites;
    first.skip(burn);
    second.skip(burn);
    for (int block = 0; block < blocks; ++block) {
        double share = 0, cumulant = 0;
        SourceStats window_source, mirror_source;
        for (int t = 0; t < block_draws; ++t) {
            first.sweep();
            second.sweep();
            const auto a = reader.read(first);
            const int q_u = static_cast<int>(a.pair[1]);
            Edge u{};
            if (q_u) u = reader.pick_pair(first, 0, q_u, rng);
            const auto b = reader.read(second);
            const int q_v = static_cast<int>(b.pair[4]);
            share += (a.cross() + b.cross()) / 2;
            cumulant += fk_cumulant(a, b);
            window_source.q_u += q_u;
            window_source.q_v += q_v;
            if (q_u && q_v) test.record(first, second, u, reader.pick_pair(second, 1, q_v, rng),
                                        q_u, q_v, rng, window_source);

            const int m_u = reader.mirror_candidates(first, 0, u_sites);
            const int m_v = reader.mirror_candidates(second, 1, v_sites);
            mirror_source.q_u += m_u;
            mirror_source.q_v += m_v;
            if (m_u && m_v) {
                const auto mu = u_sites[std::uniform_int_distribution<int>(0, m_u - 1)(mirror_rng)];
                const auto mv = v_sites[std::uniform_int_distribution<int>(0, m_v - 1)(mirror_rng)];
                test.record(first, second, mu, mv, m_u, m_v, mirror_rng, mirror_source);
            }
        }
        std::cout << w.side << '\t' << row << '\t' << arm << '\t' << block << '\t' << block_draws
                  << '\t' << w.sites[0].size() << '\t' << scale << '\t' << variance
                  << '\t' << removed << '\t' << lost_u << '\t' << lost_v << '\t' << cftp
                  << '\t' << tune.eligible << '\t' << tune.seam << '\t' << tune.fitted_b
                  << '\t' << tune.cap_b << '\t' << tune.cap_se << '\t' << share << '\t' << cumulant;
        source_row(window_source);
        source_row(mirror_source);
        std::cout << '\n';
    }
}

std::pair<double, double> clean_unit(const SourceWindow& w, Rng& rng) {
    const std::vector<unsigned char> all_half(w.half, 1);
    Domain clean_child(w.side, w.side / 2, false, -1, critical, all_half);
    std::vector<unsigned char> one_half(2 * w.half);
    std::fill(one_half.begin(), one_half.begin() + w.half, 1);
    WindowReader reader(w, one_half);
    double clean_cross = 0, clean_variance = 0;
    for (int k = 0; k < reference_blocks; ++k) {
        FK sample(clean_child, rng());
        sample.skip(burn);
        double cross = 0, variance = 0;
        for (int t = 0; t < 2 * block_draws; ++t) {
            sample.sweep();
            const auto f = reader.read(sample);
            cross += f.pair[0];
            variance += f.square;
        }
        clean_cross += cross;
        clean_variance += variance;
        std::cerr << "reference\t" << w.side << '\t' << k << '\t' << cross << '\t' << variance << '\n';
    }
    const int reference_draws = 2 * block_draws * reference_blocks;
    return {clean_cross / reference_draws, clean_variance / reference_draws};
}

}  // namespace

int main(int argc, char** argv) {
    if (argc != 5) throw std::invalid_argument("expected side seed reports holdout_blocks");
    const int side = std::stoi(argv[1]), reports = std::stoi(argv[3]), blocks = std::stoi(argv[4]);
    if (side < 8 || side % 4 || reports < 1 || blocks < 1) throw std::invalid_argument("invalid run size");
    const auto seed = std::stoull(argv[2]);
    Rng ref_rng(seed), child_rng(ref_rng()), train_rng(ref_rng()), holdout_rng(ref_rng());
    const SourceWindow windows(side);
    const std::vector<unsigned char> full(2 * windows.half, 1), full_half(windows.half, 1);
    const Domain child(side, side / 2, false, side / 4, child_seam, full_half);
    ChildSampler child_sampler(child);
    const auto [scale, variance] = clean_unit(windows, ref_rng);
    const auto clean_tune = tune(windows, full, scale, train_rng);
    if (!clean_tune.eligible) throw std::runtime_error("pre-set target above estimated clean cap");
    const Tuning native{critical, clean_tune.cap_b, clean_tune.cap_b, clean_tune.cap_se, true};
    std::cerr << "clean tune\t" << side << '\t' << clean_tune.seam << '\t' << clean_tune.fitted_b
              << '\t' << clean_tune.cap_b << '\n';
    std::cout << std::setprecision(14)
              << "side\treport\tarm\tblock\tdraws\twindow_mass\tclean_cross\tclean_variance"
              << "\tremoved\tlost_u\tlost_v\tcftp\teligible\tseam\tfit_b\tcap_b\tcap_se"
              << "\tb_sum\tfk_cumulant_sum";
    source_header("window");
    source_header("mirror");
    std::cout << '\n';
    std::vector<unsigned char> half(windows.half), inherited(2 * windows.half);
    for (int row = 0; row < reports; ++row) {
        Rng child_report(child_rng());
        const int cftp = child_sampler.child_mask(half, child_report);
        for (int v = 0; v < 2 * windows.half; ++v) {
            inherited[v] = half[std::min(v, mirror(v, side, windows.plane))];
        }
        const int removed = static_cast<int>(std::count(half.begin(), half.end(), 0));
        const auto lost = [&](int label) {
            const auto& sites = windows.sites[label];
            return static_cast<int>(std::count_if(sites.begin(), sites.end(), [&](int v) { return !half[v]; }));
        };
        const auto inherited_tune = tune(windows, inherited, scale, train_rng);
        // A matched index and holdout budget per arm, with independent seeded
        // control chains. The child and its parameter are fixed before holdout.
        holdout(windows, full, scale, variance, native, holdout_rng(), row, "native", blocks, cftp, 0, 0, 0);
        holdout(windows, full, scale, variance, clean_tune, holdout_rng(), row, "parent", blocks, cftp, 0, 0, 0);
        holdout(windows, inherited, scale, variance, inherited_tune, holdout_rng(), row, "inherited",
                blocks, cftp, removed, lost(0), lost(1));
        std::cout.flush();
        std::cerr << "report\t" << side << '\t' << row << '\t' << cftp << '\t' << removed
                  << '\t' << inherited_tune.eligible << '\t' << inherited_tune.seam
                  << '\t' << inherited_tune.cap_b << '\n';
    }
}

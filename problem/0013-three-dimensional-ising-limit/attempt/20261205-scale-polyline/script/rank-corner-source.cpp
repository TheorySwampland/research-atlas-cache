// Reachable and old source mass under successive genuine corner quotients.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

namespace corner_source {

constexpr int count = 4, masks = 1 << count, fields = 67;
using Mass = std::array<double, 4>;
using Data = std::array<double, fields>;
using Corners = std::array<int, count>;

double permanent(const Mass& a, const Mass& b, const Mass& c, const Mass& d) {
    double x = 0;
    for (unsigned i = 0; i < 4; ++i) {
        if (a[i] == 0) continue;
        for (unsigned j = 0; j < 4; ++j) {
            if (i == j || b[j] == 0) continue;
            const unsigned rest = 15 ^ (1u << i) ^ (1u << j);
            const int k = std::countr_zero(rest);
            const int l = std::countr_zero(rest & (rest-1));
            x += a[i]*b[j]*(c[k]*d[l]+c[l]*d[k]);
        }
    }
    return x/24;
}

struct Clusters {
    std::vector<int> root;
    std::vector<Mass> mass;
};
using World = std::array<Clusters, 4>;

struct EdgeDraw {
    std::vector<int> fk;
    std::vector<int> floor;
};

class ColorSampler {
public:
    ColorSampler(const Geometry& g, const std::vector<Spin>& r, double dose = 1)
        : g(g), r(r), visited(g.volume), side(g.volume),
          queue{std::vector<int>(g.volume), std::vector<int>(g.volume)} {
        for (int c = 0; c < 4; ++c) {
            auto& law = lattice[c];
            for (int i = 0; i < g.volume; ++i) if (r[i][c]) law.active.push_back(i);
            for (int physical = 0; physical < static_cast<int>(g.edges.size()); ++physical) {
                const auto& e = g.edges[physical];
                const int strength = r[e.a][c]*r[e.b][c];
                if (!strength) continue;
                const double w = dose*std::expm1(2*beta*strength);
                law.edges.push_back({e.a, e.b, w/(2+w), w/(1+w), 4*physical+c});
            }
            build_incidence(law);
        }
    }

    World draw(std::mt19937_64& rng, bool read_mass = true) {
        ++draws;
        World out;
        for (int c = 0; c < 4; ++c) out[c] = one_color(c, rng, read_mass);
        return out;
    }

    EdgeDraw draw_edges(std::mt19937_64& rng) {
        ++draws;
        EdgeDraw out;
        for (const auto& law : lattice) {
            couple(law, rng);
            append_edges(law, out, true);
        }
        return out;
    }

    EdgeDraw draw_edges(const std::array<Word, 4>& seeds, bool keep_floor) {
        ++draws;
        EdgeDraw out;
        for (int c = 0; c < 4; ++c) {
            std::mt19937_64 rng(seeds[c]);
            couple(lattice[c], rng);
            append_edges(lattice[c], out, keep_floor);
        }
        return out;
    }

    std::vector<int> draw_wired(int color, const std::vector<int>& representative, std::mt19937_64& rng) {
        ++draws;
        EdgeDraw out;
        if (representative.empty()) {
            const auto& law = lattice[color];
            couple(law, rng);
            append_edges(law, out, false);
            return std::move(out.fk);
        }
        if (representative.size() != static_cast<std::size_t>(g.volume)) {
            throw std::logic_error("wire representative map has wrong size");
        }
        Law quotient;
        quotient.edges = lattice[color].edges;
        for (auto& edge : quotient.edges) {
            edge.a = representative[edge.a];
            edge.b = representative[edge.b];
        }
        build_incidence(quotient);
        couple(quotient, rng);
        append_edges(quotient, out, false);
        return std::move(out.fk);
    }

    int past = 0, draws = 0;

private:
    struct Bond { int a, b; double lo, hi; int physical; };
    struct Law {
        std::vector<int> active;
        std::vector<Bond> edges;
        std::vector<int> offset, incident;
    };
    const Geometry& g;
    const std::vector<Spin>& r;
    std::array<Law, 4> lattice;
    std::vector<double> history;
    std::vector<std::uint8_t> low, high;
    std::vector<unsigned> visited;
    std::vector<int> side;
    std::array<std::vector<int>, 2> queue;
    unsigned epoch = 0;

    void build_incidence(Law& law) const {
        law.offset.assign(g.volume+1, 0);
        for (const auto& edge : law.edges) {
            if (edge.a == edge.b) continue;
            ++law.offset[edge.a+1];
            ++law.offset[edge.b+1];
        }
        for (int i = 1; i <= g.volume; ++i) law.offset[i] += law.offset[i-1];
        law.incident.resize(law.offset.back());
        auto next = law.offset;
        for (int i = 0; i < static_cast<int>(law.edges.size()); ++i) {
            const auto& edge = law.edges[i];
            if (edge.a == edge.b) continue;
            law.incident[next[edge.a]++] = i;
            law.incident[next[edge.b]++] = i;
        }
    }

    void append_edges(const Law& law, EdgeDraw& out, bool keep_floor) const {
        for (int i = 0; i < static_cast<int>(law.edges.size()); ++i) {
            const auto& edge = law.edges[i];
            if (low[i]) out.fk.push_back(edge.physical);
            if (keep_floor && history[i] < edge.lo) {
                if (!low[i]) throw std::logic_error("independent floor escaped coupled FK graph");
                out.floor.push_back(edge.physical);
            }
        }
    }

    bool connects(const Law& law, const std::vector<std::uint8_t>& open, int except) {
        const auto& bond = law.edges[except];
        if (bond.a == bond.b) return true;
        ++epoch;
        visited[bond.a] = visited[bond.b] = epoch;
        side[bond.a] = 0;
        side[bond.b] = 1;
        queue[0][0] = bond.a;
        queue[1][0] = bond.b;
        int begin[2]{}, end[2]{1, 1};
        while (begin[0] < end[0] && begin[1] < end[1]) {
            const int t = (end[0]-begin[0] > end[1]-begin[1]);
            const int v = queue[t][begin[t]++];
            for (int i = law.offset[v]; i < law.offset[v+1]; ++i) {
                const int id = law.incident[i];
                if (id == except || !open[id]) continue;
                const auto& edge = law.edges[id];
                const int u = edge.a ^ edge.b ^ v;
                if (visited[u] == epoch) {
                    if (side[u] != t) return true;
                    continue;
                }
                visited[u] = epoch;
                side[u] = t;
                queue[t][end[t]++] = u;
            }
        }
        return false;
    }

    void sweep(const Law& law, int start) {
        for (int i = 0; i < static_cast<int>(law.edges.size()); ++i) {
            const auto& edge = law.edges[i];
            const double u = history[start+i];
            if (u < edge.lo) low[i] = high[i] = true;
            else if (u >= edge.hi) low[i] = high[i] = false;
            else {
                low[i] = connects(law, low, i);
                high[i] = low[i] || connects(law, high, i);
            }
        }
    }

    void couple(const Law& law, std::mt19937_64& rng) {
        const int edges = static_cast<int>(law.edges.size());
        history.clear();
        for (int horizon = 1; horizon <= 4096; horizon *= 2) {
            const auto prev = history.size();
            history.resize(static_cast<std::size_t>(horizon)*edges);
            for (std::size_t i = prev; i < history.size(); ++i) history[i] = uniform(rng);
            low.assign(edges, 0);
            high.assign(edges, 1);
            for (int t = horizon-1; t >= 0; --t) sweep(law, t*edges);
            if (low != high) continue;
            past = std::max(horizon, past);
            return;
        }
        throw std::logic_error("one-color bond heat-bath CFTP did not coalesce");
    }

    Clusters one_color(int c, std::mt19937_64& rng, bool read_mass) {
        const auto& law = lattice[c];
        couple(law, rng);
        Dsu dsu(g.volume);
        for (int i = 0; i < static_cast<int>(law.edges.size()); ++i) {
            const auto& e = law.edges[i];
            if (low[i]) dsu.join(e.a, e.b);
        }
        Clusters out{std::vector<int>(g.volume, -1), {}};
        for (const int i : law.active) out.root[i] = dsu.root(i);
        if (!read_mass) return out;
        out.mass.resize(g.volume);
        for (int w = 0; w < 4; ++w) {
            for (const auto& entry : g.windows[w]) {
                if (const int root = out.root[entry.site]; root >= 0) {
                    out.mass[root][w] += entry.weight*r[entry.site][c];
                }
            }
        }
        return out;
    }
};

struct Partition {
    std::array<unsigned, masks> parity{};
    std::array<int, masks> label{};
    std::array<Mass, count> mass{};
};

Partition partition(const Clusters& graph, const Corners& corners, int k, bool read_mass) {
    Partition out;
    std::array<unsigned, count> bit{};
    for (int j = 0; j < k; ++j) {
        const int root = graph.root[corners[j]];
        if (root < 0) throw std::logic_error("selected corner lacks a physical color");
        int rep = 0;
        while (rep < j && graph.root[corners[rep]] != root) ++rep;
        bit[j] = 1u << rep;
        if (read_mass) out.mass[rep] = graph.mass[root];
    }
    out.label.fill(-1);
    for (unsigned b = 1; b < (1u << k); ++b) {
        const unsigned w = out.parity[b & (b-1)] ^ bit[std::countr_zero(b)];
        out.parity[b] = w;
        if (std::has_single_bit(w)) out.label[b] = std::countr_zero(w);
    }
    return out;
}

struct Moment {
    double z = 0, source = 0, activation = 0, trigger = 0, old_trigger = 0;
};
using Moments = std::array<Moment, count+1>;

void read(const Partition& a, const Partition& b, const Partition& c, const Partition& d,
          int k, bool read_mass, Moments& out) {
    std::array<bool, 256> seen{};
    double x = 0, before_x = 0;
    int w = 1, before_w = 1;
    out[0].z += 1;
    for (unsigned j = 1; j < (1u << k); ++j) {
        w += (a.parity[j] | b.parity[j] | c.parity[j] | d.parity[j]) == 0;
        if (read_mass && a.label[j] >= 0 && b.label[j] >= 0 && c.label[j] >= 0 && d.label[j] >= 0) {
            const int key = a.label[j] + 4*b.label[j] + 16*c.label[j] + 64*d.label[j];
            if (!seen[key]) {
                seen[key] = true;
                x += permanent(a.mass[a.label[j]], b.mass[b.label[j]], c.mass[c.label[j]], d.mass[d.label[j]]);
            }
        }
        if (!std::has_single_bit(j+1)) continue;
        const int prefix = std::countr_zero(j+1);
        if (w != before_w && w != 2*before_w) throw std::logic_error("corner rank quotient exceeds one bit");
        const bool trigger = w != before_w;
        if (trigger && x != before_x) throw std::logic_error("zero corner signature changed source reachability");
        out[prefix].z += w;
        out[prefix].source += w*x;
        out[prefix].activation += w*(x-before_x);
        out[prefix].trigger += trigger*before_w;
        out[prefix].old_trigger += trigger*before_w*before_x;
        before_x = x;
        before_w = w;
    }
}

Moments product(const std::vector<World>& worlds, const Corners& corners, int k, bool read_mass) {
    std::array<std::vector<Partition>, 4> p;
    for (const auto& w : worlds) for (int c = 0; c < 4; ++c) {
        p[c].push_back(partition(w[c], corners, k, read_mass));
    }
    Moments out{};
    for (const auto& a : p[0]) for (const auto& b : p[1]) for (const auto& c : p[2]) for (const auto& d : p[3]) {
        read(a, b, c, d, k, read_mass, out);
    }
    const double n = std::pow(worlds.size(), 4);
    for (auto& m : out) {
        m.z /= n;
        m.source /= n;
        m.activation /= n;
        m.trigger /= n;
        m.old_trigger /= n;
    }
    return out;
}

int raw_weight(const World& w, const Corners& corners, int k) {
    const auto a = partition(w[0], corners, k, false), b = partition(w[1], corners, k, false);
    const auto c = partition(w[2], corners, k, false), d = partition(w[3], corners, k, false);
    Moments m{};
    read(a, b, c, d, k, false, m);
    return static_cast<int>(m[k].z);
}

std::vector<World> draws(ColorSampler& sampler, std::mt19937_64& rng, int n, bool read_mass) {
    std::vector<World> out;
    out.reserve(n);
    for (int i = 0; i < n; ++i) out.push_back(sampler.draw(rng, read_mass));
    return out;
}

struct Candidate {
    int site;
    double profile;
};

int block_width(const Geometry& g, int stage) { return stage == 0 ? 1 : std::min(1 << stage, g.side/2); }

bool separate(const Geometry& g, int site, const Corners& selected, int stage) {
    const int width = block_width(g, stage);
    for (int j = 0; j < stage; ++j) {
        if (tile(g, selected[j], width) == tile(g, site, width)) return false;
    }
    return true;
}

std::array<Corners, 2> choose(const Geometry& g, const std::vector<int>& corners, ColorSampler& sampler,
                              std::mt19937_64& calibration, int budget) {
    std::array<Corners, 2> out{};
    for (auto& path : out) path.fill(-1);
    if (budget == 0) return out;
    auto training = draws(sampler, calibration, 6, true);
    std::vector<Candidate> ranked;
    ranked.reserve(corners.size());
    for (const int site : corners) {
        std::array<Mass, 4> profiles{};
        for (const auto& w : training) for (int c = 0; c < 4; ++c) {
            const int root = w[c].root[site];
            for (int j = 0; j < 4; ++j) profiles[c][j] += w[c].mass[root][j]/training.size();
        }
        ranked.push_back({site, permanent(profiles[0], profiles[1], profiles[2], profiles[3])});
    }
    std::stable_sort(ranked.begin(), ranked.end(), [](const auto& a, const auto& b) { return a.profile > b.profile; });
    training.resize(4);
    for (int j = 0; j < budget; ++j) {
        const auto distinct = [&](int site, const Corners& path) {
            return std::find(path.begin(), path.begin()+j, site) == path.begin()+j;
        };
        const bool new_block = std::any_of(ranked.begin(), ranked.end(), [&](const auto& x) {
            return separate(g, x.site, out[0], j);
        });
        int considered = 0;
        double best = -1;
        int chosen = -1;
        for (const auto& candidate : ranked) {
            if (new_block ? !separate(g, candidate.site, out[0], j) : !distinct(candidate.site, out[0])) continue;
            if (j == 0) {
                chosen = candidate.site;
                break;
            }
            out[0][j] = candidate.site;
            const auto m = product(training, out[0], j+1, true)[j+1];
            const double score = m.activation/m.z;
            if (score > best) {
                best = score;
                chosen = candidate.site;
            }
            if (++considered == 8) break;
        }
        if (chosen < 0) throw std::logic_error("no eligible physical corner in an unused dyadic block");
        out[0][j] = chosen;
        std::vector<int> choices;
        for (const int site : corners) if (separate(g, site, out[1], j)) choices.push_back(site);
        if (choices.empty()) for (const int site : corners) if (distinct(site, out[1])) choices.push_back(site);
        if (choices.empty()) throw std::logic_error("no random control corner available");
        out[1][j] = choices[std::uniform_int_distribution<std::size_t>(0, choices.size()-1)(calibration)];
    }
    return out;
}

using Normalizers = std::array<std::array<double, count+1>, 2>;

Normalizers reciprocal(ColorSampler& sampler, const std::array<Corners, 2>& corners,
                       std::mt19937_64& production, int budget) {
    Normalizers inverse{};
    for (auto& model : inverse) model.fill(1);
    for (int k = 2; k <= budget; ++k) {
        const auto pool = draws(sampler, production, 3, false);
        std::array<double, 2> z{};
        std::array<int, 2> waiting{};
        for (int j = 0; j < 2; ++j) z[j] = product(pool, corners[j], k, false)[k].z;
        const int cap = 1 << (k-1);
        for (int attempt = 1; attempt <= 1024*cap; ++attempt) {
            if ((z[0] == 1 || waiting[0]) && (z[1] == 1 || waiting[1])) break;
            const auto world = sampler.draw(production, false);
            for (int j = 0; j < 2; ++j) {
                if (z[j] == 1 || waiting[j]) continue;
                if (uniform(production)*cap < raw_weight(world, corners[j], k)) waiting[j] = attempt;
            }
        }
        for (int j = 0; j < 2; ++j) {
            if (z[j] > 1 && !waiting[j]) throw std::logic_error("normalizer rejection exceeded its bound");
            inverse[j][k] = 1-(z[j]-1)*waiting[j]/cap;
        }
    }
    for (auto& path : inverse) for (int k = budget+1; k <= count; ++k) path[k] = path[budget];
    return inverse;
}

class Trial {
public:
    Trial(const Geometry& g, Word calibration_seed, Word production_seed, int n)
        : g(g), calibration(calibration_seed), production(production_seed), n(n) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto p = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(p[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        ColorSampler sampler(g, amplitude);
        const int budget = std::min(count, static_cast<int>(corners.size()));
        const auto chosen = choose(g, corners, sampler, calibration, budget);
        const auto pool_a = draws(sampler, production, n, true), pool_b = draws(sampler, production, n, true);
        const auto inverse = reciprocal(sampler, chosen, production, budget);
        Data out{};
        for (int model = 0; model < 2; ++model) {
            const auto a = product(pool_a, chosen[model], budget, true);
            const auto b = product(pool_b, chosen[model], budget, true);
            if (budget && (a[1].z != 1 || b[1].z != 1)) throw std::logic_error("one corner changed the vacuum rank");
            for (int k = 1; k <= count; ++k) {
                const int i = 8*(count*model+k-1);
                const double r = inverse[model][k], previous_r = inverse[model][k-1];
                if (k > budget) {
                    out[i+2] = r*(a[budget].source+b[budget].source)/2;
                    out[i+4] = (a[budget].z+b[budget].z)/2;
                    out[i+5] = r;
                    out[i+6] = -1;
                    out[i+7] = block_width(g, k-1);
                    continue;
                }
                const double covariance_product = (a[k-1].source*b[k].trigger+b[k-1].source*a[k].trigger)/2;
                out[i] = r*(a[k].activation+b[k].activation)/2;
                out[i+1] = r*((a[k].old_trigger+b[k].old_trigger)/2-previous_r*covariance_product);
                out[i+2] = r*(a[k].source+b[k].source)/2;
                out[i+3] = previous_r*(a[k].trigger+b[k].trigger)/2;
                out[i+4] = (a[k].z+b[k].z)/2;
                out[i+5] = r;
                out[i+6] = chosen[model][k-1];
                out[i+7] = block_width(g, k-1);
            }
        }
        out[64] = sampler.past;
        out[65] = sampler.draws;
        out[66] = corners.size();
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 calibration, production;
    int n;
};

void affine_self_test() {
    World same;
    Corners corners{0, 1, 2, 3};
    for (int c = 0; c < 4; ++c) {
        same[c].root = {0, 0, 2, 3};
        same[c].mass.resize(4);
        same[c].mass[0][c] = 1;
        same[c].mass[2][c] = 2;
    }
    const auto m = product({same}, corners, 3, true);
    if (m[1].z != 1 || m[2].z != 2 || m[3].z != 2 ||
        std::abs(m[1].source-1.0/24) > 1e-12 || m[2].activation != 0 ||
        std::abs(m[3].activation-32.0/24) > 1e-12) {
        throw std::logic_error("corner affine mass and rank check failed");
    }
}

void color_self_test() {
    const Geometry g(4, false);
    std::vector<Spin> r(g.volume);
    r[0][0] = 1;
    r[1][0] = 2;
    ColorSampler sampler(g, r);
    std::mt19937_64 rng(81731);
    int open = 0;
    for (int i = 0; i < 8000; ++i) {
        const auto w = sampler.draw(rng, false);
        open += w[0].root[0] == w[0].root[1];
    }
    if (std::abs(open/8000.0-std::tanh(2*beta)) > 0.025) {
        throw std::logic_error("one-color FK toy disagrees with exact bridge probability");
    }
}

} // namespace corner_source

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            corner_source::affine_self_test();
            corner_source::color_self_test();
            return 0;
        }
        if (argc != 12) throw std::invalid_argument("expected side, six seeds, burn, length, batch size, output");
        const int side = std::stoi(argv[1]);
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), n = std::stoi(argv[10]);
        if (side < 8 || burn < 0 || length < 1 || n < 2) throw std::invalid_argument("unsupported input");
        corner_source::Trial trial(g, seeds[4], seeds[5], n);
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

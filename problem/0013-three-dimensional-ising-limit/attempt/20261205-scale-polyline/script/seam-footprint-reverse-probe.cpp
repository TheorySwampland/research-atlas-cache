// Fold a parent vacuum current and measure the actual reverse trial.
#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr double beta = .221654626;
const double activate = -std::expm1(-2 * beta);
const double even_positive = 1 - 1 / std::cosh(beta);

struct Layout {
    const Graph& graph;
    int side, plane, half;
    double seam_strength;
    std::vector<int> folded, edge_port, mark, window;
    int window_size = 0, threshold;

    Layout(const Graph& g, int length, double strength = beta, int minimum_visits = 0)
        : graph(g), side(length), plane(side * side), half(g.n / 2),
          seam_strength(strength), folded(g.n), edge_port(g.edges.size(), -1), mark(half, -1) {
        const auto band = [this](int i, int lo, int hi) {
            const int center = 4 * (2 * i + 1);
            return lo * side <= center && center < hi * side;
        };
        for (int v = 0; v < graph.n; ++v) {
            const int x = v / plane, y = v / side % side, z = v % side;
            const int reflection = (side - 1 - x) * plane + v % plane;
            folded[v] = std::min(v, reflection);
            if (!band(x, 1, 3) || !band(z, 3, 5)) continue;
            const int label = band(y, 1, 3) ? 0 : (band(y, 5, 7) ? 1 : -1);
            if (label < 0) continue;
            mark[v] = label;
            window.push_back(v);
            window.push_back(reflection);
            if (label == 0) ++window_size;
        }
        if (window.size() != 4U * window_size) throw std::logic_error("unequal window sizes");
        threshold = minimum_visits > 0 ? minimum_visits
                                      : static_cast<int>(std::ceil(std::pow(window_size, .75) / 3));
        for (std::size_t e = 0; e < graph.edges.size(); ++e) {
            const auto [a, b] = graph.edges[e];
            if (folded[a] == folded[b]) edge_port[e] = a % plane;
        }
    }
};

struct MaskedGraph {
    const Layout& layout;
    std::vector<unsigned char> live, edge_live;
    std::vector<int> degree, sites, window;
    std::vector<std::array<int, 6>> neighbor;

    explicit MaskedGraph(const Layout& l)
        : layout(l), live(l.graph.n), edge_live(l.graph.edges.size()),
          degree(l.graph.n), neighbor(l.graph.n) {}

    void cut(const std::vector<unsigned char>& removed, const std::vector<unsigned char>& rung) {
        sites.clear();
        window.clear();
        std::fill(degree.begin(), degree.end(), 0);
        for (int v = 0; v < layout.graph.n; ++v) {
            live[v] = !removed[layout.folded[v]];
            if (live[v]) sites.push_back(v);
        }
        for (int v : layout.window) {
            if (live[v]) window.push_back(v);
        }
        for (std::size_t e = 0; e < layout.graph.edges.size(); ++e) {
            const auto [a, b] = layout.graph.edges[e];
            const int port = layout.edge_port[e];
            edge_live[e] = live[a] && live[b] && (port < 0 || rung[port]);
            if (!edge_live[e]) continue;
            neighbor[a][degree[a]++] = b;
            neighbor[b][degree[b]++] = a;
        }
    }
};

struct Magnetic {
    double same = 0, cross = 0;

    double anti() const { return same - cross; }
    Magnetic operator-(const Magnetic& other) const { return {same - other.same, cross - other.cross}; }
};

Magnetic cluster_moments(Components& components, std::vector<std::array<int, 2>>& mass,
                         const std::vector<int>& window, int half) {
    std::fill(mass.begin(), mass.end(), std::array<int, 2>{});
    Magnetic estimate;
    for (int v : window) {
        auto& m = mass[components.root(v)];
        const int layer = v >= half;
        estimate.same += m[layer] + .5;
        estimate.cross += m[1 - layer];
        ++m[layer];
    }
    return estimate;
}

class ParentFK {
public:
    ParentFK(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), cutoff(l.graph.edges.size()), component(l.graph.n),
          spin(l.graph.n), color(l.graph.n), mass(l.graph.n) {
        const auto threshold = [](double s) {
            return static_cast<std::uint64_t>(-std::expm1(-2 * s) * 0x1p53);
        };
        for (std::size_t e = 0; e < cutoff.size(); ++e) {
            cutoff[e] = threshold(layout.edge_port[e] < 0 ? beta : layout.seam_strength);
        }
        for (auto& s : spin) s = rng() >> 63;
    }

    void sweep() {
        component.reset();
        tree.clear();
        non_tree.clear();
        for (int e = 0; e < static_cast<int>(layout.graph.edges.size()); ++e) {
            const auto [a, b] = layout.graph.edges[e];
            if (spin[a] == spin[b] && (rng() >> 11) < cutoff[e]) {
                (component.join(a, b) ? tree : non_tree).push_back(e);
            }
        }
        for (int v = 0; v < layout.graph.n; ++v) {
            if (component.is_root(v)) color[v] = rng() >> 63;
        }
        for (int v = 0; v < layout.graph.n; ++v) spin[v] = color[component.root(v)];
    }

    Magnetic read() { return cluster_moments(component, mass, layout.window, layout.half); }

    std::vector<int> tree, non_tree;

private:
    const Layout& layout;
    Rng rng;
    std::vector<std::uint64_t> cutoff;
    Components component;
    std::vector<unsigned char> spin, color;
    std::vector<std::array<int, 2>> mass;
};

class IsingState {
public:
    explicit IsingState(int n) : low(n), high(n), components(n), mass(n) {}

    void reset(const MaskedGraph& graph) {
        for (int v : graph.sites) {
            low[v] = -1;
            high[v] = 1;
        }
    }

    void update(const MaskedGraph& graph, int v, double u, const std::array<double, 13>& threshold) {
        if (!graph.live[v]) return;
        int a = 6, b = 6;
        for (int i = 0; i < graph.degree[v]; ++i) {
            const int w = graph.neighbor[v][i];
            a += low[w];
            b += high[w];
        }
        low[v] = u < threshold[a] ? 1 : -1;
        high[v] = u < threshold[b] ? 1 : -1;
    }

    bool coalesced(const MaskedGraph& graph) const {
        return std::all_of(graph.sites.begin(), graph.sites.end(), [this](int v) { return low[v] == high[v]; });
    }

    Magnetic sweep(const MaskedGraph& graph, const std::vector<unsigned char>& bond,
                   const std::vector<signed char>& color) {
        components.reset();
        for (std::size_t e = 0; e < graph.layout.graph.edges.size(); ++e) {
            const auto [a, b] = graph.layout.graph.edges[e];
            if (graph.edge_live[e] && bond[e] && low[a] == low[b]) components.join(a, b);
        }
        for (int v : graph.sites) low[v] = color[components.root(v)];
        return cluster_moments(components, mass, graph.window, graph.layout.half);
    }

private:
    std::vector<signed char> low, high;
    Components components;
    std::vector<std::array<int, 2>> mass;
};

class PairDraw {
public:
    PairDraw(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), old(l.graph.n), fresh(l.graph.n),
          bond(l.graph.edges.size()), color(l.graph.n) {
        for (int i = 0; i < 13; ++i) threshold[i] = 1 / (1 + std::exp(-2 * beta * (i - 6)));
    }

    Magnetic measure(const MaskedGraph& before, const MaskedGraph& after, int sweeps) {
        const bool baseline = &before == &after;
        exact_start(before, after, baseline);
        Magnetic sum;
        for (int j = 0; j < sweeps; ++j) {
            for (auto& value : bond) value = uniform(rng) < activate;
            for (auto& value : color) value = rng() >> 63 ? 1 : -1;
            auto estimate = old.sweep(before, bond, color);
            if (!baseline) estimate = estimate - fresh.sweep(after, bond, color);
            sum.same += estimate.same;
            sum.cross += estimate.cross;
        }
        return {sum.same / sweeps, sum.cross / sweeps};
    }

    int max_horizon = 0;

private:
    const Layout& layout;
    Rng rng;
    IsingState old, fresh;
    std::vector<unsigned char> bond;
    std::vector<signed char> color;
    std::array<double, 13> threshold{};

    void exact_start(const MaskedGraph& before, const MaskedGraph& after, bool baseline) {
        // Each extension replays its already assigned uniforms. Sharing them
        // couples the two exact marginals without changing either one.
        std::vector<std::pair<int, std::uint64_t>> history;
        for (int horizon = 8; horizon <= (1 << 16); horizon *= 2) {
            history.emplace_back(horizon == 8 ? 8 : horizon / 2, rng());
            old.reset(before);
            if (!baseline) fresh.reset(after);
            for (auto block = history.rbegin(); block != history.rend(); ++block) {
                Rng replay(block->second);
                for (int sweep = 0; sweep < block->first; ++sweep) {
                    for (int v = 0; v < layout.graph.n; ++v) {
                        const double u = uniform(replay);
                        old.update(before, v, u, threshold);
                        if (!baseline) fresh.update(after, v, u, threshold);
                    }
                }
            }
            if (old.coalesced(before) && (baseline || fresh.coalesced(after))) {
                max_horizon = std::max(max_horizon, horizon);
                return;
            }
        }
        throw std::runtime_error("heat-bath CFTP did not coalesce");
    }
};

struct Totals {
    int activated = 0, events = 0;
    double expected = 0., same = 0., cross = 0., anti_square = 0., same_square = 0.;
    double cross_square = 0., anti_noise = 0., footprint = 0., visits = 0.;
    double parent_same = 0., parent_cross = 0., first_hole_loss = 0.;

    void measure(Magnetic a, Magnetic b) {
        same += (a.same + b.same) / 2;
        cross += (a.cross + b.cross) / 2;
        anti_square += a.anti() * b.anti();
        same_square += a.same * b.same;
        cross_square += a.cross * b.cross;
        const double error = a.anti() - b.anti();
        anti_noise += error * error / 2;
    }
};

class ReverseTrial {
public:
    ReverseTrial(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), chain(l, rng()), parity(l.graph.n, l.graph.edges),
          seam_activation(-std::expm1(-2 * l.seam_strength)),
          seam_even_positive(1 - 1 / std::cosh(l.seam_strength)),
          component(l.half), head(l.half), next(l.half), root_of(l.half),
          seam_size(l.half), hits(l.half), removed(l.half), rung(l.plane),
          sign(l.half), hole_removed(l.half), closed_rungs(l.plane), before(l), after(l),
          free_half(l), single_hole(l), first(l, rng()), second(l, rng()),
          hole(l, seed ^ 0x3de6e819c720ac8dULL) {
        free_half.cut(hole_removed, closed_rungs);
    }

    void sweep() { chain.sweep(); }

    void run(int sweeps, bool instantaneous, Totals& totals) {
        const auto parent = chain.read();
        totals.parent_same += parent.same;
        totals.parent_cross += parent.cross;
        parity.sample(chain.tree, chain.non_tree, 0, 0, rng);
        component.reset();
        for (int e : parity.odd) add(e);
        for (int e = 0; e < static_cast<int>(layout.graph.edges.size()); ++e) {
            const double probability = layout.edge_port[e] < 0 ? even_positive : seam_even_positive;
            if (uniform(rng) < probability) add(e);
        }
        std::fill(head.begin(), head.end(), -1);
        std::fill(hits.begin(), hits.end(), std::array<int, 2>{});
        std::fill(seam_size.begin(), seam_size.end(), 0);
        std::fill(removed.begin(), removed.end(), 0);
        std::fill(rung.begin(), rung.end(), 1);
        const int seam_start = layout.half - layout.plane;
        for (int v = 0; v < layout.half; ++v) {
            const int r = root_of[v] = component.root(v);
            next[v] = head[r];
            head[r] = v;
            if (v >= seam_start) ++seam_size[r];
            if (layout.mark[v] >= 0) ++hits[r][layout.mark[v]];
        }
        for (int r = 0; r < layout.half; ++r) {
            if (seam_size[r] == 0) continue;
            const double tilt = std::tanh(layout.seam_strength * seam_size[r]);
            sign[r] = uniform(rng) < (1 + tilt) / 2;
            if (qualifies(r)) totals.expected += tilt;
        }
        bool event = false;
        for (int port = 0; port < layout.plane; ++port) {
            const int z = seam_start + port;
            if (removed[z]) continue;
            const int r = root_of[z];
            if (!sign[r] || uniform(rng) >= seam_activation) {
                rung[port] = 0;
                continue;
            }
            const bool candidate = qualifies(r);
            if (candidate && sweeps && instantaneous) before.cut(removed, rung);
            for (int v = head[r]; v >= 0; v = next[v]) removed[v] = 1;
            if (!candidate) continue;
            if (!event && sweeps) totals.first_hole_loss += measure_hole(r, sweeps);
            event = true;
            ++totals.activated;
            totals.footprint += seam_size[r];
            totals.visits += hits[r][0] + hits[r][1];
            if (sweeps && instantaneous) {
                after.cut(removed, rung);
                totals.measure(first.measure(before, after, sweeps), second.measure(before, after, sweeps));
            }
        }
        totals.events += event;
    }

    double normalization(int sweeps) {
        std::fill(removed.begin(), removed.end(), 0);
        std::fill(rung.begin(), rung.end(), 0);
        before.cut(removed, rung);
        return first.measure(before, before, sweeps).same;
    }

    int horizon() const { return std::max(first.max_horizon, second.max_horizon); }
    int hole_horizon() const { return hole.max_horizon; }

private:
    const Layout& layout;
    Rng rng;
    ParentFK chain;
    Parity parity;
    const double seam_activation, seam_even_positive;
    Components component;
    std::vector<int> head, next, root_of, seam_size;
    std::vector<std::array<int, 2>> hits;
    std::vector<unsigned char> removed, rung, sign, hole_removed, closed_rungs;
    MaskedGraph before, after, free_half, single_hole;
    PairDraw first, second, hole;

    void add(int edge) {
        const auto [a, b] = layout.graph.edges[edge];
        component.join(layout.folded[a], layout.folded[b]);
    }

    bool qualifies(int root) const {
        return std::min(hits[root][0], hits[root][1]) >= layout.threshold;
    }

    double measure_hole(int root, int sweeps) {
        std::fill(hole_removed.begin(), hole_removed.end(), 0);
        for (int v = head[root]; v >= 0; v = next[v]) hole_removed[v] = 1;
        single_hole.cut(hole_removed, closed_rungs);
        return hole.measure(free_half, single_hole, sweeps).same;
    }
};

}  // namespace

int main(int argc, char** argv) {
    const bool calibration = argc == 8 && std::string_view(argv[1]) == "--calibrate";
    if (argc < 7 || argc > 9) {
        throw std::invalid_argument("expected L seed burn draws residual-sweeps thinning [seam-strength [threshold]]");
    }
    if (calibration) {
        const int side = std::stoi(argv[2]), burn = std::stoi(argv[4]), draws = std::stoi(argv[5]);
        const int thin = std::stoi(argv[6]);
        const double strength = std::stod(argv[7]);
        const auto seed = std::stoull(argv[3]);
        if (side < 8 || side % 4 || burn < 0 || draws <= 0 || thin <= 0 || !(strength >= 0 && strength <= beta)) {
            throw std::invalid_argument("invalid calibration parameters");
        }
        const Graph graph(side, false);
        const Layout layout(graph, side, strength);
        ParentFK chain(layout, seed);
        for (int i = 0; i < burn; ++i) chain.sweep();
        double cross = 0.;
        for (int i = 0; i < draws; ++i) {
            for (int j = 0; j < thin; ++j) chain.sweep();
            cross += chain.read().cross;
        }
        std::cout << std::setprecision(17) << cross / draws << '\n';
        return 0;
    }
    const int side = std::stoi(argv[1]), burn = std::stoi(argv[3]), draws = std::stoi(argv[4]);
    const int sweeps = std::stoi(argv[5]), thin = std::stoi(argv[6]);
    const double strength = argc >= 8 ? std::stod(argv[7]) : beta;
    const int minimum_visits = argc == 9 ? std::stoi(argv[8]) : 0;
    const bool instantaneous = argc == 7;
    const auto seed = std::stoull(argv[2]);
    if (side < 8 || side % 4 || burn < 0 || draws <= 0 || sweeps < 0 || thin <= 0
        || !(strength >= 0 && strength <= beta) || (argc == 9 && minimum_visits < 1)) {
        throw std::invalid_argument("invalid run size");
    }
    const Graph graph(side, false);
    const Layout layout(graph, side, strength, minimum_visits);
    ReverseTrial trial(layout, seed);
    for (int i = 0; i < burn; ++i) trial.sweep();
    Totals totals;
    for (int i = 0; i < draws; ++i) {
        for (int j = 0; j < thin; ++j) trial.sweep();
        trial.run(sweeps, instantaneous, totals);
    }
    const double baseline = sweeps ? trial.normalization(4096) : 0.;
    std::cout << "side\tseed\twindow_size\tthreshold\tdraws\tactivated\tevents\texpected\tbaseline"
              << "\tsame\tcross\tanti_square\tsame_square\tcross_square\tanti_noise\tfootprint\tvisits\thorizon"
              << "\tparent_same\tparent_cross\tfirst_hole_loss\thole_horizon\n"
              << std::setprecision(17) << side << '\t' << seed << '\t' << layout.window_size << '\t'
              << layout.threshold << '\t' << draws << '\t' << totals.activated << '\t' << totals.events
              << '\t' << totals.expected << '\t' << baseline << '\t' << totals.same << '\t' << totals.cross
              << '\t' << totals.anti_square << '\t' << totals.same_square << '\t' << totals.cross_square
              << '\t' << totals.anti_noise << '\t' << totals.footprint << '\t' << totals.visits
              << '\t' << trial.horizon() << '\t' << totals.parent_same << '\t' << totals.parent_cross
              << '\t' << totals.first_hole_loss << '\t' << trial.hole_horizon() << '\n';
}

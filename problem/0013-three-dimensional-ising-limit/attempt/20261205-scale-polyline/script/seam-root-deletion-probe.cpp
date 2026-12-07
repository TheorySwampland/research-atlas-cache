// Sample real current roots, then read the two-point mass on each deleted graph.
// Build with clang++ -std=c++17 -O3.
#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr double beta = .221654626;

Window sum_window(const Graph& graph) {
    Window total;
    for (const auto& window : graph.windows) {
        for (const auto& [site, weight] : window) total.emplace_back(site, weight / 4);
    }
    return total;
}

class CurrentRoot {
public:
    CurrentRoot(const Graph& graph, const Window& window, const std::vector<int>& mark, std::uint64_t seed)
        : graph(graph), window(window), mark(mark), choose(seed), source(graph, beta, choose()),
          vacuum(graph, beta, choose()), source_parity(graph.n, graph.edges),
          vacuum_parity(graph.n, graph.edges), components(graph.n), mass(graph.n),
          cross_mass(graph.n), window_mass(graph.n),
          log_even_empty(-2 * std::log(std::cosh(beta))) {}

    void sweep() {
        source.sweep();
        vacuum.sweep();
    }

    Sources draw(std::vector<unsigned char>& removed, bool cross_only) {
        sweep();
        components.reset();
        for (int edge : source.tree) add(edge);
        std::fill(mass.begin(), mass.end(), 0.);
        if (cross_only) {
            std::fill(cross_mass.begin(), cross_mass.end(), 0.);
            for (auto& entry : window_mass) entry.fill(0.);
        }
        double pair_mass = 0.;
        for (const auto& [site, weight] : window) {
            const int root = components.root(site);
            if (cross_only) {
                double& in_window = window_mass[root][mark[site]];
                const double added = 2 * weight * (mass[root] - in_window);
                pair_mass += added;
                cross_mass[root] += added;
                in_window += weight;
            } else {
                pair_mass += weight * (2 * mass[root] + weight);
            }
            mass[root] += weight;
        }
        if (pair_mass == 0.) return {};
        double remaining = uniform(choose) * pair_mass;
        int selected = -1;
        for (int site = 0; site < graph.n; ++site) {
            const double weight = cross_only ? cross_mass[site] : mass[site] * mass[site];
            if (weight == 0.) continue;
            selected = site;
            remaining -= weight;
            if (remaining < 0) break;
        }
        if (selected < 0) throw std::logic_error("empty source mass");
        const auto other_windows = [&](int site) { return mass[selected] - window_mass[selected][mark[site]]; };
        const auto whole_window = [](int) { return 1.; };
        const int a = cross_only ? endpoint(selected, cross_mass[selected], other_windows)
                                 : endpoint(selected, mass[selected], whole_window);
        const auto different = [&](int site) { return mark[a] != mark[site] ? 1. : 0.; };
        const int b = cross_only ? endpoint(selected, other_windows(a), different)
                                 : endpoint(selected, mass[selected], whole_window);
        source_parity.sample(source.tree, source.non_tree, a, b, choose);
        vacuum_parity.sample(vacuum.tree, vacuum.non_tree, 0, 0, choose);
        components.reset();
        for (int edge : source_parity.odd) add(edge);
        for (int edge : vacuum_parity.odd) add(edge);

        // If neither parity opens a bond, two independent even currents
        // leave it vacant with probability sech(beta)^2.
        const auto gap = [&]() {
            const double x = std::log1p(-uniform(choose)) / log_even_empty;
            return static_cast<std::size_t>(std::min(x, double(graph.edges.size())));
        };
        for (std::size_t edge = gap(); edge < graph.edges.size(); edge += gap() + 1) add(edge);
        const int root = components.root(a);
        if (components.root(b) != root) throw std::logic_error("current did not connect its sources");
        for (int site = 0; site < graph.n; ++site) removed[site] = components.root(site) == root;
        return {pair_mass, a, b};
    }

private:
    const Graph& graph;
    const Window& window;
    const std::vector<int>& mark;
    Rng choose;
    FKChain source;
    FKChain vacuum;
    Parity source_parity;
    Parity vacuum_parity;
    Components components;
    std::vector<double> mass;
    std::vector<double> cross_mass;
    std::vector<std::array<double, 4>> window_mass;
    double log_even_empty;

    void add(std::size_t edge) {
        const auto [a, b] = graph.edges[edge];
        components.join(a, b);
    }

    template<class Factor>
    int endpoint(int selected, double total, Factor factor) {
        double remaining = uniform(choose) * total;
        int result = -1;
        for (const auto& [site, weight] : window) {
            if (components.root(site) != selected) continue;
            const double value = weight * factor(site);
            if (value <= 0.) continue;
            result = site;
            remaining -= value;
            if (remaining < 0) break;
        }
        if (result < 0) throw std::logic_error("empty endpoint mass");
        return result;
    }
};

struct Remainder {
    explicit Remainder(const Graph& graph) : graph(graph), adjacent(graph.n) {}

    void cut(const std::vector<unsigned char>& removed, const Window& window) {
        sites.clear();
        edges.clear();
        surviving_window.clear();
        for (int v = 0; v < graph.n; ++v) {
            if (removed[v]) continue;
            sites.push_back(v);
            adjacent[v].fill(graph.n);
            for (int i = 0; i < graph.degree[v]; ++i) {
                const int other = graph.neighbor[v][i];
                if (!removed[other]) {
                    adjacent[v][i] = other;
                    if (other > v) edges.emplace_back(v, other);
                }
            }
        }
        for (const auto& entry : window) {
            if (!removed[entry.first]) surviving_window.push_back(entry);
        }
    }

    const Graph& graph;
    std::vector<std::array<int, 6>> adjacent;
    std::vector<int> sites;
    std::vector<Edge> edges;
    Window surviving_window;
};

class RemainderDraw {
public:
    RemainderDraw(int size, std::uint64_t seed)
        : rng(seed), low(size + 1), high(size + 1),
          component(size), color(size), mass(size) {
        for (int h = -6; h <= 6; ++h) {
            threshold[h + 6] = 1 / (1 + std::exp(-2 * beta * h));
        }
    }

    std::pair<double, int> read(const Remainder& graph, int sweeps) {
        if (graph.surviving_window.empty()) return {0., 0};
        const int horizon = perfect(graph);
        double total = 0.;
        for (int i = 0; i < sweeps; ++i) total += sw_sweep(graph);
        return {total / sweeps, horizon};
    }

private:
    Rng rng;
    std::array<double, 13> threshold;
    std::vector<signed char> low;
    std::vector<signed char> high;
    Components component;
    std::vector<signed char> color;
    std::vector<double> mass;

    int perfect(const Remainder& graph) {
        // Replay all recent uniforms verbatim after each extension into the
        // past. The all-minus and all-plus states bracket every starting spin.
        std::vector<std::pair<int, std::uint64_t>> history;
        for (int horizon = 8;; horizon *= 2) {
            history.emplace_back(horizon == 8 ? 8 : horizon / 2, rng());
            for (int v : graph.sites) {
                low[v] = -1;
                high[v] = 1;
            }
            for (auto block = history.rbegin(); block != history.rend(); ++block) {
                Rng replay(block->second);
                for (int sweep = 0; sweep < block->first; ++sweep) {
                    for (int v : graph.sites) {
                        int low_field = 0;
                        int high_field = 0;
                        for (int u : graph.adjacent[v]) {
                            low_field += low[u];
                            high_field += high[u];
                        }
                        const double draw = uniform(replay);
                        low[v] = draw < threshold[low_field + 6] ? 1 : -1;
                        high[v] = draw < threshold[high_field + 6] ? 1 : -1;
                    }
                }
            }
            if (std::all_of(graph.sites.begin(), graph.sites.end(),
                            [&](int v) { return low[v] == high[v]; })) return horizon;
        }
    }

    double sw_sweep(const Remainder& graph) {
        component.reset();
        const double p = -std::expm1(-2 * beta);
        for (const auto& [a, b] : graph.edges) {
            if (low[a] == low[b] && uniform(rng) < p) component.join(a, b);
        }
        for (int v : graph.sites) {
            if (component.is_root(v)) color[v] = rng() >> 63 ? 1 : -1;
        }
        for (int v : graph.sites) low[v] = color[component.root(v)];
        std::fill(mass.begin(), mass.end(), 0.);
        double total = 0.;
        for (const auto& [site, weight] : graph.surviving_window) {
            const int root = component.root(site);
            total += weight * (2 * mass[root] + weight);
            mass[root] += weight;
        }
        return total;
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 6 && argc != 7) {
            throw std::invalid_argument("expected side seed burn draws residual-sweeps [different-window]");
        }
        const bool cross_only = argc == 7;
        if (cross_only && std::string_view(argv[6]) != "different-window") {
            throw std::invalid_argument("unknown pair sampling mode");
        }
        const int side = std::stoi(argv[1]);
        const std::uint64_t seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]);
        const int draws = std::stoi(argv[4]);
        const int sweeps = std::stoi(argv[5]);
        if (side < 2 || burn < 0 || draws < 1 || sweeps < 0) throw std::invalid_argument("invalid run size");
        const Graph graph(side, false);
        const Window y = sum_window(graph);
        std::vector<int> mark(graph.n, -1);
        for (int i = 0; i < int(graph.windows.size()); ++i) {
            for (const auto& [site, weight] : graph.windows[i]) {
                if (mark[site] != -1) throw std::logic_error("the four source windows must be disjoint");
                mark[site] = i;
            }
        }
        Rng stream(seed);
        CurrentRoot source(graph, y, mark, stream());
        Remainder remaining(graph);
        RemainderDraw first(graph.n, stream());
        RemainderDraw second(graph.n, stream());
        std::vector<unsigned char> removed(graph.n);
        for (int i = 0; i < burn; ++i) source.sweep();
        std::cout << std::setprecision(17)
                  << "side\tseed\tdraw\tA\tG1\tG2\troot_size\tsame_site\thorizon1\thorizon2\tsame_window\tsampling\n";
        for (int i = 0; i < draws; ++i) {
            const auto [mass, a, b] = source.draw(removed, cross_only);
            std::pair<double, int> first_draw{};
            std::pair<double, int> second_draw{};
            if (mass > 0. && sweeps > 0) {
                remaining.cut(removed, y);
                first_draw = first.read(remaining, sweeps);
                second_draw = second.read(remaining, sweeps);
            }
            const auto [g1, horizon1] = first_draw;
            const auto [g2, horizon2] = second_draw;
            const auto size = mass > 0. ? std::count(removed.begin(), removed.end(), 1) : 0;
            std::cout << side << '\t' << seed << '\t' << i << '\t' << mass << '\t' << g1 << '\t' << g2
                      << '\t' << size << '\t' << (mass > 0. && a == b)
                      << '\t' << horizon1 << '\t' << horizon2 << '\t' << (mass > 0. && mark[a] == mark[b])
                      << '\t' << (cross_only ? "different-window" : "all") << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

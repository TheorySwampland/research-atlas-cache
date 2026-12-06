#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr std::array bridge_thresholds{8, 16, 32, 64, 128};

enum RootClass {
    shell,
    upper,
    certified,
    no_bridge,
    no_split_in_band,
    root_side_outside_band,
    root_classes
};

using Counts = std::array<int, root_classes>;

bool in_band(int mass, int n) {
    return n <= mass && mass < 2 * n;
}

class BridgeCounter {
public:
    explicit BridgeCounter(int n) : head(n), entry(n), difference(n + 1) {}

    void reset() {
        std::fill(head.begin(), head.end(), -1);
        arc.clear();
    }

    void add_edge(int u, int v, bool odd) {
        arc.push_back({v, head[u], odd});
        head[u] = static_cast<int>(arc.size()) - 1;
        arc.push_back({u, head[v], odd});
        head[v] = static_cast<int>(arc.size()) - 1;
    }

    template<std::size_t K>
    std::array<Counts, K> measure(const std::array<int, K>& thresholds,
                                  std::vector<int>* root_bridge_counts = nullptr) {
        std::fill(entry.begin(), entry.end(), -1);
        order.clear();
        std::array<Counts, K> count{};
        if (root_bridge_counts) root_bridge_counts->assign(K * head.size(), 0);
        for (int u = 0; u < static_cast<int>(head.size()); ++u) {
            if (entry[u] >= 0) continue;
            const int begin = static_cast<int>(order.size());
            visit(u);
            const int end = static_cast<int>(order.size());
            const int mass = end - begin;
            for (std::size_t i = 0; i < K; ++i) {
                const int n = thresholds[i];
                if (mass < n) continue;
                if (mass < 2 * n) {
                    count[i][shell] += mass;
                    continue;
                }
                count[i][upper] += mass;
                if (cut.empty()) {
                    count[i][no_bridge] += mass;
                    continue;
                }

                // A child's DFS subtree occupies [first,last). Removing its
                // parent bridge gives this interval and its two complements.
                std::fill(difference.begin() + begin, difference.begin() + end + 1, 0);
                bool eligible = false;
                for (const auto [first, last] : cut) {
                    const int below = last - first;
                    if (in_band(below, n)) {
                        eligible = true;
                        add_range(first, last);
                    }
                    if (in_band(mass - below, n)) {
                        eligible = true;
                        add_range(begin, first);
                        add_range(last, end);
                    }
                }
                if (!eligible) {
                    count[i][no_split_in_band] += mass;
                    continue;
                }
                int bridges = 0;
                for (int j = begin; j < end; ++j) {
                    bridges += difference[j];
                    ++count[i][bridges > 0 ? certified : root_side_outside_band];
                    if (root_bridge_counts) (*root_bridge_counts)[i * head.size() + order[j]] = bridges;
                }
            }
        }
        return count;
    }

private:
    struct Arc { int to; int next; bool odd; };
    struct Frame { int v; int incoming; int next; int low; };
    std::vector<int> head;
    std::vector<int> entry;
    std::vector<int> difference;
    std::vector<int> order;
    std::vector<Arc> arc;
    std::vector<Frame> stack;
    std::vector<Edge> cut;

    void push(int v, int incoming) {
        entry[v] = static_cast<int>(order.size());
        order.push_back(v);
        stack.push_back({v, incoming, head[v], entry[v]});
    }

    void visit(int root) {
        cut.clear();
        push(root, -1);
        while (!stack.empty()) {
            Frame& here = stack.back();
            if (here.next >= 0) {
                const int e = here.next;
                here.next = arc[e].next;
                // Skip the reverse of the incoming edge alone. A parallel
                // edge to the parent is a back edge and suppresses a bridge.
                if ((e ^ 1) == here.incoming) continue;
                const int to = arc[e].to;
                if (entry[to] < 0) {
                    push(to, e);
                } else {
                    here.low = std::min(here.low, entry[to]);
                }
                continue;
            }
            const auto [v, incoming, next, low] = here;
            stack.pop_back();
            if (stack.empty()) continue;
            Frame& parent = stack.back();
            parent.low = std::min(parent.low, low);
            if (low <= entry[parent.v]) continue;
            if (arc[incoming].odd) throw std::runtime_error("odd current edge is a bridge");
            cut.emplace_back(entry[v], static_cast<int>(order.size()));
        }
    }

    void add_range(int begin, int end) {
        ++difference[begin];
        --difference[end];
    }
};

class VacuumBridgeExperiment {
public:
    VacuumBridgeExperiment(const Graph& graph, double beta,
                           const std::array<std::uint64_t, 5>& seeds)
        : g(graph), a(g, beta, seeds[0]), b(g, beta, seeds[1]),
          cycle_a(seeds[2]), cycle_b(seeds[3]), sprinkle(seeds[4]),
          log_vacancy(-2 * std::log(std::cosh(beta))),
          pa(g.n, g.edges), pb(g.n, g.edges), support(g.edges.size()),
          bridges(g.n), components(g.n), mass(g.n) {}

    void sweep() {
        a.sweep();
        b.sweep();
    }

    void read(std::ostream& out, bool audit) {
        sweep();
        // Equal endpoints leave the source set empty. Conditional on the
        // two parities, each physical bond receives independent even support
        // from either copy with probability 1 - sech(beta)^2.
        pa.sample(a.tree, a.non_tree, 0, 0, cycle_a);
        pb.sample(b.tree, b.non_tree, 0, 0, cycle_b);
        bridges.reset();
        std::fill(support.begin(), support.end(), false);
        for (const int e : pa.odd) add(e, true);
        for (const int e : pb.odd) add(e, true);
        if (log_vacancy < 0) {
            const auto gap = [&]() {
                const double value = std::log1p(-uniform(sprinkle)) / log_vacancy;
                return static_cast<std::size_t>(std::min(value, static_cast<double>(g.edges.size())));
            };
            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) add(e, false);
        }

        const auto counts = bridges.measure(bridge_thresholds);
        if (audit) check_mass_tail(counts);
        out << static_cast<int>(audit);
        for (const auto& row : counts) {
            for (const int total : row) out << ',' << total;
        }
        out << '\n';
    }

private:
    const Graph& g;
    FKChain a;
    FKChain b;
    Rng cycle_a;
    Rng cycle_b;
    Rng sprinkle;
    double log_vacancy;
    Parity pa;
    Parity pb;
    std::vector<bool> support;
    BridgeCounter bridges;
    Components components;
    std::vector<int> mass;

    void add(std::size_t e, bool odd) {
        if (support[e]) return;
        support[e] = true;
        const auto [u, v] = g.edges[e];
        bridges.add_edge(u, v, odd);
    }

    void check_mass_tail(const std::array<Counts, bridge_thresholds.size()>& counts) {
        components.reset();
        for (std::size_t e = 0; e < support.size(); ++e) {
            if (support[e]) components.join(g.edges[e].first, g.edges[e].second);
        }
        std::fill(mass.begin(), mass.end(), 0);
        for (int v = 0; v < g.n; ++v) ++mass[components.root(v)];
        for (std::size_t j = 0; j < bridge_thresholds.size(); ++j) {
            int tail = 0;
            int double_tail = 0;
            for (const int m : mass) {
                if (m >= bridge_thresholds[j]) tail += m;
                if (m >= 2 * bridge_thresholds[j]) double_tail += m;
            }
            const auto& row = counts[j];
            if (row[upper] != double_tail || row[shell] + row[upper] != tail) {
                throw std::runtime_error("bridge DFS disagrees with union-find on mass tails");
            }
        }
    }
};

template<std::size_t K>
void check_small_graph(int size, const std::vector<Edge>& edges, const std::array<int, K>& thresholds) {
    const auto reach = [&](int root, int skipped) {
        std::vector<bool> reached(size);
        std::vector<int> frontier{root};
        reached[root] = true;
        for (std::size_t i = 0; i < frontier.size(); ++i) {
            const int v = frontier[i];
            for (int e = 0; e < static_cast<int>(edges.size()); ++e) {
                if (e == skipped) continue;
                const auto [x, y] = edges[e];
                const int w = x == v ? y : y == v ? x : -1;
                if (w < 0 || reached[w]) continue;
                frontier.push_back(w);
                reached[w] = true;
            }
        }
        return frontier;
    };

    BridgeCounter counter(size);
    counter.reset();
    for (const auto [u, v] : edges) counter.add_edge(u, v, false);
    std::vector<int> measured_by_root;
    const auto measured = counter.measure(thresholds, &measured_by_root);
    std::array<Counts, K> expected{};
    for (int v = 0; v < size; ++v) {
        const int mass = static_cast<int>(reach(v, -1).size());
        for (std::size_t j = 0; j < thresholds.size(); ++j) {
            const int n = thresholds[j];
            if (in_band(mass, n)) ++expected[j][shell];
            if (mass < 2 * n) continue;
            ++expected[j][upper];
            int all = 0, own = 0, other = 0;
            for (int e = 0; e < static_cast<int>(edges.size()); ++e) {
                const int residual = static_cast<int>(reach(v, e).size());
                if (residual == mass) continue;
                ++all;
                own += in_band(residual, n);
                other += in_band(mass - residual, n);
            }
            if (measured_by_root[j * size + v] != own) {
                throw std::runtime_error("bridge multiplicity disagrees with deletion test");
            }
            const RootClass category = own ? certified : other ? root_side_outside_band :
                                       all ? no_split_in_band : no_bridge;
            ++expected[j][category];
        }
    }
    if (measured != expected) throw std::runtime_error("bridge counts disagree with deletion test");
}

void check_small_graphs() {
    constexpr std::array thresholds{1, 2, 3, 4};
    std::vector<Edge> possible;
    for (int x = 0; x < 5; ++x) {
        for (int y = x + 1; y < 5; ++y) possible.emplace_back(x, y);
    }
    for (unsigned mask = 0; mask < (1u << possible.size()); ++mask) {
        std::vector<Edge> edges;
        for (std::size_t e = 0; e < possible.size(); ++e) {
            if ((mask >> e) & 1) edges.push_back(possible[e]);
        }
        check_small_graph(5, edges, thresholds);
    }
    check_small_graph(8, {{0, 1}, {0, 1}, {1, 2}, {2, 2}, {2, 3},
                          {3, 4}, {4, 5}, {5, 6}, {6, 4}, {0, 7}}, thresholds);
    check_small_graph(8, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}, {6, 7}}, thresholds);
    std::cout << "1024 simple graphs, one multigraph and one path passed per-root deletion checks\n";
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--check") {
            check_small_graphs();
            return 0;
        }
        if (argc != 11) {
            throw std::invalid_argument("expected side beta fk1 fk2 cycle1 cycle2 sprinkle burn kept lag");
        }
        const int side = std::stoi(argv[1]);
        const double beta = std::stod(argv[2]);
        const int burn = std::stoi(argv[8]);
        const int kept = std::stoi(argv[9]);
        const int lag = std::stoi(argv[10]);
        if (side < 2 || side > 256 || !std::isfinite(beta) || beta < 0 || beta > 5 ||
            burn < 0 || kept < 1 || lag < 1) {
            throw std::invalid_argument("invalid sampling parameters");
        }
        std::array<std::uint64_t, 5> seeds{};
        for (int i = 0; i < static_cast<int>(seeds.size()); ++i) seeds[i] = std::stoull(argv[3 + i]);
        const Graph graph(side, false);
        VacuumBridgeExperiment experiment(graph, beta, seeds);
        for (int i = 0; i < burn; ++i) experiment.sweep();
        for (int i = 0; i < kept; ++i) {
            for (int j = 1; j < lag; ++j) experiment.sweep();
            experiment.read(std::cout, i % 16 == 0);
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

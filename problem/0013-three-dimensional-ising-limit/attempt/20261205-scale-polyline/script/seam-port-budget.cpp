// Same-shore sourced currents for the cross-window seam budget.
#define SEAM_PORT_SOURCE_CHAIN_LIBRARY
#include "seam-port-source-chain.cpp"

namespace {

Graph make_half(int side) {
    Graph graph(side, false);
    graph.n /= 2;
    const int half = graph.n;
    std::erase_if(graph.edges, [half](const Edge& edge) { return edge.second >= half; });
    graph.neighbor.resize(half);
    graph.degree.resize(half);
    for (int v = half - side * side; v < half; ++v) {
        auto& adjacent = graph.neighbor[v];
        graph.degree[v] = static_cast<int>(std::remove_if(adjacent.begin(), adjacent.begin() + graph.degree[v],
                                                        [half](int a) { return a >= half; }) - adjacent.begin());
    }
    for (auto& window : graph.windows) {
        std::erase_if(window, [half](const auto& site) { return site.first >= half; });
    }
    return graph;
}

class SameShore {
public:
    SameShore(const Layout& l, bool dense, std::uint64_t seed)
        : layout(l), rng(seed), components(l.graph.n), parity(l.graph), odd(l.graph.edges.size()),
          initial_head(l.graph.n), count(l.graph.n), next(l.windows[1].size()) {
        i = l.windows[0][ticket(static_cast<int>(l.windows[0].size()), rng)];
        j = l.windows[1][ticket(static_cast<int>(l.windows[1].size()), rng)];
        reset_open();
        if (dense) {
            for (int e = 0; e < static_cast<int>(odd.size()); ++e) open_edge(e);
        } else {
            const std::array stride{l.side * l.side, l.side, 1};
            int v = i;
            for (int step : stride) {
                while (v / step % l.side != j / step % l.side) {
                    const int w = v + (v / step % l.side < j / step % l.side ? step : -step);
                    const auto [a, b] = std::minmax(v, w);
                    const auto found = std::lower_bound(l.graph.edges.begin(), l.graph.edges.end(), a,
                        [](const Edge& edge, int vertex) { return edge.first < vertex; });
                    const auto edge = std::find_if(found, l.graph.edges.end(),
                        [a, b](const Edge& e) { return e.first != a || e.second == b; });
                    if (edge == l.graph.edges.end() || *edge != Edge{a, b}) {
                        throw std::logic_error("same-shore path uses a missing edge");
                    }
                    open_edge(static_cast<int>(edge - l.graph.edges.begin()));
                    v = w;
                }
            }
        }
        resample_odd();
    }

    void sweep() {
        reset_open();
        for (int e = 0; e < static_cast<int>(odd.size()); ++e) {
            if (odd[e] || (rng() >> 11) < layout.open_even[layout.seam[e]]) open_edge(e);
        }
        choose_sources();
        resample_odd();
    }

    void add_support(Components& folded, Components& same_side, Rng& rng) const {
        for (const auto* edges : {&tree, &chord}) {
            for (int e : *edges) {
                if (layout.seam[e]) continue;
                if (!odd[e] && (rng() >> 11) >= layout.support_open_even[0]) continue;
                const auto [a, b] = layout.graph.edges[e];
                folded.join(layout.folded[a], layout.folded[b]);
                if (b < layout.half) same_side.join(a, b);
            }
        }
    }

    int i, j;

private:
    const Layout& layout;
    Rng rng;
    Components components;
    LeafParity parity;
    std::vector<unsigned char> odd;
    std::vector<int> tree, chord, initial_head, count, next;

    void reset_open() {
        components.reset();
        parity.prepare();
        tree.clear();
        chord.clear();
    }

    void open_edge(int e) {
        const auto [a, b] = layout.graph.edges[e];
        if (components.join(a, b)) {
            tree.push_back(e);
            parity.add_tree_edge(e);
        } else {
            chord.push_back(e);
        }
    }

    void choose_sources() {
        const auto& right_window = layout.windows[1];
        std::fill(count.begin(), count.end(), 0);
        for (int k = 0; k < static_cast<int>(right_window.size()); ++k) {
            const int root = components.root(right_window[k]);
            next[k] = count[root] ? initial_head[root] : -1;
            initial_head[root] = k;
            ++count[root];
        }
        int total = 0;
        for (int v : layout.windows[0]) total += count[components.root(v)];
        int pick = ticket(total, rng);
        for (int v : layout.windows[0]) {
            const int root = components.root(v);
            if (pick < count[root]) {
                int k = initial_head[root];
                for (; pick > 0; --pick) k = next[k];
                i = v;
                j = right_window[k];
                return;
            }
            pick -= count[root];
        }
        throw std::logic_error("expected an eligible same-shore pair");
    }

    void resample_odd() {
        parity.sample(chord, i, j, rng);
        std::fill(odd.begin(), odd.end(), 0);
        int odd_seam = 0;
        for (int edge : parity.odd) {
            odd[edge] = 1;
            odd_seam += layout.seam[edge];
        }
        if (odd_seam % 2) throw std::logic_error("same-shore sources require even seam parity");
    }
};

class HalfCurrent {
public:
    HalfCurrent(const Graph& g, std::uint64_t seed)
        : graph(g), chain(g, beta, seed), parity(g), odd(g.edges.size()) {}

    void sweep() { chain.sweep(); }

    void add_support(Components& target, Rng& rng) {
        parity.prepare();
        for (int e : chain.tree) parity.add_tree_edge(e);
        parity.sample(chain.non_tree, 0, 0, rng);
        std::fill(odd.begin(), odd.end(), 0);
        for (int e : parity.odd) odd[e] = 1;
        const auto cutoff = static_cast<std::uint64_t>(std::tanh(beta / 2) * 0x1p53);
        for (const auto* edges : {&chain.tree, &chain.non_tree}) {
            for (int e : *edges) {
                if (!odd[e] && (rng() >> 11) >= cutoff) continue;
                const auto [a, b] = graph.edges[e];
                target.join(a, b);
            }
        }
    }

private:
    const Graph& graph;
    FKChain chain;
    LeafParity parity;
    std::vector<unsigned char> odd;
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 8) throw std::invalid_argument("expected L strength seed path|dense burn draws thin");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), draws = std::stoi(argv[6]);
        const int thin = std::stoi(argv[7]);
        const double strength = std::stod(argv[2]);
        const std::string_view start = argv[4];
        if (side < 8 || side > 64 || side % 4 || !(strength > 0 && strength <= beta)
            || (start != "path" && start != "dense") || burn < 0 || draws <= 0 || thin <= 0
            || draws > (std::numeric_limits<int>::max() - burn) / thin) {
            throw std::invalid_argument("invalid same-shore budget parameters");
        }
        Rng seed(std::stoull(argv[3]));
        const Graph parent(side, false), half = make_half(side);
        const Layout layout(parent, side, strength);
        SameShore sourced(layout, start == "dense", seed());
        HalfCurrent reference(half, seed());
        Rng parent_support(seed()), half_support(seed());
        Components folded(half.n), switched(half.n);
        auto sweep = [&] {
            sourced.sweep();
            reference.sweep();
        };
        for (int n = 0; n < burn; ++n) sweep();
        std::cout << "sweep\tports\ttanh\tkept\talready\ti\tj\n" << std::setprecision(12);
        for (int n = 0; n < draws; ++n) {
            for (int k = 0; k < thin; ++k) sweep();
            folded.reset();
            switched.reset();
            sourced.add_support(folded, switched, parent_support);
            const int source = folded.root(sourced.i);
            if (source != folded.root(sourced.j)) {
                throw std::logic_error("folded internal support split its source pair");
            }
            int ports = 0;
            for (int v = half.n - side * side; v < half.n; ++v) ports += folded.root(v) == source;
            const bool already = switched.root(sourced.i) == switched.root(sourced.j);
            if (!already) reference.add_support(switched, half_support);
            const bool kept = already || switched.root(sourced.i) == switched.root(sourced.j);
            std::cout << burn + (n + 1) * thin << '\t' << ports << '\t' << std::tanh(strength * ports)
                      << '\t' << kept << '\t' << already << '\t' << sourced.i << '\t' << sourced.j << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

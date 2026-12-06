#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

#include <bit>
#include <tuple>

namespace {

constexpr std::array scale_thresholds{4, 8, 16, 32, 64, 128};

struct ScaleLayer {
    explicit ScaleLayer(int parents) : seam(parents) {}
    std::vector<std::vector<int>> seam;
};

std::vector<ScaleLayer> make_layers(const Graph& g, int side) {
    std::vector<ScaleLayer> layer;
    const int depth = std::bit_width(static_cast<unsigned>(side)) - 1;
    for (int level = 0; level < depth; ++level) {
        const int blocks = side >> (level + 1);
        layer.emplace_back(blocks * blocks * blocks);
    }
    for (int e = 0; e < static_cast<int>(g.edges.size()); ++e) {
        const auto [a, b] = g.edges[e];
        // All edges change exactly one coordinate. The highest changed bit
        // in that coordinate is the lowest common ancestor's level.
        const int level = (std::bit_width(static_cast<unsigned>(a ^ b)) - 1) % depth;
        const int parent_side = 1 << (level + 1);
        const int blocks = side / parent_side;
        const int x = (a / (side * side)) / parent_side;
        const int y = (a / side % side) / parent_side;
        const int z = (a % side) / parent_side;
        layer[level].seam[(x * blocks + y) * blocks + z].push_back(e);
    }
    return layer;
}

struct Port {
    int first;
    int second;
    int edge;
};

class ScaleState {
public:
    explicit ScaleState(const Graph& g)
        : graph(g), components(g.n), mass(g.n), boundary_parity(g.n) {}

    void reset() {
        components.reset();
        std::fill(mass.begin(), mass.end(), 1);
        std::fill(boundary_parity.begin(), boundary_parity.end(), 0);
    }

    int choose(const ScaleLayer& layer) {
        chosen.clear();
        ends.clear();
        for (const auto& seam : layer.seam) {
            ports.clear();
            for (int e : seam) {
                const auto [a, b] = graph.edges[e];
                int r = components.root(a);
                int s = components.root(b);
                if (r == s) throw std::runtime_error("same component spans an unjoined seam");
                if (mass[r] < 2 || mass[s] < 2) continue;
                if (r > s) std::swap(r, s);
                ports.push_back({r, s, e});
            }
            if (ports.empty()) continue;
            std::sort(ports.begin(), ports.end(), [](const Port& a, const Port& b) {
                return std::tie(a.first, a.second, a.edge) < std::tie(b.first, b.second, b.edge);
            });
            std::size_t best_begin = 0;
            std::size_t best_end = 0;
            std::int64_t best_score = 0;
            int best_edge = static_cast<int>(graph.edges.size());
            for (std::size_t i = 0; i < ports.size();) {
                const auto [r, s, first_edge] = ports[i];
                std::size_t j = i + 1;
                while (j < ports.size() && ports[j].first == r && ports[j].second == s) ++j;
                const auto score = static_cast<std::int64_t>(mass[r]) * mass[s]
                    * static_cast<std::int64_t>(j - i);
                if (score > best_score || (score == best_score && first_edge < best_edge)) {
                    best_begin = i;
                    best_end = j;
                    best_score = score;
                    best_edge = first_edge;
                }
                i = j;
            }
            for (std::size_t i = best_begin; i < best_end; ++i) chosen.push_back(ports[i].edge);
            ends.push_back(chosen.size());
        }
        return static_cast<int>(ends.size());
    }

    int accept(const ScaleLayer& layer, const std::vector<unsigned char>& color) {
        int activated = 0;
        std::size_t start = 0;
        for (std::size_t end : ends) {
            const auto first = chosen.begin() + start;
            const auto last = chosen.begin() + end;
            activated += std::any_of(first, last, [&](int edge) { return color[edge] != 0; });
            start = end;
        }
        for (const auto& seam : layer.seam) {
            for (int e : seam) {
                if (!color[e]) continue;
                const auto [a, b] = graph.edges[e];
                boundary_parity[a] ^= color[e];
                boundary_parity[b] ^= color[e];
                const int r = components.root(a);
                const int s = components.root(b);
                if (components.join(r, s)) {
                    mass[components.root(r)] = mass[r] + mass[s];
                }
            }
        }
        return activated;
    }

    std::array<int, scale_thresholds.size()> tail(const std::vector<int>& central) {
        std::array<int, scale_thresholds.size()> count{};
        const auto add = [&](int size, int anchors) {
            for (std::size_t j = 0; j < scale_thresholds.size() && size >= scale_thresholds[j]; ++j) {
                count[j] += anchors;
            }
        };
        for (int i = 0; i < graph.n; ++i) {
            if (boundary_parity[i]) throw std::runtime_error("unclosed color parity at the root");
            if (central.empty() && components.is_root(i)) add(mass[i], mass[i]);
        }
        for (int site : central) add(mass[components.root(site)], 1);
        return count;
    }

private:
    const Graph& graph;
    Components components;
    std::vector<int> mass;
    // The low and high bits retain the partial degree parities of each color.
    std::vector<unsigned char> boundary_parity;
    std::vector<Port> ports;
    std::vector<int> chosen;
    std::vector<std::size_t> ends;
};

class ScaleExperiment {
public:
    ScaleExperiment(int side, bool periodic, double beta, const std::array<std::uint64_t, 4>& seed)
        : graph(side, periodic), layer(make_layers(graph, side)), state(graph),
          a(graph, beta, seed[0]), b(graph, beta, seed[1]), rng_a(seed[2]), rng_b(seed[3]),
          pa(graph.n, graph.edges), pb(graph.n, graph.edges), color(graph.edges.size()) {
        if (!periodic) {
            for (int x : {side / 2 - 1, side / 2}) {
                for (int y : {side / 2 - 1, side / 2}) {
                    for (int z : {side / 2 - 1, side / 2}) central.push_back((x * side + y) * side + z);
                }
            }
        }
    }

    void sweep() {
        a.sweep();
        b.sweep();
    }

    void read() {
        sweep();
        pa.sample(a.tree, a.non_tree, 0, 0, rng_a);
        pb.sample(b.tree, b.non_tree, 0, 0, rng_b);
        std::fill(color.begin(), color.end(), 0);
        for (int e : pa.odd) color[e] |= 1;
        for (int e : pb.odd) color[e] |= 2;

        state.reset();
        for (const auto& current : layer) {
            const int chosen = state.choose(current);
            const int activated = state.accept(current, color);
            std::cout << chosen << ',' << activated << ',';
        }
        const auto tail = state.tail(central);
        std::cout << tail.front();
        for (std::size_t j = 1; j < tail.size(); ++j) std::cout << ',' << tail[j];
        std::cout << '\n';
    }

private:
    const Graph graph;
    const std::vector<ScaleLayer> layer;
    ScaleState state;
    FKChain a;
    FKChain b;
    Rng rng_a;
    Rng rng_b;
    Parity pa;
    Parity pb;
    std::vector<unsigned char> color;
    std::vector<int> central;
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 11) {
            throw std::invalid_argument("expected side boundary beta fkA fkB cycleA cycleB burn kept lag");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const bool periodic = boundary == "periodic";
        const double beta = std::stod(argv[3]);
        const int burn = std::stoi(argv[8]);
        const int kept = std::stoi(argv[9]);
        const int lag = std::stoi(argv[10]);
        if (side < 4 || side > 64 || !std::has_single_bit(static_cast<unsigned>(side))
            || (!periodic && boundary != "free") || !std::isfinite(beta) || beta < 0 || beta > 5 || burn < 0 || kept < 1 || lag < 1) {
            throw std::invalid_argument("invalid sampling parameters");
        }
        std::array<std::uint64_t, 4> seed{};
        for (int j = 0; j < static_cast<int>(seed.size()); ++j) seed[j] = std::stoull(argv[4 + j]);
        ScaleExperiment experiment(side, periodic, beta, seed);
        for (int i = 0; i < burn; ++i) experiment.sweep();
        for (int i = 0; i < kept; ++i) {
            for (int j = 1; j < lag; ++j) experiment.sweep();
            experiment.read();
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

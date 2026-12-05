// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#define RUNNING_SEAM_NO_MAIN
#include "../20261205-critical-quartic-family/running-seam.cpp"

namespace {

struct PhysicalGraph {
    Grid grid;
    std::vector<unsigned char> level;
    std::vector<std::array<int, 6>> adjacent;
    std::array<double, seam_scales.size() + 1> occupation{};
    std::array<double, seam_scales.size() + 1> log_no_sprinkle{};

    PhysicalGraph(int length, double beta, const std::vector<double>& strengths)
        : grid(length, false), level(make_seam_levels(grid, strengths.size())),
          adjacent(grid.volume, {-1, -1, -1, -1, -1, -1}) {
        const std::array stride{length * length, length, 1};
        for (std::size_t i = 0; i < grid.bonds.size(); ++i) {
            const auto [a, b] = grid.bonds[i];
            const int axis = std::find(stride.begin(), stride.end(), b - a) - stride.begin();
            adjacent[a][2 * axis] = int(i);
            adjacent[b][2 * axis + 1] = int(i);
        }
        for (std::size_t j = 0; j <= strengths.size(); ++j) {
            const double coupling = j == 0 ? beta : strengths[j - 1];
            occupation[j] = -std::expm1(-2 * coupling);
            // Failure probability is sech(J)^2, with cosh(J) = 1 + 2 sinh(J/2)^2.
            const double half_sinh = std::sinh(coupling / 2);
            log_no_sprinkle[j] = -2 * std::log1p(2 * half_sinh * half_sinh);
        }
    }
};

struct ForestChain : Chain {
    const PhysicalGraph& graph;
    RNG current_rng;
    std::vector<int> forest;
    std::vector<int> chords;

    ForestChain(const PhysicalGraph& graph, std::uint64_t seed, std::uint64_t current_seed)
        : Chain(graph.grid, 0, seed), graph(graph), current_rng(current_seed) {
        forest.reserve(grid.volume);
        chords.reserve(grid.volume / 4);
    }

    void sweep(bool retain_edges) {
        dsu.clear();
        forest.clear();
        chords.clear();
        for (std::size_t i = 0; i < grid.bonds.size(); ++i) {
            const auto [a, b] = grid.bonds[i];
            if (spin[a] != spin[b] || rng.unit() >= graph.occupation[graph.level[i]]) continue;
            const bool in_tree = dsu.join(a, b);
            if (retain_edges) (in_tree ? forest : chords).push_back(int(i));
        }
        for (int u = 0; u < grid.volume; ++u) {
            if (dsu.p[u] < 0) color[u] = rng.bit();
        }
        for (int u = 0; u < grid.volume; ++u) {
            cluster[u] = dsu.root(u);
            spin[u] = color[cluster[u]];
        }
    }
};

struct SourceDraw {
    double weight = 0;
    double variance_sum = 0;
    int a = -1;
    int b = -1;
};

struct SourceSampler {
    std::vector<std::array<double, 2>> mass;
    std::vector<int> touched;

    explicit SourceSampler(int volume) : mass(volume) {}

    SourceDraw draw(const std::array<const std::vector<int>*, 2>& sites,
                    const std::vector<double>& weights, ForestChain& chain) {
        for (int w = 0; w < 2; ++w) {
            for (std::size_t i = 0; i < weights.size(); ++i) {
                const int root = chain.cluster[(*sites[w])[i]];
                auto& m = mass[root];
                if (m[0] == 0 && m[1] == 0) touched.push_back(root);
                m[w] += weights[i];
            }
        }
        SourceDraw result;
        for (int root : touched) {
            const auto [a, b] = mass[root];
            result.weight += a * b;
            result.variance_sum += a * a + b * b;
        }
        if (result.weight > 0) {
            // Draw the first endpoint with weight f_a(x) times the second-window mass
            // of its component, then use the conditional site weights in that component.
            double draw_a = chain.current_rng.unit() * result.weight;
            for (std::size_t i = 0; i < weights.size(); ++i) {
                const int u = (*sites[0])[i];
                const double candidate = weights[i] * mass[chain.cluster[u]][1];
                if (candidate == 0) continue;
                result.a = u;
                draw_a -= candidate;
                if (draw_a < 0) break;
            }
            const int root = chain.cluster[result.a];
            double draw_b = chain.current_rng.unit() * mass[root][1];
            for (std::size_t i = 0; i < weights.size(); ++i) {
                const int u = (*sites[1])[i];
                if (chain.cluster[u] != root) continue;
                result.b = u;
                draw_b -= weights[i];
                if (draw_b < 0) break;
            }
        }
        for (int root : touched) mass[root] = {};
        touched.clear();
        return result;
    }
};

struct Meeting {
    bool odd = false;
    double one_bridge = 0;
    int bridges = 0;
};

struct ParityUnion {
    const PhysicalGraph& graph;
    DSU components;
    std::vector<int> active;
    std::vector<unsigned char> degree;
    std::vector<unsigned char> target;
    std::vector<int> incident;
    std::vector<int> leaves;

    explicit ParityUnion(const PhysicalGraph& graph)
        : graph(graph), components(graph.grid.volume), degree(graph.grid.volume),
          target(graph.grid.volume), incident(graph.grid.volume) {
        active.reserve(graph.grid.volume);
        leaves.reserve(graph.grid.volume);
    }

    void include(Edge edge) {
        if (components.p[edge.a] == -1) active.push_back(edge.a);
        if (components.p[edge.b] == -1) active.push_back(edge.b);
        components.join(edge.a, edge.b);
    }

    template<typename NextBit, typename Emit>
    void parity(const std::vector<int>& forest, const std::vector<int>& chords,
                int a, int b, NextBit next_bit, Emit emit) {
        std::fill(degree.begin(), degree.end(), 0);
        std::fill(target.begin(), target.end(), 0);
        std::fill(incident.begin(), incident.end(), 0);
        leaves.clear();
        for (int e : chords) {
            if (!next_bit()) continue;
            const auto edge = graph.grid.bonds[e];
            emit(edge);
            target[edge.a] ^= 1;
            target[edge.b] ^= 1;
        }
        target[a] ^= 1;
        target[b] ^= 1;
        for (int e : forest) {
            const auto [x, y] = graph.grid.bonds[e];
            ++degree[x];
            ++degree[y];
            incident[x] ^= e;
            incident[y] ^= e;
        }
        for (int u = 0; u < graph.grid.volume; ++u) {
            if (degree[u] == 1) leaves.push_back(u);
        }
        // The fair chord bits freely choose a coset representative. Each leaf
        // then determines its last forest bit from the remaining parity target.
        for (std::size_t i = 0; i < leaves.size(); ++i) {
            const int u = leaves[i];
            if (degree[u] == 0) continue;
            const int e = incident[u];
            const auto edge = graph.grid.bonds[e];
            const int v = edge.a ^ edge.b ^ u;
            if (target[u]) {
                emit(edge);
                target[v] ^= 1;
            }
            degree[u] = 0;
            incident[v] ^= e;
            if (--degree[v] == 1) leaves.push_back(v);
            if (degree[v] == 0 && target[v]) throw std::logic_error("unsatisfied parity at tree root");
        }
    }

    void add_current(ForestChain& chain, const SourceDraw& source) {
        parity(chain.forest, chain.chords, source.a, source.b,
               [&] { return chain.current_rng.bit(); }, [&](Edge edge) { include(edge); });
    }

    Meeting bridge(int a, int b) {
        int root_a = components.root(a), root_b = components.root(b);
        if (root_a == root_b) return {true, 1, 0};
        if (components.p[root_a] < components.p[root_b]) std::swap(root_a, root_b);
        double log_failure = 0;
        int count = 0;
        for (int u : active) {
            if (components.root(u) != root_a) continue;
            for (int e : graph.adjacent[u]) {
                if (e < 0) continue;
                const auto [x, y] = graph.grid.bonds[e];
                const int v = x ^ y ^ u;
                if (components.root(v) == root_b) {
                    log_failure += graph.log_no_sprinkle[graph.level[e]];
                    ++count;
                }
            }
        }
        return {false, -std::expm1(log_failure), count};
    }

    Meeting observe(ForestChain& first, const SourceDraw& a, ForestChain& second, const SourceDraw& b) {
        if (a.weight == 0 || b.weight == 0) return {};
        components.clear();
        active.clear();
        add_current(first, a);
        add_current(second, b);
        if (components.root(a.a) != components.root(a.b) || components.root(b.a) != components.root(b.b)) {
            throw std::logic_error("odd subgraph did not connect its sources");
        }
        return bridge(a.a, b.a);
    }
};

void run_meeting(int length, int side, double beta, const std::vector<double>& strengths, int burn, int samples,
                 const std::array<std::uint64_t, 4>& seeds) {
    const PhysicalGraph graph(length, beta, strengths);
    ForestChain first(graph, seeds[0], seeds[2]), second(graph, seeds[1], seeds[3]);
    const int offset = (length - 5 * side / 2) / 2;
    const auto window = make_geometry(graph.grid, side, {offset, offset, offset});
    const auto weight = window_weight(side);
    const auto [a, b, c, d] = tetrahedra[0];
    SourceSampler sources(graph.grid.volume);
    ParityUnion parity(graph);
    for (int i = 0; i < burn; ++i) {
        first.sweep(false);
        second.sweep(false);
    }
    std::cout << "w1,w2,b0,b1,Vfk,bridges\n" << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        first.sweep(true);
        second.sweep(true);
        const auto source_a = sources.draw({&window[a], &window[c]}, weight, first);
        const auto source_b = sources.draw({&window[b], &window[d]}, weight, second);
        const auto event = parity.observe(first, source_a, second, source_b);
        const double variance = (source_a.variance_sum + source_b.variance_sum) / 4;
        std::cout << source_a.weight << ',' << source_b.weight << ',' << event.odd << ','
                  << event.one_bridge << ',' << variance << ',' << event.bridges << '\n';
    }
}

} // namespace

#ifndef FORCED_MEETING_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 11) {
            throw std::runtime_error("usage: meeting L R beta strengths_csv burn pairs fk1 fk2 current1 current2");
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        const auto scale = std::find(seam_scales.begin(), seam_scales.end(), side);
        if (scale == seam_scales.end() || length != 6 * side) {
            throw std::runtime_error("R must be 4, 8, or 16 and L must equal 6R");
        }
        const double beta = nonnegative_coupling(argv[3]);
        if (beta == 0) throw std::runtime_error("beta must be positive");
        const auto strengths = parse_strengths(argv[4], scale - seam_scales.begin() + 1, beta);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        if (burn < 0 || samples <= 0) throw std::runtime_error("expected burn >= 0 and pairs > 0");
        std::array<std::uint64_t, 4> seeds{};
        for (std::size_t j = 0; j < seeds.size(); ++j) seeds[j] = parse_integer<std::uint64_t>(argv[7 + j]);
        auto sorted = seeds;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::runtime_error("the four seeds must be distinct");
        }
        run_meeting(length, side, beta, strengths, burn, samples, seeds);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

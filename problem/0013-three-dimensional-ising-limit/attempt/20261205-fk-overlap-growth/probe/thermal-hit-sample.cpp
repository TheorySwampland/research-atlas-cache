#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>

constexpr double beta = 0.221654626;

void require(bool condition, const char* message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}

class Random {
public:
    explicit Random(std::uint64_t seed) {
        for (auto& word : state_) {
            seed += 0x9e3779b97f4a7c15ULL;
            auto mixed = seed;
            mixed = (mixed ^ (mixed >> 30)) * 0xbf58476d1ce4e5b9ULL;
            mixed = (mixed ^ (mixed >> 27)) * 0x94d049bb133111ebULL;
            word = mixed ^ (mixed >> 31);
        }
    }

    std::uint64_t next() {
        const auto result = std::rotl(state_[1] * 5, 7) * 9;
        const auto changed = state_[1] << 17;
        state_[2] ^= state_[0];
        state_[3] ^= state_[1];
        state_[1] ^= state_[2];
        state_[0] ^= state_[3];
        state_[2] ^= changed;
        state_[3] = std::rotl(state_[3], 45);
        return result;
    }

    std::uint64_t below(std::uint64_t n) {
        const std::uint64_t cutoff = -n % n;
        std::uint64_t draw;
        do {
            draw = next();
        } while (draw < cutoff);
        return draw % n;
    }

    bool chance(std::uint64_t cutoff) { return next() < cutoff; }
    bool bit() { return next() >> 63; }

private:
    std::array<std::uint64_t, 4> state_;
};

std::uint64_t cutoff(double probability) {
    return static_cast<std::uint64_t>(std::ldexp(probability, 64));
}

const std::uint64_t fk_cutoff = cutoff(-std::expm1(-2 * beta));
const std::uint64_t even_cutoff = cutoff(1 - 1 / std::cosh(beta));

struct Edge {
    int u;
    int v;
};

struct Neighbor {
    int site = -1;
    int edge = -1;
};

struct Graph {
    explicit Graph(int vertices)
        : count(vertices), neighbor(vertices), core(vertices) {}

    void add(int u, int v, int u_slot, int v_slot) {
        const int id = static_cast<int>(edge.size());
        edge.push_back({u, v});
        neighbor[u][u_slot] = {v, id};
        neighbor[v][v_slot] = {u, id};
    }

    int count;
    std::vector<Edge> edge;
    std::vector<std::array<Neighbor, 6>> neighbor;
    std::array<std::vector<int>, 4> window;
    std::vector<char> core;
};

Graph cube(int side) {
    Graph graph(side * side * side);
    const auto id = [side](int x, int y, int z) { return (z * side + y) * side + x; };
    for (int z = 0; z < side; ++z) {
        for (int y = 0; y < side; ++y) {
            for (int x = 0; x < side; ++x) {
                const int v = id(x, y, z);
                if (x + 1 < side) graph.add(v, id(x + 1, y, z), 0, 1);
                if (y + 1 < side) graph.add(v, id(x, y + 1, z), 2, 3);
                if (z + 1 < side) graph.add(v, id(x, y, z + 1), 4, 5);
                graph.core[v] = 7 * side <= 16 * x && 16 * x < 9 * side
                    && side <= 4 * y && 4 * y < 3 * side
                    && side <= 4 * z && 4 * z < 3 * side;
            }
        }
    }
    const int length = side / 4;
    for (int a = 0; a < 2; ++a) {
        for (int b = 0; b < 2; ++b) {
            const int first_x = side / 8 + a * side / 2;
            const int first_y = side / 8 + b * side / 2;
            for (int z = 3 * side / 8; z < 5 * side / 8; ++z) {
                for (int y = first_y; y < first_y + length; ++y) {
                    for (int x = first_x; x < first_x + length; ++x) {
                        graph.window[2 * a + b].push_back(id(x, y, z));
                    }
                }
            }
        }
    }
    return graph;
}

Graph tiny() {
    Graph graph(5);
    graph.add(0, 1, 0, 0);
    graph.add(1, 2, 1, 0);
    graph.add(2, 3, 1, 0);
    graph.add(3, 4, 1, 0);
    graph.add(4, 0, 1, 1);
    graph.add(1, 3, 2, 2);
    graph.window = {{{0, 1}, {2}, {3}, {4}}};
    graph.core[2] = 1;
    graph.core[3] = 1;
    return graph;
}

class Partition {
public:
    explicit Partition(int n) : parent_(n, -1) {}

    void clear() { std::fill(parent_.begin(), parent_.end(), -1); }

    int root(int v) {
        int top = v;
        while (parent_[top] >= 0) top = parent_[top];
        while (v != top) {
            const int next = parent_[v];
            parent_[v] = top;
            v = next;
        }
        return top;
    }

    bool join(int u, int v) {
        u = root(u);
        v = root(v);
        if (u == v) return false;
        if (parent_[u] > parent_[v]) std::swap(u, v);
        parent_[u] += parent_[v];
        parent_[v] = u;
        return true;
    }

    bool is_root(int v) const { return parent_[v] < 0; }

private:
    std::vector<int> parent_;
};

using Mask = std::vector<unsigned char>;
using Weight = std::uint64_t;

struct Mark {
    int a = -1;
    int b = -1;
    Weight pairs = 0;
};

class FK {
public:
    FK(const Graph& graph, std::uint64_t seed)
        : graph_(graph), spin_(graph.count), cluster_(graph.count),
          opening_(graph.edge.size()), count_b_(graph.count), random_(seed),
          rhs_(graph.count), seen_(graph.count), tree_parent_(graph.count) {}

    void sweep() {
        cluster_.clear();
        for (std::size_t i = 0; i < graph_.edge.size(); ++i) {
            const auto [u, v] = graph_.edge[i];
            opening_[i] = 0;
            if (spin_[u] == spin_[v] && random_.chance(fk_cutoff)) {
                opening_[i] = cluster_.join(u, v) ? 1 : 2;
            }
        }
        // The bonds remain readable after a fresh recoloring.
        for (int i = 0; i < graph_.count; ++i) {
            if (cluster_.is_root(i)) spin_[i] = random_.bit();
        }
        for (int i = 0; i < graph_.count; ++i) spin_[i] = spin_[cluster_.root(i)];
    }

    void burn(int n) {
        for (int i = 0; i < n; ++i) sweep();
    }

    Weight pairs(int source, int target) {
        for (const int v : graph_.window[source]) count_b_[cluster_.root(v)] = 0;
        for (const int v : graph_.window[target]) count_b_[cluster_.root(v)] = 0;
        for (const int v : graph_.window[target]) ++count_b_[cluster_.root(v)];
        Weight total = 0;
        for (const int v : graph_.window[source]) total += count_b_[cluster_.root(v)];
        return total;
    }

    Mark draw_mark(int source, int target, Random& random, Weight& sweeps, Weight& weight) {
        while (true) {
            sweep();
            ++sweeps;
            const Weight total = pairs(source, target);
            weight += total;
            if (total == 0) continue;
            Weight rank = random.below(total);
            for (const int a : graph_.window[source]) {
                const int root = cluster_.root(a);
                if (rank >= static_cast<Weight>(count_b_[root])) {
                    rank -= count_b_[root];
                    continue;
                }
                for (const int b : graph_.window[target]) {
                    if (cluster_.root(b) == root && rank-- == 0) return {a, b, total};
                }
            }
            throw std::runtime_error("connected mark rank");
        }
    }

    void support(Mask& positive, Random& random, const Mark& mark = {}) {
        // Only tree components touched by marks or odd chords need a parity solve.
        std::fill(rhs_.begin(), rhs_.end(), 0);
        tree_seeds_.clear();
        if (mark.a >= 0) {
            rhs_[mark.a] ^= 1;
            rhs_[mark.b] ^= 1;
            tree_seeds_.push_back(mark.a);
        }
        for (std::size_t i = 0; i < graph_.edge.size(); ++i) {
            positive[i] = random.chance(even_cutoff);
            if (opening_[i] != 2 || !random.bit()) continue;
            positive[i] = 1;
            const auto [u, v] = graph_.edge[i];
            rhs_[u] ^= 1;
            rhs_[v] ^= 1;
            tree_seeds_.push_back(u);
        }
        ++stamp_;
        for (int seed : tree_seeds_) {
            if (seen_[seed] == stamp_) continue;
            order_.clear();
            order_.push_back(seed);
            seen_[seed] = stamp_;
            tree_parent_[seed] = {-1, -1};
            for (std::size_t i = 0; i < order_.size(); ++i) {
                const int v = order_[i];
                for (const auto [u, e] : graph_.neighbor[v]) {
                    if (e < 0 || opening_[e] != 1 || seen_[u] == stamp_) continue;
                    tree_parent_[u] = {v, e};
                    seen_[u] = stamp_;
                    order_.push_back(u);
                }
            }
            for (std::size_t i = order_.size(); i > 1; --i) {
                const int v = order_[i - 1];
                if (!rhs_[v]) continue;
                const auto [u, e] = tree_parent_[v];
                positive[e] = 1;
                rhs_[u] ^= 1;
            }
            require(!rhs_[seed], "the parity coset did not close");
        }
    }

private:
    const Graph& graph_;
    Mask spin_;
    Partition cluster_;
    Mask opening_;
    std::vector<int> count_b_;
    Random random_;
    Mask rhs_;
    std::vector<std::uint64_t> seen_;
    std::vector<Neighbor> tree_parent_;
    std::vector<int> tree_seeds_, order_;
    std::uint64_t stamp_ = 0;
};

struct BridgeReading {
    std::vector<int> sites;
    std::vector<int> edges;
};

class Traverse {
public:
    explicit Traverse(const Graph& graph)
        : graph_(graph), seen_(graph.count), order_(graph.count), low_(graph.count),
          contains_(graph.count), on_bridge_(graph.count) {}

    bool connects(const Mask& left, const Mask& right, int a, int b) {
        ++stamp_;
        queue_.clear();
        queue_.push_back(a);
        seen_[a] = stamp_;
        for (std::size_t i = 0; i < queue_.size(); ++i) {
            const int v = queue_[i];
            if (v == b) return true;
            for (const auto [u, e] : graph_.neighbor[v]) {
                if (e < 0 || seen_[u] == stamp_ || !(left[e] || right[e])) continue;
                seen_[u] = stamp_;
                queue_.push_back(u);
            }
        }
        return false;
    }

    void bridges(const Mask& left, const Mask& right, int a, int b, BridgeReading& result) {
        ++stamp_;
        int clock = 0;
        result.sites.clear();
        result.edges.clear();
        stack_.clear();
        seen_[a] = stamp_;
        order_[a] = low_[a] = ++clock;
        contains_[a] = a == b;
        stack_.push_back({a, -1, 0});
        while (!stack_.empty()) {
            auto& frame = stack_.back();
            const int v = frame.vertex;
            if (frame.next == 6) {
                const int parent_edge = frame.parent_edge;
                stack_.pop_back();
                if (stack_.empty()) break;
                const int u = stack_.back().vertex;
                low_[u] = std::min(low_[u], low_[v]);
                contains_[u] |= contains_[v];
                if (contains_[v] && low_[v] > order_[u]) {
                    result.edges.push_back(parent_edge);
                    for (const int endpoint : {u, v}) {
                        if (on_bridge_[endpoint] != stamp_) {
                            on_bridge_[endpoint] = stamp_;
                            result.sites.push_back(endpoint);
                        }
                    }
                }
                continue;
            }
            const auto [u, e] = graph_.neighbor[v][frame.next++];
            if (e < 0 || e == frame.parent_edge || !(left[e] || right[e])) continue;
            if (seen_[u] == stamp_) {
                low_[v] = std::min(low_[v], order_[u]);
                continue;
            }
            seen_[u] = stamp_;
            order_[u] = low_[u] = ++clock;
            contains_[u] = u == b;
            stack_.push_back({u, e, 0});
        }
        require(contains_[a], "source current does not connect its marks");
    }

private:
    struct Frame {
        int vertex;
        int parent_edge;
        int next;
    };

    const Graph& graph_;
    std::vector<std::uint64_t> seen_;
    std::vector<int> order_, low_;
    Mask contains_;
    std::vector<std::uint64_t> on_bridge_;
    std::vector<int> queue_;
    std::vector<Frame> stack_;
    std::uint64_t stamp_ = 0;
};

struct Encounter {
    int sites = 0;
    int core = 0;
    int edges = 0;
};

class Overlap {
public:
    explicit Overlap(const Graph& graph)
        : graph_(graph), site_(graph.count), edge_(graph.edge.size()) {}

    Encounter read(const BridgeReading& left, const BridgeReading& right) {
        ++stamp_;
        for (const int v : left.sites) site_[v] = stamp_;
        for (const int e : left.edges) edge_[e] = stamp_;
        Encounter value;
        for (const int v : right.sites) {
            if (site_[v] != stamp_) continue;
            ++value.sites;
            value.core += graph_.core[v];
        }
        for (const int e : right.edges) value.edges += edge_[e] == stamp_;
        return value;
    }

private:
    const Graph& graph_;
    std::vector<std::uint64_t> site_, edge_;
    std::uint64_t stamp_ = 0;
};

struct Reading {
    Weight scans0 = 0, scans1 = 0, mass0 = 0, mass1 = 0;
    Weight trials = 0, connected_raw = 0, possible_raw = 0, hit_raw = 0, core_raw = 0;
    long double weight = 0, weight_squared = 0, connected = 0, possible = 0;
    long double hit = 0, sites = 0, sites_squared = 0;
    long double core_hit = 0, core_sites = 0, core_squared = 0;
    long double edge_hit = 0, edges = 0;

    void print() const {
        std::cout << scans0 << ',' << scans1 << ',' << mass0 << ',' << mass1 << ','
                  << trials << ',' << connected_raw << ',' << possible_raw << ','
                  << hit_raw << ',' << core_raw << ',' << weight << ',' << weight_squared << ','
                  << connected << ',' << possible << ',' << hit << ',' << sites << ','
                  << sites_squared << ',' << core_hit << ',' << core_sites << ','
                  << core_squared << ',' << edge_hit << ',' << edges << '\n';
    }
};

void run_chain(const Graph& graph, int chain, std::uint64_t seed, int blocks, int length,
               int burn, std::vector<Reading>& result) {
    Random seed_stream(seed + static_cast<std::uint64_t>(chain));
    FK left(graph, seed_stream.next()), right(graph, seed_stream.next());
    FK vacuum_left(graph, seed_stream.next()), vacuum_right(graph, seed_stream.next());
    Random random(seed_stream.next());
    left.burn(burn);
    right.burn(burn);
    vacuum_left.burn(burn);
    vacuum_right.burn(burn);
    Weight dummy_scans = 0, dummy_mass = 0;
    for (int i = 0; i < 64; ++i) {
        left.draw_mark(0, 1, random, dummy_scans, dummy_mass);
        right.draw_mark(2, 3, random, dummy_scans, dummy_mass);
    }
    Mask source0(graph.edge.size()), source1(graph.edge.size()), empty(graph.edge.size());
    Mask neutral0(graph.edge.size()), neutral1(graph.edge.size());
    Traverse traverse(graph);
    Overlap overlap(graph);
    BridgeReading bridge0, bridge1;
    for (int block = 0; block < blocks; ++block) {
        auto& row = result[chain * blocks + block];
        for (int iter = 0; iter < length; ++iter) {
            const Mark first = left.draw_mark(0, 1, random, row.scans0, row.mass0);
            const Mark second = right.draw_mark(2, 3, random, row.scans1, row.mass1);
            const auto w = static_cast<long double>(first.pairs) * second.pairs;
            ++row.trials;
            row.weight += w;
            row.weight_squared += w * w;
            left.support(source0, random, first);
            right.support(source1, random, second);
            if (!traverse.connects(source0, source1, first.a, second.a)) continue;
            ++row.connected_raw;
            row.connected += w;
            traverse.bridges(source0, empty, first.a, first.b, bridge0);
            traverse.bridges(source1, empty, second.a, second.b, bridge1);
            if (overlap.read(bridge0, bridge1).sites == 0) continue;
            ++row.possible_raw;
            row.possible += w;
            vacuum_left.sweep();
            vacuum_right.sweep();
            vacuum_left.support(neutral0, random);
            vacuum_right.support(neutral1, random);
            traverse.bridges(source0, neutral0, first.a, first.b, bridge0);
            traverse.bridges(source1, neutral1, second.a, second.b, bridge1);
            const auto found = overlap.read(bridge0, bridge1);
            row.hit_raw += found.sites > 0;
            row.core_raw += found.core > 0;
            row.hit += w * (found.sites > 0);
            row.sites += w * found.sites;
            row.sites_squared += w * found.sites * found.sites;
            row.core_hit += w * (found.core > 0);
            row.core_sites += w * found.core;
            row.core_squared += w * found.core * found.core;
            row.edge_hit += w * (found.edges > 0);
            row.edges += w * found.edges;
        }
    }
}

int main(int argc, char** argv) {
    if (argc != 7) {
        std::cerr << "usage: thermal-hit-sample L|--tiny chains blocks length burn seed\n";
        return 2;
    }
    const int side = std::string(argv[1]) == "--tiny" ? 0 : std::stoi(argv[1]);
    const int chains = std::stoi(argv[2]);
    const int blocks = std::stoi(argv[3]);
    const int length = std::stoi(argv[4]);
    const int burn = std::stoi(argv[5]);
    const auto seed = std::stoull(argv[6]);
    require(side == 0 || (side >= 8 && side % 8 == 0), "L must be a positive multiple of 8");
    require(chains > 0 && blocks > 0 && length > 0 && burn > 0, "positive schedule");
    const Graph graph = side == 0 ? tiny() : cube(side);
    std::vector<Reading> result(chains * blocks);
    std::vector<std::thread> workers;
    for (int chain = 0; chain < chains; ++chain) {
        workers.emplace_back([&, chain] {
            run_chain(graph, chain, seed, blocks, length, burn, result);
        });
    }
    for (auto& worker : workers) worker.join();
    std::cout << "L,seed,chain,block,scans0,scans1,mass0,mass1,trials,connected_raw,"
                 "possible_raw,hit_raw,core_raw,weight,weight_squared,connected,possible,"
                 "hit,sites,sites_squared,core_hit,core_sites,core_squared,edge_hit,edges\n";
    std::cout << std::setprecision(21);
    for (int chain = 0; chain < chains; ++chain) {
        for (int block = 0; block < blocks; ++block) {
            std::cout << side << ',' << seed << ',' << chain << ',' << block << ',';
            result[chain * blocks + block].print();
        }
    }
}

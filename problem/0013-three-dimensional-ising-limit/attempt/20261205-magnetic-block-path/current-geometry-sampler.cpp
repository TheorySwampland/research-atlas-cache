#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

namespace {

using Rng = std::mt19937_64;
using Edge = std::pair<int, int>;
using Window = std::vector<std::pair<int, double>>;
constexpr std::array corners{0, 3, 5, 6};

double uniform(Rng& rng) { return static_cast<double>(rng() >> 11) * 0x1p-53; }

class Components {
public:
    explicit Components(int n) : parent(n) {}

    void reset() { std::fill(parent.begin(), parent.end(), -1); }

    int root(int a) {
        while (parent[a] >= 0) {
            if (parent[parent[a]] >= 0) parent[a] = parent[parent[a]];
            a = parent[a];
        }
        return a;
    }

    bool join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return false;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
        return true;
    }

    bool is_root(int i) const { return parent[i] < 0; }

private:
    std::vector<int> parent;
};

struct Graph {
    explicit Graph(int side, bool periodic)
        : n(side * side * side), neighbor(n), degree(n) {
        const auto site = [side](int x, int y, int z) { return (x * side + y) * side + z; };
        const auto add = [&](int a, int b) {
            edges.emplace_back(a, b);
            neighbor[a][degree[a]++] = b;
            neighbor[b][degree[b]++] = a;
        };
        auto bump = [side](int x, int bit) {
            const int d = std::abs(x - (side / 4 + bit * side / 2));
            if (6 * d >= side) return 0.;
            const double t = 6.0 * d / side;
            return std::exp(1. - 1. / (1. - t * t));
        };
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    if (periodic || x + 1 < side) add(i, site((x + 1) % side, y, z));
                    if (periodic || y + 1 < side) add(i, site(x, (y + 1) % side, z));
                    if (periodic || z + 1 < side) add(i, site(x, y, (z + 1) % side));
                    for (int k = 0; k < 4; ++k) {
                        const int c = corners[k];
                        const double w = bump(x, c >> 2) * bump(y, (c >> 1) & 1) * bump(z, c & 1);
                        if (w > 0) windows[k].emplace_back(i, w);
                    }
                }
            }
        }
        for (auto& window : windows) {
            double sum = 0;
            for (const auto& entry : window) sum += entry.second;
            for (auto& entry : window) entry.second /= sum;
        }
        const int expected = 3 * side * side * (periodic ? side : side - 1);
        if (edges.size() != static_cast<std::size_t>(expected)) throw std::runtime_error("edge count mismatch");
    }

    int n;
    std::vector<Edge> edges;
    std::vector<std::array<int, 6>> neighbor;
    std::vector<int> degree;
    std::array<Window, 4> windows;
};

struct Sources {
    double mass = 0;
    int first = -1;
    int second = -1;
};

class FKChain {
public:
    FKChain(const Graph& g, double beta, std::uint64_t seed)
        : g(g), rng(seed), cutoff(static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53)),
          component(g.n), spin(g.n), color(g.n), root_of(g.n), m_first(g.n), m_second(g.n) {
        for (auto& s : spin) s = rng() >> 63;
    }

    void sweep() {
        component.reset();
        tree.clear();
        non_tree.clear();
        for (int e = 0; e < static_cast<int>(g.edges.size()); ++e) {
            const auto [a, b] = g.edges[e];
            if (spin[a] == spin[b] && (rng() >> 11) < cutoff) {
                (component.join(a, b) ? tree : non_tree).push_back(e);
            }
        }
        for (int i = 0; i < g.n; ++i) {
            if (component.is_root(i)) color[i] = rng() >> 63;
        }
        for (int i = 0; i < g.n; ++i) {
            const int r = component.root(i);
            root_of[i] = r;
            spin[i] = color[r];
        }
    }

    Sources sources(int a, int b, Rng& current_rng) {
        const auto& wa = g.windows[a];
        const auto& wb = g.windows[b];
        std::fill(m_first.begin(), m_first.end(), 0);
        std::fill(m_second.begin(), m_second.end(), 0);
        touched.clear();
        for (const auto [i, w] : wa) {
            const int r = root_of[i];
            if (m_first[r] == 0) touched.push_back(r);
            m_first[r] += w;
        }
        for (const auto [i, w] : wb) m_second[root_of[i]] += w;

        double mass = 0;
        for (const int r : touched) mass += m_first[r] * m_second[r];
        if (mass == 0) return {};
        double u = uniform(current_rng) * mass;
        int selected = -1;
        for (const int r : touched) {
            const double weight = m_first[r] * m_second[r];
            if (weight == 0) continue;
            selected = r;
            if (u < weight) break;
            u -= weight;
        }
        if (selected < 0) throw std::runtime_error("nonzero mass has no source cluster");
        return {mass, site(wa, selected, m_first[selected], current_rng),
                      site(wb, selected, m_second[selected], current_rng)};
    }

    std::vector<int> tree;
    std::vector<int> non_tree;

private:
    const Graph& g;
    Rng rng;
    std::uint64_t cutoff;
    Components component;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> color;
    std::vector<int> root_of;
    std::vector<double> m_first;
    std::vector<double> m_second;
    std::vector<int> touched;

    int site(const Window& window, int cluster, double mass, Rng& current_rng) const {
        double u = uniform(current_rng) * mass;
        int selected = -1;
        for (const auto [i, w] : window) {
            if (root_of[i] != cluster) continue;
            selected = i;
            if (u < w) break;
            u -= w;
        }
        if (selected < 0) throw std::runtime_error("source sampling left its cluster");
        return selected;
    }
};

class Parity {
public:
    Parity(int n, const std::vector<Edge>& original)
        : edges(original), n(n), head(n), requirement(n), incoming(n) {}

    void sample(const std::vector<int>& tree, const std::vector<int>& non_tree,
                int first, int second, Rng& rng) {
        odd.clear();
        std::fill(requirement.begin(), requirement.end(), 0);
        requirement[first] ^= 1;
        requirement[second] ^= 1;
        for (const int e : non_tree) {
            if (!(rng() >> 63)) continue;
            const auto [a, b] = edges[e];
            odd.push_back(e);
            requirement[a] ^= 1;
            requirement[b] ^= 1;
        }
        build(tree);
        std::fill(incoming.begin(), incoming.end(), unseen);
        traversal.clear();
        for (int r = 0; r < n; ++r) {
            if (incoming[r] != unseen) continue;
            incoming[r] = root_marker;
            std::size_t begin = traversal.size();
            if (head[r] < 0) {
                if (requirement[r]) throw std::runtime_error("unpaired source in an isolated FK vertex");
                continue;
            }
            traversal.push_back(r);
            for (std::size_t k = begin; k < traversal.size(); ++k) {
                const int v = traversal[k];
                for (int i = head[v]; i >= 0; i = arc[i].next) {
                    const auto [to, edge, next] = arc[i];
                    if (incoming[to] != unseen) continue;
                    incoming[to] = edge;
                    traversal.push_back(to);
                }
            }
        }
        for (auto it = traversal.rbegin(); it != traversal.rend(); ++it) {
            const int v = *it;
            if (!requirement[v]) continue;
            const int e = incoming[v];
            if (e < 0) throw std::runtime_error("odd forest component has no solution");
            odd.push_back(e);
            const auto [a, b] = edges[e];
            requirement[a ^ b ^ v] ^= 1;
        }
    }

    void shortest_path(int first, int second) {
        build(odd);
        std::fill(incoming.begin(), incoming.end(), unseen);
        incoming[first] = root_marker;
        traversal.clear();
        traversal.push_back(first);
        for (std::size_t k = 0; k < traversal.size() && incoming[second] == unseen; ++k) {
            const int v = traversal[k];
            for (int i = head[v]; i >= 0; i = arc[i].next) {
                const auto [to, edge, next] = arc[i];
                if (incoming[to] != unseen) continue;
                incoming[to] = edge;
                traversal.push_back(to);
            }
        }
        if (incoming[second] == unseen) throw std::runtime_error("source pair missing in sampled parity");
        path.clear();
        int v = second;
        while (v != first) {
            path.push_back(v);
            const auto [a, b] = edges[incoming[v]];
            v = a ^ b ^ v;
        }
        path.push_back(first);
        std::reverse(path.begin(), path.end());
    }

    std::vector<int> odd;
    std::vector<int> path;

private:
    struct Arc { int to; int edge; int next; };
    static constexpr int unseen = -2;
    static constexpr int root_marker = -1;
    const std::vector<Edge>& edges;
    int n;
    std::vector<int> head;
    std::vector<unsigned char> requirement;
    std::vector<int> incoming;
    std::vector<Arc> arc;
    std::vector<int> traversal;

    void build(const std::vector<int>& active) {
        std::fill(head.begin(), head.end(), -1);
        arc.clear();
        for (const int e : active) {
            const auto [a, b] = edges[e];
            const auto add = [&](int from, int to) {
                const auto i = static_cast<int>(arc.size());
                arc.push_back({to, e, head[from]});
                head[from] = i;
            };
            add(a, b);
            add(b, a);
        }
    }
};

enum Column {
    mass_12, mass_34, mass_product, mass_product_square, valid_pair, weighted_meet, weighted_parity_meet,
    weighted_intersection, weighted_disjoint_contact, weighted_one_edge_bound, weighted_all_edges_bound,
    weighted_sampled_bridge, weighted_shared_vertices, weighted_contact_edges, weighted_path_12,
    weighted_path_34, columns
};
using Sample = std::array<double, columns>;

void json_array(std::ostream& out, const std::vector<int>& list) {
    out << '[';
    for (std::size_t i = 0; i < list.size(); ++i) {
        if (i) out << ',';
        out << list[i];
    }
    out << ']';
}

class Experiment {
public:
    Experiment(const Graph& g, double beta, std::uint64_t seed1, std::uint64_t seed2, std::uint64_t seed3)
        : g(g), first(g, beta, seed1), second(g, beta, seed2), rng(seed3),
          p_union(std::pow(std::tanh(beta), 2)), log_vacancy(std::log1p(-p_union)),
          parity1(g.n, g.edges), parity2(g.n, g.edges), united(g.n), membership(g.n) {}

    void burn() {
        first.sweep();
        second.sweep();
    }

    Sample read(std::ostream* snapshot, int draw, int quota) {
        burn();
        Sample obs{};
        const auto one = first.sources(0, 1, rng);
        const auto two = second.sources(2, 3, rng);
        obs[mass_12] = one.mass;
        obs[mass_34] = two.mass;
        const double weight = one.mass * two.mass;
        obs[mass_product] = weight;
        obs[mass_product_square] = weight * weight;
        if (weight == 0) return obs;
        obs[valid_pair] = 1;

        parity1.sample(first.tree, first.non_tree, one.first, one.second, rng);
        parity2.sample(second.tree, second.non_tree, two.first, two.second, rng);
        parity1.shortest_path(one.first, one.second);
        parity2.shortest_path(two.first, two.second);

        std::fill(membership.begin(), membership.end(), 0);
        for (const int i : parity1.path) membership[i] = 1;
        int shared = 0;
        for (const int i : parity2.path) {
            if (membership[i] == 1) ++shared;
            membership[i] |= 2;
        }
        int contacts = 0;
        if (shared == 0) {
            for (const int i : parity1.path) {
                for (int k = 0; k < g.degree[i]; ++k) {
                    contacts += membership[g.neighbor[i][k]] == 2;
                }
            }
        }

        united.reset();
        for (const int e : parity1.odd) united.join(g.edges[e].first, g.edges[e].second);
        for (const int e : parity2.odd) united.join(g.edges[e].first, g.edges[e].second);
        const bool parity_meet = united.root(one.first) == united.root(two.first);
        bool bridge = shared > 0;
        if (p_union > 0) {
            // Geometric gaps draw an independent Bernoulli bit for every
            // physical edge without visiting the edges that received zero.
            const auto gap = [&]() {
                const double value = std::log1p(-uniform(rng)) / log_vacancy;
                const auto edge_count = static_cast<double>(g.edges.size());
                return static_cast<std::size_t>(std::min(value, edge_count));
            };
            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) {
                const auto [a, b] = g.edges[e];
                united.join(a, b);
                bridge |= (membership[a] == 1 && membership[b] == 2)
                       || (membership[a] == 2 && membership[b] == 1);
            }
        }
        const bool meet = united.root(one.first) == united.root(two.first);
        if ((bridge || parity_meet) && !meet) throw std::runtime_error("geometric lower event implies full connection");
        obs[weighted_meet] = weight * meet;
        obs[weighted_parity_meet] = weight * parity_meet;
        obs[weighted_intersection] = weight * (shared > 0);
        obs[weighted_disjoint_contact] = weight * (contacts > 0);
        obs[weighted_one_edge_bound] = weight * (shared ? 1 : p_union * (contacts > 0));
        obs[weighted_all_edges_bound] = weight * (shared ? 1 : -std::expm1(contacts * log_vacancy));
        obs[weighted_sampled_bridge] = weight * bridge;
        obs[weighted_shared_vertices] = weight * shared;
        obs[weighted_contact_edges] = weight * contacts;
        obs[weighted_path_12] = weight * (parity1.path.size() - 1);
        obs[weighted_path_34] = weight * (parity2.path.size() - 1);

        if (snapshot && saved[meet] < quota) {
            ++saved[meet];
            *snapshot << "{\"draw\":" << draw << ",\"meet\":" << meet
                      << ",\"A12\":" << one.mass << ",\"A34\":" << two.mass
                      << ",\"endpoints\":[" << one.first << ',' << one.second << ','
                      << two.first << ',' << two.second << "],\"paths\":[";
            json_array(*snapshot, parity1.path);
            *snapshot << ',';
            json_array(*snapshot, parity2.path);
            *snapshot << "],\"parity_edges\":[";
            json_array(*snapshot, parity1.odd);
            *snapshot << ',';
            json_array(*snapshot, parity2.odd);
            *snapshot << "],\"fk_tree_edges\":[";
            json_array(*snapshot, first.tree);
            *snapshot << ',';
            json_array(*snapshot, second.tree);
            *snapshot << "],\"fk_non_tree_edges\":[";
            json_array(*snapshot, first.non_tree);
            *snapshot << ',';
            json_array(*snapshot, second.non_tree);
            *snapshot << "]}\n";
        }
        return obs;
    }

private:
    const Graph& g;
    FKChain first;
    FKChain second;
    Rng rng;
    double p_union;
    double log_vacancy;
    Parity parity1;
    Parity parity2;
    Components united;
    std::vector<unsigned char> membership;
    std::array<int, 2> saved{};
};

void self_test() {
    // Triangle with an extra disjoint FK cycle. Both independent cycle bits
    // must be present, even though the second component has no sources.
    const std::vector<Edge> edges{{0, 1}, {1, 2}, {0, 2}, {3, 4}, {4, 5}, {3, 5}};
    const std::vector<int> tree{0, 1, 3, 4};
    const std::vector<int> extra{2, 5};
    Parity parity(6, edges);
    std::array<int, 4> count{};
    Rng rng(13444);
    for (int i = 0; i < 4096; ++i) {
        parity.sample(tree, extra, 0, 2, rng);
        parity.shortest_path(0, 2);
        std::array<int, 6> syndrome{};
        int mask = 0;
        for (const int e : parity.odd) {
            const auto [a, b] = edges[e];
            syndrome[a] ^= 1;
            syndrome[b] ^= 1;
            if (e == 2) mask |= 1;
            if (e == 5) mask |= 2;
        }
        if (syndrome != std::array<int, 6>{1, 0, 1, 0, 0, 0} ||
            parity.path.front() != 0 || parity.path.back() != 2) {
            throw std::runtime_error("fixed-FK parity or path check failed");
        }
        ++count[mask];
    }
    for (int n : count) if (std::abs(n - 1024) > 120) throw std::runtime_error("cycle-bit check failed");
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        if (argc != 9 && argc != 11) {
            throw std::invalid_argument("expected side boundary beta seed1 seed2 current_seed burn kept [snapshots quota]");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const double beta = std::stod(argv[3]);
        const int warm = std::stoi(argv[7]);
        const int kept = std::stoi(argv[8]);
        constexpr int bins = 16;
        if (side < 8 || side > 64 || side % 4 || !std::isfinite(beta) || beta < 0 || beta > 5
            || (boundary != "free" && boundary != "periodic") || warm < 0
            || kept < bins || kept % bins) {
            throw std::invalid_argument("invalid geometry or sampling settings");
        }
        const Graph graph(side, boundary == "periodic");
        Experiment exp(graph, beta, std::stoull(argv[4]), std::stoull(argv[5]), std::stoull(argv[6]));
        int quota = 0;
        std::ofstream snapshot;
        if (argc == 11) {
            snapshot.open(argv[9]);
            snapshot.exceptions(std::ios::badbit | std::ios::failbit);
            snapshot << std::setprecision(17);
            quota = std::stoi(argv[10]);
            if (quota < 0) throw std::invalid_argument("snapshot quota must be nonnegative");
        }
        for (int i = 0; i < warm; ++i) exp.burn();
        std::cout << std::setprecision(17);
        for (int b = 0; b < bins; ++b) {
            Sample sum{};
            for (int i = 0; i < kept / bins; ++i) {
                const auto sample = exp.read(quota ? &snapshot : nullptr, b*(kept/bins)+i, quota);
                for (int j = 0; j < columns; ++j) sum[j] += sample[j];
            }
            for (int j = 0; j < columns; ++j) {
                if (j) std::cout << ' ';
                std::cout << sum[j] / (kept / bins);
            }
            std::cout << '\n';
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

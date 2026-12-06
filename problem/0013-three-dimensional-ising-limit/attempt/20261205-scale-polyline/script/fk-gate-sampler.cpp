#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array corners{0, 3, 5, 6};
constexpr std::array<std::array<int, 2>, 6> pairs{{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}};
constexpr double two_to_minus_53 = 0x1p-53;
using Neighbors = std::vector<std::array<int, 6>>;
using Occupancy = std::vector<std::uint8_t>;

enum Metric {
    mass, weight_square, available, overlap, length_one, length_two, length_three,
    left_size, right_size, both_more_than_endpoints, intersection_size,
    intersection_components, multiple_intersection, adjacent_intersection,
    one_count, two_count, three_count, multiple_one, disjoint, metric_count
};
using Metrics = std::array<double, metric_count>;

struct WindowEntry {
    int site;
    double weight;
};

class Geometry {
public:
    Geometry(int side, bool periodic)
        : side(side), volume(side * side * side), neighbor(volume), edge_id(volume) {
        for (auto& indices : edge_id) indices.fill(-1);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    const std::array xyz{x, y, z};
                    for (int direction = 0; direction < 6; ++direction) {
                        auto adjacent = xyz;
                        const int axis = direction / 2;
                        adjacent[axis] += (direction & 1) ? -1 : 1;
                        if (periodic) adjacent[axis] = (adjacent[axis] + side) % side;
                        neighbor[i][direction] = adjacent[axis] < 0 || adjacent[axis] >= side
                            ? -1 : site(adjacent[0], adjacent[1], adjacent[2]);
                    }
                    for (int mark = 0; mark < 4; ++mark) {
                        const int corner = corners[mark];
                        double weight = 1;
                        for (int axis = 0; axis < 3; ++axis) {
                            const int center = side / 4 + (side / 2) * ((corner >> (2 - axis)) & 1);
                            int distance = std::abs(xyz[axis] - center);
                            if (periodic) distance = std::min(distance, side - distance);
                            if (6 * distance >= side) {
                                weight = 0;
                                break;
                            }
                            const double r = 6.0 * distance / side;
                            weight *= std::exp(1 - 1 / (1 - r * r));
                        }
                        if (weight > 0) windows[mark].push_back({i, weight});
                    }
                }
            }
        }
        for (int i = 0; i < volume; ++i) {
            for (int direction = 0; direction < 6; direction += 2) {
                const int j = neighbor[i][direction];
                if (j < 0) continue;
                edge_id[i][direction] = edge_count;
                edge_id[j][direction ^ 1] = edge_count++;
            }
        }
        const int expected = 3 * side * side * (side - !periodic);
        if (edge_count != expected) throw std::logic_error("wrong lattice edge count");
        for (auto& window : windows) {
            double weight = 0;
            for (const auto& entry : window) weight += entry.weight;
            for (auto& entry : window) entry.weight /= weight;
        }
    }

    int side;
    int volume;
    int edge_count = 0;
    Neighbors neighbor;
    std::vector<std::array<int, 6>> edge_id;
    std::array<std::vector<WindowEntry>, 4> windows;

private:
    int site(int x, int y, int z) const { return (x * side + y) * side + z; }
};

class Lowlinks {
public:
    explicit Lowlinks(const Neighbors& neighbor)
        : neighbor_(neighbor), discovery_(neighbor.size()), low_(neighbor.size()),
          parent_(neighbor.size()), depth_(neighbor.size()), remaining_(neighbor.size()) {
        stack_.reserve(neighbor.size());
    }

    void build(const Occupancy& occupied) {
        std::fill(discovery_.begin(), discovery_.end(), -1);
        int now = 0;
        for (int root = 0; root < static_cast<int>(neighbor_.size()); ++root) {
            if (discovery_[root] >= 0) continue;
            visit(root, -1, now++, occupied);
            while (!stack_.empty()) {
                const int i = stack_.back();
                if (remaining_[i] == 0) {
                    stack_.pop_back();
                    if (parent_[i] >= 0) low_[parent_[i]] = std::min(low_[parent_[i]], low_[i]);
                    continue;
                }
                const int direction = std::countr_zero(static_cast<unsigned>(remaining_[i]));
                remaining_[i] &= remaining_[i] - 1;
                const int j = neighbor_[i][direction];
                if (j == parent_[i]) continue;
                if (discovery_[j] < 0) visit(j, i, now++, occupied);
                else low_[i] = std::min(low_[i], discovery_[j]);
            }
        }
    }

    void query(int source, int target, std::vector<int>& gate) const {
        gate.clear();
        gate.push_back(source);
        if (source == target) return;
        gate.push_back(target);
        int a = source;
        int b = target;
        int child_a = -1;
        int child_b = -1;
        while (a != b) {
            if (depth_[a] >= depth_[b]) ascend(a, child_a, gate);
            else ascend(b, child_b, gate);
        }
        if (a != source && a != target &&
            (low_[child_a] >= discovery_[a] || low_[child_b] >= discovery_[a])) {
            gate.push_back(a);
        }
    }

private:
    const Neighbors& neighbor_;
    std::vector<int> discovery_;
    std::vector<int> low_;
    std::vector<int> parent_;
    std::vector<int> depth_;
    Occupancy remaining_;
    std::vector<int> stack_;

    void visit(int i, int parent, int now, const Occupancy& occupied) {
        discovery_[i] = low_[i] = now;
        parent_[i] = parent;
        depth_[i] = parent < 0 ? 0 : depth_[parent] + 1;
        remaining_[i] = occupied[i];
        stack_.push_back(i);
    }

    void ascend(int& i, int& child, std::vector<int>& gate) const {
        if (child >= 0 && low_[child] >= discovery_[i]) gate.push_back(i);
        child = i;
        i = parent_[i];
        if (i < 0) throw std::logic_error("gate query has disconnected source pair");
    }
};

class Chain {
public:
    Chain(const Geometry& geometry, std::uint64_t seed)
        : g_(geometry), rng_(seed), spin_(g_.volume), cluster_(g_.volume),
          root_(g_.volume), sign_(g_.volume), occupied_(g_.volume), masses_(g_.volume),
          lowlinks_(g_.neighbor) {
        for (auto& spin : spin_) spin = rng_() >> 63;
        touched_.reserve(g_.volume);
    }

    void sweep() {
        std::fill(cluster_.begin(), cluster_.end(), -1);
        std::fill(occupied_.begin(), occupied_.end(), 0);
        for (int i = 0; i < g_.volume; ++i) {
            for (int direction = 0; direction < 6; direction += 2) {
                const int j = g_.neighbor[i][direction];
                if (j < 0 || spin_[i] != spin_[j] || (rng_() >> 11) >= cutoff_) continue;
                join(i, j);
                occupied_[i] |= 1u << direction;
                occupied_[j] |= 1u << (direction ^ 1);
            }
        }
        for (int i = 0; i < g_.volume; ++i) {
            if (cluster_[i] < 0) sign_[i] = rng_() >> 63;
        }
        for (int i = 0; i < g_.volume; ++i) {
            root_[i] = root(i);
            spin_[i] = sign_[root_[i]];
        }
        links_ready_ = false;
    }

    void measure() {
        for (const int i : touched_) masses_[i].fill(0);
        touched_.clear();
        for (int mark = 0; mark < 4; ++mark) {
            for (const auto [site, weight] : g_.windows[mark]) {
                const int i = root_[site];
                const auto& m = masses_[i];
                if (m[0] + m[1] + m[2] + m[3] == 0) touched_.push_back(i);
                masses_[i][mark] += weight;
            }
        }
        c.fill(0);
        double same_four = 0;
        v = 0;
        for (const int i : touched_) {
            const auto& m = masses_[i];
            same_four += m[0] * m[1] * m[2] * m[3];
            for (int p = 0; p < 6; ++p) c[p] += m[pairs[p][0]] * m[pairs[p][1]];
            for (const double x : m) v += x * x / 4;
        }
        f = c[0] * c[5] + c[1] * c[4] + c[2] * c[3] - 2 * same_four;
    }

    void gates(int pair, std::mt19937_64& draw, std::vector<int>& gate) {
        const auto [first, second] = pairs[pair];
        if (!(c[pair] > 0)) throw std::logic_error("cannot sample a disconnected window pair");
        double threshold = uniform(draw) * c[pair];
        int selected = -1;
        for (const int i : touched_) {
            const double weight = masses_[i][first] * masses_[i][second];
            if (weight == 0) continue;
            selected = i;
            threshold -= weight;
            if (threshold < 0) break;
        }
        const int a = endpoint(first, selected, draw);
        const int b = endpoint(second, selected, draw);
        if (!links_ready_) {
            lowlinks_.build(occupied_);
            links_ready_ = true;
        }
        lowlinks_.query(a, b, gate);
    }

    std::array<double, 6> c{};
    double f = 0;
    double v = 0;

private:
    const Geometry& g_;
    std::mt19937_64 rng_;
    std::vector<std::uint8_t> spin_;
    std::vector<int> cluster_;
    std::vector<int> root_;
    std::vector<std::uint8_t> sign_;
    Occupancy occupied_;
    std::vector<std::array<double, 4>> masses_;
    std::vector<int> touched_;
    Lowlinks lowlinks_;
    bool links_ready_ = false;
    const std::uint64_t cutoff_ = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);

    static double uniform(std::mt19937_64& rng) {
        return static_cast<double>(rng() >> 11) * two_to_minus_53;
    }

    int root(int i) {
        while (cluster_[i] >= 0) {
            if (cluster_[cluster_[i]] >= 0) cluster_[i] = cluster_[cluster_[i]];
            i = cluster_[i];
        }
        return i;
    }

    void join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return;
        if (cluster_[i] > cluster_[j]) std::swap(i, j);
        cluster_[i] += cluster_[j];
        cluster_[j] = i;
    }

    int endpoint(int mark, int cluster, std::mt19937_64& draw) const {
        double threshold = uniform(draw) * masses_[cluster][mark];
        int selected = -1;
        for (const auto [site, weight] : g_.windows[mark]) {
            if (root_[site] != cluster) continue;
            selected = site;
            threshold -= weight;
            if (threshold < 0) break;
        }
        if (selected < 0) throw std::logic_error("sampled a cluster without a window endpoint");
        return selected;
    }
};

class Contact {
public:
    explicit Contact(const Geometry& geometry)
        : g_(geometry), left_(g_.volume), right_(g_.volume), visited_(g_.volume), used_(g_.edge_count) {
        walk_.reserve(g_.volume);
    }

    void measure(const std::vector<int>& left, const std::vector<int>& right, double weight, Metrics& out) {
        ++stamp_;
        out[left_size] += weight * left.size();
        out[right_size] += weight * right.size();
        out[both_more_than_endpoints] += weight * (left.size() > 2 && right.size() > 2);
        for (const int i : left) left_[i] = stamp_;
        for (const int i : right) right_[i] = stamp_;
        int count = 0;
        int components = 0;
        for (const int i : left) {
            if (right_[i] != stamp_) continue;
            ++count;
            if (visited_[i] == stamp_) continue;
            ++components;
            walk_.push_back(i);
            visited_[i] = stamp_;
            while (!walk_.empty()) {
                const int j = walk_.back();
                walk_.pop_back();
                for (const int k : g_.neighbor[j]) {
                    if (k < 0 || left_[k] != stamp_ || right_[k] != stamp_ || visited_[k] == stamp_) continue;
                    walk_.push_back(k);
                    visited_[k] = stamp_;
                }
            }
        }
        if (count != 0) {
            out[overlap] += weight;
            out[intersection_size] += weight * count;
            out[intersection_components] += weight * components;
            out[multiple_intersection] += weight * (count > 1);
            out[adjacent_intersection] += weight * (count > components);
            return;
        }
        out[disjoint] += weight;

        const int first = count_one(left);
        const int second = count_two(left);
        const int third = count_three(left);
        out[one_count] += weight * first;
        out[two_count] += weight * second;
        out[three_count] += weight * third;
        out[multiple_one] += weight * (first > 1);
        const double fail_one = std::exp(first * log_fail_[0]);
        const double fail_two = std::exp(second * log_fail_[1]);
        out[length_one] -= weight * std::expm1(first * log_fail_[0]);
        out[length_two] -= weight * fail_one * std::expm1(second * log_fail_[1]);
        out[length_three] -= weight * fail_one * fail_two * std::expm1(third * log_fail_[2]);
    }

private:
    const Geometry& g_;
    std::vector<int> left_;
    std::vector<int> right_;
    std::vector<int> visited_;
    std::vector<int> used_;
    std::vector<int> walk_;
    int stamp_ = 0;
    const double q_ = std::pow(std::tanh(beta), 2);
    const std::array<double, 3> log_fail_{
        std::log1p(-q_), std::log1p(-q_ * q_), std::log1p(-q_ * q_ * q_),
    };

    bool interior(int i) const {
        return i >= 0 && left_[i] != stamp_ && right_[i] != stamp_;
    }

    int count_one(const std::vector<int>& left) {
        int count = 0;
        for (const int a : left) {
            for (int d = 0; d < 6; ++d) {
                const int b = g_.neighbor[a][d];
                if (b < 0 || right_[b] != stamp_) continue;
                used_[g_.edge_id[a][d]] = stamp_;
                ++count;
            }
        }
        return count;
    }

    int count_two(const std::vector<int>& left) {
        int count = 0;
        for (const int a : left) {
            for (int d = 0; d < 6; ++d) {
                const int i = g_.neighbor[a][d];
                if (!interior(i)) continue;
                const int ai = g_.edge_id[a][d];
                if (used_[ai] == stamp_) continue;
                for (int e = 0; e < 6; ++e) {
                    const int b = g_.neighbor[i][e];
                    if (b < 0 || right_[b] != stamp_) continue;
                    const int ib = g_.edge_id[i][e];
                    if (used_[ib] == stamp_) continue;
                    used_[ai] = used_[ib] = stamp_;
                    ++count;
                    break;
                }
            }
        }
        return count;
    }

    int count_three(const std::vector<int>& left) {
        int count = 0;
        for (const int a : left) {
            for (int d = 0; d < 6; ++d) {
                const int i = g_.neighbor[a][d];
                if (!interior(i)) continue;
                const int ai = g_.edge_id[a][d];
                if (used_[ai] == stamp_) continue;
                for (int e = 0; e < 6 && used_[ai] != stamp_; ++e) {
                    const int j = g_.neighbor[i][e];
                    if (!interior(j)) continue;
                    const int ij = g_.edge_id[i][e];
                    if (used_[ij] == stamp_) continue;
                    for (int f = 0; f < 6; ++f) {
                        const int b = g_.neighbor[j][f];
                        if (b < 0 || right_[b] != stamp_) continue;
                        const int jb = g_.edge_id[j][f];
                        if (used_[jb] == stamp_) continue;
                        used_[ai] = used_[ij] = used_[jb] = stamp_;
                        ++count;
                        break;
                    }
                }
            }
        }
        return count;
    }
};

using Summary = std::array<double, 8 + 3 * metric_count>;

void draw(Chain& a, Chain& b, std::mt19937_64& endpoint_rng, Contact& contact,
          std::vector<int>& left, std::vector<int>& right, Summary& out) {
    a.sweep();
    b.sweep();
    a.measure();
    b.measure();
    for (int i = 0; i < 6; ++i) out[i] += (a.c[i] + b.c[i]) / 2;
    out[6] += (a.f + b.f) / 2;
    out[7] += (a.v + b.v) / 2;
    for (int p = 0; p < 3; ++p) {
        Metrics result{};
        const double weight = a.c[p] * b.c[5 - p];
        if (weight > 0) {
            result[mass] = weight;
            result[weight_square] = weight * weight;
            result[available] = 1;
            a.gates(p, endpoint_rng, left);
            b.gates(5 - p, endpoint_rng, right);
            contact.measure(left, right, weight, result);
        }
        for (int i = 0; i < metric_count; ++i) out[8 + p * metric_count + i] += result[i];
    }
}

unsigned path_intersection(const Neighbors& graph, const Occupancy& edges,
                           int site, int target, unsigned used) {
    if (site == target) return used;
    unsigned intersection = 0;
    for (int direction = 0; direction < 6; ++direction) {
        if (!(edges[site] >> direction & 1u)) continue;
        const int j = graph[site][direction];
        if (used >> j & 1u) continue;
        const unsigned candidate = path_intersection(graph, edges, j, target, used | (1u << j));
        if (candidate != 0) intersection = intersection == 0 ? candidate : intersection & candidate;
    }
    return intersection;
}

bool connected(const Neighbors& graph, const Occupancy& edges, int source, int target, int deleted) {
    if (source == deleted || target == deleted) return false;
    unsigned reached = 1u << source;
    unsigned pending = reached;
    while (pending != 0) {
        const int i = std::countr_zero(pending);
        pending &= pending - 1;
        if (i == target) return true;
        for (int direction = 0; direction < 6; ++direction) {
            if (!(edges[i] >> direction & 1u)) continue;
            const int j = graph[i][direction];
            if (j == deleted || (reached >> j & 1u)) continue;
            reached |= 1u << j;
            pending |= 1u << j;
        }
    }
    return false;
}

void self_test() {
    constexpr int n = 5;
    std::vector<std::array<int, 2>> all_edges;
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) all_edges.push_back({i, j});
    }
    for (unsigned mask = 0; mask < (1u << all_edges.size()); ++mask) {
        Neighbors graph(n);
        for (auto& neighbors : graph) neighbors.fill(-1);
        Occupancy edges(n);
        std::array<int, n> degree{};
        for (std::size_t k = 0; k < all_edges.size(); ++k) {
            if (!(mask >> k & 1u)) continue;
            const auto [i, j] = all_edges[k];
            graph[i][degree[i]] = j;
            graph[j][degree[j]] = i;
            edges[i] |= 1u << degree[i]++;
            edges[j] |= 1u << degree[j]++;
        }
        Lowlinks links(graph);
        links.build(edges);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                if (!connected(graph, edges, i, j, -1)) continue;
                std::vector<int> gate;
                links.query(i, j, gate);
                unsigned observed = 0;
                unsigned deletion = 0;
                for (const int k : gate) observed |= 1u << k;
                for (int k = 0; k < n; ++k) {
                    if (!connected(graph, edges, i, j, k)) deletion |= 1u << k;
                }
                const unsigned exact = path_intersection(graph, edges, i, j, 1u << i);
                if (observed != exact || observed != deletion ||
                    static_cast<int>(gate.size()) != std::popcount(observed)) {
                    throw std::logic_error("lowlink gates disagree with deletion and simple-path enumeration");
                }
            }
        }
    }
    Geometry g(8, false);
    Contact contact(g);
    for (int distance = 1; distance <= 3; ++distance) {
        Metrics result{};
        contact.measure({0}, {distance}, 1, result);
        const double q = std::pow(std::tanh(beta), 2);
        if (std::abs(result[length_one + distance - 1] - std::pow(q, distance)) > 1e-15 ||
            result[one_count + distance - 1] != 1) {
            throw std::logic_error("short connector fixture failed");
        }
    }
}

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        if (argc != 10) {
            throw std::invalid_argument("expected side torus|free seed-a seed-b seed-source burn batches batch-size output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        const auto seed_a = std::stoull(argv[3]);
        const auto seed_b = std::stoull(argv[4]);
        const auto seed_source = std::stoull(argv[5]);
        const int burn = std::stoi(argv[6]);
        const int batches = std::stoi(argv[7]);
        const int batch_size = std::stoi(argv[8]);
        if ((side != 8 && side != 16 && side != 32) || (boundary != "torus" && boundary != "free") ||
            burn < 0 || batches < 1 || batch_size < 1 || seed_a == seed_b) {
            throw std::invalid_argument("invalid run parameters");
        }
        Geometry g(side, boundary == "torus");
        Chain a(g, seed_a);
        Chain b(g, seed_b);
        std::mt19937_64 endpoint_rng(seed_source);
        Contact contact(g);
        std::vector<int> left;
        std::vector<int> right;
        for (int i = 0; i < burn; ++i) {
            a.sweep();
            b.sweep();
        }
        std::ofstream output(argv[9], std::ios::binary);
        output.exceptions(std::ios::failbit | std::ios::badbit);
        for (int bin = 0; bin < batches; ++bin) {
            Summary totals{};
            for (int i = 0; i < batch_size; ++i) draw(a, b, endpoint_rng, contact, left, right, totals);
            output.write(reinterpret_cast<const char*>(totals.data()), totals.size() * sizeof(double));
        }
        output.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

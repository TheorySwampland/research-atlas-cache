#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <queue>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <thread>
#include <unordered_map>
#include <utility>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
const double odd_probability = std::tanh(beta);
const double fk_probability = -std::expm1(-2 * beta);
constexpr std::array<std::pair<int, int>, 6> pairs = {
    {{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}
};

void require(bool valid, const char* message) {
    if (!valid) {
        throw std::runtime_error(message);
    }
}

std::uint64_t mix(std::uint64_t x) {
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

class Random {
public:
    explicit Random(std::uint64_t seed) : engine_(seed) {}

    double uniform() { return double(engine_() >> 11) * 0x1.0p-53; }
    bool coin() { return (engine_() >> 63) != 0; }

    std::uint64_t in(std::uint64_t count) {
        const std::uint64_t threshold = -count % count;
        auto value = engine_();
        while (value < threshold) {
            value = engine_();
        }
        return value % count;
    }

private:
    std::mt19937_64 engine_;
};

class Partition {
public:
    explicit Partition(int n) : parent_(n, -1) {}

    void clear() { std::fill(parent_.begin(), parent_.end(), -1); }

    int root(int a) {
        while (parent_[a] >= 0) {
            const int b = parent_[a];
            if (parent_[b] >= 0) {
                parent_[a] = parent_[b];
            }
            a = parent_[a];
        }
        return a;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) {
            return;
        }
        if (parent_[a] > parent_[b]) {
            std::swap(a, b);
        }
        parent_[a] += parent_[b];
        parent_[b] = a;
    }

private:
    std::vector<int> parent_;
};

struct LatticeEdge {
    int a;
    int b;
    int cube;
};

class Box {
public:
    explicit Box(int side) : sites(side * side * side), incidence(sites) {
        const auto site = [side](int x, int y, int z) { return (x * side + y) * side + z; };
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int a = site(x, y, z);
                    const int cube = 4 * (x >= side / 2) + 2 * (y >= side / 2) + (z >= side / 2);
                    for (const int b : {x + 1 < side ? site(x + 1, y, z) : -1,
                                        y + 1 < side ? site(x, y + 1, z) : -1,
                                        z + 1 < side ? site(x, y, z + 1) : -1}) {
                        if (b >= 0) {
                            incidence[a].push_back(int(edges.size()));
                            incidence[b].push_back(int(edges.size()));
                            edges.push_back({a, b, cube});
                        }
                    }
                    const auto stripe = [side](int coordinate) {
                        if (coordinate >= side / 8 && coordinate < 3 * side / 8) {
                            return 0;
                        }
                        if (coordinate >= 5 * side / 8 && coordinate < 7 * side / 8) {
                            return 1;
                        }
                        return -1;
                    };
                    const int i = stripe(x);
                    const int j = stripe(y);
                    if (i >= 0 && j >= 0 && z >= 3 * side / 8 && z < 5 * side / 8) {
                        window[2 * i + j].push_back(a);
                    }
                }
            }
        }
        require(int(edges.size()) == 3 * side * side * (side - 1), "free box edge count");
    }

    int sites;
    std::vector<std::vector<int>> incidence;
    std::vector<LatticeEdge> edges;
    std::array<std::vector<int>, 4> window;
};

struct Edge {
    int a;
    int b;
    double coupling;
};

std::uint64_t key(int a, int b) {
    return (std::uint64_t(std::min(a, b)) << 32) | std::uint32_t(std::max(a, b));
}

using Bundles = std::unordered_map<std::uint64_t, int>;

int count(const Bundles& bundles, int a, int b) {
    const auto found = bundles.find(key(a, b));
    return found == bundles.end() ? 0 : found->second;
}

double edge_t(const Bundles& bundles, int a, int b) {
    return std::tanh(beta * count(bundles, a, b));
}

double attachment_probability(int even_edges) {
    return -std::expm1(even_edges * std::log1p(-odd_probability));
}

double kernel_j(double h) {
    return std::atanh(std::min(h, std::nextafter(1.0, 0.0)));
}

struct Triangle {
    double x;
    double y;
    double rho;
};

Triangle triangle(double x, double y, double rho) {
    const double denominator = 1 + x * y * rho;
    return {(x + y * rho) / denominator, (y + x * rho) / denominator,
            (rho + x * y) / denominator};
}

struct Relay {
    int site;
    double left;
    double right;
};

std::array<double, 3> relay_kernel(const Bundles& left, const Bundles& right,
                                   const std::vector<int>& candidates) {
    std::vector<Relay> relays;
    double best_one = 0;
    double parallel_j = 0;
    for (const int c : candidates) {
        const double x = edge_t(left, 0, c);
        const double y = edge_t(right, 1, c);
        if (x == 0 && y == 0) {
            continue;
        }
        best_one = std::max(best_one, x * y);
        parallel_j += kernel_j(x * y);
        relays.push_back({c, x, y});
    }
    double best_two = best_one;
    for (std::size_t i = 0; i < relays.size(); ++i) {
        const auto c = relays[i];
        for (std::size_t j = i + 1; j < relays.size(); ++j) {
            const auto d = relays[j];
            if ((c.left == 0 && d.left == 0) || (c.right == 0 && d.right == 0)) {
                continue;
            }
            // When both references are the same, this is the induced four-node graph.
            // A C-D bond is used once globally, and once per distinct physical cube.
            const auto a = triangle(c.left, d.left, edge_t(left, c.site, d.site));
            const auto b = triangle(c.right, d.right,
                                    &left == &right ? 0 : edge_t(right, c.site, d.site));
            const double joint = (a.x * b.x + a.y * b.y) / (1 + a.rho * b.rho);
            best_two = std::max(best_two, joint);
        }
    }
    return {best_one, best_two, std::tanh(parallel_j)};
}

struct Factor {
    std::vector<int> variables;
    std::vector<double> values;
};

double log_add(double x, double y) {
    return std::max(x, y) + std::log1p(std::exp(-std::abs(x - y)));
}

// Sum out the unpinned spins in min-degree order. Each table is stored up to
// an additive constant. A negative return means that the width cap was reached.
double exact_kernel(int n, const std::vector<Edge>& edges, int width_limit) {
    std::vector<std::set<int>> neighbors(n);
    std::vector<std::vector<int>> incident(n);
    std::vector<Factor> factors;
    std::vector<int> rank(n, -1);
    factors.reserve(edges.size() + n);
    const auto add_factor = [&](Factor factor) {
        for (int vertex : factor.variables) {
            incident[vertex].push_back(int(factors.size()));
        }
        factors.push_back(std::move(factor));
    };
    for (const auto [a, b, j] : edges) {
        const int u = std::min(a, b);
        const int v = std::max(a, b);
        neighbors[u].insert(v);
        neighbors[v].insert(u);
        add_factor({{u, v}, {0, -2 * j, -2 * j, 0}});
    }
    using Priority = std::pair<int, int>;
    std::priority_queue<Priority, std::vector<Priority>, std::greater<>> order;
    for (int v = 2; v < n; ++v) {
        order.push({int(neighbors[v].size()), v});
    }
    while (!order.empty()) {
        const auto [degree, v] = order.top();
        order.pop();
        if (degree != int(neighbors[v].size()) || rank[v] == -2) {
            continue;
        }
        if (degree > width_limit) {
            return -1;
        }
        std::vector<int> scope(neighbors[v].begin(), neighbors[v].end());
        for (int j = 0; j < degree; ++j) {
            rank[scope[j]] = j;
        }
        for (int u : scope) {
            neighbors[u].erase(v);
            for (int w : scope) {
                if (u != w) {
                    neighbors[u].insert(w);
                }
            }
            if (u >= 2) {
                order.push({int(neighbors[u].size()), u});
            }
        }
        std::vector<double> up(1U << degree, 0);
        std::vector<double> down(up.size(), 0);
        for (int id : incident[v]) {
            auto& factor = factors[id];
            if (factor.variables.empty()) {
                continue;
            }
            unsigned v_bit = 0;
            std::vector<std::pair<unsigned, unsigned>> projection;
            for (std::size_t j = 0; j < factor.variables.size(); ++j) {
                const auto w = factor.variables[j];
                if (w == v) {
                    v_bit = 1U << j;
                } else {
                    projection.push_back({1U << rank[w], 1U << j});
                }
            }
            require(v_bit != 0, "factor missing eliminated vertex");
            for (unsigned mask = 0; mask < up.size(); ++mask) {
                unsigned index = 0;
                for (const auto [from, to] : projection) {
                    if (mask & from) {
                        index |= to;
                    }
                }
                up[mask] += factor.values[index];
                down[mask] += factor.values[index | v_bit];
            }
            factor.variables.clear();
            factor.values.clear();
        }
        if (degree > 0) {
            const double offset = log_add(up[0], down[0]);
            for (std::size_t j = 0; j < up.size(); ++j) {
                up[j] = log_add(up[j], down[j]) - offset;
            }
            add_factor({std::move(scope), std::move(up)});
        }
        rank[v] = -2;
    }
    double log_ratio = 0;
    for (const auto& factor : factors) {
        if (factor.variables.size() == 2 && factor.variables[0] == 0 && factor.variables[1] == 1) {
            log_ratio += factor.values[0] - factor.values[2];
        }
    }
    return std::tanh(log_ratio / 2);
}

// The two chains sandwich a stationary FK chain at every fixed update time.
std::pair<double, double> full_bracket(int n, const std::vector<Edge>& edges,
                                       Random& random, int sweeps) {
    std::vector<std::vector<std::pair<int, int>>> adjacency(n);
    std::vector<double> low_threshold, high_threshold;
    for (int e = 0; e < int(edges.size()); ++e) {
        const auto [a, b, j] = edges[e];
        adjacency[a].push_back({b, e});
        adjacency[b].push_back({a, e});
        low_threshold.push_back(std::tanh(j));
        high_threshold.push_back(-std::expm1(-2 * j));
    }
    std::vector<unsigned char> lower(edges.size(), 0), upper(edges.size(), 1);
    std::vector<int> seen(n, -1), pending;
    int search = 0;
    const auto connected = [&](const auto& state, int a, int b, int skip) {
        seen[a] = search++;
        const int stamp = seen[a];
        pending.clear();
        pending.push_back(a);
        while (!pending.empty()) {
            const int v = pending.back();
            pending.pop_back();
            for (const auto [w, e] : adjacency[v]) {
                if (e == skip || !state[e] || seen[w] == stamp) {
                    continue;
                }
                if (w == b) {
                    return true;
                }
                seen[w] = stamp;
                pending.push_back(w);
            }
        }
        return false;
    };
    for (int sweep = 0; sweep < sweeps; ++sweep) {
        for (int e = 0; e < int(edges.size()); ++e) {
            const double u = random.uniform();
            if (u < low_threshold[e]) {
                lower[e] = upper[e] = 1;
            } else if (u >= high_threshold[e]) {
                lower[e] = upper[e] = 0;
            } else {
                const auto [a, b, j] = edges[e];
                lower[e] = connected(lower, a, b, e);
                upper[e] = lower[e] || connected(upper, a, b, e);
            }
        }
    }
    return {connected(lower, 0, 1, -1), connected(upper, 0, 1, -1)};
}

struct Reading {
    std::array<double, 6> pair{};
    std::array<double, 3> pair_products{};
    double variance = 0;
    double four = 0;
    double split = 0;
    double direct = 0;
    double one = 0;
    double two = 0;
    double parallel = 0;
    double block_one = 0;
    double block_two = 0;
    double trace = 0;
    double full_lower = 0;
    double full_upper = 0;
    double exact_weight = 0;
    double full_certified = 0;
    std::array<double, 4> distance{};
    std::uint64_t splits = 0;
    std::uint64_t exact = 0;
    std::uint64_t checked = 0;
    double inverse_two = 0;
    double inverse_certified = 0;
    double inverse_lower = 0;
    double inverse_upper = 0;
    double reweighted_exact = 0;
    double weight = 0;
    double weight_squared = 0;
    double attachment_product = 0;
    std::array<double, 3> on_path{};

    Reading& operator+=(const Reading& x) {
        for (std::size_t i = 0; i < pair.size(); ++i) {
            pair[i] += x.pair[i];
        }
        for (std::size_t i = 0; i < pair_products.size(); ++i) {
            pair_products[i] += x.pair_products[i];
        }
        variance += x.variance;
        four += x.four;
        split += x.split;
        direct += x.direct;
        one += x.one;
        two += x.two;
        parallel += x.parallel;
        block_one += x.block_one;
        block_two += x.block_two;
        trace += x.trace;
        full_lower += x.full_lower;
        full_upper += x.full_upper;
        exact_weight += x.exact_weight;
        full_certified += x.full_certified;
        for (std::size_t i = 0; i < distance.size(); ++i) {
            distance[i] += x.distance[i];
        }
        splits += x.splits;
        exact += x.exact;
        checked += x.checked;
        inverse_two += x.inverse_two;
        inverse_certified += x.inverse_certified;
        inverse_lower += x.inverse_lower;
        inverse_upper += x.inverse_upper;
        reweighted_exact += x.reweighted_exact;
        weight += x.weight;
        weight_squared += x.weight_squared;
        attachment_product += x.attachment_product;
        for (std::size_t i = 0; i < on_path.size(); ++i) {
            on_path[i] += x.on_path[i];
        }
        return *this;
    }

    void print() const {
        for (const double value : pair) {
            std::cout << ',' << value;
        }
        for (const double value : pair_products) {
            std::cout << ',' << value;
        }
        for (const double value : {variance, four, split, direct, one, two, parallel, block_one,
                                    block_two, trace, full_lower, full_upper, exact_weight, full_certified}) {
            std::cout << ',' << value;
        }
        for (const double value : distance) {
            std::cout << ',' << value;
        }
        std::cout << ',' << splits << ',' << exact << ',' << checked;
        for (const double value : {inverse_two, inverse_certified, inverse_lower, inverse_upper,
                                   reweighted_exact, weight, weight_squared, attachment_product,
                                   on_path[0], on_path[1], on_path[2]}) {
            std::cout << ',' << value;
        }
    }
};

class Sampler {
public:
    Sampler(const Box& box, std::uint64_t seed, int width)
        : box_(box), width_(width), spin_random_(mix(seed)), route_random_(mix(seed + 1)),
          fk_random_(mix(seed + 2)), base_(box.sites), remaining_(box.sites),
          spin_(box.sites), color_(box.sites), open_(box.edges.size()),
          odd_(box.edges.size()), retired_(box.edges.size()), parent_edge_(box.sites),
          parity_(box.sites), labels_(box.sites), mass_(box.sites) {
        for (auto& spin : spin_) {
            spin = spin_random_.coin();
        }
    }

    void sweep() {
        base_.clear();
        for (std::size_t i = 0; i < box_.edges.size(); ++i) {
            const auto [a, b, cube] = box_.edges[i];
            open_[i] = spin_[a] == spin_[b] && spin_random_.uniform() < fk_probability;
            if (open_[i]) {
                base_.join(a, b);
            }
        }
        std::fill(color_.begin(), color_.end(), 0);
        for (int site = 0; site < box_.sites; ++site) {
            auto& color = color_[base_.root(site)];
            if (!color) {
                color = 1 + spin_random_.coin();
            }
            spin_[site] = color - 1;
        }
    }

    Reading measure() {
        Reading score;
        std::fill(mass_.begin(), mass_.end(), std::array<int, 4>{});
        active_.clear();
        for (int i = 0; i < 4; ++i) {
            for (const int v : box_.window[i]) {
                const int root = base_.root(v);
                auto& w = mass_[root];
                if (w[0] + w[1] + w[2] + w[3] == 0) {
                    active_.push_back(root);
                }
                ++w[i];
            }
        }
        std::uint64_t same_weight = 0;
        for (const int root : active_) {
            const auto& w = mass_[root];
            const double m = w[0] + w[1] + w[2] + w[3];
            score.variance += m * m;
            for (std::size_t j = 0; j < pairs.size(); ++j) {
                const auto [a, b] = pairs[j];
                score.pair[j] += double(w[a]) * w[b];
            }
            same_weight += std::uint64_t(w[0]) * w[1] * w[2] * w[3];
        }
        for (int i = 0; i < 3; ++i) {
            score.pair_products[i] = score.pair[i] * score.pair[5 - i];
        }
        score.four = double(same_weight);
        if (same_weight == 0) {
            return score;
        }

        auto draw = route_random_.in(same_weight);
        int selected = -1;
        for (int root : active_) {
            const auto& w = mass_[root];
            const auto weight = std::uint64_t(w[0]) * w[1] * w[2] * w[3];
            if (draw < weight) {
                selected = root;
                break;
            }
            draw -= weight;
        }
        require(selected >= 0, "cluster selection");
        std::array<int, 4> marks{-1, -1, -1, -1};
        for (int k = 0; k < 4; ++k) {
            auto pick = route_random_.in(mass_[selected][k]);
            for (const int v : box_.window[k]) {
                if (base_.root(v) == selected && pick-- == 0) {
                    marks[k] = v;
                    break;
                }
            }
            require(marks[k] >= 0, "mark selection");
        }
        const int target = 1 + int(route_random_.in(3));
        const int c = marks[target % 3 + 1];
        const int d = marks[(target + 1) % 3 + 1];
        draw_coset(marks[0], marks[target]);
        exhaust(marks[0], marks[target]);
        remaining_.clear();
        for (std::size_t i = 0; i < open_.size(); ++i) {
            if (open_[i] && !retired_[i]) {
                const auto edge = box_.edges[i];
                remaining_.join(edge.a, edge.b);
            }
        }
        const int a = remaining_.root(c);
        const int b = remaining_.root(d);
        score.checked = 1;
        if (a == b) {
            return score;
        }

        score.split = score.four;
        score.splits = 1;
        std::fill(labels_.begin(), labels_.end(), -1);
        labels_[a] = 0;
        labels_[b] = 1;
        int distinct = 2;
        const auto label = [&](int site) {
            auto& id = labels_[remaining_.root(site)];
            if (id == -1) {
                id = distinct++;
            }
            return id;
        };
        Bundles all;
        std::array<Bundles, 8> cubes;
        std::vector<int> candidates;
        std::array<bool, 2> on_path{};
        std::array<int, 2> even_contacts{};
        const auto mark_tip = [&](int label) {
            if (label < 2) {
                on_path[label] = true;
            }
        };
        int previous_terminal = -1;
        double segment = 1;
        double trace_j = 0;
        const auto visit = [&](int v, double step) {
            segment *= step;
            if (v >= 2) {
                return;
            }
            if (previous_terminal >= 0 && previous_terminal != v) {
                trace_j += kernel_j(segment);
            }
            previous_terminal = v;
            segment = 1;
        };
        const double half_odd = std::tanh(beta / 2);
        int tip = marks[0];
        visit(label(tip), 1);
        mark_tip(label(tip));
        for (const int index : report_) {
            const auto [u, v, cube] = box_.edges[index];
            const int other = (tip == u ? v : u);
            const int i = label(tip);
            const int j = label(other);
            if (i != j) {
                ++all[key(i, j)];
                ++cubes[cube][key(i, j)];
                if (std::min(i, j) < 2 && std::max(i, j) >= 2) {
                    candidates.push_back(std::max(i, j));
                }
            }
            if (odd_[index]) {
                visit(j, odd_probability);
                mark_tip(j);
                tip = other;
            } else {
                if (j < 2 && i != j) {
                    ++even_contacts[j];
                }
                visit(j, half_odd);
                visit(i, half_odd);
            }
        }
        std::sort(candidates.begin(), candidates.end());
        candidates.erase(std::unique(candidates.begin(), candidates.end()), candidates.end());

        const double direct = beta * count(all, 0, 1);
        const auto global = relay_kernel(all, all, candidates);
        double block_one = 0;
        double block_two = 0;
        for (int axis : {1, 2, 4}) {
            double one_j = 0;
            double two_j = 0;
            for (int i = 0; i < int(cubes.size()); ++i) {
                if (i & axis) {
                    continue;
                }
                const int j = i | axis;
                const auto forward = relay_kernel(cubes[i], cubes[j], candidates);
                const auto backward = relay_kernel(cubes[j], cubes[i], candidates);
                one_j += kernel_j(std::max(forward[0], backward[0]));
                two_j += kernel_j(std::max(forward[1], backward[1]));
            }
            block_one = std::max(block_one, one_j);
            block_two = std::max(block_two, two_j);
        }
        score.direct = std::tanh(direct);
        score.one = std::tanh(direct + kernel_j(global[0]));
        score.two = std::tanh(direct + kernel_j(global[1]));
        score.parallel = std::tanh(direct + kernel_j(global[2]));
        score.block_one = std::tanh(direct + block_one);
        score.block_two = std::tanh(direct + block_two);
        score.trace = std::tanh(trace_j);
        const double known = std::max({score.parallel, score.two, score.block_two, score.trace});

        std::vector<Edge> edges;
        edges.reserve(all.size());
        for (const auto [ends, multiplicity] : all) {
            edges.push_back({int(ends >> 32), int(std::uint32_t(ends)), beta * multiplicity});
        }
        std::sort(edges.begin(), edges.end(), [](const auto& u, const auto& v) {
            return std::pair{u.a, u.b} < std::pair{v.a, v.b};
        });
        std::vector<std::vector<int>> adjacency(distinct);
        for (const auto& edge : edges) {
            adjacency[edge.a].push_back(edge.b);
            adjacency[edge.b].push_back(edge.a);
        }
        std::vector<int> distance(distinct, -1), queue{0};
        distance[0] = 0;
        for (std::size_t i = 0; i < queue.size() && distance[1] == -1; ++i) {
            for (const int next : adjacency[queue[i]]) {
                if (distance[next] == -1) {
                    distance[next] = distance[queue[i]] + 1;
                    queue.push_back(next);
                }
            }
        }
        require(distance[1] >= 1, "quotient did not reconnect original FK cluster");
        score.distance[std::min(distance[1], 4) - 1] = score.split;

        const double exact = exact_kernel(distinct, edges, width_);
        if (exact >= 0) {
            require(exact + 1e-11 >= known, "full quotient below a submodel");
            score.full_lower = score.full_upper = exact;
            score.full_certified = score.split * exact;
            score.exact_weight = score.split;
            score.exact = 1;
        } else {
            const auto [lo, hi] = full_bracket(distinct, edges, fk_random_, 32);
            score.full_certified = score.split * known;
            score.full_lower = lo;
            score.full_upper = hi;
        }
        // Undo the two independent attachments of off-path residue clusters.
        const double sa = on_path[0] ? 1 : attachment_probability(even_contacts[0]);
        const double sb = on_path[1] ? 1 : attachment_probability(even_contacts[1]);
        require(sa >= odd_probability && sb >= odd_probability, "separate original clusters must attach");
        const double attachment = sa * sb;
        score.weight = score.split / attachment;
        score.weight_squared = score.weight * score.weight;
        score.attachment_product = score.split * attachment;
        score.on_path[int(on_path[0]) + int(on_path[1])] = score.split;
        score.inverse_two = score.weight * score.two;
        score.inverse_certified = score.full_certified / attachment;
        score.inverse_lower = score.weight * score.full_lower;
        score.inverse_upper = score.weight * score.full_upper;
        score.reweighted_exact = score.exact_weight / attachment;
        for (double* kernel : {&score.direct, &score.one, &score.two, &score.parallel,
                               &score.block_one, &score.block_two, &score.trace,
                               &score.full_lower, &score.full_upper}) {
            *kernel *= score.split;
        }
        return score;
    }

private:
    void draw_coset(int a, int b) {
        std::fill(parent_edge_.begin(), parent_edge_.end(), -1);
        std::fill(parity_.begin(), parity_.end(), 0);
        std::fill(odd_.begin(), odd_.end(), 0);
        visited_.clear();
        visited_.push_back(a);
        parent_edge_[a] = -2;
        parity_[a] = parity_[b] = 1;
        for (std::size_t j = 0; j < visited_.size(); ++j) {
            const int v = visited_[j];
            for (const int i : box_.incidence[v]) {
                if (!open_[i]) {
                    continue;
                }
                const auto edge = box_.edges[i];
                const int u = edge.a == v ? edge.b : edge.a;
                if (parent_edge_[u] == -1) {
                    parent_edge_[u] = i;
                    visited_.push_back(u);
                }
            }
        }
        require(parent_edge_[b] != -1, "target outside original FK cluster");
        for (const int v : visited_) {
            for (const int i : box_.incidence[v]) {
                const auto edge = box_.edges[i];
                if (open_[i] && edge.a == v && parent_edge_[v] != i && parent_edge_[edge.b] != i) {
                    const bool bit = route_random_.coin();
                    odd_[i] = bit;
                    parity_[v] ^= bit;
                    parity_[edge.b] ^= bit;
                }
            }
        }
        for (auto i = visited_.rbegin(); i != visited_.rend() - 1; ++i) {
            const int v = *i;
            const int e = parent_edge_[v];
            const auto edge = box_.edges[e];
            const int u = edge.a == v ? edge.b : edge.a;
            odd_[e] = parity_[v];
            parity_[u] ^= parity_[v];
        }
        require(!parity_[a], "bad odd coset");
    }

    void exhaust(int a, int b) {
        std::fill(retired_.begin(), retired_.end(), 0);
        report_.clear();
        int tip = a;
        for (;;) {
            const auto& incident = box_.incidence[tip];
            const auto next = std::find_if(incident.begin(), incident.end(),
                                           [&](int index) { return !retired_[index]; });
            if (next == incident.end()) {
                break;
            }
            const int e = *next;
            retired_[e] = 1;
            report_.push_back(e);
            const auto edge = box_.edges[e];
            if (odd_[e]) {
                tip = edge.a == tip ? edge.b : edge.a;
            }
        }
        require(tip == b, "exhausted tip is not the target");
    }

    const Box& box_;
    int width_;
    Random spin_random_, route_random_, fk_random_;
    Partition base_, remaining_;
    std::vector<unsigned char> spin_, color_, open_, odd_, retired_;
    std::vector<int> parent_edge_;
    std::vector<unsigned char> parity_;
    std::vector<int> labels_;
    std::vector<std::array<int, 4>> mass_;
    std::vector<int> active_, visited_, report_;
};

double enumerated_kernel(int n, const std::vector<Edge>& edges) {
    double mass = 0;
    double correlation = 0;
    for (unsigned spin = 0; spin < (1U << n); ++spin) {
        const auto product = [spin](int a, int b) { return ((spin >> a ^ spin >> b) & 1U) ? -1 : 1; };
        double energy = 0;
        for (const auto [a, b, coupling] : edges) {
            energy += coupling * product(a, b);
        }
        const double weight = std::exp(energy);
        mass += weight;
        correlation += weight * product(0, 1);
    }
    return correlation / mass;
}

void check() {
    require(attachment_probability(0) == 0
            && std::abs(attachment_probability(1) - odd_probability) < 1e-15
            && std::abs(attachment_probability(2)
                        - odd_probability * (2 - odd_probability)) < 1e-15,
            "independent attachments from parallel even keys");
    Random random(405201);
    for (int n = 2; n <= 10; ++n) {
        for (int sample = 0; sample < 16; ++sample) {
            std::vector<Edge> edges;
            for (int a = 0; a < n; ++a) {
                for (int b = a + 1; b < n; ++b) {
                    if (random.coin()) {
                        edges.push_back({a, b, beta * (1 + double(random.in(7)))});
                    }
                }
            }
            require(std::abs(exact_kernel(n, edges, n) - enumerated_kernel(n, edges)) < 1e-12,
                    "quotient elimination differs from spin enumeration");
        }
    }
    const Bundles left{{key(0, 2), 2}, {key(0, 3), 1}, {key(2, 3), 3}};
    const Bundles right{{key(1, 2), 3}, {key(1, 3), 2}, {key(2, 3), 1}};
    const std::vector<Edge> joined{{0, 2, 2 * beta}, {0, 3, beta}, {1, 2, 3 * beta},
                                   {1, 3, 2 * beta}, {2, 3, 4 * beta}};
    const auto result = relay_kernel(left, right, {2, 3});
    const double parallel = std::tanh(kernel_j(std::tanh(2 * beta) * std::tanh(3 * beta))
                                      + kernel_j(odd_probability * std::tanh(2 * beta)));
    require(std::abs(result[1] - enumerated_kernel(4, joined)) < 1e-12, "two-relay formula");
    require(std::abs(result[2] - parallel) < 1e-12, "parallel one-relay formula");
    double sampled = 0;
    for (int i = 0; i < 2000; ++i) {
        const auto [lo, hi] = full_bracket(4, joined, random, 32);
        require(lo == hi, "small quotient failed to couple");
        sampled += lo;
    }
    require(std::abs(sampled / 2000 - result[1]) < 0.04, "FK quotient and spin mismatch");
    std::cout << "checked exact elimination, one/two relay, and FK recovery\n";
}

void run(int side, int chains, int blocks, int length, int burn,
         std::uint64_t seed, int width) {
    const Box box(side);
    std::vector<Reading> output(chains * blocks);
    std::vector<std::jthread> threads;
    for (int c = 0; c < chains; ++c) {
        threads.emplace_back([&, c] {
            Sampler sampler(box, mix(seed + 3 * std::uint64_t(c)), width);
            for (int i = 0; i < burn; ++i) {
                sampler.sweep();
            }
            for (int k = 0; k < blocks; ++k) {
                Reading local;
                for (int i = 0; i < length; ++i) {
                    sampler.sweep();
                    local += sampler.measure();
                }
                output[c * blocks + k] = local;
            }
        });
    }
    threads.clear();
    std::cout << "L,seed,chain,block,sweeps,Y01,Y02,Y03,Y12,Y13,Y23,Y01_Y23,Y02_Y13,Y03_Y12,"
                 "V,four,split,direct,one,two,parallel,block_one,block_two,trace,full_lower,full_upper,"
                 "exact_weight,full_certified,distance1,distance2,distance3,distance4p,splits,exact,checked,"
                 "inverse_two,inverse_certified,inverse_lower,inverse_upper,reweighted_exact,"
                 "weight,weight_squared,attachment_product,on_path0,on_path1,on_path2\n";
    std::cout << std::setprecision(17);
    for (int c = 0; c < chains; ++c) {
        for (int k = 0; k < blocks; ++k) {
            std::cout << side << ',' << seed << ',' << c << ',' << k << ',' << length;
            output[c * blocks + k].print();
            std::cout << '\n';
        }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string(argv[1]) == "--check") {
            check();
            return 0;
        }
        require(argc == 8, "usage: relay-sample --check | <L> <chains> <blocks> <length> <burn> <seed> <width>");
        const int side = std::stoi(argv[1]);
        const int chains = std::stoi(argv[2]);
        const int blocks = std::stoi(argv[3]);
        const int length = std::stoi(argv[4]);
        const int burn = std::stoi(argv[5]);
        const auto seed = std::stoull(argv[6]);
        const int width = std::stoi(argv[7]);
        require(side >= 8 && side <= 64 && side % 8 == 0, "L must be a multiple of eight in [8,64]");
        require(chains >= 1 && blocks >= 1 && length >= 1 && burn >= 0, "invalid run length");
        require(width >= 0 && width <= 16, "width cap outside [0,16]");
        run(side, chains, blocks, length, burn, seed, width);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

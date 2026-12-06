// Protected point windows on the 2x2x2 periodic Ising graph.
// Compile with clang++ -O3 -std=c++17 script/seam-window-squared-bond.cpp.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main seam_balance_arm_scalar_main
#include "seam-balance-arm.cpp"
#undef main
#pragma GCC diagnostic pop
#include <optional>

namespace {

constexpr int cube_sites = 8;
constexpr int protected_depth = 4;
constexpr int chain_stage = 5;
constexpr std::array<int, cube_sites> order{1, 2, 4, 7, 3, 5, 6, 0};
constexpr std::array<std::array<int, 2>, 6> pairs{{
    {0, 1}, {2, 3}, {0, 2}, {1, 3}, {0, 3}, {1, 2}
}};
using PairValues = std::array<double, pairs.size()>;
using Connectivity = std::array<std::array<Sum, 4>, 4>;
using ForcedMass = std::array<Sum, pairs.size() / 2>;
using Adjacency = std::array<unsigned, cube_sites>;

struct Edge {
    int x;
    int y;
    double p;
};

struct PairOverlap {
    Sum mean_m;
    Sum mean_mass_squared_overlap;
    Sum tilted_information;
    Sum tilted_overlap;
    Sum direct_group_k;
    double max_overlap_error = 0;
};

struct Stage {
    int branches = 0;
    Sum mass;
    Sum bound;
    Sum mixed_k;
    Sum budget;
    Sum sum_budget;
    Sum scalar_k;
    double min_gap = std::numeric_limits<double>::infinity();
    double variance_error = 0;
    Sum forced_bound;
    int tree_branches = 0;
    Sum tree_mass;
    Sum tree_old_bound;
    Sum tree_forced_bound;
    Sum tree_mixed_k;
    PairOverlap pair_overlap;
};

struct Bounds {
    double old_bound = 0;
    double forced_bound = 0;
    bool tree = false;
};

struct Observation {
    PairValues pair;
    Moment scalar;
    double mixed_k;
};

struct Moves {
    int tried = 0;
    int accepted = 0;
    int degenerate = 0;
    int degenerate_accepted = 0;
    int calibration_fallback = 0;
    int hard_fallback = 0;
    int square_fallback = 0;
    Sum tried_mass;
    Sum accepted_mass;
    double min_square_margin = std::numeric_limits<double>::infinity();
    double min_connectivity_gain = std::numeric_limits<double>::infinity();
};

struct ProtectedProbe {
    const Probe cube{true};
    const bool use_certified;
    const bool use_forced;
    const bool use_pair_overlap;
    std::array<int, cube_sites> position{};
    std::array<Stage, chain_stage + 1> stages{};
    std::array<Moves, chain_stage + 1> moves{};
    PairValues original_pair{};
    double raw_variance = 0;
    double original_mixed_k = 0;
    double original_scalar_k = 0;

    ProtectedProbe(bool use_certified, bool use_forced, bool use_pair_overlap)
        : use_certified(use_certified), use_forced(use_forced), use_pair_overlap(use_pair_overlap) {
        for (int i = 0; i < cube_sites; ++i) position[order[i]] = i;
    }

    int spin(int configuration, int vertex, int depth) const {
        return 1 - 2 * ((configuration >> (position[vertex] - depth)) & 1);
    }

    double squared_sum(int configuration, int depth) const {
        int magnetization = 0;
        for (int p : cube.probes) magnetization += spin(configuration, p, depth);
        return magnetization * magnetization;
    }

    State native(double beta) const {
        State state = cube.native(beta);
        const std::vector<double> original_order = state.law;
        // The original scalar probe uses a different bit order with the same fixed spin.
        for (int c = 0; c < int(state.law.size()); ++c) {
            int original_c = 0;
            for (int vertex = 0; vertex < cube_sites; ++vertex) {
                original_c |= ((1 - spin(c, vertex, 0)) / 2) << cube.position[vertex];
            }
            state.law[c] = original_order[original_c];
        }
        return state;
    }

    Observation moments(const State& state, int depth) const {
        std::array<Sum, pairs.size()> pair_sum{};
        Sum fourth_product;
        Sum v;
        Sum fourth;
        for (int c = 0; c < int(state.law.size()); ++c) {
            std::array<int, 4> marked{};
            for (size_t i = 0; i < marked.size(); ++i) marked[i] = spin(c, cube.probes[i], depth);
            const double weight = state.law[c];
            const double y2 = squared_sum(c, depth);
            v.add(weight * y2);
            fourth.add(weight * y2 * y2);
            fourth_product.add(weight * marked[0] * marked[1] * marked[2] * marked[3]);
            for (size_t i = 0; i < pairs.size(); ++i) {
                pair_sum[i].add(weight * marked[pairs[i][0]] * marked[pairs[i][1]]);
            }
        }
        PairValues pair{};
        for (size_t i = 0; i < pair.size(); ++i) pair[i] = pair_sum[i].value;
        const double mixed_k = pair[0] * pair[1] + pair[2] * pair[3] + pair[4] * pair[5]
                             - fourth_product.value;
        return {pair, {double(v.value), double(fourth.value)}, mixed_k};
    }

    static int find(const std::array<int, cube_sites>& root, int v) {
        while (root[v] != v) v = root[v];
        return v;
    }

    static unsigned bit(int v) { return 1U << v; }

    static Adjacency quotient_graph(const std::vector<Edge>& edges,
                                    const std::array<int, cube_sites>& root) {
        Adjacency graph{};
        for (const Edge& edge : edges) {
            const int x = find(root, edge.x);
            const int y = find(root, edge.y);
            if (x == y) continue;
            graph[x] |= bit(y);
            graph[y] |= bit(x);
        }
        return graph;
    }

    static unsigned reachable(const Adjacency& graph, int source, unsigned blocked) {
        unsigned seen = 0;
        for (unsigned frontier = bit(source) & ~blocked; frontier != 0;) {
            seen |= frontier;
            unsigned neighbors = 0;
            for (int v = 0; v < cube_sites; ++v) {
                if (frontier & bit(v)) neighbors |= graph[v];
            }
            frontier = neighbors & ~(seen | blocked);
        }
        return seen;
    }

    static bool disjoint_paths(const Adjacency& graph, int a, int b, int s, int t,
                               unsigned first_path) {
        if (a == b) return reachable(graph, s, first_path) & bit(t);
        // The first route may never use either endpoint of the second route.
        const unsigned choices = graph[a] & ~(first_path | bit(s) | bit(t));
        for (int v = 0; v < cube_sites; ++v) {
            if (choices & bit(v) && disjoint_paths(graph, v, b, s, t, first_path | bit(v))) {
                return true;
            }
        }
        return false;
    }

    void record_forced(const std::vector<Edge>& edges, double mass,
                       const std::array<int, cube_sites>& root, ForcedMass& forced) const {
        const Adjacency graph = quotient_graph(edges, root);
        std::array<int, 4> source{};
        for (size_t i = 0; i < source.size(); ++i) source[i] = find(root, cube.probes[i]);
        for (size_t i = 0; i < pairs.size(); i += 2) {
            const auto [first, second] = pairs[i];
            const auto [third, fourth] = pairs[i + 1];
            const int a = source[first], b = source[second], s = source[third], t = source[fourth];
            // Sharing a vertex across pairs forces a meeting. Within one pair a
            // merged source is a valid length-zero route and still occupies its vertex.
            const bool shared = (bit(a) | bit(b)) & (bit(s) | bit(t));
            if (shared || !disjoint_paths(graph, a, b, s, t, bit(a))) forced[i / 2].add(mass);
        }
    }

    void enumerate(const std::vector<Edge>& edges, size_t i, double mass,
                   const std::array<int, cube_sites>& root, Connectivity& pi, ForcedMass* forced) const {
        if (i == edges.size()) {
            for (const auto& pair : pairs) {
                const int a = pair[0];
                const int b = pair[1];
                if (find(root, cube.probes[a]) == find(root, cube.probes[b])) {
                    pi[a][b].add(mass);
                }
            }
            if (forced) record_forced(edges, mass, root, *forced);
            return;
        }
        const auto& edge = edges[i];
        const int x = find(root, edge.x);
        const int y = find(root, edge.y);
        if (x == y) {
            enumerate(edges, i + 1, mass, root, pi, forced);
            return;
        }
        enumerate(edges, i + 1, mass * (1 - edge.p), root, pi, forced);
        auto open = root;
        open[x] = y;
        enumerate(edges, i + 1, mass * edge.p, open, pi, forced);
    }

    Connectivity connectivity(const State& state, int depth,
                              ForcedMass* forced = nullptr, bool* tree = nullptr) const {
        std::vector<Edge> edges;
        for (int i = depth; i < cube_sites; ++i) {
            for (int j = i + 1; j < cube_sites; ++j) {
                const double t = std::tanh(state.coupling[order[i]][order[j]]);
                // The coupling matrix already combines every parallel bond.
                if (t > 0) edges.push_back({order[i], order[j], t * t});
            }
        }
        const std::array<int, cube_sites> root{0, 1, 2, 3, 4, 5, 6, 7};
        if (tree && edges.size() == size_t(cube_sites - depth - 1)) {
            unsigned live = 0;
            for (int i = depth; i < cube_sites; ++i) live |= bit(order[i]);
            *tree = reachable(quotient_graph(edges, root), order[depth], 0) == live;
        }
        Connectivity pi{};
        enumerate(edges, 0, 1, root, pi, forced);
        return pi;
    }

    Bounds bounds(const State& state, int depth, const PairValues& raw_pair) const {
        Bounds result;
        ForcedMass forced{};
        const Connectivity pi = connectivity(state, depth, use_forced ? &forced : nullptr,
                                              use_forced ? &result.tree : nullptr);
        for (size_t i = 0; i < pairs.size(); i += 2) {
            const double product = raw_pair[i] * raw_pair[i + 1];
            result.forced_bound = std::max(result.forced_bound, product * double(forced[i / 2].value));
            for (int s : pairs[i]) {
                for (int t : pairs[i + 1]) {
                    const double probability = pi[std::min(s, t)][std::max(s, t)].value;
                    result.old_bound = std::max(result.old_bound, product * probability);
                }
            }
        }
        result.old_bound = 2 * result.old_bound / (raw_variance * raw_variance);
        result.forced_bound = 2 * result.forced_bound / (raw_variance * raw_variance);
        return result;
    }

    void record_pair_overlap(const State& state, int depth, const Observation& observation,
                             PairOverlap& totals) const {
        const auto& g = observation.pair;
        const double cross_sum = g[2] + g[3] + g[4] + g[5];
        if (!(cross_sum > 0)) throw std::runtime_error("source pair has no cross mass");
        const double m = cross_sum / raw_variance;
        const std::array<std::array<double, 2>, 2> p{{
            {g[2] / cross_sum, g[4] / cross_sum}, {g[5] / cross_sum, g[3] / cross_sum}
        }};
        const std::array<double, 2> first{p[0][0] + p[0][1], p[1][0] + p[1][1]};
        const std::array<double, 2> second{p[0][0] + p[1][0], p[0][1] + p[1][1]};
        Sum information;
        Sum overlap;
        for (int s = 0; s < 2; ++s) {
            for (int t = 0; t < 2; ++t) {
                if (p[s][t] > 0) information.add(p[s][t] * std::log(p[s][t] / (first[s] * second[t])));
                for (int u = 0; u < 2; ++u) {
                    for (int v = 0; v < 2; ++v) {
                        overlap.add(std::min(p[s][t] * p[u][v], p[s][v] * p[u][t]));
                    }
                }
            }
        }

        // Compute the fourth cumulant directly from spin sums, independently of P.
        Sum f2, g2, fg, f2g2;
        for (int c = 0; c < int(state.law.size()); ++c) {
            const int f = spin(c, cube.probes[0], depth) + spin(c, cube.probes[1], depth);
            const int h = spin(c, cube.probes[2], depth) + spin(c, cube.probes[3], depth);
            const double weight = state.law[c];
            f2.add(weight * f * f);
            g2.add(weight * h * h);
            fg.add(weight * f * h);
            f2g2.add(weight * f * f * h * h);
        }
        if (std::abs(fg.value / raw_variance - m) > 1e-12) {
            throw std::runtime_error("pair mass disagrees with direct spin sum");
        }
        const double group_k = (f2.value * g2.value + 2 * fg.value * fg.value - f2g2.value)
                             / (raw_variance * raw_variance);
        const double m2_overlap = m * m * overlap.value;
        totals.mean_m.add(state.mass * m);
        totals.mean_mass_squared_overlap.add(state.mass * m2_overlap);
        totals.tilted_information.add(state.mass * m * information.value);
        totals.tilted_overlap.add(state.mass * m * overlap.value);
        totals.direct_group_k.add(state.mass * group_k);
        totals.max_overlap_error = std::max(totals.max_overlap_error, std::abs(2 * m2_overlap - group_k));
    }

    void record(const State& state, int depth, int stage_number, const Observation& observation) {
        Stage& stage = stages[stage_number];
        ++stage.branches;
        stage.mass.add(state.mass);
        const double variance2 = raw_variance * raw_variance;
        const double branch_k = observation.mixed_k / variance2;
        const Bounds lower = bounds(state, depth, observation.pair);
        const double bridge = lower.old_bound;
        const double gap = branch_k - bridge;
        if (gap < -1e-11 || (stage_number == chain_stage && std::abs(gap) > 1e-11)) {
            throw std::runtime_error("branch bridge bound failed");
        }
        stage.bound.add(state.mass * bridge);
        stage.mixed_k.add(state.mass * branch_k);
        stage.scalar_k.add(state.mass * observation.scalar.k() / variance2);
        if (use_pair_overlap) record_pair_overlap(state, depth, observation, stage.pair_overlap);
        if (use_forced) {
            if (lower.forced_bound + 1e-11 < bridge || lower.forced_bound > branch_k + 1e-11) {
                throw std::runtime_error("forced-overlap bound outside the expected interval");
            }
            stage.forced_bound.add(state.mass * lower.forced_bound);
            if (lower.tree) {
                ++stage.tree_branches;
                stage.tree_mass.add(state.mass);
                stage.tree_old_bound.add(state.mass * bridge);
                stage.tree_forced_bound.add(state.mass * lower.forced_bound);
                stage.tree_mixed_k.add(state.mass * branch_k);
            }
        }
        stage.min_gap = std::min(stage.min_gap, gap);
        stage.variance_error = std::max(stage.variance_error,
                                        std::abs(observation.scalar.variance / raw_variance - 1));
        for (size_t i = 0; i < pairs.size(); i += 2) {
            const double a = (observation.pair[i] - original_pair[i]) / raw_variance;
            const double b = (observation.pair[i + 1] - original_pair[i + 1]) / raw_variance;
            stage.budget.add(state.mass * (a - b) * (a - b) / 4);
            stage.sum_budget.add(state.mass * (a + b) * (a + b) / 4);
        }
    }

    static std::vector<int> neighbors(const State& state, int z) {
        std::vector<int> result;
        for (int v = 0; v < cube_sites; ++v) {
            if (state.coupling[z][v] > 0) result.push_back(v);
        }
        return result;
    }

    State tilt(const State& state, int depth, int z, int x, int y,
               const Endpoint& step, double rho) const {
        std::array<double, 4> log_factor{};
        for (size_t i = 0; i < step.factor.size(); ++i) log_factor[i] = std::log(step.factor[i]);
        const auto [pp, pm, mp, mm] = log_factor;
        const double dx = (pp + pm - mp - mm) / 4;
        const double dy = (pp - pm + mp - mm) / 4;
        const double fill = (pp - pm - mp + mm) / 4;
        if (!(step.factor[2] > 0) || std::abs(state.coupling[z][y] + dy) > 1e-10
            || fill < -1e-12) {
            throw std::runtime_error("invalid tilt");
        }
        State child = state;
        Probe::set(child.coupling, z, x, state.coupling[z][x] + dx);
        Probe::set(child.coupling, z, y, 0);
        Probe::set(child.coupling, x, y, state.coupling[x][y] + std::max(0.0, fill));
        Sum normalization;
        for (int c = 0; c < int(child.law.size()); ++c) {
            const int bx = (1 - spin(c, z, depth) * spin(c, x, depth)) / 2;
            const int by = (1 - spin(c, z, depth) * spin(c, y, depth)) / 2;
            child.law[c] *= step.factor[2 * bx + by];
            normalization.add(child.law[c]);
        }
        child.mass *= rho * normalization.value;
        for (double& weight : child.law) weight /= normalization.value;
        return child;
    }

    State add_arm(const State& base, int depth, int z, int x, double u, double mass) const {
        State child = base;
        Probe::set(child.coupling, z, x, std::atanh(u));
        Sum norm;
        for (int c = 0; c < int(child.law.size()); ++c) {
            child.law[c] *= 1 + u * spin(c, z, depth) * spin(c, x, depth);
            norm.add(child.law[c]);
        }
        for (double& weight : child.law) weight /= norm.value;
        child.mass = mass;
        return child;
    }

    std::optional<std::array<State, 2>> certified_split(const State& state, int depth, int z,
                                                        int x, int y, double variance, Moves& log) const {
        ++log.tried;
        log.tried_mass.add(state.mass);
        const double a = std::tanh(state.coupling[z][x]);
        const double b = std::tanh(state.coupling[z][y]);
        const double s = a * b;
        const double ax = a * (1 - b * b) / (1 - s * s);
        const double ay = b * (1 - a * a) / (1 - s * s);
        State base = state;
        Probe::set(base.coupling, z, x, 0);
        Probe::set(base.coupling, z, y, 0);
        Probe::set(base.coupling, x, y, state.coupling[x][y] + std::atanh(s));
        Sum norm, base_var_sum, cx_sum, cy_sum, y2x_sum, y2y_sum;
        for (int c = 0; c < int(base.law.size()); ++c) {
            const int bx = spin(c, z, depth) * spin(c, x, depth);
            const int by = spin(c, z, depth) * spin(c, y, depth);
            // Cancel the linear two-arm factor to obtain the base law.
            double& weight = base.law[c];
            weight /= 1 + ax * bx + ay * by;
            const double y2 = squared_sum(c, depth);
            norm.add(weight);
            base_var_sum.add(weight * y2);
            cx_sum.add(weight * bx);
            cy_sum.add(weight * by);
            y2x_sum.add(weight * y2 * bx);
            y2y_sum.add(weight * y2 * by);
        }
        for (double& weight : base.law) weight /= norm.value;
        const double base_var = base_var_sum.value / norm.value;
        const double cx = cx_sum.value / norm.value;
        const double cy = cy_sum.value / norm.value;
        const double dx = y2x_sum.value / norm.value - base_var * cx;
        const double dy = y2y_sum.value / norm.value - base_var * cy;
        const double delta = variance - base_var;
        const double resolution = 1e-13 * raw_variance;
        const bool degenerate = std::abs(delta) <= resolution && std::abs(dx) <= resolution
                             && std::abs(dy) <= resolution;
        if (degenerate) ++log.degenerate;
        if (!degenerate && delta <= resolution) {
            ++log.calibration_fallback;
            return std::nullopt;
        }
        const double t = degenerate ? ax / (ax + ay) : ax * (dx / delta - cx);
        if (t < ax || t > 1 - ay) {
            ++log.calibration_fallback;
            return std::nullopt;
        }
        const double u = ax / t;
        const double v = ay / (1 - t);
        if (!(u < 1 && v < 1)) {
            ++log.hard_fallback;
            return std::nullopt;
        }
        const double lambda = (t + ax * cx) / (1 + ax * cx + ay * cy);
        const double qx = lambda * u * u + (1 - lambda) * s * s * v * v;
        const double qy = (1 - lambda) * v * v + lambda * s * s * u * u;
        const double margin = std::min(qx - a * a, qy - b * b);
        if (margin < 0) {
            ++log.square_fallback;
            return std::nullopt;
        }
        std::array<State, 2> children{
            add_arm(base, depth, z, x, u, state.mass * lambda),
            add_arm(base, depth, z, y, v, state.mass * (1 - lambda)),
        };
        for (const State& child : children) {
            if (std::abs(moments(child, depth).scalar.variance - variance) > resolution) {
                ++log.calibration_fallback;
                return std::nullopt;
            }
        }
        for (size_t c = 0; c < state.law.size(); ++c) {
            const double mixture = lambda * children[0].law[c] + (1 - lambda) * children[1].law[c];
            if (std::abs(mixture - state.law[c]) > 1e-13) {
                throw std::runtime_error("squared-bond split failed to preserve the parent law");
            }
        }
        const Connectivity parent_pi = connectivity(state, depth);
        const Connectivity x_pi = connectivity(children[0], depth);
        const Connectivity y_pi = connectivity(children[1], depth);
        for (const auto& [i, j] : pairs) {
            const double gain = lambda * x_pi[i][j].value + (1 - lambda) * y_pi[i][j].value
                              - parent_pi[i][j].value;
            if (gain < -1e-12) throw std::runtime_error("squared-bond connectivity decreased");
            log.min_connectivity_gain = std::min(log.min_connectivity_gain, gain);
        }
        ++log.accepted;
        if (degenerate) ++log.degenerate_accepted;
        log.accepted_mass.add(state.mass);
        log.min_square_margin = std::min(log.min_square_margin, margin);
        return children;
    }

    std::array<State, 2> split(const State& state, int depth, int z,
                               const std::vector<int>& candidates, double variance, int stage) {
        std::array<Sum, cube_sites> response{};
        for (int c = 0; c < int(state.law.size()); ++c) {
            const double centered = (squared_sum(c, depth) - variance) / raw_variance;
            const double signed_weight = state.law[c] * centered * spin(c, z, depth);
            for (int v : candidates) response[v].add(signed_weight * spin(c, v, depth));
        }
        std::vector<int> eligible;
        for (int v : candidates) {
            if (response[v].value > 1e-12) eligible.push_back(v);
        }
        if (eligible.size() < 2) throw std::runtime_error("unresolved variance response");
        const int x = eligible[0];
        const int y = eligible[1];
        if (use_certified) {
            auto certified = certified_split(state, depth, z, x, y, variance, moves[stage]);
            if (certified) return std::move(*certified);
        }
        const double scale = std::max(response[x].value, response[y].value);
        const double a = response[x].value / scale;
        const double b = response[y].value / scale;
        const Endpoint plus = Probe::endpoint(state.coupling[z][y], a, b);
        const Endpoint minus = Probe::endpoint(state.coupling[z][x], b, a);
        const double rho = minus.distance / (plus.distance + minus.distance);
        return {tilt(state, depth, z, x, y, plus, rho), tilt(state, depth, z, y, x, minus, 1 - rho)};
    }

    void finish_chain(const State& state, const Observation& observation, int moves) {
        if (moves > 6) throw std::runtime_error("chain conversion exceeded expected moves");
        std::array<std::vector<int>, cube_sites> adjacency;
        int twice_edges = 0;
        for (int v : cube.probes) {
            adjacency[v] = neighbors(state, v);
            twice_edges += adjacency[v].size();
        }

        int pivot = -1;
        std::vector<int> arms;
        if (twice_edges > 6) {
            // A triangle can lose one edge by tilting at its first vertex.
            for (int v : cube.probes) {
                const auto& incident = adjacency[v];
                for (int x : incident) {
                    for (int y : incident) {
                        if (x >= y || state.coupling[x][y] <= 0) continue;
                        pivot = v;
                        arms = {x, y};
                        break;
                    }
                    if (pivot >= 0) break;
                }
                if (pivot >= 0) break;
            }
            // A triangle-free connected cyclic graph on four vertices is a square.
            // Moving at any corner creates a triangle and a pendant vertex.
            if (pivot < 0) {
                pivot = cube.probes.front();
                arms = adjacency[pivot];
            }
        } else {
            if (twice_edges != 6) throw std::runtime_error("disconnected four-point graph");
            // A four-vertex tree is a path or a star. Moving two star arms gives a path.
            for (int v : cube.probes) {
                if (adjacency[v].size() == 3) {
                    pivot = v;
                    arms = adjacency[v];
                    break;
                }
            }
        }
        if (pivot < 0) {
            record(state, protected_depth, chain_stage, observation);
            return;
        }
        auto children = split(state, protected_depth, pivot, arms, observation.scalar.variance, chain_stage);
        for (const auto& child : children) {
            finish_chain(child, moments(child, protected_depth), moves + 1);
        }
    }

    void advance(State state, int depth, bool arrival) {
        const Observation observation = moments(state, depth);
        if (arrival) record(state, depth, depth, observation);
        if (depth == protected_depth) {
            finish_chain(state, observation, 0);
            return;
        }
        const int z = order[depth];
        const auto incident = neighbors(state, z);
        if (incident.size() <= 1) {
            if (!incident.empty()) Probe::set(state.coupling, z, incident.front(), 0);
            for (size_t c = 0; c < state.law.size() / 2; ++c) {
                state.law[c] = state.law[2 * c] + state.law[2 * c + 1];
            }
            state.law.resize(state.law.size() / 2);
            advance(std::move(state), depth + 1, true);
            return;
        }
        auto children = split(state, depth, z, incident, observation.scalar.variance, depth + 1);
        for (auto& child : children) advance(std::move(child), depth, false);
    }

    void run() {
        constexpr double beta = 0.22;
        State root = native(beta);
        const Observation original = moments(root, 0);
        raw_variance = original.scalar.variance;
        original_pair = original.pair;
        original_scalar_k = original.scalar.k() / (raw_variance * raw_variance);
        original_mixed_k = original.mixed_k / (raw_variance * raw_variance);
        advance(std::move(root), 0, true);

        std::cout << std::setprecision(15) << "# cube=2x2x2 beta=" << beta
                  << " windows=0,0,0;0,1,1;1,0,1;1,1,0"
                  << " raw_variance=" << raw_variance << " normalized_K=" << original_scalar_k
                  << " normalized_mixed_K=" << original_mixed_k << '\n'
                  << "# floating-point enumeration of spin configurations, branch histories and"
                  << " independent-bond connectivity; no branch pruning\n"
                  << "stage\teliminated\tbranches\tbranch_mass\tE_2J\tE_k\tB\tcertificate_fraction"
                  << "\tE_2J_over_E_k\tmin_k_minus_2J\tvariance_error\tK_error\tmixed_identity_error";
        if (use_certified) {
            std::cout << "\ttried\taccepted\ttried_mass\taccepted_mass\tweighted_acceptance"
                      << "\tdegenerate\tdegenerate_accepted\tcalibration_fallback\thard_fallback"
                      << "\tsquare_fallback\tmin_square_margin\tmin_connectivity_gain";
        }
        if (use_forced) {
            std::cout << "\tE_forced_bound\tforced_certificate_fraction\tE_forced_over_E_k\ttree_branches"
                      << "\ttree_mass\tE_2J_times_tree\tE_forced_times_tree\tE_k_times_tree";
        }
        if (use_pair_overlap) {
            std::cout << "\tE_m\tE_m2_O\tE_tilt_I_nats\tE_tilt_O\t2E_m2_O\tE_group_K"
                      << "\tmax_branch_abs_2m2O_minus_K";
        }
        std::cout << '\n';
        for (size_t i = 0; i < stages.size(); ++i) {
            const Stage& s = stages[i];
            const double scalar_error = s.scalar_k.value - original_scalar_k;
            const double mixed_error = s.mixed_k.value + s.budget.value - s.sum_budget.value
                                     - original_mixed_k;
            const double fraction = 24 * (s.bound.value + s.budget.value) / original_scalar_k;
            if (std::abs(s.mass.value - 1) > 1e-11 || s.variance_error > 1e-11
                || std::abs(scalar_error) > 1e-11 || std::abs(mixed_error) > 1e-11
                || fraction > 1 + 1e-11) {
                throw std::runtime_error("stage identity failed");
            }
            const std::string label = i == chain_stage ? "chain" : std::to_string(i);
            const std::string eliminated = i > 0 && i <= protected_depth ? Probe::point(order[i - 1]) : "-";
            std::cout << label << '\t' << eliminated << '\t' << s.branches << '\t' << s.mass.value
                      << '\t' << s.bound.value << '\t' << s.mixed_k.value << '\t' << s.budget.value
                      << '\t' << fraction << '\t' << s.bound.value / s.mixed_k.value << '\t' << s.min_gap
                      << '\t' << s.variance_error << '\t' << scalar_error << '\t' << mixed_error;
            if (use_certified) {
                const Moves& m = moves[i];
                const double acceptance = m.tried_mass.value > 0 ? m.accepted_mass.value / m.tried_mass.value : 0;
                std::cout << '\t' << m.tried << '\t' << m.accepted << '\t' << m.tried_mass.value
                          << '\t' << m.accepted_mass.value << '\t' << acceptance << '\t' << m.degenerate
                          << '\t' << m.degenerate_accepted << '\t' << m.calibration_fallback
                          << '\t' << m.hard_fallback << '\t' << m.square_fallback << '\t'
                          << (m.accepted ? m.min_square_margin : 0) << '\t'
                          << (m.accepted ? m.min_connectivity_gain : 0);
            }
            if (use_forced) {
                const double forced_fraction = 24 * (s.forced_bound.value + s.budget.value) / original_scalar_k;
                std::cout << '\t' << s.forced_bound.value << '\t' << forced_fraction
                          << '\t' << s.forced_bound.value / s.mixed_k.value << '\t' << s.tree_branches
                          << '\t' << s.tree_mass.value << '\t' << s.tree_old_bound.value
                          << '\t' << s.tree_forced_bound.value << '\t' << s.tree_mixed_k.value;
            }
            if (use_pair_overlap) {
                const PairOverlap& p = s.pair_overlap;
                std::cout << '\t' << p.mean_m.value << '\t' << p.mean_mass_squared_overlap.value
                          << '\t' << p.tilted_information.value / p.mean_m.value
                          << '\t' << p.tilted_overlap.value / p.mean_m.value
                          << '\t' << 2 * p.mean_mass_squared_overlap.value << '\t' << p.direct_group_k.value
                          << '\t' << p.max_overlap_error;
            }
            std::cout << '\n';
        }
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        bool use_certified = false;
        bool use_forced = false;
        bool use_pair_overlap = false;
        for (int i = 1; i < argc; ++i) {
            const std::string argument = argv[i];
            if (argument == "--certified" && !use_certified) use_certified = true;
            else if (argument == "--forced" && !use_forced) use_forced = true;
            else if (argument == "--pair-overlap" && !use_pair_overlap) use_pair_overlap = true;
            else throw std::runtime_error("usage: seam-window-squared-bond [--certified] [--forced] [--pair-overlap]");
        }
        ProtectedProbe(use_certified, use_forced, use_pair_overlap).run();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

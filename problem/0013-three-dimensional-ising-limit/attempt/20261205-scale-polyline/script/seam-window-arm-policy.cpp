// Compare (5) with the first eligible site-number pair, on the same station order.
// Compile with clang++ -O3 -std=c++17 script/seam-window-arm-policy.cpp.
// Reuse the scalar probe's lattice and tilt implementation. Its CLI stays unused.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main seam_balance_arm_scalar_main
#include "seam-balance-arm.cpp"
#undef main
#pragma GCC diagnostic pop

namespace {

constexpr std::array<std::array<int, 2>, 6> pair_labels{{
    {0, 1}, {2, 3}, {0, 2}, {1, 3}, {0, 3}, {1, 2}
}};
using WindowMoment = std::array<double, 7>;
using Response = std::array<double, 4>;

struct Stage {
    size_t branches = 0;
    Sum mass;
    Sum budget;
    Sum sum_budget;
    Sum mixed_k;
    Sum scalar_k;
    Sum gain;
    double max_variance_error = 0;
};

struct ArmPair {
    int x;
    int y;
    Endpoint plus;
    Endpoint minus;
    double gain;
};

struct WindowProbe {
    const Probe lattice;
    const int stop;
    const double beta;
    const bool greedy;
    std::array<Stage, sites> stages{};
    WindowMoment original{};
    double unit2 = 1;
    double original_k = 0;
    double original_mixed_k = 0;

    WindowProbe(bool cube, int stop, double beta, bool greedy)
        : lattice(cube), stop(stop), beta(beta), greedy(greedy) {}

    static WindowMoment mean(const State& state, const std::vector<WindowMoment>& windows) {
        std::array<Sum, 7> sums{};
        for (size_t c = 0; c < state.law.size(); ++c) {
            for (size_t j = 0; j < sums.size(); ++j) sums[j].add(state.law[c] * windows[c][j]);
        }
        WindowMoment result{};
        for (size_t j = 0; j < sums.size(); ++j) result[j] = sums[j].value;
        return result;
    }

    static double pair_sum(const WindowMoment& g) {
        return g[0] + g[1] + g[2] + g[3] + g[4] + g[5];
    }

    double variance(const WindowMoment& g) const {
        return 4 * unit2 + 2 * pair_sum(g);
    }

    double scalar_k(const WindowMoment& g) const {
        // For four equal point weights, expand (sigma_1 + ... + sigma_4)^4.
        const double fourth = 40 * unit2 * unit2 + 32 * unit2 * pair_sum(g) + 24 * g[6];
        const double v = variance(g);
        return 3 * v * v - fourth;
    }

    static double mixed_k(const WindowMoment& g) {
        return g[0] * g[1] + g[2] * g[3] + g[4] * g[5] - g[6];
    }

    void record(const State& state, const WindowMoment& g, int depth) {
        Stage& stage = stages[depth];
        ++stage.branches;
        stage.mass.add(state.mass);
        stage.mixed_k.add(state.mass * mixed_k(g));
        stage.scalar_k.add(state.mass * scalar_k(g));
        stage.max_variance_error = std::max(stage.max_variance_error, std::abs(variance(g) - 1));
        for (size_t j = 0; j < 6; j += 2) {
            const double a = g[j] - original[j];
            const double b = g[j + 1] - original[j + 1];
            stage.budget.add(state.mass * (a - b) * (a - b) / 4);
            stage.sum_budget.add(state.mass * (a + b) * (a + b) / 4);
        }
    }

    ArmPair choose(const State& state, const std::vector<WindowMoment>& windows,
                   const WindowMoment& g, const std::vector<int>& neighbors, int depth) const {
        const int z = lattice.elimination[depth];
        std::array<std::array<Sum, 4>, sites> covariance{};
        std::array<Sum, sites> bond_mean{};
        for (int c = 0; c < int(state.law.size()); ++c) {
            const auto& conditional = windows[c];
            Response centered{2 * (pair_sum(conditional) - pair_sum(g))};
            for (size_t j = 0; j < 3; ++j) {
                centered[j + 1] = (conditional[2 * j] - conditional[2 * j + 1])
                                - (g[2 * j] - g[2 * j + 1]);
            }
            const double weight = state.law[c] * lattice.spin(c, z, depth);
            for (int n : neighbors) {
                const double bond_weight = weight * lattice.spin(c, n, depth);
                bond_mean[n].add(bond_weight);
                for (size_t j = 0; j < centered.size(); ++j) {
                    covariance[n][j].add(bond_weight * centered[j]);
                }
            }
        }
        ArmPair best{-1, -1, {}, {}, -1};
        for (int x : neighbors) {
            for (int y : neighbors) {
                if (x >= y) continue;
                const double dx = covariance[x][0].value;
                const double dy = covariance[y][0].value;
                // Require resolved positive variance responses in the normalized units.
                if (dx <= 1e-12 || dy <= 1e-12) continue;
                const double scale = std::max(dx, dy);
                const double a = dx / scale;
                const double b = dy / scale;
                const Endpoint plus = Probe::endpoint(state.coupling[z][y], a, b);
                const Endpoint minus = Probe::endpoint(state.coupling[z][x], b, a);
                const double mean_d = b * bond_mean[x].value - a * bond_mean[y].value;
                const double gamma = minus.distance * plus.distance
                    / ((1 - minus.distance * mean_d) * (1 + plus.distance * mean_d));
                double gain = 0;
                for (size_t j = 1; j < 4; ++j) {
                    const double response = b * covariance[x][j].value - a * covariance[y][j].value;
                    gain += gamma * response * response / 4;
                }
                if (!greedy) return {x, y, plus, minus, gain};
                // Break floating-point ties by the same increasing site order.
                if (gain > best.gain + 1e-16) best = {x, y, plus, minus, gain};
            }
        }
        if (best.x < 0) throw std::runtime_error("insufficient positive arm responses at stage "
                                                   + std::to_string(depth + 1));
        return best;
    }

    void advance(State state, const std::vector<WindowMoment>& windows, int depth, bool arrival) {
        const auto g = mean(state, windows);
        if (arrival) record(state, g, depth);
        if (depth == stop) return;

        const int z = lattice.elimination[depth];
        std::vector<int> neighbors;
        for (int i = depth + 1; i < lattice.site_count; ++i) {
            const int n = lattice.elimination[i];
            if (state.coupling[z][n] > 0) neighbors.push_back(n);
        }
        if (neighbors.size() <= 1) {
            if (!neighbors.empty()) Probe::set(state.coupling, z, neighbors.front(), 0);
            std::vector<WindowMoment> marginal(windows.size() / 2);
            for (size_t c = 0; c < marginal.size(); ++c) {
                const double weight_plus = state.law[2 * c];
                const double weight_minus = state.law[2 * c + 1];
                const double mass = weight_plus + weight_minus;
                // Keep E[original product | live spins] after summing the soft leaf.
                // All later tilts depend only on live spins and preserve this conditional law.
                for (size_t j = 0; j < g.size(); ++j) {
                    marginal[c][j] = (weight_plus * windows[2 * c][j]
                                    + weight_minus * windows[2 * c + 1][j]) / mass;
                }
                state.law[c] = mass;
            }
            state.law.resize(marginal.size());
            advance(std::move(state), marginal, depth + 1, true);
            return;
        }

        std::sort(neighbors.begin(), neighbors.end());
        const ArmPair pair = choose(state, windows, g, neighbors, depth);
        if (depth == 0 && arrival) {
            std::cout << "# first arms=" << Probe::point(pair.x) << ';' << Probe::point(pair.y)
                      << " Eq5=" << pair.gain << '\n';
        }
        stages[depth + 1].gain.add(state.mass * pair.gain);
        const double rho = pair.minus.distance / (pair.plus.distance + pair.minus.distance);
        advance(lattice.tilt(state, depth, pair.x, pair.y, pair.plus, rho), windows, depth, false);
        advance(lattice.tilt(state, depth, pair.y, pair.x, pair.minus, 1 - rho), windows, depth, false);
    }

    void run() {
        State root = lattice.native(beta);
        std::vector<WindowMoment> windows(root.law.size());
        for (int c = 0; c < int(root.law.size()); ++c) {
            std::array<int, 4> spin{};
            for (int j = 0; j < 4; ++j) spin[j] = lattice.spin(c, lattice.probes[j], 0);
            for (size_t j = 0; j < pair_labels.size(); ++j) {
                windows[c][j] = spin[pair_labels[j][0]] * spin[pair_labels[j][1]];
            }
            windows[c][6] = spin[0] * spin[1] * spin[2] * spin[3];
        }
        const double raw_variance = variance(mean(root, windows));
        unit2 = 1 / raw_variance;
        for (auto& g : windows) {
            for (size_t j = 0; j < 6; ++j) g[j] *= unit2;
            g[6] *= unit2 * unit2;
        }
        original = mean(root, windows);
        original_k = scalar_k(original);
        original_mixed_k = mixed_k(original);
        const std::string box = lattice.site_count == 8 ? "2x2x2" : "4x2x2";
        const std::string policy = greedy ? "greedy" : "fixed";
        std::cout << "# box=" << box << " policy=" << policy << " beta=" << beta
                  << " raw_variance=" << raw_variance << " normalized_K=" << original_k
                  << " normalized_mixed_K=" << original_mixed_k << " windows=";
        for (int p : lattice.probes) std::cout << ' ' << Probe::point(p);
        std::cout << '\n';
        advance(std::move(root), windows, 0, true);

        Sum cumulative;
        for (int depth = 0; depth <= stop; ++depth) {
            const Stage& stage = stages[depth];
            cumulative.add(stage.gain.value);
            const double budget = stage.budget.value;
            const double budget_error = budget - cumulative.value;
            const double mass_error = stage.mass.value - 1;
            const double scalar_error = stage.scalar_k.value - original_k;
            const double mixed_error = stage.mixed_k.value + budget - stage.sum_budget.value
                                     - original_mixed_k;
            const double paid = 24 * budget / original_k;
            const double lower_bound = 24 * (budget + stage.mixed_k.value);
            if (std::abs(budget_error) > 1e-11 || std::abs(mass_error) > 1e-11
                || stage.max_variance_error > 1e-11 || std::abs(scalar_error) > 1e-11
                || std::abs(mixed_error) > 1e-11 || lower_bound > original_k + 1e-11) {
                throw std::runtime_error("stage identity failed");
            }
            std::string point = depth > 0 ? Probe::point(lattice.elimination[depth - 1]) : "-";
            std::cout << box << '\t' << policy << '\t' << depth << '\t' << point << '\t'
                      << stage.branches << '\t' << budget << '\t' << paid << '\t'
                      << stage.gain.value << '\t' << cumulative.value << '\t'
                      << budget_error << '\t' << stage.max_variance_error << '\t'
                      << mass_error << '\t' << scalar_error << '\t' << mixed_error << '\t'
                      << stage.sum_budget.value << '\t' << stage.mixed_k.value << '\n';
        }
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        const bool cube = argc > 1 && std::string(argv[1]) == "cube";
        const bool tube = argc > 1 && std::string(argv[1]) == "tube";
        const int stop = argc > 2 ? std::stoi(argv[2]) : (cube ? 5 : 4);
        if (!(cube || tube) || stop < 1 || stop > (cube ? 5 : 4) || argc > 3) {
            throw std::runtime_error("usage: seam-window-arm-policy cube [1..5] | tube [1..4]");
        }
        std::cout << std::setprecision(15)
                  << "# floating-point spin and branch enumeration, no branch pruning\n"
                  << "box\tpolicy\tstage\teliminated\tbranches\tB\t24B_over_K\tEq5_increment"
                  << "\tEq5_cumulative\tB_error\tmax_variance_error\tmass_error\tK_error"
                  << "\tmixed_identity_error\tB_plus\tmean_mixed_K\n";
        for (bool greedy : {false, true}) WindowProbe(cube, stop, 0.22, greedy).run();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

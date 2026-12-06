// Finite native Ising probe. Compile with clang++ -O3 -std=c++17.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

constexpr int sites = 16;
constexpr std::array<int, sites> tube_elimination{7, 15, 6, 14, 5, 13, 4, 12,
                                                  3, 11, 2, 10, 1, 9, 8, 0};
constexpr std::array<int, sites> cube_elimination{3, 5, 6, 7, 1, 2, 4, 0};

using SiteVector = std::array<double, sites>;
using Coupling = std::array<SiteVector, sites>;

struct State {
    Coupling coupling{};
    SiteVector charge{};
    std::vector<double> law;
    double mass = 1;
};

struct Moment {
    double variance;
    double fourth;

    double k() const { return 3 * variance * variance - fourth; }
};

struct Sum {
    long double value = 0;
    long double correction = 0;

    void add(long double term) {
        term -= correction;
        long double next = value + term;
        correction = (next - value) - term;
        value = next;
    }
};

struct Endpoint {
    double distance;
    std::array<double, 4> factor;
};

struct Layer {
    long double live_mass = 0;
    long double intrinsic = 0;
    long double mixed = 0;
    long double release = 0;
    long double closed_k = 0;
    long double closed_v = 0;
    long double closed_mass = 0;
    int leaf_count = 0;
    int degenerate_count = 0;
};

struct Probe {
    const int site_count;
    const std::array<int, sites>& elimination;
    const std::array<int, 4> probes;
    std::array<int, sites> position{};
    double split_error = 0;
    double leaf_error = 0;
    bool reported_first_split = false;

    explicit Probe(bool cube): site_count(cube ? 8 : 16),
                               elimination(cube ? cube_elimination : tube_elimination),
                               probes(cube ? std::array<int, 4>{0, 3, 5, 6}
                                           : std::array<int, 4>{0, 7, 8, 15}) {
        for (int i = 0; i < site_count; ++i) position[elimination[i]] = i;
    }

    int spin(int configuration, int vertex, int depth) const {
        // Fix the final spin to +1. All measured functions are even.
        return 1 - 2 * ((configuration >> (position[vertex] - depth)) & 1);
    }

    static std::string point(int i) {
        return std::to_string(i / 4) + "," + std::to_string(i / 2 % 2)
               + "," + std::to_string(i % 2);
    }

    static void set(Coupling& coupling, int i, int j, double strength) {
        coupling[i][j] = coupling[j][i] = strength;
    }

    State native(double beta) const {
        State root;
        for (int j : probes) root.charge[j] = 1;
        for (int i = 0; i < site_count; ++i) {
            const auto next_x = (i + 4) % site_count;
            // Each length-two axis gives two parallel native bonds.
            for (int j : {next_x, i ^ 2, i ^ 1}) {
                set(root.coupling, i, j, root.coupling[i][j] + beta);
            }
        }
        root.law.resize(1 << (site_count - 1));
        Sum partition;
        for (int c = 0; c < int(root.law.size()); ++c) {
            double energy = 0;
            for (int i = 0; i < site_count; ++i) {
                for (int j = i + 1; j < site_count; ++j) {
                    energy += root.coupling[i][j] * spin(c, i, 0) * spin(c, j, 0);
                }
            }
            root.law[c] = std::exp(energy);
            partition.add(root.law[c]);
        }
        for (double& weight : root.law) weight /= partition.value;
        return root;
    }

    std::vector<double> square(const State& state, int depth) const {
        std::vector<double> result(state.law.size());
        for (int c = 0; c < int(result.size()); ++c) {
            double y = 0;
            for (int i = depth; i < site_count; ++i) {
                int vertex = elimination[i];
                y += state.charge[vertex] * spin(c, vertex, depth);
            }
            result[c] = y * y;
        }
        return result;
    }

    static Moment moment(const State& state, const std::vector<double>& square) {
        Sum variance;
        Sum fourth;
        for (size_t c = 0; c < square.size(); ++c) {
            long double product = static_cast<long double>(state.law[c]) * square[c];
            variance.add(product);
            fourth.add(product * square[c]);
        }
        return {double(variance.value), double(fourth.value)};
    }

    void close(const State& state, const Moment& m, Layer& layer) const {
        layer.closed_k += state.mass * m.k();
        layer.closed_v += state.mass * m.variance;
        layer.closed_mass += state.mass;
    }

    void leaf(State state, const Moment& before, int depth, int s,
              Layer& layer, std::vector<State>& leaves) {
        int z = elimination[depth];
        double t = s < 0 ? 0 : std::tanh(state.coupling[z][s]);
        double az = state.charge[z];
        state.charge[z] = 0;
        if (s >= 0) {
            state.charge[s] += t * az;
            set(state.coupling, z, s, 0);
        }
        double release = az * az * (1 - t * t);
        double intrinsic = 2 * std::pow(az, 4) * (1 - std::pow(t, 4));
        // The least significant bit is always z, so this is its exact marginal.
        for (size_t c = 0; 2 * c < state.law.size(); ++c) {
            state.law[c] = state.law[2 * c] + state.law[2 * c + 1];
        }
        state.law.resize(state.law.size() / 2);
        Sum carry;
        if (t != 0 && az != 0) {
            for (int c = 0; c < int(state.law.size()); ++c) {
                double y_ext_times_s = -t * az;
                for (int i = depth + 1; i < site_count; ++i) {
                    int vertex = elimination[i];
                    y_ext_times_s += state.charge[vertex] * spin(c, vertex, depth + 1)
                                     * spin(c, s, depth + 1);
                }
                carry.add(static_cast<long double>(state.law[c]) * y_ext_times_s);
            }
        }
        double mixed = 8 * az * az * az * t * (1 - t * t) * double(carry.value);
        Moment after = moment(state, square(state, depth + 1));
        leaf_error = std::max({leaf_error, std::abs(before.variance - after.variance - release),
                               std::abs(before.k() - after.k() - intrinsic - mixed)});
        layer.release += state.mass * release;
        layer.intrinsic += state.mass * intrinsic;
        layer.mixed += state.mass * mixed;
        ++layer.leaf_count;
        leaves.push_back(std::move(state));
    }

    // Delete the arm with tilt coefficient -a, keeping the arm with +b.
    static Endpoint endpoint(double coupling, double a, double b) {
        double A = a / (a + b);
        double B = b / (a + b);
        double e = std::exp(-4 * coupling);
        double gap = -std::expm1(-4 * coupling);
        double norm = std::hypot(B * gap, 2 * std::sqrt(e) * A);
        double distance = gap / ((a + b) * (A * (1 + e) + norm));
        // The smallest tilt factor is r=1-distance*(a+b). Solve for r directly
        // so that the arm can still be removed when the distance rounds to 1/(a+b).
        double r = 4 * e * A / (B * gap + 2 * e * A + norm);
        return {distance, {B * (2 - r) + A * r, 2 - r, r, A * (2 - r) + B * r}};
    }

    State tilt(const State& state, int depth, int x, int y, const Endpoint& step, double rho) const {
        int z = elimination[depth];
        if (step.factor[2] <= 0) throw std::runtime_error("tilt positivity");
        double pp = std::log(step.factor[0]);
        double pm = std::log(step.factor[1]);
        double mp = std::log(step.factor[2]);
        double mm = std::log(step.factor[3]);
        double dx = (pp + pm - mp - mm) / 4;
        double dy = (pp - pm + mp - mm) / 4;
        double fill = (pp - pm - mp + mm) / 4;
        if (std::abs(state.coupling[z][y] + dy) > 1e-9 || fill < -1e-12) {
            throw std::runtime_error("coupling update");
        }
        State child = state;
        set(child.coupling, z, x, state.coupling[z][x] + dx);
        set(child.coupling, z, y, 0);
        set(child.coupling, x, y, state.coupling[x][y] + std::max(0.0, fill));
        Sum normalization;
        for (int c = 0; c < int(child.law.size()); ++c) {
            int z_spin = spin(c, z, depth);
            int bx = (1 - z_spin * spin(c, x, depth)) / 2;
            int by = (1 - z_spin * spin(c, y, depth)) / 2;
            child.law[c] *= step.factor[2 * bx + by];
            normalization.add(child.law[c]);
        }
        child.mass *= rho * normalization.value;
        for (double& weight : child.law) weight /= normalization.value;
        return child;
    }

    void reduce(State state, int depth, const std::vector<double>& square,
                Layer& layer, std::vector<State>& leaves) {
        int z = elimination[depth];
        std::vector<int> neighbors;
        for (int j = 0; j < site_count; ++j) {
            if (state.coupling[z][j] > 0) neighbors.push_back(j);
        }
        Moment parent = moment(state, square);
        if (neighbors.size() <= 1) {
            leaf(std::move(state), parent, depth, neighbors.empty() ? -1 : neighbors.front(), layer, leaves);
            return;
        }
        std::stable_sort(neighbors.begin(), neighbors.end(), [&](int i, int j) {
            return state.coupling[z][i] > state.coupling[z][j];
        });
        std::array<Sum, sites> covariance{};
        for (int c = 0; c < int(state.law.size()); ++c) {
            long double signed_weight = spin(c, z, depth) * state.law[c];
            long double centered = square[c] - parent.variance;
            for (int j : neighbors) {
                long double weighted_edge = signed_weight * spin(c, j, depth);
                covariance[j].add(weighted_edge * centered);
            }
        }
        // Do not divide by an unresolved covariance or assume a tiny one is zero.
        // If two positive arms are unavailable, close this branch at its true K.
        // A single charged vertex is the exact exception: Y² is constant.
        double a = 1;
        double b = 1;
        if (std::count_if(state.charge.begin(), state.charge.end(), [](double mass) { return mass > 0; }) > 1) {
            neighbors.erase(std::remove_if(neighbors.begin(), neighbors.end(), [&](int j) {
                return covariance[j].value <= 1e-12;
            }), neighbors.end());
            if (neighbors.size() < 2) {
                ++layer.degenerate_count;
                close(state, parent, layer);
                return;
            }
            long double cov_x = covariance[neighbors.front()].value;
            long double cov_y = covariance[neighbors.back()].value;
            long double scale = std::max(cov_x, cov_y);
            a = cov_x / scale;
            b = cov_y / scale;
        }
        int x = neighbors.front();
        int y = neighbors.back();
        Endpoint plus = endpoint(state.coupling[z][y], a, b);
        Endpoint minus = endpoint(state.coupling[z][x], b, a);
        double rho = minus.distance / (plus.distance + minus.distance);
        State positive = tilt(state, depth, x, y, plus, rho);
        State negative = tilt(state, depth, y, x, minus, 1 - rho);
        Moment m_plus = moment(positive, square);
        Moment m_minus = moment(negative, square);
        double mean_k = (positive.mass * m_plus.k() + negative.mass * m_minus.k()) / state.mass;
        split_error = std::max({split_error, std::abs(m_plus.variance - parent.variance),
                                std::abs(m_minus.variance - parent.variance), std::abs(mean_k - parent.k())});
        if (!reported_first_split) {
            std::cout << "first_split z=" << point(z) << " x=" << point(x) << " y=" << point(y)
                      << " a=" << covariance[x].value << " b=" << covariance[y].value
                      << " lambda_plus=" << plus.distance
                      << " lambda_minus=" << -minus.distance << " rho_plus=" << rho
                      << " probability_plus=" << positive.mass / state.mass
                      << " fill_plus=" << positive.coupling[x][y] - state.coupling[x][y]
                      << " fill_minus=" << negative.coupling[x][y] - state.coupling[x][y]
                      << " K_plus=" << m_plus.k() << " K_minus=" << m_minus.k() << '\n';
            reported_first_split = true;
        }
        reduce(std::move(positive), depth, square, layer, leaves);
        reduce(std::move(negative), depth, square, layer, leaves);
    }

    void run(double beta, size_t keep) {
        State root = native(beta);
        Moment start = moment(root, square(root, 0));
        std::cout << std::setprecision(14) << "box=" << site_count / 4 << "x2x2 beta=" << beta
                  << " native_bonds=" << 3 * site_count << " effective_pairs=" << (site_count == 16 ? 32 : 12)
                  << " keep=";
        if (keep == std::numeric_limits<size_t>::max()) std::cout << "all";
        else std::cout << keep;
        std::cout << " probes=";
        for (int i : probes) std::cout << ' ' << point(i);
        std::cout << "\nvariance=" << start.variance << " K=" << start.k()
                  << " K_over_V2=" << start.k() / (start.variance * start.variance) << '\n';
        std::vector<State> live;
        live.push_back(std::move(root));
        long double intrinsic = 0;
        long double mixed = 0;
        long double release = 0;
        long double closed_k = 0;
        long double closed_v = 0;
        long double closed_mass = 0;
        for (int depth = 0; depth < site_count - 1; ++depth) {
            Layer layer;
            std::vector<State> leaves;
            for (State& input : live) {
                layer.live_mass += input.mass;
                auto y2 = square(input, depth);
                reduce(std::move(input), depth, y2, layer, leaves);
            }
            // Advance every branch through the first two fine vertices.
            if (depth >= 2 && leaves.size() > keep) {
                std::stable_sort(leaves.begin(), leaves.end(), [](const State& a, const State& b) {
                    return a.mass > b.mass;
                });
                for (size_t j = keep; j < leaves.size(); ++j) {
                    close(leaves[j], moment(leaves[j], square(leaves[j], depth + 1)), layer);
                }
                leaves.resize(keep);
            }
            std::cout << "depth=" << depth << " z=" << point(elimination[depth])
                      << " incoming=" << live.size() << " leaves=" << layer.leaf_count
                      << " advanced=" << leaves.size() << " degenerate=" << layer.degenerate_count
                      << " input_mass=" << layer.live_mass << " released_variance=" << layer.release
                      << " intrinsic=" << layer.intrinsic << " mixed=" << layer.mixed
                      << " closed_mass=" << layer.closed_mass << " closed_K=" << layer.closed_k << '\n';
            live = std::move(leaves);
            intrinsic += layer.intrinsic;
            mixed += layer.mixed;
            release += layer.release;
            closed_k += layer.closed_k;
            closed_v += layer.closed_v;
            closed_mass += layer.closed_mass;
        }
        long double terminal_k = 0;
        long double terminal_v = 0;
        long double terminal_mass = 0;
        for (const State& state : live) {
            Moment terminal = moment(state, square(state, site_count - 1));
            terminal_k += state.mass * terminal.k();
            terminal_v += state.mass * terminal.variance;
            terminal_mass += state.mass;
        }
        std::cout << "total intrinsic=" << intrinsic << " mixed=" << mixed << " released_variance=" << release
                  << " closed_mass=" << closed_mass << " closed_K=" << closed_k
                  << " one_spin_mass=" << terminal_mass << " one_spin_K=" << terminal_k
                  << " closed_V=" << closed_v << " one_spin_V=" << terminal_v
                  << " K_error=" << (start.k() - intrinsic - mixed - closed_k - terminal_k)
                  << " V_error=" << (start.variance - release - closed_v - terminal_v)
                  << " mass_error=" << (1 - closed_mass - terminal_mass)
                  << " split_error=" << split_error << " leaf_error=" << leaf_error << '\n';
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        bool cube = argc > 1 && std::string(argv[1]) == "--cube";
        int first = cube ? 2 : 1;
        double beta = argc > first ? std::stod(argv[first]) : 0.22;
        size_t default_keep = cube ? std::numeric_limits<size_t>::max() : 32;
        size_t keep = argc > first + 1 ? std::stoul(argv[first + 1]) : default_keep;
        if (!std::isfinite(beta) || beta <= 0 || beta > 0.5 || keep == 0 || argc > first + 2) {
            throw std::runtime_error("usage: seam-balance-arm [--cube] [0 < beta <= 0.5] [positive branch cap]");
        }
        Probe(cube).run(beta, keep);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Enumerate four point windows along moves preserving W or K+2W to a chosen tree.
// Build with clang++ -std=c++17 -O3.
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

constexpr int max_sites = 16;
constexpr long double beta = 0.22L;
constexpr std::array<int, 4> cube_windows{0, 3, 5, 6};
constexpr std::array<int, 4> tube_windows{0, 7, 8, 15};
constexpr std::array<int, 7> window_masks{3, 5, 9, 6, 10, 12, 15};
constexpr long double tolerance = 64 * std::numeric_limits<long double>::epsilon();
using Graph = std::array<std::array<long double, max_sites>, max_sites>;

long double combine(long double a, long double b) {
    return (a + b) / (1 + a * b);
}

void set(Graph& graph, int i, int j, long double t) {
    graph[i][j] = graph[j][i] = t;
}

int spin_product(int configuration, int site_mask) {
    return __builtin_parity(unsigned(configuration & site_mask)) ? -1 : 1;
}

struct Sum {
    long double value = 0;
    long double correction = 0;

    void add(long double term) {
        const long double adjusted = term - correction;
        const long double next = value + adjusted;
        correction = (next - value) - adjusted;
        value = next;
    }
};

struct Moment {
    // Index zero is the mass, followed by G12, G13, G14, G23, G24, G34, G1234.
    std::array<long double, 8> value{};

    long double w() const { return value[1] * value[6]; }
    long double kappa() const {
        return value[7] - (w() + value[2] * value[5] + value[3] * value[4]);
    }
    long double k_plus_2w() const { return -kappa() + 2 * w(); }
    long double p() const { return -kappa() / (2 * w()); }
};

enum class Calibration { w, k_plus_2w };

long double calibrated_value(const Moment& moment, Calibration mode) {
    return mode == Calibration::w ? moment.w() : moment.k_plus_2w();
}

const char* calibration_name(Calibration mode) {
    return mode == Calibration::w ? "W" : "K+2W";
}

struct Edge {
    int mask;
    long double plus;
    long double minus;
};

struct Geometry {
    int sites;
    std::array<int, 4> windows;
    std::array<int, 8> observable_masks{};
    std::string name;

    explicit Geometry(int x)
        : sites(4 * x), windows(x == 2 ? cube_windows : tube_windows),
          name(std::to_string(x) + "x2x2") {
        for (int index = 0; index < int(window_masks.size()); ++index) {
            for (int i = 0; i < int(windows.size()); ++i) {
                if (window_masks[index] & (1 << i)) {
                    observable_masks[index + 1] |= 1 << windows[i];
                }
            }
        }
    }

    Graph native() const {
        Graph graph{};
        const long double t = std::tanh(beta);
        for (int i = 0; i < sites; ++i) {
            for (int j : {(i + 4) % sites, i ^ 2, i ^ 1}) {
                set(graph, i, j, combine(graph[i][j], t));
            }
        }
        return graph;
    }

    std::vector<int> tree_parents(int backbone) const {
        Graph tree{};
        set(tree, 0, 2, 1);  // y=0 contains windows 1,3; y=1 contains 2,4.
        for (int i = 0; i < sites; i += 2) {
            set(tree, i, i + 1, 1);
            if (i + 4 < sites) set(tree, i + backbone, i + backbone + 4, 1);
        }
        std::vector<int> parents(sites, -1);
        std::vector<int> visited{0};
        for (unsigned next = 0; next < visited.size(); ++next) {
            int i = visited[next];
            for (int j = 1; j < sites; ++j) {
                if (tree[i][j] && parents[j] == -1) {
                    parents[j] = i;
                    visited.push_back(j);
                }
            }
        }
        if (int(visited.size()) != sites) throw std::logic_error("tree is disconnected");
        return parents;
    }

    std::array<Moment, 4> outside(const Graph& graph, int z, int s, int y) const {
        std::vector<Edge> edges;
        for (int i = 0; i < sites; ++i) {
            for (int j = i + 1; j < sites; ++j) {
                if (i == z && (j == s || j == y)) continue;
                if (j == z && (i == s || i == y)) continue;
                const long double t = graph[i][j];
                if (t > 0) edges.push_back({(1 << i) | (1 << j), 1 + t, 1 - t});
            }
        }
        std::array<std::array<Sum, 8>, 4> sums{};
        const int zs = (1 << z) | (1 << s);
        const int zy = (1 << z) | (1 << y);
        // Fix the last spin to +1 by global inversion. All observables are even.
        for (int c = 0; c < (1 << (sites - 1)); ++c) {
            long double weight = 1;
            for (const auto& edge : edges) {
                weight *= spin_product(c, edge.mask) > 0 ? edge.plus : edge.minus;
            }
            const int bucket = (spin_product(c, zs) < 0) + 2 * (spin_product(c, zy) < 0);
            for (int j = 0; j < int(observable_masks.size()); ++j) {
                sums[bucket][j].add(weight * spin_product(c, observable_masks[j]));
            }
        }
        std::array<Moment, 4> table{};
        for (int i = 0; i < int(table.size()); ++i) {
            for (int j = 0; j < int(observable_masks.size()); ++j) {
                table[i].value[j] = sums[i][j].value;
            }
        }
        return table;
    }
};

Moment readout(const std::array<Moment, 4>& table, long double zs, long double zy,
               long double sy) {
    Moment result;
    for (int i = 0; i < int(table.size()); ++i) {
        const int a = i & 1 ? -1 : 1;
        const int b = i & 2 ? -1 : 1;
        const long double multiplier = (1 + a * zs) * (1 + b * zy) * (1 + a * b * sy);
        for (int j = 0; j < int(result.value.size()); ++j) {
            result.value[j] += table[i].value[j] * multiplier;
        }
    }
    for (int j = 1; j < int(result.value.size()); ++j) result.value[j] /= result.value[0];
    return result;
}

struct Move {
    Moment before;
    Moment after;
    long double v;
    long double minimum_grid_increment;
};

Move calibrate(const Geometry& geometry, Graph& graph, int z, int s, int y, Calibration mode) {
    const auto table = geometry.outside(graph, z, s, y);
    const long double mother = graph[z][s];
    const long double removed = graph[z][y];
    const Moment before = readout(table, mother, removed, 0);
    // v = tanh(u), including the two possible endpoints exactly.
    const auto candidate = [&](long double v) {
        return readout(table, combine(mother, v), 0, removed * v);
    };
    const auto trial = [&](long double v) { return calibrated_value(candidate(v), mode); };
    const long double target = calibrated_value(before, mode);
    const long double minimum = trial(0);
    const long double maximum = trial(1);
    if (minimum > target + tolerance || maximum < target - tolerance) {
        throw std::runtime_error(std::string(calibration_name(mode)) + " has no bracket");
    }
    // Record a finite diagnostic of monotonicity in v for both calibration modes.
    long double minimum_increment = std::numeric_limits<long double>::infinity();
    long double last_trial = minimum;
    for (int i = 1; i <= 64; ++i) {
        const long double next_trial = trial(i / 64.0L);
        minimum_increment = std::min(minimum_increment, next_trial - last_trial);
        last_trial = next_trial;
    }
    long double v = 0;
    if (target > minimum + tolerance) {
        long double low = 0;
        long double high = 1;
        for (int iteration = 0; iteration < std::numeric_limits<long double>::digits; ++iteration) {
            v = (low + high) / 2;
            if (trial(v) < target) low = v;
            else high = v;
        }
        v = (low + high) / 2;
    }
    const Moment after = candidate(v);
    if (std::abs(calibrated_value(after, mode) - target) > tolerance) {
        throw std::runtime_error(std::string(calibration_name(mode)) + " was not matched");
    }
    set(graph, z, y, 0);
    set(graph, z, s, combine(mother, v));
    set(graph, s, y, combine(graph[s][y], removed * v));
    return {before, after, v, minimum_increment};
}

void print_step(const Geometry& geometry, const std::string& plan, int step, int z,
                int s, int y, long double v, const Moment& moment, long double delta,
                Calibration mode) {
    std::cout << geometry.name << '\t' << plan << '\t' << step << '\t' << z << '\t'
              << s << '\t' << y << '\t' << v << '\t' << moment.w();
    for (int j = 1; j < int(moment.value.size()); ++j) std::cout << '\t' << moment.value[j];
    std::cout << '\t' << moment.kappa() << '\t' << moment.p() << '\t' << delta
              << '\t' << calibration_name(mode) << '\t' << moment.k_plus_2w() << '\n';
}

void run(const Geometry& geometry, int backbone, bool descending, Calibration mode) {
    Graph graph = geometry.native();
    const auto parents = geometry.tree_parents(backbone);
    const std::string plan = "z" + std::to_string(backbone) + (descending ? "-high" : "-low");
    std::vector<int> children(geometry.sites);
    std::vector<bool> active(geometry.sites, true);
    for (int p : parents) {
        if (p != -1) ++children[p];
    }

    std::cout << "# plan " << geometry.name << '\t' << plan << '\t' << calibration_name(mode)
              << "\tparents";
    for (int p : parents) std::cout << '\t' << p;
    std::cout << '\n';
    std::cout << "# postorder " << geometry.name << '\t' << plan << '\t' << calibration_name(mode);
    std::vector<int> order;
    for (int remaining = geometry.sites - 1; remaining > 0; --remaining) {
        int leaf = 0;
        for (int rank = 1; rank < geometry.sites; ++rank) {
            const int i = descending ? geometry.sites - rank : rank;
            if (active[i] && children[i] == 0) {
                leaf = i;
                break;
            }
        }
        if (!leaf) throw std::logic_error("no available tree leaf");
        order.push_back(leaf);
        std::cout << '\t' << leaf;
        active[leaf] = false;
        --children[parents[leaf]];
    }
    std::cout << '\n';

    const auto native_table = geometry.outside(graph, 0, 2, 1);
    const Moment initial = readout(native_table, graph[0][2], graph[0][1], 0);
    print_step(geometry, plan, 0, -1, -1, -1, 0, initial, 0, mode);
    Moment previous = initial;
    long double positive = 0;
    long double negative = 0;
    long double largest_loss = 0;
    long double maximum_w_error = 0;
    long double maximum_target_error = 0;
    long double minimum_grid_increment = std::numeric_limits<long double>::infinity();
    int step = 0;
    int largest_loss_step = 0;
    std::fill(active.begin(), active.end(), true);
    for (int z : order) {
        const int s = parents[z];
        if (!active[s] || graph[z][s] <= 0) throw std::logic_error("lost mother edge");
        for (int y = 0; y < geometry.sites; ++y) {
            if (active[y] && y != s && graph[z][y] > 0) {
                const Move move = calibrate(geometry, graph, z, s, y, mode);
                if (std::abs(move.before.p() - previous.p()) > 8 * tolerance) {
                    throw std::runtime_error("inconsistent readout between moves");
                }
                const long double delta = move.after.p() - previous.p();
                ++step;
                print_step(geometry, plan, step, z, s, y, move.v, move.after, delta, mode);
                positive += std::max(delta, 0.0L);
                negative += std::min(delta, 0.0L);
                if (delta > largest_loss) {
                    largest_loss = delta;
                    largest_loss_step = step;
                }
                maximum_w_error = std::max(maximum_w_error, std::abs(move.after.w() - initial.w()));
                maximum_target_error = std::max(maximum_target_error, std::abs(
                    calibrated_value(move.after, mode) - calibrated_value(initial, mode)));
                minimum_grid_increment = std::min(minimum_grid_increment, move.minimum_grid_increment);
                previous = move.after;
            }
        }
        active[z] = false;
    }
    for (int i = 0; i < geometry.sites; ++i) {
        for (int j = i + 1; j < geometry.sites; ++j) {
            if ((graph[i][j] > 0) != (parents[i] == j || parents[j] == i)) {
                throw std::logic_error("endpoint is not the chosen tree");
            }
        }
    }
    if (std::abs(previous.p() - 1) > 8 * tolerance) throw std::runtime_error("p must be one at the gate");
    const long double gate_square = graph[0][2] * graph[0][2];
    long double leg_product = 1;
    for (int window : geometry.windows) {
        for (int i = window; i != 0 && i != 2; i = parents[i]) {
            leg_product *= graph[i][parents[i]];
        }
    }
    if (std::abs(previous.w() - gate_square * leg_product) > tolerance) {
        throw std::runtime_error("tree gate and legs do not reproduce W");
    }
    std::cout << "# summary\t" << geometry.name << '\t' << plan << '\t' << step << '\t'
              << initial.p() << '\t' << previous.p() << '\t' << largest_loss << '\t'
              << largest_loss_step << '\t' << positive << '\t' << negative << '\t'
              << maximum_w_error << '\t' << calibration_name(mode) << '\t'
              << maximum_target_error << '\t' << minimum_grid_increment << '\t'
              << previous.w() / initial.w() << '\t' << gate_square << '\t' << leg_product << '\n';
}

}  // namespace

int main() {
    std::cout << std::setprecision(16)
              << "# beta=0.22; index=4x+2y+z; periodic parallel bonds counted; gate=0-2\n"
              << "# windows: 2x2x2=0,3,5,6; 4x2x2=0,7,8,15\n"
              << "# plan: z0/z1 sets the x-backbone, low/high chooses the next available leaf\n"
              << "# all non-mother neighbors are processed in ascending site order\n"
              << "# forward_delta=p_next-p_previous; its positive part is a return loss\n"
              << "# min_grid_increment compares adjacent tanh_u=i/64 at each move (i=0,...,64)\n"
              << "# summary columns: shape, plan, steps, p_start, p_end, max_return_loss,"
              << " max_loss_step, forward_positive_sum, forward_negative_sum, max_abs_W_drift,"
              << " calibration, max_abs_target_drift, min_grid_increment, W_end_over_W_native,"
              << " gate_transmission_squared, four_leg_product\n"
              << "shape\tplan\tstep\tz\ts\ty\ttanh_u\tW\tG12\tG13\tG14\tG23\tG24\tG34"
              << "\tG1234\tkappa\tp\tforward_delta\tcalibration\tK_plus_2W\n";
    for (Calibration mode : {Calibration::w, Calibration::k_plus_2w}) {
        for (int x : {2, 4}) {
            const Geometry geometry(x);
            for (int backbone : {0, 1}) {
                for (bool descending : {false, true}) run(geometry, backbone, descending, mode);
            }
        }
    }
}

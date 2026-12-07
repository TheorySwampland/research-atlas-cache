// Enumerate the double-current support and the full physical seam trial.
// Build with clang++ -std=c++20 -O3.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <stdexcept>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>

namespace {

using Real = long double;
using Mask = unsigned;
constexpr Real beta = 0.221654626L;
constexpr int ports = 4;
constexpr Mask seam = (1U << ports) - 1;

struct Edge {
    int a, b;
    Mask ends() const { return (1U << a) | (1U << b); }
};

struct HalfBox {
    int depth, sites;
    Mask full, window;
    std::vector<Edge> edges;

    explicit HalfBox(int d)
        : depth(d), sites(ports * depth), full((1U << sites) - 1),
          window(0b1001U << (sites - ports)) {
        for (int v = 0; v < sites; ++v) {
            if (!(v & 1)) edges.push_back({v, v + 1});
            if (!(v & 2)) edges.push_back({v, v + 2});
            if (v + ports < sites) edges.push_back({v, v + ports});
        }
    }
};

using ClusterLaw = std::unordered_map<std::uint64_t, Real>;

int root(const std::array<int, 12>& parent, int v) {
    while (parent[v] != v) v = parent[v];
    return v;
}

ClusterLaw seam_clusters(const HalfBox& box) {
    const int edge_count = static_cast<int>(box.edges.size());
    const Mask support_count = 1U << edge_count;
    const Real t = std::tanh(beta);
    const Real q = t * t;
    std::vector<Real> t_power(edge_count + 1), vacant(edge_count + 1);
    for (int n = 0; n <= edge_count; ++n) {
        t_power[n] = std::pow(t, n);
        vacant[n] = std::pow(1 - q, edge_count - n);
    }

    // The odd-edge set of a single vacuum current has weight t^|A|.
    std::vector<Mask> boundary(support_count), even;
    Real even_normalizer = 0;
    for (Mask a = 0; a < support_count; ++a) {
        if (a) {
            const int i = std::countr_zero(a);
            boundary[a] = boundary[a ^ (1U << i)] ^ box.edges[i].ends();
        }
        if (boundary[a] == 0) {
            even.push_back(a);
            even_normalizer += t_power[std::popcount(a)];
        }
    }

    // Outside A union B, at least one of the two even multiplicities is
    // positive with independent probability q. For fixed final support S,
    // t^|S| times the subset sum below gives t^|A|+|B| q^|S\(A union B)|
    // for each pair of odd sets contained in S.
    std::vector<Real> support(support_count);
    for (Mask a : even) {
        for (Mask b : even) {
            support[a | b] += t_power[std::popcount(a & b)];
        }
    }
    for (int i = 0; i < edge_count; ++i) {
        for (Mask s = 0; s < support_count; ++s) {
            if (s & (1U << i)) support[s] += t * support[s ^ (1U << i)];
        }
    }

    ClusterLaw law;
    for (Mask s = 0; s < support_count; ++s) {
        std::array<int, 12> parent{};
        std::iota(parent.begin(), parent.end(), 0);
        for (Mask active = s; active; active &= active - 1) {
            const auto [a, b] = box.edges[std::countr_zero(active)];
            parent[root(parent, a)] = root(parent, b);
        }
        std::array<Mask, 12> cluster{};
        for (int v = 0; v < box.sites; ++v) cluster[root(parent, v)] |= 1U << v;
        std::uint64_t key = 0;
        for (int z = 0; z < ports; ++z) {
            key |= std::uint64_t(cluster[root(parent, z)]) << (box.sites * z);
        }
        const int size = std::popcount(s);
        law[key] += support[s] * t_power[size] * vacant[size]
                    / (even_normalizer * even_normalizer);
    }
    return law;
}

struct Transition {
    Real stay = 0;
    std::unordered_map<Mask, Real> deletion;
};

using Stage = std::vector<Transition>;

class Trial {
public:
    explicit Trial(const HalfBox& box) : terminal(box.full + 1) {
        for (auto& stage : ledger) stage.resize(box.full + 1);
        const Real p = -std::expm1(-2 * beta);
        for (int k = 0; k < ports; ++k) {
            const Real positive_likelihood = std::exp(-2 * beta * k);
            startup[k] = p * positive_likelihood / (1 + positive_likelihood);
        }
    }

    void advance(const std::array<Mask, ports>& cluster, int z, Mask removed, Real mass) {
        if (z == ports) {
            terminal[removed] += mass;
            return;
        }
        Real fired = 0;
        if (!(removed & (1U << z))) {
            const Mask component = cluster[z];
            // A surviving cluster touching earlier ports failed at all of
            // them. Its sign has odds exp(-2 beta k) after those failures.
            fired = mass * startup[std::popcount(component & ((1U << z) - 1))];
            const Mask after = removed | component;
            ledger[z][removed].deletion[after] += fired;
            advance(cluster, z + 1, after, fired);
        }
        ledger[z][removed].stay += mass - fired;
        advance(cluster, z + 1, removed, mass - fired);
    }

    std::array<Stage, ports> ledger;
    std::vector<Real> terminal;

private:
    std::array<Real, ports> startup{};
};

struct Moments {
    Real second = 0, fourth = 0, rung = 0, second_rung = 0;
};

struct WindowSum {
    Real mass = 0, second = 0, fourth = 0;
};

using RungWeights = std::array<Real, seam + 1>;

class SpinSums {
public:
    explicit SpinSums(const HalfBox& box) : profiles(box.full + 1) {
        const int edges = static_cast<int>(box.edges.size());
        std::vector<Real> weight(2 * edges + 1);
        for (int energy = -edges; energy <= edges; ++energy) {
            weight[energy + edges] = std::exp(beta * energy);
        }
        for (Mask live = 0; live <= box.full; ++live) {
            std::array<std::array<Real, 5>, seam + 1> layer{};
            std::vector<Mask> bonds;
            for (const auto& edge : box.edges) {
                if ((live & edge.ends()) == edge.ends()) bonds.push_back(edge.ends());
            }
            for (Mask plus = live;; plus = (plus - 1) & live) {
                int energy = 0;
                for (Mask bond : bonds) energy += std::popcount(bond & plus) == 1 ? -1 : 1;
                const int m = 2 * std::popcount(plus & box.window) - std::popcount(live & box.window);
                layer[plus & seam][m + 2] += weight[energy + edges];
                if (plus == 0) break;
            }
            for (Mask u = 0; u <= (live & seam); ++u) {
                if (u & ~live) continue;
                for (Mask v = 0; v <= (live & seam); ++v) {
                    if (v & ~live) continue;
                    auto& sum = profiles[live][u ^ v];
                    for (int m = -2; m <= 2; ++m) {
                        for (int n = -2; n <= 2; ++n) {
                            const Real w = layer[u][m + 2] * layer[v][n + 2];
                            const Real x2 = (m + n) * (m + n) / 2.L;
                            sum.mass += w;
                            sum.second += w * x2;
                            sum.fourth += w * x2 * x2;
                        }
                    }
                }
            }
        }
    }

    Moments read_weighted(Mask live, const RungWeights& rung_weight, Mask tested,
                          Real normalization) const {
        Moments result;
        Real mass = 0;
        // Group the two seam spin assignments by their disagreement set.
        // A deleted site cannot disagree, so its rung weight is a constant.
        for (Mask disagreement = 0; disagreement <= seam; ++disagreement) {
            const auto& sum = profiles[live][disagreement];
            const Real w = rung_weight[disagreement];
            const int spin_product = (disagreement & tested) ? -1 : 1;
            mass += w * sum.mass;
            result.second += w * sum.second;
            result.fourth += w * sum.fourth;
            result.rung += w * sum.mass * spin_product;
            result.second_rung += w * sum.second * spin_product;
        }
        return {result.second / (mass * normalization),
                result.fourth / (mass * normalization * normalization),
                result.rung / mass, result.second_rung / (mass * normalization)};
    }

    Moments read(Mask live, Mask rungs, Mask tested = 0, Real normalization = 1) const {
        RungWeights weight{};
        const int rung_count = std::popcount(rungs);
        for (Mask m = 0; m <= seam; ++m) {
            weight[m] = std::exp(beta * (rung_count - 2 * std::popcount(m & rungs)));
        }
        return read_weighted(live, weight, tested, normalization);
    }

private:
    std::vector<std::array<WindowSum, seam + 1>> profiles;
};

Real square(Real x) { return x * x; }

Real negative_fourth(const Moments& moments) { return 3 * square(moments.second) - moments.fourth; }

using Footprint = std::array<Mask, ports>;

struct PartitionMass {
    Real total = 0;
    std::map<Mask, Real> component;
};

using FootprintLaw = std::map<Footprint, PartitionMass>;

FootprintLaw footprint_law(const HalfBox& box, const ClusterLaw& law) {
    FootprintLaw grouped;
    for (const auto& [key, mass] : law) {
        std::array<Mask, ports> distinct{};
        Footprint footprint{};
        Mask seen = 0;
        int count = 0;
        for (int z = 0; z < ports; ++z) {
            if (seen & (1U << z)) continue;
            const Mask cluster = (key >> (box.sites * z)) & box.full;
            seen |= cluster;
            distinct[count] = cluster;
            footprint[count++] = cluster & seam;
        }
        std::sort(footprint.begin(), footprint.end());
        auto& group = grouped[footprint];
        group.total += mass;
        for (int i = 0; i < count; ++i) group.component[distinct[i]] += mass;
    }
    return grouped;
}

enum LossIndex { first, squared, fourth, wide_first, wide_squared, hit_first, hit_squared, loss_count };
using Loss = std::array<Real, loss_count>;

Loss temperature_loss(const HalfBox& box, const FootprintLaw& law, const SpinSums& spin,
                      Real normalization, Mask fixed, Mask ramp, Real s) {
    std::array<Real, seam + 1> strength{}, cosh_strength{}, rates{};
    RungWeights rung_weight{};
    for (Mask m = 0; m <= seam; ++m) {
        strength[m] = beta * std::popcount(m & fixed) + s * std::popcount(m & ramp);
        cosh_strength[m] = std::cosh(strength[m]);
        rates[m] = 2 * std::popcount(m & ramp) / (1 + std::exp(2 * strength[m]));
        rung_weight[m] = std::exp(-2 * strength[m]);
    }
    Real tilted_total = 0;
    std::vector<Real> tilted_component(box.full + 1);
    for (const auto& [footprint, mass] : law) {
        Real tilt = 1;
        for (Mask cluster_seam : footprint) tilt *= cosh_strength[cluster_seam];
        tilted_total += tilt * mass.total;
        for (const auto& [cluster, occurrence] : mass.component) {
            tilted_component[cluster] += tilt * occurrence;
        }
    }

    Loss loss{};
    const Moments full = spin.read_weighted(box.full, rung_weight, 0, normalization);
    const Real d_full = negative_fourth(full);
    for (Mask cluster = 1; cluster <= box.full; ++cluster) {
        const Real rate = rates[cluster & seam];
        if (tilted_component[cluster] == 0 || rate == 0) continue;
        const Real weight = rate * tilted_component[cluster] / tilted_total;
        const Mask live = box.full ^ cluster;
        const Moments deleted = spin.read_weighted(live, rung_weight, 0, normalization);
        const Real x = full.second - deleted.second;
        const Real d_change = d_full - negative_fourth(deleted);
        if (x < -1e-12L || d_change < -1e-12L) throw std::logic_error("negative deletion loss");
        loss[first] += weight * x;
        loss[squared] += weight * square(x);
        loss[fourth] += weight * d_change;
        if (std::popcount(cluster & seam) >= 2) {
            loss[wide_first] += weight * x;
            loss[wide_squared] += weight * square(x);
        }
        if (cluster & box.window) {
            loss[hit_first] += weight * x;
            loss[hit_squared] += weight * square(x);
        }
    }
    return loss;
}

struct Integral {
    Loss fine{}, coarse{};

    void add(const Integral& step) {
        for (int j = 0; j < loss_count; ++j) {
            fine[j] += step.fine[j];
            coarse[j] += step.coarse[j];
        }
    }
};

Integral integrate_segment(const HalfBox& box, const FootprintLaw& law, const SpinSums& spin,
                           Real normalization, Mask fixed, Mask ramp) {
    constexpr int intervals = 128;
    Integral result;
    for (int i = 0; i <= intervals; ++i) {
        const auto loss = temperature_loss(box, law, spin, normalization, fixed, ramp,
                                           beta * i / intervals);
        const bool endpoint = i == 0 || i == intervals;
        const int fine_weight = endpoint ? 1 : (i % 2 == 0 ? 2 : 4);
        const int coarse_weight = endpoint ? 1 : (i % 4 == 0 ? 2 : 4);
        for (int j = 0; j < loss_count; ++j) {
            result.fine[j] += fine_weight * loss[j];
            if (i % 2 == 0) result.coarse[j] += coarse_weight * loss[j];
        }
    }
    for (int j = 0; j < loss_count; ++j) {
        result.fine[j] *= beta / (3 * intervals);
        result.coarse[j] *= 2 * beta / (3 * intervals);
    }
    return result;
}

struct Closure {
    Real refinement = 0, variance_error = 0, fourth_error = 0;
};

Closure check_integral(const Integral& integral, Real a, Real d) {
    const auto& fine = integral.fine;
    Closure error;
    for (int j = 0; j < loss_count; ++j) {
        error.refinement = std::max(error.refinement, std::abs(fine[j] - integral.coarse[j]));
    }
    error.variance_error = std::abs(a - fine[first]);
    error.fourth_error = std::abs(d - fine[fourth] - 3 * fine[squared]);
    if (!(std::max({error.variance_error, error.fourth_error, error.refinement}) < 1e-9L)) {
        throw std::logic_error("temperature integral identity failed");
    }
    return error;
}

bool canonical_order(const std::array<int, ports>& order) {
    // The marked diagonal is preserved by transposition, a half turn,
    // and their product. Keep one order from each orbit.
    constexpr std::array<std::array<int, ports>, 3> symmetries{{
        {0, 2, 1, 3}, {3, 2, 1, 0}, {3, 1, 2, 0}
    }};
    for (const auto& symmetry : symmetries) {
        auto image = order;
        for (int& port : image) port = symmetry[port];
        if (image < order) return false;
    }
    return true;
}

void print_path(int depth, std::string_view name, const Integral& integral, Real uniform_square,
                Real a_endpoint, Real d_endpoint) {
    const auto error = check_integral(integral, a_endpoint, d_endpoint);
    const auto& fine = integral.fine;
    const Real square_term = 3 * fine[squared];
    std::cout << depth << '\t' << name << '\t' << fine[first] << '\t' << square_term << '\t'
              << square_term - uniform_square << '\t' << square_term / uniform_square
              << '\t' << fine[fourth] << '\t' << d_endpoint << '\t' << error.refinement
              << '\t' << error.variance_error << '\t' << error.fourth_error << '\n';
}

void compare_paths(const HalfBox& box, const FootprintLaw& law, const SpinSums& spin, Real normalization,
                   const Integral& uniform, Real a_endpoint, Real d_endpoint) {
    const Real uniform_square = 3 * uniform.fine[squared];
    print_path(box.depth, "uniform", uniform, uniform_square, a_endpoint, d_endpoint);
    std::array<std::array<std::optional<Integral>, ports>, seam + 1> segments;
    const auto integrate = [&](Mask fixed, Mask ramp) {
        return integrate_segment(box, law, spin, normalization, fixed, ramp);
    };
    std::array<int, ports> order{0, 1, 2, 3};
    do {
        if (!canonical_order(order)) continue;
        std::string name;
        Integral total;
        Mask fixed = 0;
        for (int port : order) {
            name += static_cast<char>('0' + port);
            auto& segment = segments[fixed][port];
            if (!segment) segment = integrate(fixed, 1U << port);
            total.add(*segment);
            fixed |= 1U << port;
        }
        print_path(box.depth, name, total, uniform_square, a_endpoint, d_endpoint);
    } while (std::next_permutation(order.begin(), order.end()));
    constexpr Mask diagonal = 0b1001;
    constexpr Mask other = seam ^ diagonal;
    Integral diagonal_first = integrate(0, diagonal);
    diagonal_first.add(integrate(diagonal, other));
    print_path(box.depth, "03_then_12", diagonal_first, uniform_square, a_endpoint, d_endpoint);
    Integral other_first = integrate(0, other);
    other_first.add(integrate(other, diagonal));
    print_path(box.depth, "12_then_03", other_first, uniform_square, a_endpoint, d_endpoint);
}

void temperature_probe(const HalfBox& box, const ClusterLaw& law, const SpinSums& spin,
                       Real normalization, bool paths) {
    const auto grouped = footprint_law(box, law);
    const auto uniform = integrate_segment(box, grouped, spin, normalization, 0, seam);
    const auto start = spin.read(box.full, 0, 0, normalization);
    const auto end = spin.read(box.full, seam, 0, normalization);
    const Real a_endpoint = end.second - start.second;
    const Real d_endpoint = negative_fourth(end) - negative_fourth(start);
    if (paths) {
        compare_paths(box, grouped, spin, normalization, uniform, a_endpoint, d_endpoint);
        return;
    }
    const auto& fine = uniform.fine;
    const auto error = check_integral(uniform, a_endpoint, d_endpoint);

    std::cout << box.depth << '\t' << a_endpoint << '\t' << fine[first] << '\t'
              << fine[squared] / fine[first] << '\t' << 3 * fine[squared] << '\t' << fine[fourth]
              << '\t' << d_endpoint << '\t' << 3 * fine[squared] / d_endpoint
              << '\t' << fine[wide_first] / fine[first] << '\t' << fine[wide_squared] / fine[squared]
              << '\t' << fine[hit_first] / fine[first] << '\t' << fine[hit_squared] / fine[squared]
              << '\t' << error.refinement << '\t' << error.variance_error << '\t' << error.fourth_error << '\n';
}

struct Share {
    Real binary = 0, geometry = 0, full = 0;

    void add(const Share& step) {
        binary += step.binary;
        geometry += step.geometry;
        full += step.full;
    }
};

void print_share(const Share& share) {
    std::cout << '\t' << share.binary << '\t' << share.geometry << '\t' << share.full
              << '\t' << share.geometry / share.full;
}

enum class Mode { trial, temperature, paths };

void probe(int depth, Mode mode) {
    const HalfBox box(depth);
    const auto law = seam_clusters(box);
    const SpinSums spin(box);
    const Real normalization = spin.read(box.full, 0).second;
    if (mode != Mode::trial) {
        temperature_probe(box, law, spin, normalization, mode == Mode::paths);
        return;
    }
    Trial trial(box);
    for (const auto& [key, mass] : law) {
        std::array<Mask, ports> cluster{};
        for (int z = 0; z < ports; ++z) cluster[z] = (key >> (box.sites * z)) & box.full;
        trial.advance(cluster, 0, 0, mass);
    }

    const Moments start = spin.read(box.full, 0, 0, normalization);
    const Real p = -std::expm1(-2 * beta);
    Real max_martingale_error = 0, max_startup_error = 0, max_split_error = 0;
    Share total;
    for (int z = 0; z < ports; ++z) {
        const Mask tested = 1U << z;
        const Mask earlier = tested - 1;
        Real reach = 0, startup = 0;
        Share step;
        // The current graph state is sufficient after complete revelation:
        // frozen components have zero edges into the remaining pair of flows.
        for (Mask removed = 0; removed <= box.full; ++removed) {
            const auto& transition = trial.ledger[z][removed];
            if ((removed & tested) || transition.stay == 0) continue;
            const Mask live = box.full ^ removed;
            const Mask rungs = live & earlier;
            const Moments current = spin.read(live, rungs, tested, normalization);
            const Real fail = spin.read(live, rungs | tested, 0, normalization).second;
            Real success_mass = 0, success_second = 0;
            std::vector<std::pair<Real, Real>> outcomes;
            for (const auto& [after, mass] : transition.deletion) {
                const Mask survivor = box.full ^ after;
                const Real next = spin.read(survivor, earlier & survivor, 0, normalization).second;
                if (next > current.second + 1e-14L) throw std::logic_error("deletion increased variance");
                outcomes.emplace_back(mass, next);
                success_mass += mass;
                success_second += mass * next;
            }
            const Real state_mass = transition.stay + success_mass;
            const Real pi = p * (1 - current.rung) / 2;
            const Real covariance = current.second_rung - current.second * current.rung;
            const Real startup_average = success_second / success_mass;
            const Real binary = transition.stay * square(fail - current.second)
                                + success_mass * square(startup_average - current.second);
            const Real binary_formula = state_mass * p * square(covariance)
                                        / (2 * (1 - current.rung) * (1 - pi));
            max_split_error = std::max(max_split_error, std::abs(binary - binary_formula) / state_mass);
            max_startup_error = std::max(max_startup_error, std::abs(success_mass / state_mass - pi));
            max_martingale_error = std::max(max_martingale_error,
                std::abs((transition.stay * fail + success_second) / state_mass - current.second));
            step.binary += binary;
            step.full += transition.stay * square(fail - current.second);
            for (const auto& [mass, next] : outcomes) {
                step.geometry += mass * square(next - startup_average);
                step.full += mass * square(next - current.second);
            }
            reach += state_mass;
            startup += success_mass;
        }
        total.add(step);
        std::cout << depth << '\t' << z << '\t' << reach << '\t' << startup;
        print_share(step);
        std::cout << '\n';
    }

    Real mass = 0, end_m2 = 0, end_m4 = 0, v_var = 0;
    for (Mask removed = 0; removed <= box.full; ++removed) {
        const Real w = trial.terminal[removed];
        if (w == 0) continue;
        const Mask live = box.full ^ removed;
        const Moments end = spin.read(live, seam & live, 0, normalization);
        mass += w;
        end_m2 += w * end.second;
        end_m4 += w * end.fourth;
        v_var += w * square(end.second - start.second);
    }
    const auto parent = spin.read(box.full, seam, 0, normalization);
    const Real d_start = 3 * square(start.second) - start.fourth;
    const Real d_end = 3 * (v_var + 2 * start.second * end_m2 - square(start.second)) - end_m4;
    const Real d_parent = 3 * square(parent.second) - parent.fourth;
    const Real error = std::max({max_martingale_error, max_startup_error, max_split_error,
        std::abs(mass - 1), std::abs(end_m2 - start.second), std::abs(end_m4 - start.fourth),
        std::abs(total.full - v_var), std::abs(total.full - total.binary - total.geometry),
        std::abs(d_end - d_start - 3 * total.full)});
    if (!(error < 1e-12L && d_parent >= d_end)) throw std::logic_error("trial identity failed");
    std::cout << depth << "\ttotal\t-\t-";
    print_share(total);
    std::cout << "\n# depth=" << depth << " half_variance=" << normalization
              << " d_start=" << d_start << " E_d_end=" << d_end << " d_parent=" << d_parent
              << " max_identity_error=" << error << '\n';
}

} // namespace

int main(int argc, char** argv) {
    Mode mode = Mode::trial;
    if (argc > 1) {
        if (argc == 2 && std::string_view(argv[1]) == "--temperature") mode = Mode::temperature;
        else if (argc == 2 && std::string_view(argv[1]) == "--temperature-path") mode = Mode::paths;
        else throw std::invalid_argument("expected [--temperature or --temperature-path]");
    }
    std::cout << std::setprecision(15) << "# beta=" << beta << '\n';
    if (mode == Mode::temperature) {
        std::cout << "# composite Simpson quadrature, 128 intervals with 64-interval check\n"
                  << "depth\tA_endpoint\tA_integrated\tE_Q_x\tsquared_term\toriginal_fourth_term"
                  << "\tfourth_increment\tsquared_term_share\tQ_footprint_ge_2\tsquared_footprint_ge_2_share"
                  << "\tQ_hits_window\tsquared_hits_window_share\tquadrature_change\tA_error\tfourth_error\n";
    } else if (mode == Mode::paths) {
        std::cout << "# composite Simpson quadrature, each segment uses 128 intervals with 64-interval check\n"
                  << "depth\tpath\tA_integrated\tsquared_term\tdifference_from_uniform\tratio_to_uniform"
                  << "\toriginal_fourth_term\tfourth_increment\tquadrature_change\tA_error\tfourth_error\n";
    } else {
        std::cout << "depth\tport\tP_test\tP_start\tbinary\tgeometry\tfull\tgeometry_fraction\n";
    }
    probe(2, mode);
    probe(3, mode);
}

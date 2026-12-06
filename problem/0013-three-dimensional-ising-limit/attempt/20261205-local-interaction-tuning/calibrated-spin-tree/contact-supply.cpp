// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#define main ordinary_main
#include "ordinary.cpp"
#undef main

#include <tuple>

namespace {

struct InterfaceBond {
    int room;
    int wall;
    int group;
};

std::vector<InterfaceBond> low_room_interface(const Grid& grid) {
    std::vector<InterfaceBond> bonds;
    for (const auto [a, b] : grid.bonds) {
        const int group = room_contact_group(grid.length, a, b);
        if (group >= 0 && contact_meets_low_room(grid.length, a, b)) {
            const bool a_on_wall = room_on_wall(grid.length, room_coordinates(grid.length, a));
            bonds.push_back({a_on_wall ? b : a, a_on_wall ? a : b, group});
        }
    }
    return bonds;
}

struct RootPair {
    int room;
    int exterior;
    int group;

    auto roots() const { return std::tie(room, exterior); }
};

struct ContactMass {
    double room = 0;
    double cut = 0;
    double native = 0;
};

struct LowerBound {
    double mass = 0;
    double first = 0;
    int nonzero_sweeps = 0;
};

using GroupProfile = std::array<double, 3>;

class SupplyMoments {
public:
    SupplyMoments(const Grid& grid, int side, double beta, const std::vector<GroupProfile>& fractions)
        : contact(low_room_interface(grid)), totals(contact.size()), lower(fractions.size()),
          geometry(make_geometry(grid, side, {(grid.length - 5 * side / 2) / 2,
                                               (grid.length - 5 * side / 2) / 2,
                                               (grid.length - 5 * side / 2) / 2})),
          weight(window_weight(side)), mass(grid.volume) {
        for (const auto& profile : fractions) {
            auto& row = probability.emplace_back();
            auto& log_closed = log_failure.emplace_back();
            for (int group = 0; group < 3; ++group) {
                row[group] = std::tanh(beta * profile[group]);
                log_closed[group] = std::log1p(-row[group]);
            }
        }
        root_pairs.reserve(contact.size());
        touched.reserve(4 * weight.size());
    }

    void measure(DSU& dsu, bool cut) {
        const auto& corners = tetrahedra[0];
        for (int window = 0; window < 4; ++window) {
            const auto& sites = geometry[corners[window]];
            for (std::size_t i = 0; i < weight.size(); ++i) {
                const int root = dsu.root(sites[i]);
                auto& entry = mass[root];
                if (entry == Mass{}) touched.push_back(root);
                const int component = (window != 0);
                entry[component] += weight[i] / (component ? 3 : 1);
            }
        }
        for (std::size_t i = 0; i < contact.size(); ++i) {
            const auto [u, v, group] = contact[i];
            const int exterior = dsu.root(v);
            const double exterior_mass = mass[exterior][1];
            if (cut) {
                const int room = dsu.root(u);
                const double room_mass = mass[room][0];
                totals[i].room += room_mass;
                totals[i].cut += exterior_mass;
                if (room_mass > 0 && exterior_mass > 0) root_pairs.push_back({room, exterior, group});
            } else {
                totals[i].native += exterior_mass;
            }
        }
        if (cut) {
            measure_lower();
        } else {
            for (int root : touched) native_pair += mass[root][0] * mass[root][1];
        }
        for (int root : touched) mass[root] = {};
        touched.clear();
    }

    void write(int samples) const {
        std::cout << std::setprecision(17) << "{\n  \"sweeps\": " << samples
                  << ",\n  \"native_pair\": " << native_pair / samples << ",\n  \"lower\": [\n";
        for (std::size_t i = 0; i < lower.size(); ++i) {
            const auto& item = lower[i];
            std::cout << (i == 0 ? "    " : ",\n    ") << "{\"value\": " << item.mass / samples
                      << ", \"joint_first\": " << item.first / samples
                      << ", \"positive_sweeps\": " << item.nonzero_sweeps << '}';
        }
        std::cout << "\n  ],\n  \"contact_columns\": [\"u\", \"v\", \"group\", \"F_A\", \"F_E\", \"F_I\"],"
                     "\n  \"contact\": [\n";
        for (std::size_t i = 0; i < contact.size(); ++i) {
            const auto [room, wall, group] = contact[i];
            const auto& value = totals[i];
            std::cout << (i == 0 ? "    " : ",\n    ") << '[' << room << ", " << wall << ", " << group
                      << ", " << value.room / samples << ", " << value.cut / samples
                      << ", " << value.native / samples << ']';
        }
        std::cout << "\n  ]\n}\n";
    }

private:
    using Mass = std::array<double, 2>;

    std::vector<InterfaceBond> contact;
    std::vector<ContactMass> totals;
    std::vector<LowerBound> lower;
    const Geometry geometry;
    const std::vector<double> weight;
    std::vector<Mass> mass;
    std::vector<int> touched;
    std::vector<RootPair> root_pairs;
    std::vector<GroupProfile> probability;
    std::vector<GroupProfile> log_failure;
    double native_pair = 0;

    void measure_lower() {
        // Weighted pairs of sites in two distinct cut clusters are counted once.
        // Contact opens can be independently thinned to their FK lower probabilities tanh(J).
        std::sort(root_pairs.begin(), root_pairs.end(), [](const auto& x, const auto& y) {
            return x.roots() < y.roots();
        });
        std::vector<double> sweep_lower(lower.size());
        for (auto first = root_pairs.begin(); first != root_pairs.end();) {
            auto last = first;
            std::array<int, 3> count{};
            do {
                ++count[last->group];
                ++last;
            } while (last != root_pairs.end() && last->roots() == first->roots());

            const double weight = mass[first->room][0] * mass[first->exterior][1];
            for (std::size_t i = 0; i < lower.size(); ++i) {
                const double log_closed = std::inner_product(
                    count.begin(), count.end(), log_failure[i].begin(), 0.0);
                sweep_lower[i] += weight * -std::expm1(log_closed);
                lower[i].first += weight * std::inner_product(
                    count.begin(), count.end(), probability[i].begin(), 0.0);
            }
            first = last;
        }
        for (std::size_t i = 0; i < lower.size(); ++i) {
            lower[i].mass += sweep_lower[i];
            lower[i].nonzero_sweeps += (sweep_lower[i] > 0);
        }
        root_pairs.clear();
    }
};

void run_supply(int side, int burn, int samples, std::uint64_t cut_seed, std::uint64_t native_seed,
                double beta, const std::vector<GroupProfile>& fraction) {
    const Grid grid(6 * side, false);
    SupplyMoments moments(grid, side, beta, fraction);
    for (bool cut : {true, false}) {
        OrdinaryChain chain(grid, beta, cut ? GroupProfile{0, 0, 0} : GroupProfile{1, 1, 1},
                            cut ? cut_seed : native_seed, true);
        for (int sweep = 0; sweep < burn; ++sweep) chain.sweep();
        for (int sweep = 0; sweep < samples; ++sweep) {
            chain.sweep();
            moments.measure(chain.dsu, cut);
        }
    }
    moments.write(samples);
}

} // namespace

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc < 10 || (argc - 7) % 3 != 0) {
            throw std::runtime_error(
                "usage: contact-supply R burn samples cut-seed native-seed beta t0 t1 t2 [t0 t1 t2 ...]");
        }
        const int side = parse_integer<int>(argv[1]);
        const int burn = parse_integer<int>(argv[2]);
        const int samples = parse_integer<int>(argv[3]);
        const auto cut_seed = parse_integer<std::uint64_t>(argv[4]);
        const auto native_seed = parse_integer<std::uint64_t>(argv[5]);
        const double beta = parse_real(argv[6]);
        if ((side != 4 && side != 8) || burn < 0 || samples <= 0 || cut_seed == native_seed ||
            beta < 0 || std::tanh(beta) >= 1) {
            throw std::runtime_error("expected R=4 or 8, burn >= 0, samples > 0, distinct seeds and 0 <= tanh(beta) < 1");
        }
        std::vector<GroupProfile> fraction;
        for (int i = 7; i < argc; i += 3) {
            auto& profile = fraction.emplace_back();
            for (int j = 0; j < 3; ++j) {
                profile[j] = parse_real(argv[i + j]);
                if (profile[j] < 0 || profile[j] > 1) {
                    throw std::runtime_error("expected contact fractions in [0,1]");
                }
            }
        }
        run_supply(side, burn, samples, cut_seed, native_seed, beta, fraction);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}

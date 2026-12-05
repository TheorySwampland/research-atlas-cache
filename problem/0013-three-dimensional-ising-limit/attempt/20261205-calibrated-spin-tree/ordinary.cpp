#define FOUR_WINDOW_MC_NO_MAIN
#include "../20261205-critical-quartic-family/four-window-mc.cpp"
#include "room-geometry.hpp"

namespace {

struct ContactBond {
    int a;
    int b;
    double occupation;
};

bool contact_meets_low_room(int length, int a, int b) {
    const auto point_a = room_coordinates(length, a);
    const auto interior = room_on_wall(length, point_a) ? room_coordinates(length, b) : point_a;
    return std::all_of(interior.begin(), interior.end(), [length](int c) { return c < length / 2; });
}

struct OrdinaryChain {
    DSU dsu;
    RNG rng;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> color;
    std::vector<ContactBond> bonds;

    OrdinaryChain(const Grid& grid, double beta, const std::array<double, 3>& fraction,
                  std::uint64_t seed, bool one_room = false)
        : dsu(grid.volume), rng(seed), spin(grid.volume), color(grid.volume) {
        const double native = -std::expm1(-2 * beta);
        std::array<double, 3> occupation{};
        for (int group = 0; group < 3; ++group) {
            occupation[group] = -std::expm1(-2 * beta * fraction[group]);
        }
        bonds.reserve(grid.bonds.size());
        for (const auto [a, b] : grid.bonds) {
            const int group = room_contact_group(grid.length, a, b);
            const bool soften = group >= 0 && (!one_room || contact_meets_low_room(grid.length, a, b));
            const double probability = soften ? occupation[group] : native;
            if (probability > 0) bonds.push_back({a, b, probability});
        }
        for (auto& value : spin) value = rng.bit();
    }

    void sweep() {
        dsu.clear();
        for (const auto [a, b, probability] : bonds) {
            if (spin[a] == spin[b] && rng.unit() < probability) dsu.join(a, b);
        }
        for (std::size_t u = 0; u < spin.size(); ++u) {
            if (dsu.p[u] < 0) color[u] = rng.bit();
        }
        for (std::size_t u = 0; u < spin.size(); ++u) spin[u] = color[dsu.root(int(u))];
    }
};

using WindowMass = std::array<double, 4>;

struct TetrahedronMoments {
    Moments mean;
    double low_variance;
    double other_variance;
    std::array<double, 6> pairs;
};

struct OrdinaryMoments {
    std::vector<WindowMass> mass;
    std::vector<int> touched;

    explicit OrdinaryMoments(int volume) : mass(volume) {}

    TetrahedronMoments measure(const Geometry& geometry, const std::vector<double>& weight, DSU& dsu) {
        const auto& corners = tetrahedra[0];
        for (int window = 0; window < 4; ++window) {
            const auto& sites = geometry[corners[window]];
            for (std::size_t i = 0; i < weight.size(); ++i) {
                const int root = dsu.root(sites[i]);
                auto& entry = mass[root];
                if (entry == WindowMass{}) touched.push_back(root);
                entry[window] += weight[i];
            }
        }

        double variance = 0, low_variance = 0, other_variance = 0, common = 0;
        double ab = 0, ac = 0, ad = 0, bc = 0, bd = 0, cd = 0;
        for (int root : touched) {
            const auto [a, b, c, d] = mass[root];
            variance += a * a + b * b + c * c + d * d;
            low_variance += a * a;
            other_variance += b * b + c * c + d * d;
            ab += a * b;
            ac += a * c;
            ad += a * d;
            bc += b * c;
            bd += b * d;
            cd += c * d;
            common += (a * b) * (c * d);
            mass[root] = {};
        }
        touched.clear();
        // Subtract two of the three pairing contributions when one cluster meets all windows.
        return {{variance / 4, (ab + ac + ad + bc + bd + cd) / 6,
                 ab * cd + ac * bd + ad * bc - 2 * common},
                low_variance, other_variance / 3, {ab, ac, ad, bc, bd, cd}};
    }
};

double parse_real(std::string_view value) {
    std::size_t parsed;
    const double result = std::stod(std::string(value), &parsed);
    if (parsed != value.size() || !std::isfinite(result)) throw std::runtime_error("invalid real argument");
    return result;
}

void run(int side, int burn, int samples, std::uint64_t seed,
         const std::array<double, 3>& fraction, double beta, bool one_room) {
    const Grid grid(6 * side, false);
    const int margin = grid.length - side - 3 * side / 2;
    const int start = margin / 2;
    const auto geometry = make_geometry(grid, side, {start, start, start});
    const auto weight = window_weight(side);
    OrdinaryChain chain(grid, beta, fraction, seed, one_room);
    OrdinaryMoments moments(grid.volume);
    for (int sweep = 0; sweep < burn; ++sweep) chain.sweep();
    std::cout << "V,C,F4";
    // Pair subscripts index the four slots in tetrahedra[0].
    if (one_room) std::cout << ",V1,Vo,C1,Co,C01,C02,C03,C12,C13,C23";
    std::cout << '\n' << std::setprecision(16);
    for (int sweep = 0; sweep < samples; ++sweep) {
        chain.sweep();
        const auto [mean, low_variance, other_variance, pairs] =
            moments.measure(geometry, weight, chain.dsu);
        std::cout << mean.variance << ',' << mean.pair << ',' << mean.fourth;
        if (one_room) {
            const auto [ab, ac, ad, bc, bd, cd] = pairs;
            std::cout << ',' << low_variance << ',' << other_variance
                      << ',' << (ab + ac + ad) / 3 << ',' << (bc + bd + cd) / 3;
            for (double pair : pairs) std::cout << ',' << pair;
        }
        std::cout << '\n';
    }
}

} // namespace

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        const bool one_room = argc > 1 && std::string_view(argv[1]) == "--one-room";
        if (one_room) {
            --argc;
            ++argv;
        }
        if (argc != 5 && argc != 8 && argc != 9) {
            throw std::runtime_error("usage: ordinary [--one-room] R burn samples seed [t0 t1 t2 [beta]]");
        }
        const int side = parse_integer<int>(argv[1]);
        const int burn = parse_integer<int>(argv[2]);
        const int samples = parse_integer<int>(argv[3]);
        const auto seed = parse_integer<std::uint64_t>(argv[4]);
        const auto length = 6 * std::int64_t(side);
        if (side < 4 || side % 4 != 0 || length > std::numeric_limits<int>::max() ||
            length * length > std::numeric_limits<int>::max() / length || burn < 0 || samples <= 0) {
            throw std::runtime_error("expected positive R divisible by 4 with L^3 in range, burn >= 0, samples > 0");
        }
        std::array<double, 3> fraction{1, 1, 1};
        if (argc >= 8) {
            for (int group = 0; group < 3; ++group) {
                fraction[group] = parse_real(argv[group + 5]);
                if (fraction[group] < 0 || fraction[group] > 1) {
                    throw std::runtime_error("expected contact fractions in [0,1]");
                }
            }
        }
        const double beta = argc == 9 ? parse_real(argv[8]) : 0.221654626;
        if (beta < 0) throw std::runtime_error("expected beta >= 0");
        run(side, burn, samples, seed, fraction, beta, one_room);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}

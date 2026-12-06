// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// CLI: running-quartic-mc L R lambda a burn samples seed.
#define FOUR_WINDOW_MC_NO_MAIN
#include "four-window-mc.cpp"

#include <string>

namespace {

struct QuarticHeatBath {
    const double lambda, a;
    const double quartic_precision, quartic_root, well;

    QuarticHeatBath(double lambda, double a)
        : lambda(lambda), a(a), quartic_precision(std::sqrt(lambda)),
          quartic_root(std::cbrt(lambda)), well(std::sqrt(std::max(0.0, -a) / 4) / quartic_precision) {}

    double draw(double field, RNG& rng, std::normal_distribution<double>& normal) const {
        if (a > 0) {
            const double mean = field / a;
            const double typical_square = mean * mean + 1 / a;
            if (lambda * typical_square * typical_square < 0.04) {
                const double sd = 1 / std::sqrt(a);
                for (;;) {
                    const double x = mean + sd * normal(rng.rng);
                    const double square = x * x;
                    if (rng.unit() < std::exp(-lambda * square * square)) return x;
                }
            }
        }

        const double h = std::abs(field);
        const double cubic = std::cbrt(h / 4) / quartic_root;
        // Approach the favored mode from above. The envelope is exact for any reference radius.
        double reference = a > 0 ? std::min(cubic, h / a) : well + cubic;
        for (int step = 0; step < 3 && reference > 0; ++step) {
            const double q = lambda * reference * reference;
            reference -= (reference * (a + 4 * q) - h) / (a + 12 * q);
        }

        const double q = lambda * reference * reference;
        const double precision = a + 6 * q;
        if (precision < quartic_precision) {
            // A tangent in x^2 gives an integrable envelope even at a = field = 0.
            const double v = (quartic_precision - a) / (4 * lambda);
            const double mean = field / quartic_precision;
            const double sd = 1 / std::sqrt(quartic_precision);
            for (;;) {
                const double x = mean + sd * normal(rng.rng);
                const double delta = x * x - v;
                if (rng.unit() < std::exp(-lambda * delta * delta)) return x;
            }
        }

        // On r >= 0 the part of the favored potential above the quadratic envelope
        // is lambda*(r-reference)^2*(r^2+2*r*reference). The other sign adds 2*h*r.
        const double mean = (h + 2 * q * reference) / precision;
        const double sd = 1 / std::sqrt(precision);
        if (!std::isfinite(mean) || !std::isfinite(sd)) {
            throw std::runtime_error("nonfinite single-site proposal");
        }
        for (;;) {
            const double radius = mean + sd * normal(rng.rng);
            if (radius <= 0) continue;
            const bool other_sign = rng.bit();
            const double delta = radius - reference;
            double penalty = lambda * delta * delta * radius * (radius + 2 * reference);
            if (other_sign) penalty += 2 * h * radius;
            if (rng.unit() < std::exp(-penalty)) {
                return other_sign ? -std::copysign(radius, field) : std::copysign(radius, field);
            }
        }
    }
};

struct NeighborRow {
    std::array<int, 6> site{};
    int count = 0;
};

struct ScalarChain {
    const Grid& grid;
    const QuarticHeatBath heat_bath;
    std::vector<NeighborRow> adjacent;
    std::array<std::vector<int>, 2> checkerboard;
    DSU dsu;
    RNG rng;
    std::normal_distribution<double> normal;
    std::vector<double> x;
    std::vector<unsigned char> spin, color;
    std::vector<int> cluster;

    ScalarChain(const Grid& grid, double lambda, double a, std::uint64_t seed)
        : grid(grid), heat_bath(lambda, a), adjacent(grid.volume), dsu(grid.volume), rng(seed),
          x(grid.volume), spin(grid.volume), color(grid.volume), cluster(grid.volume) {
        for (const auto [u, v] : grid.bonds) {
            adjacent[u].site[adjacent[u].count++] = v;
            adjacent[v].site[adjacent[v].count++] = u;
        }
        for (int i = 0; i < grid.length; ++i) {
            for (int j = 0; j < grid.length; ++j) {
                for (int k = 0; k < grid.length; ++k) {
                    checkerboard[(i + j + k) & 1].push_back(grid.site(i, j, k));
                }
            }
        }
    }

    void sweep() {
        for (const auto& sublattice : checkerboard) {
            for (const int u : sublattice) {
                const auto& neighbor = adjacent[u];
                double field = 0;
                for (int j = 0; j < neighbor.count; ++j) field += x[neighbor.site[j]];
                x[u] = heat_bath.draw(field / 6, rng, normal);
                spin[u] = !std::signbit(x[u]);
            }
        }

        dsu.clear();
        for (const auto [u, v] : grid.bonds) {
            if (spin[u] == spin[v] && rng.unit() < -std::expm1(-std::abs(x[u] * x[v]) / 3)) {
                dsu.join(u, v);
            }
        }
        for (int u = 0; u < grid.volume; ++u) {
            if (dsu.p[u] < 0) color[u] = rng.bit();
        }
        for (int u = 0; u < grid.volume; ++u) {
            cluster[u] = dsu.root(u);
            spin[u] = color[cluster[u]];
            x[u] = spin[u] ? std::abs(x[u]) : -std::abs(x[u]);
        }
    }
};

std::vector<Geometry> centered_placements(const Grid& grid, int side) {
    const int margin = grid.length - 5 * side / 2;
    std::vector<Geometry> result;
    for (int i = margin / 2; i <= (margin + 1) / 2; ++i) {
        for (int j = margin / 2; j <= (margin + 1) / 2; ++j) {
            for (int k = margin / 2; k <= (margin + 1) / 2; ++k) {
                result.push_back(make_geometry(grid, side, {i, j, k}));
            }
        }
    }
    return result;
}

void run_quartic(int length, int side, double lambda, double a, int burn, int samples,
                 std::uint64_t seed) {
    const Grid grid(length, false);
    ScalarChain chain(grid, lambda, a, seed);
    const auto weight = window_weight(side);
    const auto placements = centered_placements(grid, side);
    ClusterMoments cluster_moments(grid.volume);

    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "S2,S4,Ex,V,C,W,Vfk,Cfk,Wfk\n" << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        chain.sweep();
        double second = 0, fourth = 0, energy = 0;
        for (double x : chain.x) {
            const double square = x * x;
            second += square;
            fourth += square * square;
        }
        for (const auto [u, v] : grid.bonds) energy += chain.x[u] * chain.x[v];
        if (!std::isfinite(second) || !std::isfinite(fourth) || !std::isfinite(energy)) {
            throw std::runtime_error("nonfinite scalar moment");
        }
        const auto direct = measure_spin(placements, weight, chain.spin);
        const auto fk = cluster_moments.measure(placements, weight, chain.cluster);
        std::cout << second << ',' << fourth << ',' << energy << ','
                  << direct.variance << ',' << direct.pair << ',' << direct.fourth << ','
                  << fk.variance << ',' << fk.pair << ',' << fk.fourth << '\n';
    }
}

double real_parameter(std::string_view arg) {
    std::size_t parsed;
    const double value = std::stod(std::string(arg), &parsed);
    if (parsed != arg.size() || !std::isfinite(value)) throw std::runtime_error("invalid real argument");
    return value;
}

} // namespace

#ifndef RUNNING_QUARTIC_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 8) throw std::runtime_error("usage: running-quartic-mc L R lambda a burn samples seed");
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        const double lambda = real_parameter(argv[3]);
        const double a = real_parameter(argv[4]);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        if (side < 2 || side % 2 != 0 || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be positive and even, and L a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        if (lambda <= 0 || burn < 0 || samples <= 0) {
            throw std::runtime_error("expected lambda > 0, burn >= 0, and samples > 0");
        }
        run_quartic(length, side, lambda, a, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

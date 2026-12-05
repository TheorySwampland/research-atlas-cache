// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// CLI: L R [z] K1 K2 K3 burn samples seed. The default z is 1/12.
#define FOUR_WINDOW_MC_NO_MAIN
#include "four-window-mc.cpp"

namespace {

struct Neighbors {
    std::array<int, 6> sites{};
    int count = 0;
};

struct RadialLattice {
    Grid grid;
    std::vector<Neighbors> neighbors;
    std::array<std::vector<int>, 2> checkerboard;
    std::vector<Edge> diagonal;
    std::vector<Edge> axial;

    explicit RadialLattice(int length) : grid(length, false), neighbors(grid.volume) {
        for (const auto [a, b] : grid.bonds) {
            neighbors[a].sites[neighbors[a].count++] = b;
            neighbors[b].sites[neighbors[b].count++] = a;
        }
        for (int x = 0; x < length; ++x) {
            for (int y = 0; y < length; ++y) {
                for (int z = 0; z < length; ++z) {
                    const int u = grid.site(x, y, z);
                    checkerboard[(x + y + z) & 1].push_back(u);
                    const std::array xyz{x, y, z};
                    const std::array stride{length * length, length, 1};
                    for (int a = 0; a < 3; ++a) {
                        if (xyz[a] + 2 < length) axial.push_back({u, u + 2 * stride[a]});
                        if (xyz[a] + 1 >= length) continue;
                        for (int b = a + 1; b < 3; ++b) {
                            if (xyz[b] + 1 >= length) continue;
                            diagonal.push_back({u, u + stride[a] + stride[b]});
                            diagonal.push_back({u + stride[a], u + stride[b]});
                        }
                    }
                }
            }
        }
    }
};

double positive_normal(double mean, RNG& rng, std::normal_distribution<double>& standard) {
    if (mean >= 0) {
        double radius;
        do { radius = mean + standard(rng.rng); } while (radius <= 0);
        return radius;
    }

    // Exponential rejection for a standard normal above the threshold -mean.
    const double threshold = -mean;
    const double rate = (threshold + std::hypot(threshold, 2.0)) / 2;
    for (;;) {
        const double radius = -std::log1p(-rng.unit()) / rate;
        const double residual = radius + threshold - rate;
        if (radius > 0 && rng.unit() < std::exp(-0.5 * residual * residual)) return radius;
    }
}

struct RadialChain {
    const RadialLattice& lattice;
    const double radial_coupling;
    const std::array<double, 3> coupling;
    DSU dsu;
    RNG rng;
    std::normal_distribution<double> standard;
    std::vector<double> signed_radius;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> flip;
    std::vector<int> cluster;

    RadialChain(const RadialLattice& lattice, double z, std::array<double, 3> coupling,
                std::uint64_t seed)
        : lattice(lattice), radial_coupling(z), coupling(coupling), dsu(lattice.grid.volume), rng(seed),
          signed_radius(lattice.grid.volume), spin(lattice.grid.volume), flip(lattice.grid.volume),
          cluster(lattice.grid.volume) {
        for (auto& s : spin) s = rng.bit();
        if (z != 0) {
            for (int u = 0; u < lattice.grid.volume; ++u) {
                signed_radius[u] = (2 * spin[u] - 1) * std::abs(standard(rng.rng));
            }
        }
    }

    void update_radii() {
        for (const auto& color : lattice.checkerboard) {
            for (const int u : color) {
                const auto& adj = lattice.neighbors[u];
                double field = 0;
                for (int j = 0; j < adj.count; ++j) field += signed_radius[adj.sites[j]];
                const int sign = 2 * spin[u] - 1;
                signed_radius[u] = sign * positive_normal(radial_coupling * sign * field, rng, standard);
            }
        }
    }

    void fixed_bonds(const std::vector<Edge>& edges, double strength) {
        const bool different = strength < 0;
        const double probability = -std::expm1(-2 * std::abs(strength));
        for (const auto [a, b] : edges) {
            if ((spin[a] != spin[b]) == different && rng.unit() < probability) dsu.join(a, b);
        }
    }

    void sweep() {
        dsu.clear();
        if (radial_coupling == 0) {
            fixed_bonds(lattice.grid.bonds, coupling[0]);
        } else {
            update_radii();
            for (const auto [a, b] : lattice.grid.bonds) {
                const double strength = coupling[0] + radial_coupling * std::abs(signed_radius[a] * signed_radius[b]);
                if ((spin[a] != spin[b]) == (strength < 0) &&
                    rng.unit() < -std::expm1(-2 * std::abs(strength))) dsu.join(a, b);
            }
        }
        if (coupling[1] != 0) fixed_bonds(lattice.diagonal, coupling[1]);
        if (coupling[2] != 0) fixed_bonds(lattice.axial, coupling[2]);

        // Occupied edges fix relative signs, so draw an independent overall sign for each component.
        for (int u = 0; u < lattice.grid.volume; ++u) {
            if (dsu.p[u] < 0) flip[u] = rng.bit() ^ spin[u];
        }
        for (int u = 0; u < lattice.grid.volume; ++u) {
            cluster[u] = dsu.root(u);
            const auto change = flip[cluster[u]];
            spin[u] ^= change;
            if (change) signed_radius[u] = -signed_radius[u];
        }
    }
};

struct SignedClusterMoments {
    std::vector<WindowValue> mass;
    std::vector<unsigned char> used;
    std::vector<int> touched;

    explicit SignedClusterMoments(int volume) : mass(volume), used(volume) {}

    Moments measure(const Geometry& geometry, const std::vector<double>& weight,
                    const std::vector<int>& cluster, const std::vector<unsigned char>& spin) {
        for (std::size_t w = 0; w < geometry.size(); ++w) {
            for (std::size_t i = 0; i < weight.size(); ++i) {
                const int u = geometry[w][i], root = cluster[u];
                if (!used[root]) {
                    used[root] = true;
                    touched.push_back(root);
                }
                // The current coloring gives one consistent orientation for the signed cluster.
                mass[root][w] += weight[i] * (2 * spin[u] - 1);
            }
        }
        Moments moments;
        for (const auto [a, b, c, d] : tetrahedra) {
            double ab = 0, ac = 0, ad = 0, bc = 0, bd = 0, cd = 0;
            double common = 0;
            for (int root : touched) {
                const auto& m = mass[root];
                const double ma = m[a], mb = m[b], mc = m[c], md = m[d];
                ab += ma * mb;
                ac += ma * mc;
                ad += ma * md;
                bc += mb * mc;
                bd += mb * md;
                cd += mc * md;
                common += ma * mb * mc * md;
                moments.variance += ma * ma + mb * mb + mc * mc + md * md;
            }
            moments.pair += ab + ac + ad + bc + bd + cd;
            moments.fourth += ab * cd + ac * bd + ad * bc - 2 * common;
        }
        for (int root : touched) {
            mass[root] = {};
            used[root] = false;
        }
        touched.clear();
        moments.normalize(1);
        return moments;
    }
};

void run_radial(int length, int side, double z, std::array<double, 3> coupling, int burn, int samples,
                std::uint64_t seed) {
    const RadialLattice lattice(length);
    RadialChain chain(lattice, z, coupling, seed);
    const int offset = (length - 5 * side / 2) / 2;
    const std::vector<Geometry> placements{make_geometry(lattice.grid, side, {offset, offset, offset})};
    const auto weight = window_weight(side);
    SignedClusterMoments cluster_moments(lattice.grid.volume);

    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "E1,E2,Eax,V,C,W,Vfk,Cfk,Wfk\n" << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        chain.sweep();
        const auto energy = measure_energy<false>(lattice.grid, chain.spin);
        const auto direct = measure_spin(placements, weight, chain.spin);
        const auto cluster = cluster_moments.measure(placements[0], weight, chain.cluster, chain.spin);
        std::cout << energy.nearest << ',' << energy.diagonal << ',' << energy.axial << ','
                  << direct.variance << ',' << direct.pair << ',' << direct.fourth << ','
                  << cluster.variance << ',' << cluster.pair << ',' << cluster.fourth << '\n';
    }
}

double real_argument(std::string_view arg) {
    std::size_t parsed;
    const double value = std::stod(std::string(arg), &parsed);
    if (parsed != arg.size() || !std::isfinite(value)) throw std::runtime_error("invalid real argument");
    return value;
}

} // namespace

#ifndef FOUR_WINDOW_RADIAL_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 9 && argc != 10) {
            throw std::runtime_error("usage: four-window-radial-mc L R [z] K1 K2 K3 burn samples seed");
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        if (side < 4 || side % 4 != 0 || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be a multiple of four, and L a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        const int first_strength = argc == 10 ? 4 : 3;
        const double z = argc == 10 ? real_argument(argv[3]) : 1.0 / 12;
        const std::array coupling{real_argument(argv[first_strength]), real_argument(argv[first_strength + 1]),
                                  real_argument(argv[first_strength + 2])};
        const int burn = parse_integer<int>(argv[first_strength + 3]);
        const int samples = parse_integer<int>(argv[first_strength + 4]);
        const auto seed = parse_integer<std::uint64_t>(argv[first_strength + 5]);
        if (std::abs(z) >= 1.0 / 6 || burn < 0 || samples <= 0) {
            throw std::runtime_error("expected |z| < 1/6, burn >= 0, and samples > 0");
        }
        run_radial(length, side, z, coupling, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

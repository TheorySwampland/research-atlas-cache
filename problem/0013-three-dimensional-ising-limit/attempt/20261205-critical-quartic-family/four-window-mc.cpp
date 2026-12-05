// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#include "fk.hpp"

#include <charconv>
#include <string_view>

namespace {

struct Grid {
    int length;
    int volume;
    bool periodic;
    std::vector<Edge> bonds;

    int site(int x, int y, int z) const {
        return (x * length + y) * length + z;
    }

    int next(int coordinate) const {
        const int advanced = coordinate + 1;
        if (advanced < length) return advanced;
        return periodic ? 0 : coordinate;
    }

    Grid(int length, bool periodic)
        : length(length), volume(length * length * length), periodic(periodic) {
        bonds.reserve(3 * std::size_t(volume));
        for (int x = 0; x < length; ++x) {
            for (int y = 0; y < length; ++y) {
                for (int z = 0; z < length; ++z) {
                    const int u = site(x, y, z);
                    if (periodic || x + 1 < length) bonds.push_back({u, site(next(x), y, z)});
                    if (periodic || y + 1 < length) bonds.push_back({u, site(x, next(y), z)});
                    if (periodic || z + 1 < length) bonds.push_back({u, site(x, y, next(z))});
                }
            }
        }
    }
};

struct Chain {
    const Grid& grid;
    const double occupation;
    DSU dsu;
    RNG rng;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> color;
    std::vector<int> cluster;

    Chain(const Grid& grid, double beta, std::uint64_t seed)
        : grid(grid), occupation(-std::expm1(-2 * beta)), dsu(grid.volume), rng(seed),
          spin(grid.volume), color(grid.volume), cluster(grid.volume) {
        for (auto& s : spin) s = rng.bit();
    }

    void sweep() {
        dsu.clear();
        for (auto [a, b] : grid.bonds) {
            if (spin[a] == spin[b] && rng.unit() < occupation) dsu.join(a, b);
        }
        for (int u = 0; u < grid.volume; ++u) {
            if (dsu.p[u] < 0) color[u] = rng.bit();
        }
        for (int u = 0; u < grid.volume; ++u) {
            cluster[u] = dsu.root(u);
            spin[u] = color[cluster[u]];
        }
    }
};

struct Energy {
    std::int64_t nearest;
    std::int64_t diagonal;
    double star;
    std::int64_t tiled_nearest;
    std::int64_t tiled_diagonal;
    std::int64_t tiled_star;
    std::int64_t axial;
    std::int64_t full_star;
};

template<bool periodic>
Energy measure_energy(const Grid& grid, const std::vector<unsigned char>& spin) {
    const int length = grid.length;
    std::int64_t nearest = 0, diagonal = 0, star = 0;
    std::int64_t tiled_nearest = 0, tiled_diagonal = 0, tiled_star = 0;
    std::int64_t axial = 0, full_star = 0;
    for (int x = 0; x < length; ++x) {
        const bool has_x = periodic || x + 1 < length;
        const int xp = grid.next(x);
        const int xm = x > 0 ? x - 1 : (periodic ? length - 1 : x);
        const int xpp = grid.next(xp);
        for (int y = 0; y < length; ++y) {
            const bool has_y = periodic || y + 1 < length;
            const int yp = grid.next(y);
            const int ym = y > 0 ? y - 1 : (periodic ? length - 1 : y);
            const int ypp = grid.next(yp);
            const auto base = spin.data() + grid.site(x, y, 0);
            const auto base_x = spin.data() + grid.site(xp, y, 0);
            const auto base_y = spin.data() + grid.site(x, yp, 0);
            const auto base_xy = spin.data() + grid.site(xp, yp, 0);
            const auto base_xm = spin.data() + grid.site(xm, y, 0);
            const auto base_ym = spin.data() + grid.site(x, ym, 0);
            const auto base_xpp = spin.data() + grid.site(xpp, y, 0);
            const auto base_ypp = spin.data() + grid.site(x, ypp, 0);
            const bool has_xm = periodic || x > 0;
            const bool has_ym = periodic || y > 0;
            for (int z = 0; z < length; ++z) {
                const bool has_z = periodic || z + 1 < length;
                const bool has_zm = periodic || z > 0;
                const int zp = grid.next(z);
                const int zm = z > 0 ? z - 1 : (periodic ? length - 1 : z);
                const int a = base[z], b = base_x[z], c = base_y[z], d = base[zp];
                const int e = base_xy[z], f = base_x[zp], g = base_y[zp], h = base_xy[zp];
                // An XOR is 1 precisely when its product of signs is -1.
                const int ab = a ^ b, ac = a ^ c, ad = a ^ d;
                const int forward = has_x * (1 - 2 * ab) + has_y * (1 - 2 * ac) + has_z * (1 - 2 * ad);
                nearest += forward;
                if (has_x && has_y) diagonal += 2 - 2 * ((a ^ e) + (b ^ c));
                if (has_x && has_z) diagonal += 2 - 2 * ((a ^ f) + (b ^ d));
                if (has_y && has_z) diagonal += 2 - 2 * ((a ^ g) + (c ^ d));
                if (periodic || x + 2 < length) axial += 1 - 2 * (a ^ base_xpp[z]);
                if (periodic || y + 2 < length) axial += 1 - 2 * (a ^ base_ypp[z]);
                if (periodic || z + 2 < length) axial += 1 - 2 * (a ^ base[grid.next(zp)]);
                const int backward = has_xm * (1 - 2 * (a ^ base_xm[z])) +
                                     has_ym * (1 - 2 * (a ^ base_ym[z])) +
                                     has_zm * (1 - 2 * (a ^ base[zm]));
                const int degree = has_x + has_y + has_z + has_xm + has_ym + has_zm;
                const int incident_sum = forward + backward;
                // The third elementary symmetric polynomial of the incident bond signs.
                full_star += incident_sum * (incident_sum * incident_sum - 3 * degree + 2) / 6;
                if (has_x && has_y && has_z) {
                    const int low_star = a ^ b ^ c ^ d;
                    const int high_star = h ^ e ^ f ^ g;
                    const int negative =
                        low_star + (b ^ a ^ e ^ f) +
                        (c ^ a ^ e ^ g) + (d ^ a ^ f ^ g) +
                        (e ^ b ^ c ^ h) + (f ^ b ^ d ^ h) +
                        (g ^ c ^ d ^ h) + high_star;
                    star += 8 - 2 * negative;
                    if (((x | y | z) & 1) == 0) {
                        tiled_nearest += 6 - 2 * (ab + ac + ad + (h ^ e) + (h ^ f) + (h ^ g));
                        tiled_diagonal += 6 - 2 * ((b ^ c) + (b ^ d) + (c ^ d) +
                                                  (e ^ f) + (e ^ g) + (f ^ g));
                        tiled_star += 2 - 2 * (low_star + high_star);
                    }
                }
            }
        }
    }
    return {nearest, diagonal, star / 8.0, tiled_nearest, tiled_diagonal, tiled_star, axial, full_star};
}

std::vector<double> window_weight(int side) {
    std::vector<double> axis;
    axis.reserve(side);
    for (int i = 0; i < side; ++i) {
        const double t = double(2 * i + 1 - side) / side;
        axis.push_back(std::exp((1 - 1 / (1 - t * t)) / 4));
    }
    const double normalizer = std::accumulate(axis.begin(), axis.end(), 0.0);
    for (auto& weight : axis) weight /= normalizer;

    std::vector<double> weight;
    weight.reserve(side * side * side);
    for (double wx : axis) {
        for (double wy : axis) {
            for (double wz : axis) weight.push_back(wx * wy * wz);
        }
    }
    return weight;
}

using Geometry = std::array<std::vector<int>, 8>;
constexpr std::array<std::array<int, 4>, 2> tetrahedra{{{0, 3, 5, 6}, {1, 2, 4, 7}}};

Geometry make_geometry(const Grid& grid, int side, Point origin) {
    Geometry geometry;
    const int spacing = 3 * side / 2;
    for (int corner = 0; corner < 8; ++corner) {
        const int sx = origin.x + spacing * ((corner >> 2) & 1);
        const int sy = origin.y + spacing * ((corner >> 1) & 1);
        const int sz = origin.z + spacing * (corner & 1);
        auto& sites = geometry[corner];
        sites.reserve(side * side * side);
        for (int x = sx; x < sx + side; ++x) {
            for (int y = sy; y < sy + side; ++y) {
                for (int z = sz; z < sz + side; ++z) {
                    sites.push_back(grid.site(x % grid.length, y % grid.length, z % grid.length));
                }
            }
        }
    }
    return geometry;
}

struct Moments {
    double variance = 0;
    double pair = 0;
    double fourth = 0;

    void normalize(std::size_t geometries) {
        variance /= 8 * geometries;
        pair /= 12 * geometries;
        fourth /= 2 * geometries;
    }
};

using WindowValue = std::array<double, 8>;

struct SpinMoments : Moments {
    double extreme_variance = 0;
    double extreme_pair = 0;
};

[[maybe_unused]] SpinMoments measure_spin(const std::vector<Geometry>& placements,
                                         const std::vector<double>& weight,
                                         const std::vector<unsigned char>& spin) {
    SpinMoments moments;
    for (const Geometry& geometry : placements) {
        WindowValue magnetization{};
        for (int w = 0; w < 8; ++w) {
            double plus = 0;
            for (std::size_t i = 0; i < weight.size(); ++i) {
                plus += weight[i] * spin[geometry[w][i]];
            }
            magnetization[w] = 2 * plus - 1;
        }
        for (const auto& corners : tetrahedra) {
            const auto [a, b, c, d] = corners;
            const double ma = magnetization[a], mb = magnetization[b];
            const double mc = magnetization[c], md = magnetization[d];
            moments.variance += ma * ma + mb * mb + mc * mc + md * md;
            moments.pair += ma * mb + ma * mc + ma * md + mb * mc + mb * md + mc * md;
            moments.fourth += ma * mb * mc * md;
        }
        const auto& m = magnetization;
        moments.extreme_variance += m[0] * m[0] + m[7] * m[7];
        moments.extreme_pair += m[0] * (m[3] + m[5] + m[6]) + m[7] * (m[1] + m[2] + m[4]);
    }
    moments.normalize(placements.size());
    moments.extreme_variance /= 2 * placements.size();
    moments.extreme_pair /= 6 * placements.size();
    return moments;
}

struct ClusterMoments {
    std::vector<WindowValue> mass;
    std::vector<int> touched;
    std::vector<unsigned char> visited;

    explicit ClusterMoments(int volume) : mass(volume), visited(volume, false) {}

    Moments measure(const std::vector<Geometry>& placements, const std::vector<double>& weight,
                    const std::vector<int>& cluster) {
        Moments moments;
        for (const Geometry& geometry : placements) {
            for (int w = 0; w < 8; ++w) {
                for (std::size_t i = 0; i < weight.size(); ++i) {
                    const int root = cluster[geometry[w][i]];
                    if (!visited[root]) {
                        visited[root] = true;
                        touched.push_back(root);
                    }
                    mass[root][w] += weight[i];
                }
            }

            for (const auto& corners : tetrahedra) {
                const auto [a, b, c, d] = corners;
                double ab = 0, ac = 0, ad = 0, bc = 0, bd = 0, cd = 0;
                double variance = 0, common = 0;
                for (int root : touched) {
                    const WindowValue& value = mass[root];
                    const double ma = value[a], mb = value[b], mc = value[c], md = value[d];
                    const double mab = ma * mb, mcd = mc * md;
                    variance += ma * ma + mb * mb + mc * mc + md * md;
                    ab += mab;
                    ac += ma * mc;
                    ad += ma * md;
                    bc += mb * mc;
                    bd += mb * md;
                    cd += mcd;
                    common += mab * mcd;
                }
                moments.variance += variance;
                moments.pair += ab + ac + ad + bc + bd + cd;
                // The pairing sum counts a common cluster three times. Its sign has fourth moment one.
                moments.fourth += ab * cd + ac * bd + ad * bc - 2 * common;
            }

            for (int root : touched) {
                mass[root] = {};
                visited[root] = false;
            }
            touched.clear();
        }
        moments.normalize(placements.size());
        return moments;
    }
};

template<typename Integer>
Integer parse_integer(std::string_view arg) {
    Integer value;
    const char* end = arg.data() + arg.size();
    const auto [last, error] = std::from_chars(arg.data(), end, value);
    if (error != std::errc{} || last != end) throw std::runtime_error("invalid integer argument");
    return value;
}

} // namespace

#ifndef FOUR_WINDOW_MC_NO_MAIN
namespace {

void run(int length, int side, bool periodic, double beta, int burn, int samples, std::uint64_t seed) {
    const Grid grid(length, periodic);
    Chain chain(grid, beta, seed);
    auto weight = window_weight(side);
    std::vector<Geometry> spin_placements, fk_placements;
    if (periodic) {
        for (int x = 0; x < length; x += side) {
            for (int y = 0; y < length; y += side) {
                for (int z = 0; z < length; z += side) {
                    spin_placements.push_back(make_geometry(grid, side, {x, y, z}));
                }
            }
        }
        const int half = length / 2;
        for (int i : tetrahedra[0]) {
            fk_placements.push_back(make_geometry(
                grid, side, {half * ((i >> 2) & 1), half * ((i >> 1) & 1), half * (i & 1)}));
        }
    } else {
        const int margin = length - side - 3 * side / 2;
        for (int x = margin / 2; x <= (margin + 1) / 2; ++x) {
            for (int y = margin / 2; y <= (margin + 1) / 2; ++y) {
                for (int z = margin / 2; z <= (margin + 1) / 2; ++z) {
                    spin_placements.push_back(make_geometry(grid, side, {x, y, z}));
                }
            }
        }
    }
    const auto& cluster_placements = periodic ? fk_placements : spin_placements;
    ClusterMoments cluster_moments(grid.volume);
    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "E1,E2,Q,V,C,W,Vfk,Cfk,Wfk,Et1,Et2,Qt,Eax,Q20,V0,C01\n" << std::setprecision(16);
    for (int i = 0; i < samples; ++i) {
        chain.sweep();
        const Energy energy = periodic ? measure_energy<true>(grid, chain.spin)
                                       : measure_energy<false>(grid, chain.spin);
        const SpinMoments spin = measure_spin(spin_placements, weight, chain.spin);
        const Moments fk = cluster_moments.measure(cluster_placements, weight, chain.cluster);
        std::cout << energy.nearest << ',' << energy.diagonal << ',' << energy.star << ','
                  << spin.variance << ',' << spin.pair << ',' << spin.fourth << ','
                  << fk.variance << ',' << fk.pair << ',' << fk.fourth << ','
                  << energy.tiled_nearest << ',' << energy.tiled_diagonal << ',' << energy.tiled_star
                  << ',' << energy.axial << ',' << energy.full_star << ','
                  << spin.extreme_variance << ',' << spin.extreme_pair << '\n';
    }
}

} // namespace

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 8) throw std::runtime_error("usage: four-window-mc L R p|f beta burn samples seed");
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        const std::string_view boundary = argv[3];
        std::size_t parsed;
        const double beta = std::stod(argv[4], &parsed);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        if (side < 2 || side % 2 != 0 || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be positive and even, and L must be a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        if (boundary != "p" && boundary != "f") throw std::runtime_error("boundary must be p or f");
        if (std::string_view(argv[4]).size() != parsed || !std::isfinite(beta) || beta < 0 ||
            burn < 0 || samples <= 0) {
            throw std::runtime_error("expected finite beta >= 0, burn >= 0, and samples > 0");
        }
        run(length, side, boundary == "p", beta, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

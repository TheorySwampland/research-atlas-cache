// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// Binary output: first and last half means, little-endian float64. Each half
// contains the packed upper triangle of G, four rows of F, then V, C, W.
#define FOUR_WINDOW_MC_NO_MAIN
#include "../20261205-critical-quartic-family/four-window-mc.cpp"

namespace {

struct DyadicCore {
    int side;
    std::vector<int> sites;
    std::vector<unsigned char> bond_layer;

    DyadicCore(const Grid& grid, int side) : side(side), bond_layer(grid.bonds.size()) {
        const int origin = (grid.length - side) / 2;
        std::vector<int> local(grid.volume, -1);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int u = grid.site(origin + x, origin + y, origin + z);
                    local[u] = int(sites.size());
                    sites.push_back(u);
                }
            }
        }
        for (std::size_t e = 0; e < grid.bonds.size(); ++e) {
            const auto [a, b] = grid.bonds[e];
            if (local[a] < 0 || local[b] < 0) continue;
            const int stride = b - a;
            const int local_stride = stride == 1 ? 1 : (stride == grid.length ? side : side * side);
            int split = (local[a] / local_stride) % side + 1;
            // Code zero is the unmodified background. Code j+1 is valuation j.
            unsigned char layer = 1;
            while ((split & 1) == 0) {
                ++layer;
                split /= 2;
            }
            bond_layer[e] = layer;
        }
    }
};

struct CoreChain : Chain {
    const DyadicCore& core;
    const bool uniform;
    std::array<double, 4> layer_occupation{};

    CoreChain(const Grid& grid, const DyadicCore& core, double beta, const std::vector<double>& strength,
              std::uint64_t seed)
        : Chain(grid, beta, seed), core(core),
          uniform(std::all_of(strength.begin(), strength.end(), [beta](double j) { return j == beta; })) {
        layer_occupation[0] = occupation;
        for (std::size_t j = 0; j < strength.size(); ++j) {
            layer_occupation[j + 1] = -std::expm1(-2 * strength[j]);
        }
    }

    void sweep() {
        if (uniform) {
            Chain::sweep();
            return;
        }
        dsu.clear();
        for (std::size_t e = 0; e < grid.bonds.size(); ++e) {
            const auto [a, b] = grid.bonds[e];
            if (spin[a] == spin[b] && rng.unit() < layer_occupation[core.bond_layer[e]]) dsu.join(a, b);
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

struct HalfSums {
    std::vector<std::uint64_t> connectivity;
    std::vector<double> window_to_core;
    Moments moments;

    explicit HalfSums(std::size_t m) : connectivity(m * (m + 1) / 2), window_to_core(4 * m) {}

    void write(int samples) const {
        std::vector<double> row;
        row.reserve(connectivity.size() + window_to_core.size() + 3);
        for (auto count : connectivity) row.push_back(double(count) / samples);
        for (auto value : window_to_core) row.push_back(value / samples);
        row.push_back(moments.variance / samples);
        row.push_back(moments.pair / samples);
        row.push_back(moments.fourth / samples);
        std::cout.write(reinterpret_cast<const char*>(row.data()), std::streamsize(row.size() * sizeof(double)));
        if (!std::cout) throw std::runtime_error("failed to write binary half means");
    }
};

struct CoreMoments {
    using WindowMass = std::array<double, 4>;

    const std::vector<int>& sites;
    const Geometry& geometry;
    const std::vector<double>& weight;
    std::vector<WindowMass> mass;
    std::vector<unsigned char> has_mass;
    std::vector<int> mass_roots;
    std::vector<int> head;
    std::vector<int> next;
    std::vector<int> core_roots;
    std::vector<std::size_t> row_start;

    CoreMoments(int volume, const std::vector<int>& sites, const Geometry& geometry,
                const std::vector<double>& weight)
        : sites(sites), geometry(geometry), weight(weight), mass(volume), has_mass(volume),
          head(volume, -1), next(sites.size()), row_start(sites.size()) {
        std::size_t start = 0;
        for (std::size_t i = 0; i < sites.size(); ++i) {
            row_start[i] = start;
            start += sites.size() - i;
        }
    }

    void collect_window(const std::vector<int>& cluster) {
        for (int window = 0; window < 4; ++window) {
            const auto& support = geometry[tetrahedra[0][window]];
            for (std::size_t i = 0; i < support.size(); ++i) {
                const int root = cluster[support[i]];
                if (!has_mass[root]) {
                    has_mass[root] = true;
                    mass_roots.push_back(root);
                }
                mass[root][window] += weight[i];
            }
        }
    }

    void add(const std::vector<int>& cluster, HalfSums& sums) {
        collect_window(cluster);
        const int m = int(sites.size());
        // Reverse insertion leaves each component's local indices in ascending order.
        for (int i = m - 1; i >= 0; --i) {
            const int root = cluster[sites[i]];
            if (head[root] < 0) core_roots.push_back(root);
            next[i] = head[root];
            head[root] = i;
            for (int w = 0; w < 4; ++w) sums.window_to_core[w * m + i] += mass[root][w];
        }
        for (int root : core_roots) {
            for (int i = head[root]; i >= 0; i = next[i]) {
                for (int j = i; j >= 0; j = next[j]) ++sums.connectivity[row_start[i] + j - i];
            }
            head[root] = -1;
        }
        core_roots.clear();

        double variance = 0, common = 0;
        double ab = 0, ac = 0, ad = 0, bc = 0, bd = 0, cd = 0;
        for (int root : mass_roots) {
            const auto [a, b, c, d] = mass[root];
            variance += a * a + b * b + c * c + d * d;
            const double mab = a * b, mcd = c * d;
            ab += mab;
            ac += a * c;
            ad += a * d;
            bc += b * c;
            bd += b * d;
            cd += mcd;
            common += mab * mcd;
            mass[root] = {};
            has_mass[root] = false;
        }
        mass_roots.clear();
        sums.moments.variance += variance / 4;
        sums.moments.pair += (ab + ac + ad + bc + bd + cd) / 6;
        // Three pairings count a common cluster three times.
        sums.moments.fourth += ab * cd + ac * bd + ad * bc - 2 * common;
    }
};

double coupling_argument(std::string_view argument) {
    std::size_t parsed;
    const double value = std::stod(std::string(argument), &parsed);
    if (parsed != argument.size() || !std::isfinite(value) || value < 0) {
        throw std::runtime_error("couplings must be finite and nonnegative");
    }
    return value;
}

std::vector<double> strength_argument(std::string_view csv, std::size_t layers) {
    std::vector<double> strength;
    for (;;) {
        const auto comma = csv.find(',');
        strength.push_back(coupling_argument(csv.substr(0, comma)));
        if (comma == std::string_view::npos) break;
        csv.remove_prefix(comma + 1);
    }
    if (strength.size() != layers) throw std::runtime_error("provide one coupling per active dyadic layer");
    return strength;
}

void run_core(int length, int window, double beta, const std::vector<double>& strength,
              int burn, int samples, std::uint64_t seed) {
    static_assert(sizeof(double) == 8 && std::numeric_limits<double>::is_iec559, "expected IEEE binary64");
    const std::uint16_t endian_check = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian_check) != 1) {
        throw std::runtime_error("binary output requires a little-endian host");
    }
    const Grid grid(length, false);
    const DyadicCore core(grid, window / 2);
    CoreChain chain(grid, core, beta, strength, seed);
    const int offset = (length - 5 * window / 2) / 2;
    const auto geometry = make_geometry(grid, window, {offset, offset, offset});
    const auto weight = window_weight(window);
    CoreMoments estimator(grid.volume, core.sites, geometry, weight);
    for (int i = 0; i < burn; ++i) chain.sweep();
    for (int half = 0; half < 2; ++half) {
        HalfSums sums(core.sites.size());
        for (int i = 0; i < samples / 2; ++i) {
            chain.sweep();
            estimator.add(chain.cluster, sums);
        }
        sums.write(samples / 2);
    }
}

} // namespace

#ifndef MULTISCALE_CORE_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 8) throw std::runtime_error("usage: core L R beta J0,J1,... burn sweeps seed");
        const int length = parse_integer<int>(argv[1]);
        const int window = parse_integer<int>(argv[2]);
        if ((window != 4 && window != 8 && window != 16) || length != 6 * window) {
            throw std::runtime_error("R must be 4, 8 or 16 and L must equal 6R");
        }
        std::size_t layers = 0;
        for (int width = window / 2; width > 1; width /= 2) ++layers;
        const double beta = coupling_argument(argv[3]);
        const auto strength = strength_argument(argv[4], layers);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        if (burn < 0 || samples < 2 || samples % 2 != 0) {
            throw std::runtime_error("expected burn >= 0 and an even sweeps count >= 2");
        }
        run_core(length, window, beta, strength, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

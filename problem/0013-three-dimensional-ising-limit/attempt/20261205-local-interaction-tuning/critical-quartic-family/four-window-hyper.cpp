// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// Free box with log weight K1 E1 + K2 E2 + K3 Eax + h Q20.
#define FOUR_WINDOW_RADIAL_NO_MAIN
#include "four-window-radial-mc.cpp"

namespace {

constexpr auto neighbor_triples() {
    std::array<std::array<int, 3>, 20> triples{};
    int index = 0;
    for (int a = 0; a < 6; ++a) {
        for (int b = a + 1; b < 6; ++b) {
            for (int c = b + 1; c < 6; ++c) triples[index++] = {a, b, c};
        }
    }
    return triples;
}

constexpr auto triples = neighbor_triples();

struct Occupation {
    bool negative;
    double rate;
    double probability;

    explicit Occupation(double coupling)
        : negative(coupling < 0), rate(2 * std::abs(coupling)), probability(-std::expm1(-rate)) {}

    template<typename Visit>
    void candidates(std::size_t count, RNG& rng, Visit visit) const {
        if (rate == 0) return;
        if (probability >= 0.05) {
            for (std::size_t i = 0; i < count; ++i) {
                if (rng.unit() < probability) visit(i);
            }
            return;
        }
        // Inverse geometric gaps give the same independent Bernoulli candidates as a full scan.
        std::size_t next = 0;
        while (next < count) {
            const double gap = -std::log1p(-rng.unit()) / rate;
            if (gap >= double(count - next)) break;
            next += std::size_t(gap);
            visit(next++);
        }
    }
};

struct HyperChain {
    const RadialLattice& lattice;
    const std::array<Occupation, 3> pair;
    const Occupation quartic;
    DSU dsu;
    RNG rng;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> flip;
    std::vector<int> cluster;

    HyperChain(const RadialLattice& lattice, const std::array<double, 3>& coupling, double h,
               std::uint64_t seed)
        : lattice(lattice), pair{Occupation(coupling[0]), Occupation(coupling[1]), Occupation(coupling[2])},
          quartic(h), dsu(lattice.grid.volume), rng(seed), spin(lattice.grid.volume),
          flip(lattice.grid.volume), cluster(lattice.grid.volume) {
        for (auto& sign : spin) sign = rng.bit();
    }

    void open_pairs(const std::vector<Edge>& edges, const Occupation& occupation) {
        if (occupation.probability >= 0.05) {
            for (const auto [a, b] : edges) {
                if ((spin[a] != spin[b]) == occupation.negative && rng.unit() < occupation.probability) {
                    dsu.join(a, b);
                }
            }
            return;
        }
        occupation.candidates(edges.size(), rng, [&](std::size_t index) {
            const auto [a, b] = edges[index];
            if ((spin[a] != spin[b]) == occupation.negative) dsu.join(a, b);
        });
    }

    void open_stars() {
        const auto& neighbors = lattice.neighbors;
        quartic.candidates(neighbors.size() * triples.size(), rng, [&](std::size_t index) {
            const int u = int(index / triples.size());
            const auto [i, j, k] = triples[index % triples.size()];
            const auto& adj = neighbors[u];
            if (k >= adj.count) return;
            const int a = adj.sites[i], b = adj.sites[j], c = adj.sites[k];
            if ((spin[u] ^ spin[a] ^ spin[b] ^ spin[c]) != quartic.negative) return;
            dsu.join(u, a);
            dsu.join(u, b);
            dsu.join(u, c);
        });
    }

    void open() {
        dsu.clear();
        open_pairs(lattice.grid.bonds, pair[0]);
        open_pairs(lattice.diagonal, pair[1]);
        open_pairs(lattice.axial, pair[2]);
        open_stars();
        for (int u = 0; u < lattice.grid.volume; ++u) cluster[u] = dsu.root(u);
    }

    void recolor() {
        // Each component flip preserves every open even-spin product. For fixed open edges,
        // the satisfying spins are uniform. The relative coloring specifies a flip orbit,
        // on which this update draws uniformly, so it is reversible on the satisfying spins.
        for (int u = 0; u < lattice.grid.volume; ++u) {
            if (cluster[u] == u) flip[u] = rng.bit();
        }
        for (int u = 0; u < lattice.grid.volume; ++u) spin[u] ^= flip[cluster[u]];
    }
};

void run_hyper(int length, int side, double h, const std::array<double, 3>& coupling, int burn,
               int samples, std::uint64_t seed) {
    const RadialLattice lattice(length);
    HyperChain chain(lattice, coupling, h, seed);
    const int offset = (length - 5 * side / 2) / 2;
    const std::vector<Geometry> placements{make_geometry(lattice.grid, side, {offset, offset, offset})};
    const auto weight = window_weight(side);
    SignedClusterMoments cluster_moments(lattice.grid.volume);

    for (int i = 0; i < burn; ++i) {
        chain.open();
        chain.recolor();
    }
    std::cout << "E1,E2,Eax,V,C,W,Vfk,Cfk,Wfk,Q20\n" << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        chain.open();
        const auto cluster = cluster_moments.measure(placements[0], weight, chain.cluster, chain.spin);
        chain.recolor();
        const auto energy = measure_energy<false>(lattice.grid, chain.spin);
        const auto direct = measure_spin(placements, weight, chain.spin);
        std::cout << energy.nearest << ',' << energy.diagonal << ',' << energy.axial << ','
                  << direct.variance << ',' << direct.pair << ',' << direct.fourth << ','
                  << cluster.variance << ',' << cluster.pair << ',' << cluster.fourth << ','
                  << energy.full_star << '\n';
    }
}

} // namespace

#ifndef FOUR_WINDOW_HYPER_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 10) {
            throw std::runtime_error("usage: four-window-hyper L R h K1 K2 K3 burn sweeps seed");
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        if (side < 4 || side % 4 != 0 || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be a multiple of four, and L a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        const double h = real_argument(argv[3]);
        const std::array coupling{real_argument(argv[4]), real_argument(argv[5]), real_argument(argv[6])};
        const int burn = parse_integer<int>(argv[7]);
        const int sweeps = parse_integer<int>(argv[8]);
        const auto seed = parse_integer<std::uint64_t>(argv[9]);
        if (burn < 0 || sweeps <= 0) throw std::runtime_error("expected burn >= 0 and sweeps > 0");
        run_hyper(length, side, h, coupling, burn, sweeps, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

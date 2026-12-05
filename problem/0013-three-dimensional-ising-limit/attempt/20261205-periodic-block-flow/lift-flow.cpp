// Build with clang++ -std=c++20 -O3 -DNDEBUG lift-flow.cpp -o lift-flow.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

constexpr std::array<std::array<int, 3>, 9> offsets{{
    {1, 0, 0}, {0, 1, 0}, {0, 0, 1},
    {1, 1, 0}, {1, -1, 0}, {1, 0, 1}, {1, 0, -1}, {0, 1, 1}, {0, 1, -1},
}};
constexpr std::array<std::array<int, 2>, 6> pairs{{
    {0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3},
}};
constexpr std::array<std::array<int, 4>, 2> tetrahedra{{{0, 3, 5, 6}, {1, 2, 4, 7}}};

class Random {
    std::array<std::uint64_t, 4> state;
    std::uint64_t reservoir = 0;
    int remaining = 0;

    static std::uint64_t splitmix(std::uint64_t& seed) {
        std::uint64_t r = (seed += 0x9e3779b97f4a7c15ULL);
        r = (r ^ (r >> 30)) * 0xbf58476d1ce4e5b9ULL;
        r = (r ^ (r >> 27)) * 0x94d049bb133111ebULL;
        return r ^ (r >> 31);
    }

public:
    explicit Random(std::uint64_t seed) {
        for (auto& element : state) element = splitmix(seed);
    }

    std::uint64_t next() {
        const auto result = std::rotl(state[1] * 5, 7) * 9;
        const auto t = state[1] << 17;
        state[2] ^= state[0];
        state[3] ^= state[1];
        state[1] ^= state[2];
        state[0] ^= state[3];
        state[2] ^= t;
        state[3] = std::rotl(state[3], 45);
        return result;
    }

    unsigned char bit() {
        if (remaining == 0) {
            reservoir = next();
            remaining = 64;
        }
        const auto bit = static_cast<unsigned char>(reservoir & 1U);
        reservoir >>= 1;
        --remaining;
        return bit;
    }
};

struct Edge {
    int start;
    int end;
};

struct Layer {
    std::vector<Edge> axes;
    std::vector<Edge> diagonals;
    std::vector<Edge> point_pairs;
    double coupling = 0;
};

struct Torus {
    int length;
    int volume;
    std::vector<Layer> layers;
    std::vector<std::vector<int>> sublattices;
    std::array<int, 8> corner{};
    std::array<std::vector<std::pair<int, double>>, 4> window;

    int site(int x, int y, int z) const {
        const int mask = length - 1;
        return ((x & mask) * length + (y & mask)) * length + (z & mask);
    }

    explicit Torus(int side) : length(side), volume(side * side * side) {
        if (length < 4 || !std::has_single_bit(unsigned(length))) {
            throw std::invalid_argument("The torus side must be a power of two, at least four");
        }
        for (int stride = 1; stride < length; stride *= 2) {
            // At stride 2^j, these are edges on the spins retained by j even-site
            // decimations. Their fine-lattice indices let us add the interaction
            // before summing over the ancestor spins, which gives exactly the same
            // tilted marginal. Each forward term gets its own edge at side two.
            auto& layer = layers.emplace_back();
            auto& retained = sublattices.emplace_back();
            for (int x = 0; x < length; x += stride) {
                for (int y = 0; y < length; y += stride) {
                    for (int z = 0; z < length; z += stride) {
                        const int start = site(x, y, z);
                        retained.push_back(start);
                        for (int i = 0; i < int(offsets.size()); ++i) {
                            if (stride == 1 && i >= 3) break;
                            const auto [dx, dy, dz] = offsets[i];
                            auto& edges = i < 3 ? layer.axes : layer.diagonals;
                            edges.push_back({start, site(x + dx * stride, y + dy * stride, z + dz * stride)});
                        }
                        // Distinct pairs of periodically translated copies of the two tetrahedra.
                        for (const int i : {3, 5, 7}) {
                            const auto [dx, dy, dz] = offsets[i];
                            const int end = site(x + dx * length / 2, y + dy * length / 2,
                                                 z + dz * length / 2);
                            if (start < end) layer.point_pairs.push_back({start, end});
                        }
                    }
                }
            }
        }
        for (int i = 0; i < 8; ++i) {
            corner[i] = site((i >> 2) * length / 2, ((i >> 1) & 1) * length / 2,
                             (i & 1) * length / 2);
        }
        const int radius = (length - 1) / 6;
        std::vector<double> axis;
        for (int d = -radius; d <= radius; ++d) {
            const double t = 6.0 * d / length;
            axis.push_back(std::exp(1 - 1 / (1 - t * t)));
        }
        const double axis_sum = std::accumulate(axis.begin(), axis.end(), 0.0);
        for (double& w : axis) w /= axis_sum;

        for (int i = 0; i < 4; ++i) {
            const int center = tetrahedra[0][i];
            const int cx = (center >> 2) * length / 2;
            const int cy = ((center >> 1) & 1) * length / 2;
            const int cz = (center & 1) * length / 2;
            for (int x = -radius; x <= radius; ++x) {
                for (int y = -radius; y <= radius; ++y) {
                    for (int z = -radius; z <= radius; ++z) {
                        window[i].emplace_back(site(cx + x, cy + y, cz + z),
                                               axis[x + radius] * axis[y + radius] * axis[z + radius]);
                    }
                }
            }
        }
    }
};

class Chain {
    const Torus& torus;
    Random rng;
    std::vector<int> parent;
    std::vector<unsigned char> color;
    std::vector<std::uint32_t> axes_probability;
    std::vector<std::uint32_t> diagonal_probability;

    static std::uint32_t threshold(double coupling) {
        return static_cast<std::uint32_t>(0x1p32 * -std::expm1(-2 * coupling));
    }

    int root(int site) {
        while (parent[site] >= 0) {
            const int next = parent[site];
            if (parent[next] >= 0) parent[site] = parent[next];
            site = next;
        }
        return site;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent[b] < parent[a]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }

    void occupy(const std::vector<Edge>& edges, std::uint32_t probability) {
        if (probability == 0) return;
        for (const auto [a, b] : edges) {
            if (spin[a] == spin[b] && (rng.next() >> 32) < probability) join(a, b);
        }
    }

public:
    std::vector<unsigned char> spin;
    std::vector<int> cluster;

    Chain(const Torus& torus, std::uint64_t seed)
        : torus(torus), rng(seed), parent(torus.volume), color(torus.volume), spin(torus.volume),
          cluster(torus.volume) {
        for (auto& value : spin) value = rng.bit();
        for (const auto& layer : torus.layers) {
            axes_probability.push_back(threshold(layer.coupling));
            diagonal_probability.push_back(threshold(layer.coupling / 2));
        }
    }

    void sweep() {
        std::fill(parent.begin(), parent.end(), -1);
        for (std::size_t layer = 0; layer < torus.layers.size(); ++layer) {
            occupy(torus.layers[layer].axes, axes_probability[layer]);
            occupy(torus.layers[layer].diagonals, diagonal_probability[layer]);
        }
        for (int site = 0; site < torus.volume; ++site) {
            if (parent[site] < 0) color[site] = rng.bit();
        }
        for (int site = 0; site < torus.volume; ++site) {
            cluster[site] = root(site);
            spin[site] = color[cluster[site]];
        }
    }

    void read_spins(const std::string& path) {
        std::ifstream file(path, std::ios::binary);
        if (!file.read(reinterpret_cast<char*>(spin.data()), spin.size())) {
            throw std::runtime_error("Could not read replica state at " + path);
        }
    }

    void write_spins(const std::string& path) const {
        std::ofstream file(path, std::ios::binary);
        if (!file.write(reinterpret_cast<const char*>(spin.data()), spin.size())) {
            throw std::runtime_error("Could not write replica state at " + path);
        }
    }
};

struct PointEstimate {
    int connected = 0;
    int equal = 0;
};

PointEstimate point_estimate(const std::vector<Edge>& edges, const Chain& chain) {
    PointEstimate result;
    for (const auto [a, b] : edges) {
        result.connected += chain.cluster[a] == chain.cluster[b];
        result.equal += chain.spin[a] == chain.spin[b];
    }
    return result;
}

int pair_score(const std::vector<Edge>& edges, const Chain& chain) {
    int equal = 0;
    for (const auto [a, b] : edges) equal += chain.spin[a] == chain.spin[b];
    return 2 * equal - int(edges.size());
}

void write_pilot(const Torus& torus, const Chain& chain, int layer) {
    bool first = true;
    for (int j = layer; j <= std::min(layer + 1, int(torus.layers.size()) - 1); ++j) {
        if (!first) std::cout << ',';
        const auto& block = torus.layers[j];
        const auto point = point_estimate(block.point_pairs, chain);
        const double size = double(block.point_pairs.size());
        const double score = pair_score(block.axes, chain) + 0.5 * pair_score(block.diagonals, chain);
        std::cout << point.connected / size << ',' << 2 * point.equal / size - 1 << ',' << score;
        first = false;
    }
    std::cout << '\n';
}

class Validation {
    const Torus& torus;
    std::vector<std::array<double, 4>> mass;
    std::vector<int> occupied;
    std::vector<int> retained_count;

    double projected_second_moment(const std::vector<int>& sublattice, const Chain& chain) {
        std::int64_t squared_sum = 0;
        for (int site : sublattice) {
            const int root = chain.cluster[site];
            squared_sum += 2 * retained_count[root] + 1;
            ++retained_count[root];
        }
        for (int site : sublattice) retained_count[chain.cluster[site]] = 0;
        return squared_sum / (double(sublattice.size()) * sublattice.size());
    }

public:
    explicit Validation(const Torus& torus)
        : torus(torus), mass(torus.volume), retained_count(torus.volume) {}

    void write(const Chain& chain) {
        const auto& spin = chain.spin;
        const auto& cluster = chain.cluster;
        constexpr std::array<std::array<int, 2>, 3> matches{{{0, 5}, {1, 4}, {2, 3}}};
        int point_pair = 0;
        int point_fourth = 0;
        for (const auto& tetrahedron : tetrahedra) {
            std::array<int, 6> connected{};
            for (std::size_t i = 0; i < pairs.size(); ++i) {
                const auto [a, b] = pairs[i];
                connected[i] = cluster[torus.corner[tetrahedron[a]]] == cluster[torus.corner[tetrahedron[b]]];
            }
            point_pair += std::accumulate(connected.begin(), connected.end(), 0);
            bool even = false;
            for (const auto [a, b] : matches) even |= connected[a] && connected[b];
            point_fourth += even;
        }
        for (int i = 0; i < 4; ++i) {
            for (const auto [site, weight] : torus.window[i]) {
                const int root = cluster[site];
                auto& m = mass[root];
                if (std::all_of(m.begin(), m.end(), [](double value) { return value == 0; })) {
                    occupied.push_back(root);
                }
                m[i] += weight;
            }
        }
        double variance = 0;
        double shared = 0;
        std::array<double, 6> window_pairs{};
        for (int root : occupied) {
            auto& m = mass[root];
            for (double w : m) variance += w * w;
            for (std::size_t i = 0; i < pairs.size(); ++i) {
                const auto [a, b] = pairs[i];
                window_pairs[i] += m[a] * m[b];
            }
            shared += m[0] * m[1] * m[2] * m[3];
            m = {};
        }
        occupied.clear();
        const double window_pair = std::accumulate(window_pairs.begin(), window_pairs.end(), 0.0) / 6;
        double window_fourth = -2 * shared;
        for (const auto [a, b] : matches) window_fourth += window_pairs[a] * window_pairs[b];
        unsigned mask = 0;
        for (int i = 0; i < 8; ++i) mask |= unsigned(spin[torus.corner[i]]) << i;

        std::cout << point_pair / 12.0 << ',' << point_fourth / 2.0 << ','
                  << variance / 4 << ',' << window_pair << ',' << window_fourth << ',' << mask;
        for (const auto& retained : torus.sublattices) {
            std::cout << ',' << projected_second_moment(retained, chain);
        }
        std::cout << '\n';
    }
};

} // namespace

int main(int argc, char** argv) {
    std::ios::sync_with_stdio(false);
    std::cout << std::setprecision(12);
    if (argc != 9) {
        std::cerr << "Usage: lift-flow side couplings burn samples seed mode in-spins out-spins\n";
        return 2;
    }
    try {
        Torus torus(std::stoi(argv[1]));
        std::istringstream coupling_stream(argv[2]);
        std::string entry;
        int stage = -1;
        while (std::getline(coupling_stream, entry, ',')) {
            const double coupling = std::stod(entry);
            if (coupling < 0 || coupling > 1) throw std::invalid_argument("Invalid coupling");
            torus.layers.at(++stage).coupling = coupling;
        }
        const int burn = std::stoi(argv[3]);
        const int samples = std::stoi(argv[4]);
        const auto seed = std::stoull(argv[5]);
        const std::string mode = argv[6];
        if (stage < 0 || burn < 0 || samples < 1 || (mode != "pilot" && mode != "validation")) {
            throw std::invalid_argument("Invalid run argument");
        }
        Chain chain(torus, seed);
        if (std::string(argv[7]) != "-") chain.read_spins(argv[7]);
        for (int i = 0; i < burn; ++i) chain.sweep();
        Validation validator(torus);
        for (int i = 0; i < samples; ++i) {
            chain.sweep();
            if (mode == "pilot") write_pilot(torus, chain, stage);
            else validator.write(chain);
        }
        if (std::string(argv[8]) != "-") chain.write_spins(argv[8]);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}

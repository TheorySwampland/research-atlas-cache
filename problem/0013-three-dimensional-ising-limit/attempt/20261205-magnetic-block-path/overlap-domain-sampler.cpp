#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array corners{0, 3, 5, 6};
constexpr std::array<std::array<int, 2>, 6> pairs{{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}};
using PairMoments = std::array<double, 6>;
using Sample = std::array<double, 21>;

struct WindowEntry {
    int site;
    double weight;
};

class Geometry {
public:
    Geometry(int side, bool periodic) : volume(side * side * side) {
        const auto site = [side](int x, int y, int z) { return (x * side + y) * side + z; };
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    if (periodic || x + 1 < side) edges.push_back({i, site((x + 1) % side, y, z)});
                    if (periodic || y + 1 < side) edges.push_back({i, site(x, (y + 1) % side, z)});
                    if (periodic || z + 1 < side) edges.push_back({i, site(x, y, (z + 1) % side)});
                    const std::array xyz{x, y, z};
                    for (int mark = 0; mark < 4; ++mark) {
                        const int corner = corners[mark];
                        double weight = 1;
                        for (int axis = 0; axis < 3; ++axis) {
                            const int center = side / 4 + side / 2 * ((corner >> (2 - axis)) & 1);
                            int distance = std::abs(xyz[axis] - center);
                            if (periodic) distance = std::min(distance, side - distance);
                            if (6 * distance >= side) {
                                weight = 0;
                                break;
                            }
                            const double r = 6.0 * distance / side;
                            weight *= std::exp(1 - 1 / (1 - r * r));
                        }
                        if (weight > 0) windows[mark].push_back({i, weight});
                    }
                }
            }
        }
        if (static_cast<int>(edges.size()) != 3 * side * side * (side - !periodic)) {
            throw std::logic_error("incorrect count of physical nearest-neighbor bonds");
        }
        for (auto& window : windows) {
            double total = 0;
            for (const auto [i, weight] : window) total += weight;
            for (auto& entry : window) entry.weight /= total;
        }
    }

    int volume;
    std::vector<std::array<int, 2>> edges;
    std::array<std::vector<WindowEntry>, 4> windows;
};

class Clusters {
public:
    explicit Clusters(int volume) : parent_(volume) {}

    void reset() { std::fill(parent_.begin(), parent_.end(), -1); }

    bool root_vertex(int i) const { return parent_[i] < 0; }

    int root(int i) {
        while (parent_[i] >= 0) {
            if (parent_[parent_[i]] >= 0) parent_[i] = parent_[parent_[i]];
            i = parent_[i];
        }
        return i;
    }

    void join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return;
        if (parent_[i] > parent_[j]) std::swap(i, j);
        parent_[i] += parent_[j];
        parent_[j] = i;
    }

private:
    std::vector<int> parent_;
};

class WindowMass {
public:
    explicit WindowMass(const Geometry& geometry) : g_(geometry), mass_(g_.volume) {}

    void gather(Clusters& clusters) {
        for (const int cluster : touched_) mass_[cluster].fill(0);
        touched_.clear();
        for (int mark = 0; mark < 4; ++mark) {
            for (const auto [site, weight] : g_.windows[mark]) {
                const int cluster = clusters.root(site);
                const auto& m = mass_[cluster];
                if (m[0] + m[1] + m[2] + m[3] == 0) touched_.push_back(cluster);
                mass_[cluster][mark] += weight;
            }
        }
    }

    std::array<double, 8> native() const {
        std::array<double, 8> moments{};
        double all_equal = 0;
        for (const int cluster : touched_) {
            const auto& m = mass_[cluster];
            for (int i = 0; i < 6; ++i) moments[i] += m[pairs[i][0]] * m[pairs[i][1]];
            all_equal += m[0] * m[1] * m[2] * m[3];
            for (const double item : m) moments[7] += item * item / 4;
        }
        moments[6] = moments[0] * moments[5] + moments[1] * moments[4]
            + moments[2] * moments[3] - 2 * all_equal;
        return moments;
    }

    std::array<PairMoments, 2> conditional(const std::vector<std::uint8_t>& domain) const {
        std::array<PairMoments, 2> moments{};
        for (const int cluster : touched_) {
            const auto& m = mass_[cluster];
            auto& row = moments[domain[cluster]];
            for (int i = 0; i < 6; ++i) row[i] += m[pairs[i][0]] * m[pairs[i][1]];
        }
        return moments;
    }

private:
    const Geometry& g_;
    std::vector<std::array<double, 4>> mass_;
    std::vector<int> touched_;
};

class NativeChain {
public:
    NativeChain(const Geometry& geometry, std::uint64_t seed)
        : spin(geometry.volume), g_(geometry), rng_(seed), clusters_(g_.volume),
          color_(g_.volume), masses_(g_) {
        for (auto& s : spin) s = rng_() >> 63;
    }

    void sweep() {
        clusters_.reset();
        for (const auto [i, j] : g_.edges) {
            if (spin[i] == spin[j] && (rng_() >> 11) < cutoff_) clusters_.join(i, j);
        }
        for (int i = 0; i < g_.volume; ++i) {
            if (clusters_.root_vertex(i)) color_[i] = rng_() >> 63;
        }
        for (int i = 0; i < g_.volume; ++i) spin[i] = color_[clusters_.root(i)];
    }

    std::array<double, 8> native() {
        masses_.gather(clusters_);
        return masses_.native();
    }

    std::vector<std::uint8_t> spin;

private:
    const Geometry& g_;
    std::mt19937_64 rng_;
    Clusters clusters_;
    std::vector<std::uint8_t> color_;
    WindowMass masses_;
    const std::uint64_t cutoff_ = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
};

class OverlapDomain {
public:
    OverlapDomain(const Geometry& geometry, std::uint64_t seed)
        : g_(geometry), rng_(seed), clusters_(g_.volume), masses_(g_), domain_(g_.volume) {}

    void measure(const NativeChain& a, const NativeChain& b, Sample& sample) {
        clusters_.reset();
        int agree = 0;
        for (int i = 0; i < g_.volume; ++i) {
            domain_[i] = a.spin[i] == b.spin[i];
            agree += domain_[i];
        }
        for (const auto [i, j] : g_.edges) {
            if (domain_[i] == domain_[j] && a.spin[i] == a.spin[j] && (rng_() >> 11) < cutoff_) {
                clusters_.join(i, j);
            }
        }
        masses_.gather(clusters_);
        const auto moments = masses_.conditional(domain_);
        std::copy(moments[0].begin(), moments[0].end(), sample.begin() + 8);
        std::copy(moments[1].begin(), moments[1].end(), sample.begin() + 14);
        sample[20] = static_cast<double>(agree) / g_.volume;
    }

private:
    const Geometry& g_;
    std::mt19937_64 rng_;
    Clusters clusters_;
    WindowMass masses_;
    std::vector<std::uint8_t> domain_;
    const std::uint64_t cutoff_ = static_cast<std::uint64_t>(-std::expm1(-4 * beta) * 0x1p53);
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc != 9) {
            throw std::invalid_argument("expected side torus|free seed-a seed-b seed-bonds burn kept output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        const auto seed_a = std::stoull(argv[3]);
        const auto seed_b = std::stoull(argv[4]);
        const auto seed_bonds = std::stoull(argv[5]);
        const int burn = std::stoi(argv[6]);
        const int kept = std::stoi(argv[7]);
        if ((side != 8 && side != 16 && side != 32) || (boundary != "torus" && boundary != "free") ||
            seed_a == seed_b || seed_a == seed_bonds || seed_b == seed_bonds || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid simulation parameters");
        }
        Geometry geometry(side, boundary == "torus");
        NativeChain a(geometry, seed_a);
        NativeChain b(geometry, seed_b);
        OverlapDomain overlap(geometry, seed_bonds);
        for (int i = 0; i < burn; ++i) {
            a.sweep();
            b.sweep();
        }
        std::ofstream out(argv[8], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < kept; ++i) {
            a.sweep();
            b.sweep();
            const auto first = a.native();
            const auto second = b.native();
            Sample row{};
            for (std::size_t j = 0; j < first.size(); ++j) row[j] = (first[j] + second[j]) / 2;
            overlap.measure(a, b, row);
            out.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
        }
        out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

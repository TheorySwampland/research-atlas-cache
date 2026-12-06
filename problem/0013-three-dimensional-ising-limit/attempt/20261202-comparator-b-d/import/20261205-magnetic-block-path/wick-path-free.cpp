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
#include <utility>
#include <vector>

namespace {

constexpr std::array corners{0, 3, 5, 6};
constexpr std::array contrast_masks{4, 2, 1, 6, 5, 3};

class FreeChain {
public:
    FreeChain(int side, double beta, std::uint64_t seed)
        : side_(side), volume_(side * side * side),
          cutoff_(static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53)),
          rng_(seed), spin_(volume_), color_(volume_), cluster_(volume_),
          block_(volume_), block_sums_(volume_ / 8), cluster_type_(volume_),
          group_block_(16 * (volume_ / 8)) {
        const int half = side / 2;
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    if (x + 1 < side) edges_.emplace_back(i, site(x + 1, y, z));
                    if (y + 1 < side) edges_.emplace_back(i, site(x, y + 1, z));
                    if (z + 1 < side) edges_.emplace_back(i, site(x, y, z + 1));
                    block_[i] = ((x / 2) * half + y / 2) * half + z / 2;
                    for (int k = 0; k < 4; ++k) {
                        const int c = corners[k];
                        const double weight = axis_weight(x, c >> 2)
                            * axis_weight(y, (c >> 1) & 1) * axis_weight(z, c & 1);
                        if (weight > 0) marks_[k].emplace_back(i, weight);
                    }
                }
            }
        }
        const auto count = static_cast<std::size_t>(3 * side * side * (side - 1));
        if (edges_.size() != count) throw std::runtime_error("incorrect free edge count");
        for (int k = 0; k < 4; ++k) {
            auto& mark = marks_[k];
            double total = 0;
            for (const auto [i, w] : mark) {
                const int x = i / (side * side);
                const int y = (i / side) % side;
                const int z = i % side;
                const int octant = 4 * (x / half) + 2 * (y / half) + z / half;
                if (octant != corners[k]) throw std::runtime_error("window left its expected octant");
                total += w;
            }
            for (auto& entry : mark) entry.second /= total;
        }
        for (auto& s : spin_) s = rng_() >> 63 ? 1 : -1;
        for (int stride = 1; stride < half; stride *= 2) {
            for (int x = 0; x < half; ++x) {
                for (int y = 0; y < half; ++y) {
                    for (int z = 0; z < half; ++z) {
                        const int parity = (4 * ((x / stride) % 2) +
                                            2 * ((y / stride) % 2) + ((z / stride) % 2));
                        phase_.push_back(parity);
                    }
                }
            }
        }
        const int levels = static_cast<int>(phase_.size() / block_sums_.size());
        groups_.resize((5 + 6 * levels) * 16);
    }

    void sweep() {
        std::fill(cluster_.begin(), cluster_.end(), -1);
        for (const auto [a, b] : edges_) {
            if (spin_[a] == spin_[b] && (rng_() >> 11) < cutoff_) join(a, b);
        }
        for (int i = 0; i < volume_; ++i) {
            if (cluster_[i] < 0) color_[i] = rng_() >> 63 ? 1 : -1;
        }
        for (int i = 0; i < volume_; ++i) spin_[i] = color_[root(i)];
    }

    void write(std::ostream& out) {
        int energy = 0;
        for (const auto [a, b] : edges_) energy += spin_[a] * spin_[b];
        const std::int32_t output_energy = energy;
        std::array<double, 4> window{};
        for (int k = 0; k < 4; ++k) {
            for (const auto [i, w] : marks_[k]) window[k] += w * spin_[i];
        }
        std::fill(block_sums_.begin(), block_sums_.end(), 0);
        for (int i = 0; i < volume_; ++i) block_sums_[block_[i]] += spin_[i];
        out.write(reinterpret_cast<const char*>(&output_energy), sizeof(output_energy));
        out.write(reinterpret_cast<const char*>(window.data()), sizeof(window));
        out.write(reinterpret_cast<const char*>(block_sums_.data()), block_sums_.size());
    }

    void write_group_orbit(std::ostream& out) {
        std::fill(cluster_type_.begin(), cluster_type_.end(), 0);
        std::fill(group_block_.begin(), group_block_.end(), 0);
        std::fill(groups_.begin(), groups_.end(), 0.);
        const int count = static_cast<int>(block_sums_.size());
        const int levels = static_cast<int>(phase_.size()) / count;
        const int columns = 5 + 6 * levels;
        for (int k = 0; k < 4; ++k) {
            for (const auto& entry : marks_[k]) cluster_type_[root(entry.first)] |= 1 << k;
        }
        for (int i = 0; i < volume_; ++i) {
            const int type = cluster_type_[root(i)];
            group_block_[type * count + block_[i]] += spin_[i];
        }
        for (int k = 0; k < 4; ++k) {
            for (const auto [i, w] : marks_[k]) {
                const int type = cluster_type_[root(i)];
                groups_[type * columns + k] += w * spin_[i];
            }
        }
        for (int type = 0; type < 16; ++type) {
            double* row = &groups_[type * columns];
            for (int ib = 0; ib < count; ++ib) {
                const int sum = group_block_[type * count + ib];
                if (sum == 0) continue;
                row[4] += sum;
                for (int level = 0; level < levels; ++level) {
                    const unsigned int p = phase_[level * count + ib];
                    for (int mode = 0; mode < 6; ++mode) {
                        const unsigned int mask = contrast_masks[mode];
                        row[5 + 6 * level + mode] += ((std::popcount(p & mask) % 2) ? -sum : sum);
                    }
                }
            }
            for (int i = 4; i < columns; ++i) row[i] /= volume_;
        }
        out.write(reinterpret_cast<const char*>(groups_.data()), groups_.size() * sizeof(double));
    }

private:
    int side_;
    int volume_;
    std::uint64_t cutoff_;
    std::mt19937_64 rng_;
    std::vector<std::int8_t> spin_;
    std::vector<std::int8_t> color_;
    std::vector<int> cluster_;
    std::vector<int> block_;
    std::vector<std::int8_t> block_sums_;
    std::vector<int> cluster_type_;
    std::vector<std::int8_t> group_block_;
    std::vector<unsigned int> phase_;
    std::vector<double> groups_;
    std::vector<std::pair<int, int>> edges_;
    std::array<std::vector<std::pair<int, double>>, 4> marks_;

    int site(int x, int y, int z) const { return (x * side_ + y) * side_ + z; }

    double axis_weight(int coordinate, int bit) const {
        const int center = side_ / 4 + bit * side_ / 2;
        const int distance = std::abs(coordinate - center);
        if (6 * distance >= side_) return 0;
        const double r = 6.0 * distance / side_;
        return std::exp(1 - 1 / (1 - r * r));
    }

    int root(int i) {
        while (cluster_[i] >= 0) {
            if (cluster_[cluster_[i]] >= 0) cluster_[i] = cluster_[cluster_[i]];
            i = cluster_[i];
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (cluster_[a] > cluster_[b]) std::swap(a, b);
        cluster_[a] += cluster_[b];
        cluster_[b] = a;
    }
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc != 7 && argc != 8) throw std::runtime_error("expected side beta seed burn kept output [orbit]");
        const bool orbit = argc == 8 && std::string_view(argv[7]) == "orbit";
        if (argc == 8 && !orbit) throw std::runtime_error("unknown output mode");
        const int side = std::stoi(argv[1]);
        const double beta = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]);
        const int kept = std::stoi(argv[5]);
        if (side < 8 || side > 64 || (side & (side - 1)) || !std::isfinite(beta)
            || beta < 0 || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid free-box parameters");
        }
        std::ofstream output(argv[6], std::ios::binary);
        output.exceptions(std::ios::failbit | std::ios::badbit);
        FreeChain chain(side, beta, seed);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep();
            if (orbit) chain.write_group_orbit(output);
            else chain.write(output);
        }
        output.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

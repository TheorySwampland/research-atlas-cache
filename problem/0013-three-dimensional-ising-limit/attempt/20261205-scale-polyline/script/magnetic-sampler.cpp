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

constexpr std::array marked_corners{0, 3, 5, 6};
using Score = std::array<double, 2>;
using ScoreTable = std::array<Score, 256>;

class Clusters {
public:
    explicit Clusters(int size) : parent_(size) {}

    void clear() { std::fill(parent_.begin(), parent_.end(), -1); }

    int root(int site) {
        while (parent_[site] >= 0) {
            const int parent = parent_[site];
            if (parent_[parent] >= 0) parent_[site] = parent_[parent];
            site = parent;
        }
        return site;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent_[a] > parent_[b]) std::swap(a, b);
        parent_[a] += parent_[b];
        parent_[b] = a;
    }

    bool is_root(int site) const { return parent_[site] < 0; }

private:
    std::vector<int> parent_;
};

struct WindowEntry {
    int site;
    double weight;
};

struct Observation {
    std::int32_t energy = 0;
    std::array<double, 4> mark{};
    std::array<std::int8_t, 8> point{};
    std::vector<std::int8_t> block;

    void write(std::ostream& out) const {
        out.write(reinterpret_cast<const char*>(&energy), sizeof(energy));
        out.write(reinterpret_cast<const char*>(mark.data()), sizeof(mark));
        out.write(reinterpret_cast<const char*>(point.data()), sizeof(point));
        out.write(reinterpret_cast<const char*>(block.data()), block.size());
    }
};

class Chain {
public:
    Chain(int side, double coupling, std::uint64_t seed)
        : side_(side), volume_(side * side * side),
          occupation_(static_cast<std::uint64_t>(-std::expm1(-2 * coupling) * 0x1p53)),
          rng_(seed), clusters_(volume_), spin_(volume_), color_(volume_) {
        neighbors_.reserve(volume_);
        block_site_.reserve(volume_ / 8);
        observation_.block.resize(volume_ / 8);
        const int half = side_ / 2;
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    neighbors_.push_back({
                        site((x + 1) % side_, y, z),
                        site(x, (y + 1) % side_, z),
                        site(x, y, (z + 1) % side_),
                    });
                    add_window_entry(x, y, z);
                }
            }
        }
        for (int corner = 0; corner < 8; ++corner) {
            point_site_[corner] = site(half * (corner >> 2),
                                       half * ((corner >> 1) & 1),
                                       half * (corner & 1));
        }
        for (int x = 0; x < half; ++x) {
            for (int y = 0; y < half; ++y) {
                for (int z = 0; z < half; ++z) {
                    std::array<int, 8> sites{};
                    for (int offset = 0; offset < 8; ++offset) {
                        sites[offset] = site(physical(2 * x + (offset >> 2)),
                                             physical(2 * y + ((offset >> 1) & 1)),
                                             physical(2 * z + (offset & 1)));
                    }
                    block_site_.push_back(sites);
                }
            }
        }
        for (auto& window : windows_) {
            double total = 0;
            for (const auto& entry : window) total += entry.weight;
            for (auto& entry : window) entry.weight /= total;
        }
        for (auto& spin : spin_) spin = rng_() >> 63;
    }

    void sweep() {
        clusters_.clear();
        for (int i = 0; i < volume_; ++i) {
            const auto spin = spin_[i];
            for (const int neighbor : neighbors_[i]) {
                if (spin == spin_[neighbor] && (rng_() >> 11) < occupation_) {
                    clusters_.join(i, neighbor);
                }
            }
        }
        for (int i = 0; i < volume_; ++i) {
            if (clusters_.is_root(i)) color_[i] = rng_() >> 63;
        }
        for (int i = 0; i < volume_; ++i) spin_[i] = color_[clusters_.root(i)];
    }

    const Observation& observe() {
        int disagree = 0;
        for (int i = 0; i < volume_; ++i) {
            const auto spin = spin_[i];
            for (const int neighbor : neighbors_[i]) disagree += spin ^ spin_[neighbor];
        }
        observation_.energy = 3 * volume_ - 2 * disagree;

        observation_.mark.fill(0);
        for (int i = 0; i < 4; ++i) {
            for (const auto& entry : windows_[i]) {
                observation_.mark[i] += entry.weight * sign(entry.site);
            }
        }
        for (int i = 0; i < 8; ++i) observation_.point[i] = sign(point_site_[i]);
        for (std::size_t i = 0; i < block_site_.size(); ++i) {
            int up = 0;
            for (const int site : block_site_[i]) up += spin_[site];
            observation_.block[i] = 2 * up - 8;
        }
        return observation_;
    }

    Score pulse_score(const ScoreTable& table) const {
        Score score{};
        for (const auto& block : block_site_) {
            unsigned int mask = 0;
            for (int offset = 0; offset < 8; ++offset) {
                mask |= static_cast<unsigned int>(spin_[block[offset]]) << offset;
            }
            for (int direction = 0; direction < 2; ++direction) {
                score[direction] += table[mask][direction];
            }
        }
        return score;
    }

    void check_observation() {
        std::fill(spin_.begin(), spin_.end(), 1);
        const Observation uniform = observe();
        if (uniform.energy != 3 * volume_ ||
            !std::all_of(uniform.mark.begin(), uniform.mark.end(),
                         [](double value) { return std::abs(value - 1) < 1e-12; }) ||
            !std::all_of(uniform.point.begin(), uniform.point.end(),
                         [](int value) { return value == 1; }) ||
            !std::all_of(uniform.block.begin(), uniform.block.end(),
                         [](int value) { return value == 8; })) {
            throw std::runtime_error("uniform observation failed");
        }

        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) spin_[site(x, y, z)] = (x + y + z) & 1;
            }
        }
        const Observation alternating = observe();
        if (alternating.energy != -3 * volume_ ||
            !std::all_of(alternating.block.begin(), alternating.block.end(),
                         [](int value) { return value == 0; })) {
            throw std::runtime_error("alternating observation failed");
        }

        const int half = side_ / 2;
        for (int corner = 0; corner < 8; ++corner) {
            std::fill(spin_.begin(), spin_.end(), 0);
            spin_[point_site_[corner]] = 1;
            const Observation impulse = observe();
            const int bx = side_ / 8 + (side_ / 4) * (corner >> 2);
            const int by = side_ / 8 + (side_ / 4) * ((corner >> 1) & 1);
            const int bz = side_ / 8 + (side_ / 4) * (corner & 1);
            const int expected = (bx * half + by) * half + bz;
            if (impulse.energy != 3 * volume_ - 12 || impulse.point[corner] != 1 ||
                impulse.block[expected] != -6 ||
                std::count(impulse.point.begin(), impulse.point.end(), 1) != 1 ||
                std::count(impulse.block.begin(), impulse.block.end(), -6) != 1) {
                throw std::runtime_error("corner impulse observation failed");
            }
            for (int i = 0; i < 4; ++i) {
                if (marked_corners[i] == corner ? impulse.mark[i] <= -1
                                                : std::abs(impulse.mark[i] + 1) > 1e-12) {
                    throw std::runtime_error("window impulse observation failed");
                }
            }
        }
        for (int i = 0; i < 4; ++i) {
            for (const auto& entry : windows_[i]) {
                const std::array coordinates{
                    entry.site / (side_ * side_), (entry.site / side_) % side_, entry.site % side_,
                };
                int octant = 0;
                for (const int coordinate : coordinates) {
                    octant = 2 * octant + ((coordinate + side_ / 4) % side_) / half;
                }
                if (octant != marked_corners[i]) throw std::runtime_error("window left its octant");
            }
        }

        ScoreTable mask_table{};
        for (std::size_t mask = 0; mask < mask_table.size(); ++mask) {
            mask_table[mask][0] = mask;
            mask_table[mask][1] = std::popcount(mask);
        }
        for (int offset = 0; offset < 8; ++offset) {
            std::fill(spin_.begin(), spin_.end(), 0);
            spin_[block_site_.front()[offset]] = 1;
            if (pulse_score(mask_table) != Score{static_cast<double>(1u << offset), 1}) {
                throw std::runtime_error("pulse mask ordering failed");
            }
        }
    }

private:
    int site(int x, int y, int z) const { return (x * side_ + y) * side_ + z; }
    int physical(int block_coordinate) const { return (block_coordinate + 3 * side_ / 4) % side_; }
    int sign(int site) const { return 2 * spin_[site] - 1; }

    double window_axis(int coordinate, int center) const {
        const int direct = std::abs(coordinate - center);
        const int distance = std::min(direct, side_ - direct);
        if (6 * distance >= side_) return 0;
        const double fraction = 6.0 * distance / side_;
        return std::exp(1 - 1 / (1 - fraction * fraction));
    }

    void add_window_entry(int x, int y, int z) {
        const int half = side_ / 2;
        for (int i = 0; i < 4; ++i) {
            const int corner = marked_corners[i];
            const double weight = window_axis(x, half * (corner >> 2))
                * window_axis(y, half * ((corner >> 1) & 1))
                * window_axis(z, half * (corner & 1));
            if (weight > 0) windows_[i].push_back({site(x, y, z), weight});
        }
    }

    int side_;
    int volume_;
    std::uint64_t occupation_;
    std::mt19937_64 rng_;
    Clusters clusters_;
    std::vector<unsigned char> spin_;
    std::vector<unsigned char> color_;
    std::vector<std::array<int, 3>> neighbors_;
    std::vector<std::array<int, 8>> block_site_;
    std::array<int, 8> point_site_{};
    std::array<std::vector<WindowEntry>, 4> windows_;
    Observation observation_;
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            for (const int side : {8, 16, 32}) Chain(side, 0.221654626, 1).check_observation();
            return 0;
        }
        if (argc != 7 && argc != 9) {
            throw std::invalid_argument("expected side J seed burn kept output [score-table score-output]");
        }
        const int side = std::stoi(argv[1]);
        const double coupling = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]);
        const int kept = std::stoi(argv[5]);
        if (side < 8 || side > 256 || (side & (side - 1)) || !std::isfinite(coupling) ||
            coupling < 0 || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid run parameters");
        }
        std::ofstream out(argv[6], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        ScoreTable table{};
        std::ofstream pulse_out;
        if (argc == 9) {
            std::ifstream input(argv[7], std::ios::binary);
            input.exceptions(std::ios::failbit | std::ios::badbit);
            input.read(reinterpret_cast<char*>(table.data()), sizeof(table));
            if (input.peek() != std::char_traits<char>::eof()) {
                throw std::invalid_argument("score table size mismatch");
            }
            pulse_out.open(argv[8], std::ios::binary);
            pulse_out.exceptions(std::ios::failbit | std::ios::badbit);
        }
        Chain chain(side, coupling, seed);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep();
            chain.observe().write(out);
            if (pulse_out.is_open()) {
                const auto score = chain.pulse_score(table);
                pulse_out.write(reinterpret_cast<const char*>(score.data()), sizeof(score));
            }
        }
        out.close();
        if (pulse_out.is_open()) pulse_out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

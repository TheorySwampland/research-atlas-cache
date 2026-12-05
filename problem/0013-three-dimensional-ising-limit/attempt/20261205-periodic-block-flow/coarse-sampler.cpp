#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

namespace {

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

class Chain {
public:
    Chain(int side, double coupling, std::uint64_t seed)
        : side_(side), volume_(side * side * side), occupation_(-std::expm1(-2 * coupling)),
          rng_(seed), clusters_(volume_), spin_(volume_), color_(volume_) {
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    const int u = site(x, y, z);
                    edges_.push_back({u, site((x + 1) % side_, y, z)});
                    edges_.push_back({u, site(x, (y + 1) % side_, z)});
                    edges_.push_back({u, site(x, y, (z + 1) % side_)});
                    if (((x | y | z) & 1) == 0) kept_.push_back(u);
                    add_window_entry(x, y, z);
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
        for (auto [a, b] : edges_) {
            if (spin_[a] == spin_[b] && uniform() < occupation_) clusters_.join(a, b);
        }
        for (int i = 0; i < volume_; ++i) {
            if (clusters_.is_root(i)) color_[i] = rng_() >> 63;
        }
        for (int i = 0; i < volume_; ++i) spin_[i] = color_[clusters_.root(i)];
    }

    void write_sample(std::ostream& out) const {
        std::vector<unsigned char> block((kept_.size() + 7) / 8);
        for (std::size_t i = 0; i < kept_.size(); ++i) {
            block[i / 8] |= static_cast<unsigned char>(spin_[kept_[i]] << (i % 8));
        }
        std::array<double, 5> weight_and_mark{1, 0, 0, 0, 0};
        for (int i = 0; i < 4; ++i) {
            for (const auto& entry : windows_[i]) {
                weight_and_mark[i + 1] += entry.weight * (2 * spin_[entry.site] - 1);
            }
        }
        out.write(reinterpret_cast<const char*>(block.data()), block.size());
        out.write(reinterpret_cast<const char*>(weight_and_mark.data()), sizeof(weight_and_mark));
    }

private:
    int site(int x, int y, int z) const { return (x * side_ + y) * side_ + z; }

    double uniform() { return static_cast<double>(rng_() >> 11) * 0x1p-53; }

    double window_axis(int coordinate, int center) const {
        const int direct = std::abs(coordinate - center);
        const int distance = std::min(direct, side_ - direct);
        if (6 * distance >= side_) return 0;
        const double fraction = 6.0 * distance / side_;
        return std::exp(1 - 1 / (1 - fraction * fraction));
    }

    void add_window_entry(int x, int y, int z) {
        constexpr std::array corners{0, 3, 5, 6};
        for (int i = 0; i < 4; ++i) {
            const int corner = corners[i];
            const int half = side_ / 2;
            const double weight = window_axis(x, half * ((corner >> 2) & 1))
                * window_axis(y, half * ((corner >> 1) & 1))
                * window_axis(z, half * (corner & 1));
            if (weight > 0) windows_[i].push_back({site(x, y, z), weight});
        }
    }

    int side_;
    int volume_;
    double occupation_;
    std::mt19937_64 rng_;
    Clusters clusters_;
    std::vector<unsigned char> spin_;
    std::vector<unsigned char> color_;
    std::vector<std::array<int, 2>> edges_;
    std::vector<int> kept_;
    std::array<std::vector<WindowEntry>, 4> windows_;
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc != 7) throw std::invalid_argument("expected side J seed burn kept output");
        const int side = std::stoi(argv[1]);
        const double coupling = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]);
        const int kept = std::stoi(argv[5]);
        if (side < 4 || (side & (side - 1)) || !std::isfinite(coupling) || coupling < 0 ||
            burn < 0 || kept < 1) throw std::invalid_argument("invalid run parameters");
        std::ofstream out(argv[6], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        Chain chain(side, coupling, seed);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep();
            chain.write_sample(out);
        }
        out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

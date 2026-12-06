#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array even{0, 3, 5, 6};
constexpr std::array odd{1, 2, 4, 7};
constexpr std::array<std::array<int, 2>, 6> pairs{{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}};
using Field = std::array<int, 64>;

int site(int width, int x, int y, int z) { return (x * width + y) * width + z; }
int bit_sign(unsigned mask, int bit) { return (mask >> bit) & 1u ? 1 : -1; }

class OpenCube {
public:
    explicit OpenCube(int width)
        : width_(width), slice_(width * width), volume_(width * width * width),
          plane_states_(1u << slice_), plane_weight_(plane_states_), values_(plane_states_),
          field_energy_(plane_states_) {
        for (unsigned state = 0; state < plane_states_; ++state) {
            int energy = 0;
            for (int y = 0; y < width_; ++y) {
                for (int z = 0; z < width_; ++z) {
                    const int i = y * width_ + z;
                    const int spin = bit_sign(state, i);
                    if (y + 1 < width_) energy += spin * bit_sign(state, i + width_);
                    if (z + 1 < width_) energy += spin * bit_sign(state, i + 1);
                }
            }
            plane_weight_[state] = std::exp(beta * energy);
        }
        for (int i = 0; i < static_cast<int>(field_weight_.size()); ++i) {
            field_weight_[i] = std::exp(beta * (i - field_offset));
        }
        if (width_ == 2) cube_table_ = create_small_table();
    }

    double log_partition(const Field& field, bool periodic = true) {
        if (width_ == 2 && periodic) {
            unsigned code = 0;
            for (int i = 0; i < volume_; ++i) code |= static_cast<unsigned>((field[i] + 3) / 2) << (2 * i);
            return cube_table_[code];
        }
        return transfer(field);
    }

    void self_test() {
        if (width_ == 4) {
            Field field{};
            Field rotated{};
            for (int x = 0; x < width_; ++x) {
                for (int y = 0; y < width_; ++y) {
                    for (int z = 0; z < width_; ++z) {
                        const int value = (13 * x + 5 * y + 3 * z) % 7 - 3;
                        field[site(width_, x, y, z)] = value;
                        rotated[site(width_, z, x, y)] = value;
                    }
                }
            }
            if (std::abs(transfer(field) - transfer(rotated)) > 2e-12) {
                throw std::runtime_error("four-slice transfer violates cube rotation symmetry");
            }
            return;
        }
        for (unsigned code : {0u, 65535u, 43362u, 0x55aau, 0xba52u, 42u, 53842u}) {
            Field field{};
            for (int i = 0; i < volume_; ++i) field[i] = 2 * static_cast<int>((code >> (2 * i)) & 3u) - 3;
            double sum = 0;
            for (unsigned state = 0; state < 256; ++state) {
                int energy = cube_energy(state);
                for (int i = 0; i < volume_; ++i) energy += bit_sign(state, i) * field[i];
                sum += std::exp(beta * energy);
            }
            const double exact = std::log(sum);
            if (std::abs(log_partition(field) - exact) > 1e-12 ||
                std::abs(transfer(field) - exact) > 1e-12) {
                throw std::runtime_error("open-cube table, transfer, and 256-state enumeration disagree");
            }
        }
    }

private:
    static constexpr int field_offset = 48;
    int width_;
    int slice_;
    int volume_;
    unsigned plane_states_;
    std::vector<double> plane_weight_;
    std::vector<double> values_;
    std::vector<int> field_energy_;
    std::array<double, 2 * field_offset + 1> field_weight_{};
    std::vector<double> cube_table_;

    static int cube_energy(unsigned state) {
        int e = 0;
        for (int bit : {1, 2, 4}) {
            for (int i = 0; i < 8; ++i) {
                if ((i & bit) == 0) e += bit_sign(state, i) * bit_sign(state, i ^ bit);
            }
        }
        return e;
    }

    static std::vector<double> create_small_table() {
        std::vector<double> weight(256);
        for (unsigned state = 0; state < 256; ++state) weight[state] = std::exp(beta * cube_energy(state));
        unsigned prefix_size = 1;
        for (int i = 0; i < 8; ++i) {
            std::vector<double> expanded(2 * weight.size());
            for (int field = 0; field < 4; ++field) {
                const double positive = std::exp(beta * (2 * field - 3));
                const double negative = 1 / positive;
                const unsigned rest_count = 1u << (7 - i);
                for (unsigned rest = 0; rest < rest_count; ++rest) {
                    for (unsigned prefix = 0; prefix < prefix_size; ++prefix) {
                        const unsigned old = 2 * rest * prefix_size + prefix;
                        const unsigned next = (4 * rest + field) * prefix_size + prefix;
                        expanded[next] = negative * weight[old] + positive * weight[old + prefix_size];
                    }
                }
            }
            weight.swap(expanded);
            prefix_size *= 4;
        }
        for (double& value : weight) value = std::log(value);
        return weight;
    }

    double transfer(const Field& field) {
        std::fill(values_.begin(), values_.end(), 1);
        const double opposite = std::exp(-2 * beta);
        for (int layer = 0; layer < width_; ++layer) {
            if (layer != 0) {
                // Tensor product of one-bit transfer matrices, with exp(beta) removed per bit.
                for (unsigned half = 1; half < plane_states_; half *= 2) {
                    for (unsigned start = 0; start < plane_states_; start += 2 * half) {
                        for (unsigned i = start; i < start + half; ++i) {
                            const double a = values_[i];
                            const double b = values_[i + half];
                            values_[i] = a + opposite * b;
                            values_[i + half] = b + opposite * a;
                        }
                    }
                }
            }
            const int* h = field.data() + layer * slice_;
            field_energy_[0] = -std::accumulate(h, h + slice_, 0);
            for (int bit = 0; bit < slice_; ++bit) {
                const int increment = 2 * h[bit];
                const unsigned half = 1u << bit;
                for (unsigned i = 0; i < half; ++i) field_energy_[i + half] = field_energy_[i] + increment;
            }
            for (unsigned i = 0; i < plane_states_; ++i) {
                values_[i] *= plane_weight_[i] * field_weight_[field_energy_[i] + field_offset];
            }
        }
        return std::log(std::accumulate(values_.begin(), values_.end(), 0.0))
               + beta * slice_ * (width_ - 1);
    }
};

class Native {
public:
    Native(int side, std::uint64_t seed, bool periodic = true)
        : side_(side), width_(side / 2), periodic_(periodic), rng_(seed), spin_(side * side * side),
          cluster_(spin_.size()), color_(spin_.size()), cube_(width_) {
        const int volume = static_cast<int>(spin_.size());
        neighbors_.resize(volume);
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    const int i = site(side_, x, y, z);
                    const std::array point{x, y, z};
                    const int octant = 4 * (x / width_) + 2 * (y / width_) + z / width_;
                    const int local = site(width_, x % width_, y % width_, z % width_);
                    neighbors_[i] = {
                        x + 1 < side_ || periodic_ ? site(side_, (x + 1) % side_, y, z) : -1,
                        y + 1 < side_ || periodic_ ? site(side_, x, (y + 1) % side_, z) : -1,
                        z + 1 < side_ || periodic_ ? site(side_, x, y, (z + 1) % side_) : -1,
                    };
                    const auto even_at = std::find(even.begin(), even.end(), octant);
                    if (even_at != even.end()) {
                        const int mark = static_cast<int>(even_at - even.begin());
                        blocks_[mark].push_back(i);
                        for (int axis = 0; axis < 3; ++axis) {
                            const int offset = point[axis] % width_;
                            if (offset == 0) faces_[mark][2 * axis].push_back(i);
                            if (offset + 1 == width_) faces_[mark][2 * axis + 1].push_back(i);
                        }
                        const double weight = axis_weight(x, octant >> 2)
                            * axis_weight(y, (octant >> 1) & 1) * axis_weight(z, octant & 1);
                        if (weight != 0) windows_[mark].push_back({i, weight});
                        continue;
                    }
                    const int odd_at = static_cast<int>(std::find(odd.begin(), odd.end(), octant) - odd.begin());
                    for (int axis = 0; axis < 3; ++axis) {
                        const int offset = point[axis] % width_;
                        if (offset != 0 && offset + 1 != width_) continue;
                        auto adjacent = point;
                        adjacent[axis] += offset == 0 ? -1 : 1;
                        if (!periodic_ && (adjacent[axis] < 0 || adjacent[axis] >= side_)) continue;
                        adjacent[axis] = (adjacent[axis] + side_) % side_;
                        const int neighbor = site(side_, adjacent[0], adjacent[1], adjacent[2]);
                        const int even_octant = octant ^ (4 >> axis);
                        auto& group = boundary_[odd_at][axis];
                        group.mark = static_cast<int>(std::find(even.begin(), even.end(), even_octant) - even.begin());
                        group.entries.push_back({local, neighbor});
                    }
                }
            }
        }
        for (auto& window : windows_) {
            double sum = 0;
            for (const auto& entry : window) sum += entry.weight;
            for (auto& entry : window) entry.weight /= sum;
        }
        for (const auto& octant : boundary_) {
            for (const auto& face_pair : octant) {
                if (face_pair.entries.size() != static_cast<unsigned>((periodic_ ? 2 : 1) * width_ * width_)) {
                    throw std::runtime_error("wrong number of edges on the physical contact faces");
                }
            }
        }
        for (auto& s : spin_) s = (rng_() >> 63) ? 1 : -1;
    }

    void sweep() {
        const int volume = static_cast<int>(spin_.size());
        std::fill(cluster_.begin(), cluster_.end(), -1);
        for (int i = 0; i < volume; ++i) {
            for (const int neighbor : neighbors_[i]) {
                if (neighbor >= 0 && spin_[i] == spin_[neighbor] && (rng_() >> 11) < cutoff_) join(i, neighbor);
            }
        }
        for (int i = 0; i < volume; ++i) {
            if (cluster_[i] < 0) color_[i] = (rng_() >> 63) ? 1 : -1;
        }
        for (int i = 0; i < volume; ++i) spin_[i] = color_[root(i)];
    }

    std::array<double, 3> audit() const {
        const auto m = mark();
        double c = 0;
        double v = 0;
        for (const auto [i, j] : pairs) c += m[i] * m[j] / 6;
        for (const double item : m) v += item * item / 4;
        return {c, m[0] * m[1] * m[2] * m[3], v};
    }

    std::array<double, 8> audit_pairs() const {
        const auto m = mark();
        std::array<double, 8> row{};
        for (std::size_t p = 0; p < pairs.size(); ++p) {
            const auto [i, j] = pairs[p];
            row[p] = m[i] * m[j];
        }
        row[6] = m[0] * m[1] * m[2] * m[3];
        for (const double item : m) row[7] += item * item / 4;
        return row;
    }

    std::array<double, 28> condition(bool predictors = false) {
        const auto m = mark();
        std::array<int, 4> gauge{};
        std::array<double, 4> mean{};
        std::array<double, 28> row{};
        for (int i = 0; i < 4; ++i) {
            gauge[i] = m[i] == 0 ? spin_[blocks_[i].front()] : (m[i] > 0 ? 1 : -1);
            row[i] = std::abs(m[i]);
            int sum = 0;
            for (const int leaf : blocks_[i]) sum += spin_[leaf];
            mean[i] = static_cast<double>(sum * gauge[i]) / blocks_[i].size();
            if (predictors) {
                row[20 + i] = row[i] * sign(sum * gauge[i]);
                for (const auto& face : faces_[i]) {
                    int face_sum = 0;
                    for (const int leaf : face) face_sum += spin_[leaf];
                    row[24 + i] += row[i] * sign(face_sum * gauge[i]) / 6;
                }
            }
        }
        // Global reversal makes signs 8..15 equivalent to their complements in 0..7.
        std::array<double, 8> log_weight{};
        for (const auto& groups : boundary_) {
            std::array<double, 4> log_z{};
            for (unsigned relative = 0; relative < log_z.size(); ++relative) {
                Field field{};
                for (int axis = 0; axis < 3; ++axis) {
                    const auto& group = groups[axis];
                    const int relative_sign = axis == 0 || ((relative >> (axis - 1)) & 1u) == 0 ? 1 : -1;
                    const int orientation = relative_sign * gauge[group.mark];
                    for (const auto [target, neighbor] : group.entries) field[target] += orientation * spin_[neighbor];
                }
                log_z[relative] = cube_.log_partition(field, periodic_);
            }
            for (unsigned sign = 0; sign < log_weight.size(); ++sign) {
                const unsigned n0 = (sign >> groups[0].mark) & 1u;
                const unsigned n1 = (sign >> groups[1].mark) & 1u;
                const unsigned n2 = (sign >> groups[2].mark) & 1u;
                log_weight[sign] += log_z[(n1 ^ n0) | ((n2 ^ n0) << 1)];
            }
        }
        const double largest = *std::max_element(log_weight.begin(), log_weight.end());
        std::array<double, 8> weight{};
        for (unsigned sign = 0; sign < weight.size(); ++sign) weight[sign] = std::exp(log_weight[sign] - largest);
        const double norm = std::accumulate(weight.begin(), weight.end(), 0.0);
        for (unsigned sign = 0; sign < weight.size(); ++sign) {
            int parity = 1;
            double even_mean = 0;
            for (int i = 0; i < 4; ++i) {
                const int s = bit_sign(sign, i);
                parity *= s;
                even_mean += s * mean[i] / 4;
            }
            const double probability = weight[sign] / norm;
            for (int p = 0; p < 6; ++p) {
                const auto [i, j] = pairs[p];
                const int product = bit_sign(sign, i) * bit_sign(sign, j);
                row[4 + p] += probability * product;
                if (predictors) row[14 + p] += log_weight[sign] * product / 8;
            }
            row[10] += probability * parity;
            row[12] += probability * even_mean * even_mean;
            row[13] += parity * log_weight[sign] / 8;
        }
        row[11] = row[4] * row[9] + row[5] * row[8] + row[6] * row[7] - row[10];
        return row;
    }

    void self_test() {
        if (side_ != 4) throw std::invalid_argument("direct sign audit uses L=4");
        for (int sweep_index = 0; sweep_index < 11; ++sweep_index) sweep();
        const auto m = mark();
        std::array<std::vector<int>, 4> odd_blocks;
        std::vector<int> odd_index(spin_.size(), -1);
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    const int octant = 4 * (x / width_) + 2 * (y / width_) + z / width_;
                    const auto found = std::find(odd.begin(), odd.end(), octant);
                    if (found == odd.end()) continue;
                    const int i = site(side_, x, y, z);
                    odd_index[i] = static_cast<int>(found - odd.begin());
                    odd_blocks[odd_index[i]].push_back(i);
                }
            }
        }
        std::array<std::vector<std::array<int, 2>>, 4> incident;
        for (int i = 0; i < static_cast<int>(spin_.size()); ++i) {
            for (const int j : neighbors_[i]) {
                if (j < 0) continue;
                if (odd_index[i] >= 0 && odd_index[j] >= 0 && odd_index[i] != odd_index[j]) {
                    throw std::runtime_error("two different odd octants share a periodic edge");
                }
                const int block = std::max(odd_index[i], odd_index[j]);
                if (block >= 0) incident[block].push_back({i, j});
            }
        }
        std::vector<int> state(spin_.size());
        std::array<double, 7> moments{};
        double partition = 0;
        for (unsigned sign = 0; sign < 16; ++sign) {
            for (int block = 0; block < 4; ++block) {
                const int orientation = bit_sign(sign, block) * (m[block] > 0 ? 1 : -1);
                for (const int i : blocks_[block]) state[i] = spin_[i] * orientation;
            }
            double weight = 1;
            for (int block = 0; block < 4; ++block) {
                double block_partition = 0;
                for (unsigned mask = 0; mask < 256; ++mask) {
                    for (int i = 0; i < 8; ++i) state[odd_blocks[block][i]] = bit_sign(mask, i);
                    int energy = 0;
                    for (const auto [i, j] : incident[block]) energy += state[i] * state[j];
                    block_partition += std::exp(beta * energy);
                }
                weight *= block_partition;
            }
            partition += weight;
            for (int p = 0; p < 6; ++p) {
                const auto [i, j] = pairs[p];
                moments[p] += weight * bit_sign(sign, i) * bit_sign(sign, j);
            }
            moments[6] += weight * (std::popcount(sign) % 2 == 0 ? 1 : -1);
        }
        const auto fast = condition();
        for (int i = 0; i < 7; ++i) {
            if (std::abs(fast[4 + i] - moments[i] / partition) > 1e-12) {
                throw std::runtime_error("optimized sign law differs from full periodic-edge enumeration");
            }
        }
    }

private:
    struct Entry { int site; double weight; };
    struct Attachment { int target; int neighbor; };
    struct Contact { int mark = -1; std::vector<Attachment> entries; };

    int side_;
    int width_;
    bool periodic_;
    std::mt19937_64 rng_;
    std::vector<int> spin_;
    std::vector<int> cluster_;
    std::vector<int> color_;
    std::vector<std::array<int, 3>> neighbors_;
    std::array<std::vector<int>, 4> blocks_;
    std::array<std::array<std::vector<int>, 6>, 4> faces_;
    std::array<std::vector<Entry>, 4> windows_;
    std::array<std::array<Contact, 3>, 4> boundary_;
    OpenCube cube_;
    const std::uint64_t cutoff_ = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);

    static int sign(int magnetization) { return (magnetization > 0) - (magnetization < 0); }

    int root(int i) {
        while (cluster_[i] >= 0) {
            if (cluster_[cluster_[i]] >= 0) cluster_[i] = cluster_[cluster_[i]];
            i = cluster_[i];
        }
        return i;
    }

    void join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return;
        if (cluster_[i] > cluster_[j]) std::swap(i, j);
        cluster_[i] += cluster_[j];
        cluster_[j] = i;
    }

    double axis_weight(int coordinate, int corner) const {
        const int center = side_ / 4 + width_ * corner;
        const int direct = std::abs(coordinate - center);
        const int distance = periodic_ ? std::min(direct, side_ - direct) : direct;
        if (6 * distance >= side_) return 0;
        const double fraction = 6.0 * distance / side_;
        return std::exp(1 - 1 / (1 - fraction * fraction));
    }

    std::array<double, 4> mark() const {
        std::array<double, 4> values{};
        for (int i = 0; i < 4; ++i) {
            for (const auto [index, weight] : windows_[i]) values[i] += weight * spin_[index];
        }
        return values;
    }
};

template<std::size_t N>
void write(std::ostream& out, const std::array<double, N>& row) {
    out.write(reinterpret_cast<const char*>(row.data()), N * sizeof(double));
}

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            OpenCube(2).self_test();
            OpenCube(4).self_test();
            for (const auto seed : {138973u, 632385u, 193548u}) Native(4, seed).self_test();
            for (const auto seed : {138973u, 632385u, 193548u}) Native(4, seed, false).self_test();
            return 0;
        }
        if (argc != 8 && argc != 9) {
            throw std::invalid_argument("expected side seed burn kept stride mode output [periodic|free]");
        }
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]);
        const int kept = std::stoi(argv[4]);
        const int stride = std::stoi(argv[5]);
        const std::string_view mode(argv[6]);
        const std::string_view boundary = argc == 9 ? argv[8] : "periodic";
        if ((side != 4 && side != 8) || burn < 0 || kept < 1 || stride < 1 ||
            (mode != "audit" && mode != "condition" && mode != "audit-pairs" && mode != "predict") ||
            (boundary != "periodic" && boundary != "free")) {
            throw std::invalid_argument("invalid run settings");
        }
        Native chain(side, seed, boundary == "periodic");
        std::ofstream out(argv[7], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (int j = 0; j < stride; ++j) chain.sweep();
            if (mode == "predict") {
                write(out, chain.condition(true));
            } else if (mode == "condition") {
                const auto row = chain.condition();
                out.write(reinterpret_cast<const char*>(row.data()), 14 * sizeof(double));
            } else if (mode == "audit-pairs") {
                write(out, chain.audit_pairs());
            } else {
                write(out, chain.audit());
            }
        }
        out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

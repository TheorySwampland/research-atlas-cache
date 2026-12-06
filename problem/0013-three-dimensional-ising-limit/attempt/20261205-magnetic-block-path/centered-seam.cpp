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

template<class T> void read_values(std::ifstream& input, T* data, std::size_t count) {
    if (!input.read(reinterpret_cast<char*>(data), sizeof(T) * count)) {
        throw std::runtime_error("short conditional-sampling table");
    }
}

struct Cumulative {
    std::vector<double> probabilities;
    int offset = 0;

    int sample(std::mt19937_64& rng) const {
        if (probabilities.size() == 1) return offset;
        const double uniform = static_cast<double>(rng() >> 11) * 0x1p-53;
        return offset + (std::upper_bound(probabilities.begin(), probabilities.end(), uniform)
                         - probabilities.begin());
    }
};

struct Group {
    std::vector<Cumulative> conditional;
};

struct Model {
    int side = 0;
    double beta = 0;
    int depth = 0;
    Cumulative root;
    std::vector<std::array<Group, 3>> child_splits;
    std::vector<double> fixed_child_correlations;

    explicit Model(std::ifstream& input) {
        std::uint32_t stored_side = 0;
        read_values(input, &stored_side, 1);
        read_values(input, &beta, 1);
        if (stored_side < 4 || !std::has_single_bit(stored_side)) throw std::runtime_error("invalid side");
        side = static_cast<int>(stored_side);
        depth = std::countr_zero(stored_side);
        root.probabilities.resize(side * side * side + 1);
        read_values(input, root.probabilities.data(), root.probabilities.size());
        child_splits.resize(depth + 1);
        for (int j = 2; j <= depth; ++j) {
            const int child_volume = 1 << (3 * (j - 1));
            for (int binary_depth = 0; binary_depth < 3; ++binary_depth) {
                const int half_volume = child_volume << binary_depth;
                auto& states = child_splits[j][binary_depth].conditional;
                states.resize(2 * half_volume + 1);
                for (int k = 0; k <= 2 * half_volume; ++k) {
                    auto& cdf = states[k];
                    cdf.offset = std::max(0, k - half_volume);
                    cdf.probabilities.resize(std::min(k, half_volume) - cdf.offset + 1);
                    read_values(input, cdf.probabilities.data(), cdf.probabilities.size());
                }
            }
        }
        const int top_child_volume = 1 << (3 * (depth - 1));
        fixed_child_correlations.resize((top_child_volume + 1) * depth);
        read_values(input, fixed_child_correlations.data(), fixed_child_correlations.size());
    }

    void partition(int j, int binary_depth, int count, int* children, std::mt19937_64& rng) const {
        const int left = child_splits[j][binary_depth].conditional[count].sample(rng);
        if (binary_depth == 0) {
            children[0] = left;
            children[1] = count - left;
        } else {
            partition(j, binary_depth - 1, left, children, rng);
            partition(j, binary_depth - 1, count - left, children + (1 << binary_depth), rng);
        }
    }
};

struct Edge { int even; int odd; };
struct WindowEntry { int site; double weight; };

class Sampler {
public:
    Sampler(const Model& model, std::uint64_t seed)
        : model(model), rng(seed), side(model.side), depth(model.depth), volume(side * side * side),
          octant_size(volume / 8), spins(volume), octant(volume), field(volume),
          groups(depth), group_octants(depth), group_for_site(depth) {
        constexpr std::array marked{0, 3, 5, 6};
        std::vector<bool> is_odd_boundary(volume, false);
        for (unsigned mask = 0; mask < 256; ++mask) masks[std::popcount(mask)].push_back(mask);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int index = site(x, y, z);
                    octant[index] = corner(x, y, z);
                    for (int w = 0; w < 4; ++w) {
                        const double weight = axis(x, marked[w] >> 2) * axis(y, (marked[w] >> 1) & 1)
                            * axis(z, marked[w] & 1);
                        if (weight == 0) continue;
                        if (octant[index] != marked[w]) throw std::runtime_error("window left its even octant");
                        windows[w].push_back({index, weight});
                    }
                    const std::array<std::array<int, 3>, 3> neighbors = {{{(x + 1) % side, y, z},
                        {x, (y + 1) % side, z}, {x, y, (z + 1) % side}}};
                    for (const auto& neighbor : neighbors) {
                        const auto [nx, ny, nz] = neighbor;
                        const int other_corner = corner(nx, ny, nz);
                        if (octant[index] == other_corner) continue;
                        const int other = site(nx, ny, nz);
                        const bool odd = (std::popcount(static_cast<unsigned>(octant[index])) % 2) != 0;
                        const bool other_odd = (std::popcount(static_cast<unsigned>(other_corner)) % 2) != 0;
                        if (odd == other_odd) throw std::runtime_error("edge did not cross parity");
                        edges.push_back(odd ? Edge{other, index} : Edge{index, other});
                        is_odd_boundary[odd ? index : other] = true;
                    }
                }
            }
        }
        if (edges.size() != static_cast<std::size_t>(6 * side * side)) throw std::runtime_error("wrong seam edge count");
        for (int i = 0; i < volume; ++i) {
            if (is_odd_boundary[i]) odd_boundary.push_back(i);
        }
        for (auto& window : windows) {
            double norm = 0;
            for (const auto& entry : window) norm += entry.weight;
            for (auto& entry : window) entry.weight /= norm;
        }

        for (int j = 1; j < depth; ++j) {
            const int n = side >> j;
            groups[j].resize(n * n * n);
            group_octants[j].resize(groups[j].size());
            group_for_site[j].resize(volume);
            for (int i = 0; i < volume; ++i) {
                const int x = i / (side * side), y = (i / side) % side, z = i % side;
                const int group = (((x >> j) * n + (y >> j)) * n + (z >> j));
                group_for_site[j][i] = group;
                group_octants[j][group] = octant[i];
            }
        }
    }

    std::array<double, 8> draw() {
        const int root_count = model.root.sample(rng);
        std::array<int, 8> top_count{};
        model.partition(depth, 2, root_count, top_count.data(), rng);
        std::array<double, 8> means{};
        for (int c = 0; c < 8; ++c) {
            means[c] = static_cast<double>(2 * top_count[c] - octant_size) / octant_size;
            descend(depth - 1, top_count[c], (c >> 2) * (side / 2), ((c >> 1) & 1) * (side / 2),
                    (c & 1) * (side / 2));
        }
        std::array<double, 4> mark{};
        double c = 0, f = 1;
        for (int i = 0; i < 4; ++i) {
            for (const auto& entry : windows[i]) mark[i] += entry.weight * spins[entry.site];
            for (int j = 0; j < i; ++j) c += mark[i] * mark[j] / 6;
            f *= mark[i];
        }
        for (const int i : odd_boundary) field[i] = 0;
        double centered = 0, ordinary = 0, ordinary_conditional = 0;
        for (const auto [even, odd] : edges) {
            const double h = model.beta * (spins[even] - means[octant[even]]);
            field[odd] += h;
            centered += h * (spins[odd] - means[octant[odd]]);
            ordinary += spins[even] * spins[odd];
            ordinary_conditional += spins[even] * means[octant[odd]];
        }
        for (auto& group : groups) std::fill(group.begin(), group.end(), 0);
        std::array<double, 8> old_square{};
        for (const int i : odd_boundary) {
            old_square[octant[i]] += field[i] * field[i];
            for (int j = 1; j < depth; ++j) groups[j][group_for_site[j][i]] += field[i];
        }
        double variance = 0;
        for (int o = 0; o < 8; ++o) variance += old_square[o] * (1 - means[o] * means[o]);
        for (int j = 1; j < depth; ++j) {
            std::array<double, 8> new_square{};
            for (std::size_t k = 0; k < groups[j].size(); ++k) {
                new_square[group_octants[j][k]] += groups[j][k] * groups[j][k];
            }
            for (int o = 0; o < 8; ++o) {
                const double correlation = model.fixed_child_correlations[top_count[o] * depth + j];
                variance += (new_square[o] - old_square[o]) * (correlation - means[o] * means[o]);
            }
            old_square = new_square;
        }
        if (variance < -1e-8) throw std::runtime_error("negative conditional score variance");
        const double root_mean = static_cast<double>(2 * root_count - volume) / volume;
        return {c, f, centered, model.beta * ordinary, std::max(0., variance),
                model.beta * ordinary_conditional, root_mean, root_mean * root_mean};
    }

private:
    const Model& model;
    std::mt19937_64 rng;
    int side, depth, volume, octant_size;
    std::vector<int> spins, octant;
    std::vector<double> field;
    std::vector<std::vector<double>> groups;
    std::vector<std::vector<int>> group_octants, group_for_site;
    std::vector<Edge> edges;
    std::vector<int> odd_boundary;
    std::array<std::vector<WindowEntry>, 4> windows;
    std::array<std::vector<unsigned>, 9> masks;

    int site(int x, int y, int z) const { return (x * side + y) * side + z; }

    int corner(int x, int y, int z) const { return 4*(x >= side/2) + 2*(y >= side/2) + (z >= side/2); }

    double axis(int coordinate, int offset) const {
        const int center = side/4 + offset * side/2;
        const int direct = std::abs(coordinate - center);
        const int distance = std::min(direct, side - direct);
        if (6 * distance >= side) return 0;
        const double p = 6. * distance / side;
        return std::exp(1 - 1 / (1 - p*p));
    }

    void descend(int j, int count, int x, int y, int z) {
        if (j == 1) {
            const auto& choices = masks[count];
            std::uniform_int_distribution<std::size_t> uniform(0, choices.size() - 1);
            const unsigned mask = choices[uniform(rng)];
            for (int c = 0; c < 8; ++c) {
                spins[site(x + (c >> 2), y + ((c >> 1) & 1), z + (c & 1))] = ((mask >> c) & 1) ? 1 : -1;
            }
            return;
        }
        std::array<int, 8> counts{};
        model.partition(j, 2, count, counts.data(), rng);
        const int width = 1 << (j - 1);
        for (int c = 0; c < 8; ++c) {
            descend(j - 1, counts[c], x + (c >> 2)*width, y + ((c >> 1) & 1)*width, z + (c & 1)*width);
        }
    }
};

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 5) throw std::runtime_error("expected table path, seed, draw count, output path");
        std::ifstream table(argv[1], std::ios::binary);
        const Model model(table);
        Sampler sampler(model, std::stoull(argv[2]));
        const int draws = std::stoi(argv[3]);
        std::ofstream output(argv[4], std::ios::binary);
        for (int i = 0; i < draws; ++i) {
            const auto row = sampler.draw();
            output.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write sample rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

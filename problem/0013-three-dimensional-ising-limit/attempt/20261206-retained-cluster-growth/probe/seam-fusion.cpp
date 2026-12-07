#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {

constexpr int seeds = 64;
constexpr int ports = 8;
constexpr std::size_t edge_count = seeds * (seeds - 1) / 2;
using Matrix = std::array<std::array<double, seeds>, seeds>;
using Weights = std::array<double, seeds>;

struct Request {
    Weights weight;
    std::array<double, edge_count> coupling;
    std::array<double, ports> old_anchors;
};

static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
static_assert(sizeof(Request) == (seeds + edge_count + ports) * sizeof(double));

void closure(Matrix& relation) {
    for (int via = 0; via < seeds; ++via) {
        for (int a = 0; a < seeds; ++a) {
            if (relation[a][via] == 0) continue;
            for (int b = 0; b < seeds; ++b)
                relation[a][b] = std::max(relation[a][b], relation[a][via] * relation[via][b]);
        }
    }
}

std::array<double, 2> responses(const Matrix& relation, const Request& input) {
    std::array<double, 2> result{};
    Weights score{};
    for (int a = 0; a < seeds; ++a) {
        score[a] = std::inner_product(relation[a].begin(), relation[a].end(), input.weight.begin(), 0.0);
        result[0] = std::max(result[0], score[a]);
    }
    for (const auto anchor : input.old_anchors) result[1] = std::max(result[1], score[static_cast<int>(anchor)]);
    return result;
}

using Bits = std::uint64_t;

int min_fill_width(const Matrix& coupling) {
    std::array<Bits, seeds> adjacent{};
    for (int a = 0; a < seeds; ++a)
        for (int b = 0; b < seeds; ++b)
            if (coupling[a][b] > 0) adjacent[a] |= Bits{1} << b;
    Bits remaining = ~Bits{0};
    int width = 0;
    while (remaining) {
        int best_fill = seeds * seeds, best_degree = seeds, best = -1;
        for (Bits mask = remaining; mask; mask &= mask - 1) {
            const int a = std::countr_zero(mask);
            const Bits neighbors = adjacent[a] & remaining;
            const int degree = std::popcount(neighbors);
            int fill = 0;
            for (Bits next = neighbors; next; next &= next - 1) {
                const int b = std::countr_zero(next);
                fill += std::popcount(neighbors & ~adjacent[b]) - 1;
            }
            if (fill < best_fill || (fill == best_fill && degree < best_degree)) {
                best_fill = fill;
                best_degree = degree;
                best = a;
            }
        }
        width = std::max(width, best_degree);
        const Bits neighbors = adjacent[best] & remaining;
        remaining &= ~(Bits{1} << best);
        for (Bits mask = neighbors; mask; mask &= mask - 1) {
            const int a = std::countr_zero(mask);
            adjacent[a] |= neighbors & ~(Bits{1} << a);
        }
    }
    return width;
}

using Local = std::array<int, 2 * ports>;

void exact_block(Matrix& lower, const Matrix& coupling, const Local& id, int count) {
    using Link = std::pair<int, double>;
    std::array<std::vector<Link>, 2 * ports> neighbors;
    std::array<double, 2 * ports> field{};
    std::array<int, 2 * ports> signs;
    signs.fill(1);
    for (int a = 0; a < count; ++a) {
        for (int b = a + 1; b < count; ++b) {
            const double strength = coupling[id[a]][id[b]];
            if (strength == 0) continue;
            neighbors[a].emplace_back(b, strength);
            neighbors[b].emplace_back(a, strength);
            field[a] += strength;
            field[b] += strength;
        }
    }
    const unsigned states = 1u << (count - 1);
    std::vector<double> coefficients(states);
    coefficients[0] = 1;
    double energy = 0;
    // Pin the first spin using global spin-flip symmetry, then visit states in Gray order.
    for (unsigned i = 1; i < states; ++i) {
        const int flip = 1 + std::countr_zero(i);
        const int difference = -2 * signs[flip];
        energy += difference * field[flip];
        signs[flip] = -signs[flip];
        for (const auto& [b, strength] : neighbors[flip]) field[b] += difference * strength;
        coefficients[i ^ (i >> 1)] = std::exp(std::min(energy, 0.0));
    }
    // The Walsh coefficients for one or two bits give all pair correlations.
    for (unsigned step = 1; step < states; step *= 2) {
        for (unsigned block = 0; block < states; block += 2 * step) {
            for (unsigned i = block; i < block + step; ++i) {
                const double a = coefficients[i], b = coefficients[i + step];
                coefficients[i] = a + b;
                coefficients[i + step] = a - b;
            }
        }
    }
    for (int a = 0; a < count; ++a) {
        for (int b = a + 1; b < count; ++b) {
            const unsigned mask = (a == 0 ? 0u : 1u << (a - 1)) | (1u << (b - 1));
            const double correlation = std::clamp(coefficients[mask] / coefficients[0], 0.0, 1.0);
            lower[id[a]][id[b]] = lower[id[b]][id[a]] = std::max(lower[id[a]][id[b]], correlation);
        }
    }
}

struct BlockPair {
    int first, second;
    double strength;
};

std::array<double, 7> measure(const Request& input, int pair_limit) {
    Matrix coupling{}, elementary{};
    std::size_t index = 0;
    for (int a = 0; a < seeds; ++a) {
        elementary[a][a] = 1;
        for (int b = a + 1; b < seeds; ++b) {
            coupling[a][b] = coupling[b][a] = input.coupling[index++];
            elementary[a][b] = elementary[b][a] = std::tanh(coupling[a][b]);
        }
    }
    auto path = elementary;
    closure(path);
    const auto a = responses(path, input);

    std::vector<BlockPair> pairs;
    for (int first = 0; first < ports; ++first) {
        Local block{};
        std::iota(block.begin(), block.begin() + ports, first * ports);
        exact_block(path, coupling, block, ports);
        for (int second = first + 1; second < ports; ++second) {
            double strength = 0;
            int links = 0;
            for (int x = first * ports; x < (first + 1) * ports; ++x) {
                for (int y = second * ports; y < (second + 1) * ports; ++y) {
                    strength += elementary[x][y];
                    links += coupling[x][y] > 0;
                }
            }
            if (links > 1) pairs.push_back({first, second, strength});
        }
    }
    closure(path);
    const auto local = responses(path, input);
    std::stable_sort(pairs.begin(), pairs.end(),
                     [](const auto& a, const auto& b) { return a.strength > b.strength; });
    for (int i = 0; i < std::min(pair_limit, static_cast<int>(pairs.size())); ++i) {
        const auto& pair = pairs[i];
        Local block{};
        std::iota(block.begin(), block.begin() + ports, pair.first * ports);
        std::iota(block.begin() + ports, block.end(), pair.second * ports);
        exact_block(path, coupling, block, 2 * ports);
    }
    closure(path);
    const auto b = responses(path, input);
    return {a[0], a[1], local[0], local[1], b[0], b[1], static_cast<double>(min_fill_width(coupling))};
}

void check() {
    Matrix coupling{}, lower{};
    Local id{0, 1, 2};
    coupling[0][1] = coupling[1][0] = .23;
    coupling[0][2] = coupling[2][0] = .41;
    coupling[1][2] = coupling[2][1] = .87;
    exact_block(lower, coupling, id, 3);
    const double t01 = std::tanh(.23), t02 = std::tanh(.41), t12 = std::tanh(.87);
    if (std::abs(lower[0][1] - (t01 + t02 * t12) / (1 + t01 * t02 * t12)) > 1e-13)
        throw std::runtime_error("exact Ising triangle check failed");
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 2) throw std::invalid_argument("expected maximum number of exact two-parent subgraphs");
        const int pairs = std::stoi(argv[1]);
        if (pairs < 0 || pairs > 28) throw std::invalid_argument("invalid pair limit");
        check();
        std::ios::sync_with_stdio(false);
        Request request;
        while (std::cin.read(reinterpret_cast<char*>(&request), sizeof(request))) {
            const auto result = measure(request, pairs);
            std::cout.write(reinterpret_cast<const char*>(result.data()), sizeof(result));
            std::cout.flush();
        }
        if (std::cin.gcount() != 0 || !std::cin.eof()) throw std::runtime_error("truncated seam-fusion input");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

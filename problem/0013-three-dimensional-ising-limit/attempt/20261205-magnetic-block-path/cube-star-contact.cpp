#include <boost/multiprecision/cpp_int.hpp>

#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <utility>
#include <vector>

namespace {

using Integer = boost::multiprecision::cpp_int;
using Slice = std::vector<Integer>;
constexpr unsigned bits = 16;
constexpr unsigned states = 1 << bits;

void transfer(Slice& value, unsigned dimensions) {
    for (unsigned bit = 0; bit < dimensions; ++bit) {
        const unsigned stride = 1 << bit;
        for (unsigned start = 0; start < value.size(); start += 2*stride) {
            for (unsigned left = start; left < start+stride; ++left) {
                const unsigned right = left + stride;
                const Integer next_left = 3*value[left] + 2*value[right];
                value[right] = 2*value[left] + 3*value[right];
                value[left] = next_left;
            }
        }
    }
}

void verify_transfer() {
    Slice original{1, 2, 3, 4, 5, 6, 7, 8};
    auto actual = original;
    transfer(actual, 3);
    for (unsigned right = 0; right < actual.size(); ++right) {
        Integer expected = 0;
        for (unsigned left = 0; left < actual.size(); ++left) {
            Integer multiplier = 1;
            for (unsigned bit = 0; bit < 3; ++bit) multiplier *= ((left^right) & (1 << bit)) ? 2 : 3;
            expected += original[left]*multiplier;
        }
        if (expected != actual[right]) throw std::runtime_error("tensor-bit transfer failed dense check");
    }
}

template<std::size_t N> std::array<Integer, N> powers(unsigned base) {
    std::array<Integer, N> result{};
    result[0]=1;
    for (unsigned k = 1; k < N; ++k) result[k] = result[k-1]*base;
    return result;
}

unsigned marker_code(unsigned spin, unsigned first, unsigned second) {
    return ((spin >> first) & 1) | (((spin >> second) & 1) << 1);
}

unsigned eta_mask(unsigned eta) {
    unsigned mask = 0;
    for (unsigned y = 0; y < 4; ++y) {
        for (unsigned z = 0; z < 4; ++z) {
            const unsigned cell = (y/2)*2 + z/2;
            if ((eta >> cell) & 1) mask |= 1 << (4*y+z);
        }
    }
    return mask;
}

Slice root_plane(unsigned align_h, unsigned oppose_h) {
    unsigned horizontal = 0, vertical = 0;
    for (unsigned y = 0; y < 4; ++y) {
        for (unsigned z = 0; z < 4; ++z) {
            if (z < 3) horizontal |= 1 << (4*y+z);
            if (y < 3) vertical |= 1 << (4*y+z);
        }
    }
    const auto native_a = powers<25>(3);
    const auto native_b = powers<25>(2);
    const auto root_a = powers<17>(align_h);
    const auto root_b = powers<17>(oppose_h);
    std::array<Integer, 25> native{};
    std::array<Integer, 17> field{};
    for (unsigned i = 0; i < native.size(); ++i) native[i] = native_a[24-i]*native_b[i];
    for (unsigned i = 0; i < field.size(); ++i) field[i] = root_a[i]*root_b[16-i];
    Slice plane(states);
    for (unsigned m = 0; m < states; ++m) {
        const unsigned diff = std::popcount((m ^ (m >> 1)) & horizontal)
            + std::popcount((m ^ (m >> 4)) & vertical);
        plane[m] = native[diff]*field[std::popcount(m)];
    }
    return plane;
}

struct Slabs {
    Slice free = Slice(states);
    std::array<Slice, 3> pin;
};

Slabs slabs(unsigned j_a, unsigned j_b, unsigned h_a, unsigned h_b, bool clamped) {
    const auto root = root_plane(h_a, h_b);
    const auto star_a = powers<17>(j_a);
    const auto star_b = powers<17>(j_b);
    std::array<Integer, 17> star{};
    for (unsigned k = 0; k < star.size(); ++k) star[k] = star_a[16-k]*star_b[k];
    Slabs result;
    if (clamped) {
        for (auto& array : result.pin) array.resize(states);
    }
    // Two planes in a slab share four independent auxiliary signs.
    const unsigned eta_count = j_a == j_b ? 1 : 16;
    for (unsigned eta = 0; eta < eta_count; ++eta) {
        Slice plane(states);
        const unsigned mask = eta_mask(eta);
        for (unsigned m = 0; m < states; ++m) plane[m] = root[m]*star[std::popcount(m ^ mask)];
        Slice unpinned = plane;
        transfer(unpinned, bits);
        for (unsigned m = 0; m < states; ++m) result.free[m] += unpinned[m]*plane[m];
        if (!clamped) continue;

        // x=3 has the last two windows at (y,z)=(1,3) and (3,1).
        // The fourth slice sector follows by exact subtraction from the free slab.
        for (unsigned label = 0; label < 3; ++label) {
            Slice marked(states);
            for (unsigned m = 0; m < states; ++m) {
                if (marker_code(m, 7, 13) == label) marked[m] = plane[m];
            }
            transfer(marked, bits);
            for (unsigned m = 0; m < states; ++m) result.pin[label][m] += marked[m]*plane[m];
        }
    }
    if (eta_count == 1) {
        for (auto& value : result.free) value *= 16;
        for (auto& array : result.pin) {
            for (auto& value : array) value *= 16;
        }
    }
    return result;
}

Integer total_weight(const Slice& free_slab) {
    auto through = free_slab;
    transfer(through, bits);
    Integer total = 0;
    for (unsigned m = 0; m < states; ++m) total += through[m]*free_slab[m];
    return total;
}

std::array<Integer, 16> clamped_weights(Slabs& value, const Integer& total) {
    std::array<Integer, 16> table{};
    Slice unmarked_transfer = value.free;
    transfer(unmarked_transfer, bits);
    for (unsigned label = 0; label < 4; ++label) {
        Slice joined;
        if (label < 3) {
            joined = std::move(value.pin[label]);
            transfer(joined, bits);
        } else {
            joined = std::move(unmarked_transfer);
        }
        for (unsigned m = 0; m < states; ++m) {
            // The first pair is in x=1 at (y,z)=(1,1), (3,3).
            const unsigned first_two = marker_code(m, 5, 15);
            table[first_two | (label << 2)] += value.free[m]*joined[m];
        }
        if (label == 3) {
            for (unsigned pair = 0; pair < 4; ++pair) {
                for (unsigned prior = 0; prior < 3; ++prior) table[pair | 12] -= table[pair | (prior << 2)];
            }
        }
    }
    Integer sum = 0;
    for (const auto& item : table) {
        if (item <= 0) throw std::runtime_error("nonpositive sign-clamped partition weight");
        sum += item;
    }
    if (sum != total) throw std::runtime_error("clamped sectors fail unpinned partition check");
    return table;
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 6) throw std::invalid_argument("expected j numerator, j denominator, h numerator, h denominator, total|clamped");
        const unsigned j_a = std::stoul(argv[1]), j_b = std::stoul(argv[2]);
        const unsigned h_a = std::stoul(argv[3]), h_b = std::stoul(argv[4]);
        const std::string_view mode(argv[5]);
        if (!(j_a >= j_b && j_b > 0 && h_a >= h_b && h_b > 0) || (mode != "total" && mode != "clamped")) {
            throw std::invalid_argument("positive ferromagnetic bond ratios and valid output mode required");
        }
        verify_transfer();
        auto value = slabs(j_a, j_b, h_a, h_b, mode == "clamped");
        const auto total = total_weight(value.free);
        std::cout << total << '\n';
        if (mode == "clamped") {
            for (const auto& weight : clamped_weights(value, total)) std::cout << weight << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

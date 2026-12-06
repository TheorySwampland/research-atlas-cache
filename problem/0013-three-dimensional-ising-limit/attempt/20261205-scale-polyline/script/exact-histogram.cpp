#include <array>
#include <atomic>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string_view>
#include <thread>
#include <vector>

namespace {

constexpr int side = 4;
constexpr int site_count = side * side * side;
constexpr int odd_count = site_count / 2;
constexpr int retained_count = 8;
constexpr int free_even_count = odd_count - retained_count;
constexpr int count_base = 64;
constexpr int key_space = count_base * count_base * count_base;
// The odd local field is 2*plus_neighbors - 6. Each field contributes
// one digit to the packed counts for magnitudes 2, 4 or 6.
constexpr std::array field_key{count_base * count_base, count_base, 1, 0,
                               1, count_base, count_base * count_base};

using Neighbors = std::array<int, 6>;
using Histogram = std::vector<std::uint32_t>;

int site(int x, int y, int z) {
    return (x * side + y) * side + z;
}

struct Lattice {
    std::array<Neighbors, retained_count> retained_neighbors{};
    std::array<Neighbors, free_even_count> free_even_neighbors{};

    Lattice() {
        std::array<int, site_count> odd_index{};
        odd_index.fill(-1);
        int next_odd = 0;
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    if ((x + y + z) % 2 == 1) {
                        odd_index[site(x, y, z)] = next_odd++;
                    }
                }
            }
        }
        int next_free_even = 0;
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    if ((x + y + z) % 2 == 1) {
                        continue;
                    }
                    const int xp = (x + 1) % side;
                    const int xm = (x + side - 1) % side;
                    const int yp = (y + 1) % side;
                    const int ym = (y + side - 1) % side;
                    const int zp = (z + 1) % side;
                    const int zm = (z + side - 1) % side;
                    const Neighbors neighbors{
                        odd_index[site(xp, y, z)], odd_index[site(xm, y, z)],
                        odd_index[site(x, yp, z)], odd_index[site(x, ym, z)],
                        odd_index[site(x, y, zp)], odd_index[site(x, y, zm)],
                    };
                    if ((x | y | z) % 2 == 0) {
                        const int index = ((x / 2) * 2 + y / 2) * 2 + z / 2;
                        retained_neighbors[index] = neighbors;
                    } else {
                        free_even_neighbors[next_free_even++] = neighbors;
                    }
                }
            }
        }
        if (next_odd != odd_count || next_free_even != free_even_count) {
            throw std::logic_error("Incorrect even and odd lattice sizes");
        }
    }

    Histogram enumerate(unsigned retained_mask) const {
        // Begin with every unretained even spin negative.
        std::array<int, odd_count> plus_neighbors{};
        for (int fixed = 0; fixed < retained_count; ++fixed) {
            if ((retained_mask >> fixed) & 1U) {
                for (int odd : retained_neighbors[fixed]) {
                    ++plus_neighbors[odd];
                }
            }
        }
        int key = 0;
        for (int count : plus_neighbors) {
            key += field_key[count];
        }

        Histogram histogram(key_space);
        unsigned gray = 0;
        ++histogram[key];
        for (unsigned step = 1; step < (1U << free_even_count); ++step) {
            // Gray(step) differs from Gray(step - 1) at ctz(step) alone.
            const int bit = __builtin_ctz(step);
            const unsigned flip = 1U << bit;
            gray ^= flip;
            const int delta = (gray & flip) ? 1 : -1;
            for (int odd : free_even_neighbors[bit]) {
                const int before = plus_neighbors[odd];
                const int after = before + delta;
                plus_neighbors[odd] = after;
                key += field_key[after] - field_key[before];
            }
            ++histogram[key];
        }
        return histogram;
    }
};

unsigned read_unsigned(char const* argument) {
    const std::string_view token(argument);
    unsigned value = 0;
    const auto result = std::from_chars(token.data(), token.data() + token.size(), value);
    if (result.ec != std::errc{} || result.ptr != token.data() + token.size()) {
        throw std::invalid_argument("Expected an unsigned integer");
    }
    return value;
}

} // namespace

int main(int argc, char** argv) {
    if (argc < 3) {
        std::cerr << "Usage: exact-histogram worker-count representative-mask...\n";
        return 2;
    }
    try {
        const unsigned worker_count = read_unsigned(argv[1]);
        if (worker_count == 0 || worker_count > 3) {
            throw std::invalid_argument("Use between one and three workers");
        }
        std::vector<unsigned> masks;
        for (int arg = 2; arg < argc; ++arg) {
            const unsigned mask = read_unsigned(argv[arg]);
            if (mask >= 1U << retained_count) {
                throw std::invalid_argument("Retained mask must be less than 256");
            }
            masks.push_back(mask);
        }

        const Lattice lattice;
        std::vector<Histogram> histograms(masks.size());
        std::atomic<std::size_t> next{0};
        std::vector<std::thread> workers;
        for (unsigned worker = 0; worker < worker_count; ++worker) {
            workers.emplace_back([&] {
                for (std::size_t index = next++; index < masks.size(); index = next++) {
                    histograms[index] = lattice.enumerate(masks[index]);
                }
            });
        }
        for (auto& worker : workers) {
            worker.join();
        }

        for (std::size_t index = 0; index < masks.size(); ++index) {
            const auto& histogram = histograms[index];
            for (int key = 0; key < key_space; ++key) {
                if (histogram[key] == 0) {
                    continue;
                }
                const int n2 = key % count_base;
                const int n4 = key / count_base % count_base;
                const int n6 = key / count_base / count_base;
                std::cout << masks[index] << '\t' << n2 << '\t' << n4 << '\t'
                          << n6 << '\t' << histogram[key] << '\n';
            }
        }
    } catch (const std::exception& ex) {
        std::cerr << ex.what() << '\n';
        return 2;
    }
}

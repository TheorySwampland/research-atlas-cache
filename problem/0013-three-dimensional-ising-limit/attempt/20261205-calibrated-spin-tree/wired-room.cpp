// Build with clang++ -std=c++17 -O3 -DNDEBUG wired-room.cpp -o /tmp/ising-wired-room.
#include "room-geometry.hpp"

#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;

class Random {
public:
    explicit Random(std::uint64_t seed) : a(splitmix64(seed)), b(splitmix64(seed)) {}

    double unit() { return (next() >> 11) * 0x1p-53; }
    unsigned char bit() { return next() >> 63; }

private:
    std::uint64_t a;
    std::uint64_t b;

    static std::uint64_t splitmix64(std::uint64_t& seed) {
        auto x = (seed += 0x9e3779b97f4a7c15ULL);
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        return x ^ (x >> 31);
    }

    static std::uint64_t rotl(std::uint64_t x, int bits) {
        return (x << bits) | (x >> (64 - bits));
    }

    // xoroshiro128++
    std::uint64_t next() {
        const auto sum = rotl(a + b, 17) + a;
        b ^= a;
        a = rotl(a, 49) ^ b ^ (b << 21);
        b = rotl(b, 28);
        return sum;
    }
};

class Clusters {
public:
    explicit Clusters(int size) : parent(size) {}

    void clear() { std::fill(parent.begin(), parent.end(), -1); }
    bool is_root(int site) const { return parent[site] < 0; }

    int root(int site) {
        while (!is_root(site)) {
            const int next = parent[site];
            if (!is_root(next)) parent[site] = parent[next];
            site = next;
        }
        return site;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }

private:
    std::vector<int> parent;
};

struct SiteWeight {
    int site;
    double weight;
};

struct Bond {
    int a;
    int b;
};

struct Contact {
    int site;
    double occupation;
};

struct Room {
    const int width;
    const int volume;
    std::vector<Bond> bulk;
    std::vector<Contact> contact;
    std::vector<SiteWeight> window;

    Room(int side, const std::array<double, 3>& scale)
        : width(3 * side - 2), volume(width * width * width) {
        const int length = 6 * side;
        const auto global = [length](int x, int y, int z) { return (x * length + y) * length + z; };
        constexpr std::array<std::array<int, 3>, 6> steps{{
            {1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {-1, 0, 0}, {0, -1, 0}, {0, 0, -1},
        }};
        bulk.reserve(3 * (width - 1) * width * width);
        contact.reserve(6 * width * width);
        for (int x = 1; x <= width; ++x) {
            for (int y = 1; y <= width; ++y) {
                for (int z = 1; z <= width; ++z) {
                    const int a = site(x, y, z);
                    if (x < width) bulk.push_back({a, site(x + 1, y, z)});
                    if (y < width) bulk.push_back({a, site(x, y + 1, z)});
                    if (z < width) bulk.push_back({a, site(x, y, z + 1)});
                    if (x > 1 && x < width && y > 1 && y < width && z > 1 && z < width) continue;
                    double field = 0;
                    for (const auto& [dx, dy, dz] : steps) {
                        const int bx = x + dx, by = y + dy, bz = z + dz;
                        if (bx > 0 && bx <= width && by > 0 && by <= width && bz > 0 && bz <= width) continue;
                        const int group = room_contact_group(length, global(x, y, z), global(bx, by, bz));
                        if (group < 0 || group >= int(scale.size())) {
                            throw std::runtime_error("an edge from the chamber to the separator has no contact group");
                        }
                        field += scale[group];
                    }
                    // Parallel edges into a single ghost act as their union.
                    if (field > 0) contact.push_back({a, -std::expm1(-2 * beta * field)});
                }
            }
        }

        // Match the first window of the first tetrahedron in four-window-mc.cpp.
        const int origin = (length - side - 3 * side / 2) / 2;
        std::vector<double> axis(side);
        for (int i = 0; i < side; ++i) {
            const double t = double(2 * i + 1 - side) / side;
            axis[i] = std::exp((1 - 1 / (1 - t * t)) / 4);
        }
        const double normalizer = std::accumulate(axis.begin(), axis.end(), 0.0);
        for (double& weight : axis) weight /= normalizer;
        window.reserve(side * side * side);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    window.push_back({site(origin + x, origin + y, origin + z), axis[x] * axis[y] * axis[z]});
                }
            }
        }
    }

private:
    int site(int x, int y, int z) const { return ((x - 1) * width + (y - 1)) * width + (z - 1); }
};

struct Moment {
    double m = 0;
    double v = 0;
    double m_spin = 0;
};

class Chain {
public:
    Chain(const Room& room, std::uint64_t seed)
        : room(room), ghost(room.volume), clusters(room.volume + 1), rng(seed),
          spin(room.volume), color(room.volume + 1), mass(room.volume + 1) {
        for (auto& value : spin) value = rng.bit();
        touched.reserve(room.window.size());
    }

    void sweep() {
        clusters.clear();
        for (const auto [a, b] : room.bulk) {
            if (spin[a] == spin[b] && rng.unit() < bulk_occupation) clusters.join(a, b);
        }
        for (const auto [a, occupation] : room.contact) {
            if (spin[a] && rng.unit() < occupation) clusters.join(a, ghost);
        }
        ghost_root = clusters.root(ghost);
        for (int a = 0; a < room.volume; ++a) {
            if (clusters.is_root(a)) color[a] = rng.bit();
        }
        color[ghost_root] = 1;
        for (int a = 0; a < room.volume; ++a) spin[a] = color[clusters.root(a)];
    }

    Moment measure() {
        double spin_mean = 0;
        for (const auto [a, weight] : room.window) {
            const int root = clusters.root(a);
            if (mass[root] == 0) touched.push_back(root);
            mass[root] += weight;
            spin_mean += weight * (2 * spin[a] - 1);
        }
        // Conditional on the FK configuration, only the ghost has nonzero mean.
        const double m = mass[ghost_root];
        double v = 0;
        for (const int root : touched) {
            v += mass[root] * mass[root];
            mass[root] = 0;
        }
        touched.clear();
        return {m, v, spin_mean};
    }

private:
    const Room& room;
    const int ghost;
    const double bulk_occupation = -std::expm1(-2 * beta);
    Clusters clusters;
    Random rng;
    std::vector<unsigned char> spin;
    std::vector<unsigned char> color;
    std::vector<double> mass;
    std::vector<int> touched;
    int ghost_root = 0;
};

template<class Integer>
Integer parse_integer(std::string_view argument) {
    Integer value = 0;
    const auto end = argument.data() + argument.size();
    const auto result = std::from_chars(argument.data(), end, value);
    if (result.ec != std::errc{} || result.ptr != end) throw std::runtime_error("invalid integer argument");
    return value;
}

double parse_scale(std::string_view argument) {
    std::size_t consumed = 0;
    const double scale = std::stod(std::string(argument), &consumed);
    if (consumed != argument.size() || !(scale >= 0) || !std::isfinite(scale)) {
        throw std::runtime_error("contact scales must be finite and nonnegative");
    }
    return scale;
}

void run(int side, const std::array<double, 3>& scale, int burn, int samples, std::uint64_t seed, int block) {
    const Room room(side, scale);
    Chain chain(room, seed);
    for (int i = 0; i < burn; ++i) chain.sweep();

    std::cout << std::setprecision(16)
              << "R,t0,t1,t2,burn,seed,first_sample,samples,m,v,m_spin\n";
    for (int first = 0; first < samples;) {
        const int count = std::min(block, samples - first);
        Moment sum;
        for (int i = 0; i < count; ++i) {
            chain.sweep();
            const auto sample = chain.measure();
            sum.m += sample.m;
            sum.v += sample.v;
            sum.m_spin += sample.m_spin;
        }
        std::cout << side << ',' << scale[0] << ',' << scale[1] << ',' << scale[2] << ','
                  << burn << ',' << seed << ',' << first << ',' << count << ','
                  << sum.m / count << ',' << sum.v / count << ',' << sum.m_spin / count << std::endl;
        first += count;
    }
}

} // namespace

int main(int argc, char* argv[]) {
    try {
        if (argc != 8 && argc != 9) throw std::runtime_error("usage: wired-room R t0 t1 t2 burn samples seed [block]");
        const int side = parse_integer<int>(argv[1]);
        const std::array<double, 3> scale{parse_scale(argv[2]), parse_scale(argv[3]), parse_scale(argv[4])};
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        const int block = argc == 9 ? parse_integer<int>(argv[8]) : std::max(1, samples / 2);
        const std::int64_t length = 6 * std::int64_t(side);
        if (side < 4 || side % 4 != 0 || length > std::numeric_limits<int>::max() / length / length) {
            throw std::runtime_error("R must be divisible by four and the global lattice must fit int indices");
        }
        if (burn < 0 || samples < 1 || block < 1) {
            throw std::runtime_error("expected burn >= 0, samples > 0, and block > 0");
        }
        run(side, scale, burn, samples, seed, block);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

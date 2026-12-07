// Build: c++ -O3 -std=c++17 free_column.cpp -o free_column
// Usage: ./free_column width chain warmup_sweeps batches sweeps_per_batch
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

class Generator {
    uint64_t state[4];

    static uint64_t rotate(uint64_t value, int bits) {
        return (value << bits) | (value >> (64 - bits));
    }

public:
    // xoshiro256** with a SplitMix64 seed expansion.
    explicit Generator(uint64_t seed) {
        for (auto &word : state) {
            uint64_t z = (seed += 0x9e3779b97f4a7c15ULL);
            z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
            z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
            word = z ^ (z >> 31);
        }
    }

    uint64_t operator()() {
        const uint64_t value = rotate(state[1] * 5, 7) * 9;
        const uint64_t shift = state[1] << 17;
        state[2] ^= state[0];
        state[3] ^= state[1];
        state[1] ^= state[2];
        state[0] ^= state[3];
        state[2] ^= shift;
        state[3] = rotate(state[3], 45);
        return value;
    }
};

struct Components {
    std::vector<int> parent;

    explicit Components(int volume) : parent(volume) {}

    int root(int site) {
        while (parent[site] >= 0) {
            const int next = parent[site];
            if (parent[next] >= 0) parent[site] = parent[next];
            site = next;
        }
        return site;
    }

    void merge(int first, int second) {
        int a = root(first);
        int b = root(second);
        if (a == b) return;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }
};

int main(int argc, char **argv) {
    if (argc != 6) return 1;
    const int width = std::atoi(argv[1]);
    const int chain = std::atoi(argv[2]);
    const int warmup = std::atoi(argv[3]);
    const int batches = std::atoi(argv[4]);
    const int per_batch = std::atoi(argv[5]);
    if (width < 4 || width > 128 || width % 4 || warmup < 0 || batches < 1 || per_batch < 1)
        return 1;

    const int plane = width * width, height = 4 * width + 1;
    const int volume = height * plane;
    const int radius = width / 8, side = 2 * radius + 1, offset = (width - side) / 2;
    const auto seed = uint64_t(1498562341) + uint64_t(width) * 1000003 + uint64_t(chain) * 972663749;
    Generator random(seed);
    constexpr long double beta = 0.221654626L;
    const auto threshold = static_cast<uint64_t>(-std::expm1(-2 * beta) * std::ldexp(1.L, 64));

    std::vector<uint8_t> spin(volume);
    std::vector<unsigned> count_a(volume), count_b(volume);
    std::vector<int> window_a, window_b, touched;
    Components clusters(volume);
    // Layer index 0 is the physical height -width.
    for (int dz = -radius; dz <= radius; ++dz) {
        for (int y = offset; y < offset + side; ++y) {
            for (int x = offset; x < offset + side; ++x) {
                window_a.push_back((width - width / 4 + dz) * plane + y * width + x);
                window_b.push_back((2 * width + dz) * plane + y * width + x);
            }
        }
    }
    for (auto &sign : spin) sign = chain % 2 ? (random() >> 63) : 1;

    long long sum_ab = 0, sum_aa = 0, sum_bb = 0, hit = 0;
    std::puts("width\tchain\tseed\tbatch\tsweeps\tsum_ab\tsum_aa\tsum_bb\thit");
    for (int step = -warmup; step < batches * per_batch; ++step) {
        std::fill(clusters.parent.begin(), clusters.parent.end(), -1);
        int i = 0;
        for (int z = 0; z < height; ++z) {
            for (int y = 0; y < width; ++y) {
                for (int x = 0; x < width; ++x, ++i) {
                    if (x && spin[i] == spin[i - 1] && random() < threshold) clusters.merge(i, i - 1);
                    if (y && spin[i] == spin[i - width] && random() < threshold) clusters.merge(i, i - width);
                    if (z && spin[i] == spin[i - plane] && random() < threshold) clusters.merge(i, i - plane);
                }
            }
        }
        if (step >= 0) {
            long long overlap = 0;
            for (int a : window_a) {
                const int r = clusters.root(a);
                if (!count_a[r] && !count_b[r]) touched.push_back(r);
                sum_aa += 2 * count_a[r] + 1;
                ++count_a[r];
            }
            for (int b : window_b) {
                const int r = clusters.root(b);
                if (!count_a[r] && !count_b[r]) touched.push_back(r);
                overlap += count_a[r];
                sum_bb += 2 * count_b[r] + 1;
                ++count_b[r];
            }
            sum_ab += overlap;
            hit += overlap > 0;
            for (int r : touched) count_a[r] = count_b[r] = 0;
            touched.clear();
            if ((step + 1) % per_batch == 0) {
                std::printf("%d\t%d\t%llu\t%d\t%d\t%lld\t%lld\t%lld\t%lld\n",
                            width, chain, static_cast<unsigned long long>(seed), step / per_batch,
                            per_batch, sum_ab, sum_aa, sum_bb, hit);
                std::fflush(stdout);
                sum_ab = sum_aa = sum_bb = hit = 0;
            }
        }
        for (int j = 0; j < volume; ++j)
            if (clusters.parent[j] < 0) spin[j] = random() >> 63;
        for (int j = 0; j < volume; ++j)
            if (clusters.parent[j] >= 0) spin[j] = spin[clusters.root(j)];
    }
}

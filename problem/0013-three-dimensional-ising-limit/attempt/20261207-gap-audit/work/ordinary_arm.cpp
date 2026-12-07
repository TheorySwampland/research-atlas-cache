// Build: c++ -O3 -std=c++17 ordinary_arm.cpp -o ordinary_arm
// Usage: ./ordinary_arm width chain warmup_sweeps batches sweeps_per_batch [total_planes]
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
    if (argc != 6 && argc != 7) return 1;
    const int width = std::atoi(argv[1]);
    const int chain = std::atoi(argv[2]);
    const int warmup = std::atoi(argv[3]);
    const int batches = std::atoi(argv[4]);
    const int per_batch = std::atoi(argv[5]);
    const int total_planes = argc == 7 ? std::atoi(argv[6]) : width;
    if (width < 2 || width > 128 || total_planes < 2 || total_planes > 256 ||
        chain < 0 || warmup < 0 || batches < 1 || per_batch < 1)
        return 1;

    const int plane = width * width, layers = total_planes - 1;
    const int pinned = layers * plane;
    auto seed = uint64_t(0xa3d16bc9ULL) + uint64_t(width) * 0x9e3779b97f4a7c15ULL
                                              + uint64_t(chain) * 0xbf58476d1ce4e5b9ULL;
    if (total_planes != width)
        seed ^= 0x6a09e667f3bcc909ULL + uint64_t(total_planes) * 0x94d049bb133111ebULL;
    Generator random(seed);
    constexpr long double beta = 0.221654626L;
    const auto threshold = static_cast<uint64_t>(-std::expm1(-2 * beta) * std::ldexp(1.L, 64));
    Components clusters(pinned + 1);
    std::vector<uint8_t> spin(pinned + 1);
    for (int i = 0; i < pinned; ++i) spin[i] = chain % 2 ? random() >> 63 : 1;
    spin[pinned] = 1;

    long long total_contacts = 0, total_spin = 0, hits = 0;
    std::printf("width\tchain\tseed\twarmup\tbatch\tsweeps\tcontacts\tspin_sum\thits%s\n",
                argc == 7 ? "\ttotal_planes" : "");
    for (int sweep = -warmup; sweep < batches * per_batch; ++sweep) {
        std::fill(clusters.parent.begin(), clusters.parent.end(), -1);
        int i = 0;
        for (int z = 0; z < layers; ++z) {
            for (int y = 0; y < width; ++y) {
                for (int x = 0; x < width; ++x, ++i) {
                    if (x && spin[i] == spin[i - 1] && random() < threshold) clusters.merge(i, i - 1);
                    if (y && spin[i] == spin[i - width] && random() < threshold) clusters.merge(i, i - width);
                    if (z && spin[i] == spin[i - plane] && random() < threshold) clusters.merge(i, i - plane);
                }
            }
        }
        // Only the far layer z=total_planes-1 is pinned. Each incident bond is drawn separately.
        for (int top = pinned - plane; top < pinned; ++top)
            if (spin[top] && random() < threshold) clusters.merge(top, pinned);
        const int wired = clusters.root(pinned);
        if (sweep >= 0) {
            int contacts = 0;
            for (int site = 0; site < plane; ++site) {
                contacts += clusters.root(site) == wired;
                total_spin += spin[site] ? 1 : -1;
            }
            total_contacts += contacts;
            hits += contacts > 0;
        }
        // Save root colors in the root sites and propagate them to each non-root.
        for (int j = 0; j <= pinned; ++j)
            if (clusters.parent[j] < 0) spin[j] = j == wired ? 1 : random() >> 63;
        for (int j = 0; j < pinned; ++j)
            if (clusters.parent[j] >= 0) spin[j] = spin[clusters.root(j)];
        spin[pinned] = 1;

        if (sweep >= 0 && (sweep + 1) % per_batch == 0) {
            std::printf("%d\t%d\t%llu\t%d\t%d\t%d\t%lld\t%lld\t%lld", width, chain,
                        static_cast<unsigned long long>(seed), warmup, sweep / per_batch,
                        per_batch, total_contacts, total_spin, hits);
            if (argc == 7) std::printf("\t%d", total_planes);
            std::putchar('\n');
            std::fflush(stdout);
            total_contacts = total_spin = hits = 0;
        }
    }
}

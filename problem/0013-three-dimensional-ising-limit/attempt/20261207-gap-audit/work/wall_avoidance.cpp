// Swendsen-Wang sampling on a square tube with two positive end planes.
// Build: c++ -O3 -std=c++17 wall_avoidance.cpp -o wall_avoidance
// Usage: ./wall_avoidance width chain warmup_sweeps batches sweeps_per_batch
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <vector>

struct Components {
    std::vector<int> parent;
    explicit Components(int size) : parent(size) {}

    int root(int site) {
        while (parent[site] >= 0) {
            const int next = parent[site];
            if (parent[next] >= 0) parent[site] = parent[next];
            site = next;
        }
        return site;
    }

    void merge(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }
};

int main(int argc, char** argv) {
    if (argc != 6) return 1;
    const int width = std::atoi(argv[1]);
    const int chain = std::atoi(argv[2]);
    const int warmup = std::atoi(argv[3]);
    const int batches = std::atoi(argv[4]);
    const int steps = std::atoi(argv[5]);
    if (width < 2 || width > 128 || chain < 0 || warmup < 0 || batches < 1 || steps < 1)
        return 1;

    const int area = width * width;
    const int active_layers = 3 * width - 1;
    const int boundary = area * active_layers;
    const int side = 2 * (width / 8) + 1;
    const int offset = (width - side) / 2;
    const int first_z = width - side / 2;
    const double beta = 0.221654626;
    const auto threshold = static_cast<std::uint64_t>(std::ldexp(-std::expm1(-2 * beta), 64));
    const std::uint64_t seed = 0x6d6309d1ULL + 0x9e3779b97f4a7c15ULL * width
                              + 0xbf58476d1ce4e5b9ULL * chain;
    std::mt19937_64 random(seed);
    Components clusters(boundary + 1);
    std::vector<unsigned char> spin(boundary + 1), color(boundary + 1);
    for (int i = 0; i < boundary; ++i) spin[i] = chain % 2 ? random() >> 63 : 1;
    spin[boundary] = 1;

    std::vector<int> window;
    for (int z = first_z; z < first_z + side; ++z)
        for (int y = offset; y < offset + side; ++y)
            for (int x = offset; x < offset + side; ++x)
                window.push_back((z - 1) * area + y * width + x);

    int misses = 0, negatives = 0, negatives_on_miss = 0;
    for (int sweep = -warmup; sweep < batches * steps; ++sweep) {
        std::fill(clusters.parent.begin(), clusters.parent.end(), -1);
        auto sample_bond = [&](int i, int j) {
            if (spin[i] == spin[j] && random() < threshold) clusters.merge(i, j);
        };
        for (int z = 0; z < active_layers; ++z) {
            for (int y = 0; y < width; ++y) {
                for (int x = 0; x < width; ++x) {
                    const int i = z * area + y * width + x;
                    if (x + 1 < width) sample_bond(i, i + 1);
                    if (y + 1 < width) sample_bond(i, i + width);
                    if (z + 1 < active_layers) sample_bond(i, i + area);
                }
            }
        }
        // Every vertical bond to either fixed plane ends at one positive terminal.
        for (int i = 0; i < area; ++i) {
            sample_bond(i, boundary);
            sample_bond(boundary - area + i, boundary);
        }
        const int wired_root = clusters.root(boundary);
        bool miss = true;
        if (sweep >= 0) {
            for (int i : window) {
                if (clusters.root(i) == wired_root) {
                    miss = false;
                    break;
                }
            }
        }
        for (int i = 0; i <= boundary; ++i)
            if (clusters.parent[i] < 0) color[i] = i == wired_root ? 1 : random() >> 63;
        for (int i = 0; i < boundary; ++i) spin[i] = color[clusters.root(i)];
        if (sweep < 0) continue;

        int magnetization = 0;
        for (int i : window) magnetization += spin[i] ? 1 : -1;
        misses += miss;
        negatives += magnetization < 0;
        negatives_on_miss += miss && magnetization < 0;
        if ((sweep + 1) % steps == 0) {
            std::cout << width << '\t' << side << '\t' << chain << '\t' << (sweep + 1) / steps
                      << '\t' << steps << '\t' << misses << '\t' << negatives
                      << '\t' << negatives_on_miss << '\t' << seed << '\n';
            misses = negatives = negatives_on_miss = 0;
        }
    }
}

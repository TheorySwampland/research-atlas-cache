// Sample the two positive cylinders independently, then draw fresh physical
// FK edges at coupling 2*beta on their common disagreement vertices.
// Build with c++ -O3 -std=c++17 displacement_probe.cpp -o displacement_probe.
// Arguments: width n m chain warmup batches sweeps_per_batch [beta].
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <utility>
#include <vector>

using Bits = std::uint64_t;
using Edge = std::pair<int,int>;

static Bits bond_threshold(double coupling) {
    return static_cast<Bits>(std::ldexp(-std::expm1(-2 * coupling), 64));
}

struct Components {
    std::vector<int> parent;
    explicit Components(int count) : parent(count, -1) {}
    void reset() { std::fill(parent.begin(), parent.end(), -1); }
    int root(int i) {
        while (parent[i] >= 0) {
            int next = parent[i];
            if (parent[next] >= 0) parent[i] = parent[next];
            i = next;
        }
        return i;
    }
    void join(int i, int j) {
        i = root(i); j = root(j);
        if (i == j) return;
        if (parent[i] > parent[j]) std::swap(i, j);
        parent[i] += parent[j]; parent[j] = i;
    }
};

std::vector<Edge> internal_edges(int width, int layers) {
    const int area = width * width;
    std::vector<Edge> edges;
    edges.reserve(3 * area * layers);
    for (int z = 0; z < layers; ++z)
        for (int y = 0; y < width; ++y)
            for (int x = 0; x < width; ++x) {
                int i = z * area + y * width + x;
                if (x + 1 < width) edges.emplace_back(i,i+1);
                if (y + 1 < width) edges.emplace_back(i,i+width);
                if (z + 1 < layers) edges.emplace_back(i,i+area);
            }
    return edges;
}

struct PositiveCylinder {
    int area, volume, ghost;
    std::vector<Edge> edges;
    std::vector<unsigned char> spin, color;
    Components clusters;
    std::mt19937_64 rng;
    Bits threshold;
    PositiveCylinder(int width, int half_length, double beta, Bits seed, bool cold_start)
        : area(width*width), volume(area*(2*half_length-1)), ghost(volume),
          edges(internal_edges(width, 2*half_length-1)), spin(volume+1, 1),
          color(volume+1), clusters(volume+1), rng(seed), threshold(bond_threshold(beta)) {
        for (int i = 0; i < area; ++i) {
            edges.emplace_back(i,ghost);
            edges.emplace_back(volume-area+i,ghost);
        }
        if (!cold_start) for (int i = 0; i < volume; ++i) spin[i] = rng() >> 63;
    }
    void sweep() {
        clusters.reset();
        for (auto [i,j] : edges) {
            if (spin[i] == spin[j] && rng() < threshold) clusters.join(i,j);
        }
        const int pinned = clusters.root(ghost);
        for (int i = 0; i <= volume; ++i) {
            if (clusters.parent[i] < 0) color[i] = i == pinned ? 1 : rng() >> 63;
        }
        for (int i = 0; i < volume; ++i) spin[i] = color[clusters.root(i)];
    }
    unsigned char at(int plane, int pos) const {
        if (!plane || (plane-1)*area == volume) return 1;
        return spin[(plane-1)*area+pos];
    }
};

struct CoreProbe {
    int n, m, area, volume;
    std::vector<Edge> edges;
    std::vector<unsigned char> first, disagreement;
    Components clusters;
    std::mt19937_64 rng;
    Bits threshold;
    CoreProbe(int width, int n0, int m0, double beta, Bits seed)
        : n(n0), m(m0), area(width*width), volume((2*n+1)*area),
          edges(internal_edges(width,2*n+1)), first(volume), disagreement(volume),
          clusters(volume+1), rng(seed), threshold(bond_threshold(2*beta)) {}
    bool crosses(const PositiveCylinder& short_cyl, const PositiveCylinder& long_cyl) {
        for (int z = 0; z <= 2*n; ++z)
            for (int xy = 0; xy < area; ++xy) {
                int i = z*area+xy;
                first[i] = short_cyl.at(z,xy);
                disagreement[i] = first[i] != long_cyl.at(z+m-n,xy);
            }
        clusters.reset();
        for (auto [i,j] : edges) {
            if (disagreement[i] && disagreement[j] && first[i] == first[j] &&
                rng() < threshold) clusters.join(i,j);
        }
        // Joining bottom contacts to the test terminal is only a reachability query.
        for (int i = 0; i < area; ++i) if (disagreement[i]) clusters.join(i,volume);
        const int bottom = clusters.root(volume);
        for (int i = volume-area; i < volume; ++i) {
            if (disagreement[i] && clusters.root(i) == bottom) return true;
        }
        return false;
    }
};

int main(int argc, char** argv) {
    if (argc != 8 && argc != 9) return 1;
    const int w = std::atoi(argv[1]), n = std::atoi(argv[2]), m = std::atoi(argv[3]);
    const int chain = std::atoi(argv[4]), warm = std::atoi(argv[5]);
    const int batches = std::atoi(argv[6]), steps = std::atoi(argv[7]);
    const double beta = argc == 9 ? std::atof(argv[8]) : 0.221654626;
    if (w<1 || n<1 || m<n || chain<0 || warm<0 || batches<1 || steps<1 ||
        !std::isfinite(beta) || beta<=0 || beta>4 ||
        1.0*(2.0*m+1)*w*w > 20000000 || 1.0*batches*steps > 1000000000) return 1;
    std::seed_seq init{0x75018c3U,static_cast<unsigned>(w),static_cast<unsigned>(n),
                       static_cast<unsigned>(m),static_cast<unsigned>(chain)};
    std::mt19937_64 seeds(init);
    const Bits seed_a = seeds(), seed_b = seeds(), seed_p = seeds();
    PositiveCylinder a(w,n,beta,seed_a,chain%2==0);
    PositiveCylinder b(w,m,beta,seed_b,chain%2==0);
    CoreProbe probe(w,n,m,beta,seed_p);
    for (int i = 0; i < warm; ++i) { a.sweep(); b.sweep(); }
    for (int batch = 1; batch <= batches; ++batch) {
        int hits = 0;
        for (int i = 0; i < steps; ++i) {
            a.sweep(); b.sweep();
            hits += probe.crosses(a,b);
        }
        std::cout << w << '\t' << n << '\t' << m << '\t' << std::setprecision(10) << beta
                  << '\t' << chain << '\t' << warm << '\t' << batch << '\t' << steps
                  << '\t' << hits << '\t' << steps-hits << '\t' << seed_a << '\t'
                  << seed_b << '\t' << seed_p << '\n';
    }
}

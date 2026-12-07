// c++ -O3 -std=c++17 twin_window_probe.cpp -o twin_window_probe
// Arguments: width, chain, burn-in, batches, sweeps per batch.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>

using Bits = std::uint64_t;

struct Random {
    Bits state;
    Bits operator()() {
        Bits z = (state += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return z ^ (z >> 31);
    }
};

struct Components {
    std::vector<int> parent;
    explicit Components(int n) : parent(n, -1) {}
    void reset() { std::fill(parent.begin(), parent.end(), -1); }
    int root(int x) {
        while (parent[x] >= 0) {
            if (parent[parent[x]] >= 0) parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
    void join(int x, int y) {
        x = root(x); y = root(y);
        if (x == y) return;
        if (parent[x] > parent[y]) std::swap(x, y);
        parent[x] += parent[y]; parent[y] = x;
    }
};

struct Site { int id, window; double weight; };
struct Edge { int u, v; };

double bump(double s) {
    return std::abs(s) >= 1 ? 0.0 : std::exp(1 - 1 / (1 - s*s));
}

struct Geometry {
    int width, volume;
    std::vector<Edge> edges, cut_edges;
    std::vector<Site> sites;
    explicit Geometry(int w) : width(w), volume(2*w*w*w) {
        double weight_sum[2]{};
        for (int z = 0; z < 2*w; ++z) for (int y = 0; y < w; ++y) {
            for (int x = 0; x < w; ++x) {
                int u = (z*w + y)*w + x;
                if (x) edges.push_back({u,u-1});
                if (y) edges.push_back({u,u-w});
                if (z) edges.push_back({u,u-w*w});
                int h = z < w ? 0 : 1;
                double center_z = h == 0 ? 0.75 : 1.25;
                double f = bump(8*((x+.5)/w-.5))*bump(8*((y+.5)/w-.5))
                          *bump(8*((z+.5)/w-center_z));
                if (f > 0) {
                    sites.push_back({u,h,f});
                    weight_sum[h] += f;
                }
            }
        }
        for (auto &site : sites) site.weight /= weight_sum[site.window];
        for (auto edge : edges)
            if (!(edge.u >= w*w*w && edge.v < w*w*w)) cut_edges.push_back(edge);
    }
};

struct Chain {
    Random rng;
    Components clusters;
    std::vector<unsigned char> spin, pinned;
    const std::vector<Edge> &edges;
    Chain(const Geometry &g, const std::vector<Edge> &links, bool hard,
          bool hot, Bits seed)
        : rng{seed}, clusters(g.volume+1), spin(g.volume+1,1),
          pinned(g.volume), edges(links) {
        if (hard) for (auto s : g.sites) pinned[s.id] = 1;
        if (hot) for (int i=0; i<g.volume; ++i)
            if (!pinned[i]) spin[i] = rng() >> 63;
    }
    void sweep(Bits threshold) {
        int ghost = static_cast<int>(spin.size())-1;
        clusters.reset();
        for (auto e : edges)
            if (spin[e.u] == spin[e.v] && rng() < threshold) clusters.join(e.u,e.v);
        for (int i=0; i<ghost; ++i) if (pinned[i]) clusters.join(i,ghost);
        int fixed = clusters.root(ghost);
        for (int i=0; i<=ghost; ++i)
            if (clusters.parent[i]<0) spin[i] = i==fixed ? 1 : rng() >> 63;
        for (int i=0; i<ghost; ++i)
            if (clusters.parent[i]>=0) spin[i] = spin[clusters.root(i)];
    }
};

#ifndef TWIN_WINDOW_GEOMETRY_ONLY
struct Probe {
    Components swap_graph;
    std::vector<std::array<double,2>> mass;
    std::vector<int> touched;
    Random rng;
    explicit Probe(int volume, Bits seed)
        : swap_graph(volume+1), mass(volume+1), rng{seed} {}
    std::array<double,3> magnetic(const Geometry &g, Chain &c) {
        for (auto s : g.sites) {
            const int r = c.clusters.root(s.id);
            if (mass[r][0]+mass[r][1]==0) touched.push_back(r);
            mass[r][s.window] += s.weight;
        }
        double variance=0, sum_fourth=0, cross=0;
        for (int r : touched) {
            const double a=mass[r][0], b=mass[r][1], total=a+b;
            variance += total*total; sum_fourth += total*total*total*total;
            cross += a*b; mass[r]={0,0};
        }
        touched.clear();
        return {variance, 3*variance*variance-2*sum_fourth, cross};
    }
    bool joins_windows(const Geometry &g, const Chain &free, const Chain &hard,
                       Bits threshold) {
        swap_graph.reset();
        for (auto e : g.edges)
            if (free.spin[e.u]!=hard.spin[e.u] && free.spin[e.v]!=hard.spin[e.v]
                && hard.spin[e.u]==hard.spin[e.v] && rng()<threshold)
                swap_graph.join(e.u,e.v);
        for (auto s : g.sites)
            if (s.window==0 && free.spin[s.id]!=hard.spin[s.id])
                swap_graph.join(g.volume,s.id);
        const int start = swap_graph.root(g.volume);
        for (auto s : g.sites)
            if (s.window==1 && free.spin[s.id]!=hard.spin[s.id]
                && swap_graph.root(s.id)==start) return true;
        return false;
    }
};

int main(int argc, char **argv) {
    if(argc!=6) return 1;
    int w=std::atoi(argv[1]), id=std::atoi(argv[2]), burn=std::atoi(argv[3]);
    int batches=std::atoi(argv[4]), sweeps=std::atoi(argv[5]);
    if(w<8 || w>80 || w%8 || id<0 || burn<0 || batches<1 || sweeps<1) return 1;
    Geometry g(w);
    Random seeds{7352730137ULL + Bits(w)*13007 + Bits(id)*937787};
    Chain free(g,g.edges,false,id%2,seeds()), hard(g,g.edges,true,id%2,seeds());
    Chain cut(g,g.cut_edges,false,id%2,seeds());
    Probe probe(g.volume,seeds());
    constexpr long double beta=.221654626L;
    const Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*beta),64));
    const Bits p_swap=static_cast<Bits>(std::ldexp(-std::expm1(-4*beta),64));
    std::cout << "width\tchain\tbatch\tsweeps\tVsum\tM4sum\tGsum\tVcutsum\tcrossings\n";
    std::cout << std::setprecision(16);
    double v=0,m4=0,cross=0,v_cut=0; int hits=0;
    for(int step=-burn; step<batches*sweeps; ++step) {
        free.sweep(p); hard.sweep(p); cut.sweep(p);
        if(step<0) continue;
        const auto m=probe.magnetic(g,free);
        v+=m[0]; m4+=m[1]; cross+=m[2];
        v_cut+=probe.magnetic(g,cut)[0];
        hits+=probe.joins_windows(g,free,hard,p_swap);
        if((step+1)%sweeps==0) {
            std::cout<<w<<'\t'<<id<<'\t'<<step/sweeps<<'\t'<<sweeps
                     <<'\t'<<v<<'\t'<<m4<<'\t'<<cross<<'\t'<<v_cut<<'\t'<<hits<<'\n';
            v=m4=cross=v_cut=0; hits=0;
        }
    }
}
#endif

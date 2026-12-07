#pragma once
#include <array>
#include <algorithm>
#include <cmath>
#include <map>
#include <random>
#include <set>
#include <vector>
#include <utility>

namespace residual {
using Graph = std::vector<std::map<int,double>>;
using Pair = std::pair<int,int>;
using OpenGraph = std::vector<std::set<int>>;
inline bool is_open(const OpenGraph* bits,int a,int b) {
    return bits && a>=0 && b>=0 && (*bits)[a].count(b)>0;
}

inline void combine(Graph& graph, int u, int v, double p) {
    if (u==v || p<=0) return;
    double prior=graph[u][v];
    double total=prior+(1-prior)*p;
    graph[u][v]=graph[v][u]=total;
}

inline double link(const Graph& graph, int u, int v) {
    auto it=graph[u].find(v);
    return it==graph[u].end()?0:it->second;
}

// On a neutral two-port vertex, summation yields the exact Bernoulli series
// law of the surviving terminals. Other interactions are first set to zero.
inline void eliminate(Graph& graph,int u,int a,int b,OpenGraph* bits=nullptr) {
    if(bits) {
        bool live=is_open(bits,u,a) && is_open(bits,u,b);
        for(int v:(*bits)[u])(*bits)[v].erase(u);
        (*bits)[u].clear();
        if(live){(*bits)[a].insert(b);(*bits)[b].insert(a);}
    }
    double p= a>=0 && b>=0 ? link(graph,u,a)*link(graph,u,b) : 0;
    for (auto [v,q]:graph[u]) graph[v].erase(u);
    graph[u].clear();
    if (p>0) combine(graph,a,b,p);
}

inline std::vector<int> distances(const Graph& graph,int root,int blocked) {
    int n=graph.size();
    std::vector<int> d(n,n+1),queue{root};
    d[root]=0;
    for (size_t i=0;i<queue.size();++i) {
        int u=queue[i];
        if (u==blocked) continue;
        for (auto [v,p]:graph[u]) if(d[v]>d[u]+1) {
            d[v]=d[u]+1;
            queue.push_back(v);
        }
    }
    return d;
}

struct Reading {
    double direct=0,short_path=0,terminal=0,after_first=0;
    int rounds=0,cut_rounds=0,cut_vertices=0;
    bool live_direct=false,live_short=false,live_terminal=false;
};

// Randomness acts only on which existing couplings are deleted. Given the
// choices, no as-yet-unread bond realization is used by the reduction.
inline Reading reduce(Graph graph,std::mt19937_64& rng,OpenGraph* bits=nullptr) {
    Reading r;
    r.direct=link(graph,0,1);
    r.live_direct=is_open(bits,0,1);
    std::vector<int> centres;
    for (auto [u,p]:graph[0]) if(u>=2 && link(graph,u,1)>0) centres.push_back(u);
    for (int u:centres) {
        if(graph[u].size()>2) ++r.cut_vertices;
        eliminate(graph,u,0,1,bits);
    }
    r.short_path=link(graph,0,1);
    r.live_short=is_open(bits,0,1);
    if(r.cut_vertices) ++r.cut_rounds;
    int n=graph.size();
    std::vector<unsigned char> reserved(n);
    while (true) {
        std::vector<int> easy,hard;
        for(int u=2;u<n;++u) if(!graph[u].empty()) {
            if(graph[u].size()<=2) easy.push_back(u);
            else hard.push_back(u);
        }
        if(easy.empty() && hard.empty()) break;
        ++r.rounds;
        bool prune=easy.empty();
        auto& pool=prune?hard:easy;
        std::shuffle(pool.begin(),pool.end(),rng);
        // Reduce the least expensive multi-port interactions first. This keeps
        // high-degree junctions available to receive lower-scale channels.
        if (prune) std::stable_sort(pool.begin(),pool.end(),[&](int a,int b) {
            return graph[a].size()<graph[b].size();
        });
        std::vector<int> ds,dt;
        if(prune) {
            ds=distances(graph,0,1);
            dt=distances(graph,1,0);
        }
        std::fill(reserved.begin(),reserved.end(),0);
        std::vector<std::array<int,3>> batch;
        bool cut=false;
        for(int u:pool) {
            if(reserved[u]) continue;
            int a=-1,b=-1;
            if(graph[u].size()<=2) {
                for(auto [v,p]:graph[u]) { b=a; a=v; }
            } else {
                // Each choice sees the current effective probabilities and
                // distances, recomputed after the preceding exact pushforward.
                auto select=[&](const std::vector<int>& d,int avoid) {
                    int nearest=n+2, port=-1;
                    double best=-1.;
                    for(auto [v,p]:graph[u]) {
                        if (v==avoid || d[v]>nearest) continue;
                        if (d[v]<nearest) { nearest=d[v];best=-1.; }
                        double z=std::generate_canonical<double,52>(rng);
                        double score=p/(-std::log(std::max(z,1e-15)));
                        if(score>best) {best=score;port=v;}
                    }
                    return port;
                };
                bool reverse=rng()&1;
                a=select(reverse?dt:ds,-1);
                b=select(reverse?ds:dt,a);
                ++r.cut_vertices;
                cut=true;
            }
            batch.push_back({u,a,b});
            reserved[u]=1;
            for (auto [v,p]:graph[u]) reserved[v]=1;
        }
        for(auto [u,a,b]:batch) eliminate(graph,u,a,b,bits);
        if(cut) ++r.cut_rounds;
        if(r.rounds==1) r.after_first=link(graph,0,1);
    }
    r.terminal=link(graph,0,1);
    r.live_terminal=is_open(bits,0,1);
    if(!r.rounds) r.after_first=r.short_path;
    return r;
}

// Scan all residual physical edges once to build the quotient adjacency.
// Windows, already revealed internal edges and self-edges are excluded.
template<class Components>
Graph corridor(Components& cc,const std::vector<Pair>& edges,
               const std::vector<int>& block,int s,int t,int length,double rho,
               const std::vector<unsigned char>& occupancy,OpenGraph& bits) {
    int n=block.size();
    std::vector<int> degree(n+1), offsets(n+1), cursor;
    std::vector<Pair> pairs;
    pairs.reserve(edges.size());
    std::vector<Pair> live;
    for(size_t e=0;e<edges.size();++e) {
        auto [u,v]=edges[e];
        if(block[u] && block[u]==block[v]) continue;
        int a=cc.root(u),b=cc.root(v);
        if(a==b) continue;
        pairs.emplace_back(a,b);
        if(occupancy[e])live.emplace_back(a,b);
        ++degree[a];++degree[b];
    }
    for(int i=0;i<n;++i) offsets[i+1]=offsets[i]+degree[i];
    cursor=offsets;
    std::vector<int> adjacency(offsets[n]);
    for(auto [u,v]:pairs) {
        adjacency[cursor[u]++]=v;
        adjacency[cursor[v]++]=u;
    }
    auto bfs=[&](int root,int block_other) {
        std::vector<int> d(n,length+1), q{root};d[root]=0;
        for(size_t i=0;i<q.size();++i) {
            int u=q[i];if(u==block_other || d[u]==length)continue;
            for(int j=offsets[u];j<offsets[u+1];++j) {
                int v=adjacency[j];
                if(d[v]>d[u]+1) {d[v]=d[u]+1;q.push_back(v);}
            }
        }
        return d;
    };
    auto ds=bfs(s,t),dt=bfs(t,s);
    std::vector<int> ids(n,-1);ids[s]=0;ids[t]=1;
    int next=2;
    for(int i=0;i<n;++i)
        if(i!=s && i!=t && ds[i]+dt[i]<=length)ids[i]=next++;
    Graph graph(next);
    bits.clear();bits.resize(next);
    for(auto [u,v]:live) if(ids[u]>=0 && ids[v]>=0){
        bits[ids[u]].insert(ids[v]);bits[ids[v]].insert(ids[u]);
    }
    for(auto [u,v]:pairs) if(ids[u]>=0 && ids[v]>=0)combine(graph,ids[u],ids[v],rho);
    return graph;
}

} // namespace residual

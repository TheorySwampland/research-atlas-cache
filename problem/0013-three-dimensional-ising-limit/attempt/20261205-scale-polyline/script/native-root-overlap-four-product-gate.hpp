#pragma once

#include <bit>

namespace native_root_overlap_four {

using namespace native_root_overlap_gate;

class IndependentGates {
public:
    static constexpr int count=4;

    IndependentGates(const Graph& graph,const Bonds& bonds,double seam,Word seed)
        : g(graph), coins(seed), exterior(g.n), mapped_index(g.n,-1), near(g.n), kind(g.n) {
        cutoff={Word(std::tanh(beta)*0x1p53),Word(std::tanh(seam)*0x1p53)};
        std::vector<int> degree(g.n);
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            for (const auto& [u,v] : {Edge{a,b},Edge{b,a}}) {
                const int d=degree[u]++;
                if (g.neighbor[u][d]!=v) throw std::logic_error("physical neighbor order changed");
                kind[u][d]=bonds.kind[e];
            }
        }
    }

    std::array<double,2*count> read(const Snapshot& red,int partner,int repeats) {
        prepare(red,partner);
        Components joined(mapped.size());
        Score total{},squares{};
        for (int j=0; j<repeats; ++j) {
            const auto score=draw(joined);
            for (int k=0; k<count; ++k) {
                total[k]+=score[k];
                squares[k]+=score[k]*score[k];
            }
        }
        std::array<double,2*count> result{};
        for (int k=0; k<count; ++k) {
            result[k]=total[k]/repeats;
            result[count+k]=std::max(0.,squares[k]-total[k]*total[k]/repeats)/(repeats*(repeats-1));
        }
        return result;
    }

private:
    using Mass=std::array<double,4>; // g, h, g far, h far
    using Score=std::array<double,count>;
    struct Gate { int other; std::uint8_t kind; };

    const Graph& g;
    Rng coins;
    Components exterior;
    std::array<Word,2> cutoff{};
    std::vector<int> mapped_index,mapped,boundary,offsets;
    std::vector<bool> near;
    std::vector<std::array<std::uint8_t,6>> kind;
    std::vector<Gate> gates;
    std::vector<Mass> initial,mass;
    std::vector<Edge> witnesses;
    int red_count=0;

    int index(int v) {
        int& r=mapped_index[v];
        if (r<0) {
            r=int(mapped.size());
            mapped.push_back(v);
        }
        return r;
    }

    void prepare(const Snapshot& red,int partner) {
        exterior.reset();
        for (int e : red.open) {
            const auto [a,b]=g.edges[e];
            if (!red.root.contains(a) && !red.root.contains(b)) exterior.join(a,b);
        }
        for (int v : mapped) mapped_index[v]=-1;
        for (int v : boundary) near[v]=false;
        mapped.clear();
        boundary.clear();
        gates.clear();
        offsets.clear();
        for (int j=0; j<int(red.root.vertices.size()); ++j) {
            Word sites=red.root.vertices[j];
            while (sites) {
                index(64*j+std::countr_zero(sites));
                sites&=sites-1;
            }
        }
        red_count=int(mapped.size());
        for (int a=0; a<red_count; ++a) {
            offsets.push_back(int(gates.size()));
            const int v=mapped[a];
            for (int d=0; d<g.degree[v]; ++d) {
                const int u=g.neighbor[v][d];
                if (red.root.contains(u)) {
                    if (v<u) gates.push_back({mapped_index[u],kind[v][d]});
                } else {
                    gates.push_back({index(exterior.root(u)),kind[v][d]});
                    if (!near[u]) {
                        near[u]=true;
                        boundary.push_back(u);
                    }
                }
            }
        }
        offsets.push_back(int(gates.size()));
        initial.assign(mapped.size(),Mass{});
        int q=0;
        for (int k=1; k<4; ++k) if (k!=partner) {
            for (const auto& [v,w] : g.windows[k]) if (!red.root.contains(v)) {
                const int b=mapped_index[exterior.root(v)];
                if (b<0) continue; // An exterior component without a gate stays frozen.
                initial[b][q]+=w;
                if (!near[v]) initial[b][2+q]+=w;
            }
            ++q;
        }
    }

    static double crossing(const Mass& a,const Mass& b,int q) {
        return a[q]*b[q+1]+b[q]*a[q+1];
    }

    Score draw(Components& joined) {
        mass=initial;
        joined.reset();
        witnesses.clear();
        Score score{};
        for (int a=0; a<red_count; ++a) {
            std::array<int,6> open_exterior{};
            int n=0;
            for (int e=offsets[a]; e<offsets[a+1]; ++e) {
                const auto [r,bond_kind]=gates[e];
                if ((coins()>>11)>=cutoff[bond_kind]) continue;
                if (r>=red_count && std::find(open_exterior.begin(),open_exterior.begin()+n,r)==open_exterior.begin()+n)
                    open_exterior[n++]=r;
                const int p=joined.root(a),q=joined.root(r);
                if (p==q) continue;
                score[0]+=crossing(mass[p],mass[q],0);
                score[1]+=crossing(mass[p],mass[q],2);
                joined.join(p,q);
                const int root=joined.root(p);
                const int other=root==p ? q : p;
                for (int k=0; k<4; ++k) mass[root][k]+=mass[other][k];
            }
            for (int i=0; i<n; ++i) for (int j=i+1; j<n; ++j) {
                const int p=open_exterior[i],q=open_exterior[j];
                if (crossing(initial[p],initial[q],0)>0) witnesses.emplace_back(std::min(p,q),std::max(p,q));
            }
        }
        std::sort(witnesses.begin(),witnesses.end());
        witnesses.erase(std::unique(witnesses.begin(),witnesses.end()),witnesses.end());
        for (const auto& [p,q] : witnesses) {
            score[2]+=crossing(initial[p],initial[q],0);
            score[3]+=crossing(initial[p],initial[q],2);
        }
        if (score[2]>score[0]+2e-13 || score[3]>score[1]+2e-13)
            throw std::logic_error("two open legs at one site exceeded all gates");
        return score;
    }
};

} // namespace native_root_overlap_four

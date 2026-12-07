#pragma once

#include "native-star-window-mass.hpp"

#include <bit>

namespace native_star_window {

using namespace native_root_overlap;

class RedDistanceScores {
public:
    static constexpr int limit=3, bands=limit+1, masks=2, size=bands*masks*pair_count;
    static constexpr int pair_size=bands*masks;

    RedDistanceScores(const Graph& graph,const Bonds&,double)
        : g(graph), window(g.n,-1), adjacent_to_red(g.n), red_index(g.n,-1),
          exterior_index(g.n,-1), final_index(g.n,-1) {
        for (int k=0; k<window_count; ++k) for (const auto& [v,w] : g.windows[k]) {
            if (window[v]>=0) throw std::logic_error("original windows overlap");
            window[v]=k;
        }
    }

    void select_pair(int first,int second) {
        if (first<0 || first>=second || second>=window_count) throw std::invalid_argument("invalid passive window pair");
        first_window=first;
        second_window=second;
        pair_index=first*(2*window_count-first+1)/2+second-first;
    }

    void prepare(const Odd& red,const std::vector<Edge>& incident,const Window& exterior_marks) {
        for (int v : red_sites) red_index[v]=-1;
        for (int v : boundary) adjacent_to_red[v]=false;
        red_sites.clear();
        boundary.clear();
        red_bonds.clear();
        open_gates.clear();
        for (const auto& [a,b] : incident) {
            const int gate=red_id(a);
            if (red.contains(b)) red_bonds.emplace_back(gate,red_id(b));
            else open_gates.emplace_back(gate,b);
        }
        for (int w=0; w<int(red.vertices.size()); ++w) {
            Word occupied=red.vertices[w];
            while (occupied) {
                const int v=64*w+std::countr_zero(occupied);
                occupied&=occupied-1;
                for (int d=0; d<g.degree[v]; ++d) {
                    const int u=g.neighbor[v][d];
                    if (!red.contains(u) && !adjacent_to_red[u]) {
                        adjacent_to_red[u]=true;
                        boundary.push_back(u);
                    }
                }
            }
        }
        marks=&exterior_marks;
        total={};
        squares={};
    }

    void observe(Components& exterior,const std::vector<std::uint8_t>& eps) {
        red_neighbors.assign(red_sites.size(),RedNeighbors{});
        exterior_sites.clear();
        gates.clear();
        marked.clear();
        for (const auto& [a,b] : red_bonds) {
            red_neighbors[a].add(b);
            red_neighbors[b].add(a);
        }
        // Exterior components without an open S gate cannot reach an opposite label.
        for (const auto& [a,b] : open_gates) {
            const int r=exterior.root(b);
            int& id=exterior_index[r];
            if (id<0) {
                id=int(exterior_sites.size());
                exterior_sites.push_back({.root=r,.sign=eps[r]});
            }
            auto& site=exterior_sites[id];
            red_neighbors[a].add(~id);
            gates.push_back({a,site.first_gate});
            site.first_gate=int(gates.size())-1;
        }
        for (const auto& [v,w] : *marks) {
            if (first_window>=0 && window[v]!=first_window && window[v]!=second_window) continue;
            const int id=exterior_index[exterior.root(v)];
            if (id<0) continue;
            auto& site=exterior_sites[id];
            if (!site.marked) {
                site.marked=true;
                marked.push_back(id);
            }
            site.mass[0][window[v]]+=w;
            if (!adjacent_to_red[v]) site.mass[1][window[v]]+=w;
        }
        for (const auto& site : exterior_sites) exterior_index[site.root]=-1;
    }

    void observe_final(Components& joined,const std::vector<std::uint8_t>&) {
        final_sites.clear();
        for (int id : marked) {
            auto& site=exterior_sites[id];
            const int r=joined.root(site.root);
            int& cluster=final_index[r];
            if (cluster<0) {
                cluster=int(final_sites.size());
                final_sites.push_back({.root=r});
            }
            site.cluster=cluster;
            auto& final=final_sites[cluster];
            ++final.marked[site.sign];
            for (int mask=0; mask<masks; ++mask) for (int w=0; w<window_count; ++w)
                final.mass[site.sign][mask][w]+=site.mass[mask][w];
        }

        Bands bands_by_distance{};
        for (const auto& final : final_sites) {
            for (int mask=0; mask<masks; ++mask)
                add(bands_by_distance[limit][mask],final.mass[0][mask],final.mass[1][mask],4.);
            final_index[final.root]=-1;
        }
        seen_red.assign(red_sites.size(),0);
        seen_exterior.assign(exterior_sites.size(),0);
        int visit=0;
        for (int id : marked) {
            const auto& source=exterior_sites[id];
            const auto& final=final_sites[source.cluster];
            // Opposite-label pairs are unordered. Search from the smaller marked side.
            const int sign=final.marked[0]<=final.marked[1] ? 0 : 1;
            if (source.sign==sign) search(id,++visit,final.marked[1-sign],bands_by_distance);
        }
        for (int k=1; k<limit; ++k) for (int mask=0; mask<masks; ++mask)
            for (int p=0; p<pair_count; ++p) bands_by_distance[k][mask][p]+=bands_by_distance[k-1][mask][p];
        int i=0;
        for (const auto& band : bands_by_distance) for (const auto& part : band) for (double value : part) {
            total[i]+=value;
            squares[i]+=value*value;
            ++i;
        }
    }

    std::array<double,2*size> finish(int repeats) const {
        std::array<double,2*size> result{};
        for (int k=0; k<size; ++k) {
            result[k]=total[k]/repeats;
            const double centered=squares[k]-total[k]*total[k]/repeats;
            result[size+k]=std::max(0.,centered)/(repeats*(repeats-1));
        }
        return result;
    }

    std::array<double,2*pair_size> finish_pair(int repeats) const {
        const auto all=finish(repeats);
        std::array<double,2*pair_size> pair{};
        for (int k=0; k<pair_size; ++k) {
            const int column=k*pair_count+pair_index;
            // The mixed covariance counts each distinct-window endpoint pair with coefficient two.
            pair[k]=.5*all[column];
            pair[pair_size+k]=.25*all[size+column];
        }
        return pair;
    }

private:
    using MaskedMass=std::array<Mass,masks>;
    using Bands=std::array<std::array<Partition,masks>,bands>;
    struct RedNeighbors {
        int count=0;
        std::array<int,6> neighbor{};
        void add(int v) { neighbor.at(count++)=v; }
    };
    struct ExteriorSite {
        int root,sign;
        int first_gate=-1,cluster=-1;
        bool marked=false;
        MaskedMass mass{};
    };
    struct ExteriorGate { int red,next; };
    struct FinalSite {
        int root;
        std::array<int,2> marked{};
        std::array<MaskedMass,2> mass{};
    };

    const Graph& g;
    std::vector<int> window;
    std::vector<bool> adjacent_to_red;
    std::vector<int> red_index,exterior_index,final_index;
    std::vector<int> red_sites,boundary,marked,seen_red,seen_exterior,frontier,next;
    std::vector<Edge> red_bonds,open_gates;
    std::vector<RedNeighbors> red_neighbors;
    std::vector<ExteriorSite> exterior_sites;
    std::vector<ExteriorGate> gates;
    std::vector<FinalSite> final_sites;
    const Window* marks=nullptr;
    int first_window=-1,second_window=-1,pair_index=0;
    std::array<double,size> total{},squares{};

    int red_id(int v) {
        int& i=red_index[v];
        if (i<0) {
            i=int(red_sites.size());
            red_sites.push_back(v);
        }
        return i;
    }

    void extend_exterior(const ExteriorSite& site,int visit,std::vector<int>& queue) {
        for (int edge=site.first_gate; edge>=0; edge=gates[edge].next) {
            const int a=gates[edge].red;
            if (seen_red[a]==visit) continue;
            seen_red[a]=visit;
            queue.push_back(a);
        }
    }

    void search(int id,int visit,int remaining,Bands& scores) {
        const auto& source=exterior_sites[id];
        seen_exterior[id]=visit;
        frontier.clear();
        extend_exterior(source,visit,frontier);
        // The current frontier consists only of red sites with the same distance.
        // A red-red bond and a passage through an exterior hull each cost one new red site.
        for (int k=0; k<limit && !frontier.empty(); ++k) {
            next.clear();
            for (int a : frontier) {
                const auto& neighbors=red_neighbors[a];
                for (int j=0; j<neighbors.count; ++j) {
                    const int v=neighbors.neighbor[j];
                    if (v>=0) {
                        if (k+1<limit && seen_red[v]!=visit) {
                            seen_red[v]=visit;
                            next.push_back(v);
                        }
                    } else {
                        const int b=~v;
                        if (seen_exterior[b]==visit) continue;
                        seen_exterior[b]=visit;
                        const auto& target=exterior_sites[b];
                        if (target.marked && target.sign!=source.sign) {
                            for (int mask=0; mask<masks; ++mask)
                                add(scores[k][mask],source.mass[mask],target.mass[mask],4.);
                            if (--remaining==0) return;
                        }
                        if (k+1<limit) extend_exterior(target,visit,next);
                    }
                }
            }
            frontier.swap(next);
        }
    }
};

} // namespace native_star_window

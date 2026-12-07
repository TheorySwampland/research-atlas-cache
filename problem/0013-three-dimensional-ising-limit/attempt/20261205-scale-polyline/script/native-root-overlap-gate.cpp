// Integrate the physical strengths of each pair's shared red hubs after freezing the exterior FK.
#include "native-root-overlap-lib.inc"

#include <bit>
#include <unordered_map>

namespace native_root_overlap_gate {

using namespace native_root_overlap;
constexpr int max_levels=7; // scales 1, 2, 4, ..., 64
constexpr int gate_count=1+2*max_levels; // potential, all marked mass, mark mass one step away
using GateRow=std::array<double,gate_count>;

class Gates {
public:
    Gates(const Graph& graph,const Bonds& bonds,int side,double seam)
        : side(side), levels(std::bit_width(unsigned(side))), adjacency(graph.n), site_index(graph.n),
          one_step(graph.n), window(graph.n,-1), mass(graph.n), far_mass(graph.n), second_mass(graph.n) {
        for (int j=0; j<4; ++j) for (const auto& [v,w] : graph.windows[j]) window[v]=j;
        for (int e=0; e<int(graph.edges.size()); ++e) {
            const auto [a,b]=graph.edges[e];
            const double J=bonds.kind[e] ? seam : beta;
            adjacency[a].emplace_back(b,J);
            adjacency[b].emplace_back(a,J);
        }
    }

    void select_pair(int j,int k) { first_window=j; second_window=k; }

    void observe_final(Components&,const std::vector<std::uint8_t>&) {}

    void prepare(const Odd& red,const std::vector<Edge>& incident_open,const Window& marks) {
        total={};
        squares={};
        exterior_marks=&marks;
        sites.clear();
        for (int i=0; i<int(red.vertices.size()); ++i) {
            Word word=red.vertices[i];
            while (word) {
                const int site=64*i+std::countr_zero(word);
                site_index[site]=sites.size();
                sites.push_back(site);
                word&=word-1;
            }
        }
        legs.clear();
        for (int i=0; i<int(sites.size()); ++i) for (const auto& [v,J] : adjacency[sites[i]]) {
            if (red.contains(v)) continue;
            legs.push_back({i,v,J});
            one_step[v]=true;
        }
        std::array<std::vector<Edge>,max_levels> fold;
        for (const auto& [a,b] : incident_open) {
            if (!red.contains(b)) continue; // a is always in S
            const int differing_axes=(a/(side*side)^b/(side*side))|
                                     ((a/side)%side^(b/side)%side)|
                                     (a%side^b%side);
            const int level=std::bit_width(unsigned(differing_axes));
            fold[level].emplace_back(site_index[a],site_index[b]);
        }
        Components unions(sites.size());
        unions.reset();
        for (int k=0; k<levels; ++k) {
            for (const auto& [a,b] : fold[k]) unions.join(a,b);
            hubs[k].resize(sites.size());
            for (int i=0; i<int(sites.size()); ++i) hubs[k][i]=unions.root(i);
        }
    }

    void observe(Components& exterior,const std::vector<std::uint8_t>& eps) {
        marked_roots.clear();
        for (const auto& [v,w] : *exterior_marks) {
            const int r=exterior.root(v);
            if (first_window>=0 && window[v]!=first_window && window[v]!=second_window) continue;
            if (!(mass[r] || second_mass[r])) marked_roots.push_back(r);
            if (window[v]==second_window && second_window>=0) second_mass[r]+=w;
            else mass[r]+=w;
            if (first_window<0 && !one_step[v]) far_mass[r]+=w;
        }
        active.clear();
        for (const auto& leg : legs) {
            const int r=exterior.root(leg.outer);
            if (mass[r] || second_mass[r]) active.push_back({leg.red,r,leg.J});
        }

        GateRow x{};
        for (int k=0; k<levels; ++k) {
            hub_legs.clear();
            for (const auto& leg : active) hub_legs.push_back({hubs[k][leg.red],leg.outer,leg.J});
            std::sort(hub_legs.begin(),hub_legs.end(),[](const Leg& a,const Leg& b) {
                return a.red==b.red ? a.outer<b.outer : a.red<b.red;
            });
            coupling.clear();
            for (std::size_t i=0; i<hub_legs.size();) {
                const int hub=hub_legs[i].red;
                for (auto& p : ports) p.clear();
                while (i<hub_legs.size() && hub_legs[i].red==hub) {
                    const int exterior_root=hub_legs[i].outer;
                    double strength=0;
                    while (i<hub_legs.size() && hub_legs[i].red==hub && hub_legs[i].outer==exterior_root)
                        strength+=hub_legs[i++].J;
                    ports[eps[exterior_root]].emplace_back(exterior_root,std::tanh(strength));
                }
                for (const auto& [a,u] : ports[0]) for (const auto& [b,v] : ports[1]) {
                    const Word key=(Word(unsigned(a))<<32)|unsigned(b);
                    const double t=std::min(u*v,std::nextafter(1.,0.));
                    coupling[key]+=std::atanh(t);
                }
            }
            for (const auto& [key,J] : coupling) {
                const int a=key>>32,b=key&0xffffffffU;
                const double p=std::tanh(J);
                const double weight=first_window<0 ? 4*mass[a]*mass[b] :
                    2*(mass[a]*second_mass[b]+second_mass[a]*mass[b]);
                if (!k) x[0]+=weight;
                x[1+k]+=weight*p;
                x[1+max_levels+k]+=4*far_mass[a]*far_mass[b]*p;
            }
            if (k && (x[k+1]+2e-12<x[k] || x[1+max_levels+k]+2e-12<x[max_levels+k]))
                throw std::logic_error("red hub contraction reduced a ferromagnetic score");
        }
        for (int r : marked_roots) mass[r]=far_mass[r]=second_mass[r]=0.;
        for (int i=0; i<gate_count; ++i) {
            total[i]+=x[i];
            squares[i]+=x[i]*x[i];
        }
    }

    std::array<double,2*gate_count> finish(int repeats) {
        for (const auto& leg : legs) one_step[leg.outer]=false;
        std::array<double,2*gate_count> data{};
        for (int i=0; i<gate_count; ++i) {
            data[i]=total[i]/repeats;
            const double centered=squares[i]-total[i]*total[i]/repeats;
            data[gate_count+i]=repeats>1 ? std::max(0.,centered)/(repeats*(repeats-1)) : 0.;
        }
        return data;
    }

private:
    struct Leg {
        int red,outer;
        double J;
    };

    const int side,levels;
    std::vector<Window> adjacency;
    std::vector<int> site_index;
    std::vector<std::uint8_t> one_step;
    std::vector<int> window;
    std::vector<double> mass,far_mass,second_mass;
    int first_window=-1, second_window=-1;
    const Window* exterior_marks=nullptr;
    std::vector<int> sites,marked_roots;
    std::vector<Leg> legs,active,hub_legs;
    std::array<std::vector<int>,max_levels> hubs;
    std::array<Window,2> ports;
    std::unordered_map<Word,double> coupling;
    GateRow total{},squares{};
};

void replay_gate(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pair,Overlap& overlap,
                 Gates& gates,int repeats,std::ostream& out) {
    const int kept=snapshots[0].size();
    for (int shift : native_bypass_repeat_soft_seam::shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Snapshot*,3> x{
            &snapshots[0][i],&snapshots[1][(i+shift)%kept],&snapshots[2][(i+2*shift)%kept]
        };
        write(out,std::array{x[0]->mass,x[1]->mass,x[2]->mass});
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=x[a]->root;
            const auto& first=x[b]->root;
            const bool cut=first.first==first.second ? red.contains(first.first) : pair.read(red,first)[0];
            if (cut) {
                write(out,overlap.read(*x[a],*x[3-a-b],repeats,gates));
                write(out,gates.finish(repeats));
            } else {
                write(out,Readout{});
                write(out,std::array<double,2*gate_count>{});
            }
        }
    }
}

} // namespace native_root_overlap_gate

int main(int argc,char** argv) {
    using namespace native_root_overlap_gate;
    try {
        if (argc!=14) throw std::invalid_argument("expected geometry, archived seeds, recolor count and output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        const int repeats=std::stoi(argv[12]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=native_bypass_repeat_soft_seam::shifts.back()
            || burn<0 || repeats<1)
            throw std::invalid_argument("invalid weak-seam replay geometry, original settings, or recolor count");
        const Graph graph=window_host(L,R);
        const double seam=std::pow(double(L),-.75);
        const Bonds bonds(graph,L,seam);
        PairTest pair(graph);
        Overlap overlap(graph,std::stoull(argv[11]));
        Gates gates(graph,bonds,L,seam);
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j)
            snapshots[j]=archive(graph,bonds,pair,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[13],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        replay_gate(snapshots,pair,overlap,gates,repeats,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

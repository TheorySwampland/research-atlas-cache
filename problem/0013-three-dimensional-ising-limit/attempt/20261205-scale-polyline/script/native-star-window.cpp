// Partition the original wide-window same-site score on the archived FK replay.
#include "native-root-overlap-lib.inc"

#include <bit>
#include <numeric>
#include <tuple>

namespace native_star_window {

using namespace native_root_overlap;
constexpr int window_count=4, pair_count=10;
using Mass=std::array<double,window_count>;
using Partition=std::array<double,pair_count>;
#ifdef NATIVE_STAR_UNCOLORED
constexpr bool measure_uncolored=true;
#else
constexpr bool measure_uncolored=false;
#endif
constexpr int base_score_count=3*pair_count+3;
constexpr int uncolored_score_count=base_score_count+(measure_uncolored ? 2*pair_count : 0);
#ifdef NATIVE_STAR_BRIDGE
static_assert(measure_uncolored);
constexpr int score_count=uncolored_score_count+2*pair_count;
#else
constexpr int score_count=uncolored_score_count;
#endif
using Scores=std::array<double,score_count>;

void add(Partition& score,const Mass& a,const Mass& b,double coefficient) {
    int k=0;
    for (int i=0; i<window_count; ++i) {
        score[k++]+=coefficient*a[i]*b[i];
        for (int j=i+1; j<window_count; ++j)
            score[k++]+=coefficient*(a[i]*b[j]+a[j]*b[i]);
    }
}

#ifdef NATIVE_STAR_BRIDGE
class BridgeScores {
public:
    explicit BridgeScores(const Graph& graph)
        : g(graph), selected_edge(g.edges.size()), eligible(g.n), degree(g.n), adjacent(g.n),
          next_neighbor(g.n), seen(g.n), low(g.n), parent(g.n), bridge(g.n), block(g.n), depth(g.n),
          cut(g.n), fragment(g.n), fragment_mass(g.n), far_fragment_mass(g.n),
          preceding_mass(g.n), preceding_far_mass(g.n), fragment_marked(g.n) {}

    void prepare(const Snapshot& red,const Snapshot& host) {
        exterior_edges.clear();
        for (const auto* frame : {&red,&host}) for (int e : frame->open) {
            if (selected_edge[e]) continue;
            const auto [a,b]=g.edges[e];
            if (red.root.contains(a) || red.root.contains(b)) continue;
            selected_edge[e]=true;
            exterior_edges.push_back(e);
        }
        for (int e : exterior_edges) selected_edge[e]=false;
    }

    std::array<Partition,2> read(Components& exterior,const std::vector<std::uint8_t>& eps,
                                 const std::vector<Edge>& open,const Window& marks,const std::vector<int>& window,
                                 const std::vector<bool>& adjacent_to_red,const std::vector<Mass>& mass) {
        std::array<Partition,2> score{};
        ports.clear();
        gate_pairs.clear();
        roots.clear();
        for (const auto& [red,v] : open) {
            const int root=exterior.root(v);
            if (std::any_of(mass[root].begin(),mass[root].end(),[](double m){return m>0;}))
                ports.emplace_back(red,root,v);
        }
        std::sort(ports.begin(),ports.end());
        ports.erase(std::unique(ports.begin(),ports.end()),ports.end());
        for (auto i=ports.begin(); i!=ports.end();) {
            auto end=i+1;
            const auto [red,root,site]=*i;
            while (end!=ports.end() && std::get<0>(*end)==red && std::get<1>(*end)==root) ++end;
            if (i+1!=end && !eligible[root]) {
                eligible[root]=true;
                roots.push_back(root);
            }
            for (auto a=i; a!=end; ++a) for (auto b=a+1; b!=end; ++b)
                gate_pairs.emplace_back(std::get<2>(*a),std::get<2>(*b));
            i=end;
        }
        if (roots.empty()) return score;

        std::fill(degree.begin(),degree.end(),0);
        std::fill(seen.begin(),seen.end(),0);
        for (int e : exterior_edges) {
            const auto [a,b]=g.edges[e];
            if (eps[a]!=eps[b] || !eligible[exterior.root(a)]) continue;
            adjacent[a][degree[a]++]=b;
            adjacent[b][degree[b]++]=a;
        }
        order.clear();
        for (int r : roots) visit(r);
        for (int v : order) {
            const int p=parent[v];
            block[v]=p<0 || bridge[v] ? v : block[p];
            if (block[v]==v) {
                depth[v]=p<0 ? 0 : depth[block[p]]+1;
                cut[v]=false;
            }
        }
        bool has_cut=false;
        for (const auto& [a,b] : gate_pairs) {
            if (!seen[a] || !seen[b]) throw std::logic_error("open gate absent from reconstructed exterior graph");
            int x=block[a],y=block[b];
            while (x!=y) {
                if (depth[x]<depth[y]) std::swap(x,y);
                if (parent[x]<0) throw std::logic_error("gate sides do not share a reconstructed exterior component");
                cut[x]=has_cut=true;
                x=block[parent[x]];
            }
        }
        for (int r : roots) eligible[r]=false;
        if (!has_cut) return score;

        // Delete the witnessed bridges. Walking through fragments and adding their
        // products with earlier fragments counts each unordered endpoint pair once.
        for (int v : order) if (block[v]==v)
            fragment[v]=parent[v]<0 || cut[v] ? v : fragment[block[parent[v]]];
        touched.clear();
        for (const auto& [v,w] : marks) if (seen[v]) {
            const int f=fragment[block[v]];
            if (!fragment_marked[f]) {
                fragment_marked[f]=true;
                touched.push_back(f);
            }
            fragment_mass[f][window[v]]+=w;
            if (!adjacent_to_red[v]) far_fragment_mass[f][window[v]]+=w;
        }
        for (int f : touched) {
            const int r=exterior.root(f);
            add(score[0],preceding_mass[r],fragment_mass[f],4.);
            add(score[1],preceding_far_mass[r],far_fragment_mass[f],4.);
            for (int k=0; k<window_count; ++k) {
                preceding_mass[r][k]+=fragment_mass[f][k];
                preceding_far_mass[r][k]+=far_fragment_mass[f][k];
            }
            fragment_mass[f]=far_fragment_mass[f]=Mass{};
            fragment_marked[f]=false;
        }
        for (int r : roots) preceding_mass[r]=preceding_far_mass[r]=Mass{};
        return score;
    }

private:
    const Graph& g;
    std::vector<bool> selected_edge,eligible;
    std::vector<std::uint8_t> degree;
    std::vector<std::array<int,6>> adjacent;
    std::vector<std::uint8_t> next_neighbor;
    std::vector<int> seen,low,parent;
    std::vector<bool> bridge;
    std::vector<int> block,depth;
    std::vector<bool> cut;
    std::vector<int> fragment;
    std::vector<Mass> fragment_mass,far_fragment_mass,preceding_mass,preceding_far_mass;
    std::vector<bool> fragment_marked;
    std::vector<int> exterior_edges,roots,order,stack,touched;
    std::vector<Edge> gate_pairs;
    std::vector<std::tuple<int,int,int>> ports;

    void discover(int v,int p) {
        parent[v]=p;
        order.push_back(v);
        low[v]=seen[v]=int(order.size());
        bridge[v]=false;
        next_neighbor[v]=0;
        stack.push_back(v);
    }

    void visit(int root) {
        discover(root,-1);
        while (!stack.empty()) {
            const int v=stack.back(),p=parent[v];
            if (next_neighbor[v]<degree[v]) {
                const int u=adjacent[v][next_neighbor[v]++];
                if (u==p) continue;
                if (!seen[u]) discover(u,v);
                else low[v]=std::min(low[v],seen[u]);
            } else {
                stack.pop_back();
                if (p<0) continue;
                bridge[v]=low[v]>seen[p];
                low[p]=std::min(low[p],low[v]);
            }
        }
    }
};
#endif

class WindowScores {
public:
    WindowScores(const Graph& graph,const Bonds& bonds,double seam_J)
        : g(graph), window(graph.n,-1), adjacent_to_red(graph.n), mass(graph.n), mass_far(graph.n),
          edge_J(graph.n), edge_bulk(graph.n), lambda_bulk(std::atanh(std::pow(std::tanh(beta),2)))
#ifdef NATIVE_STAR_BRIDGE
          , bridges(graph)
#endif
    {
        for (int k=0; k<window_count; ++k) for (const auto& [v,w] : g.windows[k]) {
            if (window[v]>=0) throw std::logic_error("original windows overlap");
            window[v]=k;
        }
        std::vector<int> degree(g.n);
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            for (const auto& [v,w] : {Edge{a,b},Edge{b,a}}) {
                const int d=degree[v]++;
                if (g.neighbor[v][d]!=w) throw std::logic_error("original neighbor order changed");
                edge_J[v][d]=bonds.kind[e] ? seam_J : beta;
                edge_bulk[v][d]=!bonds.kind[e];
            }
        }
    }

#ifdef NATIVE_STAR_BRIDGE
    void prepare_bridge_frames(const Snapshot& red,const Snapshot& host) { bridges.prepare(red,host); }
#endif

    void prepare(const Odd& red,const std::vector<Edge>& open_incident,const Window& exterior_marks) {
        for (const auto& leg : physical) adjacent_to_red[leg.exterior]=false;
        physical.clear();
        for (int w=0; w<int(red.vertices.size()); ++w) {
            Word occupied=red.vertices[w];
            while (occupied) {
                const int v=64*w+std::countr_zero(occupied);
                occupied&=occupied-1;
                for (int d=0; d<g.degree[v]; ++d) {
                    const int u=g.neighbor[v][d];
                    if (red.contains(u)) continue;
                    physical.push_back({v,u,edge_J[v][d],edge_bulk[v][d]});
                    adjacent_to_red[u]=true;
                }
            }
        }
        open.clear();
        for (const auto& [a,b] : open_incident) if (!red.contains(b)) open.emplace_back(a,b);
        marks=&exterior_marks;
        total={};
        squares={};
    }

    template<class HostSpin>
    void observe(Components& exterior,const std::vector<std::uint8_t>& eps,HostSpin host_spin) {
        marked.clear();
        for (const auto& [v,w] : *marks) {
            const int root=exterior.root(v);
            if (!has_mass(root)) marked.push_back(root);
            mass[root][window[v]]+=w;
            if (!adjacent_to_red[v]) mass_far[root][window[v]]+=w;
        }

        // Same exterior pair may meet several red sites. Open evidence counts it once.
        open_ports.clear();
        for (const auto& [a,b] : open) {
            const int r=exterior.root(b);
            if (has_mass(r)) open_ports.emplace_back(a,r);
        }
        std::sort(open_ports.begin(),open_ports.end());
        open_ports.erase(std::unique(open_ports.begin(),open_ports.end()),open_ports.end());
        witnesses.clear();
        for (auto i=open_ports.begin(); i!=open_ports.end();) {
            auto end=i+1;
            while (end!=open_ports.end() && end->first==i->first) ++end;
            for (auto a=i; a!=end; ++a) for (auto b=a+1; b!=end; ++b)
                if (measure_uncolored || eps[a->second]!=eps[b->second]) witnesses.emplace_back(a->second,b->second);
            i=end;
        }
        std::sort(witnesses.begin(),witnesses.end());
        witnesses.erase(std::unique(witnesses.begin(),witnesses.end()),witnesses.end());
        Partition sampled{},far{},contact{},uncolored{},uncolored_far{};
        for (const auto& [a,b] : witnesses) {
            if constexpr (measure_uncolored) {
                add(uncolored,mass[a],mass[b],4.);
                add(uncolored_far,mass_far[a],mass_far[b],4.);
                if (eps[a]==eps[b]) continue;
            }
            add(sampled,mass[a],mass[b],4.);
            add(far,mass_far[a],mass_far[b],4.);
        }

        // The linear lower bound sums every site. Sum parallel strengths before taking tanh.
        double bulk_total=0,bulk_distinct=0,host_opposite_U1=0;
        for (auto i=physical.begin(); i!=physical.end();) {
            const int site=i->red;
            std::array<Leg,6> ports;
            int count=0;
            while (i!=physical.end() && i->red==site) {
                const int r=exterior.root(i->exterior);
                if (has_mass(r)) {
                    auto p=std::find_if(ports.begin(),ports.begin()+count,[r](const auto& x){return x.exterior==r;});
                    if (p==ports.begin()+count) ports[count++]={site,r,i->J,i->bulk};
                    else {
                        p->J+=i->J;
                        p->bulk|=i->bulk;
                    }
                }
                ++i;
            }
            for (int p=0; p<count; ++p) for (int q=p+1; q<count; ++q) {
                const int a=ports[p].exterior,b=ports[q].exterior;
                if (eps[a]==eps[b] || host_spin(a)==host_spin(b)) continue;
                const double lambda=std::atanh(std::tanh(ports[p].J)*std::tanh(ports[q].J));
                add(contact,mass[a],mass[b],8.*lambda);
                const auto sum=[](const Mass& m){return std::accumulate(m.begin(),m.end(),0.);};
                const double w=4.*sum(mass[a])*sum(mass[b]);
                host_opposite_U1+=w;
                if (ports[p].bulk && ports[q].bulk) {
                    bulk_total+=2.*lambda_bulk*w;
                    double same=0;
                    for (int j=0; j<window_count; ++j) same+=mass[a][j]*mass[b][j];
                    bulk_distinct+=2.*lambda_bulk*(w-4.*same);
                }
            }
        }
        Scores x{};
#ifdef NATIVE_STAR_BRIDGE
        const auto [w,w_far]=bridges.read(exterior,eps,open,*marks,window,adjacent_to_red,mass);
        std::copy(w.begin(),w.end(),x.begin()+uncolored_score_count);
        std::copy(w_far.begin(),w_far.end(),x.begin()+uncolored_score_count+pair_count);
#endif
        for (int r : marked) mass[r]=mass_far[r]=Mass{};
        std::copy(sampled.begin(),sampled.end(),x.begin());
        std::copy(far.begin(),far.end(),x.begin()+pair_count);
        std::copy(contact.begin(),contact.end(),x.begin()+2*pair_count);
        x[3*pair_count]=bulk_total;
        x[3*pair_count+1]=bulk_distinct;
        x[3*pair_count+2]=host_opposite_U1;
        if constexpr (measure_uncolored) {
            std::copy(uncolored.begin(),uncolored.end(),x.begin()+base_score_count);
            std::copy(uncolored_far.begin(),uncolored_far.end(),x.begin()+base_score_count+pair_count);
        }
        for (int k=0; k<score_count; ++k) {
            total[k]+=x[k];
            squares[k]+=x[k]*x[k];
        }
    }

    void observe_final(Components&,const std::vector<std::uint8_t>&) {}

    std::array<double,2*score_count> finish(int repeats) const {
        std::array<double,2*score_count> result{};
        for (int k=0; k<score_count; ++k) {
            result[k]=total[k]/repeats;
            const double centered=squares[k]-total[k]*total[k]/repeats;
            result[score_count+k]=std::max(0.,centered)/(repeats*(repeats-1));
        }
        return result;
    }

private:
    struct Leg { int red,exterior; double J; bool bulk; };
    const Graph& g;
    std::vector<int> window,marked;
    std::vector<bool> adjacent_to_red;
    std::vector<Mass> mass,mass_far;
    std::vector<std::array<double,6>> edge_J;
    std::vector<std::array<bool,6>> edge_bulk;
    const double lambda_bulk;
#ifdef NATIVE_STAR_BRIDGE
    BridgeScores bridges;
#endif
    const Window* marks=nullptr;
    std::vector<Leg> physical;
    std::vector<Edge> open,open_ports,witnesses;
    Scores total{},squares{};

    bool has_mass(int r) const {
        return std::any_of(mass[r].begin(),mass[r].end(),[](double m){return m>0;});
    }
};

void replay_windows(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pairs,Overlap& overlap,
                    WindowScores& scores,int repeats,std::ostream& out) {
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
            const bool cut=first.first==first.second ? red.contains(first.first) : pairs.read(red,first)[0];
            if (cut) {
#ifdef NATIVE_STAR_BRIDGE
                scores.prepare_bridge_frames(*x[a],*x[3-a-b]);
#endif
                write(out,overlap.read(*x[a],*x[3-a-b],repeats,scores));
                write(out,scores.finish(repeats));
            } else {
                write(out,Readout{});
                write(out,std::array<double,2*score_count>{});
            }
        }
    }
}

} // namespace native_star_window

int main(int argc,char** argv) {
    using namespace native_star_window;
    try {
        if (argc!=14) throw std::invalid_argument("expected geometry, archived seeds, recolors and output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        const int repeats=std::stoi(argv[12]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=native_bypass_repeat_soft_seam::shifts.back()
            || burn<0 || repeats<2)
            throw std::invalid_argument("invalid window replay settings");
        const Graph graph=window_host(L,R);
        const double seam=std::pow(double(L),-.75);
        const Bonds bonds(graph,L,seam);
        PairTest pairs(graph);
        Overlap overlap(graph,std::stoull(argv[11]));
        WindowScores scores(graph,bonds,seam);
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j)
            snapshots[j]=archive(graph,bonds,pairs,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[13],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        replay_windows(snapshots,pairs,overlap,scores,repeats,out);
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}

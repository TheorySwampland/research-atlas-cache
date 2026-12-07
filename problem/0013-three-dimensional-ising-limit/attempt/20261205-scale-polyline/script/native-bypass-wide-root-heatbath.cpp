// Same-root wide-window contact with actual coupled FK single-edge updates.
#include "native-bypass-wide-root-fk-lib.inc"

namespace native_bypass_wide_root_heatbath {

using namespace native_bypass_wide_root_fk;
constexpr int edge_limit=384,checkpoint=64;
using Result=std::array<double,11>;

// All already-open bonds outside the fixed batch are contracted exactly.
class Quotient {
public:
    explicit Quotient(int n) : frozen(n),local_index(n),mass(n) {}

    void prepare(const Graph& g,const Window& marks,const Snapshot& blue,const Odd* removed,
                 const std::vector<int>& batch,const std::vector<int>& batch_index,const std::vector<std::uint8_t>& initial) {
        frozen.reset();
        for (int e : blue.open) if (batch_index[e]<0) {
            const auto [u,v]=g.edges[e];
            if (!removed || (!removed->contains(u) && !removed->contains(v))) frozen.join(u,v);
        }
        std::fill(local_index.begin(),local_index.end(),-1);
        adjacency.clear();
        window_mass.clear();
        edge.clear();
        for (int e : batch) {
            const auto [u,v]=g.edges[e];
            const int a=intern(frozen.root(u)),b=intern(frozen.root(v));
            const int i=edge.size();
            edge.emplace_back(a,b);
            if (a!=b) {
                adjacency[a].push_back({b,i});
                adjacency[b].push_back({a,i});
            }
        }
        touched.clear();
        for (const auto& [v,w] : marks) {
            const int root=frozen.root(v);
            if (!mass[root]) touched.push_back(root);
            mass[root]+=w;
        }
        untouched_mass=0;
        for (int root : touched) {
            const int i=local_index[root];
            if (i<0) untouched_mass+=mass[root]*mass[root];
            else window_mass[i]=mass[root];
            mass[root]=0;
        }
        seen.assign(adjacency.size(),0);
        epoch=0;
        open=initial;
    }

    bool joins_without(int e) {
        const auto [a,b]=edge[e];
        return traverse(a,b,e).first;
    }

    double cross_mass_if_separate(int e) {
        const auto [a,b]=edge[e];
        const auto [joined,left]=traverse(a,b,e);
        if (joined || !left) return 0;
        const double right=traverse(b,-1,e).second;
        return 2*left*right;
    }

    double connected_window_mass() const {
        Components dynamic(adjacency.size());
        dynamic.reset();
        for (int i=0; i<int(edge.size()); ++i) if (open[i]) dynamic.join(edge[i].first,edge[i].second);
        std::vector<double> weight(adjacency.size());
        for (int v=0; v<int(adjacency.size()); ++v) weight[dynamic.root(v)]+=window_mass[v];
        double total=untouched_mass;
        for (double x : weight) total+=x*x;
        return total;
    }

    std::vector<std::uint8_t> open;

private:
    Components frozen;
    std::vector<int> local_index;
    std::vector<double> mass;
    std::vector<int> touched;
    std::vector<std::pair<int,int>> edge;
    std::vector<std::vector<std::pair<int,int>>> adjacency;
    std::vector<double> window_mass;
    std::vector<int> seen,queue;
    int epoch=0;
    double untouched_mass=0;

    int intern(int root) {
        int& i=local_index[root];
        if (i>=0) return i;
        i=adjacency.size();
        adjacency.emplace_back();
        window_mass.push_back(0);
        return i;
    }

    std::pair<bool,double> traverse(int a,int b,int excluded) {
        if (a==b) return {true,0};
        ++epoch;
        seen[a]=epoch;
        queue.clear();
        queue.push_back(a);
        double total=0;
        for (std::size_t k=0; k<queue.size(); ++k) {
            const int v=queue[k];
            total+=window_mass[v];
            for (const auto& [u,q] : adjacency[v]) {
                if (q==excluded || !open[q] || seen[u]==epoch) continue;
                if (u==b) return {true,0};
                seen[u]=epoch;
                queue.push_back(u);
            }
        }
        return {false,total};
    }
};

class Batch {
public:
    Batch(const Graph& graph,const Bonds& bonds,double seam,Word seed)
        : g(graph),bonds(bonds),coins(seed),upper(g.n),lower(g.n),contacts(g.n),incident(g.n),which(g.edges.size(),-1) {
        for (const auto& w : g.windows) marks.insert(marks.end(),w.begin(),w.end());
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [u,v]=g.edges[e];
            incident[u][2*(e%3)]=e;
            incident[v][2*(e%3)+1]=e;
        }
        const std::array<double,2> J{beta,seam};
        for (int k=0; k<2; ++k) { p[k]=-std::expm1(-2*J[k]); t[k]=std::tanh(J[k]); }
    }

    Result run(const Odd& red,const Snapshot& blue,bool audit) {
        select(red);
        std::vector<std::uint8_t> opening(selected.size());
        for (int e : blue.open) if (which[e]>=0) opening[which[e]]=1;
        upper.prepare(g,marks,blue,nullptr,selected,which,opening);
        lower.prepare(g,marks,blue,&red,selected,which,opening);
        const auto original=measure();
        if (std::abs(original[0]-blue.mass)>2e-12) throw std::logic_error("contracted initial upper FK window mass does not match its frame");
        double derivative=0;
        int active_gradient=0,discordant=0;
        for (int i=0; i<int(selected.size()); ++i) {
            if (!upper.joins_without(i)) continue;
            const double cross=lower.cross_mass_if_separate(i);
            if (!cross) continue;
            const int k=bonds.kind[selected[i]];
            derivative+=(p[k]-t[k])*cross;
            ++active_gradient;
        }
        auto early=original;
        for (int i=0; i<int(selected.size()); ++i) {
            const bool a=upper.joins_without(i),b=lower.joins_without(i);
            if (b && !a) throw std::logic_error("the reached lower conditional connectivity escaped the upper graph");
            discordant+=a && !b;
            const auto type=bonds.kind[selected[i]];
            const double u=uniform(coins);
            upper.open[i]=u<(a ? p[type] : t[type]);
            lower.open[i]=u<(b ? p[type] : t[type]);
            if (lower.open[i]>upper.open[i]) throw std::logic_error("shared FK heat baths did not preserve subgraph order");
            if (i+1==checkpoint) early=measure();
        }
        const auto last=measure();
        if (selected.size()<checkpoint) early=last;
        if (audit) {
            if (std::abs(brute(blue,nullptr,upper.open)-last[0])>2e-12 ||
                    std::abs(brute(blue,&red,lower.open)-last[1])>2e-12)
                throw std::logic_error("contracted reached window mass differs from recomputation on the full physical graph");
        }
        return {1,original[0],original[1],early[0],early[1],last[0],last[1],double(selected.size()),
                derivative,double(active_gradient),double(discordant)};
    }

private:
    const Graph& g;
    const Bonds& bonds;
    Rng coins;
    Quotient upper,lower;
    std::vector<std::uint8_t> contacts;
    std::vector<std::array<int,6>> incident;
    std::vector<int> which,shell,selected;
    std::array<double,2> p,t;
    Window marks;

    void select(const Odd& red) {
        for (int v : shell) contacts[v]=0;
        shell.clear();
        for (std::size_t k=0; k<red.vertices.size(); ++k) {
            for (Word bits=red.vertices[k]; bits; bits&=bits-1) {
                const int v=k*64+std::countr_zero(bits);
                for (int e : incident[v]) {
                    const auto [a,b]=g.edges[e];
                    const int u=a^b^v;
                    if (!red.contains(u) && contacts[u]++==0) shell.push_back(u);
                }
            }
        }
        for (int e : selected) which[e]=-1;
        selected.clear();
        for (int v : shell) for (int e : incident[v]) {
            const auto [a,b]=g.edges[e];
            const int u=a^b^v;
            if (!red.contains(u) && (contacts[u]==0 || v<u)) selected.push_back(e);
        }
        const auto order=[&](int e) {
            const auto [a,b]=g.edges[e];
            return std::pair{-(contacts[a]+contacts[b]),e};
        };
        const auto less=[&](int a,int b) { return order(a)<order(b); };
        if (selected.size()>edge_limit) {
            std::partial_sort(selected.begin(),selected.begin()+edge_limit,selected.end(),less);
            selected.resize(edge_limit);
        } else std::sort(selected.begin(),selected.end(),less);
        for (int i=0; i<int(selected.size()); ++i) which[selected[i]]=i;
    }

    std::array<double,2> measure() const {
        const double a=upper.connected_window_mass(),b=lower.connected_window_mass();
        if (b>a+2e-12) throw std::logic_error("physical lower connection exceeds the paired upper connection");
        return {a,std::min(a,b)};
    }

    double brute(const Snapshot& blue,const Odd* removed,const std::vector<std::uint8_t>& active) const {
        Components dsu(g.n);
        dsu.reset();
        for (int e : blue.open) if (which[e]<0) {
            const auto [u,v]=g.edges[e];
            if (!removed || (!removed->contains(u) && !removed->contains(v))) dsu.join(u,v);
        }
        for (int i=0; i<int(selected.size()); ++i) if (active[i]) {
            const auto [u,v]=g.edges[selected[i]];
            dsu.join(u,v);
        }
        std::vector<double> mass(g.n);
        for (const auto& [v,w] : marks) mass[dsu.root(v)]+=w;
        double score=0;
        for (double x : mass) score+=x*x;
        return score;
    }
};

void measure(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pair,Batch& batch,std::ostream& out) {
    const int kept=snapshots[0].size();
    bool audit=true;
    for (int s : shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Snapshot*,3> x{&snapshots[0][i],&snapshots[1][(i+s)%kept],&snapshots[2][(i+2*s)%kept]};
        write(out,std::array{x[0]->mass,x[1]->mass,x[2]->mass});
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=x[a]->root;
            const auto& first=x[b]->root;
            const bool hit=first.first==first.second ? red.contains(first.first) : pair.read(red,first)[0];
            if (!hit) { write(out,Result{}); continue; }
            write(out,batch.run(red,*x[3-a-b],audit));
            audit=false;
        }
    }
}

} // namespace native_bypass_wide_root_heatbath

int main(int argc,char** argv) {
    using namespace native_bypass_wide_root_heatbath;
    try {
        if (argc!=13) throw std::invalid_argument("expected geometry, six archived seeds, a shared heat-bath seed and an output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=shifts.back() || burn<0)
            throw std::invalid_argument("invalid wide-window replay geometry or original settings");
        const Graph g=window_host(L,R);
        const double seam=std::pow(double(L),-.75);
        const Bonds bonds(g,L,seam);
        PairTest pairs(g);
        Batch batch(g,bonds,seam,std::stoull(argv[11]));
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j) snapshots[j]=archive(g,bonds,pairs,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[12],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        measure(snapshots,pairs,batch,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

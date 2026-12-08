// Parallel transmission by physically disjoint one- or two-edge reservoirs.
#include "native-four-bridge-replay.inc"

namespace native_four_parallel_port {

using namespace native_four_bridge_forest;

struct Totals {
    Value mass{}, exterior{}, spin{};
    void add(const Value& w,double p,double t) {
        const double ext=p*(1-p)*t/(1+p*t), physical=(1-p*p)*t/(1+p*t);
        for (int q=0; q<2; ++q) {
            mass[q]+=w[q];
            exterior[q]+=w[q]*ext;
            spin[q]+=w[q]*physical;
        }
    }
    void write_to(std::ostream& out) const {
        write(out,mass);
        write(out,exterior);
        write(out,spin);
    }
};

struct Witness {
    int a,b,level,left_gate,right_gate;
    double rate;
};

class Probe {
public:
    Probe(const Graph& graph,const Bonds& bonds,int side,bool allow_two)
        : g(graph), bonds(bonds), side(side), n_levels(std::bit_width(unsigned(side))-2), allow_two(allow_two),
          opened(g.n), forest(g.n), mapped(g.n,-1), near(g.n), rho(n_levels), labels(n_levels), wire_index(g.n,-1) {
        const double seam=std::pow(double(side),-.75);
        rate={std::tanh(beta),std::tanh(seam)};
    }

    void read(const Trial& trial,const Bits& red,const Bits& blue,std::ostream& out) {
        reveal(trial.root,red,blue);
        prepare_tree(trial.root,trial.j);
        prepare_wires();
        write(out,tree_mass());
        Totals direct;
        int direct_pairs=0;
        for (const auto& [root,sites] : marked) {
            for (std::size_t i=0; i<sites.size(); ++i) for (std::size_t j=i+1; j<sites.size(); ++j) {
                const int a=sites[i],b=sites[j];
                const auto w=cross(a,b);
                if (w[0]<=0) continue;
                ++direct_pairs;
                direct.add(w,path_rate(a,b),1.);
            }
        }
        direct.write_to(out);
        write(out,std::array{double(reserve),double(edges.size()),double(direct_pairs),double(rounds)});

        enumerate(marked,true);
#ifdef NATIVE_FOUR_PORT_AUDIT
        PathDiagnostics one{},two{};
        write_group(out,false,&one);
        write_group(out,allow_two,&two);
        write(out,one);
        write(out,two);
        std::map<int,std::vector<int>> geometric;
        for (int i=0; i<int(physical_root.size()); ++i) {
            const int k=wire_index[physical_root[i]];
            if (k>=0 && wire_tree[k].size()>=2) geometric[labels.back()[i]].push_back(i);
        }
        enumerate(geometric,false);
        report_strong(out,false);
        report_strong(out,allow_two);
#else
        write_group(out,false);
        write_group(out,allow_two);
#endif
    }

private:
    using PathDiagnostics=std::array<double,24>; // Two masks, four regions, count/p=0/p<.01.

    void enumerate(const std::map<int,std::vector<int>>& groups,bool require_mass) {
        witnesses.clear();
        for (int i=0; i<int(edges.size()); ++i) {
            const Link& e=edges[i];
            add_reservoir(groups,require_mass,e.a,e.b,i,-1,e.p);
        }
        if (allow_two) for (int middle=0; middle<int(adj.size()); ++middle) {
            eligible.clear();
            for (const auto& leg : adj[middle]) {
                const int a=leg.first, group=labels.back()[a];
                const auto found=groups.find(group);
                if (found!=groups.end() && (found->second.size()>1 || found->second.front()!=a)) eligible.push_back(leg);
            }
            for (std::size_t i=0; i<eligible.size(); ++i) for (std::size_t j=i+1; j<eligible.size(); ++j) {
                const auto [a,e]=eligible[i];
                const auto [b,f]=eligible[j];
                add_reservoir(groups,require_mass,a,b,std::min(e,f),std::max(e,f),edges[e].p*edges[f].p);
            }
        }
    }
    struct Link { int a,b; double p; };
    using Pair=std::pair<int,int>;
    struct Frame { int v; std::size_t next; };
    const Graph& g;
    const Bonds& bonds;
    int side,n_levels;
    bool allow_two;
    Components opened,forest;
    std::array<double,2> rate{};
    int reserve=0,rounds=0;
    std::vector<int> mapped,physical_root,boundary,unused,kept,query;
    std::vector<bool> near;
    std::vector<std::vector<int>> rho,labels;
    std::vector<Link> edges;
    std::vector<Mass> mass;
    std::vector<std::vector<Edge>> adj;
    std::vector<int> preorder,tin,tout,depth,parent,component,edge_child;
    std::vector<double> log_product;
    std::vector<Frame> stack;
    std::vector<Edge> eligible;
    std::map<int,std::vector<int>> marked;
    std::map<Pair,std::vector<Witness>> witnesses;
    std::vector<int> wire_index,wire_roots,wire_parent,wire_gate,wire_depth,wire_in,wire_out;
    std::vector<std::vector<Edge>> wire_tree;

    int release_level(int a,int b) const {
        const int diff=(a/(side*side)^b/(side*side))|((a/side)%side^(b/side)%side)|(a%side^b%side);
        return std::max(0,int(std::bit_width(unsigned(diff)))-2);
    }

    void reveal(const Odd& S,const Bits& red,const Bits& blue) {
        opened.reset();
        for (int v : boundary) near[v]=false;
        boundary.clear();
        unused.clear();
        for (auto& batch : rho) batch.clear();
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const bool first=S.contains(a),second=S.contains(b);
            if (first||second) {
                if (contains(blue,e)) rho[release_level(a,b)].push_back(e);
                if (first!=second) {
                    const int v=first?b:a;
                    if (!near[v]) {
                        near[v]=true;
                        boundary.push_back(v);
                    }
                }
            } else if ((a/(side*side))%2==0 && b-a==side*side) {
                unused.push_back(e);
            } else if (contains(red,e)) opened.join(a,b);
        }
        reserve=int(unused.size());
        rounds=0;
        for (;;) {
            forest.reset();
            kept.clear();
            query.clear();
            for (int e : unused) {
                const auto [a,b]=g.edges[e];
                (forest.join(opened.root(a),opened.root(b)) ? kept : query).push_back(e);
            }
            if (query.empty()) break;
            // Until a physical edge is in the complement, its archive state is unread.
            for (int e : query) if (contains(red,e)) opened.join(g.edges[e].first,g.edges[e].second);
            unused.swap(kept);
            ++rounds;
        }
    }

    int node(int v) {
        const int r=opened.root(v);
        int& i=mapped[r];
        if (i<0) {
            i=int(physical_root.size());
            physical_root.push_back(r);
            mass.push_back({});
        }
        return i;
    }

    void prepare_tree(const Odd& S,int partner) {
        for (int r : physical_root) mapped[r]=-1;
        physical_root.clear();
        mass.clear();
        edges.clear();
        for (int e : unused) {
            const auto [a,b]=g.edges[e];
            edges.push_back({node(a),node(b),rate[bonds.kind[e]]});
        }
        int k=0;
        for (int j=1; j<4; ++j) if (j!=partner) {
            for (const auto& [v,w] : g.windows[j]) if (!S.contains(v)) {
                auto& m=mass[node(v)];
                m[k]+=w;
                if (!near[v]) m[k+2]+=w;
            }
            ++k;
        }
#ifdef NATIVE_FOUR_PORT_AUDIT
        for (const auto& batch : rho) for (int e : batch) {
            const auto [a,b]=g.edges[e];
            if (!S.contains(a)) node(a);
            if (!S.contains(b)) node(b);
        }
#endif
        const int n=int(physical_root.size());
        adj.assign(n,{});
        for (int e=0; e<int(edges.size()); ++e) {
            const auto& link=edges[e];
            adj[link.a].emplace_back(link.b,e);
            adj[link.b].emplace_back(link.a,e);
        }
        parent.assign(n,-2);
        depth.assign(n,0);
        component.resize(n);
        log_product.assign(n,0.);
        tin.resize(n);
        tout.resize(n);
        edge_child.resize(edges.size());
        preorder.clear();
        for (int r=0; r<n; ++r) if (parent[r]==-2) {
            parent[r]=-1;
            component[r]=r;
            tin[r]=int(preorder.size());
            preorder.push_back(r);
            stack.assign(1,Frame{r,0});
            while (!stack.empty()) {
                const int a=stack.back().v;
                auto& next=stack.back().next;
                if (next==adj[a].size()) {
                    tout[a]=int(preorder.size());
                    stack.pop_back();
                    continue;
                }
                const auto [b,e]=adj[a][next++];
                if (b==parent[a]) continue;
                if (parent[b]!=-2) throw std::logic_error("blind reveal ended with a cycle");
                parent[b]=a;
                edge_child[e]=b;
                component[b]=r;
                depth[b]=depth[a]+1;
                log_product[b]=log_product[a]+std::log(edges[e].p);
                tin[b]=int(preorder.size());
                preorder.push_back(b);
                stack.push_back({b,0});
            }
        }
    }

    void prepare_wires() {
        Components upper=opened;
        const int n=int(physical_root.size());
        for (int v : wire_roots) wire_index[v]=-1;
        wire_tree.clear();
        wire_roots.clear();
        auto wire_node=[&](int v) {
            int& i=wire_index[v];
            if (i<0) {
                i=int(wire_roots.size());
                wire_roots.push_back(v);
                wire_tree.emplace_back();
            }
            return i;
        };
        for (int j=0; j<n_levels; ++j) {
            for (int e : rho[j]) {
                const auto [u,v]=g.edges[e];
                if (!upper.join(u,v)) continue;
                const int a=wire_node(opened.root(u)),b=wire_node(opened.root(v));
                wire_tree[a].emplace_back(b,e);
                wire_tree[b].emplace_back(a,e);
            }
            labels[j].resize(n);
            for (int a=0; a<n; ++a) labels[j][a]=upper.root(physical_root[a]);
        }
        marked.clear();
        for (int v=0; v<n; ++v) if (mass[v][0]>0||mass[v][1]>0)
            marked[labels.back()[v]].push_back(v);
        const int m=int(wire_tree.size());
        wire_parent.assign(m,-2);
        wire_gate.assign(m,-1);
        wire_depth.assign(m,0);
        wire_in.resize(m);
        wire_out.resize(m);
        int clock=0;
        for (int r=0; r<m; ++r) if (wire_parent[r]==-2) {
            wire_parent[r]=-1;
            wire_in[r]=clock++;
            stack.assign(1,Frame{r,0});
            while (!stack.empty()) {
                const int a=stack.back().v;
                auto& next=stack.back().next;
                if (next==wire_tree[a].size()) {
                    wire_out[a]=clock;
                    stack.pop_back();
                    continue;
                }
                const auto [b,e]=wire_tree[a][next++];
                if (b==wire_parent[a]) continue;
                wire_parent[b]=a;
                wire_gate[b]=e;
                wire_depth[b]=wire_depth[a]+1;
                wire_in[b]=clock++;
                stack.push_back({b,0});
            }
        }
    }

    int first_gate(int u,int tail) const {
        const int a=wire_index[physical_root[u]];
        int b=wire_index[physical_root[tail]];
        if (a<0||b<0||a==b) throw std::logic_error("a red connection has no witness path");
        if (wire_in[b]<wire_in[a] || wire_in[b]>=wire_out[a]) return wire_gate[a];
        while (wire_depth[b]>wire_depth[a]+1) b=wire_parent[b];
        return wire_gate[b];
    }

    static Value cross(const Mass& a,const Mass& b) {
        return {a[0]*b[1]+a[1]*b[0],a[2]*b[3]+a[3]*b[2]};
    }

    Value cross(int a,int b) const { return cross(mass[a],mass[b]); }

    Value tree_mass() const {
        auto down=mass;
        Value total{};
        std::vector<int> parent_edge(physical_root.size(),-1);
        for (int i=0; i<int(edges.size()); ++i) parent_edge[edge_child[i]]=i;
        for (auto i=preorder.rbegin(); i!=preorder.rend(); ++i) {
            const int a=*i,b=parent[a];
            total[0]+=mass[a][0]*mass[a][1];
            total[1]+=mass[a][2]*mass[a][3];
            if (b<0) continue;
            const double p=edges[parent_edge[a]].p;
            const auto weight=cross(down[a],down[b]);
            for (int q=0; q<2; ++q) total[q]+=p*weight[q];
            for (int q=0; q<4; ++q) down[b][q]+=p*down[a][q];
        }
        return total;
    }

    bool on_path(int e,int a,int b) const {
        if (component[a]!=component[b]) return false;
        const int c=edge_child[e];
        const auto below=[&](int v) { return tin[c]<=tin[v]&&tin[v]<tout[c]; };
        return below(a)!=below(b);
    }

    double path_rate(int a,int b) const {
        if (component[a]!=component[b]) return 0.;
        int x=a,y=b;
        while (depth[x]>depth[y]) x=parent[x];
        while (depth[y]>depth[x]) y=parent[y];
        while (x!=y) {
            x=parent[x];
            y=parent[y];
        }
        return std::exp(log_product[a]+log_product[b]-2*log_product[x]);
    }

    void add_reservoir(const std::map<int,std::vector<int>>& groups,bool require_mass,
                       int a,int b,int first,int second,double transmission) {
        const int ar=labels.back()[a],br=labels.back()[b];
        if (ar==br) return;
        const auto left=groups.find(ar),right=groups.find(br);
        if (left==groups.end()||right==groups.end()) return;
        for (int u : left->second) {
            if (u==a) continue;
            for (int v : right->second) {
                if (v==b || (require_mass && cross(u,v)[0]<=0) || on_path(first,u,v) ||
                    (second>=0 && on_path(second,u,v))) continue;
                int j=0;
                while (labels[j][u]!=labels[j][a] || labels[j][v]!=labels[j][b]) ++j;
                int left_gate=first_gate(u,a),right_gate=first_gate(v,b);
                if (left_gate<0 || right_gate<0) throw std::logic_error("a witness lacks its initial red gate");
                if (u>v) std::swap(left_gate,right_gate);
                witnesses[{std::min(u,v),std::max(u,v)}].push_back({first,second,j,left_gate,right_gate,transmission});
            }
        }
    }

    void write_group(std::ostream& out,bool with_long,PathDiagnostics* diagnostic=nullptr) {
        std::array<Totals,5> totals; // all, one, multi, two release layers, two edge-disjoint red witness paths
        std::array<int,7> pair_counts{}; // all, one, multi, layers, maximal channels/layers, red-disjoint
        std::array<int,5> channel_level{},pair_level_count{};
        std::vector<int> seen_edge(edges.size(),-1);
        std::vector<Witness> chosen;
        int pair_clock=0;
        for (auto& [pair,available] : witnesses) {
            const auto [u,v]=pair;
            std::sort(available.begin(),available.end(),[](const Witness& a,const Witness& b) {
                if ((a.b<0)!=(b.b<0)) return a.b<0;
                if (a.rate!=b.rate) return a.rate>b.rate;
                return std::pair{a.a,a.b}<std::pair{b.a,b.b};
            });
            std::uint8_t layers=0;
            int channels=0;
            double strength=0.;
            chosen.clear();
            ++pair_clock;
            for (const auto& w : available) {
                if (!with_long && w.b>=0) break;
                if (seen_edge[w.a]==pair_clock || (w.b>=0&&seen_edge[w.b]==pair_clock)) continue;
                seen_edge[w.a]=pair_clock;
                if (w.b>=0) seen_edge[w.b]=pair_clock;
                ++channels;
                ++channel_level[w.level];
                layers|=std::uint8_t(1u<<w.level);
                strength+=std::atanh(w.rate);
                chosen.push_back(w);
            }
            if (!channels) continue;
            const int n_layers=std::popcount(layers);
            const auto w=cross(u,v);
            const double p=path_rate(u,v),t=std::tanh(strength);
            totals[0].add(w,p,t);
            totals[channels==1 ? 1 : 2].add(w,p,t);
            if (n_layers>=2) totals[3].add(w,p,t);
            if (diagnostic) for (int q=0; q<2; ++q) if (w[q]>0) {
                auto count=[&](int i) {
                    const int a=(q*4+i)*3;
                    ++(*diagnostic)[a];
                    (*diagnostic)[a+1]+=component[u]!=component[v];
                    (*diagnostic)[a+2]+=p<.01;
                };
                count(0);
                count(channels==1 ? 1 : 2);
                if (n_layers>=2) count(3);
            }
            ++pair_counts[0];
            ++pair_counts[channels==1?1:2];
            pair_counts[3]+=n_layers>=2;
            pair_counts[4]=std::max(pair_counts[4],channels);
            pair_counts[5]=std::max(pair_counts[5],n_layers);
            ++pair_level_count[n_layers-1];
            double disjoint_strength=0.;
            for (std::size_t i=0; i<chosen.size(); ++i) for (std::size_t j=i+1; j<chosen.size(); ++j) {
                const auto& a=chosen[i];
                const auto& b=chosen[j];
                if (a.left_gate!=b.left_gate && a.right_gate!=b.right_gate)
                    disjoint_strength=std::max(disjoint_strength,std::atanh(a.rate)+std::atanh(b.rate));
            }
            if (disjoint_strength>0) {
                ++pair_counts[6];
                totals[4].add(w,p,std::tanh(disjoint_strength));
            }
        }
        for (const auto& group : totals) group.write_to(out);
        for (int c : pair_counts) write(out,std::array{double(c)});
        for (int c : channel_level) write(out,std::array{double(c)});
        for (int c : pair_level_count) write(out,std::array{double(c)});
    }

#ifdef NATIVE_FOUR_PORT_AUDIT
    void report_strong(std::ostream& out,bool with_long) const {
        Totals sum;
        std::array<double,9> counts{}; // Geometry/root-exterior/far, each split by count, p=0, p<.01.
        for (const auto& [pair,available] : witnesses) {
            double strength=0.;
            for (std::size_t i=0; i<available.size(); ++i) {
                const auto& a=available[i];
                if (!with_long && a.b>=0) continue;
                for (std::size_t j=i+1; j<available.size(); ++j) {
                    const auto& b=available[j];
                    if ((!with_long && b.b>=0) || a.level==b.level || a.left_gate==b.left_gate || a.right_gate==b.right_gate)
                        continue;
                    if (a.a==b.a || a.a==b.b || a.b==b.a || (a.b>=0 && a.b==b.b)) continue;
                    strength=std::max(strength,std::atanh(a.rate)+std::atanh(b.rate));
                }
            }
            if (strength<=0) continue;
            const auto [u,v]=pair;
            const auto w=cross(u,v);
            const double p=path_rate(u,v);
            for (int q=0; q<3; ++q) if (q==0 || w[q-1]>0) {
                ++counts[q*3];
                counts[3*q+1]+=component[u]!=component[v];
                counts[3*q+2]+=p<.01;
            }
            sum.add(w,p,std::tanh(strength));
        }
        sum.write_to(out);
        write(out,counts);
    }
#endif
};

} // namespace native_four_parallel_port

int main(int argc,char** argv) {
    using namespace native_four_parallel_port;
    try {
        if (argc!=10) throw std::invalid_argument("expected L, burn, kept, three chain seeds, plan, output and reservoir length");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]),length=std::stoi(argv[9]);
        if ((side!=16&&side!=32&&side!=64)||(length!=1&&length!=2)) throw std::invalid_argument("unrecognized scale or path length");
        const std::array<Word,3> seeds{std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[6])};
        std::ifstream plan(argv[7]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> rows(n);
        for (auto& row : rows) {
            plan>>row.a>>row.t>>row.j>>row.b>>row.u>>row.endpoint_seed>>row.parity_seed;
            if (row.a==row.b||row.j<1||row.j>3) throw std::logic_error("invalid original magnetic source pair");
        }
        const Graph graph=window_host(side,side/2);
        const Bonds bonds(graph,side,std::pow(double(side),-.75));
        const auto frames=replay(graph,bonds,burn,kept,seeds,rows);
        Probe probe(graph,bonds,side,length==2);
        std::ofstream out(argv[8],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (const auto& row : rows) {
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            probe.read(row,frames[row.a][row.t],frames[row.b][row.u],out);
        }
    } catch (const std::exception& failure) {
        std::cerr<<failure.what()<<'\n';
        return 1;
    }
}

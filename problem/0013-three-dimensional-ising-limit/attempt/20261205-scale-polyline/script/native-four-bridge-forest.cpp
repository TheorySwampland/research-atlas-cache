// Adaptive exterior edge revelation and exact path products on the remaining forest.
#include "native-root-overlap-gate-lib.inc"
#include "native-ordered-core-lib.inc"

#include <bit>
#include <map>

namespace native_four_bridge_forest {

using namespace native_root_overlap_gate;
using native_ordered_core::PairSampler;
using Bits=std::vector<Word>;
using Mass=std::array<double,4>; // g, h, g far, h far
using Value=std::array<double,2>;

Bits snapshot(const FKChain& frame,int edges) {
    Bits bits((edges+63)/64);
    for (int e : frame.tree) bits[e/64]|=Word{1}<<(e%64);
    for (int e : frame.non_tree) bits[e/64]|=Word{1}<<(e%64);
    return bits;
}

bool contains(const Bits& bits,int edge) { return (bits[edge/64]>>(edge%64))&1; }

struct Trial {
    int a=0,t=0,j=0,b=0,u=0;
    Word endpoint_seed=0,parity_seed=0;
    double mass=0;
    Odd root;
};

using Frames=std::array<std::vector<Bits>,3>;

Frames replay(const Graph& g,const Bonds& bonds,int burn,int kept,const std::array<Word,3>& seeds,
              std::vector<Trial>& rows) {
    Frames frames;
    PairTest test(g);
    PairSampler sampler(g);
    Parity parity(g.n,g.edges);
    for (int a=0; a<3; ++a) {
        frames[a].resize(kept);
        std::vector<std::vector<Trial*>> reds(kept);
        std::vector<bool> capture(kept);
        for (auto& row : rows) {
            if (row.a==a) {
                reds.at(row.t).push_back(&row);
                capture.at(row.t)=true;
            }
            if (row.b==a) capture.at(row.u)=true;
        }
        SoftFK chain(g,bonds,seeds[a]);
        FKChain frame(g,beta,0);
        for (int i=0; i<burn; ++i) chain.sweep(frame);
        for (int i=0; i<kept; ++i) {
            chain.sweep(frame);
            if (!reds[i].empty()) sampler.load(frame);
            for (auto* row : reds[i]) {
                const auto ends=sampler.draw(row->j,row->endpoint_seed);
                row->mass=ends.mass;
                Rng parity_coins(row->parity_seed);
                parity.sample(frame.tree,frame.non_tree,ends.first,ends.second,parity_coins);
                test.fill(row->root,ends,parity.odd);
            }
            if (capture[i]) frames[a][i]=snapshot(frame,int(g.edges.size()));
        }
    }
    return frames;
}

class ForestReadout {
public:
    static constexpr int width=17;

    ForestReadout(const Graph& graph,const Bonds& bonds,int side,double seam)
        : g(graph), bonds(bonds), side(side), open(graph.n), skeleton(graph.n), near(graph.n),
          revealed(graph.edges.size()), node_index(graph.n,-1) {
        base_rate={std::tanh(beta),std::tanh(seam)};
    }

    std::array<double,width> read(const Trial& trial,const Bits& red,const Bits& blue) {
        const auto& S=trial.root;
        mark_boundary(S);
        open.reset();
        std::fill(revealed.begin(),revealed.end(),false);
        pending.clear();
        rho.clear();
        // The blue archive is queried only after finding a physically incident edge.
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            if (S.contains(a) || S.contains(b)) {
                if (contains(blue,e)) rho.push_back(e);
            } else if (near[a] || near[b]) {
                pending.push_back(e);
            } else {
                reveal(red,e);
            }
        }
        const int reserved=int(pending.size());
        const int rounds=expose_cycles(red);
        Components upper=open;
        for (int e : rho) {
            const auto [a,b]=g.edges[e];
            upper.join(a,b);
        }
        build_tree(S,trial.j,upper);

        std::vector<double> p;
        p.reserve(tree.size());
        for (const auto& edge : tree) p.push_back(edge.rate);
        const Value before=evaluate(p);
        std::vector<double> all=p, ranked=p, fixed=p;
        std::map<int,std::vector<int>> batches;
        int permitted=0,used=0;
        for (int i=0; i<int(tree.size()); ++i) if (tree[i].licensed) {
            ++permitted;
            all[i]=enhance(p[i]);
            batches[box(tree[i].edge)].push_back(i);
        }
        for (const auto& [key,edges] : batches) {
            const int budget=int(edges.size())/2;
            if (!budget) continue;
            used+=budget;
            evaluate(ranked);
            auto order=edges;
            std::sort(order.begin(),order.end(),[&](int a,int b) {
                const double x=(all[a]-p[a])*sensitivity[a][1],y=(all[b]-p[b])*sensitivity[b][1];
                return x==y ? a<b : x>y;
            });
            for (int j=0; j<budget; ++j) {
                ranked[order[j]]=all[order[j]];
                fixed[edges[j]]=all[edges[j]];
            }
        }
        const Value after=evaluate(all), with_priority=evaluate(ranked), without_priority=evaluate(fixed);
        for (int q=0; q<2; ++q) {
            if (with_priority[q]+2e-13<before[q] || without_priority[q]+2e-13<before[q] ||
                with_priority[q]>after[q]+2e-13 || without_priority[q]>after[q]+2e-13)
                throw std::logic_error("a strengthened tree violated FK monotonicity");
        }
        return {before[0],before[1],after[0],after[1],after[0]-before[0],after[1]-before[1],
                with_priority[0]-before[0],with_priority[1]-before[1],
                without_priority[0]-before[0],without_priority[1]-before[1],
                double(reserved),double(reserved-int(pending.size())),double(pending.size()),double(permitted),
                double(used),double(rounds),double(rho.size())};
    }

#ifdef NATIVE_FOUR_MARKED_PATH
    std::array<double,8> marked_paths(const Bits& red) {
        // Obtain these states only after the residual tree and all readouts above are fixed.
        Components upper=open;
        for (int e : rho) upper.join(g.edges[e].first,g.edges[e].second);
        std::vector<int> ids(g.n,-1),occupied;
        std::vector<std::vector<Edge>> quotient;
        auto vertex=[&](int v) {
            const int r=upper.root(roots[v]);
            if (ids[r]<0) {
                ids[r]=int(quotient.size());
                quotient.emplace_back();
            }
            return ids[r];
        };
        for (int e=0; e<int(tree.size()); ++e) if (contains(red,tree[e].edge)) {
            occupied.push_back(e);
            const int a=vertex(tree[e].a),b=vertex(tree[e].b);
            if (a==b) continue; // A self-loop can never be a bridge.
            quotient[a].emplace_back(b,e);
            quotient[b].emplace_back(a,e);
        }
        std::vector<int> seen(quotient.size(),-1),low(quotient.size());
        std::vector<bool> bridge(tree.size());
        int clock=0;
        auto visit=[&](auto&& recurse,int a,int parent_edge) -> void {
            low[a]=seen[a]=clock++;
            for (const auto& [b,e] : quotient[a]) {
                if (e==parent_edge) continue;
                if (seen[b]<0) {
                    recurse(recurse,b,e);
                    bridge[e]=low[b]>seen[a];
                    low[a]=std::min(low[a],low[b]);
                } else low[a]=std::min(low[a],seen[b]);
            }
        };
        for (int v=0; v<int(quotient.size()); ++v) if (seen[v]<0) visit(visit,v,-1);

        Components complete(roots.size()),clean(roots.size());
        complete.reset();
        clean.reset();
        int marked=0;
        for (int e : occupied) {
            const auto& link=tree[e];
            complete.join(link.a,link.b);
            if (bridge[e]) clean.join(link.a,link.b);
            else ++marked;
        }
        auto score=[&](Components& components) {
            std::vector<Mass> weights(roots.size());
            for (int v=0; v<int(roots.size()); ++v) {
                auto& total=weights[components.root(v)];
                for (int q=0; q<4; ++q) total[q]+=mass[v][q];
            }
            Value result{};
            for (const auto& w : weights) {
                result[0]+=w[0]*w[1];
                result[1]+=w[2]*w[3];
            }
            return result;
        };
        const auto all=score(complete),without=score(clean);
        return {all[0],all[1],without[0],without[1],all[0]-without[0],all[1]-without[1],
                double(occupied.size()),double(marked)};
    }
#endif

private:
    struct TreeEdge { int edge,a,b; double rate; bool licensed; };
    const Graph& g;
    const Bonds& bonds;
    int side;
    Components open,skeleton;
    std::array<double,2> base_rate{};
    std::vector<bool> near,revealed;
    std::vector<int> boundary,pending,kept,cycle,rho,node_index,roots,order,parent,parent_edge;
    std::vector<TreeEdge> tree;
    std::vector<std::vector<Edge>> neighbor;
    std::vector<Mass> mass,down,up;
    std::vector<Value> sensitivity;

    static double enhance(double rate) { return 2*rate/(1+rate); }

    int box(int edge) const {
        const auto [a,b]=g.edges[edge];
        const int v=std::min(a,b), blocks=side/4;
        return ((v/(side*side))/4*blocks+((v/side)%side)/4)*blocks+(v%side)/4;
    }

    void mark_boundary(const Odd& S) {
        for (int v : boundary) near[v]=false;
        boundary.clear();
        for (int j=0; j<int(S.vertices.size()); ++j) {
            Word word=S.vertices[j];
            while (word) {
                const int v=64*j+std::countr_zero(word);
                word&=word-1;
                for (int k=0; k<g.degree[v]; ++k) {
                    const int u=g.neighbor[v][k];
                    if (!S.contains(u) && !near[u]) {
                        near[u]=true;
                        boundary.push_back(u);
                    }
                }
            }
        }
    }

    void reveal(const Bits& red,int e) {
        if (revealed[e]) throw std::logic_error("a D edge was queried twice");
        revealed[e]=true;
        if (contains(red,e)) open.join(g.edges[e].first,g.edges[e].second);
    }

    int expose_cycles(const Bits& red) {
        int rounds=0;
        for (;;) {
            skeleton.reset();
            kept.clear();
            cycle.clear();
            // The entire forest is selected without access to the archived pending states.
            for (int e : pending) {
                const auto [a,b]=g.edges[e];
                (skeleton.join(open.root(a),open.root(b)) ? kept : cycle).push_back(e);
            }
            if (cycle.empty()) return rounds;
            for (int e : cycle) reveal(red,e);
            pending.swap(kept);
            ++rounds;
        }
    }

    int node(int v) {
        const int r=open.root(v);
        int& id=node_index[r];
        if (id<0) {
            id=int(roots.size());
            roots.push_back(r);
            mass.push_back({});
        }
        return id;
    }

    void build_tree(const Odd& S,int partner,Components& upper) {
        for (int v : roots) node_index[v]=-1;
        roots.clear();
        mass.clear();
        tree.clear();
        for (int e : pending) {
            if (revealed[e]) throw std::logic_error("a retained bridge was already queried");
            const auto [a,b]=g.edges[e];
            tree.push_back({e,node(a),node(b),base_rate[bonds.kind[e]],upper.root(a)==upper.root(b)});
        }
        int q=0;
        for (int j=1; j<4; ++j) if (j!=partner) {
            for (const auto& [v,w] : g.windows[j]) if (!S.contains(v)) {
                auto& m=mass[node(v)];
                m[q]+=w;
                if (!near[v]) m[q+2]+=w;
            }
            ++q;
        }
        neighbor.assign(roots.size(),{});
        for (int e=0; e<int(tree.size()); ++e) {
            const auto& link=tree[e];
            neighbor[link.a].emplace_back(link.b,e);
            neighbor[link.b].emplace_back(link.a,e);
        }
        order.clear();
        parent.assign(roots.size(),-2);
        parent_edge.assign(roots.size(),-1);
        for (int r=0; r<int(roots.size()); ++r) if (parent[r]==-2) {
            parent[r]=-1;
            std::size_t i=order.size();
            order.push_back(r);
            for (; i<order.size(); ++i) {
                const int a=order[i];
                for (const auto& [b,e] : neighbor[a]) {
                    if (b==parent[a]) continue;
                    if (parent[b]!=-2) throw std::logic_error("the unrevealed graph is not a forest");
                    parent[b]=a;
                    parent_edge[b]=e;
                    order.push_back(b);
                }
            }
        }
    }

    Value evaluate(const std::vector<double>& rates) {
        down=mass;
        up.assign(roots.size(),Mass{});
        sensitivity.assign(tree.size(),Value{});
        for (auto i=order.rbegin(); i!=order.rend(); ++i) {
            const int v=*i,u=parent[v];
            if (u<0) continue;
            const double p=rates[parent_edge[v]];
            for (int q=0; q<4; ++q) down[u][q]+=p*down[v][q];
        }
        Value answer{};
        for (int v : order) {
            const int u=parent[v],e=parent_edge[v];
            if (u>=0) {
                Mass left{};
                const double p=rates[e];
                for (int q=0; q<4; ++q) {
                    left[q]=std::max(0.,down[u][q]-p*down[v][q])+up[u][q];
                    up[v][q]=p*left[q];
                }
                for (int q=0; q<2; ++q)
                    sensitivity[e][q]=left[2*q]*down[v][2*q+1]+left[2*q+1]*down[v][2*q];
            }
            for (int q=0; q<2; ++q) answer[q]+=mass[v][2*q]*(down[v][2*q+1]+up[v][2*q+1]);
        }
        return answer;
    }
};

} // namespace native_four_bridge_forest

int main(int argc,char** argv) {
    using namespace native_four_bridge_forest;
    try {
        if (argc!=9) throw std::invalid_argument("expected L, burn, retained, three seeds, archive plan and output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]);
        if (side!=16 && side!=32 && side!=64) throw std::invalid_argument("unexpected archive lattice size");
        const std::array<Word,3> seeds{std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[6])};
        std::ifstream plan(argv[7]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> rows(n);
        for (auto& row : rows) {
            plan>>row.a>>row.t>>row.j>>row.b>>row.u>>row.endpoint_seed>>row.parity_seed;
            if (row.a==row.b || row.j<1 || row.j>3) throw std::logic_error("invalid original source geometry");
        }
        const Graph graph=window_host(side,side/2);
        const double seam=std::pow(double(side),-.75);
        const Bonds bonds(graph,side,seam);
        const auto frames=replay(graph,bonds,burn,kept,seeds,rows);
        ForestReadout read(graph,bonds,side,seam);
        std::ofstream out(argv[8],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (const auto& row : rows) {
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            write(out,read.read(row,frames[row.a][row.t],frames[row.b][row.u]));
#ifdef NATIVE_FOUR_MARKED_PATH
            write(out,read.marked_paths(frames[row.a][row.t]));
#endif
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

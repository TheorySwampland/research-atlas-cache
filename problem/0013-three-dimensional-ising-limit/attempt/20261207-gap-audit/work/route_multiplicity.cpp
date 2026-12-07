// Reuses the exact physical FK, source and parity draws of the two-edge run.
#define TWO_EDGE_ROUTE_NO_MAIN
#include "two_edge_route.cpp"
#include <unordered_set>
#undef TWO_EDGE_ROUTE_NO_MAIN

int bridge_count(const Layer& layer) {
    int n=0;
    const auto& tree=layer.mandatory;
    for(int u=layer.y;u!=layer.x;u=tree.parent[u]){
        int parent=tree.parent[u];
        if(tree.low[u]>tree.seen[parent])++n;
    }
    return n;
}

struct RouteMark {
    bool compulsory=false;
    double ratio=0;
    vector<std::pair<int,int>> edges;
};
using Scores=std::unordered_map<int,RouteMark>;
Scores active_scores(const Layer& layer,const Cuts& cuts,Components& common,int sep){
    Scores scores;
    for(int u:layer.mandatory.vertices)scores[common.root(u)].compulsory=true;
    int bridges=bridge_count(layer);
    for(const auto& entry:cuts.classes){
        const auto& records=entry.second;
        if(records.size()<2)continue;
        Extent ext[2];
        int counts[2]={0,0};
        for(auto r:records){
            auto [u,v]=layer.s.edges[r.edge];
            ext[r.base].add(doubled_midpoint(u,v,layer.s.width));
            ++counts[r.base];
        }
        if(!counts[0]||!counts[1])continue;
        for(auto r:records){
            if(!layer.s.odd[r.edge])continue;
            auto [u,v]=layer.s.edges[r.edge];
            if(!ext[!r.base].far(doubled_midpoint(u,v,layer.s.width),2*sep))continue;
            double score=double(counts[!r.base])/(1+bridges);
            for(int site:{u,v}){
                auto& old=scores[common.root(site)];
                old.ratio=std::max(old.ratio,score);
                old.edges.emplace_back(r.edge,counts[!r.base]);
            }
        }
    }
    return scores;
}

// For each bridge of the source path in the graph with e closed, the cut
// size J in the full host is a range sum along the ordered bridge chain.
struct ContactScore {
    Mandatory search;
    vector<int> position;
    std::unordered_map<int,double> cache;
    explicit ContactScore(int n):search(n),position(n){}
    double edge_score(Layer& layer,const Adjacency& adj,int e,int expected){
        auto saved=cache.find(e);
        if(saved!=cache.end())return saved->second;
        layer.s.open[e]=0;
        search.trace(layer.s,adj,layer.x,layer.y);
        layer.s.open[e]=1;
        int count=0;
        for(int u=layer.y;u!=layer.x;u=search.parent[u]){
            int p=search.parent[u];
            if(search.low[u]>search.seen[p])position[u]=-(++count);
        }
        vector<int> cuts(count);
        vector<int> delta(count+1,0);
        for(int u=layer.y;u!=layer.x;u=search.parent[u]){
            int p=search.parent[u];
            if(search.low[u]>search.seen[p])cuts[count+position[u]]=search.edge_to_parent[u];
        }
        // Mark only source-path bridge edges. Off-path branches inherit their
        // attachment's segment index even if they contain other local bridges.
        std::unordered_set<int> source_bridges(cuts.begin(),cuts.end());
        position[layer.x]=0;
        for(int u:search.last)if(u!=layer.x){
            position[u]=position[search.parent[u]]+source_bridges.count(search.edge_to_parent[u]);
        }
        for(int u:search.last)for(int k=0;k<adj.degree[u];++k){
            int id=adj.links[u][k];
            auto [x,y]=layer.s.edges[id];
            if(x!=u||!search.seen[y])continue;
            int a=position[x],b=position[y];
            if(a==b)continue;
            if(a>b)std::swap(a,b);
            ++delta[a];--delta[b];
        }
        const auto& orig=layer.mandatory;
        std::unordered_set<int> original;
        for(int u=layer.y;u!=layer.x;u=orig.parent[u]){
            int p=orig.parent[u];
            if(orig.low[u]>orig.seen[p])original.insert(orig.edge_to_parent[u]);
        }
        int running=0,found=0;
        double answer=0;
        for(int j=0;j<count;++j){
            running+=delta[j];
            if(original.count(cuts[j]))continue;
            if(running<2)std::abort();
            answer+=1./(running-1);
            ++found;
        }
        if(found!=expected)std::abort();
        cache.emplace(e,answer);
        return answer;
    }
    double best(Layer& layer,const Adjacency& adj,const RouteMark& mark){
        if(mark.compulsory)return 1e30;
        double z=0;
        for(auto [e,expected]:mark.edges)z=std::max(z,edge_score(layer,adj,e,expected));
        return z;
    }
};

int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w>64||w%8||chain<0||warm<0||steps<1)return 1;
    auto blocks=windows(w,2*w);Points f;
    for(auto& block:blocks)for(auto a:block)f[0].push_back({a.v,a.weight*.5});
    f[1]=f[0];
    Bits seed=0x951e371aa5ULL+6670283ULL*w+2091049ULL*chain;
    Layer a(w,2*w,seed^0x991725a5ULL,chain%2==0),b(w,2*w,seed^0x48cca019ULL,chain%2!=0);
    Adjacency adj(a.s);Cuts ca(adj),cb(adj);Components common(a.s.size);
    vector<char> near(a.s.size);
    for(int i=0;i<warm;++i){a.s.sweep();b.s.sweep();}
    const std::array<double,8> threshold={0.,.03125,.0625,.125,.25,.5,1.,1e20};
    std::array<double,8> sums{},contact_sums{};
    ContactScore za(a.s.size),zb(b.s.size);
    double denominator=0.;
    for(int step=0;step<steps;++step){
        a.trace(f,adj);b.trace(f,adj);common.reset();
        for(size_t e=0;e<a.s.edges.size();++e){
            if(a.s.open[e]&&b.s.open[e]){
                auto [u,v]=a.s.edges[e];common.join(u,v);
            }
        }
        std::fill(near.begin(),near.end(),0);
        const int clearance=(w+15)/16;
        for(int t:{a.x,a.y,b.x,b.y}){
            auto p=coord(t,w);
            for(int dx=1-clearance;dx<clearance;++dx)for(int dy=1-clearance;dy<clearance;++dy){
                int h=clearance-1-std::abs(dx)-std::abs(dy);
                for(int dz=-h;dz<=h;++dz){
                    int x=p[0]+dx,y=p[1]+dy,z=p[2]+dz;
                    if(x>=0&&x<w&&y>=0&&y<w&&z>=0&&z<2*w)
                        near[common.root((z*w+y)*w+x)]=1;
                }
            }
        }
        ca.trace(a);cb.trace(b);
        auto ma=active_scores(a,ca,common,(w+7)/8);
        auto mb=active_scores(b,cb,common,(w+7)/8);
        double best=-1.,best_z=-1.;
        za.cache.clear();zb.cache.clear();
        for(const auto& [u,av]:ma){
            auto it=mb.find(u);
            if(near[u]||it==mb.end())continue;
            const auto& bv=it->second;
            best=std::max(best,std::min(av.compulsory?1e30:av.ratio,bv.compulsory?1e30:bv.ratio));
            best_z=std::max(best_z,std::min(za.best(a,adj,av),zb.best(b,adj,bv)));
        }
        double q=a.q*b.q;denominator+=q;
        for(size_t i=0;i<threshold.size();++i){
            if(best>=threshold[i])sums[i]+=q;
            if(best_z>=threshold[i])contact_sums[i]+=q;
        }
    }
    std::cout<<w<<' '<<chain<<' '<<warm<<' '<<steps<<std::setprecision(16)<<' '<<denominator;
    for(double v:sums)std::cout<<' '<<v;
    for(double v:contact_sums)std::cout<<' '<<v;
    std::cout<<'\n';
}

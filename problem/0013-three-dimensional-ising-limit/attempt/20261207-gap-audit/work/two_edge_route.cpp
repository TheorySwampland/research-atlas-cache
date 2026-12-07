// An edge in a source-separating two-edge cut is forced onto the odd source
// component whenever its affine parity is one. Detect every such edge exactly.
#define DOUBLE_FK_PARITY_NO_MAIN
#include "double_fk_parity.cpp"
#include <set>
#include <unordered_map>

struct Extent {
    std::array<int,3> lo{},hi{};
    bool empty=true;
    void add(const std::array<int,3>& p) {
        if(empty){lo=hi=p;empty=false;return;}
        for(int i=0;i<3;++i){lo[i]=std::min(lo[i],p[i]);hi[i]=std::max(hi[i],p[i]);}
    }
    bool far(const std::array<int,3>& p,int d) const {
        if(empty)return false;
        for(int i=0;i<3;++i)if(p[i]-lo[i]>=d||hi[i]-p[i]>=d)return true;
        return false;
    }
};

std::array<int,3> coord(int u,int w){return {u%w,(u/w)%w,u/(w*w)};}
std::array<int,3> doubled_midpoint(int u,int v,int w){
    auto p=coord(u,w),q=coord(v,w);
    for(int j=0;j<3;++j)p[j]+=q[j];
    return p;
}
struct EdgeRecord { int edge; bool base; };
struct Cuts {
    const Adjacency& adj;
    vector<int> parent,via,idx,order;
    std::map<vector<int>,vector<EdgeRecord>> classes;
    explicit Cuts(const Adjacency& a):adj(a),parent(a.degree.size(),-2),
        via(a.degree.size(),-1),idx(a.degree.size(),-1){}
    void trace(const Layer& l){
        for(int u:order){parent[u]=-2;idx[u]=-1;}
        order.clear();classes.clear();
        if(l.x==l.y)return;
        const auto& s=l.s;
        order.push_back(l.x);parent[l.x]=-1;via[l.x]=-1;idx[l.x]=0;
        for(size_t i=0;i<order.size();++i){
            int u=order[i];
            for(int a=0;a<adj.degree[u];++a){
                int e=adj.links[u][a];if(!s.open[e])continue;
                auto [x,y]=s.edges[e];int v=x+y-u;
                if(parent[v]!=-2)continue;
                parent[v]=u;via[v]=e;idx[v]=int(order.size());order.push_back(v);
            }
        }
        vector<unsigned char> path(order.size(),0);
        for(int v=l.y;v!=l.x;v=parent[v])path[idx[v]]=1;
        vector<std::set<int>> crossing(order.size());
        for(int u:order)for(int a=0;a<adj.degree[u];++a){
            int e=adj.links[u][a];auto [x,y]=s.edges[e];
            if(!s.open[e]||x!=u||via[x]==e||via[y]==e)continue;
            crossing[idx[x]].insert(e);crossing[idx[y]].insert(e);
            classes[{e}].push_back({e,false});
        }
        for(int i=int(order.size())-1;i>0;--i){
            int u=order[i];
            auto& src=crossing[i];
            if(!src.empty())classes[vector<int>(src.begin(),src.end())].push_back({via[u],bool(path[i])});
            auto& dst=crossing[idx[parent[u]]];
            if(dst.size()<src.size())dst.swap(src);
            for(int e:src)if(!dst.insert(e).second)dst.erase(e);
            src.clear();
        }
    }
};
// bit 0 means this site is guaranteed; bit 1 means one affine half-probability
// option; bit 2 means an eligible option is active in the actual parity sample.
using Marks=std::unordered_map<int,unsigned char>;
Marks marks(const Layer& l,const Cuts& cuts,Components& common,int separation){
    Marks result;
    for(int u:l.mandatory.vertices)result[common.root(u)]|=7;
    for(const auto& pair:cuts.classes){
        const auto& records=pair.second;
        if(records.size()<2)continue;
        Extent ext[2];
        for(auto r:records){auto [u,v]=l.s.edges[r.edge];ext[r.base].add(doubled_midpoint(u,v,l.s.width));}
        if(ext[0].empty||ext[1].empty)continue;
        for(auto r:records){
            auto [u,v]=l.s.edges[r.edge];
            if(!ext[!r.base].far(doubled_midpoint(u,v,l.s.width),2*separation))continue;
            unsigned char bits=2|(l.s.odd[r.edge]?4:0);
            result[common.root(u)]|=bits;result[common.root(v)]|=bits;
        }
    }
    return result;
}
struct Credit {double mandatory=0,maximum=0,active=0;};
Credit collect(const Marks& first,const Marks& second,const vector<char>& near){
    Credit c;
    for(const auto& [z,a]:first){
        if(near[z])continue;
        auto it=second.find(z);if(it==second.end())continue;
        int b=it->second;
        if((a&1)&&(b&1))c.mandatory=1;
        c.maximum=std::max(c.maximum,((a&1)?1.:.5)*((b&1)?1.:.5));
        if((a&4)&&(b&4))c.active=1;
    }
    return c;
}
#ifndef TWO_EDGE_ROUTE_NO_MAIN
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w>64||w%8||chain<0||warm<0||steps<1)return 1;
    auto blocks=windows(w,2*w);Points f;
    for(auto& block:blocks)for(auto a:block)f[0].push_back({a.v,a.weight*.5});
    f[1]=f[0];Bits seed=0x951e371aa5ULL+6670283ULL*w+2091049ULL*chain;
    Layer a(w,2*w,seed^0x991725a5ULL,chain%2==0),b(w,2*w,seed^0x48cca019ULL,chain%2!=0);
    Adjacency adj(a.s);Cuts ca(adj),cb(adj);Components common(a.s.size),joined(a.s.size);
    vector<char> endpoints(a.s.size),near(a.s.size);
    for(int i=0;i<warm;++i){a.s.sweep();b.s.sweep();}
    std::array<double,12> sums{};
    for(int step=0;step<steps;++step){
        a.trace(f,adj);b.trace(f,adj);
        common.reset();joined.reset();
        for(size_t e=0;e<a.s.edges.size();++e){
            auto [u,v]=a.s.edges[e];bool both=a.s.open[e]&&b.s.open[e];
            if(both)common.join(u,v);
            if(both||a.s.odd[e]||b.s.odd[e])joined.join(u,v);
        }
        std::fill(endpoints.begin(),endpoints.end(),0);std::fill(near.begin(),near.end(),0);
        const int clearance=(w+15)/16;
        for(int t:{a.x,a.y,b.x,b.y}){
            endpoints[common.root(t)]=1;auto p=coord(t,w);
            for(int dx=1-clearance;dx<clearance;++dx)for(int dy=1-clearance;dy<clearance;++dy){
                int h=clearance-1-std::abs(dx)-std::abs(dy);if(h<0)continue;
                for(int dz=-h;dz<=h;++dz){
                    int x=p[0]+dx,y=p[1]+dy,z=p[2]+dz;
                    if(x>=0&&x<w&&y>=0&&y<w&&z>=0&&z<2*w)near[common.root((z*w+y)*w+x)]=1;
                }
            }
        }
        ca.trace(a);cb.trace(b);double q=a.q*b.q;sums[0]+=q;
        bool connected=joined.root(a.x)==joined.root(b.x);sums[1]+=q*connected;
        for(int j=0;j<2;++j){
            int separation=j?(w+7)/8:0;
            auto ma=marks(a,ca,common,separation),mb=marks(b,cb,common,separation);
            auto internal=collect(ma,mb,endpoints),bulk=collect(ma,mb,near);
            if(internal.active>connected||bulk.active>internal.active)std::abort();
            if(j==0){sums[2]+=q*internal.mandatory;sums[3]+=q*bulk.mandatory;}
            sums[4+4*j]+=q*internal.maximum;sums[5+4*j]+=q*internal.active;
            sums[6+4*j]+=q*bulk.maximum;sums[7+4*j]+=q*bulk.active;
        }
    }
    std::cout<<w<<' '<<chain<<' '<<warm<<' '<<steps<<std::setprecision(16);
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}
#endif

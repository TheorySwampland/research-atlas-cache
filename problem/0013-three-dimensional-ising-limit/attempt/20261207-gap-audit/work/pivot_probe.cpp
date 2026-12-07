// W chain burn-in batches sweeps pilot_VF pilot_VX. Windows from the twin-window geometry.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"
#include <cassert>
#include <string>

using std::vector;
using std::array;
struct Frame { int v; unsigned mask; };

struct Pivots {
    const Geometry& g;
    vector<int> tin,low,parent,roots,touched;
    vector<unsigned char> bond, dir;
    vector<double> xw,sub,apart,largest,second;
    vector<array<double,2>> weight;
    vector<Frame> stack;
    array<int,6> delta;
    vector<array<int,3>> coords;
    vector<unsigned> boxmark;
    unsigned tag=0;
    Pivots(const Geometry& geo):g(geo),tin(g.volume),low(g.volume),parent(g.volume),
        bond(g.volume),xw(g.volume),sub(g.volume),apart(g.volume),largest(g.volume),
        second(g.volume),weight(g.volume),coords(g.volume),boxmark(8*8*16) {
        int w=g.width; delta={-1,1,-w,w,-w*w,w*w};
        for(auto e:g.edges) {
            int dif=e.v-e.u;
            int j=0;
            while(delta[j]!=dif) ++j;
            dir.push_back(j);
        }
        for(auto v:g.sites) if(!v.window) xw[v.id]=v.weight;
        for(int i=0;i<g.volume;++i) coords[i]={i%w,i/w%w,i/(w*w)};
    }
    static void insert(double z,double& a,double& b) {
        if(z>=a) { b=a; a=z; } else if(z>b) b=z;
    }
    void sweep(Chain& chain, Bits threshold) {
        chain.clusters.reset();
        std::fill(bond.begin(),bond.end(),0);
        auto& s=chain.spin;
        auto& dsu=chain.clusters;
        for(size_t j=0;j<g.edges.size();++j) {
            auto [a,b]=g.edges[j];
            if(s[a]!=s[b] || chain.rng()>=threshold) continue;
            bond[a]|=1u<<dir[j]; bond[b]|=1u<<(dir[j]^1); dsu.join(a,b);
        }
        for(int i=0;i<g.volume;++i) if(dsu.parent[i]<0) s[i]=chain.rng()>>63;
        for(int i=0;i<g.volume;++i) if(dsu.parent[i]>=0) s[i]=s[dsu.root(i)];
    }
    // Returns the second-largest fragment mass for every vertex in relevant components.
    vector<std::pair<int,double>> scan(Components& graph,double cutoff,double& vx,double& vf) {
        touched.clear();
        for(auto site:g.sites) {
            int root=graph.root(site.id);
            if(weight[root][0]==0 && weight[root][1]==0) touched.push_back(root);
            weight[root][site.window]+=site.weight;
        }
        std::fill(tin.begin(),tin.end(),0);
        vector<std::pair<int,double>> answers;
        vx=vf=0;
        for(int root:touched) {
            double total=weight[root][0], both=total+weight[root][1];
            vx+=total*total; vf+=both*both; weight[root]={};
            if(total<2*cutoff) continue;
            int timer=0;
            auto start=[&](int v,int p) {
                tin[v]=low[v]=++timer; parent[v]=p; sub[v]=xw[v];
                apart[v]=largest[v]=second[v]=0; stack.push_back({v,bond[v]});
            };
            start(root,-1);
            while(!stack.empty()) {
                auto& fr=stack.back();
                int u=fr.v;
                if(fr.mask) {
                    int k=__builtin_ctz(fr.mask); fr.mask &=fr.mask-1;
                    int v=u+delta[k];
                    if(v==parent[u]) continue;
                    if(!tin[v]) start(v,u); else low[u]=std::min(low[u],tin[v]);
                    continue;
                }
                stack.pop_back();
                double rest=std::max(0.,total-xw[u]-apart[u]);
                insert(rest,largest[u],second[u]);
                if(second[u]>=cutoff) answers.emplace_back(u,second[u]);
                int p=parent[u];
                if(p<0) continue;
                sub[p]+=sub[u]; low[p]=std::min(low[p],low[u]);
                if(low[u]>=tin[p]) {
                    apart[p]+=sub[u]; insert(sub[u],largest[p],second[p]);
                }
            }
        }
        return answers;
    }
    array<double,8> summarize(const vector<std::pair<int,double>>& cand,double threshold) {
        vector<int> vertices; int outside=0;
        array<int,3> lo={g.width,g.width,2*g.width}, hi={-1,-1,-1};
        ++tag; int occupied_boxes=0;
        for(auto [v,m]:cand) if(m>=threshold) {
            vertices.push_back(v); if(xw[v]==0) ++outside;
            const auto& c=coords[v];
            for(int j=0;j<3;++j) {lo[j]=std::min(lo[j],c[j]);hi[j]=std::max(hi[j],c[j]);}
            int box=(c[2]*8/g.width*8+c[1]*8/g.width)*8+c[0]*8/g.width;
            if(boxmark[box]!=tag) { boxmark[box]=tag; ++occupied_boxes; }
        }
        int n=vertices.size();
        if(!n) return {};
        int span=std::max({hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]});
        double energy=n;
        for(int i=0;i<n;++i) for(int j=0;j<i;++j) {
            const auto& a=coords[vertices[i]]; const auto& b=coords[vertices[j]];
            int dist=std::max({abs(a[0]-b[0]),abs(a[1]-b[1]),abs(a[2]-b[2])});
            energy+=2./(1+dist);
        }
        return {1.,double(n),double(outside),double(span)/g.width,double(8*span>=g.width),
                double(occupied_boxes),double(n)*n/energy,double(n)*n};
    }
};

#ifndef PIVOT_NO_MAIN
int main(int argc,char**argv) {
    if(argc!=8) return 1;
    int w=std::stoi(argv[1]),ch=std::stoi(argv[2]),warm=std::stoi(argv[3]),batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    double f=std::stod(argv[6]),x=std::stod(argv[7]);
    if(w<8 || w%8 || ch<0 || warm<0 || batches<1 || steps<1 || f<=0 || x<=0) return 2;
    Geometry g(w); Chain chain(g,g.edges,false,ch%2,12531811ull+41219ull*w+17881ull*ch); Pivots piv(g);
    Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    array<double,4> thresholds={std::sqrt(f)/8,std::sqrt(f)/16,std::sqrt(x)/8,std::sqrt(x)/16};
    for(int i=0;i<warm;++i) chain.sweep(p);
    for(int b=0;b<batches;++b) {
        array<array<double,8>,4> study{}; double sx=0,sf=0;
        for(int j=0;j<steps;++j) {
            piv.sweep(chain,p);
            double vx,vf;
            auto q=piv.scan(chain.clusters,*std::min_element(thresholds.begin(),thresholds.end()),vx,vf);
            for(int k=0;k<4;++k) {
                auto vals=piv.summarize(q,thresholds[k]);
                for(int l=0;l<8;++l) study[k][l]+=vals[l];
            }
            sx+=vx; sf+=vf;
        }
        for(int k=0;k<4;++k) {
            std::cout<<w<<'\t'<<ch<<'\t'<<b<<'\t'<<steps<<'\t'<<k<<'\t'<<std::setprecision(12)
                     <<thresholds[k]<<'\t'<<sf/steps<<'\t'<<sx/steps;
            for(double val:study[k]) std::cout<<'\t'<<val/steps;
            std::cout<<'\n';
        }
    }
}
#endif

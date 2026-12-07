// W chain burn-in batches steps. Spin law fixed and bond activation differentiated.
#define PIVOT_NO_MAIN
#include "pivot_probe.cpp"

struct Activation {
    const Geometry& g;
    Pivots scan;
    vector<double> square;
    bool inner=false;
    bool eligible(int v) const {
        if(!inner)return true;
        auto c=scan.coords[v];int w=g.width;
        return c[0]>=w/4 && c[0]<3*w/4 && c[1]>=w/4 && c[1]<3*w/4 &&
               c[2]>=w/2 && c[2]<3*w/2;
    }
    explicit Activation(const Geometry& g):g(g),scan(g),square(g.volume) {}
    array<double,4> evaluate(Components& graph) {
        auto& p=scan;
        array<double,4> stats{}; // finite-box Var F, Var X, t Psi'(t), internal pivotal sites
        p.touched.clear();
        for(auto site:g.sites) {
            int root=graph.root(site.id);
            if(p.weight[root][0]==0 && p.weight[root][1]==0)p.touched.push_back(root);
            p.weight[root][site.window]+=site.weight;
        }
        std::fill(p.tin.begin(),p.tin.end(),0);
        for(int root:p.touched) {
            auto [x,y]=p.weight[root];p.weight[root]={};
            stats[0]+=(x+y)*(x+y);stats[1]+=x*x;
            if(x==0)continue;
            int timer=0;
            auto start=[&](int v,int parent) {
                p.tin[v]=p.low[v]=++timer;p.parent[v]=parent;p.sub[v]=p.xw[v];
                p.apart[v]=square[v]=0;p.stack.push_back({v,p.bond[v]});
            };
            start(root,-1);
            while(!p.stack.empty()) {
                auto& frame=p.stack.back();
                const int v=frame.v;
                if(frame.mask) {
                    int k=__builtin_ctz(frame.mask);frame.mask &= frame.mask-1;
                    int child=v+p.delta[k];
                    if(child==p.parent[v])continue;
                    if(!p.tin[child])start(child,v);
                    else p.low[v]=std::min(p.low[v],p.tin[child]);
                    continue;
                }
                p.stack.pop_back();
                // Sum all ordered surviving terminal pairs disconnected by deleting v.
                double keep=x-p.xw[v],rest=keep-p.apart[v];
                if(eligible(v))stats[3]+=keep*keep-rest*rest-square[v];
                int u=p.parent[v];if(u<0)continue;
                p.sub[u]+=p.sub[v];p.low[u]=std::min(p.low[u],p.low[v]);
                if(p.low[v]>=p.tin[u]){p.apart[u]+=p.sub[v];square[u]+=p.sub[v]*p.sub[v];}
                if(p.low[v]>p.tin[u]&&eligible(u)&&eligible(v))stats[2]+=2*p.sub[v]*(x-p.sub[v]);
            }
        }
        return stats;
    }
};
#ifndef ACTIVATION_NO_MAIN
int main(int argc,char**argv) {
    if(argc!=6&&argc!=7)return 1;
    if(argc==7&&std::string(argv[6])!="inner")return 1;
    int w=std::stoi(argv[1]),c=std::stoi(argv[2]),burn=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    if(w<8||w%8||c<0||burn<0||batches<1||steps<1)return 1;
    Geometry g(w);
    Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    Chain chain(g,g.edges,false,c%2,0x973b9147ull+Bits(w)*191109+Bits(c)*57571);
    Activation obs(g);obs.inner=argc==7;
    for(int i=0;i<burn;++i)chain.sweep(p);
    for(int b=0;b<batches;++b){
        array<double,4> sums{};
        for(int j=0;j<steps;++j){
            obs.scan.sweep(chain,p);auto terms=obs.evaluate(chain.clusters);
            for(int i=0;i<4;++i)sums[i]+=terms[i];
        }
        std::cout<<w<<'\t'<<c<<'\t'<<b<<'\t'<<steps<<std::setprecision(15);
        for(double x:sums)std::cout<<'\t'<<x;
        std::cout<<'\n';
    }
}
#endif

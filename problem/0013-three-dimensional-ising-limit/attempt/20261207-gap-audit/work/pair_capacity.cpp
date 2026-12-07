// W chain burn-in batches sweeps draws. Conditional ordered XX endpoints; three independent FK graphs.
#define main old_pivot_capacity_main
#include "pivot_capacity.cpp"
#undef main
#include <random>

struct PairCuts {
    Pivots graph;
    vector<int> stamp;
    int mark=0;
    explicit PairCuts(const Geometry& g):graph(g),stamp(g.volume) {}
    vector<int> collect(int u,int v) {
        vector<int> cut;
        if(u==v)return cut;
        ++mark;
        auto& p=graph;
        int timer=0;
        auto start=[&](int z,int parent){
            stamp[z]=mark;p.tin[z]=p.low[z]=++timer;p.parent[z]=parent;
            p.stack.push_back({z,p.bond[z]});
        };
        start(u,-1);
        while(!p.stack.empty()){
            auto& frame=p.stack.back();int z=frame.v;
            if(frame.mask) {
                int k=__builtin_ctz(frame.mask);frame.mask &=frame.mask-1;
                int next=z+p.delta[k];if(next==p.parent[z])continue;
                if(stamp[next]!=mark)start(next,z);else p.low[z]=std::min(p.low[z],p.tin[next]);
            } else {
                p.stack.pop_back();
                int parent=p.parent[z];if(parent>=0)p.low[parent]=std::min(p.low[parent],p.low[z]);
            }
        }
        if(stamp[v]!=mark)std::abort();
        for(int child=v;p.parent[child]!=u;child=p.parent[child]){
            int z=p.parent[child];
            if(p.low[child]>=p.tin[z])cut.push_back(z);
        }
        return cut;
    }
};

struct MagneticPair {
    const Geometry& g;
    vector<array<double,2>> mass;
    vector<int> touched;
    double qx=0,var=0;
    explicit MagneticPair(const Geometry& geo):g(geo),mass(g.volume) {}
    void scan(Components& c) {
        for(int r:touched)mass[r]={};touched.clear();
        for(auto r:g.sites) {
            int i=c.root(r.id);
            if(mass[i][0]==0&&mass[i][1]==0)touched.push_back(i);
            mass[i][r.window]+=r.weight;
        }
        var=qx=0;
        for(int r:touched){auto [x,y]=mass[r];qx+=x*x;var+=(x+y)*(x+y);}
    }
    std::pair<int,int> draw(Components& c,std::mt19937_64& rng) {
        double pick=std::generate_canonical<double,53>(rng)*qx;int r=-1;
        for(int i:touched)if(mass[i][0]>0){r=i;pick-=mass[i][0]*mass[i][0];if(pick<=0)break;}
        int result[2];
        for(int& v:result){
            pick=std::generate_canonical<double,53>(rng)*mass[r][0];v=-1;
            for(auto s:g.sites)if(s.window==0&&c.root(s.id)==r){v=s.id;pick-=s.weight;if(pick<=0)break;}
            if(v<0)std::abort();
        }
        return {result[0],result[1]};
    }
};

#ifndef PAIR_CAPACITY_NO_MAIN
int main(int argc,char** argv) {
    if(argc!=7&&argc!=8)return 1;
    bool inner=argc==8&&std::string(argv[7])=="inner";
    if(argc==8&&!inner)return 1;
    int w=std::stoi(argv[1]),c=std::stoi(argv[2]),burn=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]),draws=std::stoi(argv[6]);
    if(w<8||w%8||c<0||burn<0||batches<1||steps<1||draws<1)return 1;
    Geometry g(w);Bits seed=0xb9c217ece345ULL+31631ull*w+175831ull*c;
    Chain obs(g,g.edges,false,c%2,seed);PairCuts finder(g); MagneticPair magnetic(g);
    vector<WindowMass> aux;aux.reserve(3);
    for(int j=0;j<3;++j)aux.emplace_back(g,(j+c)%2,seed ^ (0xc1182eab355d76ull*(j+1)));
    std::mt19937_64 rng(seed^0x6734e6dbc5118ull);
    Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    for(int t=0;t<burn;++t){obs.sweep(p);for(auto& a:aux)a.chain.sweep(p);}
    for(int b=0;b<batches;++b) {
        double var=0,qx=0;array<Terms,4> sums{};
        for(int j=0;j<steps;++j){
            finder.graph.sweep(obs,p);magnetic.scan(obs.clusters);var+=magnetic.var;qx+=magnetic.qx;
            for(auto& a:aux)a.sweep(g,p);
            for(int h=0;h<draws;++h){
                auto [u,v]=magnetic.draw(obs.clusters,rng);
                auto cuts=finder.collect(u,v);
                if(inner)cuts.erase(std::remove_if(cuts.begin(),cuts.end(),[&](int z) {
                    auto c=finder.graph.coords[z];
                    return c[0]<w/4||c[0]>=3*w/4||c[1]<w/4||c[1]>=3*w/4||
                           c[2]<w/2||c[2]>=3*w/2;
                }),cuts.end());
                if(cuts.empty())continue;
                auto vals=evaluate(cuts,aux);
                size_t n=cuts.size();int bin=n<4?0:n<8?1:n<16?2:3;
                for(int k=0;k<5;++k)sums[bin][k]+=vals[k]*magnetic.qx/draws;
            }
        }
        for(int k=0;k<4;++k){
            std::cout<<w<<'\t'<<c<<'\t'<<b<<'\t'<<steps<<'\t'<<k<<'\t'<<std::setprecision(15)<<var<<'\t'<<qx;
            for(double a:sums[k])std::cout<<'\t'<<a;
            std::cout<<'\n';
        }
    }
}
#endif

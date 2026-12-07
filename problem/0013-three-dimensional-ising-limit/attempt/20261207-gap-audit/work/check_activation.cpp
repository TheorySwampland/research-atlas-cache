// Open-edge and internal-site pair-count routines checked by explicit deletion in every cube graph.
#define ACTIVATION_NO_MAIN
#include "activation_probe.cpp"
int main() {
    Geometry g(8);g.sites.clear();
    int id[8];
    for(int k=0;k<8;++k){
        id[k]=(k&1)+8*((k>>1)&1)+64*((k>>2)&1);
        g.sites.push_back({id[k],0,(k+1)/36.});
    }
    Activation a(g);Components base(g.volume);
    vector<Edge> edges;
    for(int i=0;i<8;++i)for(int j=0;j<3;++j)if(((i>>j)&1)==0)
        edges.push_back({id[i],id[i^(1<<j)]});
    double psi_derivative=0,open_pivot=0;
    constexpr double t=1.0/3;
    for(int mask=0;mask<(1<<12);++mask) {
        base.reset();std::fill(a.scan.bond.begin(),a.scan.bond.end(),0);
        for(int e=0;e<12;++e)if((mask>>e)&1){
            auto [u,v]=edges[e];int d=v-u,k=0;
            while(a.scan.delta[k]!=d)++k;
            a.scan.bond[u]|=1u<<k;a.scan.bond[v]|=1u<<(k^1);base.join(u,v);
        }
        auto val=a.evaluate(base);double counts[2]{};
        for(int kind=0;kind<2;++kind)for(int h=0;h<(kind?8:12);++h) {
            if(!kind&&!((mask>>h)&1))continue;
            Components cut(g.volume);
            for(int e=0;e<12;++e)if((mask>>e)&1) {
                auto [u,v]=edges[e];
                if(kind?(u!=id[h]&&v!=id[h]):e!=h)cut.join(u,v);
            }
            for(auto u:g.sites)for(auto v:g.sites)
                if((!kind||(u.id!=id[h]&&v.id!=id[h])) &&
                    base.root(u.id)==base.root(v.id)&&cut.root(u.id)!=cut.root(v.id))
                    counts[kind]+=u.weight*v.weight;
        }
        for(int k=0;k<2;++k)if(std::fabs(val[k+2]-counts[k])>1e-10)return 1;
        int open=__builtin_popcount(static_cast<unsigned>(mask));
        double prob=std::pow(t,open)*std::pow(1-t,12-open);
        psi_derivative+=prob*val[1]*(open/t-(12-open)/(1-t));
        open_pivot+=prob*counts[0];
    }
    if(std::fabs(t*psi_derivative-open_pivot)>1e-10)return 1;
    std::cout<<"4,096 cube graphs verified; t Psi' = "<<t*psi_derivative<<"\n";
}

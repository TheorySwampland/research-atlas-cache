// An original equilibrium physical bond becomes visible at a uniformly labelled time.
// Seven dyadic reveal batches are tested. The unrevealed fraction is 1/128.
#define THERMAL_NOISE_ONLY
#include "thermal_noise_probe.cpp"
using RevealRow=std::array<double,13>;
RevealRow measure(ThermalProbe& probe,const Chain& a,const Chain& b){
    auto& base=probe.base;
    int selected;auto initial=base.choose_cluster(a,b,selected);base.prepare(a,b,selected,false);
    auto& graph=probe.active;auto& random=probe.random;
    graph.clear();
    for(auto e:base.remainder)if(base.spin[e.u]==base.spin[e.v])graph.push_back(e);
    random.resize(graph.size());
    for(auto& u:random)u={base.rng(),base.rng(),base.rng(),0,base.rng(),0};
    RevealRow row{};
    row[0]=initial[0];row[1]=initial[1];row[2]=initial[2];
    for(int j=0;j<=7;++j){
        // Keep the high tail of the clock unrevealed. Form the threshold by integer operations.
        Bits threshold=j==0 ? 0 : ((~Bits(0))<<(64-j));
        auto first=probe.trace([&](size_t i){auto& u=random[i];return (u.mask<threshold?u.x:u.y)<base.physical;},
                               &probe.first_influence);
        double pure=0;if(j==0)pure=base.partition().pure;
        auto second=probe.trace([&](size_t i){auto& u=random[i];return (u.mask<threshold?u.x:u.z)<base.physical;},
                                &probe.second_influence);
        if(j==0)row[3]=initial[0]*(pure+base.partition().pure)/2;
        auto diff=difference(first,second);
        if(j==0)row[4]=initial[0]*inner(diff,diff)/2;
        if(j==7){row[12]=initial[0]*inner(diff,diff)/2;break;}
        double energy=0;
        for(size_t i=0;i<graph.size();++i)if(random[i].mask>=threshold)
            energy+=probe.first_influence[i]*probe.second_influence[i];
        // Given the previous report, each remaining bond is in the next batch with probability 1/2.
        row[5+j]=initial[0]*.5*probe.p/(1-probe.p)*energy;
    }
    return row;
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),count=std::atoi(argv[4]);
    if(w<8||w%8||w>128||id<0||burn<0||count<1)return 2;
    Geometry g(w);Random seeds{0xab093eb825ULL+Bits(w)*34033+Bits(id)*125053};
    Chain a(g,g.edges,false,id%2,seeds()),b(g,g.edges,false,(id/2)%2,seeds());
    PinnedSheet base(g,seeds());ThermalProbe probe(base);RevealRow total{};
    for(int j=-burn;j<count;++j){
        a.sweep(base.physical);b.sweep(base.physical);
        if(j>=0){auto row=measure(probe,a,b);for(size_t i=0;i<row.size();++i)total[i]+=row[i];}
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    for(double value:total)std::cout<<' '<<value;
    std::cout<<'\n';
}

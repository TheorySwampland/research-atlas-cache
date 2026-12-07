// Measure the same native magnetic credit beyond prescribed macroscopic distances.
#define main original_pair_probe_main
#include "native_separated_cluster.cpp"
#undef main

struct Clearance {
    Random rng;
    std::vector<int> distance, minimum;
    std::vector<double> masses;
    explicit Clearance(int n, Bits seed):rng{seed},distance(n),minimum(n),masses(n) {}
    std::array<double,5> read(const PairProbe& probe, double s) {
        const auto& g=probe.g;
        const int w=g.width, n=g.volume;
        std::vector<int> blue_roots, fk_roots;
        for(auto site:g.sites) {
            int root=probe.blue_label[site.id];
            if(masses[root]==0) blue_roots.push_back(root);
            masses[root]+=site.weight/2;
        }
        double target = s*std::ldexp(double(rng()),-64);
        int k=blue_roots.back();
        for(int root:blue_roots) if((target-=masses[root]*masses[root])<=0) {k=root;break;}
        for(int root:blue_roots) masses[root]=0;
        // Exact l1 distance on the full rectangular host. A monotone coordinate path
        // never leaves the host, and its negative and positive steps can be reordered.
        const int unreachable=4*w+1;
        for(int u=0;u<n;++u) {
            int d=probe.blue_label[u]==k ? 0 : unreachable;
            if(u%w) d=std::min(d,distance[u-1]+1);
            if((u/w)%w) d=std::min(d,distance[u-w]+1);
            if(u>=w*w) d=std::min(d,distance[u-w*w]+1);
            distance[u]=d;
        }
        std::fill(minimum.begin(),minimum.end(),unreachable);
        for(int u=n-1;u>=0;--u) {
            int d=distance[u];
            if(u%w<w-1) d=std::min(d,distance[u+1]+1);
            if((u/w)%w<w-1) d=std::min(d,distance[u+w]+1);
            if(u+w*w<n) d=std::min(d,distance[u+w*w]+1);
            distance[u]=d;
            const int root=probe.fk_label[u];
            minimum[root]=std::min(minimum[root],d);
        }
        for(auto site:g.sites) {
            int root=probe.fk_label[site.id];
            if(masses[root]==0) fk_roots.push_back(root);
            masses[root]+=site.weight/2;
        }
        const std::array<int,5> threshold{2,std::max(2,(w+31)/32),std::max(2,(w+15)/16),
                                         std::max(2,(w+7)/8),std::max(2,(w+3)/4)};
        std::array<double,5> out{};
        for(int c:fk_roots) {
            double value=s*masses[c]*masses[c];
            for(int i=0;i<5;++i) if(minimum[c]>=threshold[i]) out[i]+=value;
            masses[c]=0;
        }
        return out;
    }
};

int main(int argc,char** argv) {
    if(argc!=5)return 1;
    const int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),count=std::atoi(argv[4]);
    if(w<8 || w>128 || w%8 || id<0 || burn<0 || count<1) return 2;
    Geometry g(w);
    Random seeds{0xc34db174597ULL+Bits(w)*52697+Bits(id)*157163};
    Chain a(g,g.edges,false,id%2,seeds()),b(g,g.edges,false,(id/2)%2,seeds());
    PairProbe probe(g,seeds());
    Clearance measure(g.volume,0xa821d57ULL+Bits(w)*10709+Bits(id)*72727);
    std::array<double,9> sums{};
    for(int j=-burn;j<count;++j) {
        a.sweep(rate);b.sweep(rate);
        if(j>=0) {
            auto row=probe.observe(a,b);
            sums[0]+=row[0];sums[1]+=row[1];sums[2]+=row[3];sums[3]+=row[4];
            auto values=measure.read(probe,row[0]);
            for(int i=0;i<5;++i)sums[i+4]+=values[i];
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
    return 0;
}

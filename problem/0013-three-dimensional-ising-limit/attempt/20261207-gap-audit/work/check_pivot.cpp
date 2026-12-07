// Independent direct deletion and breadth-first search on small FK graphs.
#define PIVOT_NO_MAIN
#include "pivot_probe.cpp"
int main() {
    Geometry g(8); Pivots piv(g); Chain chain(g,g.edges,false,true,7181733);
    Bits prob=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    int observed=0;
    for(int t=0;t<300;++t) {
        piv.sweep(chain,prob);
        double vx,vf; auto found=piv.scan(chain.clusters,.01,vx,vf);
        vector<double> vals(g.volume); for(auto [v,m]:found) vals[v]=m;
        for(int z=0;z<g.volume;++z) {
            unsigned mask=piv.bond[z];
            if(__builtin_popcount(mask)<2) continue;
            vector<unsigned char> seen(g.volume); seen[z]=1;
            double first=0,sec=0;
            while(mask) {
                int k=__builtin_ctz(mask); mask&=mask-1; int p=z+piv.delta[k];
                if(seen[p]) continue;
                vector<int> q{p}; seen[p]=1; double mass=0;
                for(size_t j=0;j<q.size();++j) {
                    int now=q[j]; mass+=piv.xw[now]; unsigned edge=piv.bond[now];
                    while(edge) {
                        int bit=__builtin_ctz(edge); edge&=edge-1; int u=now+piv.delta[bit];
                        if(!seen[u]) {seen[u]=1; q.push_back(u);}
                    }
                }
                if(mass>first) {sec=first; first=mass;} else if(mass>sec) sec=mass;
            }
            if(sec<.01) sec=0;
            if(std::abs(vals[z]-sec)>1e-10) return 1;
            observed+=sec>0;
        }
    }
    if(!observed) return 2;
    std::cout<<"Matched direct deletion in 300 graphs, "<<observed<<" positive vertex samples.\n";
}

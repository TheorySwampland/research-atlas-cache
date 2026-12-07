// All connected nonzero supports of the 2^3 cube; every root and both layer metrics.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#undef PLANTED_CURRENT_NO_MAIN
#define RADIAL_BAG_CHECK
#include "radial_bag.hpp"

int main() {
    Sample sample(2,1,1,false,.2,1,false);
    Pool g(sample);RadialTree tree(g,2);std::array<int,4> terminals{0,3,5,6};
    vector<int> radii(sample.size);int count=0;
    for(unsigned mask=0;mask<(1u<<g.edges.size());++mask){
        for(unsigned e=0;e<g.edges.size();++e)g.cap[e]=(mask>>e)&1;
        std::fill(g.total_distance.begin(),g.total_distance.end(),0);
        g.distances_from(0);if(g.fifo.size()!=8)continue;
        for(int center=0;center<8;++center){
            g.distances_from(center);
            for(int v:g.fifo)radii[v]=tree.distance(v,center);
            tree.run(g.fifo,radii,center,terminals);
            tree.run(g.fifo,g.distances,center,terminals);
            count+=2;
        }
    }
    std::cout<<count<<" physical and graph layer decompositions checked\n";
}

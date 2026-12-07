#define PAIR_CAPACITY_NO_MAIN
#include "pair_capacity.cpp"
int main() {
    Geometry g(8);PairCuts f(g);
    int id[8];for(int k=0;k<8;++k)id[k]=(k&1)+8*((k>>1)&1)+64*((k>>2)&1);
    vector<Edge> edges;
    for(int i=0;i<8;++i)for(int j=0;j<3;++j)if(((i>>j)&1)==0)edges.push_back({id[i],id[i^(1<<j)]});
    int tests=0;
    for(int mask=0;mask<4096;++mask) {
        Components all(g.volume);vector<Components> deleted(8,Components(g.volume));
        auto& edge=f.graph;std::fill(edge.bond.begin(),edge.bond.end(),0);
        for(int e=0;e<12;++e)if((mask>>e)&1){
            auto [u,v]=edges[e];int d=v-u,k=0;
            while(edge.delta[k]!=d)++k;
            edge.bond[u]|=1u<<k;edge.bond[v]|=1u<<(k^1);all.join(u,v);
            for(int h=0;h<8;++h)if(id[h]!=u&&id[h]!=v)deleted[h].join(u,v);
        }
        for(int u:id)for(int v:id)if(all.root(u)==all.root(v)){
            auto cuts=f.collect(u,v);std::sort(cuts.begin(),cuts.end());
            vector<int> expect;
            for(int h=0;h<8;++h)if(id[h]!=u&&id[h]!=v&&deleted[h].root(u)!=deleted[h].root(v))
                expect.push_back(id[h]);
            std::sort(expect.begin(),expect.end());
            if(expect!=cuts)return 1;
            ++tests;
        }
    }
    std::cout<<tests<<" connected ordered cube pairs verified\n";
}

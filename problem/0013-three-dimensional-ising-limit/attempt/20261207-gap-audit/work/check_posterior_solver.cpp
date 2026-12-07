// Pass a simple multigraph (degree at most six) as n, m, four terminals, then m rows u v multiplicity.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#undef PLANTED_CURRENT_NO_MAIN
#include "current_block.hpp"

int main(){
    int n,m;
    if(!(std::cin>>n>>m))return 1;
    std::array<int,4> ends;for(auto& x:ends)std::cin>>x;
    Sample s(1,2,1,false,.2,811,true);s.size=n;s.edges.clear();
    std::vector<int> multiplicity;
    for(int i=0;i<m;++i){int a,b,k;std::cin>>a>>b>>k;s.edges.push_back({a,b});multiplicity.push_back(k);}
    Pool pool(s);pool.cap=multiplicity;BlockCore core(pool);core.scan(ends);
    std::cout<<core.balanced_sites.size();for(int x:core.balanced_sites)std::cout<<' '<<x;
    std::cout<<'\n'<<core.unique_block<<' '<<core.count<<'\n';
    BlockPosterior solver(core);
    for(int b=0;b<core.count;++b){
        if(!solver.solve(b,ends))return 2;
        for(size_t j=0;j<solver.vertices.size();++j)std::cout<<solver.vertices[j]<<' '<<solver.totals[j]<<' ';
        std::cout<<'\n';
    }
}

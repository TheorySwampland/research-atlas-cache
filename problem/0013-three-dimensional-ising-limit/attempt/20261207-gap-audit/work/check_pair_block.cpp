// Exhaustively check graph completion against actual tests deleting one internal site.
#define PAIR_BLOCK_NO_MAIN
#include "pair_block_probe.cpp"
int main() {
    constexpr int n=5;
    vector<Edge> edges;
    vector<Site> starts;
    for(int i=0;i<n;++i) {
        starts.push_back({i,1.0/n});for(int j=i+1;j<n;++j)edges.emplace_back(i,j);
    }
    BlockCut blocks(n);
    vector<unsigned char> open(edges.size()),gone(n);
    vector<Components> cut(n+1,Components(n));
    long long checked=0;
    for(int mask=0;mask<(1<<int(edges.size()));++mask) {
        for(int i=0;i<=n;++i)cut[i].reset();
        for(int e=0;e<int(edges.size());++e)if((open[e]=(mask>>e)&1)){
            auto [a,b]=edges[e];
            for(int i=0;i<=n;++i)if(i!=a&&i!=b)cut[i].join(a,b);
        }
        for(int k=0;k<(1<<n);++k) {
            for(int i=0;i<n;++i)gone[i]=(k>>i)&1;
            blocks.build(edges,open,gone,starts);
            for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)if(!gone[a]&&!gone[b]){
                bool connected=cut[n].root(a)==cut[n].root(b);
                for(int z=0;z<n;++z)if(gone[z]&&cut[z].root(a)!=cut[z].root(b))
                    connected=false;
                if(connected!=(blocks.filled.root(a)==blocks.filled.root(b)))return 1;
                ++checked;
            }
        }
    }
    std::cout<<checked<<" surviving pairs verified\n";
}

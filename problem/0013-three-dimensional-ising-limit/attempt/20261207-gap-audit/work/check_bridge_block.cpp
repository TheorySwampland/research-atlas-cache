// Exhaustively check bridge-free-block factorization against all odd subgraphs.
#define BLOCK_CHECK_ONLY
#include "bridge_block_probe.cpp"

int main() {
    const int n=5,x=0,y=4;
    vector<Edge> edges;
    for(int u=0;u<n;++u)for(int v=u+1;v<n;++v)edges.push_back({u,v});
    BridgeGate gate(edges,n,1,n);BlockTrace block(edges,n);
    vector<unsigned char> open(edges.size()),target(n);
    int checked=0,improved=0,zero_rank_improved=0;
    for(int m=0;m<(1<<edges.size());++m){
        for(int e=0;e<int(edges.size());++e)open[e]=(m>>e)&1;
        vector<int> roots;
        for(int bits=m;;bits=(bits-1)&m){
            int sources=0;Components c(n);
            for(int e=0;e<int(edges.size());++e)if(bits>>e&1){
                auto [u,v]=edges[e];c.join(u,v);sources^=(1<<u)^(1<<v);
            }
            if(sources==((1<<x)^(1<<y))){
                int sites=0;
                for(int u=0;u<n;++u)if(c.root(u)==c.root(x))sites|=1<<u;
                roots.push_back(sites);
            }
            if(!bits)break;
        }
        if(roots.empty())continue;
        for(int a=0;a<(1<<n);++a){
            for(int u=0;u<n;++u)target[u]=(a>>u)&1;
            int hits=0;for(int sites:roots)hits+=bool(sites&a);
            int r=gate.evaluate(open,target,x,y).back();
            auto out=block.compute(open,target,x,y,gate.gate,r,12);
            assert(out.score*roots.size()==hits);
            double baseline=r<0?1.:1-std::ldexp(1.,-r);
            improved+=out.score>baseline;
            zero_rank_improved+=r==0&&out.score>baseline;
            ++checked;
        }
    }
    std::cout<<"exact block fixtures "<<checked<<" strict improvements "<<improved
             <<" positive with zero rank "<<zero_rank_improved<<'\n';
    vector<Edge> ring{{0,1},{1,2},{1,3},{3,4},{4,5},{5,1}};
    BridgeGate ring_gate(ring,6,1,6);BlockTrace ring_trace(ring,6);
    vector<unsigned char> omega(ring.size(),1),red(6);red[4]=1;
    int r=ring_gate.evaluate(omega,red,0,2).back();
    assert(r==0 && ring_trace.compute(omega,red,0,2,ring_gate.gate,r,12).score==.5);
    std::cout<<"same-port dangling square: rank 0, exact hit 1/2\n";
}

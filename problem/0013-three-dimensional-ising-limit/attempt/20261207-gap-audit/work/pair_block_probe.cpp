// W chain burn-in batches steps. Reuses the exact source-current and physical FK coupling.
#define main original_root_fragment_main
#include "root_fragment_probe.cpp"
#undef main

struct BlockCut {
    struct Frame { int vertex, parent_edge, arc; };
    vector<int> first, next, edge_at, enter, low, pending;
    vector<Frame> dfs;
    Components filled;
    explicit BlockCut(int n):first(n,-1),enter(n),low(n),filled(n){}
    // Join surviving vertices of each original biconnected block, including bridge blocks.
    void build(const vector<Edge>& edges,const vector<unsigned char>& open,
               const vector<unsigned char>& gone,const vector<Site>& starts) {
        filled.reset();
        std::fill(first.begin(),first.end(),-1);
        std::fill(enter.begin(),enter.end(),0);
        next.clear();edge_at.clear(); pending.clear();dfs.clear();
        for(int e=0;e<int(edges.size());++e) if(open[e]) {
            for(int v:{edges[e].first,edges[e].second}) {
                next.push_back(first[v]);edge_at.push_back(e);first[v]=int(next.size())-1;
            }
        }
        int timer=0;
        for(auto start:starts) {
            const int s=start.v;
            if(enter[s])continue;
            enter[s]=low[s]=++timer;dfs.push_back({s,-1,first[s]});
            while(!dfs.empty()) {
                auto& f=dfs.back();
                int v=f.vertex,pe=f.parent_edge;
                if(f.arc>=0) {
                    int a=f.arc;f.arc=next[a];
                    int e=edge_at[a];
                    if(e==pe)continue;
                    auto [i,j]=edges[e];int w=i==v?j:i;
                    if(!enter[w]) {
                        pending.push_back(e);enter[w]=low[w]=++timer;
                        dfs.push_back({w,e,first[w]});
                    } else if(enter[w]<enter[v]) {
                        pending.push_back(e);low[v]=std::min(low[v],enter[w]);
                    }
                    continue;
                }
                dfs.pop_back();
                if(pe<0)continue;
                int p=dfs.back().vertex;
                low[p]=std::min(low[p],low[v]);
                if(low[v]<enter[p])continue;
                int anchor=-1, e;
                do {
                    e=pending.back();pending.pop_back();
                    for(int k:{edges[e].first,edges[e].second})if(!gone[k]) {
                        if(anchor<0)anchor=k; else filled.join(anchor,k);
                    }
                }while(e!=pe);
            }
            if(!pending.empty())std::abort();
        }
    }
};
#ifndef PAIR_BLOCK_NO_MAIN
int main(int argc,char** argv) {
    if(argc!=6)return 1;
    int w=std::stoi(argv[1]),c=std::stoi(argv[2]),burn=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    if((w!=1&&w!=2&&(w<8||w%8||w>64))||c<0||burn<0||batches<1||steps<1)return 1;
    int levels=w==1?5:w==2?3:2*w;
    double beta=.221654626; Bits seed=0x7c914e391a3ULL+Bits(w)*971117+Bits(c)*17077;
    std::mt19937_64 setup(seed),choose(setup());
    Sample red(w,levels-1,1,false,beta,setup(),c%2==0);
    Sample blue(w,levels-1,1,false,beta,setup(),c%2==0);
    Sample obs(w,levels-1,1,false,beta,setup(),c%2==0);
    int n=red.volume;
    auto pts=windows(w,levels); WindowMass target(n), physical(n);
    Components combined(n),cut(n);BlockCut blocks(n);
    Fragment fragment(n);vector<unsigned char> gone(n);
    for(int i=0;i<burn;++i){red.sweep();blue.sweep();obs.sweep();}
    std::cout<<std::setprecision(16);
    for(int b=0;b<batches;++b){
        double V=0,G=0,G2=0,physical_split=0,single_split=0;
        for(int t=0;t<steps;++t){
            red.sweep();blue.sweep();obs.sweep();
            target.scan(red.fk,pts);physical.scan(obs.fk,pts);
            V+=physical.qx+physical.qy+2*physical.cross;
            double B=target.cross;G+=B;G2+=B*B;if(!B)continue;
            auto [x,y]=target.draw_pair(red.fk,pts,choose);
            combined.reset();red.add_current(combined,x,y);blue.add_current(combined);
            int h=combined.root(x);
            for(int i=0;i<n;++i)gone[i]=combined.root(i)==h;
            cut.reset();
            for(size_t e=0;e<obs.edges.size();++e)if(obs.open[e]){
                auto [i,j]=obs.edges[e];if(!gone[i]&&!gone[j])cut.join(i,j);
            }
            fragment.scan(obs.fk,cut,gone,pts[0],physical,0);
            double whole=fragment.split;
            blocks.build(obs.edges,obs.open,gone,pts[0]);
            fragment.scan(obs.fk,blocks.filled,gone,pts[0],physical,0);
            if(fragment.split>whole+1e-11)std::abort();
            physical_split+=B*whole;single_split+=B*fragment.split;
        }
        std::cout<<w<<'\t'<<c<<'\t'<<b<<'\t'<<steps<<'\t'<<V<<'\t'<<G<<'\t'<<G2<<'\t'<<physical_split<<'\t'<<single_split<<'\n';
    }
}
#endif

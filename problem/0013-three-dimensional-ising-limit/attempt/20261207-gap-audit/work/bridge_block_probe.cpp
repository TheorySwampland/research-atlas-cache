// Conditional trace on bridge-free FK blocks along the source-to-source bridge path.
#define GATE_CHECK_ONLY
#include "cycle_gate.cpp"

struct LocalBlock {
    int entry, exit;
    vector<int> sites, links;
    bool target = false;
};

struct TraceResult {
    double score;
    double active;  // At least one strictly improved local survival factor.
    int tested;
};

struct BlockTrace {
    const vector<Edge>& edges;
    vector<vector<std::pair<int,int>>> neighbors;
    vector<int> depth,low,parent,parent_edge,cursor,visit,stack,which,local;
    Components blocks;
    BlockTrace(const vector<Edge>& e,int n):edges(e),neighbors(n),depth(n),low(n),parent(n),
        parent_edge(n),cursor(n),which(n,-1),local(n),blocks(n) {
        for(int i=0;i<int(e.size());++i){
            auto [u,v]=e[i];
            neighbors[u].emplace_back(v,i); neighbors[v].emplace_back(u,i);
        }
    }

    std::pair<int,int> count(const LocalBlock& b,const vector<unsigned char>& target,
                             const vector<unsigned char>& gates) {
        const int n=b.sites.size();
        for(int i=0;i<n;++i)local[b.sites[i]]=i;
        vector<int> old(n,-1),tree_edge(n,-1),order{local[b.entry]};
        vector<vector<std::pair<int,int>>> tree(n);
        vector<int> chords;
        Components span(n),odd(n);
        for(int id:b.links){
            auto [u,v]=edges[id];u=local[u];v=local[v];
            if(span.join(u,v)){
                tree[u].emplace_back(v,id);tree[v].emplace_back(u,id);
            }else chords.push_back(id);
        }
        old[order[0]]=order[0];
        for(size_t i=0;i<order.size();++i){
            int a=order[i];
            for(auto [c,id]:tree[a])if(old[c]<0){old[c]=a;tree_edge[c]=id;order.push_back(c);}
        }
        int avoid=0,compatible=0;
        vector<unsigned char> parity(n);
        for(int mask=0;mask<(1<<chords.size());++mask){
            odd.reset();std::fill(parity.begin(),parity.end(),0);
            parity[local[b.entry]]^=1;parity[local[b.exit]]^=1;
            bool fit=true;
            for(int j=0;j<int(chords.size());++j){
                int id=chords[j];auto [u,v]=edges[id];u=local[u];v=local[v];
                if(mask>>j&1){odd.join(u,v);parity[u]^=1;parity[v]^=1;}
                else if(gates[id])fit=false;
            }
            for(int j=n-1;j>0;--j){
                int u=order[j],v=old[u];
                if(parity[u]){odd.join(u,v);parity[v]^=1;}
                else if(gates[tree_edge[u]])fit=false;
            }
            assert(!parity[order[0]]);
            if(!fit)continue;
            ++compatible;
            const int anchor=odd.root(local[b.entry]);bool hit=false;
            for(int j=0;j<n&&!hit;++j)if(target[b.sites[j]]&&odd.root(j)==anchor)hit=true;
            avoid+=!hit;
        }
        assert(compatible>0);
        return {avoid,compatible};
    }
    TraceResult compute(const vector<unsigned char>& open,const vector<unsigned char>& target,
                        int x,int y,const vector<unsigned char>& gates,int rank,int cap){
        if(rank<0)return {1.,0.,0};
        std::fill(depth.begin(),depth.end(),0);blocks.reset();
        visit.clear();stack.clear();visit.push_back(x);stack.push_back(x);
        depth[x]=low[x]=1;parent_edge[x]=-1;cursor[x]=0;
        while(!stack.empty()){
            int u=stack.back();
            if(cursor[u]==int(neighbors[u].size())){
                stack.pop_back();
                if(u!=x){
                    int v=parent[u];low[v]=std::min(low[v],low[u]);
                    if(low[u]<=depth[v])blocks.join(u,v);
                }
                continue;
            }
            auto [v,e]=neighbors[u][cursor[u]++];
            if(!open[e]||e==parent_edge[u])continue;
            if(depth[v]){
                low[u]=std::min(low[u],depth[v]);
                if(depth[v]<depth[u])blocks.join(u,v);
            }else{
                parent[v]=u;parent_edge[v]=e;depth[v]=low[v]=depth[u]+1;
                visit.push_back(v);stack.push_back(v);cursor[v]=0;
            }
        }
        vector<LocalBlock> path;
        auto add=[&](int end,int start){
            which[blocks.root(end)]=path.size();path.push_back({end,start,{},{},false});
        };
        int end=y;
        for(int u=y;u!=x;u=parent[u])if(low[u]>depth[parent[u]]){
            add(end,u);end=parent[u];
        }
        add(end,x);
        for(int u:visit){
            int i=which[blocks.root(u)];if(i<0)continue;
            auto& b=path[i];b.sites.push_back(u);b.target|=bool(target[u]);
            for(auto [v,id]:neighbors[u])if(u<v&&open[id]&&blocks.root(u)==blocks.root(v))b.links.push_back(id);
        }
        double base=std::ldexp(1.,-rank),survival=base;
        bool improved=false;int tested=0;
        for(const auto& b:path){
            which[blocks.root(b.entry)]=-1;
            if(!b.target||int(b.links.size())-int(b.sites.size())+1>cap)continue;
            auto [avoid,compatible]=count(b,target,gates);
            ++tested;improved|=avoid<compatible;
            survival*=double(avoid)/compatible;
        }
        return {1-survival,double(improved),tested};
    }
};

#ifndef BLOCK_CHECK_ONLY
int main(int argc,char**argv){
    if(argc!=6)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    if(w<8||w%8||w>96||id<0||warm<0||batches<1||steps<1)return 2;
    int height=2*w, n=w*w*height;
    Bits seed=0x72bce45a71ULL+Bits(w)*234713+Bits(id)*85667;
    std::mt19937_64 generator(seed),choose(generator());
    Sample red(w,height-1,1,false,.221654626,generator(),id%2==0);
    Sample blue(w,height-1,1,false,.221654626,generator(),id%2!=0);
    auto sites=windows(w,height);
    WindowMass r_mass(n),b_mass(n);Components dummy(n),rp(n),bp(n);
    BridgeGate meter(blue.edges,n,w,height);vector<unsigned char> target(n);
    BlockTrace trace(blue.edges,n);
    const int bottom=(7*w/8)*w*w,top=(9*w/8)*w*w;
    for(int j=0;j<warm;++j){red.sweep();blue.sweep();}
    for(int batch=0;batch<batches;++batch){
        // magnetic weight, squared weight, target leg x2 estimate inputs, disconnection,
        // full certificate, one per scale, coarsest only, best scale only, no edits, actual hit.
        std::array<double,9> sums{};
        for(int step=0;step<steps;++step){
            red.sweep();blue.sweep();r_mass.scan(red.fk,sites);b_mass.scan(blue.fk,sites);
            double h=r_mass.cross*b_mass.cross;
            sums[0]+=h;sums[1]+=h*h;sums[2]+=(r_mass.cross+b_mass.cross)/2;
            sums[3]+=(r_mass.qx+r_mass.qy+2*r_mass.cross+b_mass.qx+b_mass.qy+2*b_mass.cross)/2;
            if(h==0)continue;
            auto [a,b]=r_mass.draw_pair(red.fk,sites,choose);
            auto [x,y]=b_mass.draw_pair(blue.fk,sites,choose);
            dummy.reset();red.add_current(dummy,a,b);
            rp.reset();
            for(size_t e=0;e<red.edges.size();++e)if(red.odd[e]){
                auto [u,v]=red.edges[e];rp.join(u,v);
            }
            int ri=rp.root(a);
            std::fill(target.begin(),target.end(),0);
            for(int i=bottom;i<top;++i)target[i]=rp.root(i)==ri;
            auto ranks=meter.evaluate(blue.open,target,x,y);
            const int rank=ranks.back();
            double base=rank<0?1.:1.-std::ldexp(1.,-rank);
            auto out=trace.compute(blue.open,target,x,y,meter.gate,rank,12);
            assert(out.score>=base);
            sums[4]+=h*base;sums[5]+=h*out.score;sums[6]+=h*out.active;
            sums[7]+=h*out.tested;sums[8]+=h*(rank<0);
            // Keep the identical blue-chain RNG state used in the original gate probe.
            dummy.reset();blue.add_current(dummy,x,y);
        }
        std::cout<<w<<'\t'<<id<<'\t'<<warm<<'\t'<<batch<<'\t'<<steps<<std::setprecision(15);
        for(double val:sums)std::cout<<'\t'<<val;
        std::cout<<'\n';
    }
}
#endif

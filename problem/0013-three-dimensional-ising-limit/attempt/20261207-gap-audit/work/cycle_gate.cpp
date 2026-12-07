// Compile alongside root_fragment_probe.cpp and cycle_gate_terminal.hpp.
// Arguments: width chain burn batches sweeps. Outputs one row of sums per batch.
#define main cycle_gate_fragment_main
#include "root_fragment_probe.cpp"
#undef main
#include <cassert>

struct BridgeGate {
    const vector<Edge>& edges;
    const int n;
    vector<int> head,next,to,number,depth,low,parent,parent_edge,iterator,stack,scale;
    vector<unsigned char> gate;
    vector<vector<int>> at_scale;
    Components full,without;
    BridgeGate(const vector<Edge>& es,int volume,int width,int height):edges(es),n(volume),
        head(n),depth(n),low(n),parent(n),parent_edge(n),iterator(n),scale(es.size()),
        gate(es.size()),full(n),without(n) {
        int levels=0;while((1<<levels)<std::max(width,height))++levels;
        at_scale.resize(levels+1);
        for(size_t i=0;i<es.size();++i){
            auto [u,v]=es[i];
            unsigned mask=unsigned((u%width)^(v%width)) |
                unsigned(((u/width)%width)^((v/width)%width)) |
                unsigned((u/(width*width))^(v/(width*width)));
            scale[i]=mask?32-__builtin_clz(mask):0;
        }
    }
    void add(int u,int v,int e) {
        next.push_back(head[u]);to.push_back(v);number.push_back(e);head[u]=int(to.size())-1;
    }
    // -1 means disconnected after removing target; all other values are cumulative ranks.
    vector<int> evaluate(const vector<unsigned char>& open,const vector<unsigned char>& target,
                         int x,int y) {
        vector<int> ranks(at_scale.size(),0);
        if(target[x]||target[y]) {ranks.assign(ranks.size(),-1);return ranks;}
        std::fill(head.begin(),head.end(),-1);
        next.clear();to.clear();number.clear();
        for(auto& list:at_scale)list.clear();
        std::fill(gate.begin(),gate.end(),0);
        for(int i=0;i<int(edges.size());++i)if(open[i]){
            auto [u,v]=edges[i];at_scale[scale[i]].push_back(i);
            if(!target[u]&&!target[v]){add(u,v,i);add(v,u,i);}
        }
        std::fill(depth.begin(),depth.end(),0);stack.clear();
        stack.push_back(x);depth[x]=low[x]=1;iterator[x]=head[x];parent_edge[x]=-1;
        while(!stack.empty()){
            int u=stack.back(),j=iterator[u];
            if(j==-1){
                stack.pop_back();
                if(parent_edge[u]!=-1){int v=parent[u];low[v]=std::min(low[v],low[u]);}
                continue;
            }
            iterator[u]=next[j];
            int v=to[j],e=number[j];
            if(e==parent_edge[u])continue;
            if(depth[v]){low[u]=std::min(low[u],depth[v]);continue;}
            parent[v]=u;parent_edge[v]=e;depth[v]=low[v]=depth[u]+1;
            iterator[v]=head[v];stack.push_back(v);
        }
        if(!depth[y]){ranks.assign(ranks.size(),-1);return ranks;}
        for(int u=y;u!=x;u=parent[u])
            if(low[u]>depth[parent[u]])gate[parent_edge[u]]=1;
        full.reset();without.reset();
        int rank=0;
        for(size_t j=0;j<at_scale.size();++j){
            for(int e:at_scale[j]){
                auto [u,v]=edges[e];
                if(full.join(u,v))--rank;
                if(gate[e])++rank;
                else if(without.join(u,v))++rank;
            }
            ranks[j]=rank;assert(rank>=0 && (!j || rank>=ranks[j-1]));
        }
        return ranks;
    }
};

#include "cycle_gate_terminal.hpp"

#ifndef GATE_CHECK_ONLY
int main(int argc,char**argv) {
    if(argc!=6 && !(argc==7 && std::string(argv[6])=="terminal"))return 1;
    bool run_terminal=argc==7;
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
    PinnedCycleSampler pinned(n);std::mt19937_64 terminal_rng(seed^0xcb6f319712ULL);
    const int bottom=(7*w/8)*w*w,top=(9*w/8)*w*w;
    for(int j=0;j<warm;++j){red.sweep();blue.sweep();}
    for(int batch=0;batch<batches;++batch){
        // magnetic weight, squared weight, target leg x2 estimate inputs, disconnection,
        // full certificate, one per scale, coarsest only, best scale only, no edits, actual hit.
        std::array<double,16> sums{};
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
            bool cut=ranks.back()<0; int active=0,maximum=0,last=0;
            if(!cut){
                int previous=0;
                for(int rank:ranks){
                    last=rank-previous;previous=rank;active+=last>0;
                    maximum=std::max(maximum,last);
                }
            }
            auto score=[&](int bits){return cut?1.:1.-std::ldexp(1.,-std::min(1000,bits));};
            sums[4]+=h*cut;sums[5]+=h*score(ranks.back());
            sums[6]+=h*score(active);sums[7]+=h*score(last);
            sums[8]+=h*score(maximum);sums[9]+=h*(!cut&&active>=2);
            dummy.reset();blue.add_current(dummy,x,y);
            bp.reset();
            for(size_t e=0;e<blue.edges.size();++e)if(blue.odd[e]){
                auto [u,v]=blue.edges[e];bp.join(u,v);
            }
            int bi=bp.root(x);bool hit=false,even_gate=false;
            for(int i=bottom;i<top;++i)if(target[i]&&bp.root(i)==bi){hit=true;break;}
            if(!cut)for(size_t e=0;e<meter.gate.size();++e)
                if(meter.gate[e]&&!blue.odd[e]){even_gate=true;break;}
            assert(!(cut||even_gate)||hit);
            sums[10]+=h*hit;sums[11]+=h*(cut||even_gate);sums[12]+=h*(cut?0:ranks.back());
            if(run_terminal&&!cut){
                bool hit_end=ranks.back()==0?hit:pinned.hit(blue.edges,blue.open,meter.gate,x,y,target,terminal_rng);
                sums[13]+=h*std::ldexp(double(hit_end),-ranks.back());
            }
            int prior=0;double survival=1.;
            if(!cut)for(size_t j=0;j<ranks.size();++j){
                int fresh=ranks[j]-prior;prior=ranks[j];
                // On scale 2^j multiply each defect bit's fugacity by 2^-j.
                survival*=std::pow((1.+std::ldexp(1.,-int(j)))/2.,fresh);
            }
            sums[14]+=h*(cut?1.:1.-survival);sums[15]+=h*(!cut&&ranks.back()>0);
        }
        std::cout<<w<<'\t'<<id<<'\t'<<warm<<'\t'<<batch<<'\t'<<steps<<std::setprecision(15);
        for(double val:sums)std::cout<<'\t'<<val;
        std::cout<<'\n';
    }
}
#endif

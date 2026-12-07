// Deterministic bridge-tree upper bound on the frozen axial mesh.
#define SHARP_SCALE_ONLY
#define PATH_SCALE_ONLY
#define AXIAL_SCALE_ONLY
#define main original_axial_probe_main
#include "sewn_scale_probe.cpp"
#undef main
#include <cassert>

struct TreeScore { double upper=0, same_block=0; };

TreeScore bridge_score(const std::vector<Edge>& edges,const std::vector<Mass>& mass,double t) {
    const int n=mass.size();
    std::vector<std::vector<std::pair<int,int>>> adj(n);
    for(int j=0;j<int(edges.size());++j){
        auto [u,v]=edges[j];adj[u].emplace_back(v,j);adj[v].emplace_back(u,j);
    }
    std::vector<int> depth(n),low(n),parent(n),parent_edge(n,-1),cursor(n),stack;
    std::vector<unsigned char> bridge(edges.size());
    Components groups(n);
    for(int root=0;root<n;++root)if(!depth[root]){
        depth[root]=low[root]=1;stack.push_back(root);
        while(!stack.empty()){
            const int u=stack.back();
            if(cursor[u]==int(adj[u].size())){
                stack.pop_back();
                if(parent_edge[u]>=0){
                    const int v=parent[u];low[v]=std::min(low[v],low[u]);
                    bridge[parent_edge[u]]=low[u]>depth[v];
                }
                continue;
            }
            auto [v,e]=adj[u][cursor[u]++];
            if(e==parent_edge[u])continue;
            if(depth[v])low[u]=std::min(low[u],depth[v]);
            else{
                depth[v]=low[v]=depth[u]+1;parent[v]=u;parent_edge[v]=e;
                stack.push_back(v);
            }
        }
    }
    for(int i=0;i<int(edges.size());++i)if(!bridge[i])groups.join(edges[i].u,edges[i].v);
    std::vector<Mass> sum(n);
    for(int v=0;v<n;++v){
        const int g=groups.root(v);sum[g][0]+=mass[v][0];sum[g][1]+=mass[v][1];
    }
    std::vector<std::vector<int>> tree(n);
    for(int i=0;i<int(edges.size());++i)if(bridge[i]){
        auto [a,b]=edges[i];a=groups.root(a);b=groups.root(b);assert(a!=b);
        tree[a].push_back(b);tree[b].push_back(a);
    }
    std::vector<int> order,up(n,-2);
    std::vector<double> inside(n),all(n);
    for(int v=0;v<n;++v)if(groups.root(v)==v && up[v]==-2){
        size_t first=order.size();up[v]=-1;order.push_back(v);
        for(size_t k=first;k<order.size();++k){
            int u=order[k];inside[u]=sum[u][1];
            for(int b:tree[u])if(up[b]==-2){up[b]=u;order.push_back(b);}
        }
    }
    for(auto it=order.rbegin();it!=order.rend();++it){
        int u=*it;if(up[u]>=0)inside[up[u]]+=t*inside[u];
    }
    TreeScore result;
    for(int u:order){
        all[u]=up[u]<0?inside[u]:inside[u]+t*(all[up[u]]-t*inside[u]);
        result.upper+=sum[u][0]*all[u];result.same_block+=sum[u][0]*sum[u][1];
    }
    return result;
}

TreeScore observe_tree(Probe& p) {
    const int w=p.g.width,side=w/4,h=p.bottleneck_height();
    std::vector<unsigned char> seam(2*w);
    for(int z=1;z<2*w;++z){
        if(z%side==0){seam[z]=1;continue;}
        for(int par=side;par>1 && z/par==h/par;){
            const int smaller=par%2==0?par/2:1;
            if(z%smaller==0){seam[z]=1;break;}
            par=smaller;
        }
    }
    Components seen=p.observer;
    for(const auto& e:p.physical)if((e.axis!=2||!seam[e.plane])&&e.open)seen.join(e.u,e.v);
    std::vector<int> labels(p.g.volume,-1);
    std::vector<Mass> mass;
    auto label=[&](int v){
        int& a=labels[seen.root(v)];
        if(a<0){a=mass.size();mass.push_back({});}
        return a;
    };
    for(auto s:p.g.sites)if(!p.gone[s.id]){int a=label(s.id);mass[a][s.window]+=s.weight;}
    std::vector<Edge> edges;
    for(const auto& e:p.physical)if(e.axis==2 && seam[e.plane]){
        int a=label(e.u),b=label(e.v);if(a!=b)edges.push_back({a,b});
    }
    return bridge_score(edges,mass,std::tanh(critical));
}

#ifndef TREE_CHECK_ONLY
int main(int argc,char**argv){
    if(argc!=5)return 1;
    const int w=std::atoi(argv[1]),c=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||c<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0xbc63bcf1ULL+Bits(w)*29173+Bits(c)*59539};
    Chain a(g,g.edges,false,c%2,seeds()),b(g,g.edges,false,(c/2)%2,seeds());
    Probe probe(g,seeds());std::array<double,6> sums{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(probe.p);b.sweep(probe.p);if(j<0)continue;
        auto row=probe.observe(a,b);
        for(int i=0;i<3;++i)sums[i]+=row[i];
        sums[3]+=row[4];
        if(row[0]>0){
            auto score=observe_tree(probe);
            sums[4]+=row[0]*score.upper;sums[5]+=row[0]*score.same_block;
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<c<<' '<<burn<<' '<<sweeps;
    for(double val:sums)std::cout<<' '<<val;
    std::cout<<'\n';
}
#endif

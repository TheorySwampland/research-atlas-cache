// Physical nonzero simple-edge support, with individual unit multiplicities retained separately.
#pragma once
#include <algorithm>
#include <array>
#include <climits>
#include <cmath>
#include <vector>
#include <gmpxx.h>

struct BlockCore {
    const Pool& pool;
    std::vector<int> seen, low, parent, parent_edge, next, edge_stack, stack, degree_stamp;
    std::vector<std::vector<int>> block_edges, member, incident;
    std::vector<int> tree_parent, order, subtree, median, physical_hull, balanced_sites;
    int unique_block=-1, count=0;
    explicit BlockCore(const Pool& p):pool(p),seen(p.adj.size()),low(seen.size()),
        parent(seen.size()),parent_edge(seen.size()),next(seen.size()),degree_stamp(seen.size(),-1),
        incident(seen.size()),physical_hull(seen.size()) {}
    void extract(int last) {
        int id=block_edges.size(); block_edges.emplace_back();member.emplace_back();
        while(true) {
            int e=edge_stack.back();edge_stack.pop_back();block_edges.back().push_back(e);
            auto [a,b]=pool.edges[e];for(int u:{a,b})if(degree_stamp[u]!=id){
                degree_stamp[u]=id;member.back().push_back(u);incident[u].push_back(id);
            }
            if(e==last)break;
        }
    }
    void scan(const std::array<int,4>& ends) {
        int n=seen.size();block_edges.clear();member.clear();balanced_sites.clear();
        std::fill(seen.begin(),seen.end(),0);std::fill(degree_stamp.begin(),degree_stamp.end(),-1);
        for(auto& l:incident)l.clear();
        int start=ends[0],clock=1;seen[start]=low[start]=1;next[start]=0;parent[start]=-1;parent_edge[start]=-1;
        stack.push_back(start);
        while(!stack.empty()){
            int u=stack.back();
            if(next[u]==pool.deg[u]){
                stack.pop_back();int v=parent[u];if(v<0)continue;
                if(low[u]>=seen[v])extract(parent_edge[u]);
                low[v]=std::min(low[v],low[u]);continue;
            }
            int e=pool.adj[u][next[u]++];if(e==parent_edge[u]||pool.cap[e]==0)continue;
            auto [a,b]=pool.edges[e];int v=a+b-u;
            if(!seen[v]){
                edge_stack.push_back(e);seen[v]=low[v]=++clock;parent[v]=u;parent_edge[v]=e;
                next[v]=0;stack.push_back(v);
            }else if(seen[v]<seen[u]){edge_stack.push_back(e);low[u]=std::min(low[u],seen[v]);}
        }
        if(!edge_stack.empty())std::abort();
        count=block_edges.size();int N=n+count;tree_parent.assign(N,-2);subtree.assign(N,0);
        tree_parent[start]=-1;order.clear();order.push_back(start);
        for(size_t j=0;j<order.size();++j){
            int u=order[j];if(u<n){
                for(int id:incident[u]){int v=n+id;if(tree_parent[v]==-2){tree_parent[v]=u;order.push_back(v);}}
            }else for(int v:member[u-n])if(tree_parent[v]==-2){tree_parent[v]=u;order.push_back(v);}
        }
        for(int a:ends)++subtree[a];
        for(auto i=order.rbegin();i!=order.rend();++i)if(tree_parent[*i]>=0)subtree[tree_parent[*i]]+=subtree[*i];
        median.assign(N,0);std::fill(physical_hull.begin(),physical_hull.end(),0);unique_block=-1;int medblocks=0;
        for(int u:order){
            int biggest=4-subtree[u];
            if(u<n){for(int id:incident[u])if(tree_parent[n+id]==u)biggest=std::max(biggest,subtree[n+id]);}
            else {for(int v:member[u-n])if(tree_parent[v]==u)biggest=std::max(biggest,subtree[v]);}
            if(biggest>2)continue;
            median[u]=1;
            if(u<n){balanced_sites.push_back(u);physical_hull[u]=1;}
            else{++medblocks;unique_block=u-n;for(int v:member[u-n])physical_hull[v]=1;}
        }
        if(!balanced_sites.empty())unique_block=-1;
        else if(medblocks!=1)std::abort();
    }
    int gate(int node,int b) const {
        int bn=seen.size()+b;
        while(tree_parent[node]!=bn && tree_parent[node]!=-1)node=tree_parent[node];
        if(tree_parent[node]==bn)return node;
        return tree_parent[bn];
    }
};

struct BlockPosterior {
    const BlockCore& core;
    std::vector<int> index, vertices, parent, ancestor_edge, order, chord, parity, states, zero, chord_set;
    using Integer=mpz_class;
    std::vector<std::array<Integer,8>> edge_weight;
    std::vector<Integer> totals, nonzero_product;
    explicit BlockPosterior(const BlockCore& g):core(g),index(g.seen.size(),-1) {}
    bool solve(int b,const std::array<int,4>& ends) {
        vertices=core.member[b];auto& edges=core.block_edges[b];int n=vertices.size(),m=edges.size();
        const int choices_max=18000;
        if(m-n+1>8 || n>240)return false;
        for(int j=0;j<n;++j)index[vertices[j]]=j;
        parent.assign(n,-2);ancestor_edge.resize(n);order={0};parent[0]=-1;
        std::vector<std::vector<std::pair<int,int>>> adj(n);
        for(int i=0;i<m;++i){auto [a,bb]=core.pool.edges[edges[i]];int u=index[a],v=index[bb];
            adj[u].push_back({v,i});adj[v].push_back({u,i});}
        chord_set.assign(m,1);
        for(size_t j=0;j<order.size();++j){int u=order[j];for(auto [v,e]:adj[u])if(parent[v]==-2){
            parent[v]=u;ancestor_edge[v]=e;chord_set[e]=0;order.push_back(v);}}
        chord.clear();for(int i=0;i<m;++i)if(chord_set[i])chord.push_back(i);
        std::vector<std::vector<int>> allowed;edge_weight.assign(m,{});
        int choices=1;
        for(int i=0;i<m;++i){
            std::array<Integer,8> w{};w[0]=1;
            for(int j=0;j<core.pool.cap[edges[i]];++j){std::array<Integer,8> next{};
                for(int k=0;k<8;++k)next[k]=w[k]+w[k^1]+w[k^2]+w[k^4];w=next;}
            edge_weight[i]=w;
            if(chord_set[i]){allowed.emplace_back();for(int k=0;k<8;++k)if(w[k])allowed.back().push_back(k);
                if(choices>choices_max/int(allowed.back().size()))return false;
                choices*=allowed.back().size();}
        }
        std::vector<int> base(n);
        for(int i=0;i<3;++i)base[index[core.gate(ends[i],b)]]^=1<<i;
        totals.assign(n,0);zero.resize(n);nonzero_product.resize(n);states.resize(n);
        for(int k=0;k<choices;++k){
            int code=k;parity=base;Integer anchor=1;int dead=0;
            for(size_t j=0;j<chord.size();++j){
                int digit=code%allowed[j].size();code/=allowed[j].size();int q=allowed[j][digit],e=chord[j];
                auto [a,bb]=core.pool.edges[edges[e]];parity[index[a]]^=q;parity[index[bb]]^=q;
                anchor*=edge_weight[e][q];
            }
            for(int u=n-1;u>=1;--u){int v=order[u];states[v]=parity[v];parity[parent[v]]^=parity[v];
                const auto& w=edge_weight[ancestor_edge[v]][states[v]];if(w)anchor*=w;else ++dead;}
            if(parity[0]!=7)std::abort();
            zero[0]=dead;nonzero_product[0]=anchor;if(!dead)totals[0]+=anchor;
            for(int j=1;j<n;++j){int v=order[j],p=parent[v],e=ancestor_edge[v],q=states[v];
                const auto& a=edge_weight[e][q];const auto& bb=edge_weight[e][q^7];
                zero[v]=zero[p]+int(bb==0)-int(a==0);nonzero_product[v]=nonzero_product[p];
                if(a!=0&&a!=1)nonzero_product[v]/=a;if(bb!=0&&bb!=1)nonzero_product[v]*=bb;
                if(!zero[v])totals[v]+=nonzero_product[v];
            }
        }
        return true;
    }
};

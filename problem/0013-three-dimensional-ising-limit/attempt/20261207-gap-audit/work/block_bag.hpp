#pragma once
#include <queue>
#include <unordered_set>

// Degree-two paths are suppressed without changing the maximum over the global core.
// The reported treewidth is the largest current degree in one explicitly completed elimination.
struct BlockWidth {
    std::vector<int> index;
    explicit BlockWidth(int n):index(n,-1){}
    std::pair<int,int> profile(const BlockCore& g,int b,const std::array<int,4>& ends){
        auto& vs=g.member[b];int n=vs.size();for(int i=0;i<n;++i)index[vs[i]]=i;
        std::vector<std::unordered_set<int>> adj(n);
        for(int e:g.block_edges[b]){auto [i,j]=g.pool.edges[e];int a=index[i],c=index[j];adj[a].insert(c);adj[c].insert(a);}
        std::vector<bool> terminals(n),alive(n,true);
        for(int t:ends)terminals[index[g.gate(t,b)]]=true;
        int kernel=0;for(int i=0;i<n;++i)kernel+=terminals[i]||adj[i].size()!=2;
        using Entry=std::pair<int,int>;std::priority_queue<Entry,std::vector<Entry>,std::greater<Entry>> todo;
        for(int i=0;i<n;++i)todo.push({int(adj[i].size()),i});
        int width=0;
        while(!todo.empty()){
            auto [d,u]=todo.top();todo.pop();if(!alive[u]||d!=int(adj[u].size()))continue;
            if(d>8)return {kernel,9};
            alive[u]=false;width=std::max(width,d);
            for(int v:adj[u]){adj[v].erase(u);for(int z:adj[u])if(z!=v)adj[v].insert(z);
                todo.push({int(adj[v].size()),v});}
        }
        return {kernel,width};
    }
};

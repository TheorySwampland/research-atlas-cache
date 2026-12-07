// The source path is retained on each forced odd edge. All remaining odd bits
// are uniform solutions of the residual vertex-parity equations.
struct PinnedCycleSampler {
    Components forest, trace;
    vector<vector<std::pair<int,int>>> tree;
    vector<int> parent, order;
    vector<unsigned char> parity;
    explicit PinnedCycleSampler(int n):forest(n),trace(n),tree(n),parent(n),parity(n){}
    bool hit(const vector<Edge>& edges,const vector<unsigned char>& open,
             const vector<unsigned char>& fixed,int x,int y,const vector<unsigned char>& target,
             std::mt19937_64& rng) {
        forest.reset();trace.reset();order.clear();
        std::fill(parity.begin(),parity.end(),0);
        std::fill(parent.begin(),parent.end(),-2);
        for(auto& a:tree)a.clear();
        parity[x]^=1;parity[y]^=1;
        for(int e=0;e<int(edges.size());++e)if(open[e]){
            auto [u,v]=edges[e];
            if(fixed[e]){trace.join(u,v);parity[u]^=1;parity[v]^=1;}
            else if(forest.join(u,v)){tree[u].emplace_back(v,e);tree[v].emplace_back(u,e);}
            else if(rng()>>63){trace.join(u,v);parity[u]^=1;parity[v]^=1;}
        }
        for(int u=0;u<int(tree.size());++u)if(parent[u]==-2){
            if(tree[u].empty()){assert(!parity[u]);continue;}
            parent[u]=-1;size_t i=order.size();order.push_back(u);
            while(i<order.size()){
                int a=order[i++];
                for(auto [b,e]:tree[a])if(parent[b]==-2){
                    parent[b]=a;order.push_back(b);
                }
            }
        }
        for(auto it=order.rbegin();it!=order.rend();++it){
            int v=*it,u=parent[v];
            if(u<0){assert(!parity[v]);continue;}
            if(parity[v]){trace.join(u,v);parity[u]^=1;}
        }
        int root=trace.root(x);assert(root==trace.root(y));
        for(int i=0;i<int(target.size());++i)if(target[i]&&trace.root(i)==root)return true;
        return false;
    }
};

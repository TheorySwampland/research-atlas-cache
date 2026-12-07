// Superlevel components give a tree of bags. Each bag contains its own layer
// together with all neighbors of its outer component in the preceding layer.
#pragma once
struct RadialMeasurement {
    int largest_bag=0,largest_gate=0,anchor=-1,median_count=0;
    double required_scale=0;
};

class RadialTree {
    struct Bag {
        vector<int> vertices,gate;
        int parent=-1,terminals=0,largest_child=0;
        bool median=false;
    };
    const Pool& pool;
    int width;
    Components components;
    vector<int> bag_of,stamp,node_for;
    int epoch=0;
    array<int,3> position(int v) const {
        return {v%width,v/width%width,v/(width*width)};
    }
    int diameter(const vector<int>& vs) const {
        array<int,3> lo{INT_MAX,INT_MAX,INT_MAX},hi{-1,-1,-1};
        for(int v:vs){auto a=position(v);for(int j=0;j<3;++j){
            lo[j]=std::min(lo[j],a[j]);hi[j]=std::max(hi[j],a[j]);}}
        int value=0;for(int j=0;j<3;++j)if(hi[j]>=0)value=std::max(value,hi[j]-lo[j]);
        return value;
    }
    double cost(const vector<int>& vs,int diam,int anchor,double exponent) const {
        if(!diam)return 0;
        int d=INT_MAX;
        for(int v:vs)d=std::min(d,distance(v,anchor));
        return diam/std::pow(1.+d,exponent);
    }
public:
    RadialTree(const Pool& p,int w):pool(p),width(w),components(p.adj.size()),
        bag_of(p.adj.size()),stamp(p.adj.size()),node_for(p.adj.size()){}
    int distance(int v,int u) const {
        auto a=position(v),b=position(u);int d=0;
        for(int j=0;j<3;++j)d=std::max(d,std::abs(a[j]-b[j]));return d;
    }
    RadialMeasurement run(const vector<int>& vertices,const vector<int>& radius,int center,
                          const array<int,4>& terminals) {
        int max_r=0;
        for(int v:vertices){max_r=std::max(max_r,radius[v]);components.parent[v]=-1;}
        vector<vector<int>> layer(max_r+1);
        for(int v:vertices)layer[radius[v]].push_back(v);
        vector<Bag> bags;
        for(int r=max_r;r>=0;--r){
            ++epoch;
            for(int v:layer[r])for(int j=0;j<pool.deg[v];++j){
                int e=pool.adj[v][j];if(!pool.cap[e])continue;
                auto [a,b]=pool.edges[e];int u=a+b-v;
                if(radius[u]>=r)components.join(u,v);
            }
            for(int v:layer[r]){
                int root=components.root(v);
                if(stamp[root]!=epoch){stamp[root]=epoch;node_for[root]=int(bags.size());bags.emplace_back();}
                int id=node_for[root];bag_of[v]=id;bags[id].vertices.push_back(v);
            }
            for(int v:layer[r]){
                int id=bag_of[v],nchild=0;array<int,6> children{};
                for(int j=0;j<pool.deg[v];++j){
                    int e=pool.adj[v][j];if(!pool.cap[e])continue;
                    auto [a,b]=pool.edges[e];int u=a+b-v;
                    if(radius[u]!=r+1)continue;int child=bag_of[u];
                    if(std::find(children.begin(),children.begin()+nchild,child)!=children.begin()+nchild)continue;
                    children[nchild++]=child;
                    if(bags[child].parent>=0&&bags[child].parent!=id)std::abort();
                    bags[child].parent=id;bags[child].vertices.push_back(v);bags[child].gate.push_back(v);
                }
            }
        }
        for(int v:terminals)++bags[bag_of[v]].terminals;
        for(int i=0;i<int(bags.size());++i){
            Bag& b=bags[i];
            if(b.parent<0){if(i+1!=int(bags.size())||b.terminals!=4)std::abort();continue;}
            if(b.parent<=i||b.gate.empty())std::abort();
            auto& parent=bags[b.parent];parent.terminals+=b.terminals;
            parent.largest_child=std::max(parent.largest_child,b.terminals);
        }
        RadialMeasurement out;int best=INT_MAX;
        for(auto& b:bags){
            b.median=std::max(4-b.terminals,b.largest_child)<=2;
            if(!b.median)continue;
            ++out.median_count;
            for(int v:b.vertices){
                int d=distance(v,center);
                if(d<best||(d==best&&v<out.anchor)){out.anchor=v;best=d;}
            }
        }
        if(out.anchor<0)std::abort();
#ifdef RADIAL_BAG_CHECK
        // Independent tree-decomposition axioms, used only by the small-graph verifier.
        vector<vector<int>> owners(pool.adj.size());
        for(int i=0;i<int(bags.size());++i)for(int v:bags[i].vertices)owners[v].push_back(i);
        for(int v:vertices){
            if(owners[v].empty())std::abort();
            int links=0;
            for(int id:owners[v]){
                int par=bags[id].parent;
                bool shared=std::binary_search(owners[v].begin(),owners[v].end(),par);
                bool gate=std::find(bags[id].gate.begin(),bags[id].gate.end(),v)!=bags[id].gate.end();
                if(gate!=shared)std::abort();
                links+=shared;
            }
            if(links+1!=int(owners[v].size()))std::abort();
            for(int j=0;j<pool.deg[v];++j){
                int e=pool.adj[v][j];if(!pool.cap[e])continue;
                auto [a,b]=pool.edges[e];int u=a+b-v;
                bool covered=false;for(int id:owners[v])
                    covered|=std::binary_search(owners[u].begin(),owners[u].end(),id);
                if(!covered)std::abort();
            }
        }
#endif
        for(const auto& b:bags){
            if(b.median){
                int diam=diameter(b.vertices);out.largest_bag=std::max(out.largest_bag,diam);
                out.required_scale=std::max(out.required_scale,cost(b.vertices,diam,out.anchor,.5));
            }
            if(b.parent>=0&&(b.median||bags[b.parent].median)){
                int diam=diameter(b.gate);out.largest_gate=std::max(out.largest_gate,diam);
                out.required_scale=std::max(out.required_scale,cost(b.gate,diam,out.anchor,.125));
            }
        }
        return out;
    }
};

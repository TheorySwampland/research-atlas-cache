// W chain warmup sweeps; independent physical FK pairs in a free W x W x 2W box.
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"
#undef ROOT_FRAGMENT_NO_MAIN

struct Adjacency {
    vector<std::array<int,6>> links;
    vector<int> degree;
    explicit Adjacency(const Sample& s):links(s.size),degree(s.size,0) {
        for(int e=0;e<int(s.edges.size());++e) {
            auto [u,v]=s.edges[e];
            links[u][degree[u]++]=e; links[v][degree[v]++]=e;
        }
    }
};

// Vertices common to every x-y FK path, computed by DFS articulation tests.
struct Mandatory {
    vector<int> seen,low,parent,edge_to_parent,next_edge,stack,vertices,last;
    explicit Mandatory(int n):seen(n,0),low(n),parent(n),edge_to_parent(n),next_edge(n) {}
    void trace(const Sample& s,const Adjacency& adj,int x,int y) {
        vertices.clear();
        if(x==y) {vertices.push_back(x);return;}
        for(int u:last)seen[u]=0;
        last.clear();stack.clear();int time=1;
        stack.push_back(x);last.push_back(x);seen[x]=low[x]=1;parent[x]=-1;
        edge_to_parent[x]=-1;next_edge[x]=0;
        while(!stack.empty()) {
            int u=stack.back();
            if(next_edge[u]==adj.degree[u]){
                stack.pop_back();
                if(parent[u]>=0)low[parent[u]]=std::min(low[parent[u]],low[u]);
                continue;
            }
            int e=adj.links[u][next_edge[u]++];
            if(e==edge_to_parent[u]||!s.open[e])continue;
            auto [i,j]=s.edges[e];int v=i+j-u;
            if(seen[v]){low[u]=std::min(low[u],seen[v]);continue;}
            seen[v]=low[v]=++time;parent[v]=u;edge_to_parent[v]=e;next_edge[v]=0;
            stack.push_back(v);last.push_back(v);
        }
        if(!seen[y])std::abort();
        vertices.push_back(y);
        for(int child=y;parent[child]>=0;child=parent[child]){
            int p=parent[child];
            if(p==x||low[child]>=seen[p])vertices.push_back(p);
        }
    }
};

struct Layer {
    Sample s;
    WindowMass mass;
    Components single_current;
    vector<unsigned char> occupied;
    std::mt19937_64 select;
    Mandatory mandatory;
    int x,y;
    double q,m4;
    Layer(int w,int levels,Bits seed,bool cold):
        s(w,levels-1,1,false,.221654626,seed,cold),mass(s.size),single_current(s.size),
        select(seed^0x619bc3130b2ULL),mandatory(s.size){}
    void trace(const Points& f,const Adjacency& adj){
        s.sweep();mass.scan(s.fk,f);q=mass.cross;
        double sum4=0;
        for(int root:mass.touched){double a=mass.m[root][0];sum4+=a*a*a*a;}
        m4=3*q*q-2*sum4;
        auto pair=mass.draw_pair(s.fk,f,select);x=pair.first;y=pair.second;
        single_current.reset();s.add_current(single_current,x,y,&occupied);
        mandatory.trace(s,adj,x,y);
    }
};

// Vertices of the quotient are connected open-double components, including singletons.
// Parallel arcs do not affect vertex separation. Build just the selected FK component.
struct QuotientMandatory {
    vector<int> head,to,next,seen,low,parent,arc,stack,touched,answer;
    explicit QuotientMandatory(int n):head(n,-1),seen(n),low(n),parent(n),arc(n){}
    void trace(const Layer& l,const Adjacency& adj,Components& both) {
        answer.clear();
        int x=both.root(l.x),y=both.root(l.y);
        if(x==y){answer.push_back(x);return;}
        for(int u:touched){head[u]=-1;seen[u]=0;}
        touched.clear();to.clear();next.clear();stack.clear();
        auto add=[&](int u,int v){
            if(head[u]<0)touched.push_back(u);
            next.push_back(head[u]);to.push_back(v);head[u]=int(to.size())-1;
        };
        // x != y in this quotient implies distinct original endpoints, so
        // mandatory.last contains exactly the complete selected physical FK component.
        for(int u:l.mandatory.last) for(int k=0;k<adj.degree[u];++k){
            int e=adj.links[u][k];auto [a,b]=l.s.edges[e];
            if(a!=u||!l.s.open[e])continue;
            int h=both.root(a),j=both.root(b);
            if(h!=j){add(h,j);add(j,h);}
        }
        int time=1;stack.push_back(x);seen[x]=low[x]=1;parent[x]=-1;arc[x]=head[x];
        while(!stack.empty()){
            int u=stack.back();
            if(arc[u]<0){stack.pop_back();if(parent[u]>=0)low[parent[u]]=std::min(low[parent[u]],low[u]);continue;}
            int a=arc[u],v=to[a];arc[u]=next[a];
            if(v==parent[u])continue;
            if(seen[v]){low[u]=std::min(low[u],seen[v]);continue;}
            seen[v]=low[v]=++time;parent[v]=u;arc[v]=head[v];stack.push_back(v);
        }
        if(!seen[y])std::abort();
        answer.push_back(y);
        for(int child=y;parent[child]>=0;child=parent[child]){
            int p=parent[child];if(p==x||low[child]>=seen[p])answer.push_back(p);
        }
    }
};

#ifndef DOUBLE_FK_PARITY_NO_MAIN
int main(int argc,char**argv){
    if(argc!=5&&argc!=6)return 1;
    bool quotient=argc==6&&std::string(argv[5])=="quotient";if(argc==6&&!quotient)return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w>64||w%8||chain<0||warm<0||steps<1)return 1;
    int levels=2*w;auto blocks=windows(w,levels);
    Points f;
    for(auto& block:blocks)for(auto a:block)f[0].push_back({a.v,a.weight*.5});
    f[1]=f[0];
    Bits seed=0x951e371aa5ULL+6670283ULL*w+2091049ULL*chain;
    Layer a(w,levels,seed^0x991725a5ULL,chain%2==0),b(w,levels,seed^0x48cca019ULL,chain%2!=0);
    Adjacency adj(a.s);
    QuotientMandatory quotient_core(a.s.size);vector<int> first_core;
    Components odd(a.s.size),twice(a.s.size),native(a.s.size);
    vector<unsigned char> marked(a.s.size,0),marked_vertex(a.s.size,0);
    for(int i=0;i<warm;++i){a.s.sweep();b.s.sweep();}
    double weight=0,weight2=0,odd_only=0,full=0,standard=0,direct=0,by_double=0,endpoint=0,
           qa=0,qb=0,fourth=0,quotient_any=0,quotient_internal=0,old_internal=0;
    for(int i=0;i<steps;++i) {
        a.trace(f,adj);b.trace(f,adj);
        double h=a.q*b.q;weight+=h;weight2+=h*h;
        qa+=a.q;qb+=b.q;fourth+=(a.m4+b.m4)/2;
        odd.reset();twice.reset();native.reset();
        for(size_t e=0;e<a.s.edges.size();++e){
            auto [u,v]=a.s.edges[e];
            if(a.s.odd[e]||b.s.odd[e])odd.join(u,v);
            if(a.s.open[e]&&b.s.open[e])twice.join(u,v);
            if(a.occupied[e]||b.occupied[e])native.join(u,v);
        }
        if(odd.root(a.x)!=odd.root(a.y)||odd.root(b.x)!=odd.root(b.y))std::abort();
        bool first=odd.root(a.x)==odd.root(b.x);
        bool current=native.root(a.x)==native.root(b.x);
        bool common=false,linked=false,ends=false;
        for(int u:a.mandatory.vertices){marked[twice.root(u)]=1;marked_vertex[u]=1;}
        for(int v:b.mandatory.vertices){common|=marked_vertex[v];linked|=marked[twice.root(v)];}
        for(int u:a.mandatory.vertices){marked[twice.root(u)]=0;marked_vertex[u]=0;}
        for(int u:{a.x,a.y})for(int v:{b.x,b.y})ends|=twice.root(u)==twice.root(v);
        bool shared_quotient=false,internal=false,physical_internal=false;
        if(quotient){
            int ax=twice.root(a.x),ay=twice.root(a.y),bx=twice.root(b.x),by=twice.root(b.y);
            auto interior=[&](int v){return v!=ax&&v!=ay&&v!=bx&&v!=by;};
            for(int u:a.mandatory.vertices)marked[twice.root(u)]=1;
            for(int v:b.mandatory.vertices){int k=twice.root(v);physical_internal|=interior(k)&&marked[k];}
            for(int u:a.mandatory.vertices)marked[twice.root(u)]=0;
            quotient_core.trace(a,adj,twice);first_core=quotient_core.answer;
            quotient_core.trace(b,adj,twice);
            for(int u:first_core)marked[u]=1;
            for(int v:quotient_core.answer)if(marked[v]){shared_quotient=true;internal|=interior(v);}
            for(int u:first_core)marked[u]=0;
        }
        for(size_t e=0;e<a.s.edges.size();++e)if(a.s.open[e]&&b.s.open[e]){
            auto [u,v]=a.s.edges[e];odd.join(u,v);
        }
        bool complete=odd.root(a.x)==odd.root(b.x);
        if((first&&!complete)||(common&&!first)||(ends&&!linked)||(linked&&!complete)||(first&&!current))std::abort();
        if(quotient&&((linked&&!shared_quotient)||(shared_quotient&&!complete)||(physical_internal&&!internal)))std::abort();
        quotient_any+=h*shared_quotient;quotient_internal+=h*internal;old_internal+=h*physical_internal;
        odd_only+=h*first;full+=h*complete;standard+=h*current;direct+=h*common;
        by_double+=h*linked;endpoint+=h*ends;
    }
    std::cout<<w<<'\t'<<chain<<'\t'<<warm<<'\t'<<steps<<std::setprecision(16)
        <<'\t'<<qa<<'\t'<<qb<<'\t'<<weight<<'\t'<<weight2<<'\t'<<fourth
        <<'\t'<<odd_only<<'\t'<<full<<'\t'<<standard<<'\t'<<direct<<'\t'<<by_double<<'\t'<<endpoint;
    if(quotient)std::cout<<'\t'<<quotient_any<<'\t'<<quotient_internal<<'\t'<<old_internal;
    std::cout<<'\n';
}
#endif

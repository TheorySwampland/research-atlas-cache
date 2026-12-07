// W chain warmup sweeps. The source units, windows and free boxes are shared with the magnetic overlap experiment.
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"
#undef ROOT_FRAGMENT_NO_MAIN
#include <numeric>

struct MagneticLayer {
    Sample fk;
    WindowMass mass;
    Components temporary;
    int x,y;
    std::mt19937_64 choose;
    MagneticLayer(int w,Bits seed,bool cold):
        fk(w,2*w-1,1,false,.221654626,seed,cold),mass(fk.size),temporary(fk.size),choose(seed^0xffb9e907ULL){}
    void next(const Points& f) {
        fk.sweep();mass.scan(fk.fk,f);
        auto ends=mass.draw_pair(fk.fk,f,choose);x=ends.first;y=ends.second;
        temporary.reset();fk.add_current(temporary,x,y);
    }
};

struct Bond { int u,v; bool odd; };

// Labels in the quotient are small indices local to the selected blue physical cluster.
// Layer cuts in the forest contraction use disjoint independent chord sets.
struct RingPrice { double all=0,wide=0; };
RingPrice ring_price(int x,int y,Components& forest,const vector<unsigned char>& target,
                     const vector<Bond>& bonds) {
    const int n=target.size();
    x=forest.root(x);y=forest.root(y);if(x==y)return {};
    vector<vector<int>> adj(n);
    for(const auto& b:bonds)if(!target[b.u]&&!target[b.v]) {
        int u=forest.root(b.u),v=forest.root(b.v);
        if(u!=v){adj[u].push_back(v);adj[v].push_back(u);}
    }
    RingPrice out;
    for(int start:{x,y}) {
        int end=start==x?y:x;
        vector<int> d(n,-1),queue{start},width;d[start]=0;
        for(size_t i=0;i<queue.size();++i) {
            int u=queue[i];
            if(d[end]>=0&&d[u]>=d[end])break;
            if(int(width.size())==d[u])width.push_back(0);
            for(int v:adj[u]) {
                if(d[v]<0){d[v]=d[u]+1;queue.push_back(v);}
                if(d[v]==d[u]+1)++width[d[u]];
            }
        }
        if(d[end]<0)return {1,0};
        double log_fail=0,log_wide=0;
        for(int k:width) {
            if(k<1)std::abort();
            double term=std::log1p(-std::ldexp(1.,-k));
            log_fail+=term;
            if(k>=3)log_wide+=term;
        }
        out.all=std::max(out.all,-std::expm1(log_fail));
        out.wide=std::max(out.wide,-std::expm1(log_wide));
    }
    return out;
}

struct TargetGraph {
    vector<int> index,labels;
    vector<unsigned char> target;
    vector<Bond> edges;
    explicit TargetGraph(int n):index(n,-1){}
    int vertex(int label) {
        if(index[label]<0){index[label]=int(labels.size());labels.push_back(label);}
        return index[label];
    }
    // Ring distances and the spanning tree depend only on the graph and red target.
    // The odd bit on chords is then a physical fair independent Bernoulli bit.
    std::array<bool,3> measure(MagneticLayer& blue,Components& twice,Components& red,int red_root,
                          const vector<unsigned char>& near,RingPrice* price) {
        for(int l:labels)index[l]=-1;
        labels.clear();edges.clear();
        int x=vertex(twice.root(blue.x)),y=vertex(twice.root(blue.y));
        if(x==y)return {};
        int source=blue.fk.fk.root(blue.x);
        for(int e=0;e<int(blue.fk.edges.size());++e)if(blue.fk.open[e]) {
            auto [u,v]=blue.fk.edges[e];
            if(blue.fk.fk.root(u)!=source)continue;
            int a=vertex(twice.root(u)),b=vertex(twice.root(v));
            if(a!=b)edges.push_back({a,b,bool(blue.fk.odd[e])});
        }
        const int n=labels.size();target.resize(n);
        vector<int> distance(n,-1),queue,head(n,-1),to(2*edges.size()),next(2*edges.size());
        for(int v=0;v<n;++v) {
            int l=labels[v];target[v]=!near[l]&&red.root(l)==red_root;
            if(target[v]){distance[v]=0;queue.push_back(v);}
        }
        if(queue.empty())return {};
        if(target[x]||target[y])std::abort();
        for(int e=0;e<int(edges.size());++e) {
            const auto& b=edges[e];to[2*e]=b.v;next[2*e]=head[b.u];head[b.u]=2*e;
            to[2*e+1]=b.u;next[2*e+1]=head[b.v];head[b.v]=2*e+1;
        }
        vector<unsigned char> tree(edges.size());
        Components span(n);
        for(size_t q=0;q<queue.size();++q) {
            int v=queue[q];
            for(int a=head[v];a>=0;a=next[a]) {
                int u=to[a];if(distance[u]>=0)continue;
                distance[u]=distance[v]+1;queue.push_back(u);
                tree[a/2]=1;span.join(u,v);
            }
        }
        if(int(queue.size())!=n)std::abort();
        // Join the rooted trees in increasing distance to the target (stable edge order in ties).
        int maxdist=distance[queue.back()];
        vector<vector<int>> by_distance(maxdist+1);
        for(int e=0;e<int(edges.size());++e)if(!tree[e]) {
            auto b=edges[e];by_distance[std::max(distance[b.u],distance[b.v])].push_back(e);
        }
        for(const auto& group:by_distance)for(int e:group) {
            auto b=edges[e];tree[e]=span.join(b.u,b.v);
        }
        Components orig(n),coforest(n),actual(n),forest(n);
        for(int e=0;e<int(edges.size());++e) {
            auto b=edges[e];if(target[b.u]||target[b.v])continue;
            orig.join(b.u,b.v);
            if(price&&tree[e])forest.join(b.u,b.v);
            if(tree[e]||b.odd)coforest.join(b.u,b.v);
            if(b.odd)actual.join(b.u,b.v);
        }
        if(price)*price=ring_price(x,y,forest,target,edges);
        return {orig.root(x)!=orig.root(y),coforest.root(x)!=coforest.root(y),actual.root(x)!=actual.root(y)};
    }
};

int main(int argc,char**argv) {
    bool rings=argc==6&&std::string(argv[5])=="rings";
    if(argc!=5&&!rings)return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w%8||w>64||chain<0||warm<0||steps<1)return 1;
    Bits seed=0x26d80e5a5941ULL+Bits(w)*9932419+Bits(chain)*8743731;
    MagneticLayer a(w,seed^0x457867ULL,chain%2==0),b(w,seed^0x641599ULL,chain%2!=0);
    int n=a.fk.volume;
    Points f;for(auto& window:windows(w,2*w))for(auto s:window)f[0].push_back({s.v,.5*s.weight});
    f[1]=f[0];
    Components twice(n),red(n),blue(n),joined(n);
    vector<unsigned char> near(n);vector<int> touched;
    TargetGraph g(n);
    for(int s=0;s<warm;++s){a.fk.sweep();b.fk.sweep();}
    // Observables share the same red, blue, sources, and sampled parity bits.
    std::array<double,12> sum{};
    for(int s=0;s<steps;++s) {
        a.next(f);b.next(f);double h=a.mass.cross*b.mass.cross;sum[0]+=h;sum[1]+=h*h;
        twice.reset();red.reset();blue.reset();joined.reset();
        for(size_t e=0;e<a.fk.edges.size();++e) {
            auto [u,v]=a.fk.edges[e];
            if(a.fk.odd[e])red.join(u,v);
            if(b.fk.odd[e])blue.join(u,v);
            if(a.fk.odd[e]||b.fk.odd[e])joined.join(u,v);
            if(a.fk.open[e]&&b.fk.open[e])twice.join(u,v);
        }
        bool pure=joined.root(a.x)==joined.root(b.x);sum[2]+=h*pure;
        for(int v=0;v<n;++v)if(twice.parent[v]>=0){
            int l=twice.root(v);red.join(v,l);blue.join(v,l);joined.join(v,l);
        }
        bool full=joined.root(a.x)==joined.root(b.x);sum[3]+=h*full;
        if(pure&&!full)std::abort();
        if(!full&&!rings)continue;
        int ar=red.root(a.x),br=blue.root(b.x);
        if(red.root(a.y)!=ar||blue.root(b.y)!=br)std::abort();
        for(int l:touched)near[l]=0;
        touched.clear();
        int r=(w+7)/8;
        for(int center:{a.x,a.y,b.x,b.y}){
            int x=center%w,y=center/w%w,z=center/(w*w);
            for(int dz=1-r;dz<r;++dz)for(int dy=1-r+std::abs(dz);dy<r-std::abs(dz);++dy) {
                int d=r-1-std::abs(dz)-std::abs(dy);
                if(z+dz<0||z+dz>=2*w||y+dy<0||y+dy>=w)continue;
                for(int i=std::max(0,x-d);i<=std::min(w-1,x+d);++i) {
                    int l=twice.root(((z+dz)*w+y+dy)*w+i);
                    if(!near[l]){near[l]=1;touched.push_back(l);}
                }
            }
        }
        bool direct=false,far=false;
        for(int v=0;v<n&&!far;++v)if(twice.parent[v]<0&&red.root(v)==ar&&blue.root(v)==br) {
            direct=true;far|=!near[v];
        }
        sum[4]+=h*direct;sum[5]+=h*far;
        if(!far&&!rings)continue; // The realized deletion tests all imply far.
        if(!far) {
            // The ring prices average over fresh blue parity, so use a physical support test.
            int physical=b.fk.fk.root(b.x);bool possible=false;
            for(int v=0;v<n&&!possible;++v)if(twice.parent[v]<0&&!near[v]&&
                red.root(v)==ar&&b.fk.fk.root(v)==physical)possible=true;
            if(!possible)continue;
        }
        RingPrice price;
        auto test=g.measure(b,twice,red,ar,near,rings?&price:nullptr);
        if(test[2]&&!far)std::abort();
        sum[10]+=h*price.all;sum[11]+=h*price.wide;
        if((test[0]&&!test[1])||(test[1]&&!test[2]))std::abort();
        for(int i=0;i<3;++i)sum[6+i]+=h*test[i];
        sum[9]+=h*(test[1]&&!test[0]);
    }
    std::cout<<w<<'\t'<<chain<<'\t'<<warm<<'\t'<<steps<<std::setprecision(15);
    for(int i=0;i<(rings?12:10);++i)std::cout<<'\t'<<sum[i];
    std::cout<<'\n';
}

// Conditional paired-source resplitting. Retains both native integer sums.
#define FIVE_BOX_DECODER_NO_MAIN
#include "five_box_decoder.cpp"
#include <deque>
#include <limits>

struct ActiveGraph {
    vector<Edge> edges;
    vector<array<int,4>> load;
    vector<vector<int>> adj;
    
    vector<char> in_domain;
};

struct PairedGroup {
    const ActiveGraph& g;
    vector<int> cap, parent_edge,order;
    vector<char> required,bridge,tree;
    int components=0;
    PairedGroup(const ActiveGraph& graph,int mask,int source,int target):g(graph),
        cap(g.edges.size()),parent_edge(g.adj.size(),-1),required(g.adj.size()),
        bridge(cap.size()),tree(cap.size()){
        for(size_t e=0;e<cap.size();++e)for(int i=0;i<4;++i)if(mask&(1<<i))cap[e]+=g.load[e][i];
        vector<int> low(g.adj.size()),disc(g.adj.size()),next(g.adj.size()),stack;
        int time=0;
        auto dfs=[&](int root){
            ++components;stack.push_back(root);order.push_back(root);disc[root]=low[root]=++time;
            while(!stack.empty()){
                int v=stack.back();
                if(next[v]==int(g.adj[v].size())){
                    stack.pop_back();int e=parent_edge[v];if(e<0)continue;
                    auto [a,b]=g.edges[e];int u=a+b-v;low[u]=std::min(low[u],low[v]);
                    if(low[v]>disc[u])bridge[e]=1;
                    continue;
                }
                int e=g.adj[v][next[v]++];
                if(!cap[e]||e==parent_edge[v])continue;
                auto [a,b]=g.edges[e];int u=a+b-v;
                if(disc[u]){low[v]=std::min(low[v],disc[u]);continue;}
                parent_edge[u]=e;tree[e]=1;order.push_back(u);stack.push_back(u);
                disc[u]=low[u]=++time;
            }
        };
        dfs(source);
        if(!disc[target])std::abort();
        for(size_t v=0;v<g.adj.size();++v)if(!disc[v])dfs(v);
        required[source]=required[target]=1;
        for(int v=target;v!=source;){
            int e=parent_edge[v];auto [a,b]=g.edges[e];int u=a+b-v;
            if(low[v]>=disc[u])required[u]=1;
            v=u;
        }
    }
    bool blocked(int source,int target,const vector<char>& excluded)const{
        if(excluded[source]||excluded[target])return true;
        vector<char> seen=excluded;vector<int> queue{source};seen[source]=1;
        for(size_t k=0;k<queue.size();++k)for(int e:g.adj[queue[k]])if(cap[e]){
            auto [a,b]=g.edges[e];int v=a+b-queue[k];if(seen[v])continue;
            if(v==target)return false;
            seen[v]=1;queue.push_back(v);
        }
        return true;
    }
    int rank(const vector<char>& selected)const{
        Components cc(g.adj.size());int links=0,removed=0;
        for(size_t e=0;e<cap.size();++e){
            removed+=selected[e];if(cap[e]<=selected[e])continue;
            auto [a,b]=g.edges[e];links+=cc.join(a,b);
        }
        int cost=removed-int(g.adj.size())+links+components;
        if(cost<0||cost>removed)std::abort();return cost;
    }
    void draw(std::mt19937_64& rng,vector<char>& occupied,vector<int>& primary)const{
        // Sample independent chord bits of the uniformly even vacuum on unit edges;
        // the first copy of each physical DFS-tree edge carries the parity correction.
        vector<int> vacancy(cap.size());vector<char> odd(g.adj.size());
        for(size_t e=0;e<cap.size();++e){
            int units=cap[e]-tree[e],count=0;
            while(units>0){
                int n=std::min(units,63);
                auto mask=(Bits(1)<<n)-1;
                count+=__builtin_popcountll(rng()&mask);units-=n;
            }
            vacancy[e]=count;
            if(count&1){auto [a,b]=g.edges[e];odd[a]^=1;odd[b]^=1;}
        }
        for(auto it=order.rbegin();it!=order.rend();++it){
            int v=*it;if(!odd[v])continue;int e=parent_edge[v];if(e<0)std::abort();
            ++vacancy[e];auto [a,b]=g.edges[e];odd[a+b-v]^=1;
        }
        occupied.resize(cap.size());primary.resize(cap.size());
        for(size_t e=0;e<cap.size();++e){primary[e]=cap[e]-vacancy[e];occupied[e]=primary[e]>0;}
    }
};

struct Certificate {
    int rank;
    bool point,cut;
};

Certificate certify(const ActiveGraph& g,const PairedGroup& r,const PairedGroup& b,
                    const array<int,4>& ends){
    bool point=false;
    for(size_t i=0;i<g.adj.size();++i)point|=r.required[i]&&b.required[i];
    bool cut=point||r.blocked(ends[0],ends[1],b.required)||b.blocked(ends[2],ends[3],r.required);
    if(cut)return {0,point,true};
    const int inf=std::numeric_limits<int>::max();
    vector<int> distance(g.adj.size(),inf),pred(g.adj.size(),-1),which(g.adj.size());
    std::deque<int> queue;
    for(int i=0;i<int(g.adj.size());++i)if(r.required[i]){queue.push_back(i);distance[i]=0;}
    int finish=-1;
    while(!queue.empty()){
        int v=queue.front();queue.pop_front();
        if(b.required[v]){finish=v;break;}
        for(int e:g.adj[v]){
            int wr=!r.cap[e]?2:!(r.bridge[e]&&r.cap[e]==1);
            int wb=!b.cap[e]?2:!(b.bridge[e]&&b.cap[e]==1);
            int w=std::min(wr,wb);
            auto [a,c]=g.edges[e];int u=a+c-v;
            if(w>1||distance[u]<=distance[v]+w)continue;
            distance[u]=distance[v]+w;pred[u]=e;which[u]=wb<wr;
            if(w)queue.push_back(u);else queue.push_front(u);
        }
    }
    if(finish<0)std::abort();
    vector<char> chosen[2];
    for(auto& q:chosen)q.resize(g.edges.size());
    for(int v=finish;pred[v]>=0;){
        int e=pred[v];chosen[which[v]][e]=1;
        auto [a,b]=g.edges[e];v=a+b-v;
    }
    return {r.rank(chosen[0])+b.rank(chosen[1]),point,false};
}

struct AffineSplit {
    const ActiveGraph& g;
    vector<int> cap,order,parent,allocation;
    vector<char> tree,parity;
    AffineSplit(const ActiveGraph& graph,vector<int> units):g(graph),cap(std::move(units)),
        parent(g.adj.size(),-1),allocation(cap.size()),tree(cap.size()),parity(g.adj.size()){
        Components build(g.adj.size());vector<char> used(g.adj.size());
        for(size_t e=0;e<cap.size();++e){
            auto [a,b]=g.edges[e];if(cap[e]&&build.join(a,b))tree[e]=1;
        }
        for(int root=0;root<int(used.size());++root)if(!used[root]){
            size_t begin=order.size();order.push_back(root);used[root]=1;
            for(size_t k=begin;k<order.size();++k){
                int v=order[k];
                for(int e:g.adj[v])if(tree[e]){
                    auto [a,b]=g.edges[e];int u=a+b-v;if(used[u])continue;
                    used[u]=1;parent[u]=e;order.push_back(u);
                }
            }
        }
    }
    void draw(std::mt19937_64& rng,int a=-1,int b=-1){
        std::fill(parity.begin(),parity.end(),0);
        if(a>=0){parity[a]^=1;parity[b]^=1;}
        for(size_t e=0;e<cap.size();++e){
            int free_bits=cap[e]-tree[e],count=0;
            while(free_bits>0){
                int k=std::min(free_bits,63);count+=__builtin_popcountll(rng()&((Bits(1)<<k)-1));
                free_bits-=k;
            }
            allocation[e]=count;auto [u,v]=g.edges[e];
            if(count&1){parity[u]^=1;parity[v]^=1;}
        }
        for(auto it=order.rbegin();it!=order.rend();++it)if(parity[*it]){
            int e=parent[*it];if(e<0)std::abort();++allocation[e];
            auto [u,v]=g.edges[e];parity[u+v-*it]^=1;
        }
    }
};

// Recolor the connected bare sum. Optionally recolor the total vacuum as well.
int waiting(const ActiveGraph& g,const vector<int>& rp,const vector<int>& bp,
            const vector<int>& red_cap,const vector<int>& blue_cap,
            const array<int,4>& terminals,std::mt19937_64& rng,int limit,bool recolor_vacuum){
    vector<int> bare(rp.size()),total_vac(rp.size()),old_vac(rp.size());
    for(size_t e=0;e<bare.size();++e){
        bare[e]=rp[e]+bp[e];old_vac[e]=red_cap[e]-rp[e];
        total_vac[e]=red_cap[e]+blue_cap[e]-bare[e];
    }
    AffineSplit source(g,std::move(bare));
    std::unique_ptr<AffineSplit> vacuum;
    if(recolor_vacuum)vacuum=std::make_unique<AffineSplit>(g,total_vac);
    Components red(g.adj.size()),blue(g.adj.size());
    std::uniform_int_distribution<int> partner(1,3);
    for(int trial=1;trial<limit;++trial){
        int j=partner(rng);source.draw(rng,terminals[0],terminals[j]);
        if(vacuum)vacuum->draw(rng);
        auto& vr=vacuum?vacuum->allocation:old_vac;
        red.reset();blue.reset();
        for(size_t e=0;e<source.cap.size();++e){auto [a,b]=g.edges[e];
            if(vr[e]+source.allocation[e]>0)red.join(a,b);
            if(total_vac[e]-vr[e]+source.cap[e]-source.allocation[e]>0)blue.join(a,b);
        }
        int other=j==1?2:1,rr=red.root(terminals[0]),bb=blue.root(terminals[other]);
        for(size_t u=0;u<g.adj.size();++u)if(g.in_domain[u]&&red.root(u)==rr&&blue.root(u)==bb)return trial;
    }
    return limit;
}

struct Analyzer {
    static constexpr int fields=35;
    Pool& graph;
    std::mt19937_64 aux,bridge_rng,vacuum_rng;
    vector<array<int,4>> load;
    vector<int> local,previous;
    vector<char> zone;
    Analyzer(Pool& g,int w,int id):graph(g),aux(0x9c314db17ULL+Bits(w)*735517+Bits(id)*39827),
        bridge_rng(0x31fe803dafULL+Bits(w)*725327+Bits(id)*49613),vacuum_rng(0x82cabd951ULL+Bits(w)*57917+Bits(id)*58679),load(g.edges.size()),local(g.deg.size(),-1),zone(g.deg.size()){}
    void reset(){std::fill(load.begin(),load.end(),array<int,4>{});}
    void record(int e,int color,int units){load[e][color]+=units;}
    ActiveGraph compress(const vector<int>& domain,int source){
        for(int v:previous)local[v]=-1;
        previous.clear();previous.push_back(source);local[source]=0;
        for(int v:domain)zone[v]=1;
        ActiveGraph g;
        for(size_t k=0;k<previous.size();++k){
            int v=previous[k];g.in_domain.push_back(zone[v]);
            for(int j=0;j<graph.deg[v];++j){
                int e=graph.adj[v][j];if(!graph.cap[e])continue;
                auto [a,b]=graph.edges[e];int u=a+b-v;
                if(local[u]<0){local[u]=previous.size();previous.push_back(u);}
                if(v!=a)continue;
                g.edges.emplace_back(local[v],local[u]);g.load.push_back(load[e]);
            }
        }
        g.adj.resize(previous.size());
        for(size_t e=0;e<g.edges.size();++e){auto [a,b]=g.edges[e];g.adj[a].push_back(e);g.adj[b].push_back(e);}
        return g;
    }
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x){
        auto g=compress(domain,ends[0]);
        const int n=g.adj.size(),repeats=8;
        array<int,3> N{},rank{};
        array<double,3> hit{},direct{},inside{},xhit{},cut{},point{},cert{};
        array<double,3> boosted[5]{},mix[5]{},slow{},hard{},bounded{},long_wait{},mix2{},mix8{};
        array<int,4> t;
        for(int i=0;i<4;++i)t[i]=local[ends[i]];
        for(int j=0;j<3;++j){
            int partner=j+1,mask=1|(1<<partner);
            array<int,4> a{local[ends[0]],local[ends[partner]],0,0};
            int at=2;for(int i=1;i<4;++i)if(i!=partner)a[at++]=local[ends[i]];
            PairedGroup r(g,mask,a[0],a[1]),b(g,15^mask,a[2],a[3]);
            Components red(n),blue(n),joined(n);
            for(size_t e=0;e<g.edges.size();++e){
                auto [u,v]=g.edges[e];if(r.cap[e])red.join(u,v);if(b.cap[e])blue.join(u,v);
            }
            int rx=red.root(a[0]),bx=blue.root(a[2]);
            for(int v=0;v<n;++v)N[j]+=g.in_domain[v]&&red.root(v)==rx&&blue.root(v)==bx;
            if(!N[j])std::abort();
            auto c=certify(g,r,b,a);cut[j]=c.cut;point[j]=c.point;rank[j]=c.rank;
            cert[j]=std::ldexp(1.,-c.rank);
            vector<char> ro,bo;vector<int> rp,bp;
            for(int k=0;k<repeats;++k){
                r.draw(aux,ro,rp);b.draw(aux,bo,bp);red.reset();blue.reset();joined.reset();
                for(size_t e=0;e<g.edges.size();++e){
                    auto [u,v]=g.edges[e];
                    if(ro[e])red.join(u,v);if(bo[e])blue.join(u,v);
                    if(ro[e]||bo[e])joined.join(u,v);
                }
                if(red.root(a[0])!=red.root(a[1])||blue.root(a[2])!=blue.root(a[3]))std::abort();
                if(joined.root(a[0])!=joined.root(a[2])){
                    if(rank[j]==0)std::abort();continue;
                }
                hit[j]+=1./repeats;
                int wait=waiting(g,rp,bp,r.cap,b.cap,t,bridge_rng,32,false);
                for(int l=0;l<5;++l)boosted[l][j]+=std::min(wait,2<<l)/double(repeats);
                int trial=waiting(g,rp,bp,r.cap,b.cap,t,vacuum_rng,std::max(32,N[j]),true);
                for(int l=0;l<5;++l)mix[l][j]+=std::min(trial,2<<l)/double(repeats);
                bounded[j]+=std::min(trial,N[j])/double(repeats);
                long_wait[j]+=double(trial>=32)/repeats;
                mix2[j]+=std::min(trial,2*N[j])/double(repeats); // truncated if the run reached its cap
                mix8[j]+=double(trial>N[j]/2)/repeats;
                slow[j]+=double(wait>4)/repeats;hard[j]+=double(wait>=32)/repeats;
                rx=red.root(a[0]);bx=blue.root(a[2]);bool any=false,in=false;
                for(int v=0;v<n;++v)if(red.root(v)==rx&&blue.root(v)==bx){any=true;in|=g.in_domain[v];}
                direct[j]+=double(any)/repeats;inside[j]+=double(in)/repeats;
                int v=local[x];xhit[j]+=double(red.root(v)==rx&&blue.root(v)==bx)/repeats;
            }
        }
        vector<double> out(fields);
        auto sorted=N;std::sort(sorted.begin(),sorted.end());
        out[0]=(1./sorted[1]+1./sorted[2])/3.;
        for(int j=0;j<3;++j){
            double w=1./(3*N[j]),u=1./3.;
            out[1]+=2*w*hit[j];out[2]+=2*w*direct[j];out[3]+=2*w*inside[j];out[4]+=2*w*xhit[j];
            out[5]+=2*w*cert[j];out[6]+=2*w*cut[j];out[7]+=2*w*point[j];
            out[8]+=u*hit[j];out[9]+=u*direct[j];out[10]+=u*inside[j];out[11]+=u*cert[j];
            out[12]+=u*cut[j];out[13]+=u*point[j];out[14]+=u*rank[j];
            // Partition the weighted credit equally over ties for the cheapest report.
            for(int l=0;l<5;++l)out[19+l]+=2*w*boosted[l][j];
            out[24]+=2*w*slow[j];out[25]+=2*w*hard[j];
            for(int l=0;l<5;++l)out[26+l]+=2*w*mix[l][j];
            out[31]+=2*w*bounded[j];out[32]+=2*w*long_wait[j];
            out[33]+=2*w*mix2[j];out[34]+=2*w*mix8[j];
            int cheapest=std::count(N.begin(),N.end(),sorted[0]);
            if(N[j]==sorted[0]){
                out[15]+=2*w*hit[j]/cheapest;out[16]+=u*3*hit[j]/cheapest;
                out[17]+=2*w*cert[j]/cheapest;out[18]+=u*3*cert[j]/cheapest;
            }
        }
        return out;
    }
};
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    double beta=.221654626;
    std::mt19937_64 rng(0xfa9cb2ee12ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,beta,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);Analyzer analyze(graph,w,id);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());vector<double> sums(3+Analyzer::fields);int nonzero=0;
    vector<unsigned char> occupied;
    for(int iter=-warm;iter<steps;++iter){
        for(auto& l:layers)l.sweep();if(iter<0)continue;
        double g=0;
        for(int i=0;i<4;++i){
            std::fill(full.begin(),full.end(),0.);
            std::fill(mass[i].begin(),mass[i].end(),array<double,4>{});
            for(auto a:f){int r=layers[i].fk.root(a.v);g+=a.weight*(2*full[r]+a.weight)/4;full[r]+=a.weight;}
            for(int j=0;j<4;++j)for(auto a:ports[j])mass[i][layers[i].fk.root(a.v)][j]+=a.weight;
        }
        sums[0]+=g;
        auto by_perm=[&](int v,const array<int,4>& p){
            double h=1;for(int i=0;i<4;++i)h*=mass[i][layers[i].fk.root(v)][p[i]];return h;
        };
        double H=0;
        for(size_t j=0;j<domain.size();++j){weight[j]=0;for(auto& p:perms)weight[j]+=by_perm(domain[j],p);H+=weight[j];}
        sums[1]+=H;sums[2]+=H*H;if(H==0)continue;
        ++nonzero;double draw=uniform()*H;int x=-1;
        for(size_t j=0;j<domain.size();++j)if(weight[j]>0){x=domain[j];draw-=weight[j];if(draw<=0)break;}
        double hx=0;for(auto& p:perms)hx+=by_perm(x,p);
        draw=uniform()*hx;array<int,4> selected{};
        for(auto& p:perms)if(by_perm(x,p)>0){selected=p;draw-=by_perm(x,p);if(draw<=0)break;}
        array<int,4> ends{};merged.reset();std::fill(graph.cap.begin(),graph.cap.end(),0);analyze.reset();
        for(int i=0;i<4;++i){
            int j=selected[i],r=layers[i].fk.root(x);draw=uniform()*mass[i][r][j];
            for(auto a:ports[j])if(layers[i].fk.root(a.v)==r){ends[j]=a.v;draw-=a.weight;if(draw<=0)break;}
            layers[i].add_current(merged,x,ends[j],&occupied);
            for(size_t e=0;e<occupied.size();++e)if(occupied[e])
                {int units=positive_units(beta,layers[i].odd[e],uniform());
                    graph.cap[e]+=units;analyze.record(e,j,units);}
        }
        auto credits=analyze.read(ends,domain,w,x);
        for(size_t i=0;i<credits.size();++i)sums[i+3]+=H*credits[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<warm<<' '<<steps<<' '<<nonzero;
    for(double a:sums)std::cout<<' '<<a;std::cout<<'\n';
}


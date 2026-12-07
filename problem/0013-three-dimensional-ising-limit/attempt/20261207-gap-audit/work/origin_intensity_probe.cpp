// Geometry and Laplace transforms of the de-colored return intensity.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main prior_resplit_main
#include "resplit_pair_probe.cpp"
#undef main
#pragma GCC diagnostic pop

struct Blocks {
    const ActiveGraph& g;
    vector<vector<int>> units,sites,tree;
    vector<int> parent,order,gate;
    vector<char> core,median;
    vector<int> med_gate;
    Blocks(const ActiveGraph& graph,const array<int,4>& ends):g(graph){
        const int n=g.adj.size();
        vector<int> low(n),disc(n),pred(n,-1),next(n),stack{0},edge_stack;
        int time=1;low[0]=disc[0]=time;
        while(!stack.empty()){
            int u=stack.back();
            if(next[u]<(int)g.adj[u].size()){
                int e=g.adj[u][next[u]++];if(e==pred[u])continue;
                auto [a,b]=g.edges[e];int v=a+b-u;
                if(!disc[v]){edge_stack.push_back(e);pred[v]=e;low[v]=disc[v]=++time;stack.push_back(v);}
                else if(disc[v]<disc[u]){edge_stack.push_back(e);low[u]=std::min(low[u],disc[v]);}
                continue;
            }
            stack.pop_back();int e=pred[u];if(e<0)continue;
            auto [a,b]=g.edges[e];int v=a+b-u;low[v]=std::min(low[v],low[u]);
            if(low[u]<disc[v])continue;
            units.emplace_back();vector<int> vertices;
            do{
                int f=edge_stack.back();edge_stack.pop_back();units.back().push_back(f);
                auto [p,q]=g.edges[f];vertices.push_back(p);vertices.push_back(q);
            }while(units.back().back()!=e);
            std::sort(vertices.begin(),vertices.end());
            vertices.erase(std::unique(vertices.begin(),vertices.end()),vertices.end());
            sites.push_back(std::move(vertices));
        }
        tree.resize(n+sites.size());
        for(int i=0;i<(int)sites.size();++i)for(int z:sites[i]){
            tree[n+i].push_back(z);tree[z].push_back(n+i);
        }
        parent.assign(tree.size(),-1);order={ends[0]};
        for(size_t j=0;j<order.size();++j){int u=order[j];for(int v:tree[u])if(v!=parent[u]){
            parent[v]=u;order.push_back(v);
        }}
        if(order.size()!=tree.size())std::abort();
        vector<int> term(tree.size());
        for(int v:ends)term[v]++;
        for(auto it=order.rbegin();it!=order.rend();++it)
            if(parent[*it]>=0)term[parent[*it]]+=term[*it];
        core.resize(n);
        for(int b=0;b<(int)sites.size();++b)if(term[n+b])
            for(int v:sites[b])core[v]=1;
        median.resize(n);
        for(int u:order){
            int largest=4-term[u];
            for(int c:tree[u])if(parent[c]==u)largest=std::max(largest,term[c]);
            if(largest>2)continue;
            if(u<n)median[u]=1;else for(int y:sites[u-n])median[y]=1;
        }
        vector<int> wave,orig(tree.size(),-1);
        for(int u=0;u<n;++u)if(median[u]){wave.push_back(u);orig[u]=u;}
        for(size_t i=0;i<wave.size();++i)for(int v:tree[wave[i]])if(orig[v]<0){
            orig[v]=orig[wave[i]];wave.push_back(v);
        }
        med_gate.assign(orig.begin(),orig.begin()+n);
        gate.assign(n,-1);
        for(int v:order)if(v<n){
            if(core[v])gate[v]=v;
            else gate[v]=gate[parent[parent[v]]];
        }
    }
    vector<double> envelope(const vector<int>& bare,const vector<int>& vacuum)const{
        const int n=g.adj.size();
        vector<double> weight(n,1.);
        vector<int> s(n),v(n);
        for(int node:order)if(node>=n){
            int block=node-n,entry=parent[node];
            bool outside=false;for(int y:sites[block])outside|=!core[y];
            if(!outside)continue;
            for(int y:sites[block])s[y]=v[y]=0;
            for(int e:units[block]){auto [a,b]=g.edges[e];s[a]+=bare[e];s[b]+=bare[e];
                v[a]+=vacuum[e];v[b]+=vacuum[e];}
            auto cost=[&](int y){return s[y]+v[y]-(s[y]>0)-(v[y]>0);};
            for(int y:sites[block])if(y!=entry){
                if((s[y]|v[y]|s[entry]|v[entry])&1)std::abort();
                int dim=std::min(cost(entry),cost(y));
                double bound=dim<=1?0:1-std::ldexp(1.,1-dim);
                weight[y]=weight[entry]*bound;
            }
        }
        return weight;
    }
};

// The rank of the cycle-space bits on every singleton cut, and the number
// of external-terminal pairs left connected after that vertex is isolated.
struct StarCut {
    vector<int> rank,pairs;
    StarCut(const ActiveGraph& g,const vector<int>& cap,const array<int,4>& ends){
        int n=g.adj.size(),time=0;
        vector<int> disc(n),low(n),parent(n,-1),next(n),marked(n),removed(n),branches(n);
        rank.assign(n,0);pairs.assign(n,0);
        for(int v:ends)++marked[v];
        for(int e=0;e<(int)cap.size();++e){auto [a,b]=g.edges[e];rank[a]+=cap[e];rank[b]+=cap[e];}
        vector<int> roots{ends[0]};for(int u=0;u<n;++u)roots.push_back(u);
        for(int root:roots)if(!disc[root]){
            vector<int> stack{root};disc[root]=low[root]=++time;
            while(!stack.empty()){
                int u=stack.back();
                if(next[u]<(int)g.adj[u].size()){
                    int e=g.adj[u][next[u]++];if(!cap[e]||e==parent[u])continue;
                    auto [a,b]=g.edges[e];int v=a+b-u;
                    if(!disc[v]){parent[v]=e;disc[v]=low[v]=++time;stack.push_back(v);}
                    else low[u]=std::min(low[u],disc[v]);continue;
                }
                stack.pop_back();
                int leftover=4-removed[u];pairs[u]+=leftover*(leftover-1)/2;
                rank[u]-=branches[u]+(parent[u]>=0);
                if(rank[u]<0)std::abort();
                if(parent[u]<0)continue;
                auto [a,b]=g.edges[parent[u]];int v=a+b-u;
                if(low[u]>=disc[v]){++branches[v];removed[v]+=marked[u];pairs[v]+=marked[u]*(marked[u]-1)/2;}
                marked[v]+=marked[u];low[v]=std::min(low[v],low[u]);
            }
        }
    }
};

struct Replica {
    const ActiveGraph& g;
    AffineSplit bare,vacuum;
    Components red,blue;
    const array<int,4> ends;
    vector<int> candidates;
    Replica(const ActiveGraph& graph,vector<int> s,vector<int> v,const array<int,4>& t):
        g(graph),bare(g,std::move(s)),vacuum(g,std::move(v)),red(g.adj.size()),blue(g.adj.size()),ends(t){}
    void draw(std::mt19937_64& rng){
        int partner=std::uniform_int_distribution<int>(1,3)(rng);
        bare.draw(rng,ends[0],ends[partner]);vacuum.draw(rng);
        red.reset();blue.reset();
        for(int e=0;e<(int)g.edges.size();++e){auto [a,b]=g.edges[e];
            int r=bare.allocation[e]+vacuum.allocation[e];
            if(r)red.join(a,b);
            if(bare.cap[e]+vacuum.cap[e]>r)blue.join(a,b);
        }
        int rr=red.root(ends[0]),bb=blue.root(ends[partner==1?2:1]);
        candidates.clear();for(int u=0;u<(int)g.adj.size();++u)
            if(g.in_domain[u]&&red.root(u)==rr&&blue.root(u)==bb)candidates.push_back(u);
    }
};

struct Intensity:Analyzer {
    static constexpr int fields=58;
    std::mt19937_64 inner;
    Intensity(Pool& g,int w,int id):Analyzer(g,w,id),inner(0x714af52c9ULL+Bits(w)*96493+Bits(id)*85973){}
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x0){
        auto g=compress(domain,ends[0]);int n=g.adj.size(),x=local[x0];
        array<int,4> t;for(int i=0;i<4;++i)t[i]=local[ends[i]];
        Blocks blocks(g,t);
        vector<int> deg(n),dist(n);
        for(int e=0;e<(int)g.edges.size();++e){int m=0;for(int q:g.load[e])m+=q;
            auto [a,b]=g.edges[e];deg[a]+=m;deg[b]+=m;}
        int bound=0,core_bound=0;
        for(int u=0;u<n;++u){
            dist[u]=dist_inf(xyz(previous[u],w),xyz(x0,w));
            if(g.in_domain[u]&&deg[u]>=4){++bound;core_bound+=blocks.core[u];}
        }
        if(bound<1)std::abort();
        vector<double> out(fields);
        int gate_dist=dist[blocks.gate[x]];
        out[0]=blocks.core[x];out[1]=gate_dist;out[2]=gate_dist>1;out[3]=gate_dist>(w+15)/16;
        out[4]=bound;out[5]=core_bound;
        out[46]=blocks.median[x];out[47]=dist[blocks.med_gate[x]];
        out[48]=dist[blocks.med_gate[x]]>1;

        for(int j=1;j<=3;++j){
            int mask=1|(1<<j),ka=j==1?2:1;
            int la=6-j-ka;
            PairedGroup r(g,mask,t[0],t[j]),b(g,15^mask,t[ka],t[la]);
            Components rc(n),bc(n),joined(n);
            for(int e=0;e<(int)g.edges.size();++e){auto [u,v]=g.edges[e];
                if(r.cap[e])rc.join(u,v);if(b.cap[e])bc.join(u,v);}
            int rr=rc.root(t[0]),bb=bc.root(t[ka]),count=0;
            vector<char> original(n);
            for(int v=0;v<n;++v)if(g.in_domain[v]&&rc.root(v)==rr&&bc.root(v)==bb){original[v]=1;++count;}
            if(!count)std::abort();
            vector<char> ro,bo;vector<int> rp,bp;
            for(int k=0;k<8;++k){
                r.draw(aux,ro,rp);b.draw(aux,bo,bp);joined.reset();
                for(int e=0;e<(int)g.edges.size();++e)if(ro[e]||bo[e]){
                    auto [u,v]=g.edges[e];joined.join(u,v);}
                if(joined.root(t[0])!=joined.root(t[ka]))continue;
                out[6]+=1./24;out[7]+=2./(24*count);
                // Two prespecified draws out of eight for the independent inner replicas.
                if(k!=0&&k!=4)continue;
                constexpr double f=1./6;
                out[8]+=f;out[9]+=f*count;
                vector<int> bare(g.edges.size()),vac(g.edges.size());
                for(int e=0;e<(int)bare.size();++e){bare[e]=rp[e]+bp[e];vac[e]=r.cap[e]+b.cap[e]-bare[e];}
                auto env=blocks.envelope(bare,vac);
                double ub=0,off=0;
                for(int u=0;u<n;++u)if(g.in_domain[u]&&deg[u]>=4){ub+=env[u];if(!blocks.core[u])off+=env[u];}
                StarCut stars(g,bare,t),starv(g,vac,t);
                double single=0,combined=0,median_bound=0,at_root=0;
                for(int u=0;u<n;++u)if(g.in_domain[u]&&deg[u]>=4){
                    double mono=std::ldexp(stars.pairs[u]/3.,-(stars.rank[u]+starv.rank[u]));
                    double h=std::max(0.,1.-mono);
                    single+=h;combined+=std::min(h,env[u]);
                    if(blocks.median[u])median_bound+=h;
                    if(u==x)at_root=h;
                }
                out[49]+=f*single;out[50]+=f*combined;out[51]+=f*median_bound;
                out[52]+=f*at_root;out[53]+=f*blocks.median[x];
                out[10]+=f*ub;out[11]+=f*off;out[12]+=f*blocks.core[x];
                Replica rep(g,std::move(bare),std::move(vac),t);
                vector<char> first(n);
                for(int trial=0;trial<2;++trial){
                    rep.draw(inner);int num=rep.candidates.size();
                    if(num>bound)std::abort();
                    double h=f/2;
                    out[13]+=h*(num>0);out[14]+=h*num;out[15]+=h*count*(num>0);
                    int common=0,local_sum=0,on_core=0,on_old=0,on_x=0,far=0,on_median=0,off_deep=0;
                    for(int y:rep.candidates){
                        if(deg[y]<4)std::abort();
                        on_core+=blocks.core[y];on_old+=original[y];on_x+=y==x;on_median+=blocks.median[y];
                        off_deep+=dist_inf(xyz(previous[y],w),xyz(previous[blocks.med_gate[y]],w))>1;
                        local_sum+=dist[y]<=1;far+=dist[y]>=(w+7)/8;
                        if(trial==0)first[y]=1;else common+=first[y];
                    }
                    out[54]+=h*on_median;out[55]+=h*off_deep;
                    out[56]+=h*double(on_median>0);out[57]+=h*double(num>0&&!on_median);
                    out[16]+=h*on_core;out[17]+=h*on_old;out[18]+=h*on_x;
                    out[19]+=h*local_sum;out[20]+=h*far;
                    if(trial==1)out[21]+=f*common;
                }
                // A unit-rate Poisson clock serves both exact Laplace probes.
                // Separate Bernoulli thinning has rates N*p and E(|I'| | report).
                double seen=0,first_hit=2,first_size=2,first_core=2;
                while((first_hit>1&&seen<count)||(first_size>1&&seen<bound)
                      ||(first_core>1&&seen<core_bound)){
                    seen+=std::exponential_distribution<double>(1)(inner);
                    bool seek_p=first_hit>1&&seen<=count,seek_mu=first_size>1&&seen<=bound;
                    bool seek_core=first_core>1&&seen<=core_bound;
                    if(!seek_p&&!seek_mu&&!seek_core)break;
                    rep.draw(inner);int num=rep.candidates.size();
                    if(seek_p&&num)first_hit=seen/count;
                    if(seek_mu&&std::uniform_int_distribution<int>(0,bound-1)(inner)<num)first_size=seen/bound;
                    if(seek_core){
                        int ncore=0;for(int v:rep.candidates)ncore+=blocks.core[v];
                        if(std::uniform_int_distribution<int>(0,core_bound-1)(inner)<ncore)first_core=seen/core_bound;
                    }
                }
                for(int l=0;l<6;++l){double time=std::ldexp(1.,l-5);
                    out[22+l]+=f*(first_hit>time);out[28+l]+=f*(first_size>time);
                    out[34+l]+=f*blocks.core[x]*(first_core>time);
                }
                // Positive variational witnesses use a separate outer-visible bound only.
                out[40]+=f/(ub>0?ub:1.);
                out[41]+=f*std::max(0.,1.-1./count);
                out[42]+=f*(bound-core_bound);out[43]+=f*gate_dist;
                out[44]+=f*(gate_dist>1);out[45]+=f*(gate_dist>(w+15)/16);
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
    int n=layers[0].size;Pool graph(layers[0]);Intensity analyze(graph,w,id);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());vector<double> sums(3+Intensity::fields);int nonzero=0;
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


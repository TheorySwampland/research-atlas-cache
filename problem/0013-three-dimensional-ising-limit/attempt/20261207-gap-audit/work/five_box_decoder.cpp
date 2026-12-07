// Five disjoint boxes. The decoder receives only terminals, the erased integer record and the candidate domain.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#include <numeric>
#include <map>

struct Rule {
    double value=-1e300;
    vector<int> chosen;
    void test(double score,int site){
        if(score>value+1e-11){value=score;chosen.clear();}
        if(std::abs(score-value)<=1e-11)chosen.push_back(site);
    }
    double credit(int truth)const{
        return std::find(chosen.begin(),chosen.end(),truth)==chosen.end()?0.:1./chosen.size();
    }
};

struct Projection {
    vector<int> distance;
    array<vector<double>,3> log_score;
    void build(Pool& graph,const array<int,4>& ends,int origin,const vector<int>& feasible){
        graph.distances_from(origin);
        distance=graph.distances;
        int lo=INT_MAX,hi=0;
        for(int u:feasible){lo=std::min(lo,distance[u]);hi=std::max(hi,distance[u]);}
        vector<int> load(hi+1);
        for(int u:graph.fifo)if(distance[u]<hi){
            for(int j=0;j<graph.deg[u];++j){
                int e=graph.adj[u][j];if(!graph.cap[e])continue;
                auto [a,b]=graph.edges[e];int v=a+b-u;
                if(distance[v]==distance[u]+1)load[distance[u]]+=graph.cap[e];
            }
        }
        for(int s=0;s<3;++s){
            int step=1<<s;
            log_score[s].assign(hi+1,0);
            for(int r=lo;r<hi;++r){
                double change=0;
                if(r%step==0){
                    int k=0;for(int a:ends)k+=distance[a]<=r;
                    if((load[r]-k)%2)std::abort();
                    double a=std::ldexp(double(4-2*k),-load[r]);
                    if(std::abs(a)>=1)std::abort(); // Both sides have a feasible candidate.
                    change=std::log1p(a)-std::log1p(-a);
                }
                log_score[s][r+1]=log_score[s][r]+change;
            }
        }
    }
};

struct Gate {
    vector<int> seen,low,parent,sub,mask,next,stack,reached;
    explicit Gate(int n):seen(n),low(n),parent(n),sub(n),mask(n),next(n){}
    void label(Pool& graph,const array<int,4>& ends){
        for(int u:reached){seen[u]=0;sub[u]=0;mask[u]=0;next[u]=0;}
        reached.clear();stack.clear();
        for(int i=0;i<4;++i)sub[ends[i]]|=1<<i;
        int root=ends[0];seen[root]=low[root]=1;int time=1;
        parent[root]=-1;reached.push_back(root);stack.push_back(root);
        while(!stack.empty()){
            int u=stack.back();
            if(next[u]==graph.deg[u]){
                stack.pop_back();
                if(parent[u]>=0){int p=parent[u];low[p]=std::min(low[p],low[u]);sub[p]|=sub[u];}
                continue;
            }
            int e=graph.adj[u][next[u]++];if(!graph.cap[e])continue;
            auto [a,b]=graph.edges[e];int v=a+b-u;if(v==parent[u])continue;
            if(seen[v]){low[u]=std::min(low[u],seen[v]);continue;}
            parent[v]=u;seen[v]=low[v]=++time;stack.push_back(v);reached.push_back(v);
        }
        for(int u:reached){
            int rest=15;
            array<int,7> branch{};int n=0;
            for(int j=0;j<graph.deg[u];++j){
                int e=graph.adj[u][j];if(!graph.cap[e])continue;
                auto [a,b]=graph.edges[e];int v=a+b-u;
                if(parent[v]==u&&low[v]>=seen[u]){branch[n++]=sub[v];rest^=sub[v];}
            }
            branch[n++]=rest;
            for(int i=1;i<4;++i){
                int left=1|(1<<i);bool ok=true;
                for(int k=0;k<n;++k)if((branch[k]&left)&&(branch[k]&(15^left)))ok=false;
                if(ok)mask[u]|=1<<i;
            }
        }
    }
};

struct Decision {
    vector<int> feasible,gate_sites;
    vector<int> plateau;
    Rule geo;
    array<Rule,3> shell,local;
    array<double,13> grade(int truth)const{
        auto it=std::find(feasible.begin(),feasible.end(),truth);
        if(it==feasible.end())std::abort();
        bool hit=std::find(gate_sites.begin(),gate_sites.end(),truth)!=gate_sites.end();
        double on_gate=hit?1./gate_sites.size():0.;
        double guess=gate_sites.empty()?local[1].credit(truth):on_gate;
        return {1./feasible.size(),geo.credit(truth),shell[2].credit(truth),shell[1].credit(truth),
                shell[0].credit(truth),local[0].credit(truth),local[1].credit(truth),local[2].credit(truth),
                1.-1./plateau[it-feasible.begin()],double(feasible.size()),on_gate,guess,
                gate_sites.empty()?0.:1.};
    }
};
array<int,3> xyz(int v,int w){return {v%w,(v/w)%w,v/(w*w)};}
int dist_inf(const array<int,3>& a,const array<int,3>& b){
    return std::max({std::abs(a[0]-b[0]),std::abs(a[1]-b[1]),std::abs(a[2]-b[2])});
}
struct Decoder {
    array<Projection,4> projection;
    Gate gate;
    explicit Decoder(int n):gate(n){}
    Decision read(Pool& g,const array<int,4>& ends,const vector<int>& domain,int w){
        Decision result;auto& feasible=result.feasible;
        g.distances_from(ends[0]);
        for(int u:domain){
            if(g.distances[u]>=INT_MAX/8)continue;
            int degree=0;
            for(int j=0;j<g.deg[u];++j)degree+=g.cap[g.adj[u][j]];
            if(degree>=4&&g.feasible(u,ends))feasible.push_back(u);
        }
        if(feasible.empty())std::abort();
        std::fill(g.total_distance.begin(),g.total_distance.end(),0);
        for(int i=0;i<4;++i)projection[i].build(g,ends,ends[i],feasible);
        gate.label(g,ends);
        Components classes(feasible.size());array<int,4> first{-1,-1,-1,-1};
        for(int j=0;j<int(feasible.size());++j){
            int v=feasible[j];if(gate.mask[v])result.gate_sites.push_back(v);
            for(int i=1;i<4;++i)if(gate.mask[v]&(1<<i)){
                if(first[i]<0)first[i]=j;
                else classes.join(first[i],j);
            }
        }
        for(int j=0;j<int(feasible.size());++j)result.plateau.push_back(-classes.parent[classes.root(j)]);
        auto& geo=result.geo;auto& shell=result.shell;auto& local=result.local;
        for(int u:feasible){
            double geod=-g.total_distance[u];geo.test(geod,u);
            for(int s=0;s<3;++s){
                double l=0;for(auto& pr:projection)l+=pr.log_score[s][pr.distance[u]];
                // A fixed regularizer of one chemical-measure unit per host width.
                shell[s].test(l+geod/w,u);
            }
            auto p=xyz(u,w);double local_score=0;
            for(int s=0;s<3;++s){
                int h=(1<<s)-1; // Radius 0, 1 and 3, i.e. cells of width 1, 3 and 7.
                int k=0;for(int b:ends)k+=dist_inf(p,xyz(b,w))<=h;
                int load=0;
                for(int dim=0;dim<3;++dim)for(int sign:{-1,1}){
                    int a=(dim+1)%3,b=(dim+2)%3;
                    for(int da=-h;da<=h;++da)for(int db=-h;db<=h;++db){
                        auto x=p;x[dim]+=sign*h;x[a]+=da;x[b]+=db;
                        auto y=x;y[dim]+=sign;
                        auto in=[&](const array<int,3>& z){return z[0]>=0&&z[0]<w&&z[1]>=0&&z[1]<w&&z[2]>=0&&z[2]<2*w;};
                        if(!in(x)||!in(y))continue;
                        int v=(x[2]*w+x[1])*w+x[0],t=(y[2]*w+y[1])*w+y[0];
                        // Only the terminal component matters to the posterior.
                        if(!gate.seen[v])continue;
                        for(int j=0;j<g.deg[v];++j){int e=g.adj[v][j];auto [i,n]=g.edges[e];if(i+n-v==t){load+=g.cap[e];break;}}
                    }
                }
                if((load-k)%2)std::abort();
                double d=std::ldexp(double(4-2*k),-load);
                // Compare a plant inside this cut with an equal-prior mixture.
                if(!load&&k!=4)std::abort();
                if(load&&d>=1.)std::abort();
                local_score+=load?std::log1p(-d):std::log(2.);
                local[s].test(local_score+geod/w,u);
            }
        }
        return result;
    }
};

int positive_units(double beta,bool odd,double u){
    int m=odd?1:2;
    long double b=beta,q=odd?b/std::sinh(b):b*b/(2*(std::cosh(b)-1));
    long double residual=u;
    while(residual>=q){residual-=q;q*=b*b/((m+1)*(m+2));m+=2;if(m>40)std::abort();}
    return m;
}

void make_boxes(int w,vector<Site>& f,array<vector<Site>,4>& ports,vector<int>& domain){
    auto windows2=windows(w,2*w);
    for(int zhalf=0;zhalf<2;++zhalf)for(auto a:windows2[zhalf]){
        a.weight*=.5;f.push_back(a);auto q=xyz(a.v,w);
        // Coordinates are site centers. Trim the z and x faces to create fixed positive gaps.
        double xx=(q[0]+.5)/w,zz=(q[2]+.5)/w;
        if(std::abs(zz-(zhalf?1.25:.75))>=3./32||std::abs(xx-.5)<1./64)continue;
        ports[2*zhalf+(xx>.5)].push_back(a);
    }
    for(int z=w-w/8;z<w+w/8;++z)for(int y=w/2-w/8;y<w/2+w/8;++y)
        for(int x=w/2-w/8;x<w/2+w/8;++x)domain.push_back((z*w+y)*w+x);
}

#ifndef FIVE_BOX_DECODER_NO_MAIN
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    double beta=.221654626;
    std::mt19937_64 rng(0xfa9cb2ee12ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,beta,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);Decoder decoder(n);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());array<double,16> sums{};int nonzero=0;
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
        array<int,4> ends{};merged.reset();std::fill(graph.cap.begin(),graph.cap.end(),0);
        for(int i=0;i<4;++i){
            int j=selected[i],r=layers[i].fk.root(x);draw=uniform()*mass[i][r][j];
            for(auto a:ports[j])if(layers[i].fk.root(a.v)==r){ends[j]=a.v;draw-=a.weight;if(draw<=0)break;}
            layers[i].add_current(merged,x,ends[j],&occupied);
            for(size_t e=0;e<occupied.size();++e)if(occupied[e])
                graph.cap[e]+=positive_units(beta,layers[i].odd[e],uniform());
        }
        auto report=decoder.read(graph,ends,domain,w);
        auto credits=report.grade(x);
        for(size_t i=0;i<credits.size();++i)sums[i+3]+=H*credits[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<warm<<' '<<steps<<' '<<nonzero;
    for(double a:sums)std::cout<<' '<<a;std::cout<<'\n';
}

#endif

// Bounded-width zero-field Ising trace on the frozen axial seam graph.
#define SHARP_SCALE_ONLY
#define PATH_SCALE_ONLY
#define AXIAL_SCALE_ONLY
#define main original_axial_probe_main
#include "sewn_scale_probe.cpp"
#undef main
#include <cassert>

#include <map>
#include <queue>
#include <set>
struct Jet {
    double z=1,x=0,y=0,xy=0;
    void times(const Jet& b){
        xy=xy*b.z+x*b.y+y*b.x+z*b.xy;
        x=x*b.z+z*b.x;y=y*b.z+z*b.y;z*=b.z;
    }
};
struct Factor {std::vector<int> vars; std::vector<Jet> table;};
struct TraceScore{double upper=0,pins=0,exact=0,part=0,same=0,cross=0,cov=0;};
TraceScore component_trace(const std::vector<std::pair<Edge,int>>& edges,
                         const std::vector<Mass>& mass,double beta,int width,bool split=false,
                           std::vector<int>* inspection_labels=nullptr){
    int n=mass.size();std::vector<std::set<int>> adj(n);
    for(auto [e,k]:edges){adj[e.u].insert(e.v);adj[e.v].insert(e.u);}
    using Item=std::pair<int,int>;std::set<Item> active;
    for(int u=0;u<n;++u)active.emplace(adj[u].size(),u);
    std::vector<unsigned char> pin(n);std::vector<int> order;
    while(!active.empty()){
        auto [d,u]=*active.begin();
        if(d>width){u=active.rbegin()->second;pin[u]=1;}
        active.erase({int(adj[u].size()),u});
        std::vector<int> neighbors(adj[u].begin(),adj[u].end());
        for(int v:neighbors){active.erase({int(adj[v].size()),v});adj[v].erase(u);}
        if(!pin[u]){
            for(size_t j=0;j<neighbors.size();++j)for(size_t i=0;i<j;++i){
                int a=neighbors[i],b=neighbors[j];adj[a].insert(b);adj[b].insert(a);
            }
            order.push_back(u);
        }
        for(int v:neighbors)active.emplace(adj[v].size(),v);
        adj[u].clear();
    }
    const int eliminated=order.size();std::vector<int> side(n);
    if(split && n-eliminated>1){
        std::vector<std::vector<std::pair<int,double>>> graph(n);
        for(auto [e,k]:edges){double cost=-std::log(std::tanh(beta*k));
            graph[e.u].emplace_back(e.v,cost);graph[e.v].emplace_back(e.u,cost);}
        auto distance=[&](int j){
            std::vector<double> d(n,INFINITY);double total=0;for(auto m:mass)total+=m[j];
            using Point=std::pair<double,int>;
            std::priority_queue<Point,std::vector<Point>,std::greater<Point>> queue;
            for(int i=0;i<n;++i)if(mass[i][j]>0){d[i]=-std::log(mass[i][j]/total);queue.emplace(d[i],i);}
            while(!queue.empty()){auto [dist,u]=queue.top();queue.pop();if(dist>d[u])continue;
                for(auto [v,w]:graph[u])if(dist+w<d[v]){d[v]=dist+w;queue.emplace(d[v],v);}
            }return d;};
        auto a=distance(0),b=distance(1);
        for(int i=0;i<n;++i)if(pin[i])side[i]=(b[i]<a[i]);
    }
    bool has0=false,has1=false;for(int i=0;i<n;++i)if(pin[i]){if(side[i])has1=true;else has0=true;}
    const int mobile=has0&&has1,free=eliminated+mobile;std::vector<int> rank(n,free);
    if(mobile)for(int i=0;i<n;++i)if(pin[i]&&side[i])rank[i]=eliminated;
    for(int j=0;j<eliminated;++j)rank[order[j]]=j;
    if(inspection_labels){
        inspection_labels->assign(n,-1);
        for(int i=0;i<n;++i)if(pin[i])(*inspection_labels)[i]=side[i];
    }
    Jet product;std::array<Jet,2> sign_data;std::vector<std::vector<Factor>> bucket(free);
    auto absorb=[&](Factor&& f){
        if(f.vars.empty())product.times(f.table.front());
        else bucket[f.vars.front()].push_back(std::move(f));
    };
    for(int i=0;i<n;++i){
        auto [x,y]=mass[i];if(rank[i]==free){product.times({1,x,y,x*y});continue;}
        absorb({{rank[i]},{{1,-x,-y,x*y},{1,x,y,x*y}}});
    }
    for(auto [e,k]:edges){
        int a=rank[e.u],b=rank[e.v];if(a>b)std::swap(a,b);
        double q=std::exp(-2*beta*k); // common exp(beta*k) divided out
        if(a==b)continue;
        if(b==free)absorb({{a},{{q},{1}}});
        else absorb({{a,b},{{1},{q},{q},{1}}});
    }
    for(int i=0;i<free;++i){
        auto& factors=bucket[i]; std::set<int> bag;
        for(const auto& f:factors)bag.insert(f.vars.begin(),f.vars.end());
        std::vector<int> vars(bag.begin(),bag.end());assert(int(vars.size())<=width+1+mobile);
        const size_t size=size_t(1)<<vars.size();
        std::vector<Jet> tab(size);
        for(const auto& f:factors){
            std::vector<int> pos;
            for(int v:f.vars)pos.push_back(std::lower_bound(vars.begin(),vars.end(),v)-vars.begin());
            for(size_t a=0;a<size;++a){
                size_t b=0;for(size_t j=0;j<pos.size();++j)b|=((a>>pos[j])&1)<<j;
                tab[a].times(f.table[b]);
            }
            // Scalar common to every spin state; keeps products on high-degree stars in range.
            double scale=0;for(auto& j:tab)scale=std::max(scale,j.z);
            assert(scale>0);for(auto& j:tab){j.z/=scale;j.x/=scale;j.y/=scale;j.xy/=scale;}
        }
        if(mobile && i==free-1){
            assert(tab.size()==2);
            for(int sign=0;sign<2;++sign){sign_data[sign]=tab[sign];sign_data[sign].times(product);}
        }
        vars.erase(vars.begin());Factor out{vars,std::vector<Jet>(size/2)};
        for(size_t j=0;j<size/2;++j){
            const Jet& a=tab[2*j];const Jet& b=tab[2*j+1];
            out.table[j]={a.z+b.z,a.x+b.x,a.y+b.y,a.xy+b.xy};
        }
        double scale=std::max_element(out.table.begin(),out.table.end(),
                       [](const Jet& a,const Jet& b){return a.z<b.z;})->z;
        for(auto& j:out.table){j.z/=scale;j.x/=scale;j.y/=scale;j.xy/=scale;}
        absorb(std::move(out));factors.clear();
    }
    double result=product.xy/product.z;
    double same=0,cross=0;
    if(mobile){
        const Jet& minus=sign_data[0];const Jet& plus=sign_data[1];
        assert(minus.z>0 && plus.z>0);
        double ax=(plus.x/plus.z+minus.x/minus.z)/2,bx=(plus.x/plus.z-minus.x/minus.z)/2;
        double ay=(plus.y/plus.z+minus.y/minus.z)/2,by=(plus.y/plus.z-minus.y/minus.z)/2;
        double h=(plus.z-minus.z)/(plus.z+minus.z);
        same=ax*ay+bx*by;cross=h*(ax*by+bx*ay);
    }else if(n>eliminated)same=product.x*product.y/(product.z*product.z);
    int group_count=(n>eliminated)+mobile;
    return {result,double(n-eliminated),n-eliminated<=group_count?result:0,n-eliminated<=group_count?0:result,same,cross,result-same-cross};
}
TraceScore width_score(const std::vector<Edge>& edges,const std::vector<Mass>& mass,double beta,int width,bool split=false){
    int n=mass.size();Components comp(n);
    for(auto e:edges)comp.join(e.u,e.v);
    std::vector<std::vector<int>> nodes(n);std::vector<int> loc(n);std::vector<Mass> total(n);
    for(int i=0;i<n;++i){int g=comp.root(i);loc[i]=nodes[g].size();nodes[g].push_back(i);
        total[g][0]+=mass[i][0];total[g][1]+=mass[i][1];}
    std::vector<std::map<std::pair<int,int>,int>> counts(n);
    for(auto e:edges){int g=comp.root(e.u);if(total[g][0]*total[g][1]>0){
        int u=loc[e.u],v=loc[e.v];if(u>v)std::swap(u,v);if(u!=v)++counts[g][{u,v}];}}
    TraceScore all;
    for(int g=0;g<n;++g)if(total[g][0]*total[g][1]>0){
        std::vector<std::pair<Edge,int>> ce;
        for(auto [pair,k]:counts[g])ce.push_back({{pair.first,pair.second},k});
        std::vector<Mass> cm;for(int v:nodes[g])cm.push_back(mass[v]);
        auto s=component_trace(ce,cm,beta,width,split);all.upper+=s.upper;all.exact+=s.exact;all.part+=s.part;all.pins+=s.pins;all.same+=s.same;all.cross+=s.cross;all.cov+=s.cov;
    }
    return all;
}

std::array<double,11> observe_width(Probe& p,int width) {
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
    auto score=width_score(edges,mass,critical,width); auto split=width_score(edges,mass,critical,width,true);std::vector<std::pair<int,double>> y_projected;
    for(auto s:p.g.sites)if(s.window==1 && !p.gone[s.id]){
        int first=p.first_site[p.second.root(s.id)];
        if(first>=0)y_projected.emplace_back(label(first),s.weight);
    }
    std::vector<Mass> cross_mass=mass;
    for(auto& m:cross_mass)m[1]=0;
    for(auto [v,weight]:y_projected)cross_mass[v][1]+=weight;
    auto cross=width_score(edges,cross_mass,critical,width,true);
    Components truth=p.observer;
    for(auto e:p.physical)if(e.open)truth.join(e.u,e.v);
    std::unordered_map<int,double> x;
    for(auto s:p.g.sites)if(s.window==0&&!p.gone[s.id])x[truth.root(s.id)]+=s.weight;
    double cross_sample=0;
    for(auto s:p.g.sites)if(s.window==1 && !p.gone[s.id]){
        int first=p.first_site[p.second.root(s.id)];
        if(first>=0)cross_sample+=x[truth.root(first)]*s.weight;
    }
    return {score.upper,split.upper,split.exact,split.part,score.pins,split.same,split.cross,split.cov,
            cross.upper,split.upper+cross.upper,cross_sample};
}

#ifndef WIDTH_CHECK_ONLY
int main(int argc,char**argv){
    if(argc!=6)return 1;
    const int width=std::atoi(argv[5]);
    if(width<1 || width>14)return 2;
    const int w=std::atoi(argv[1]),c=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||c<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0xbc63bcf1ULL+Bits(w)*29173+Bits(c)*59539};
    Chain a(g,g.edges,false,c%2,seeds()),b(g,g.edges,false,(c/2)%2,seeds());
    Probe probe(g,seeds());std::array<double,15> sums{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(probe.p);b.sweep(probe.p);if(j<0)continue;
        auto row=probe.observe(a,b);
        for(int i=0;i<3;++i)sums[i]+=row[i];
        sums[3]+=row[4];
        if(row[0]>0){
            auto score=observe_width(probe,width);for(size_t k=0;k<score.size();++k)sums[4+k]+=row[0]*score[k];
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<c<<' '<<burn<<' '<<sweeps;
    for(double val:sums)std::cout<<' '<<val;
    std::cout<<'\n';
}
#endif


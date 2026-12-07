// W chain outer_burn outer_sweeps. Dyadic FK seam updates after the magnetic blue-cluster trace.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"
#include <cmath>
#include <unordered_map>

using Mass=std::array<double,2>;
constexpr double critical=.221654626;
Bits cutoff(double probability){return static_cast<Bits>(std::ldexp(probability,64));}
struct InterfaceEdge { int u,v,axis; int plane; unsigned char open; Bits uniform; };
struct Probe {
    const Geometry& g;
    Random rng;
    Components blue,second,observer;
    std::vector<Mass> mass;
    std::vector<int> touched,vertical,first_site;
    std::vector<unsigned char> gone;
    std::vector<InterfaceEdge> physical;
    std::vector<int> path,queue,previous;
    std::vector<Bits> boundary_rate;
    const Bits p, pblue;
    explicit Probe(const Geometry &g,Bits seed):g(g),rng{seed},blue(g.volume),second(g.volume),
      observer(g.volume),mass(g.volume),vertical(g.volume),first_site(g.volume),gone(g.volume),
      p(cutoff(-std::expm1(-2*critical))),pblue(cutoff(-std::expm1(-4*critical))){
        for(int n=0;n<=6;++n)boundary_rate.push_back(cutoff(-std::expm1(-2*critical*n)));
        physical.reserve(g.edges.size());
    }
    double score(Components& c) {
        for(auto s:g.sites) if(!gone[s.id]){
            int r=c.root(s.id);
            if(mass[r][0]+mass[r][1]==0)touched.push_back(r);
            mass[r][s.window]+=s.weight;
        }
        double value=0;
        for(int r:touched){value+=mass[r][0]*mass[r][1];mass[r]={};}
        touched.clear();return value;
    }
    int bottleneck_height() const {
        const int width=g.width;
        std::vector<int> counts(2*width);
        for(int v=0;v<g.volume;++v)if(gone[v])++counts[v/(width*width)];
        int best=width;
        for(int z=7*width/8;z<9*width/8;++z){
            if(counts[z]<counts[best] ||
               (counts[z]==counts[best] && std::abs(z-width)<std::abs(best-width)))best=z;
        }
        return best;
    }
    void source_path(){
        const int w=g.width, n=g.volume;
        int start=-1,finish=-1;
        double best[2]={-1,-1};
        for(auto s:g.sites) if(gone[s.id]&&s.weight>best[s.window]){
            best[s.window]=s.weight;(s.window?finish:start)=s.id;
        }
        previous.assign(n,-1);previous[start]=start;queue.clear();queue.push_back(start);
        for(size_t i=0;i<queue.size()&&previous[finish]<0;++i){
            int u=queue[i], x=u%w,y=u/w%w,z=u/(w*w);
            auto visit=[&](int v){if(gone[v]&&previous[v]<0){previous[v]=u;queue.push_back(v);}};
            if(x)visit(u-1);if(x+1<w)visit(u+1);
            if(y)visit(u-w);if(y+1<w)visit(u+w);
            if(z)visit(u-w*w);if(z+1<2*w)visit(u+w*w);
        }
        if(previous[finish]<0)std::abort();
        path.clear();for(int u=finish;;u=previous[u]){path.push_back(u);if(u==start)break;}
    }
    double boundary(Components c,int side,bool slabs,int mode,int refinement=0){
        // refinement 1 follows a path on K, 2 follows every cell touching K.
        // Only K and the inherited labels determine the mesh.
        const int w=g.width;
        auto cell=[&](int u,int scale){
            const int m=w/scale;
            return u%w/scale+m*((u/w%w)/scale+m*((u/(w*w))/scale));
        };
        std::vector<int> scales{side};
        std::vector<std::vector<unsigned char>> active;
        if(refinement)while(scales.back()>1){
            int par=scales.back(),m=w/par;
            active.emplace_back(2*m*m*m);
            if(refinement==1)for(int u:path)active.back()[cell(u,par)]=1;
            else if(refinement==3){
                const int first=(bottleneck_height()/par)*m*m;
                std::fill(active.back().begin()+first,active.back().begin()+first+m*m,1);
            }else for(int u=0;u<g.volume;++u)if(gone[u])active.back()[cell(u,par)]=1;
            scales.push_back(par%2==0?par/2:1);
        }
        const int extras=active.size();
        std::vector<std::vector<const InterfaceEdge*>> layers(extras+12);
        for(const auto& e:physical) {
            int level=-1;
            if(!slabs||e.axis==2){
                if(e.plane%side==0){
                    level=extras;int index=e.plane/side;
                    while(index%2==0){index/=2;++level;}
                } else for(int j=0;j<extras;++j){
                    if(!active[j][cell(e.u,scales[j])])break;
                    if(e.plane%scales[j+1]==0){level=extras-j-1;break;}
                }
            }
            if(level<0){if(e.open)c.join(e.u,e.v);}
            else layers[level].push_back(&e);
        }
        if(mode>=6) {
            // Exact active adjacency. Parallel edges created by any contraction are counted.
            std::vector<std::unordered_map<int,int>> adj(g.volume);
            std::vector<int> degree(g.volume);
            const double t=std::tanh(critical);
            auto th=[](int n){return std::tanh(critical*n);};
            for(const auto& ls:layers)for(auto e:ls){
                int u=c.root(e->u),v=c.root(e->v);
                if(u!=v){++adj[u][v];++adj[v][u];++degree[u];++degree[v];}
            }
            for(size_t level=0;level<layers.size();++level)for(auto edge:layers[level]){
                int a=c.root(edge->u),b=c.root(edge->v);if(a==b)continue;
                --degree[a];--degree[b];int parallel=--adj[a][b];--adj[b][a];
                if(!parallel){adj[a].erase(b);adj[b].erase(a);}
                double direct=th(parallel),out=th(degree[a]-parallel)*th(degree[b]-parallel);
                double upper=(direct+out)/(1+direct*out);
                auto escape=[&](int u,int v){
                    double bound=direct;
                    if(adj[u].size()<=12)
                        for(auto [w,k]:adj[u])if(w!=v)bound+=th(k)*th(degree[w]-k);
                    if(adj[u].size()<=12)upper=std::min(upper,bound);
                };
                escape(a,b);escape(b,a);
                if((mode==7 && level>=size_t(extras))||(mode==8 && level<size_t(extras)))upper=1;
                Bits threshold=cutoff(t*(1+upper)/(1+t*upper));
                if(edge->uniform>=threshold)continue;
                c.join(a,b);
                if(c.root(a)!=a)std::swap(a,b);
                adj[a].erase(b);adj[b].erase(a);
                for(auto [v,k]:adj[b]){adj[v].erase(b);adj[v][a]+=k;adj[a][v]+=k;}
                adj[b].clear();degree[a]+=degree[b]-2*parallel;
            }
            return score(c);
        }
        std::vector<int> degree(g.volume);
        for(auto& layer:layers)for(auto edge:layer){
            int a=c.root(edge->u),b=c.root(edge->v);
            if(a!=b){++degree[a];++degree[b];}
        }
        for(size_t level=0;level<layers.size();++level)for(auto edge:layers[level]) {
            int a=c.root(edge->u),b=c.root(edge->v);
            if(a==b)continue;
            --degree[a];--degree[b];
            Bits threshold=p;
            if(mode==2 || (mode==3 && level<size_t(extras)) || (mode==4 && level>=size_t(extras))){
                int available=std::min(degree[a],degree[b]);
                double t=std::tanh(critical),bound=std::tanh(critical*available);
                threshold=cutoff(t*(1+bound)/(1+t*bound));
            }
            if(mode==5 || edge->uniform<threshold){
                int d=degree[a]+degree[b];c.join(a,b);degree[c.root(a)]=d;
            }
        }
        return score(c);
    }
    std::array<double,19> observe(const Chain &a,const Chain &b) {
        blue.reset();std::array<double,19> result{};
        for(auto e:g.edges)if(a.spin[e.u]==a.spin[e.v]&&b.spin[e.u]==b.spin[e.v]&&rng()<pblue)blue.join(e.u,e.v);
        for(auto s:g.sites){int r=blue.root(s.id);if(mass[r][0]+mass[r][1]==0)touched.push_back(r);mass[r][s.window]+=s.weight;}
        for(int r:touched){double v=mass[r][0]*mass[r][1];result[1]+=2*result[0]*v;result[0]+=v;}
        int k=-1;
        if(result[0]>0){
            double remaining=std::ldexp(double(rng()),-64)*result[0];
            for(int r:touched){double v=mass[r][0]*mass[r][1];if(v>0){k=r;remaining-=v;if(remaining<=0)break;}}
        }
        for(int r:touched)mass[r]={};
        touched.clear();if(k<0)return result;
        int root_color=a.spin[k]^b.spin[k];
        second.reset();observer.reset();physical.clear();
        std::fill(vertical.begin(),vertical.end(),0);
        std::fill(first_site.begin(),first_site.end(),-1);
        for(int v=0;v<g.volume;++v)gone[v]=(blue.root(v)==k);
        for(auto e:g.edges){
            if(gone[e.u]&&gone[e.v])continue;
            if(gone[e.u]||gone[e.v]){++vertical[gone[e.u]?e.v:e.u];continue;}
            if(b.spin[e.u]==b.spin[e.v]&&rng()<p)second.join(e.u,e.v);
            const auto open=static_cast<unsigned char>(a.spin[e.u]==a.spin[e.v]&&rng()<p);
            int stride=e.u-e.v,w=g.width;
            int axis=stride==1?0:(stride==w?1:2);
            int plane=(axis==0?e.u%w:(axis==1?e.u/w%w:e.u/(w*w)));
            physical.push_back({e.u,e.v,axis,plane,open,rng()});
        }
        for(int z=0;z<g.volume;++z)if(vertical[z]&&(a.spin[z]^b.spin[z])!=root_color&&rng()<boundary_rate[vertical[z]]){
            int r=second.root(z);
            if(first_site[r]<0)first_site[r]=z;
            else observer.join(z,first_site[r]);
        }
        Components actual=observer;
        for(auto e:physical)if(e.open)actual.join(e.u,e.v);
        result[2]=result[0]*score(actual);
        #ifdef SHARP_SCALE_ONLY
#ifdef AXIAL_SCALE_ONLY
        int col=3;
        for(int mode:{0,6,7,8})result[col++]=result[0]*boundary(observer,g.width/4,true,mode,3);
        return result;
#endif
        source_path();
        int sharp_col=3;
        for(int mode:{0,6,7,8})result[sharp_col++]=result[0]*boundary(observer,g.width/4,false,mode,1);
#ifndef PATH_SCALE_ONLY
        result[7]=result[0]*boundary(observer,2,false,6,0);
        result[8]=result[0]*boundary(observer,g.width/4,false,6,2);
#endif
        return result;
#else
        int col=3;
        for(auto s:std::array<std::pair<int,bool>,3>{{{g.width/4,true},{g.width/2,false},{g.width/4,false}}}){
            for(int mode:{0,2})result[col++]=result[0]*boundary(observer,s.first,s.second,mode);
        }
        result[9]=result[0]*boundary(observer,2,false,2);
        source_path();int column=10;
        for(int refinement:{1,2}){
            for(int mode:{0,2,3,4})result[column++]=result[0]*boundary(observer,g.width/4,false,mode,refinement);
        }
        result[18]=result[0]*boundary(observer,g.width/4,false,5,1);
#endif
        return result;
    }
};
int main(int argc,char** argv){
    if(argc!=5)return 1;
    int w=std::atoi(argv[1]),c=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||c<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0xbc63bcf1ULL+Bits(w)*29173+Bits(c)*59539};
    Chain a(g,g.edges,false,c%2,seeds()),b(g,g.edges,false,(c/2)%2,seeds());
    Probe probe(g,seeds());
    std::array<double,19> sums{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(probe.p);b.sweep(probe.p);
        if(j<0)continue;
        auto sample=probe.observe(a,b);
        for(size_t l=0;l<sums.size();++l)sums[l]+=sample[l];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<c<<' '<<burn<<' '<<sweeps;
    #ifdef SHARP_SCALE_ONLY
#ifdef PATH_SCALE_ONLY
    constexpr size_t output_size=7;
#else
    constexpr size_t output_size=9;
#endif
    for(size_t i=0;i<output_size;++i)std::cout<<' '<<sums[i];
#else
    for(auto v:sums)std::cout<<' '<<v;
    #endif
    std::cout<<'\n';
}

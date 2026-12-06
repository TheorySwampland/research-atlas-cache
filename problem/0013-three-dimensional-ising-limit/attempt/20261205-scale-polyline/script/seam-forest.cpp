// TREES and a fixed number of spins on the physical child quotient.
#define FK_PARENTAGE_LIBRARY
#include "fk-parentage.cpp"
#include <numeric>
#include <iomanip>
#include <tuple>

namespace {
struct Set {
    std::vector<int> a;
    explicit Set(int n): a(n,-1) {}
    int find(int i) { while(a[i]>=0){if(a[a[i]]>=0)a[i]=a[a[i]];i=a[i];} return i; }
    bool link(int i,int j) {
        i=find(i); j=find(j); if(i==j)return false;
        if(a[i]>a[j])std::swap(i,j);
        a[i]+=a[j];a[j]=i;return true;
    }
};
struct Link {int i,j,n;};
using Moments=std::array<double,5>; // normalized Taylor coefficients through order four
struct Law {double logz=0;Moments g{1,0,0,0,0};};
Law atom(double field,double m) {
    Law s; s.logz=field;
    for(int k=1;k<=4;k++)s.g[k]=s.g[k-1]*m/k;
    return s;
}
void multiply(Law& a,const Law& b) {
    for(int k=4;k>0;k--)for(int j=1;j<=k;j++)a.g[k]+=a.g[k-j]*b.g[j];
    a.logz+=b.logz;
}
Law mixture(const Law& minus,const Law& plus,double j) {
    double lo=minus.logz-j,hi=plus.logz+j, mx=std::max(lo,hi);
    double a=std::exp(lo-mx),b=std::exp(hi-mx);
    Law result; result.logz=mx+std::log(a+b);
    for(int k=1;k<=4;k++)result.g[k]=(a*minus.g[k]+b*plus.g[k])/(a+b);
    return result;
}
struct Quotient {
    std::vector<double> m;
    std::vector<Link> edges;
    double isolated2,isolated4;
    Quotient()=default;
    Quotient(const std::vector<Component>& parts,std::vector<Edge> seam,double s2,double s4,double unit):
        isolated2(s2/(unit*unit)),isolated4(s4/std::pow(unit,4)) {
        for(auto c:parts) {
            double a=c.mass/unit; m.push_back(a); isolated2-=a*a; isolated4-=a*a*a*a;
        }
        for(auto& e:seam)if(e.first>e.second)std::swap(e.first,e.second);
        std::sort(seam.begin(),seam.end());
        for(auto [i,j]:seam) {
            if(!edges.empty() && edges.back().i==i && edges.back().j==j)++edges.back().n;
            else edges.push_back({i,j,1});
        }
        std::sort(edges.begin(),edges.end(),[&](Link x,Link y){
            return std::tuple(x.n,m[x.i]*m[x.j],x.i,x.j)>std::tuple(y.n,m[y.i]*m[y.j],y.i,y.j);
        });
    }
    std::array<double,2> evaluate(int requested) const {
        const int n=int(m.size()),h=std::min(requested,n);
        std::vector<int> indices(n),hub(n,-1);
        std::iota(indices.begin(),indices.end(),0);
        std::partial_sort(indices.begin(),indices.begin()+h,indices.end(),[&](int i,int j){
            return std::pair(m[i],i)>std::pair(m[j],j);
        });
        for(int k=0;k<h;k++)hub[indices[k]]=k;
        Set sets(n);
        std::vector<std::vector<Edge>> graph(n);
        std::vector<Link> lead;
        for(Link e:edges) {
            if(hub[e.i]>=0 || hub[e.j]>=0)lead.push_back(e);
            else if(sets.link(e.i,e.j)){graph[e.i].push_back({e.j,e.n});graph[e.j].push_back({e.i,e.n});}
        }
        std::vector<int> parent(n,-2),bond(n),order;
        for(int i=0;i<n;i++)if(hub[i]<0 && parent[i]==-2) {
            auto start=order.size();order.push_back(i);parent[i]=-1;
            for(auto j=start;j<order.size();j++)for(auto [v,w]:graph[order[j]])if(parent[v]==-2) {
                parent[v]=order[j];bond[v]=w;order.push_back(v);
            }
        }
        std::vector<std::array<Law,2>> rows(n);
        std::vector<double> field(n);
        double maxlog=-INFINITY,z=0,m2=0,m4=0;
        const int states=1<<std::max(0,h-1); // fix the final hub positive by global spin flip
        for(int bits=0;bits<states;bits++) {
            auto sign=[&](int k){return k==h-1 || ((bits>>k)&1) ? 1:-1;};
            std::fill(field.begin(),field.end(),0.);
            double central=0,logw=0;
            for(int k=0;k<h;k++)central+=m[indices[k]]*sign(k);
            for(auto [i,j,weight]:lead) {
                if(hub[i]<0)field[i]+=beta*weight*sign(hub[j]);
                else if(hub[j]<0)field[j]+=beta*weight*sign(hub[i]);
                else logw+=beta*weight*sign(hub[i])*sign(hub[j]);
            }
            Law total=atom(logw,central);
            for(int i:order){rows[i][0]=atom(-field[i],-m[i]);rows[i][1]=atom(field[i],m[i]);}
            for(auto it=order.rbegin();it!=order.rend();++it) {
                int i=*it,j=parent[i];auto& row=rows[i];
                if(j<0)multiply(total,mixture(row[0],row[1],0));
                else for(int s=0;s<2;++s)multiply(rows[j][s],mixture(row[0],row[1],(2*s-1)*beta*bond[i]));
            }
            if(total.logz>maxlog){double rescale=std::exp(maxlog-total.logz);z*=rescale;m2*=rescale;m4*=rescale;maxlog=total.logz;}
            double w=std::exp(total.logz-maxlog);z+=w;m2+=w*2*total.g[2];m4+=w*24*total.g[4];
        }
        double v=m2/z;return {isolated2+v,2*isolated4+3*v*v-m4/z};
    }
    double step(std::vector<int>& spins,std::mt19937_64& gen) const {
        const int n=int(m.size());Set set(n);
        for(auto [i,j,weight]:edges)if(spins[i]==spins[j] &&
            std::generate_canonical<double,53>(gen)<-std::expm1(-2*beta*weight))set.link(i,j);
        std::vector<double> size(n);
        for(int i=0;i<n;i++)size[set.find(i)]+=m[i];
        double sum=isolated2;
        for(int i=0;i<n;i++)if(set.a[i]<0){sum+=size[i]*size[i];spins[i]=(gen()>>63)?1:-1;}
        for(int i=0;i<n;i++)spins[i]=spins[set.find(i)];
        return sum;
    }
    // Query genuine FK bonds between selected child atoms, keeping all other
    // couplings for the next report. Parallel physical bonds form one trial.
    std::pair<Quotient,std::vector<int>> reveal(std::vector<int> spin,int budget,std::mt19937_64& rng,bool uniform=false,
                                                std::vector<int>* contraction_map=nullptr) const {
        std::vector<int> order(edges.size());
        std::iota(order.begin(),order.end(),0);
        const int count=std::min(budget,int(order.size()));
        auto merit=[&](int k){auto [i,j,n]=edges[k];return std::pair(m[i]*m[j]*std::tanh(beta*n),k);};
        if(uniform)std::shuffle(order.begin(),order.end(),rng);
        else std::partial_sort(order.begin(),order.begin()+count,order.end(),[&](int i,int j){return merit(i)>merit(j);});
        std::vector<bool> queried(edges.size());
        Set groups(m.size());
        for(int t=0;t<count;t++){
            int k=order[t];auto [i,j,n]=edges[k];queried[k]=true;
            if(spin[i]==spin[j] && std::generate_canonical<double,53>(rng)<-std::expm1(-2*beta*n))groups.link(i,j);
        }
        Quotient q;q.isolated2=isolated2;q.isolated4=isolated4;
        std::vector<int> remap(m.size(),-1),sign;
        for(int i=0;i<int(m.size());i++){
            int root=groups.find(i);
            if(remap[root]<0){remap[root]=int(q.m.size());q.m.push_back(0);sign.push_back(spin[i]);}
            q.m[remap[root]]+=m[i];
        }
        if(contraction_map){
            contraction_map->resize(m.size());
            for(int i=0;i<int(m.size());i++)(*contraction_map)[i]=remap[groups.find(i)];
        }
        std::vector<Link> rest;
        for(int k=0;k<int(edges.size());k++)if(!queried[k]){
            auto [i,j,n]=edges[k];
            i=remap[groups.find(i)];j=remap[groups.find(j)];
            if(i!=j)rest.push_back({std::min(i,j),std::max(i,j),n});
        }
        std::sort(rest.begin(),rest.end(),[](Link a,Link b){return std::pair(a.i,a.j)<std::pair(b.i,b.j);});
        for(auto e:rest){
            if(!q.edges.empty() && q.edges.back().i==e.i && q.edges.back().j==e.j)q.edges.back().n+=e.n;
            else q.edges.push_back(e);
        }
        std::sort(q.edges.begin(),q.edges.end(),[&](Link a,Link b){
            return std::tuple(a.n,q.m[a.i]*q.m[a.j],a.i,a.j)>std::tuple(b.n,q.m[b.i]*q.m[b.j],b.i,b.j);
        });
        return {std::move(q),std::move(sign)};
    }
};
void verify() {
    std::vector<Component> c{{3,0,0},{2,1,0},{1,2,0},{4,3,0},{2,4,0}};
    std::vector<Edge> ed{{0,1},{0,1},{0,2},{1,2},{2,3},{0,3},{3,4},{1,4}};
    Quotient g(c,ed,34,370,1); // recompute isolated moments exactly below
    g.isolated2=2;g.isolated4=2;
    double z=0,v=0,four=0;
    for(int k=0;k<32;k++){
        auto s=[&](int i){return ((k>>i)&1)*2-1;};
        double y=0,j=0;for(int i=0;i<5;i++)y+=s(i)*c[i].mass;
        for(auto [a,b]:ed)j+=beta*s(a)*s(b);
        double w=std::exp(j);z+=w;v+=w*y*y;four+=w*std::pow(y,4);
    }
    v/=z;four/=z;
    double last=-1;
    for(int h=0;h<=5;h++) {
        auto a=g.evaluate(h);
        if(a[1]+1e-8<last)throw std::runtime_error("nested subgraph inequality");
        if(h>=4 && (std::abs(a[0]-2-v)>1e-9 || std::abs(a[1]-4-3*v*v+four)>1e-8))
            throw std::runtime_error("exact moment verification");
        last=a[1];
    }
}
void measure_forest(const Quotient& g, const std::vector<int>& spin, std::mt19937_64& local,
                    std::ostream& out) {
    for(int h : {0,2,4}) {
        const auto moments=g.evaluate(h);
        out<<moments[0]<<','<<moments[1]<<',';
    }
    auto conditional_spin=spin;
    double t=0;
    for(int i=1;i<=16;i++) {
        t+=g.step(conditional_spin,local);
        if(i==1 || i==4)out<<t/i<<',';
    }
    out<<t/16<<'\n';
}
void measure_reveal(Quotient g, std::vector<int> spin, std::mt19937_64& reveal_rng,
                    std::mt19937_64& local, std::ostream& out, int final_stage=128) {
    int previous=0;
    for(int stage : {8,32,128,512}) {
        if(stage>final_stage)break;
        auto next=g.reveal(spin,stage-previous,reveal_rng);
        g=std::move(next.first);
        spin=std::move(next.second);
        previous=stage;
        out<<stage<<',';
        measure_forest(g,spin,local,out);
    }
}
}
#ifndef SEAM_FOREST_LIBRARY
int main(int argc,char** argv){
    try{
        verify();if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=8 && argc!=9)throw std::invalid_argument("side seed burn observations stride unit output [reveal]");
        bool versus=argc==9 && std::string(argv[8])=="versus";
        bool adaptive=argc==9 && (versus || std::string(argv[8])=="reveal");
        if(argc==9 && !adaptive)throw std::invalid_argument("unknown analysis mode");
        int side=std::stoi(argv[1]),burn=std::stoi(argv[3]),n=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        double unit=std::stod(argv[6]);auto seed=std::stoull(argv[2]);
        if(side<2||side%2||side>128||burn<0||n<=0||stride<=0||!(unit>0))throw std::invalid_argument("range");
        Chain chain(side,seed,1);std::mt19937_64 local(seed^0x27d96147ac3981bdULL);
        std::ofstream out(argv[7]);out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(16);
        if(adaptive)out<<"stage,";
        out<<"v0,k0,v2,k2,v4,k4,t1,t4,t16\n";
        std::mt19937_64 reveal_rng(seed^0xadc6ab79d15625adULL);
        for(int i=0;i<burn;i++)chain.sweep();
        for(int j=0;j<n;j++){
            for(int i=1;i<stride;i++)chain.sweep();
            chain.sweep(nullptr,[&](const auto& parts,const auto& seam,double s2,double s4,const auto& initial){
                Quotient g(parts,seam,s2,s4,unit);
                auto outer=initial;
                if(!adaptive){measure_forest(g,outer,local,out);return;}
                if(versus){
                    const auto original=g;
                    for(int arm=0;arm<3;arm++){
                        g=original;outer=initial;
                        std::vector<int> batches=arm==1 ? std::vector<int>{128} : std::vector<int>{8,24,96};
                        for(int n:batches){
                            auto next=g.reveal(outer,n,reveal_rng,arm==0);
                            g=std::move(next.first);outer=std::move(next.second);
                        }
                        out<<arm<<',';measure_forest(g,outer,local,out);
                    }
                    return;
                }
                measure_reveal(std::move(g),std::move(outer),reveal_rng,local,out);
            });
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
#endif

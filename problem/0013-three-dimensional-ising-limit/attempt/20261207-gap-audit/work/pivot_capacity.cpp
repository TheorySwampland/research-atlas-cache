// Independent FK evaluations of the quadratic forms on a sampled set of cut sites.
#define PIVOT_NO_MAIN
#include "pivot_probe.cpp"

struct WindowMass {
    Chain chain;
    vector<array<double,2>> weight;
    vector<int> touched;
    WindowMass(const Geometry& g, bool hot, Bits seed)
        : chain(g,g.edges,false,hot,seed),weight(g.volume) {}
    void sweep(const Geometry& g,Bits p) {
        for(int r:touched) weight[r]={};
        touched.clear();
        chain.sweep(p);
        for(auto s:g.sites) {
            int r=chain.clusters.root(s.id);
            if(weight[r][0]==0 && weight[r][1]==0) touched.push_back(r);
            weight[r][s.window]+=s.weight;
        }
    }
};
struct Data { array<int,3> r; array<double,3> x,y; };
using Terms=array<double,5>;

Terms evaluate(const vector<int>& s, vector<WindowMass>& aux) {
    Terms value{};
    if(s.empty()) return value;
    vector<Data> data;
    for(int v:s) {
        Data row{};
        for(int j=0;j<3;++j) {
            int r=aux[j].chain.clusters.root(v);
            row.r[j]=r; row.x[j]=aux[j].weight[r][0]; row.y[j]=aux[j].weight[r][1];
        }
        data.push_back(row);
    }
    value[0]=1; value[1]=s.size();
    for(const auto& v:data) {
        for(int j=0;j<3;++j) for(int k=0;k<3;++k)
            if(j!=k) value[3]+=v.x[j]*v.y[k]/6.;
        for(const auto& w:data) for(int c=0;c<3;++c) {
            if(v.r[c]!=w.r[c]) continue;
            int a=(c+1)%3,b=(c+2)%3;
            value[2]+=1./3;
            value[4]+=(v.x[a]*w.y[b]+v.x[b]*w.y[a])/6.;
        }
    }
    return value;
}
int main(int argc,char**argv) {
    if(argc!=8) return 1;
    int w=std::stoi(argv[1]),ch=std::stoi(argv[2]),warm=std::stoi(argv[3]),batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    double f=std::stod(argv[6]);
    if(w<8 || w%8 || ch<0 || warm<0 || batches<1 || steps<1 || f<=0) return 2;
    Geometry g(w); Bits seed=0xab217c3ebaull+35899ull*w+101693ull*ch;
    Chain chain(g,g.edges,false,ch%2,seed); Pivots piv(g); vector<WindowMass> aux;
    aux.reserve(3);
    for(int j=0;j<3;++j) aux.emplace_back(g,(j+ch)%2,seed ^ (0xc8633fe7883ab1ull*(j+1)));
    Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    for(int v=0;v<warm;++v) {chain.sweep(p); for(auto& a:aux) a.chain.sweep(p);}
    for(int bi=0;bi<batches;++bi) {
        array<array<array<Terms,4>,2>,2> sums{};
        double vf=0,gxy=0;
        for(int step=0;step<steps;++step) {
            piv.sweep(chain,p); for(auto& a:aux) a.sweep(g,p);
            double vx,v; auto cand=piv.scan(chain.clusters,std::sqrt(f)/16,vx,v);
            vf+=v;
            for(auto& a:aux) for(int c:a.touched) gxy+=a.weight[c][0]*a.weight[c][1]/3.;
            for(int i=0;i<2;++i) for(int inner=0;inner<2;++inner) {
                vector<int> sites;
                for(auto [z,m]:cand) if(m>=std::sqrt(f)/(i ? 16 : 8)) {
                    const auto& c=piv.coords[z];
                    if(inner && (c[0]<w/4 || c[0]>=3*w/4 || c[1]<w/4 || c[1]>=3*w/4 ||
                                c[2]<w/2 || c[2]>=3*w/2)) continue;
                    sites.push_back(z);
                }
                int sz=sites.size(), bin=sz<4 ? 0 : sz<8 ? 1 : sz<16 ? 2 : 3;
                auto vals=evaluate(sites,aux);
                for(int k=0;k<5;++k) sums[i][inner][bin][k]+=vals[k];
            }
        }
        for(int i=0;i<2;++i) for(int inner=0;inner<2;++inner) for(int b=0;b<4;++b) {
            std::cout<<w<<'\t'<<ch<<'\t'<<bi<<'\t'<<steps<<'\t'<<i<<'\t'<<inner<<'\t'<<b
                     <<'\t'<<std::setprecision(12)<<f<<'\t'<<vf/steps<<'\t'<<gxy/steps;
            for(double z:sums[i][inner][b]) std::cout<<'\t'<<z/steps;
            std::cout<<'\n';
        }
    }
}

// Periodic host. Average exactly over all relative translations of the measured roots.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main unplanted_probe_entry
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

void make_periodic(Sample& layer) {
    int w = layer.width;
    for (int i = 0; i < w; ++i) for (int j = 0; j < w; ++j) {
        int x = (i*w+j)*w, y = i*w*w+j, z = i*w+j;
        layer.edges.emplace_back(x, x+w-1);
        layer.edges.emplace_back(y, y+w*(w-1));
        layer.edges.emplace_back(z, z+w*w*(w-1));
    }
    layer.open.resize(layer.edges.size());
    layer.tree.resize(layer.edges.size());
    layer.odd.resize(layer.edges.size());
}
vector<Site> template_window(int w, int h) {
    vector<Site> sites;
    double total = 0;
    for (int z=0; z<w; ++z) for (int y=0; y<w; ++y) for (int x=0; x<w; ++x) {
        double mass = bump((2*x+1-w)/double(h))*bump((2*y+1-w)/double(h))*bump((2*z+1-w)/double(h));
        if (mass>0) { sites.push_back({(z*w+y)*w+x,mass}); total+=mass; }
    }
    for (auto& s : sites) s.weight/=total;
    return sites;
}
double uniform_variance_sample(Sample& layer) {
    double variance=0;
    for (int n : layer.fk.parent) if(n<0) variance+=double(n)*n;
    return variance/(double(layer.size)*layer.size);
}
using Coord = std::array<int,3>;
Coord unpack(int v, int w) { return {v%w, v/w%w, v/(w*w)}; }
struct Root { vector<Coord> site; double weight; };
Root measured_root(Sample& layer, const vector<Site>& f, std::mt19937_64& rng) {
    int w=layer.width, radius=w/4;
    auto end=magnetic_pair(layer,f,rng);
    auto anchor=unpack(end.a,w);
    Components full(layer.size), local(layer.size);
    vector<unsigned char> occupied, inside(layer.size);
    layer.add_current(full,end.a,end.b,&occupied);
    for(int v=0; v<layer.size; ++v) {
        auto c=unpack(v,w);
        inside[v]=true;
        for(int j=0;j<3;++j) {
            int d=std::abs(c[j]-anchor[j]);
            if(std::min(d,w-d)>radius) inside[v]=false;
        }
    }
    for(size_t e=0;e<occupied.size();++e) if(occupied[e]) {
        auto [u,v]=layer.edges[e];
        if(inside[u] && inside[v]) local.join(u,v);
    }
    Root result{{},end.mass};
    int label=local.root(end.a);
    for(int v=0;v<layer.size;++v) if(local.root(v)==label) result.site.push_back(unpack(v,w));
    return result;
}
struct Shift { double coverage, inverse, energy; };
Shift measure(const vector<Coord>& a, const vector<Coord>& b, int w) {
    int volume=w*w*w, n=0;
    vector<int> count(volume), mod(2*w);
    for(int j=0;j<2*w;++j) mod[j]=j%w;
    double collision=0;
    for(auto x:a) for(auto y:b) {
        int t=(mod[w+x[2]-y[2]]*w+mod[w+x[1]-y[1]])*w+mod[w+x[0]-y[0]];
        if(!count[t]) ++n;
        collision+=2*count[t]+1;
        ++count[t];
    }
    double pairs=double(a.size())*b.size();
    double energy=volume*collision/(pairs*pairs), coverage=n/double(volume);
    if(coverage+1e-12<1/energy) std::abort();
    return {coverage,1/energy,energy};
}
bool check_shift() {
    int w=8; vector<Coord> x,y,z;
    for(int i=0;i<w;++i) {
        x.push_back({i,0,0}); y.push_back({0,i,0}); z.push_back({0,0,i});
    }
    auto a=measure(x,y,w), b=measure(z,z,w);
    return a.coverage==1./w && a.inverse==a.coverage && b.coverage==1./(w*w) && b.inverse==b.coverage;
}
#ifndef SHIFTED_ROOT_NO_MAIN
int main(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="check") return check_shift()?0:1;
    if(argc!=5) return 1;
    int w=std::stoi(argv[1]), id=std::stoi(argv[2]), burn=std::stoi(argv[3]), steps=std::stoi(argv[4]);
    if(w<8||w>48||w%4||id<0||burn<0||steps<1)return 2;
    std::mt19937_64 rng(0x294dec65ULL+Bits(w)*92761+Bits(id)*292021);
    Sample r(w,w-1,1,false,.221654626,rng(),id%2==0), b(w,w-1,1,false,.221654626,rng(),id%2!=0);
    make_periodic(r);make_periodic(b);
    auto small=template_window(w,w/2),large=template_window(w,w);
    std::array<double,5> sum[2]{};
    for(int t=-burn;t<steps;++t) {
        r.sweep(); b.sweep();
        if(t<0)continue;
        auto a=measured_root(r,small,rng);
        for(int j=0;j<2;++j) {
            auto other=measured_root(b,j?large:small,rng);
            auto v=measure(a.site,other.site,w);
            double weight=a.weight*other.weight;
            sum[j][0]+=weight; sum[j][1]+=weight*v.coverage; sum[j][2]+=weight*v.inverse;
            sum[j][3]+=weight*v.energy;
            sum[j][4]+=uniform_variance_sample(r)*uniform_variance_sample(b);
        }
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps;
    for(auto& arr:sum) for(double val:arr)std::cout<<' '<<val;
    std::cout<<'\n';
}
#endif

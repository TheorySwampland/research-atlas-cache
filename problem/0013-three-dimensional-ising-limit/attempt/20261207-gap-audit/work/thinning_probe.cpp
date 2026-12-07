// Arguments: width, chain, burn-in, batches, sweeps per batch.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"

using std::array;
using std::vector;

struct ThinningProbe {
    const Geometry& geometry;
    Chain spin;
    Random mask_rng;
    Components light, heavy;
    vector<unsigned char> mark;
    vector<array<double,3>> original;
    vector<double> child_light, child_heavy;
    vector<int> parents, children_light, children_heavy;
    ThinningProbe(const Geometry& g, int chain)
        : geometry(g), spin(g,g.edges,false,chain%2,0x692f3801ULL+g.width*98741ULL+chain*67307ULL),
          mask_rng{0xce059c1dULL+g.width*77377ULL+chain*90787ULL}, light(g.volume), heavy(g.volume),
          mark(g.volume), original(g.volume), child_light(g.volume), child_heavy(g.volume) {}

    array<double,3> sweep(Bits bond, Bits low, Bits high) {
        auto& base=spin.clusters;
        base.reset(); light.reset(); heavy.reset();
        for (auto& m:mark) {
            Bits draw=mask_rng();
            m=(draw<low)+(draw<high); // heavy deletes both kinds of mark, light deletes only 2.
        }
        for (auto e:geometry.edges) {
            if (spin.spin[e.u]!=spin.spin[e.v] || spin.rng()>=bond) continue;
            base.join(e.u,e.v);
            int flag=std::max(mark[e.u],mark[e.v]);
            if (flag<2) light.join(e.u,e.v);
            if (flag==0) heavy.join(e.u,e.v);
        }
        for(int i=0;i<geometry.volume;++i) if(base.parent[i]<0) spin.spin[i]=spin.rng()>>63;
        for(int i=0;i<geometry.volume;++i) if(base.parent[i]>=0) spin.spin[i]=spin.spin[base.root(i)];
        for(auto s:geometry.sites) {
            if(s.window!=0) continue;
            int r=base.root(s.id);
            if(original[r][0]==0) parents.push_back(r);
            original[r][0]+=s.weight;
            if(mark[s.id]<2) {
                original[r][1]+=s.weight; int h=light.root(s.id);
                if(child_light[h]==0) children_light.push_back(h);
                child_light[h]+=s.weight;
            }
            if(mark[s.id]==0) {
                original[r][2]+=s.weight; int h=heavy.root(s.id);
                if(child_heavy[h]==0) children_heavy.push_back(h);
                child_heavy[h]+=s.weight;
            }
        }
        array<double,3> result{};
        for(int r:parents) {
            for(int a=0;a<3;++a) result[a]+=original[r][a]*original[r][a];
            original[r]={};
        }
        for(int h:children_light){result[1]-=child_light[h]*child_light[h];child_light[h]=0;}
        for(int h:children_heavy){result[2]-=child_heavy[h]*child_heavy[h];child_heavy[h]=0;}
        parents.clear();children_light.clear();children_heavy.clear();
        return result;
    }
};
int main(int argc,char** argv) {
    if(argc!=6)return 1;
    int w=std::atoi(argv[1]),c=std::atoi(argv[2]),warm=std::atoi(argv[3]);
    int batches=std::atoi(argv[4]),steps=std::atoi(argv[5]);
    if(w<8 || w%8 || c<0 || warm<0 || batches<1 || steps<1) return 2;
    Geometry g(w); ThinningProbe probe(g,c);
    Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    Bits low=static_cast<Bits>(std::ldexp(1./w,64)), high=static_cast<Bits>(std::ldexp(4./w,64));
    for(int i=0;i<warm;++i) probe.spin.sweep(p);
    for(int b=0;b<batches;++b) {
        array<double,3> total{};
        for(int j=0;j<steps;++j){
            auto values=probe.sweep(p,low,high);
            for(int i=0;i<3;++i) total[i]+=values[i];
        }
        std::cout<<w<<'\t'<<c<<'\t'<<warm<<'\t'<<b<<'\t'<<steps<<std::setprecision(15);
        for(double x:total) std::cout<<'\t'<<x;
        std::cout<<'\n';
    }
}

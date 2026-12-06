#define FK_PARENT_PRUNE_LIBRARY
#include "fk-parent-prune.cpp"
#include <iomanip>

namespace {
struct GridEdge {int a,b;};
struct Layout {
    int l, n;
    std::vector<GridEdge> all;
    std::vector<std::vector<GridEdge>> stage;
    explicit Layout(int side):l(side),n(side*side*side) {
        // Stage zero is the unchanged leaf interior. Each later stage is a dyadic join.
        for(int width=8;width<=l;width*=2)stage.emplace_back();
        const std::array<int,3> offset{l*l,l,1};
        for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z) {
            const int a=(x*l+y)*l+z;
            std::array<int,3> coords{x,y,z};
            for(int d=0;d<3;++d) {
                const int boundary=coords[d]+1;
                if(boundary==l)continue;
                int level=0;
                for(int stride=8;boundary%stride==0;stride*=2)++level;
                GridEdge e{a,a+offset[d]};
                stage[level].push_back(e);
                all.push_back(e);
            }
        }
        for(size_t i=1;i<stage.size();++i) {
            const int w=8<<i;
            if(int(stage[i].size())!=3*n/w)throw std::runtime_error("invalid layer geometry");
        }
    }
};

class NativeGrid {
    std::mt19937_64 rng_;
    std::vector<uint8_t> spins_,colors_;
    double p_;
public:
    Forest forest;
    std::vector<uint8_t> mask;
    NativeGrid(const Layout& g,uint64_t seed):rng_(seed),spins_(g.n),colors_(g.n),
        p_(-std::expm1(-2*beta)),forest(g.n),mask(3*g.n) {
        for(auto& s:spins_)s=uint8_t(rng_()>>63);
    }
    static int index(const Layout& g,GridEdge e) {
        int step=e.b-e.a;
        return 3*e.a+(step==1?2:step==g.l?1:0);
    }
    void sweep(const Layout& g,bool save) {
        forest.reset();
        for(auto e:g.all) {
            bool open=spins_[e.a]==spins_[e.b] && std::generate_canonical<double,53>(rng_)<p_;
            if(open)forest.join(e.a,e.b);
            if(save)mask[index(g,e)]=open;
        }
        for(int i=0;i<g.n;++i)if(forest.is_root(i))colors_[i]=uint8_t(rng_()>>63);
        for(int i=0;i<g.n;++i)spins_[i]=colors_[forest.root(i)];
    }
};

struct Charge {int eligible=0,queried=0,open=0,kept_open=0;};
struct Readout {double t2=0,s4=0,sign_loss=0,lost_sites=0;std::vector<Charge> layers;};

Readout solve(const Layout& layout,NativeGrid& native,const Forest& leaves,int h,bool verify_marks,Forest* terminal=nullptr) {
    const int n=layout.n,l=layout.l;
    Forest edited=leaves;
    Readout out;
    for(size_t level=1;level<layout.stage.size();++level) {
        const int w=8<<level;
        const auto& edges=layout.stage[level];
        // In a fixed mask, the union of child components reachable from all marked seeds
        // is exactly the explored set of the adaptive search. The temporary full union
        // computes this set only; no unqueried edge is added to the passed-on components.
        Forest reached=edited;
        for(auto e:edges)if(native.mask[NativeGrid::index(layout,e)])reached.join(e.a,e.b);
        std::vector<uint8_t> marked(n);
        auto seed=[&](int x){return (x&(w-1))==0 || (x&(w-1))==w-1 || (h && (x&(h-1))==h/2);};
        for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z)
            if(seed(x)||seed(y)||seed(z))marked[reached.root((x*l+y)*l+z)]=1;
        Charge charge;
        for(auto e:edges) {
            const bool query=marked[reached.root(e.a)] || marked[reached.root(e.b)];
            const bool open=native.mask[NativeGrid::index(layout,e)];
            ++charge.eligible;
            charge.queried+=query;
            charge.open+=open;
            if(open && query){edited.join(e.a,e.b);++charge.kept_open;}
        }
        if(verify_marks)for(int i=0;i<n;++i) {
            int r=reached.root(i);
            if(marked[r] && edited.mass(edited.root(i))!=reached.mass(r))throw std::logic_error("protected cluster split");
        }
        out.layers.push_back(charge);
    }
    // Couple the signs on largest surviving subclusters to the original signs.
    std::vector<int> largest(n);
    for(int i=0;i<n;++i)if(edited.is_root(i)) {
        const int mass=edited.mass(i),parent=native.forest.root(i);
        const double q=double(mass)*mass;
        out.t2+=q;out.s4+=q*q;
        largest[parent]=std::max(largest[parent],mass);
    }
    out.sign_loss=out.t2;
    for(int i=0;i<n;++i)if(native.forest.is_root(i)) {
        const int m=native.forest.mass(i);
        out.sign_loss+=double(m)*m-2.*m*largest[i];
        if(largest[i]!=m)out.lost_sites+=m;
        if(h && largest[i]!=m && m>(h-1)*(h-1)*(h-1))
            throw std::logic_error("split native component larger than a mesh chamber");
    }
    if(verify_marks)for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z) {
        const auto protected_coordinate=[&](int c){return c==0 || c==l-1 || (h && c%h==h/2);};
        if(!protected_coordinate(x) && !protected_coordinate(y) && !protected_coordinate(z))continue;
        const int i=(x*l+y)*l+z;
        if(edited.mass(edited.root(i))!=native.forest.mass(native.forest.root(i)))
            throw std::logic_error("full-lattice protected cluster split");
    }
    if(out.sign_loss<0)throw std::logic_error("negative coupling loss");
    if(terminal)*terminal=std::move(edited);
    return out;
}
}

#ifndef SEAM_GRID_FLOW_LIBRARY
int main(int argc,char** argv) {
    try {
        if(argc!=7)throw std::invalid_argument("side seed burn kept stride output");
        int l=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        if((l!=32 && l!=64) || burn<0 || kept<1 || stride<1)throw std::invalid_argument("invalid run");
        Layout layout(l);NativeGrid native(layout,std::stoull(argv[2]));
        for(int i=0;i<burn;++i)native.sweep(layout,false);
        std::ofstream out(argv[6]);out.exceptions(std::ios::badbit|std::ios::failbit);
        out<<std::setprecision(16)<<"report,h,level,eligible,queried,open,keptopen,t2,s4,native2,native4,signloss,lostsites\n";
        for(int rep=0;rep<kept;++rep) {
            for(int i=1;i<stride;++i)native.sweep(layout,false);
            native.sweep(layout,true);
            Forest leaves(layout.n);leaves.reset();
            for(auto e:layout.stage[0])if(native.mask[NativeGrid::index(layout,e)])leaves.join(e.a,e.b);
            double t2=0,s4=0;
            for(int i=0;i<layout.n;++i)if(native.forest.is_root(i)) {
                const double m=native.forest.mass(i),q=m*m;t2+=q;s4+=q*q;
            }
            for(int h:{0,4,8,16}) {
                auto read=solve(layout,native,leaves,h,rep==0);
                for(size_t k=0;k<read.layers.size();++k) {
                    auto c=read.layers[k];
                    out<<rep<<','<<h<<','<<(16<<k)<<','<<c.eligible<<','<<c.queried<<','<<c.open<<','<<c.kept_open<<','
                       <<read.t2<<','<<read.s4<<','<<t2<<','<<s4<<','<<read.sign_loss<<','<<read.lost_sites<<'\n';
                }
            }
        }
    } catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
#endif

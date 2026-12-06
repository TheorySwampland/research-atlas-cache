#define SEAM_FOREST_LIBRARY
#include "seam-forest.cpp"
#include <filesystem>

namespace {
class LowerSeamChain {
    int side_, volume_;
    std::mt19937_64 rng_;
    std::vector<std::uint8_t> spin_, color_;
    std::vector<Edge> inside_, top_;
    int removed_=0;
    static inline const uint64_t cutoff=static_cast<uint64_t>(-std::expm1(-2*beta)*0x1p53);

    bool open(Edge e) {
        return spin_[e.first]==spin_[e.second] && (rng_()>>11)<cutoff;
    }

public:
    LowerSeamChain(int l,uint64_t seed,const std::string& mode):
        side_(l),volume_(l*l*l),rng_(seed),spin_(volume_),color_(volume_) {
        for(auto& s:spin_)s=uint8_t(rng_()>>63);
        const std::array<int,3> step{l*l,l,1};
        for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z) {
            const std::array<int,3> c{x,y,z};
            const int a=x*l*l+y*l+z;
            for(int axis=0;axis<3;++axis) {
                const int forward=c[axis]+1;
                if(forward==l)continue;
                Edge e{a,a+step[axis]};
                if(forward==l/2){top_.push_back(e);continue;}
                const bool lower=forward==l/4 || forward==3*l/4;
                const bool sparse=c[(axis+1)%3]%4==0 && c[(axis+2)%3]%4==0;
                if(lower && (mode=="cut" || (mode=="sparse" && sparse))){++removed_;continue;}
                inside_.push_back(e);
            }
        }
        const int expected=mode=="cut" ? 6*l*l : (mode=="sparse" ? 6*(l/4)*(l/4) : 0);
        if(removed_!=expected || int(top_.size())!=3*l*l ||
           int(inside_.size()+top_.size())+removed_!=3*(l-1)*l*l)throw std::runtime_error("edge accounting");
    }

    int removed() const{return removed_;}

    std::array<double,2> sweep(const Chain::Observer& observer={}) {
        Set sets(volume_);
        for(auto e:inside_)if(open(e))sets.link(e.first,e.second);
        if(observer) {
            std::vector<Component> parts;
            std::vector<int> index(volume_,-1),initial;
            std::vector<Edge> seam;
            auto remember=[&](int i){
                int r=sets.find(i);
                if(index[r]<0) {
                    index[r]=int(parts.size());
                    const int octant=4*(r/(side_*side_)/(side_/2))+
                                     2*(r/side_%side_/(side_/2))+(r%side_/(side_/2));
                    parts.push_back({-sets.a[r],r,octant});
                    initial.push_back(spin_[r]?1:-1);
                }
                return index[r];
            };
            for(auto [a,b]:top_){int i=remember(a);int j=remember(b);seam.emplace_back(i,j);}
            double sum2=0,sum4=0;
            for(int a:sets.a)if(a<0){double q=double(a)*a;sum2+=q;sum4+=q*q;}
            observer(parts,seam,sum2,sum4,initial);
        }
        for(auto e:top_)if(open(e))sets.link(e.first,e.second);
        double sum2=0,sum4=0;
        for(int i=0;i<volume_;++i)if(sets.a[i]<0) {
            color_[i]=uint8_t(rng_()>>63);
            if(observer){double q=double(sets.a[i])*sets.a[i];sum2+=q;sum4+=q*q;}
        }
        for(int i=0;i<volume_;++i)spin_[i]=color_[sets.find(i)];
        return {sum2,3*sum2*sum2-2*sum4};
    }
};

void compare_native() {
    Chain original(8,425,1);
    LowerSeamChain study(8,425,"native");
    for(int step=0;step<5;++step) {
        std::array<double,3> first{},second{};
        auto observe=[](auto& out){return [&](const auto& parts,const auto& seam,double s2,double s4,const auto&){
            out={s2,s4,Quotient(parts,seam,s2,s4,64).evaluate(2)[1]};
        };};
        original.sweep(nullptr,observe(first));study.sweep(observe(second));
        if(first!=second)throw std::runtime_error("unmodified quotient disagrees with original sampler");
    }
}

struct Readout {int budget,vertices,edges;double k0,k2,k4,t16;};
}

int main(int argc,char** argv) {
    try {
        if(argc==2 && std::string(argv[1])=="--verify"){verify();compare_native();return 0;}
        if(argc!=8)throw std::invalid_argument("side mode seed burn reports stride file");
        const int l=std::stoi(argv[1]),burn=std::stoi(argv[4]),n=std::stoi(argv[5]),stride=std::stoi(argv[6]);
        std::string mode=argv[2];const auto seed=std::stoull(argv[3]);
        if((l!=16 && l!=32) || (mode!="native" && mode!="cut" && mode!="sparse") ||
           burn<0 || n<1 || stride<1)throw std::invalid_argument("invalid study parameters");
        std::filesystem::path path=argv[7];
        if(std::filesystem::exists(path))throw std::invalid_argument("output exists");
        LowerSeamChain chain(l,seed,mode);
        std::mt19937_64 reveal(seed^0x7fe30ca035bee536ULL),local(seed^0xbf580fbc10759d66ULL);
        const double unit=std::pow(double(l),2.5),unit2=unit*unit;
        for(int i=0;i<burn;++i)chain.sweep();
        std::ofstream out(path);out.exceptions(std::ios::badbit|std::ios::failbit);
        out<<std::setprecision(16)<<"budget,removed,quotient_vertices,quotient_edges,k0,k2,k4,t16,outer2,outer4\n";
        for(int rep=0;rep<n;++rep) {
            for(int k=1;k<stride;++k)chain.sweep();
            std::vector<Readout> rows;
            auto moments=chain.sweep([&](const auto& parts,const auto& seam,double s2,double s4,const auto& initial){
                Quotient g(parts,seam,s2,s4,unit);
                auto signs=initial;
                int previous=0;
                for(int budget:{l*l/128,l*l/32,l*l/8}) {
                    auto next=g.reveal(signs,budget-previous,reveal);
                    g=std::move(next.first);signs=std::move(next.second);
                    auto current=signs;double t=0;
                    for(int j=0;j<16;++j)t+=g.step(current,local);
                    rows.push_back({budget,int(g.m.size()),int(g.edges.size()),g.evaluate(0)[1],
                                    g.evaluate(2)[1],g.evaluate(4)[1],t/16});
                    previous=budget;
                }
            });
            for(auto row:rows)out<<row.budget<<','<<chain.removed()<<','<<row.vertices<<','<<row.edges<<','
                <<row.k0<<','<<row.k2<<','<<row.k4<<','<<row.t16<<','<<moments[0]/unit2<<','<<moments[1]/(unit2*unit2)<<'\n';
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}

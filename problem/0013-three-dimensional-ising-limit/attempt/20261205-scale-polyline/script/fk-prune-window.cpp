#define FK_PARENT_PRUNE_LIBRARY
#include "fk-parent-prune.cpp"
#include <iomanip>
#include <numeric>

namespace {
using Mass = std::array<double,4>;

class Windows {
public:
    explicit Windows(int L) : index_(L*L*L,-1) {
        const std::array<int,4> octant{0,3,5,6};
        for(int k=0;k<4;++k){
            const int c=octant[k];double total=0;
            for(int x=0;x<L;++x)for(int y=0;y<L;++y)for(int z=0;z<L;++z){
                double w=bump(x,c>>2,L)*bump(y,(c>>1)&1,L)*bump(z,c&1,L);
                if(w>0){sites_[k].emplace_back((x*L+y)*L+z,w);total+=w;}
            }
            for(auto& s:sites_[k])s.second/=total;
        }
    }

    void report(Forest& forest,std::ostream& out) {
        for(int k=0;k<4;++k)for(auto [v,w]:sites_[k]) {
            const int r=forest.root(v);
            if(index_[r]<0){index_[r]=static_cast<int>(mass_.size());mass_.push_back({});roots_.push_back(r);}
            mass_[index_[r]][k]+=w;
        }
        std::array<double,11> moments{};
        for(const auto& m:mass_) {
            int ij=0;
            for(int i=0;i<4;++i)for(int j=i;j<4;++j)moments[ij++]+=m[i]*m[j];
            moments[10]+=m[0]*m[1]*m[2]*m[3];
        }
        for(int r:roots_)index_[r]=-1;
        roots_.clear();
        mass_.clear();
        for(int i=0;i<11;++i){if(i)out<<',';out<<moments[i];}
    }
private:
    static double bump(int i,int bit,int L) {
        const int d=std::abs(i-(L/4+bit*L/2));
        if(6*d>=L)return 0.;
        const double r=6.*d/L;
        return std::exp(1.-1./(1.-r*r));
    }
    std::array<std::vector<std::pair<int,double>>,4> sites_;
    std::vector<int> index_,roots_;
    std::vector<Mass> mass_;
};
}

int main(int argc,char** argv) {
    try{
        if(argc!=6)throw std::invalid_argument("side seed burn kept csv");
        int L=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if(L<32 || L>128 || (L&(L-1)) || burn<0 || kept<1)throw std::invalid_argument("range");
        Chain sampler(L,std::stoull(argv[2]),true,true);
        Windows windows(L);
        std::ofstream out(argv[5]);out.exceptions(std::ios::badbit|std::ios::failbit);
        out<<std::setprecision(17);
        for(int i=0;i<burn;++i)sampler.sweep();
        for(int i=0;i<kept;++i)sampler.sweep(nullptr,false,[&](Forest& original,Forest& p90){
            windows.report(original,out);out<<',';windows.report(p90,out);out<<'\n';
        });
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}

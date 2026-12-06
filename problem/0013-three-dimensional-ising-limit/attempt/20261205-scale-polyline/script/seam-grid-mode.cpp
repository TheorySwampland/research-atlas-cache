#define SEAM_GRID_FLOW_LIBRARY
#include "seam-grid-flow.cpp"

namespace {
struct ModeReading {
    double total=0, difference=0, joint=0, second=0, odd_second=0, mixed_fourth=0;
};

template<class Geometry,class Partition,class Lookup>
ModeReading measure(const Geometry& grid,Partition& part,const Lookup& cosine) {
    const int l=grid.l;
    std::vector<std::array<int,3>> excess(grid.n);
    for(int x=0;x<l;x++)for(int y=0;y<l;y++)for(int z=0;z<l;z++){
        auto& v=excess[part.root((x*l+y)*l+z)];
        v[0]+=(x<l/2 ? 1:-1);
        v[1]+=(y<l/2 ? 1:-1);
        v[2]+=(z<l/2 ? 1:-1);
    }
    double total=1,second=0;
    std::array<double,3> odd2{}, cross{}, diag{};
    std::array<double,3> diff{1,1,1},plus{1,1,1},minus{1,1,1};
    for(int i=0;i<grid.n;i++)if(part.is_root(i)){
        const int mass=part.mass(i);
        second+=double(mass)*mass;
        total*=cosine[mass];
        for(int a=0;a<3;a++){
            const int b=2*excess[i][a];
            const double q=excess[i][a];
            odd2[a]+=q*q;
            cross[a]+=mass*q;
            diag[a]+=double(mass)*mass*q*q;
            diff[a]*=cosine[std::abs(b)];
            plus[a]*=cosine[std::abs(mass+b)];
            minus[a]*=cosine[std::abs(mass-b)];
        }
    }
    ModeReading result;
    result.total=total;result.second=second;
    for(int a=0;a<3;a++){
        result.odd_second+=odd2[a]/3;
        result.mixed_fourth+=(second*odd2[a]+2*cross[a]*cross[a]-2*diag[a])/3;
        result.difference+=diff[a]/3;
        result.joint+=(plus[a]+minus[a])/6;
    }
    return result;
}

void verify(){
    Layout g(8);Forest f(g.n);f.reset();
    for(int i=1;i<g.n;i++)if(i!=100 && i!=310)f.join(i,i-1);
    constexpr double unit=98.7;
    std::vector<double> cs(3*g.n+1);
    for(int i=0;i<int(cs.size());i++)cs[i]=std::cos(i/unit);
    auto got=measure(g,f,cs);
    double total=0,diff=0,joint=0,odd2=0,mixed4=0;
    for(int bits=0;bits<8;bits++){
        double s=0;std::array<double,3> d{};
        for(int i=0;i<g.n;i++){
            int sign=(bits&(1<<(int(i>=100)+int(i>=310))))?1:-1;
            s+=sign;
            const std::array<int,3> xyz{i/64,i/8%8,i%8};
            for(int a=0;a<3;a++)d[a]+=xyz[a]<4?sign:-sign;
        }
        total+=std::cos(s/unit)/8;
        for(double val:d){double c=std::cos(2*val/unit);diff+=c/24;joint+=std::cos(s/unit)*c/24;odd2+=val*val/24;mixed4+=s*s*val*val/24;}
    }
    if(std::abs(odd2-got.odd_second)>1e-8 || std::abs(mixed4-got.mixed_fourth)>1e-5)throw std::runtime_error("conditional fourth enumeration mismatch");
    if(std::abs(total-got.total)+std::abs(diff-got.difference)+std::abs(joint-got.joint)>1e-12)
        throw std::runtime_error("conditional mode enumeration mismatch");
}
}

#ifndef SEAM_GRID_MODE_LIBRARY
int main(int argc,char** argv){
    try{
        verify();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=8)throw std::invalid_argument("expected side seed burn kept stride unit output");
        const int l=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const double unit=std::stod(argv[6]);
        if((l!=32 && l!=64 && l!=128)||burn<0||kept<1||stride<1||!std::isfinite(unit)||unit<=0)
            throw std::invalid_argument("invalid protocol");
        Layout grid(l);NativeGrid chain(grid,std::stoull(argv[2]));
        std::vector<double> cs(3*grid.n+1);
        for(int i=0;i<int(cs.size());i++)cs[i]=std::cos(i/unit);
        for(int i=0;i<burn;i++)chain.sweep(grid,false);
        std::ofstream out(argv[7]);out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(16)<<"native_s,native_d,native_sd,native_v,native_odd2,native_mixed4,mesh_s,mesh_d,mesh_sd,mesh_v,mesh_odd2,mesh_mixed4\n";
        for(int j=0;j<kept;j++){
            for(int i=1;i<stride;i++)chain.sweep(grid,false);
            chain.sweep(grid,true);
            Forest leaves(grid.n),edited(grid.n);leaves.reset();
            for(auto e:grid.stage[0])if(chain.mask[NativeGrid::index(grid,e)])leaves.join(e.a,e.b);
            solve(grid,chain,leaves,8,j==0,&edited);
            const auto x=measure(grid,chain.forest,cs),y=measure(grid,edited,cs);
            const double loss=(x.second-y.second)/(unit*unit);
            if(loss<0 || std::abs(x.total-y.total)>0.5*loss+1e-9 ||
               std::abs(x.difference-y.difference)>2*loss+1e-9 || std::abs(x.joint-y.joint)>2.5*loss+1e-9)
                throw std::runtime_error("conditional cosine transfer");
            out<<x.total<<','<<x.difference<<','<<x.joint<<','<<x.second/(unit*unit)<<','<<x.odd_second/(unit*unit)<<','<<x.mixed_fourth/std::pow(unit,4)<<','
               <<y.total<<','<<y.difference<<','<<y.joint<<','<<y.second/(unit*unit)<<','<<y.odd_second/(unit*unit)<<','<<y.mixed_fourth/std::pow(unit,4)<<'\n';
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
#endif

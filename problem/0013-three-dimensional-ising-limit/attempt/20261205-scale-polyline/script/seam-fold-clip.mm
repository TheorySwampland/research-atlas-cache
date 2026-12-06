// Mirror one free box. Conditional on agreement sites, two Ising systems decouple.
#define main fold_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {
struct Reading {double x,y,s2,d2;};
struct Fold {
    std::vector<int> site,mirror;
    std::vector<Edge> edges;
    std::vector<uint8_t> sigma,agree;
    int l;
    Fold(int side,int axis):l(side) {
        const std::array<int,3> stride{l*l,l,1};
        const int a=stride[axis],b=stride[(axis+1)%3],c=stride[(axis+2)%3];
        for(int i=0;i<l/2;++i)for(int j=0;j<l;++j)for(int k=0;k<l;++k){
            int v=(i*l+j)*l+k;site.push_back(i*a+j*b+k*c);
            mirror.push_back((l-1-i)*a+j*b+k*c);
            if(i+1<l/2)edges.push_back({v,v+l*l});
            if(j+1<l)edges.push_back({v,v+l});
            if(k+1<l)edges.push_back({v,v+1});
        }
        sigma.resize(site.size());agree.resize(site.size());
    }
    std::pair<int,int> prepare(const uint8_t* signs){
        int sum=0,diff=0;
        for(size_t v=0;v<site.size();++v){
            const int s=signs[site[v]],r=signs[mirror[v]];
            sigma[v]=s;agree[v]=(s==r);
            (agree[v]?sum:diff)+=2*(2*s-1);
        }
        return {sum,diff};
    }
    Reading read(const uint8_t* signs,std::mt19937_64& rng){
        const double p=-std::expm1(-4*beta);auto [sum,diff]=prepare(signs);
        Set ds(site.size());
        for(auto [u,v]:edges)if(agree[u]==agree[v] && sigma[u]==sigma[v] &&
            std::generate_canonical<double,53>(rng)<p)ds.link(u,v);
        double x=0.,y=0.;
        for(size_t v=0;v<site.size();++v)if(ds.a[v]<0){
            double mass=-2.*ds.a[v];(agree[v]?x:y)+=mass*mass;
        }
        return {x,y,double(sum)*sum,double(diff)*diff};
    }
};
void verify_fold(){
    Fold fold(2,0);const double p=-std::expm1(-4*beta);
    double z=0.,es=0.,ed=0.,ex=0.,ey=0.,esd=0.,exy=0.,exclip=0.,eyclip=0.,exyclip=0.;
    for(int state=0;state<256;++state){
        std::array<uint8_t,8> signs{};for(int v=0;v<8;++v)signs[v]=(state>>v)&1;
        int energy=0;for(int i=0;i<8;++i)for(int stride:{1,2,4})if(!(i&stride))energy+=signs[i]==signs[i+stride]?1:-1;
        const double w=std::exp(beta*energy);auto [s,d]=fold.prepare(signs.data());
        z+=w;es+=w*s*s;ed+=w*d*d;esd+=w*s*s*d*d;
        for(int mask=0;mask<(1<<fold.edges.size());++mask){
            Set ds(4);double q=w;
            for(size_t k=0;k<fold.edges.size();++k){
                auto [a,b]=fold.edges[k];const double u=fold.agree[a]==fold.agree[b] && fold.sigma[a]==fold.sigma[b]?p:0.;
                if(mask&(1<<k)){q*=u;ds.link(a,b);}else q*=1-u;
            }
            double x=0.,y=0.;for(int i=0;i<4;++i)if(ds.a[i]<0)(fold.agree[i]?x:y)+=4.*ds.a[i]*ds.a[i];
            ex+=q*x;ey+=q*y;exy+=q*x*y;
            x=std::min(8.,x);y=std::min(8.,y);exclip+=q*x;eyclip+=q*y;exyclip+=q*x*y;
        }
    }
    const double full=ex*ey/(z*z)-exy/z,clip=exclip*eyclip/(z*z)-exyclip/z;
    if(std::abs(es-ex)+std::abs(ed-ey)+std::abs(esd-exy)>1e-8*z || clip<=0 || clip>full)
        throw std::runtime_error("folded conditional moment identities failed");
}
}
int main(int argc,char** argv){
 @autoreleasepool{try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_fold();return 0;}
    if(argc!=7)throw std::runtime_error("expected side seed kept ordered|random axes output");
    const int l=std::stoi(argv[1]),kept=std::stoi(argv[3]),axes=std::stoi(argv[5]);auto seed=std::stoull(argv[2]);
    if((l!=32&&l!=64&&l!=128&&l!=256)||kept<1||axes<1||axes>3)throw std::runtime_error("invalid parameters");
    auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
    const bool ordered=std::string(argv[4])=="ordered";std::filesystem::path target=argv[6];auto partial=reserve_output(target);
    std::ofstream out(partial);out.exceptions(std::ios::failbit|std::ios::badbit);out<<"report,axis,x,y,s2,d2\n"<<std::setprecision(16);
    std::vector<Fold> folds;for(int i=0;i<axes;++i)folds.emplace_back(l,i);
    metal_fk::GPU gpu(device,l,beta,seed,true);
    std::mt19937_64 initial(seed^0x9873c82ULL),rng(seed^0x831106ac549cf2ULL);
    auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
    for(int i=0;i<l*l*l;++i)signs[i]=ordered?1u:uint8_t(initial()>>63);
    for(int s=0;s<1024;s+=8)@autoreleasepool{gpu.sweeps(8);}
    const double variance_unit=std::pow(double(l),5);
    for(int r=0;r<kept;++r)@autoreleasepool{
        gpu.sweeps(8);
        for(int a=0;a<axes;++a){
            auto m=folds[a].read(signs,rng);
            out<<r<<','<<a<<','<<m.x/variance_unit<<','<<m.y/variance_unit<<','<<m.s2/variance_unit<<','<<m.d2/variance_unit<<'\n';
        }
        out.flush();
    }
    out.close();std::filesystem::create_hard_link(partial,target);std::filesystem::remove(partial);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

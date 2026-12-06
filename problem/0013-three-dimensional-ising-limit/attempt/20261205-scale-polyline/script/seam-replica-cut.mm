// Two independent native free-box spins. The only geometric cut separates mark types.
#define main replica_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {
constexpr std::array<double,2> rates{1.,2.};
struct Mark {
    std::array<double,2> single{0.,0.}, none{1.,1.};
    std::array<std::array<double,2>,2> color_none{{{1.,1.},{1.,1.}}};
    std::array<double,2> lg_sum{}, lg_max{};
    double joint_ceiling(size_t k) const {
        double larger=std::max(lg_sum[k]*.5,lg_max[k]);
        return std::expm1(-larger)*std::expm1(-std::max(0.,lg_sum[k]-larger));
    }
    void add(int c,double a,double b,int minimum=1) {
        for(size_t k=0;k<rates.size();++k) {
            auto enough=[&](double mass){
                double x=rates[k]*mass;
                return minimum==1 ? -std::expm1(-x) : -std::expm1(std::log1p(x)-x);
            };
            const double hit=enough(a)*enough(b);
            double cost=-std::log1p(-hit);
            if(hit==1.){
                // A very large cluster can make both Poisson tails round to one.
                auto log_few=[&](double mass){
                    double x=rates[k]*mass;
                    return minimum==1 ? -x : std::log1p(x)-x;
                };
                double hi=log_few(a),lo=log_few(b);
                if(hi<lo)std::swap(hi,lo);
                cost=-hi-std::log1p(std::exp(lo-hi)*(-std::expm1(hi)));
            }
            lg_sum[k]+=cost;
            lg_max[k]=std::max(lg_max[k],cost);
            single[k]=single[k]*(1-hit)+none[k]*hit;
            none[k]*=1-hit;
            color_none[c][k]*=1-hit;
        }
    }
};
struct Reading {
    Mark mark,ordinary;
    double max_r=0.,second_r=0.;
    std::array<double,2> color_max{};
    std::array<double,2> cross{};
    double var=0.,mixed_pairs=0.,left=0.,right=0.,cross_native=0.,fourth_native=0.;
};
Reading observe(const uint8_t* s,const uint8_t* t,int l,double unit,std::mt19937_64& aux,int minimum) {
    const int n=l*l*l, area=l*l;
    const double p=-std::expm1(-4*beta);
    Set ds(n);
    auto edge=[&](int i,int j){
        if(s[i]==s[j] && t[i]==t[j] && std::generate_canonical<double,53>(aux)<p)ds.link(i,j);
    };
    for(int i=0;i<n;++i){
        if(i+area<n)edge(i,i+area);
        if(i/l%l+1<l)edge(i,i+l);
        if(i%l+1<l)edge(i,i+1);
    }
    std::vector<int> left(n);
    for(int i=0;i<n/2;++i)++left[ds.find(i)];
    Reading obs;
    double sum_cross=0.,sum_correction=0.;
    for(int i=0;i<n;++i)if(ds.a[i]<0){
        double x=left[i]/unit,y=(-ds.a[i]-left[i])/unit;
        obs.left+=x*x;obs.right+=y*y;obs.cross_native+=x*y;
        obs.var+=(x+y)*(x+y);
        if(!left[i] || left[i]==-ds.a[i])continue;
        const double r=2*x*y;
        int c=s[i]==t[i]?0:1;
        obs.cross[c]+=r;
        obs.second_r=std::max(obs.second_r,std::min(obs.max_r,r));
        obs.max_r=std::max(obs.max_r,r);
        obs.color_max[c]=std::max(obs.color_max[c],r);
        if(minimum>1)obs.ordinary.add(c,std::sqrt(2.)*x,std::sqrt(2.)*y);
        obs.mixed_pairs+=r*sum_cross;sum_cross+=r;
        sum_correction+=x*x*y*y;
        obs.mark.add(c,std::sqrt(2.)*x,std::sqrt(2.)*y,minimum);
    }
    obs.fourth_native=obs.left*obs.right+2*obs.cross_native*obs.cross_native-2*sum_correction;
    return obs;
}
void verify_replica_cut(){
    const std::array<double,3> a{.7,1.1,2.},b{2.,.3,.8};
    for(int minimum:{1,2}){
        Mark mark;
        for(int i=0;i<3;++i)mark.add(i?1:0,a[i],b[i],minimum);
        for(size_t k=0;k<rates.size();++k){
            std::array<double,3> h;
            auto tail=[&](double mass){
                double x=mass*rates[k];
                return 1.-(minimum==1 ? 1. : 1.+x)*std::exp(-x);
            };
            for(int i=0;i<3;++i)h[i]=tail(a[i])*tail(b[i]);
            double none=0.,one=0.,both=0.;
            for(int m=0;m<8;++m){
                double w=1.;
                for(int i=0;i<3;++i)w*=m&(1<<i)?h[i]:1-h[i];
                if(!m)none+=w;
                if(__builtin_popcount(m)==1)one+=w;
                if((m&1)&&(m&6))both+=w;
            }
            double probability=(1-mark.color_none[0][k])*(1-mark.color_none[1][k]);
            if(std::abs(mark.none[k]-none)+std::abs(mark.single[k]-one)+std::abs(probability-both)>1e-12||
               mark.joint_ceiling(k)+1e-12<probability)
                throw std::runtime_error("marked counts or partition upper bound mismatch");
            for(int i=0;i<3;++i)for(int j=0;j<3;++j){
                double gain=tail(a[i]+a[j])*tail(b[i]+b[j])-(h[i]+h[j]-h[i]*h[j]);
                if(gain< -1e-12 || gain>rates[k]*rates[k]*(a[i]*b[j]+a[j]*b[i])+1e-12)
                    throw std::runtime_error("mark gain outside opposite-pair bounds");
            }
        }
    }
    // On a single cross-cut edge the two-source four-cumulant is -2 tanh(beta)^2.
    double z=0.,plus=0.,minus=0.;
    for(int m=0;m<16;++m){
        int s=(m&1)!=0,t=(m&2)!=0,ss=(m&4)!=0,tt=(m&8)!=0;
        double w=std::exp(beta*((s==ss?1:-1)+(t==tt?1:-1)));z+=w;
        if(s==ss&&t==tt)(s==t?plus:minus)+=2*w*(-std::expm1(-4*beta));
    }
    if(std::abs(plus*minus/(z*z)-std::pow(std::tanh(beta),2))>1e-14)
        throw std::runtime_error("two-replica normalization failed");
}
}
int main(int argc,char** argv){
 @autoreleasepool{try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_replica_cut();return 0;}
    const bool twice=argc==10 && std::string(argv[9])=="--two-per-side";
    const bool ranks=argc==10 && std::string(argv[9])=="--ranks";
    if(argc!=9 && !twice && !ranks)throw std::runtime_error("side first_key second_key measure_key kept ordered|random unit target");
    const int l=std::stoi(argv[1]),kept=std::stoi(argv[5]);
    const uint64_t a=std::stoull(argv[2]),b=std::stoull(argv[3]),c=std::stoull(argv[4]);
    const bool ordered=std::string(argv[6])=="ordered";
    double unit=std::stod(argv[7]);std::filesystem::path target=argv[8];
    if(l<2||l%2||l>256||kept<1||!(unit>0)||!std::isfinite(unit)||a==b||a==c||b==c||
        (!ordered&&std::string(argv[6])!="random"))throw std::runtime_error("invalid arguments");
    auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
    metal_fk::GPU first(device,l,beta,a,true),second(device,l,beta,b,true);
    auto* s=static_cast<uint8_t*>(first.spin.contents);auto* t=static_cast<uint8_t*>(second.spin.contents);
    std::mt19937_64 start1(a),start2(b),aux(c);
    for(int i=0;i<l*l*l;++i){s[i]=ordered?1:start1()>>63;t[i]=ordered?1:start2()>>63;}
    auto partial=reserve_output(target);
    std::ofstream out(partial);out.exceptions(std::ios::failbit|std::ios::badbit);
    out<<"report,variance,lin_plus,lin_minus,lin_pairs,left,right,lr,m4";
    for(int lam:{1,2})for(const char* label:{"plus","minus","union","at_least_two"})
        out<<','<<label<<lam;
    if(ranks)out<<",largest,second,largest_plus,largest_minus";
    if(twice)out<<",lin_ceiling,ceiling1,ceiling2,ordinary_union1,ordinary_union2,ordinary_ceiling1,ordinary_ceiling2";
    out<<'\n'<<std::setprecision(16);out.flush();
    for(int step=0;step<1024;step+=8)@autoreleasepool{first.sweeps(8);second.sweeps(8);}
    for(int r=0;r<kept;++r)@autoreleasepool{
        first.sweeps(8);second.sweeps(8);
        auto m=observe(s,t,l,unit,aux,twice?2:1);
        out<<r<<','<<m.var<<','<<m.cross[0]<<','<<m.cross[1]<<','<<m.mixed_pairs
           <<','<<m.left<<','<<m.right<<','<<m.cross_native<<','<<m.fourth_native;
        for(size_t k=0;k<rates.size();++k)
            out<<','<<1-m.mark.color_none[0][k]<<','<<1-m.mark.color_none[1][k]
               <<','<<1-m.mark.none[k]<<','<<1-m.mark.none[k]-m.mark.single[k];
        if(ranks)out<<','<<m.max_r<<','<<m.second_r<<','<<m.color_max[0]<<','<<m.color_max[1];
        if(twice){
            const double sum_r=m.cross[0]+m.cross[1],large=std::max(sum_r*.5,m.max_r);
            out<<','<<large*(sum_r-large);
            for(int k:{0,1})out<<','<<m.mark.joint_ceiling(k);
            for(int k:{0,1})out<<','<<1-m.ordinary.none[k];
            for(int k:{0,1})out<<','<<m.ordinary.joint_ceiling(k);
        }
        out<<'\n';out.flush();
    }
    out.close();std::filesystem::create_hard_link(partial,target);std::filesystem::remove(partial);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

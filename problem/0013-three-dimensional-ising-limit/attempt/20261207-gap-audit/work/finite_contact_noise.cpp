// Conditional on both original spins and K. All vertical marks integrated.
#define PINNED_SHEET_ONLY
#include "pinned_sheet_response.cpp"
using ContactRow=std::array<double,9>;
using Poly=std::array<double,4>;
static void add_site(Poly& elementary,double odds){
    for(int i=3;i>=2;--i)elementary[i]+=odds*elementary[i-1];
    elementary[1]+=odds;
}
static ContactRow measure(PinnedSheet& probe,const Chain& a,const Chain& b) {
    int k;auto base=probe.choose_cluster(a,b,k);probe.prepare(a,b,k,false);
    probe.draw_horizontal();auto first=probe.partition();
    probe.draw_horizontal();auto second=probe.partition();
    std::unordered_map<int,Poly> left,right;
    std::unordered_map<Bits,Poly> common;
    for(size_t i=0;i<probe.contact.size();++i){
        int u=first.at_contact[i],v=second.at_contact[i];
        double odds=std::expm1(2*critical_beta*probe.boundary[probe.contact[i]]);
        add_site(left[u],odds);add_site(right[v],odds);
        add_site(common[(Bits(u)<<32)|Bits(v)],odds);
    }
    Poly energy{};
    auto coefficient=[](const PinnedSheet::Fragment& c){return c.mass*std::exp(-2*critical_beta*c.dose);};
    auto squares=[&](const auto& poly,const auto& part){
        for(auto& entry:poly){
            double q=coefficient(part.fragments.at(entry.first));
            for(int l=1;l<4;++l)energy[l]+=q*q*entry.second[l];
        }
    };
    squares(left,first);squares(right,second);
    for(auto& entry:common) {
        double x=coefficient(first.fragments.at(int(entry.first>>32)));
        double y=coefficient(second.fragments.at(int(entry.first&0xffffffffULL)));
        for(int l=1;l<4;++l)energy[l]-=2*x*y*entry.second[l];
    }
    energy[0]=std::pow(first.escaped-second.escaped,2);
    double full=energy[0]+first.mark_variance+second.mark_variance-2*probe.shared_mark_covariance(first,second);
    ContactRow result{base[0],base[1],base[2],base[0]*(first.pure+second.pure)/2};
    double gain=0;
    for(int l=0;l<4;++l) {
        assert(energy[l]>=-1e-12);
        gain+=std::max(0.,energy[l]);result[4+l]=base[0]*gain/2;
    }
    assert(full+1e-12>=gain);result[8]=base[0]*full/2;return result;
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||id<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0x345789ac12bULL+Bits(w)*34033+Bits(id)*125053};
    Chain a(g,g.edges,false,id%2,seeds()),b(g,g.edges,false,(id/2)%2,seeds());
    PinnedSheet draw(g,seeds());ContactRow sums{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(draw.physical);b.sweep(draw.physical);
        if(j>=0){auto row=measure(draw,a,b);for(size_t i=0;i<row.size();++i)sums[i]+=row[i];}
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<sweeps;
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}

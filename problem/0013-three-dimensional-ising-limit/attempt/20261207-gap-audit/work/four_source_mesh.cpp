// Endpoint sampling within original cluster masses. Each ordered pair keeps its full weight.
#define main original_native_main
#include "native_separated_cluster.cpp"
#undef main
#include <utility>

struct SourceLaw {
    std::vector<int> index, roots;
    std::vector<double> cumulative;
    std::vector<std::vector<std::pair<double,int>>> points;
    explicit SourceLaw(int n):index(n,-1){}
    void build(const Geometry& g,const std::vector<int>& labels,const std::vector<int>& marked,
               const std::vector<double>& mass){
        roots=marked;cumulative.clear();points.clear();points.resize(roots.size());
        double sum=0;
        for(size_t j=0;j<roots.size();j++){
            index[roots[j]]=j;sum+=mass[roots[j]]*mass[roots[j]];cumulative.push_back(sum);
        }
        for(auto s:g.sites){
            auto& row=points[index[labels[s.id]]];
            double before=row.empty()?0:row.back().first;
            row.emplace_back(before+s.weight/2,s.id);
        }
    }
    static double uniform(Random& rng){return std::ldexp(double(rng()),-64);}
    int cluster(Random& rng)const{
        auto it=std::lower_bound(cumulative.begin(),cumulative.end(),uniform(rng)*cumulative.back());
        return std::min(int(it-cumulative.begin()),int(roots.size())-1);
    }
    int endpoint(int k,Random& rng)const{
        const auto& row=points[k];
        auto it=std::lower_bound(row.begin(),row.end(),std::make_pair(uniform(rng)*row.back().first,-1));
        return (it==row.end()?row.back():*it).second;
    }
};
constexpr int distances=4;
struct FourSamples {
    SourceLaw blue,fk;
    Random rng;
    explicit FourSamples(int n,Bits seed):blue(n),fk(n),rng{seed}{}
    std::array<double,3*distances+2> measure(const PairProbe& p,const std::vector<int>& markedBlue,
      const std::vector<int>& markedFk,const std::unordered_map<Bits,Contact>& contacts,int draws){
        blue.build(p.g,p.blue_label,markedBlue,p.blue_mass);
        fk.build(p.g,p.fk_label,markedFk,p.fk_mass);
        int w=p.g.width;
        std::array<int,distances> cut{1,(w+63)/64,(w+31)/32,(w+15)/16};
        std::array<double,3*distances+2> out{};
        double mixed=blue.cumulative.back()*fk.cumulative.back()/draws;
        double blue2=blue.cumulative.back()*blue.cumulative.back()/draws;
        auto distance=[&](int u,int v){
            return std::max({std::abs((u%w)-(v%w)),std::abs((u/w)%w-(v/w)%w),
                        std::abs(u/(w*w)-v/(w*w))});
        };
        auto separations=[&](int u,int v,int a,int b){
            int inside=std::min(distance(u,v),distance(a,b));
            int cross=std::min({distance(u,a),distance(u,b),distance(v,a),distance(v,b)});
            return std::make_pair(inside,std::min(inside,cross));
        };
        for(int draw=0;draw<draws;draw++){
            int k=blue.cluster(rng), c=fk.cluster(rng), l=blue.cluster(rng);
            int u=blue.endpoint(k,rng),v=blue.endpoint(k,rng);
            int f1=fk.endpoint(c,rng),f2=fk.endpoint(c,rng);
            auto [inside,all]=separations(u,v,f1,f2);
            Bits key=(Bits(blue.roots[k])<<32)|Bits(fk.roots[c]);
            auto contact=contacts.find(key);
            double price=1.;
            if(contact!=contacts.end()){
                const auto& info=contact->second;
                price=info.overlap?0:std::exp(-2*beta*info.eligible);
            }
            int other1=blue.endpoint(l,rng),other2=blue.endpoint(l,rng);
            int allBlue=separations(u,v,other1,other2).second;
            out[0]+=price*mixed;
            out[1]+=(k!=l)*blue2;
            for(int j=0;j<distances;j++){
                if(inside>=cut[j])out[2+3*j]+=price*mixed;
                if(all>=cut[j])out[2+3*j+1]+=price*mixed;
                if(k!=l&&allBlue>=cut[j])out[2+3*j+2]+=blue2;
            }
        }
        return out;
    }
};

int main(int argc,char**argv){
    if(argc!=6)return 1;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),count=std::atoi(argv[4]),draws=std::atoi(argv[5]);
    if(w<8||w>128||w%8||id<0||burn<0||count<1||draws<1)return 2;
    Geometry g(w); Random seeds{0xc34db174597ULL+Bits(w)*52697+Bits(id)*157163};
    Chain a(g,g.edges,false,id%2,seeds()), b(g,g.edges,false,(id/2)%2,seeds());
    PairProbe probe(g,seeds());FourSamples four(g.volume,0xda664171ULL+Bits(id)*19777+Bits(w)*998569);
    std::array<double,5+3*distances> sums{};
    for(int step=-burn;step<count;step++){
        a.sweep(rate);b.sweep(rate);if(step<0)continue;
        auto row=probe.observe(a,b,[&](const auto& p,const auto& bs,const auto& fs,const auto& contacts){
            auto result=four.measure(p,bs,fs,contacts,draws);
            for(size_t j=0;j<result.size();j++)sums[3+j]+=result[j];
        });
        sums[0]+=row[0];sums[1]+=row[1];sums[2]+=row[4];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count<<' '<<draws;
    for(double s:sums)std::cout<<' '<<s;
    std::cout<<'\n';
}

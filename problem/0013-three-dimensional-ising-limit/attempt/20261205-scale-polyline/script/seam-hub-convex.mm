// Conditional sampling of the actual two-hub forest on a physical parent report.
#define main hub_convex_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {
// Fixed in the external side**2.5 units, chosen before the smoothed run.
constexpr std::array<double,3> smoothing{.175,.35,.525};
double smoothed_abs(double x,double tau) {
    return std::sqrt(2./std::acos(-1.))*tau*std::exp(-x*x/(2*tau*tau))
           + x*std::erf(x/(std::sqrt(2.)*tau));
}
double merge_credit(double t,double tau) {
    return -std::sqrt(2./std::acos(-1.))*tau*std::expm1(-t/(2*tau*tau));
}
double logsum(double a,double b) {
    const double hi=std::max(a,b);
    return hi+std::log1p(std::exp(-std::abs(a-b)));
}
double plus_probability(double odds) {
    if(odds>=0.)return 1./(1.+std::exp(-odds));
    const double small=std::exp(odds);return small/(1.+small);
}
struct Branch {
    double logz=0., hubs_mass=0.;
    std::vector<std::array<double,2>> chance;
};
struct Sampler {
    std::vector<int> parent,order,hubs;
    std::vector<Link> kept_edges;
    std::vector<Branch> branches;
    double branch_one=0.;
    Sampler(const Quotient& q) {
        const int n=int(q.m.size()),h=std::min(n,2);
        std::vector<int> indices(n),hub(n,-1);
        std::iota(indices.begin(),indices.end(),0);
        std::partial_sort(indices.begin(),indices.begin()+h,indices.end(),[&](int i,int j){
            return std::pair(q.m[i],i)>std::pair(q.m[j],j);
        });
        for(int i=0;i<h;++i){hub[indices[i]]=i;hubs.push_back(indices[i]);}
        std::vector<std::vector<Edge>> tree(n);
        std::vector<Link> incident;
        Set sets(n);
        for(auto e:q.edges) {
            if(hub[e.i]>=0 || hub[e.j]>=0){incident.push_back(e);kept_edges.push_back(e); }
            else if(sets.link(e.i,e.j)){
                kept_edges.push_back(e);
                tree[e.i].push_back({e.j,e.n});tree[e.j].push_back({e.i,e.n});
            }
        }
        parent.assign(n,-2);std::vector<int> weight(n);
        for(int i=0;i<n;++i)if(hub[i]<0 && parent[i]==-2) {
            const auto begin=order.size();parent[i]=-1;order.push_back(i);
            for(auto j=begin;j<order.size();++j)for(auto [other,n_bonds]:tree[order[j]])if(parent[other]==-2) {
                parent[other]=order[j];weight[other]=n_bonds;order.push_back(other);
            }
        }
        for(int bits=0;bits<(h==2?2:1);++bits) {
            auto sign=[&](int k){return k==h-1 || bits ? 1:-1;};
            Branch branch;branch.chance.resize(n);
            for(int k=0;k<h;++k)branch.hubs_mass+=q.m[indices[k]]*sign(k);
            std::vector<double> field(n);
            for(auto [i,j,count]:incident) {
                if(hub[i]<0)field[i]+=beta*count*sign(hub[j]);
                else if(hub[j]<0)field[j]+=beta*count*sign(hub[i]);
                else branch.logz+=beta*count*sign(hub[i])*sign(hub[j]);
            }
            std::vector<std::array<double,2>> logw(n);
            for(int i:order)logw[i]={-field[i],field[i]};
            for(auto it=order.rbegin();it!=order.rend();++it) {
                const int i=*it,p=parent[i];
                for(int s=0;s<2;++s) {
                    const double shift=p<0?0.:(2*s-1)*beta*weight[i];
                    const double lo=logw[i][0]-shift,hi=logw[i][1]+shift;
                    branch.chance[i][s]=plus_probability(hi-lo);
                    if(p>=0)logw[p][s]+=logsum(lo,hi);
                    else if(s==0)branch.logz+=logsum(lo,hi);
                }
            }
            branches.push_back(std::move(branch));
        }
        if(h==2)branch_one=plus_probability(branches[1].logz-branches[0].logz);
    }
    double draw(const Quotient& q,std::mt19937_64& gen,std::vector<uint8_t>& colors) const {
        auto uniform=[&](){return std::generate_canonical<double,53>(gen);};
        const int choice=uniform()<branch_one?1:0;
        const auto& branch=branches[choice];
        for(size_t i=0;i<hubs.size();++i)colors[hubs[i]]=i+1==hubs.size() || choice;
        double m=branch.hubs_mass;
        for(int i:order) {
            const int p=parent[i];colors[i]=uniform()<branch.chance[i][p<0?0:colors[p]];
            m+=(colors[i]?1.:-1.)*q.m[i];
        }
        return m;
    }

};
struct FKRead { double t, s4; };
template <class Colors>
FKRead sample_bonds(const Quotient& q,const Colors& colors,const std::vector<Link>& edges,
                    std::mt19937_64& gen,std::vector<int>* recolor) {
    Set set(q.m.size());
    for(auto [i,j,n]:edges)if(colors[i]==colors[j] &&
        std::generate_canonical<double,53>(gen)<-std::expm1(-2*beta*n))set.link(i,j);
    std::vector<double> weights(q.m.size());
    for(size_t i=0;i<q.m.size();++i)weights[set.find(int(i))]+=q.m[i];
    FKRead result{q.isolated2,q.isolated4};
    for(size_t i=0;i<q.m.size();++i)if(set.a[i]<0){
        const double m2=weights[i]*weights[i];result.t+=m2;result.s4+=m2*m2;
        if(recolor)(*recolor)[i]=(gen()>>63)?1:-1;
    }
    if(recolor)for(size_t i=0;i<q.m.size();++i)(*recolor)[i]=(*recolor)[set.find(int(i))];
    return result;
}
// With u=2ab, a merge has T'=T+u and S4'-S4=2u(a²+b²)+3u²/2.
// The mixed second difference of E|F+Gaussian| averages f'' over two
// uniform intervals. Jensen and the exponential tangent at T' leave
// at least exp(-T'/(2*tau²))*(S4'-S4)/(6*sqrt(2*pi)*tau³)
// after the merge_credit change. This bounds the change of cluster_credit.
double cluster_credit(FKRead value,double tau) {
    return value.s4 * std::exp(-value.t/(2*tau*tau)) /
           (6*std::sqrt(2*std::acos(-1.))*tau*tau*tau);
}
void verify_credit() {
    for(double tau : smoothing)for(double a : {.08,.31,.8})for(double b : {.06,.44})
    for(double c : {.04,.53,1.1}){
        double before=0.,after=0.;
        for(int mask=0;mask<8;++mask){
            auto sign=[&](int i){return mask&(1<<i)?1.:-1.;};
            before+=smoothed_abs(a*sign(0)+b*sign(1)+c*sign(2),tau)/8;
            after+=smoothed_abs((a+b)*sign(0)+c*sign(2),tau)/8;
        }
        FKRead from{a*a+b*b+c*c,std::pow(a,4)+std::pow(b,4)+std::pow(c,4)};
        FKRead to{(a+b)*(a+b)+c*c,std::pow(a+b,4)+std::pow(c,4)};
        const auto potential=[&](FKRead v){return merge_credit(v.t,tau)+cluster_credit(v,tau);};
        if(after-before+1e-13<potential(to)-potential(from))
            throw std::runtime_error("convex merge credit failed");
    }
}

void verify_sampler() {
    Quotient q;q.m={1.,.8,.7,.4,.2};q.isolated2=q.isolated4=0.;
    q.edges={{0,1,3},{0,2,2},{2,3,2},{1,3,1},{1,4,1},{3,4,1},{2,4,1}};
    Sampler s(q);const auto t=q.evaluate(2);double second=0.,absolute=0.;
    std::vector<uint8_t> colors(q.m.size());std::mt19937_64 rng(7538981);
    for(int i=0;i<120000;++i){const double x=s.draw(q,rng,colors);second+=x*x;absolute+=std::abs(x);}
    double z=0.,ab=0.;
    for(int bits=0;bits<32;++bits){
        auto spin=[&](int i){return 2*((bits>>i)&1)-1;};
        double e=0.,f=0.;for(int i=0;i<5;++i)f+=q.m[i]*spin(i);
        for(auto x:q.edges)if(!(x.i==2 && x.j==4))e+=beta*x.n*spin(x.i)*spin(x.j);
        z+=std::exp(e);ab+=std::exp(e)*std::abs(f);
    }
    if(std::abs(second/120000-t[0])>.04 || std::abs(absolute/120000-ab/z)>.015)
        throw std::runtime_error("two-hub conditional sampler verification");
}
}
int main(int argc,char** argv) {
 @autoreleasepool {try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_sampler();verify_credit();return 0;}
    if(argc!=7)throw std::runtime_error("side seed kept ordered|random draws csv");
    const int l=std::stoi(argv[1]),kept=std::stoi(argv[3]),draws=std::stoi(argv[5]);
    const auto seed=std::stoull(argv[2]);const bool ordered=std::string(argv[4])=="ordered";
    if((l!=64 && l!=128 && l!=256)||kept<1||draws<1)throw std::runtime_error("invalid protocol");
    const double unit=std::pow(double(l),2.5);
    auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
    std::filesystem::path dest=argv[6];auto partial=reserve_output(dest);
    std::ofstream out(partial);out.exceptions(std::ios::failbit|std::ios::badbit);
    out<<std::setprecision(16)<<"abs,squared,v2,isolated2,isolated_sample2,t16";
    for(size_t i=0;i<smoothing.size();++i)out<<",smooth"<<i<<",native_credit"<<i<<",edited_credit"<<i<<",fourth_credit"<<i;
    out<<'\n';
    metal_fk::GPU gpu(device,l,beta,seed,true);
    std::mt19937_64 init(seed^0xcafaa74813a647d9ULL),rng(seed^0x66b28471ULL);
    auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
    for(int i=0;i<l*l*l;++i)signs[i]=ordered?1u:uint8_t(init()>>63);
    Chain reader(l,seed^0x6039a580d64f0035ULL,1);
    std::mt19937_64 reveal(seed^0xadc6ab79d15625adULL),local(seed^0x27d96147ac3981bdULL);
    for(int j=0;j<1024;j+=8)@autoreleasepool{gpu.sweeps(8);}
    for(int j=0;j<kept;++j)@autoreleasepool{
        gpu.sweeps(8);
        int total=2*std::accumulate(signs,signs+l*l*l,0)-l*l*l;
        reader.observe_spins(signs,[&](const auto& parts,const auto& seam,double s2,double s4,const auto& outer){
            Quotient q(parts,seam,s2,s4,unit);auto spin=outer;
            for(size_t i=0;i<parts.size();++i)total-=parts[i].mass*outer[i];
            const double isolated=total/unit;
            int previous=0;for(int stage:{8,32,128,512})if(stage<=l*l/128){
                auto next=q.reveal(spin,stage-previous,reveal);
                q=std::move(next.first);spin=std::move(next.second);previous=stage;
            }
            const double v2=q.evaluate(2)[0];Sampler sampler(q);
            std::vector<uint8_t> colors(q.m.size());double ab=0.,squared=0.,t=0.;
            std::array<double,smoothing.size()> smooth{},credits{},edited_credits{},native4{},edited4{};
            std::mt19937_64 extra(seed^((uint64_t(j)+1)*0x9e3779b97f4a7c15ULL));
            const int credit_draws=std::min(4,draws);
            for(int k=0;k<draws;++k){
                const double m=sampler.draw(q,rng,colors);
                if(k<credit_draws){
                    const auto fk=sample_bonds(q,colors,sampler.kept_edges,extra,nullptr);
                    const double weight=fk.t;
                    for(size_t i=0;i<smoothing.size();++i)edited4[i]+=cluster_credit(fk,smoothing[i]);
                    for(size_t i=0;i<smoothing.size();++i)edited_credits[i]+=merge_credit(weight,smoothing[i]);
                }
                ab+=std::max(std::abs(m),std::abs(isolated));squared+=m*m+isolated*isolated;
                for(size_t i=0;i<smoothing.size();++i)
                    smooth[i]+=.5*(smoothed_abs(m+isolated,smoothing[i])+smoothed_abs(m-isolated,smoothing[i]));
            }
            for(int k=0;k<16;++k){
                const auto fk=sample_bonds(q,spin,q.edges,local,&spin);
                const double weight=fk.t;
                for(size_t i=0;i<smoothing.size();++i)native4[i]+=cluster_credit(fk,smoothing[i]);
                t+=weight;
                for(size_t i=0;i<smoothing.size();++i)credits[i]+=merge_credit(weight,smoothing[i]);
            }
            out<<ab/draws<<','<<squared/draws<<','<<v2<<','<<q.isolated2<<','<<isolated*isolated<<','<<t/16;
            for(size_t i=0;i<smoothing.size();++i)out<<','<<smooth[i]/draws<<','<<credits[i]/16<<','<<edited_credits[i]/credit_draws<<','<<(native4[i]/16-edited4[i]/credit_draws);
            out<<'\n';
        });
        out.flush();
    }
    out.close();std::filesystem::create_hard_link(partial,dest);std::filesystem::remove(partial);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

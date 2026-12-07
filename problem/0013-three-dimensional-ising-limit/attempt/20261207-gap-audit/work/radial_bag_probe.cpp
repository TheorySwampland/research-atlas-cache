// W id warmup measurements. Free W x W x 2W, four separated terminal subsets of the total smooth window.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#undef PLANTED_CURRENT_NO_MAIN
#include "current_block.hpp"
#include "radial_bag.hpp"

int integer_count(bool odd,double beta,std::mt19937_64& random) {
    // Conditional on odd or positive-even, sample the complete current multiplicity.
    int k=odd?1:2;long double term=odd?beta:(long double)beta*beta/2;
    long double norm=odd?std::sinh((long double)beta):(std::cosh((long double)beta)-1);
    long double complement=1-std::generate_canonical<long double,64>(random);
    while(true){
        long double tailterm=term*beta*beta/((k+1)*(k+2)),tail=tailterm;
        for(int j=k+4;tailterm>0;j+=2){
            tailterm*=beta*beta/(j*(j-1));long double before=tail;tail+=tailterm;
            if(tail==before)break;
        }
        if(complement*norm>tail)return k;
        k+=2;term*=beta*beta/(k*(k-1));
    }
}

int main(int argc,char** argv){
    bool profile=argc==6&&std::string(argv[5])=="width";
    if(argc!=5&&!profile)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w%8||w>64||id<0||burn<0||steps<1)return 2;
    const double beta=.221654626;
    std::mt19937_64 gen(0xea843cd331ULL+Bits(w)*155321+Bits(id)*994589);
    auto uniform=[&](){return std::generate_canonical<double,53>(gen);};
    vector<Sample> s;s.reserve(4);for(int i=0;i<4;++i)s.emplace_back(w,2*w-1,1,false,beta,gen(),(i+id)%2==0);
    int n=s[0].size;Pool pool(s[0]);BlockCore core(pool);RadialTree radial(pool,w);vector<int> radius(n);Components merged(n);
    auto wings=windows(w,2*w);vector<Site> f;array<vector<Site>,4> terminal;
    for(int h=0;h<2;++h)for(auto v:wings[h]){
        Site item{v.v,.5*v.weight};f.push_back(item);
        double x=(v.v%w+.5)/w-.5,z=(v.v/(w*w)+.5)/w-(h?1.25:.75);
        if(std::abs(x)>=1./32&&std::abs(z)<=1./16)terminal[2*h+(x>0)].push_back(item);
    }
    vector<int> domain;
    for(int z=w-w/8;z<w+w/8;++z)for(int y=w/2-w/8;y<w/2+w/8;++y)for(int x=w/2-w/8;x<w/2+w/8;++x){
        int u=(z*w+y)*w+x;domain.push_back(u);}
    array<int,4> assignment{0,1,2,3};vector<array<int,4>> perm;
    do perm.push_back(assignment);while(std::next_permutation(assignment.begin(),assignment.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));vector<double> varmass(n);
    vector<std::pair<int,int>> draws;vector<double> weights;vector<unsigned char> occupied;
    array<double,41>sums{};int nonzero=0;
    for(int k=-burn;k<steps;++k){
        for(auto& chain:s)chain.sweep();if(k<0)continue;
        double var=0;
        for(int i=0;i<4;++i){
            for(auto a:f){int r=s[i].fk.root(a.v);var+=a.weight*(2*varmass[r]+a.weight)/4;varmass[r]+=a.weight;}
            for(auto a:f)varmass[s[i].fk.root(a.v)]=0;
            for(int h=0;h<4;++h)for(auto a:terminal[h])mass[i][s[i].fk.root(a.v)][h]+=a.weight;
        }
        sums[0]+=var;draws.clear();weights.clear();double wt=0;
        for(int x:domain){array<int,4> r;for(int i=0;i<4;++i)r[i]=s[i].fk.root(x);
            for(int j=0;j<24;++j){double v=1;for(int i=0;i<4;++i)v*=mass[i][r[i]][perm[j][i]];
                if(v>0){draws.push_back({x,j});weights.push_back(v);wt+=v;}}}
        sums[1]+=wt;sums[2]+=wt*wt;
        if(wt>0){
            ++nonzero;double u=wt*uniform();size_t pick=weights.size()-1;
            for(size_t j=0;j<weights.size();++j)if((u-=weights[j])<=0){pick=j;break;}
            auto [x,jperm]=draws[pick];array<int,4> end{};merged.reset();
            std::fill(pool.cap.begin(),pool.cap.end(),0);
            for(int i=0;i<4;++i){int r=s[i].fk.root(x),h=perm[jperm][i];u=mass[i][r][h]*uniform();
                for(auto a:terminal[h])if(s[i].fk.root(a.v)==r){end[i]=a.v;if((u-=a.weight)<=0)break;}
                s[i].add_current(merged,x,end[i],&occupied);
                for(int e=0;e<int(occupied.size());++e)if(occupied[e])pool.cap[e]+=integer_count(s[i].odd[e],beta,gen);
            }
            core.scan(end);
            int native_diam=0;
            for(int b=0;b<core.count;++b)if(core.median[n+b]){
                array<int,3> lo{INT_MAX,INT_MAX,INT_MAX},hi{-1,-1,-1};
                for(int v:core.member[b]){
                    array<int,3> c{v%w,v/w%w,v/(w*w)};
                    for(int j=0;j<3;++j){lo[j]=std::min(lo[j],c[j]);hi[j]=std::max(hi[j],c[j]);}
                }
                for(int j=0;j<3;++j)native_diam=std::max(native_diam,hi[j]-lo[j]);
            }
            std::fill(pool.total_distance.begin(),pool.total_distance.end(),0);
            for(int t:end)pool.distances_from(t);
            int center=-1,best=INT_MAX;
            for(int v:domain)if(pool.total_distance[v]<best){center=v;best=pool.total_distance[v];}
            if(center<0||best>=INT_MAX/8)std::abort();
            pool.distances_from(center);
            for(int v:pool.fifo)radius[v]=radial.distance(v,center);
            const auto a=radial.run(pool.fifo,radius,center,end);
            const auto b=radial.run(pool.fifo,pool.distances,center,end);
            int i=3;
            auto add=[&](double v){sums[i++]+=wt*v;};
            bool giant=native_diam*2>=w;
            add(native_diam);add(giant);
            for(const auto* z:{&a,&b}){
                add(z->largest_bag);add(z->largest_gate);add(z->median_count);
                add(z->largest_bag<=4&&z->largest_gate<=2);
                add(z->largest_bag<=8&&z->largest_gate<=4);
                add(z->largest_bag<=12&&z->largest_gate<=6);
                add(z->required_scale<=4);add(z->required_scale<=8);
                add(radial.distance(x,z->anchor));
                add(radial.distance(x,z->anchor)<=2);
                add(giant&&z->largest_bag<=8&&z->largest_gate<=4);
                add(giant&&z->largest_bag<=w/4&&z->largest_gate<=w/8);
                add(giant&&z->largest_bag<native_diam);
            }
            auto small=[&](const RadialMeasurement& z,int size){return z.largest_bag<=size&&2*z.largest_gate<=size;};
            for(int size:{4,8,12})add(small(a,size)||small(b,size));
            add(giant&&(small(a,8)||small(b,8)));add(giant&&(small(a,w/4)||small(b,w/4)));
            add(giant&&std::min(a.largest_bag,b.largest_bag)<native_diam);
            add(std::min(a.required_scale,b.required_scale)<=4);add(std::min(a.required_scale,b.required_scale)<=8);
            add(radial.distance(x,center));add(std::min(a.largest_bag,b.largest_bag));
            if(i!=sums.size())std::abort();
        }
        for(int i=0;i<4;++i)for(int h=0;h<4;++h)for(auto a:terminal[h])mass[i][s[i].fk.root(a.v)][h]=0;
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nonzero;
    for(double z:sums)std::cout<<' '<<z;std::cout<<'\n';return 0;
}

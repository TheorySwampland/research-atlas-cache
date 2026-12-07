// W id warmup measurements. Free W x W x 2W, four separated terminal subsets of the total smooth window.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#undef PLANTED_CURRENT_NO_MAIN
#include "current_block.hpp"
#include "block_bag.hpp"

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
    int n=s[0].size;Pool pool(s[0]);BlockCore core(pool);BlockPosterior solver(core);BlockWidth width_profile(n);Components merged(n);
    auto wings=windows(w,2*w);vector<Site> f;array<vector<Site>,4> terminal;
    for(int h=0;h<2;++h)for(auto v:wings[h]){
        Site item{v.v,.5*v.weight};f.push_back(item);
        double x=(v.v%w+.5)/w-.5,z=(v.v/(w*w)+.5)/w-(h?1.25:.75);
        if(std::abs(x)>=1./32&&std::abs(z)<=1./16)terminal[2*h+(x>0)].push_back(item);
    }
    vector<int> domain;vector<char> in_domain(n,0);
    for(int z=w-w/8;z<w+w/8;++z)for(int y=w/2-w/8;y<w/2+w/8;++y)for(int x=w/2-w/8;x<w/2+w/8;++x){
        int u=(z*w+y)*w+x;domain.push_back(u);in_domain[u]=1;}
    array<int,4> assignment{0,1,2,3};vector<array<int,4>> perm;
    do perm.push_back(assignment);while(std::next_permutation(assignment.begin(),assignment.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));vector<double> varmass(n);
    vector<std::pair<int,int>> draws;vector<double> weights;vector<unsigned char> occupied;
    array<double,23>sums{};array<double,11> bag{};int nonzero=0,small_max_blocks=0;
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
            core.scan(end);bool med=core.physical_hull[x];sums[3]+=wt*med;
            int balanced=0;for(int v:core.balanced_sites)balanced+=in_domain[v];
            sums[4]+=wt*(balanced>0);sums[5]+=wt*std::min(200,balanced);
            double success=0,solved=0;
            if(balanced){success=double(core.median[x])/balanced;solved=1;}
            else if(core.unique_block>=0 && solver.solve(core.unique_block,end)){
                auto best=*std::max_element(solver.totals.begin(),solver.totals.end());if(best<=0)std::abort();
                int tie=0;bool yes=false;
                for(size_t j=0;j<solver.totals.size();++j)if(in_domain[solver.vertices[j]]&&solver.totals[j]==best){
                    ++tie;yes|=solver.vertices[j]==x;}
                if(tie){solved=1;success=double(yes)/tie;}
            }
            sums[6]+=wt*solved;sums[7]+=wt*success;
            // A separate comparison uses only original pooled paths and terminals.
            std::fill(pool.total_distance.begin(),pool.total_distance.end(),0);for(int t:end)pool.distances_from(t);
            int best=INT_MAX,tie=0,best_med=INT_MAX,med_tie=0,hull_size=0,feas_count=0;
            for(int v:domain){
                if(core.physical_hull[v])++hull_size;
                int d=pool.total_distance[v];if(d>=INT_MAX/8)continue;
                int incident=std::count(end.begin(),end.end(),v);for(int i=0;i<pool.deg[v];++i)incident+=pool.cap[pool.adj[v][i]];
                if(incident<4||!pool.feasible(v,end))continue;++feas_count;
                if(d<best){best=d;tie=0;}if(d==best)++tie;
                if(core.physical_hull[v]){if(d<best_med){best_med=d;med_tie=0;}if(d==best_med)++med_tie;}
            }
            int dx=pool.total_distance[x];if(!feas_count)std::abort();
            double geo=double(dx==best)/tie;
            double hull_geo=med_tie?double(med&&dx==best_med)/med_tie:geo;
            sums[8]+=wt*geo;sums[9]+=wt*hull_geo;
            sums[10]+=wt*(solved?success:hull_geo);sums[11]+=wt*hull_size;sums[12]+=wt*feas_count;
            sums[13]+=wt*(balanced>0?double(core.median[x])/balanced:0);
            sums[14]+=wt*(core.unique_block>=0);
            if(profile && core.unique_block>=0){
                auto [kernel,width]=width_profile.profile(core,core.unique_block,end);
                bag[0]+=wt;bag[1]+=wt*kernel;for(int j=2;j<=8;++j)bag[j]+=wt*(width<=j);
                bag[9]+=wt*core.member[core.unique_block].size();
                int b=core.unique_block;
                if(core.physical_hull[x]){
                    int degree=0;for(int e:core.block_edges[b]){auto [i,j]=pool.edges[e];degree+=i==x||j==x;}
                    bool gate=false;for(int a:end)gate|=core.gate(a,b)==x;
                    bag[10]+=wt*(degree==2&&!gate);
                }
            }
            int maximum=0,blocks_count=0,diameter=0;
            for(int j=0;j<core.count;++j)if(core.median[n+j]){
                maximum=std::max(maximum,int(core.member[j].size()));++blocks_count;
                std::array<int,3> lo{INT_MAX,INT_MAX,INT_MAX},hi{-1,-1,-1};
                for(int v:core.member[j]){std::array<int,3> point{v%w,(v/w)%w,v/(w*w)};
                    for(int k=0;k<3;++k){lo[k]=std::min(lo[k],point[k]);hi[k]=std::max(hi[k],point[k]);}}
                for(int k=0;k<3;++k)diameter=std::max(diameter,hi[k]-lo[k]);
            }
            sums[15]+=wt*maximum;sums[16]+=wt*(maximum<=4);
            sums[17]+=wt*(maximum<=4)*blocks_count;
            sums[18]+=wt*blocks_count;sums[19]+=wt*(maximum<=4&&core.physical_hull[x]);
            for(int j=0;j<3;++j)sums[20+j]+=wt*(diameter<=(2<<j));
            if(maximum<=4)small_max_blocks=std::max(small_max_blocks,blocks_count);
        }
        for(int i=0;i<4;++i)for(int h=0;h<4;++h)for(auto a:terminal[h])mass[i][s[i].fk.root(a.v)][h]=0;
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nonzero;
    if(profile){std::cout<<' '<<sums[1];for(double z:bag)std::cout<<' '<<z;}
    else{for(double z:sums)std::cout<<' '<<z;std::cout<<' '<<small_max_blocks;}
    std::cout<<'\n';return 0;
}

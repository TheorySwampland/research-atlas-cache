// W id warmup measurements. Free W x W x 2W, four separated terminal subsets of the total smooth window.
#define PLANTED_CURRENT_NO_MAIN
#include "planted_current_probe.cpp"
#undef PLANTED_CURRENT_NO_MAIN
#include "current_block.hpp"
#include "fourier_bag.hpp"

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
    int n=s[0].size;Pool pool(s[0]);BlockCore core(pool);BlockPosterior oldsolver(core);FourierBag fourier;vector<int> index(n,-1);Components merged(n);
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
    array<double,20>sums{};int nonzero=0,max_size=0,max_rank=0,max_work=0,checks=0;vector<char> inside(n);for(int v:domain)inside[v]=1;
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
            int b=core.unique_block;
            if(b>=0){
                sums[3]+=wt;
                const auto& vs=core.member[b];int count=vs.size();
                for(int i=0;i<count;++i)index[vs[i]]=i;
                std::array<int,3> gate;
                for(int i=0;i<3;++i)gate[i]=index[core.gate(end[i],b)];
                vector<FourierBag::EdgeData> block;int units=0;
                for(int e:core.block_edges[b]){
                    auto [a,z]=pool.edges[e];int m=pool.cap[e];
                    block.push_back({index[a],index[z],m});units+=m;
                }
                bool ok=fourier.solve(count,block,gate);
                sums[4]+=wt*(fourier.width<=3);
                sums[5]+=wt*(fourier.width<=4);
                if(ok){
                    sums[6]+=wt;sums[7]+=wt*(count>=100);sums[8]+=wt*(count>=300);
                    max_size=std::max(max_size,count);max_rank=std::max(max_rank,int(block.size())-count+1);
                    max_work=std::max(max_work,int(fourier.work));
                    bool old=oldsolver.solve(b,end);
                    if(old){
                        ++checks;
                        for(int u=0;u<count;++u){
                            mpz_class original=oldsolver.totals[u],result=fourier.score[u];
                            original<<=3*(count-1);result<<=units;
                            if(original!=result)std::abort();
                        }
                    }
                    sums[9]+=wt*!old;
                    mpz_class best=0,domain_best=0,domain_sum=0;
                    for(int i=0;i<count;++i){
                        best=std::max(best,fourier.score[i]);
                        if(inside[vs[i]]){domain_best=std::max(domain_best,fourier.score[i]);domain_sum+=fourier.score[i];}
                    }
                    if(best<=0)std::abort();
                    bool in_block=core.physical_hull[x];
                    sums[10]+=wt*in_block;
                    if(in_block&&domain_sum==0)std::abort();
                    bool certified=best==domain_best;
                    sums[11]+=wt*certified;
                    if(domain_sum>0){
                        int ties=0;bool correct=false;
                        for(int i=0;i<count;++i)if(inside[vs[i]]&&fourier.score[i]==domain_best){
                            ++ties;correct|=vs[i]==x;
                        }
                        if(!ties)std::abort();
                        sums[12]+=wt*double(correct)/ties;
                        mpq_class ratio(domain_best,domain_sum);ratio.canonicalize();
                        double score=in_block?ratio.get_d():0.;
                        sums[13]+=wt*score;sums[14]+=wt*score*certified;
                        sums[15]+=wt*score*!old;sums[16]+=wt*(count>=100)*score;
                    }
                    sums[17]+=wt*count;sums[18]+=wt*fourier.work;sums[19]+=wt*(int(block.size())-count+1);
                }
            }
        }
        for(int i=0;i<4;++i)for(int h=0;h<4;++h)for(auto a:terminal[h])mass[i][s[i].fk.root(a.v)][h]=0;
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nonzero;
    for(double z:sums)std::cout<<' '<<z;
    std::cout<<' '<<max_size<<' '<<max_rank<<' '<<max_work<<' '<<checks<<'\n';
}

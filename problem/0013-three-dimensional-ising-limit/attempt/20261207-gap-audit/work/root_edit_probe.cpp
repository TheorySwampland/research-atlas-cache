// Physical FK cluster edits. For a pre-drawn complete graph the exponential race has
// exactly the next-seed law obtained by renormalizing the surviving physical window.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"
#include <functional>
#include <queue>
#include <utility>

using std::array;
using std::vector;
using Candidate = std::pair<double,double>;

int main(int argc,char** argv) {
    if(argc!=7) return 1;
    int w=std::atoi(argv[1]),chain=std::atoi(argv[2]),burn=std::atoi(argv[3]);
    int batches=std::atoi(argv[4]),steps=std::atoi(argv[5]);
    double pilot=std::atof(argv[6]);
    if(w<8 || w%8 || chain<0 || burn<0 || batches<1 || steps<1 || pilot<=0) return 1;
    Geometry g(w);
    Chain sample(g,g.edges,false,chain%2,0xa3ae747122ebULL+Bits(w)*181147+Bits(chain)*813683);
    Random rng{0x79e20fe41bddULL+Bits(w)*23603+Bits(chain)*65963};
    Random repeats{0xea39c9cd0171ULL+Bits(w)*9199+Bits(chain)*32749};
    const Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626),64));
    const array<int,5> budgets{1,static_cast<int>(std::ceil(.5/std::sqrt(pilot))),
       static_cast<int>(std::ceil(1./std::sqrt(pilot))),static_cast<int>(std::ceil(2./std::sqrt(pilot))),
       static_cast<int>(std::ceil(4./std::sqrt(pilot)))};
    vector<double> mass(g.volume);vector<int> touched;
    for(int i=0;i<burn;++i)sample.sweep(p);
    for(int batch=0;batch<batches;++batch){
        array<array<double,3>,5> capture{}; double qsum=0,q2sum=0,fourthsum=0;
        for(int i=0;i<steps;++i){
            sample.sweep(p);
            for(auto site:g.sites){
                int r=sample.clusters.root(site.id);
                if(!mass[r])touched.push_back(r);
                mass[r]+=site.weight;
            }
            vector<Candidate> race; race.reserve(touched.size());
            double q=0, fourth=0; array<double,5> static_mean{};
            for(int r:touched){
                double m=mass[r],m2=m*m,m4=m2*m2; q+=m2;fourth+=m4;
                double uniform=std::ldexp(double(rng()>>11)+.5,-53);
                race.emplace_back(-std::log(uniform)/m,m4);
                for(size_t j=0;j<budgets.size();++j){
                    double hit=-std::expm1(budgets[j]*std::log1p(-std::min(1.,m/2)));
                    static_mean[j]+=m4*hit;
                }
                mass[r]=0;
            }
            size_t n=std::min(race.size(),static_cast<size_t>(budgets.back()));
            std::partial_sort(race.begin(),race.begin()+n,race.end());
            using Arrival=std::pair<double,size_t>;
            std::priority_queue<Arrival,vector<Arrival>,std::greater<Arrival>> arrivals;
            for(size_t j=0;j<n;++j) arrivals.emplace(race[j].first,j);
            vector<unsigned char> seen(n);
            vector<double> replacement(budgets.back()+1);
            for(int j=1;j<=budgets.back();++j){
                auto [time,index]=arrivals.top();arrivals.pop();
                replacement[j]=replacement[j-1]+(seen[index]?0:race[index].second);
                seen[index]=1;
                const double uniform=std::ldexp(double(repeats()>>11)+.5,-53);
                const double m=std::sqrt(std::sqrt(race[index].second));
                arrivals.emplace(time-std::log(uniform)/m,index);
            }
            for(size_t j=0;j<budgets.size();++j){
                double sum=0;
                for(size_t k=0;k<std::min(n,static_cast<size_t>(budgets[j]));++k)sum+=race[k].second;
                // The first k Poisson arrivals can only involve the first k distinct clocks.
                // Replace the noisy with-replacement value by its exact graph conditional mean.
                capture[j][0]+=sum-replacement[budgets[j]]+static_mean[j];
                capture[j][1]+=static_mean[j];
                capture[j][2]+=std::min(touched.size(),static_cast<size_t>(budgets[j]));
            }
            qsum+=q;q2sum+=q*q;fourthsum+=fourth;touched.clear();
        }
        for(size_t j=0;j<budgets.size();++j){
            std::cout<<w<<'\t'<<chain<<'\t'<<burn<<'\t'<<batch<<'\t'<<steps<<'\t'<<j<<'\t'<<budgets[j]
                     <<'\t'<<std::setprecision(15)<<qsum<<'\t'<<q2sum<<'\t'<<fourthsum;
            for(double v:capture[j])std::cout<<'\t'<<v;
            std::cout<<'\n';
        }
    }
}

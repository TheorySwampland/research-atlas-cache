// Fit a one-red-root kernel on its own independent chain. Evaluate the blue charge on fresh replicas.
#define SHIFTED_ROOT_NO_MAIN
#include "shifted_root_probe.cpp"

struct Group {
    int w;
    vector<int> mod;
    explicit Group(int side):w(side),mod(2*side) {
        for(int i=0;i<2*w;++i) mod[i]=i%w;
    }
    int delta(Coord a, Coord b) const {
        return (mod[w+a[2]-b[2]]*w+mod[w+a[1]-b[1]])*w+mod[w+a[0]-b[0]];
    }
};
vector<double> fit_kernel(Sample& red, const vector<Site>& window, const Group& group,
                          int draws, std::mt19937_64& rng) {
    vector<double> kernel(red.size);
    double weight=0;
    for(int i=0;i<draws;++i) {
        red.sweep();
        auto root=measured_root(red,window,rng);
        double m=root.site.size(), v=root.weight/(m*m);
        for(auto x:root.site) for(auto y:root.site) kernel[group.delta(x,y)]+=v;
        weight+=root.weight;
    }
    for(double& x:kernel) x/=weight;
    return kernel;
}
vector<double> blue_charge(const vector<Coord>& sites, const vector<double>& kernel,
                           const Group& g) {
    int n=sites.size();
    vector<double> matrix(n*n), charge(n,1./n), potential(n);
    for(int i=0;i<n;++i)for(int j=0;j<n;++j){
        matrix[i*n+j]=kernel[g.delta(sites[i],sites[j])];
        potential[i]+=matrix[i*n+j]/n;
    }
    for(int step=0;step<32;++step) {
        double energy=std::inner_product(charge.begin(),charge.end(),potential.begin(),0.);
        int j=std::min_element(potential.begin(),potential.end())-potential.begin();
        double gap=energy-potential[j], curvature=kernel[0]-2*potential[j]+energy;
        if(gap<=1e-12 || curvature<=0)break;
        double rate=std::min(1.,gap/curvature);
        for(int i=0;i<n;++i){
            charge[i]*=1-rate;
            potential[i]=(1-rate)*potential[i]+rate*matrix[i*n+j];
        }
        charge[j]+=rate;
    }
    return charge;
}
std::array<double,3> validate(const Root& red, const Root& blue,const vector<double>& charge,
                               const Group& g) {
    int v=g.w*g.w*g.w;
    vector<double> flat(v),learned(v);
    for(auto x:red.site) for(size_t i=0;i<charge.size();++i){
        int t=g.delta(x,blue.site[i]);
        flat[t]+=1.; learned[t]+=charge[i];
    }
    double flat_sq=0,learned_sq=0,hits=0;
    for(int i=0;i<v;++i) {
        flat_sq+=flat[i]*flat[i]; learned_sq+=learned[i]*learned[i];
        hits+=flat[i]>0;
    }
    double a=red.site.size(), b=blue.site.size();
    std::array<double,3> val{hits/v,(a*b)*(a*b)/(v*flat_sq),a*a/(v*learned_sq)};
    if(val[0]+1e-10<std::max(val[1],val[2]))std::abort();
    return val;
}
int main(int argc,char** argv){
    if(argc!=6)return 1;
    int w=std::stoi(argv[1]), id=std::stoi(argv[2]), warm=std::stoi(argv[3]);
    int train_draws=std::stoi(argv[4]), test_draws=std::stoi(argv[5]);
    if(w<8||w>48||w%4||id<0||warm<0||train_draws<1||test_draws<1)return 2;
    std::mt19937_64 seeds(0x74c9f8e1ULL+Bits(id)*62129+Bits(w)*209759);
    std::mt19937_64 train_rng(seeds()),test_rng(seeds());
    Sample train(w,w-1,1,false,.221654626,seeds(),id%2==0);
    Sample red(w,w-1,1,false,.221654626,seeds(),id%2!=0);
    Sample blue(w,w-1,1,false,.221654626,seeds(),id%2==0);
    make_periodic(train); make_periodic(red); make_periodic(blue);
    for(int i=0;i<warm;++i){train.sweep(); red.sweep(); blue.sweep();}
    auto small=template_window(w,w/2), big=template_window(w,w);
    Group group(w);
    auto kernel=fit_kernel(train,small,group,train_draws,train_rng);
    if(std::abs(std::accumulate(kernel.begin(),kernel.end(),0.)-1.)>1e-8)std::abort();
    std::array<double,4> sum{};
    for(int i=0;i<test_draws;++i){
        red.sweep(); blue.sweep();
        auto a=measured_root(red,small,test_rng), b=measured_root(blue,big,test_rng);
        if(b.site.size()>160){
            std::shuffle(b.site.begin(),b.site.end(),test_rng); b.site.resize(160);
        }
        auto charge=blue_charge(b.site,kernel,group);
        auto result=validate(a,b,charge,group);
        double mass=a.weight*b.weight;
        sum[0]+=mass;
        for(int j=0;j<3;++j)sum[j+1]+=mass*result[j];
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<warm<<' '<<train_draws<<' '<<test_draws;
    for(double x:sum)std::cout<<' '<<x;
    std::cout<<'\n';
}

// Paired magnetic currents, total odd components, and the parity-only four-point estimator.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

int main(int argc,char**argv){
    if(argc!=5)return 1;
    const int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    const double beta=.221654626;
    Sample red(w,w-1,1,false,beta,rng(),id%2==0),blue(w,w-1,1,false,beta,rng(),id%2!=0);
    const int n=red.size;
    vector<Site> f;double totalf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){
        double mass=h[x]*h[y]*h[z];if(mass){f.push_back({(z*w+y)*w+x,mass});totalf+=mass;}
    }
    for(auto& s:f)s.weight/=totalf;
    Components cr(n),cb(n),whole(n),odd(n),either(n);
    vector<unsigned char> sr,sb;
    std::array<std::array<double,9>,2> tallies{};
    auto dist=[w](int a,int c){
        return std::max({std::abs(a%w-c%w),std::abs(a/w%w-c/w%w),std::abs(a/(w*w)-c/(w*w))});
    };
    for(int sweep=-burn;sweep<steps;++sweep){
        red.sweep();blue.sweep();if(sweep<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);double weight=x.mass*y.mass;
        cr.reset();cb.reset();whole.reset();odd.reset();either.reset();
        red.add_current(cr,x.a,x.b,&sr);blue.add_current(cb,y.a,y.b,&sb);
        for(size_t e=0;e<sr.size();++e){auto [a,b]=red.edges[e];
            if(sr[e]||sb[e])whole.join(a,b);
            if(red.odd[e]||blue.odd[e])either.join(a,b);
            if(red.odd[e]!=blue.odd[e])odd.join(a,b);
        }
        bool physical=whole.root(x.a)==whole.root(y.a),retained=either.root(x.a)==either.root(y.a);
        int xr=odd.root(x.a),xc=odd.root(x.b),yr=odd.root(y.a),yc=odd.root(y.b);
        bool together=xr==xc&&xr==yr&&xr==yc;
        bool across=xr!=xc;
        if(!together&&!(across?(xr==yr&&xc==yc)||(xr==yc&&xc==yr):yr==yc&&xr!=yr))return 4;
        if((together||across)&&!retained)return 5;
        int sites[]={x.a,x.b,y.a,y.b};
        bool separated=true;
        for(int i=0;i<4;++i)for(int j=0;j<i;++j)separated&=8*dist(sites[i],sites[j])>=w;
        for(int sub=0;sub<=(separated?1:0);++sub){
            auto& a=tallies[sub];
            a[0]+=weight;a[1]+=weight*weight;a[2]+=weight*physical;a[3]+=weight*retained;
            a[4]+=weight*together;a[5]+=weight*across;
            a[6]+=weight*(!together&&!across&&physical);
            a[7]+=weight*(!together&&!across&&retained);
            a[8]+=weight*(together+1.5*across-physical);
        }
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps;
    for(const auto& table:tallies)for(double a:table)std::cout<<' '<<a;
    std::cout<<'\n';
}

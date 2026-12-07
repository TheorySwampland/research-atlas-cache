// Two independent physical FK replicas on a free W^3 cube.
#include <array>
#include <numeric>
#include <string>
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"

struct EndpointPair {int a,b;double mass,fourth;};
double uniform(std::mt19937_64& rng){return std::generate_canonical<double,53>(rng);}
EndpointPair magnetic_pair(Sample& layer,const vector<Site>& window,std::mt19937_64& rng){
    vector<double> mass(layer.size);vector<int> roots(window.size());
    for(size_t k=0;k<window.size();++k){auto v=window[k];int r=layer.fk.root(v.v);roots[k]=r;mass[r]+=v.weight;}
    double total=0,s4=0;
    for(double m:mass){double b=m*m;total+=b;s4+=b*b;}
    // The first site has conditional weight f_a times the mass of its FK cluster.
    double u=total*uniform(rng);int r=-1,a=-1;
    for(size_t k=0;k<window.size();++k){a=window[k].v;r=roots[k];u-=window[k].weight*mass[r];if(u<=0)break;}
    u=mass[r]*uniform(rng);int b=-1;
    for(size_t k=0;k<window.size();++k)if(roots[k]==r){b=window[k].v;u-=window[k].weight;if(u<=0)break;}
    return {a,b,total,3*total*total-2*s4};
}
int site_distance(int w,int a,int b,bool supremum){int dx=abs(a%w-b%w),dy=abs(a/w%w-b/w%w),dz=abs(a/(w*w)-b/(w*w));return supremum?std::max({dx,dy,dz}):dx+dy+dz;}
int minimum_distance(int w,Components& red,Components& blue,int a,int b,vector<int>& dist,vector<int>& blue_sites){
    int n=dist.size(),area=w*w,ra=red.root(a),rb=blue.root(b);blue_sites.clear();
    for(int v=0;v<n;++v){
        bool r=red.root(v)==ra;dist[v]=r?0:4*w;
        if(blue.root(v)==rb){blue_sites.push_back(v);}
    }
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){
        int v=(z*w+y)*w+x, d=dist[v];
        if(x)d=std::min(d,dist[v-1]+1);if(y)d=std::min(d,dist[v-w]+1);if(z)d=std::min(d,dist[v-area]+1);dist[v]=d;
    }
    for(int z=w-1;z>=0;--z)for(int y=w-1;y>=0;--y)for(int x=w-1;x>=0;--x){
        int v=(z*w+y)*w+x,d=dist[v];
        if(x+1<w)d=std::min(d,dist[v+1]+1);if(y+1<w)d=std::min(d,dist[v+w]+1);if(z+1<w)d=std::min(d,dist[v+area]+1);dist[v]=d;
    }
    int best=4*w;for(int v:blue_sites)best=std::min(best,dist[v]);return best;
}
std::array<bool,4> greedy_events(int w,const vector<int>& red_sites,const vector<int>& to_blue){
    std::array<bool,4> flags{};
    for(int j=0;j<2;++j){
        int radius=j?4:2;
        vector<int> picked;
        for(int x:red_sites){
            if(to_blue[x]>radius)continue;
            bool separated=true;
            for(int z:picked)if(4*site_distance(w,x,z,false)<w){separated=false;break;}
            if(separated)picked.push_back(x);
            if(picked.size()==4)break;
        }
        flags[2*j]=picked.size()>=2;flags[2*j+1]=picked.size()>=4;
    }
    return flags;
}
struct Measure {
    double weight=0,square=0,connected=0,repeat=0,dist=0,miss_dist=0;
    std::array<double,5> near{},far_connected{};
    std::array<double,4> packing{},packing_miss{},packing_disjoint{};
    void add(double h,int d,bool c,bool rep,const std::array<bool,4>& flags){
        static constexpr int radius[]={0,1,2,4,8};
        weight+=h;square+=h*h;connected+=h*c;repeat+=h*rep;dist+=h*d;miss_dist+=h*d*(!c);
        for(int j=0;j<4;++j)if(flags[j]){
            packing[j]+=h;packing_miss[j]+=h*(!c);packing_disjoint[j]+=h*(d>0);
        }
        for(int j=0;j<5;++j){near[j]+=h*(d<=radius[j]);far_connected[j]+=h*(c&&d>radius[j]);}
    }
    void print_pack()const {for(const auto& values:{packing,packing_miss,packing_disjoint})
        for(double z:values)std::cout<<' '<<z;}
    void print()const{for(double z:{weight,square,connected,repeat,dist,miss_dist})std::cout<<' '<<z;
        for(double z:near)std::cout<<' '<<z;for(double z:far_connected)std::cout<<' '<<z;}
};
bool check_distance(){
    int w=8,n=w*w*w;
    std::mt19937_64 rng(0x983f27);
    for(int trial=0;trial<50;++trial){
        Components red(n),blue(n);
        vector<int> red_input{0},blue_input{n-1},dist(n),sites;
        for(int j=0;j<15;++j){
            int x=rng()%n,y=rng()%n;
            red.join(0,x);blue.join(n-1,y);
            red_input.push_back(x);blue_input.push_back(y);
        }
        int got=minimum_distance(w,blue,red,n-1,0,dist,sites);
        int want=4*w;
        for(int x=0;x<n;++x){
            int value=4*w;
            for(int y:blue_input)value=std::min(value,site_distance(w,x,y,false));
            if(value!=dist[x])return false;
            if(red.root(x)==red.root(0))want=std::min(want,value);
        }
        if(want!=got||!std::is_sorted(sites.begin(),sites.end()))return false;
        auto flags=greedy_events(w,sites,dist);
        for(int j=0;j<2;++j){
            vector<int> eligible,picked;
            for(int x:red_input){
                int gap=4*w;
                for(int y:blue_input)gap=std::min(gap,site_distance(w,x,y,false));
                if(gap<=(j?4:2))eligible.push_back(x);
            }
            std::sort(eligible.begin(),eligible.end());
            for(int x:eligible)if(std::all_of(picked.begin(),picked.end(),[&](int y){
                return site_distance(w,x,y,false)>=w/4;
            }))picked.push_back(x);
            if(flags[2*j]!=(picked.size()>=2)||flags[2*j+1]!=(picked.size()>=4))return false;
        }
    }
    std::cout<<"50 full distance transforms and 200 ordered greedy indicators verified"<<'\n';
    return true;
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="check")return check_distance()?0:1;
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    Sample red(w,w-1,1,false,.221654626,rng(),id%2==0),blue(w,w-1,1,false,.221654626,rng(),id%2!=0);
    int n=red.size;if(n!=w*w*w)std::abort();
    vector<Site> f;double sf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){double mass=h[x]*h[y]*h[z];if(mass){f.push_back({(z*w+y)*w+x,mass});sf+=mass;}}
    for(auto& v:f)v.weight/=sf;
    Components r(n),b(n),both(n);vector<unsigned char> ro,bo;vector<int> d(n),bs;std::array<Measure,3> m{};
    double g=0,four=0;
    for(int k=-burn;k<steps;++k){
        red.sweep();blue.sweep();if(k<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);
        r.reset();b.reset();both.reset();red.add_current(r,x.a,x.b,&ro);blue.add_current(b,y.a,y.b,&bo);
        for(size_t i=0;i<ro.size();++i)if(ro[i]||bo[i])both.join(red.edges[i].first,red.edges[i].second);
        if(r.root(x.a)!=r.root(x.b)||b.root(y.a)!=b.root(y.b))std::abort();
        bool c=both.root(x.a)==both.root(y.a);
        int gap=minimum_distance(w,b,r,y.a,x.a,d,bs);
        auto flags=greedy_events(w,bs,d);
        if(!gap&&!c)std::abort();
        std::array<int,4> ends{x.a,x.b,y.a,y.b};int sep=3*w;
        for(int i=0;i<4;++i)for(int j=0;j<i;++j)sep=std::min(sep,site_distance(w,ends[i],ends[j],true));
        double weight=x.mass*y.mass;g+=(x.mass+y.mass)/2;four+=(x.fourth+y.fourth)/2;
        m[0].add(weight,gap,c,sep==0,flags);
        if(8*sep>=w)m[1].add(weight,gap,c,false,flags);
        if(4*sep>=w)m[2].add(weight,gap,c,false,flags);
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<g<<' '<<four;
    for(const auto& v:m)v.print();for(const auto& v:m)v.print_pack();std::cout<<'\n';
}

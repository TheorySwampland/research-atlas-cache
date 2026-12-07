// Native second moments of direct-root overlap, using identical original unplanted draws.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

struct RootMoment {
    std::array<double,3> first{},second{};
    void add(double h,int count,int size_a,int size_b){
        const double denominator=(1.+size_a)*(1.+size_b);
        double value=count,step=1./std::sqrt(std::sqrt(denominator));
        for(int i=0;i<3;++i){
            first[i]+=h*value;second[i]+=h*value*value;value*=step;
        }
    }
    void print() const{
        for(double x:first)std::cout<<' '<<x;
        for(double x:second)std::cout<<' '<<x;
    }
};
struct Thermal {
    int count=0;double crossed=0;
};
Thermal measure_thermal(Sample& layer,const vector<Site>& f){
    vector<double> mass(layer.size);
    for(auto site:f)mass[layer.fk.root(site.v)]+=site.weight;
    Thermal value;
    for(auto [u,v]:layer.edges){
        int a=layer.fk.root(u),b=layer.fk.root(v);
        if(a==b)++value.count;
        else value.crossed+=2*mass[a]*mass[b];
    }
    return value;
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    Sample red(w,w-1,1,false,.221654626,rng(),id%2==0),blue(w,w-1,1,false,.221654626,rng(),id%2!=0);
    int n=red.size;vector<Site> f;double sf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){
        double mass=h[x]*h[y]*h[z];if(mass){f.push_back({(z*w+y)*w+x,mass});sf+=mass;}
    }
    for(auto& v:f)v.weight/=sf;
    Components r(n),b(n);vector<unsigned char> ro,bo;
    double total=0,square=0,direct=0,source_bonds=0,source_sites=0,g=0,derivative=0,cell_hit=0;
    RootMoment point,cell,pitch;
    // The interleaved deterministic site grid has pitch ceil(sqrt(W)).
    int stride=std::ceil(std::sqrt(w)),blocks=(w+1)/2,coarse=blocks*blocks*blocks;
    vector<unsigned char> counts(coarse),red_root(n),blue_root(n);
    std::array<double,6> strata_one{},strata_two{},strata_hit{};
    std::array<double,4> grid_raw{};
    for(int k=-burn;k<steps;++k){
        red.sweep();blue.sweep();if(k<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);
        r.reset();b.reset();red.add_current(r,x.a,x.b,&ro);blue.add_current(b,y.a,y.b,&bo);
        int rr=r.root(x.a),bb=b.root(y.a),nr=0,nb=0,hit=0,grid=0;
        std::fill(counts.begin(),counts.end(),0);
        for(int i=0;i<n;++i){
            bool a=r.root(i)==rr,blue_here=b.root(i)==bb;
            red_root[i]=a;blue_root[i]=blue_here;nr+=a;nb+=blue_here;
            if(!a&&!blue_here)continue;
            int xx=i%w,yy=i/w%w,zz=i/(w*w);
            counts[(zz/2*blocks+yy/2)*blocks+xx/2]|=(a?1:0)|(blue_here?2:0);
            if(a&&blue_here){
                ++hit;
                if(xx%stride==stride/2&&yy%stride==stride/2&&zz%stride==stride/2)++grid;
            }
        }
        int coarse_hit=std::count(counts.begin(),counts.end(),3);
        int red_bonds=0,blue_bonds=0;
        for(size_t e=0;e<red.edges.size();++e){
            int u=red.edges[e].first;
            red_bonds+=ro[e]&&red_root[u];blue_bonds+=bo[e]&&blue_root[u];
        }
        double H=x.mass*y.mass;total+=H;square+=H*H;direct+=H*(hit>0);cell_hit+=H*(coarse_hit>0);
        source_bonds+=(x.mass*red_bonds+y.mass*blue_bonds)/2;
        source_sites+=(x.mass*nr+y.mass*nb)/2;
        g+=(x.mass+y.mass)/2;
        auto t1=measure_thermal(red,f),t2=measure_thermal(blue,f);
        derivative+=(t1.crossed+t2.crossed+(x.mass-y.mass)*(t1.count-t2.count))/2;
        point.add(H,hit,nr,nb);cell.add(H,coarse_hit,nr,nb);pitch.add(H,grid,nr,nb);
        grid_raw[0]+=H*(grid>0);grid_raw[1]+=H*(grid>=2);grid_raw[2]+=H*(grid>=4);
        grid_raw[3]+=H*(grid>=8);
        auto bin=[&](int size){return size<w?0:(size<w*w?1:2);};
        int i=bin(nr),j=bin(nb);if(i>j)std::swap(i,j);
        int label=i*3-i*(i-1)/2+(j-i);
        strata_one[label]+=H*hit;strata_two[label]+=H*double(hit)*hit;strata_hit[label]+=H*(hit>0);
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps;
    for(double v:{total,square,direct,cell_hit,g,source_sites,source_bonds,derivative})std::cout<<' '<<v;
    point.print();cell.print();pitch.print();
    for(const auto& arr:{strata_one,strata_two,strata_hit})for(double v:arr)std::cout<<' '<<v;
    for(double v:grid_raw)std::cout<<' '<<v;
    std::cout<<'\n';
}

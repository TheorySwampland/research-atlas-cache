// Retain every odd current edge. A separate seed thins only positive even edges.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

struct Cells {
    int side,extent;
    vector<Bits> red,blue;
    std::array<std::array<Bits,10>,64> ball{};
    Cells(int w,int s):side(s),extent((w+s-1)/s),red(extent*extent*extent),blue(red.size()){
        for(int x=0;x<s*s*s;++x)for(int y=0;y<s*s*s;++y){
            int d=site_distance(s,x,y,false);
            for(int r=d;r<=3*(s-1);++r)ball[x][r]|=Bits(1)<<y;
        }
    }
    void clear(){std::fill(red.begin(),red.end(),0);std::fill(blue.begin(),blue.end(),0);}
    void add(int x,int y,int z,bool a,bool b){
        int cube=(z/side*extent+y/side)*extent+x/side;
        Bits bit=Bits(1)<<((z%side*side+y%side)*side+x%side);
        if(a)red[cube]|=bit;if(b)blue[cube]|=bit;
    }
    std::array<double,4> price(double tau) const{
        double fail_union=1,fail_direct=1;int count=0;
        for(size_t j=0;j<red.size();++j)if(red[j]&&blue[j]){
            ++count;int l=3*(side-1);
            for(Bits rest=red[j];rest;rest&=rest-1){
                int s=__builtin_ctzll(rest);
                while(l>0&&(ball[s][l-1]&blue[j]))--l;
            }
            if(!l){fail_union=fail_direct=0;continue;}
            double cup=std::pow(2*tau-tau*tau,l);
            double direct=(1+l*(1-tau))*std::pow(tau,l);
            fail_union*=1-cup;fail_direct*=1-direct;
        }
        return {double(count),double(count>0),1-fail_union,1-fail_direct};
    }
};
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    std::mt19937_64 aux(0x3a941ca7ULL+Bits(w)*77453+Bits(id)*150833);
    const double beta=.221654626,rho=1.-1./std::cosh(beta);
    Sample red(w,w-1,1,false,beta,rng(),id%2==0),blue(w,w-1,1,false,beta,rng(),id%2!=0);
    int n=red.size;vector<Site> f;double sf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){
        double mass=h[x]*h[y]*h[z];if(mass){f.push_back({(z*w+y)*w+x,mass});sf+=mass;}}
    for(auto& v:f)v.weight/=sf;
    Components red_sample(n),blue_sample(n),r(n),b(n),both(n);vector<unsigned char> ro,bo,rlevel,bLevel;
    Cells two(w,2),four(w,4);
    std::array<std::array<double,12>,3> sum{};
    double total=0,hsq=0,g=0;
    for(int k=-burn;k<steps;++k){
        red.sweep();blue.sweep();if(k<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);
        red_sample.reset();blue_sample.reset();
        red.add_current(red_sample,x.a,x.b,&ro);blue.add_current(blue_sample,y.a,y.b,&bo);
        rlevel.resize(ro.size());bLevel.resize(bo.size());
        for(size_t e=0;e<ro.size();++e){
            rlevel[e]=!ro[e]?3:(red.odd[e]?0:((aux()>>63)?1:2));
            bLevel[e]=!bo[e]?3:(blue.odd[e]?0:((aux()>>63)?1:2));
        }
        double H=x.mass*y.mass;total+=H;hsq+=H*H;g+=(x.mass+y.mass)/2;
        for(int j=0;j<3;++j){
            r.reset();b.reset();both.reset();
            for(size_t e=0;e<ro.size();++e){
                auto [v,u]=red.edges[e];bool aa=rlevel[e]<=j,bb=bLevel[e]<=j;
                if(aa)r.join(v,u);if(bb)b.join(v,u);if(aa||bb)both.join(v,u);
            }
            if(r.root(x.a)!=r.root(x.b)||b.root(y.a)!=b.root(y.b))std::abort();
            int rr=r.root(x.a),bb=b.root(y.a),shared=0;
            two.clear();four.clear();
            for(int u=0;u<n;++u){
                bool a=r.root(u)==rr,bl=b.root(u)==bb;if(!a&&!bl)continue;
                int xx=u%w,yy=u/w%w,zz=u/(w*w);two.add(xx,yy,zz,a,bl);four.add(xx,yy,zz,a,bl);
                shared+=a&&bl;
            }
            double lambda=.5*j,tau=(1-lambda)*rho/(1-lambda*rho);
            auto p=two.price(tau),q=four.price(tau);
            sum[j][0]+=H*(shared>0);sum[j][1]+=H*(both.root(x.a)==both.root(y.a));
            for(int i=0;i<4;++i){sum[j][2+i]+=H*p[i];sum[j][6+i]+=H*q[i];}
            // Choose the more favorable disjoint family using the retained report alone.
            sum[j][10]+=H*std::max(p[2],q[2]);sum[j][11]+=H*std::max(p[3],q[3]);
        }
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<total<<' '<<hsq<<' '<<g;
    for(const auto& arr:sum)for(double x:arr)std::cout<<' '<<x;
    std::cout<<'\n';
}

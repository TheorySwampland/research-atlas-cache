// Cross-window tagged FK connectivity in two complementary domains of a single folded cube.
#define main window_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {
constexpr std::array<double,2> intensities{1.,4.};

struct Cross {
    double quadratic=0.;
    std::array<double,2> no_mark_log{};
};

double log_no_cross(double a,double b){
    if(a==0 || b==0) return 0.;
    const double hit=(-std::expm1(-a))*(-std::expm1(-b));
    if(hit<.5) return std::log1p(-hit);
    const double low=std::min(a,b);
    return -low+std::log1p(std::exp(-std::abs(a-b))*(-std::expm1(-low)));
}

void add_cluster(Cross& x,int left,int right,double unit){
    if(!left || !right)return;
    const double a=2.*left/unit, b=2.*right/unit;
    x.quadratic+=a*b;
    for(size_t i=0;i<intensities.size();++i)
        x.no_mark_log[i]+=log_no_cross(intensities[i]*a,intensities[i]*b);
}

void add_quadrants(Cross& x,const std::array<int,4>& counts,double unit){
    int present=0;for(int n:counts)present+=n>0;
    if(present<2)return;
    double previous=0.;
    for(int n:counts){
        const double a=2.*n/unit;
        x.quadratic+=previous*a;
        previous+=a;
    }
    for(size_t i=0;i<intensities.size();++i){
        double empty=1.,single=0.,cross=0.;
        for(int n:counts){
            const double hit=-std::expm1(-intensities[i]*2.*n/unit);
            cross+=single*hit;
            single=single*(1.-hit)+empty*hit;
            empty*=1.-hit;
        }
        x.no_mark_log[i]+=cross<.5 ? std::log1p(-cross) : std::log(empty+single);
    }
}

int sector(int j,int k,int side){
    auto half=[side](int coord){return coord<7*side/16 ? 0 : coord>=9*side/16 ? 1 : -1;};
    const int y=half(j),z=half(k);
    return y<0 || z<0 ? -1 : 2*y+z;
}

struct WindowFold{
    std::vector<int> site,twin;
    std::vector<Edge> edges;
    std::vector<int8_t> region;
    std::vector<uint8_t> sign,agree;
    std::vector<std::array<int,4>> mass;
    bool all_quadrants;
    WindowFold(int l,int axis,bool all):all_quadrants(all){
        const std::array<int,3> strides{l*l,l,1};
        const int a=strides[axis],b=strides[(axis+1)%3],c=strides[(axis+2)%3];
        for(int i=0;i<l/2;++i)for(int j=0;j<l;++j)for(int k=0;k<l;++k){
            const int v=(i*l+j)*l+k;
            site.push_back(i*a+j*b+k*c);
            twin.push_back((l-1-i)*a+j*b+k*c);
            region.push_back(all ? 2*(j>=l/2)+(k>=l/2) : sector(j,k,l));
            if(i+1<l/2)edges.push_back({v,v+l*l});
            if(j+1<l)edges.push_back({v,v+l});
            if(k+1<l)edges.push_back({v,v+1});
        }
        sign.resize(site.size()); agree.resize(site.size()); mass.resize(site.size());
    }
    void read(const uint8_t* spins,std::mt19937_64& rng,double scale,double unit,std::ostream& out){
        int sum=0,diff=0;
        for(size_t i=0;i<site.size();++i){
            sign[i]=spins[site[i]];
            agree[i]=sign[i]==spins[twin[i]];
            (agree[i] ? sum : diff)+=2*(2*int(sign[i])-1);
        }
        Set ds(site.size());
        const double p=-std::expm1(-4*beta);
        for(auto [a,b]:edges)
            if(agree[a]==agree[b] && sign[a]==sign[b] && std::generate_canonical<double,53>(rng)<p)
                ds.link(a,b);
        std::fill(mass.begin(),mass.end(),std::array<int,4>{});
        for(size_t i=0;i<site.size();++i) if(region[i]>=0) ++mass[ds.find(i)][region[i]];
        std::array<double,2> total{};
        std::array<std::array<Cross,2>,2> readout{};
        for(size_t i=0;i<site.size();++i)if(ds.a[i]<0){
            const int color=agree[i]?0:1;
            const double m=-2.*ds.a[i];
            total[color]+=m*m;
            const auto& a=mass[i];
            if(all_quadrants){
                add_quadrants(readout[0][color],a,unit);
            }else if(color==0){
                add_cluster(readout[0][color],a[0],a[3],unit);
                add_cluster(readout[1][color],a[0],a[1],unit);
            }else{
                add_cluster(readout[0][color],a[1],a[2],unit);
                add_cluster(readout[1][color],a[2],a[3],unit);
            }
        }
        out<<','<<total[0]/scale<<','<<total[1]/scale<<','<<double(sum)*sum/scale<<','<<double(diff)*diff/scale;
        for(int g=0;g<(all_quadrants?1:2);++g)for(const auto& color:readout[g]){
            out<<','<<color.quadratic;
            for(auto logp:color.no_mark_log)out<<','<<-std::expm1(logp);
        }
        out<<'\n';
    }
};

void verify_window(){
    for(double a:{0.,1.e-6,.6,7.,80.})for(double b:{0.,2.e-6,.9,11.,79.}){
        const double survival=std::exp(-a)+std::exp(-b)-std::exp(-a-b);
        if(std::abs(std::exp(log_no_cross(a,b))-survival)>2.e-15)throw std::runtime_error("two-type probability");
    }
    Cross two;add_cluster(two,2,0,8);add_cluster(two,0,3,8);
    if(two.quadratic!=0. || two.no_mark_log[0]!=0.)throw std::runtime_error("crossing of separate clusters");
    Cross merged;add_cluster(merged,2,3,8);
    if(merged.quadratic!=.375 || std::abs(-std::expm1(merged.no_mark_log[0])-(-std::expm1(-.5))*(-std::expm1(-.75)))>1.e-14)
        throw std::runtime_error("crossing of merged cluster");
    Cross quad;add_quadrants(quad,{2,0,0,3},8);
    if(quad.quadratic!=merged.quadratic || std::abs(quad.no_mark_log[0]-merged.no_mark_log[0])>1.e-14)
        throw std::runtime_error("four quadrant reduction");
    std::array<int,4> counts{};
    for(int j=0;j<32;++j)for(int k=0;k<32;++k){int q=sector(j,k,32);if(q>=0)++counts[q];}
    for(int count:counts)if(count!=196)throw std::runtime_error("window geometry");
}
}

int main(int argc,char** argv){
 @autoreleasepool{try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_window();return 0;}
    const bool quadrants=argc==9 && std::string(argv[8])=="--quadrants";
    if(argc!=8&&!quadrants)throw std::runtime_error("expected side seed kept start axes output native_sd [--quadrants]");
    const int side=std::stoi(argv[1]),kept=std::stoi(argv[3]),axes=std::stoi(argv[5]);
    const auto seed=std::stoull(argv[2]);const double unit=std::stod(argv[7]);
    if((side!=32&&side!=64&&side!=128&&side!=256)||kept<1||axes<1||axes>3||!(unit>0))
        throw std::runtime_error("invalid window protocol");
    auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
    const std::filesystem::path target=argv[6];auto partial=reserve_output(target);
    std::ofstream out(partial);out.exceptions(std::ios::failbit|std::ios::badbit);
    out<<std::setprecision(16)<<"report,axis,x,y,s2,d2";
    const std::vector<std::string> shapes=quadrants ? std::vector<std::string>{"quadrants"} : std::vector<std::string>{"diagonal","adjacent"};
    for(const auto& g:shapes)for(auto c:{"plus","minus"})for(auto m:{"q","one","four"})
        out<<','<<g<<'_'<<c<<'_'<<m;
    out<<'\n';
    std::vector<WindowFold> folds;for(int i=0;i<axes;++i)folds.emplace_back(side,i,quadrants);
    metal_fk::GPU gpu(device,side,beta,seed,true);
    std::mt19937_64 initial(seed^0x9873c82ULL),rng(seed^0x831106ac549cf2ULL);
    auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
    const bool ordered=std::string(argv[4])=="ordered";
    for(int i=0;i<side*side*side;++i)signs[i]=ordered?1u:uint8_t(initial()>>63);
    for(int s=0;s<1024;s+=8)@autoreleasepool{gpu.sweeps(8);}
    const double scale=std::pow(double(side),5);
    for(int row=0;row<kept;++row)@autoreleasepool{
        gpu.sweeps(8);
        for(int axis=0;axis<axes;++axis){
            out<<row<<','<<axis;
            folds[axis].read(signs,rng,scale,unit,out);
        }
        out.flush();
    }
    out.close();std::filesystem::create_hard_link(partial,target);std::filesystem::remove(partial);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

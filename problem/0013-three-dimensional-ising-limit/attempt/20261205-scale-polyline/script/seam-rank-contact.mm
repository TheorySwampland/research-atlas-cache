// Bounds valid for every completion of the unqueried central seam.
#define main contact_reference_main
#include "metal-seam-forest.mm"
#undef main
#include <map>

namespace {
struct Sides {
    double left=0.,right=0.;
    double rank() const { return left*right; }
    void add(Sides v){left+=v.left;right+=v.right;}
};
struct Contact {int i,j,count; bool open; double priority;};
struct RawEdge {int i,j;bool open;};
struct Report {std::vector<Sides> mass;std::vector<Contact> contacts;};

Report contact_report(const uint8_t* sigma,const uint8_t* tau,int l,double unit,std::mt19937_64& rng){
    const int area=l*l,n=area*l;
    const double p=-std::expm1(-4*beta);
    Set inner(n);
    std::vector<RawEdge> seam;
    auto read_edge=[&](int i,int j,bool crosses){
        if(sigma[i]!=sigma[j] || tau[i]!=tau[j])return;
        bool open=std::generate_canonical<double,53>(rng)<p;
        if(crosses)seam.push_back({i,j,open});
        else if(open)inner.link(i,j);
    };
    for(int i=0;i<n;++i){
        if(i+area<n)read_edge(i,i+area,i/area+1==l/2);
        if(i/l%l+1<l)read_edge(i,i+l,false);
        if(i%l+1<l)read_edge(i,i+1,false);
    }
    Report report;
    std::map<int,int> names;
    auto name=[&](int x){
        int root=inner.find(x);
        auto [it,fresh]=names.emplace(root,names.size());
        if(fresh){
            const double mass=-inner.a[root]*std::sqrt(2.)/unit;
            report.mass.push_back(x<n/2 ? Sides{mass,0.} : Sides{0.,mass});
        }
        return it->second;
    };
    std::map<std::pair<int,int>,std::pair<int,bool>> pairs;
    for(auto edge:seam){
        int i=name(edge.i),j=name(edge.j);
        auto& value=pairs[{i,j}];
        ++value.first;value.second|=edge.open;
    }
    for(auto [nodes,value]:pairs){
        auto [i,j]=nodes;
        double q=-std::expm1(-4*beta*value.first);
        report.contacts.push_back({i,j,value.first,value.second,
                                   report.mass[i].left*report.mass[j].right*q});
    }
    std::sort(report.contacts.begin(),report.contacts.end(),[](const auto& a,const auto& b){
        if(a.priority!=b.priority)return a.priority>b.priority;
        return std::tie(a.i,a.j)<std::tie(b.i,b.j);
    });
    return report;
}

double rank_score(double top,double runner){
    const double m=std::min(1.,top),z=std::min(1.,runner);
    return .1*(m-.1)-z*std::max(0.,m-.1);
}

struct Interval {
    double lo,hi,second,lower;
};

Interval interval(const Report& report,size_t queried){
    const int n=report.mass.size();
    Set known(n),potential(n);
    for(size_t k=0;k<report.contacts.size();++k){
        const auto& e=report.contacts[k];
        if(k<queried && e.open)known.link(e.i,e.j);
        if(k>=queried || e.open)potential.link(e.i,e.j);
    }
    std::vector<Sides> inner(n),outer(n);
    for(int i=0;i<n;++i){
        inner[known.find(i)].add(report.mass[i]);
        outer[potential.find(i)].add(report.mass[i]);
    }
    std::vector<double> within(n);
    for(int i=0;i<n;++i)if(potential.a[i]<0)within[i]=outer[i].rank()/4;
    double lo=0.,hi=0.,next=0.;
    for(int i=0;i<n;++i){
        if(known.a[i]<0){
            lo=std::max(lo,inner[i].rank());
            int j=potential.find(i);
            const auto free_l=std::max(0.,outer[j].left-inner[i].left);
            const auto free_r=std::max(0.,outer[j].right-inner[i].right);
            within[j]=std::min(within[j],free_l*free_r);
        }
        if(potential.a[i]<0){
            double r=outer[i].rank();
            next=std::max(next,std::min(r,hi));hi=std::max(r,hi);
        }
    }
    for(double local:within)next=std::max(next,local);
    // The score is concave piecewise linear in the clipped first rank.
    return {lo,hi,next,std::min(rank_score(lo,next),rank_score(hi,next))};
}

void verify_contact(){
    Report r{{{.4,0},{0,.8},{.25,0},{0,.1},{.6,0}},
             {{0,1,1,false,0},{2,3,1,false,0},{2,1,1,false,0},{4,3,1,false,0}}};
    for(int mask=0;mask<16;++mask){
        for(int k=0;k<4;++k)r.contacts[k].open=(mask>>k)&1;
        auto full=interval(r,4);
        Set sets(5);
        for(auto e:r.contacts)if(e.open)sets.link(e.i,e.j);
        std::vector<Sides> sums(5);
        for(int i=0;i<5;++i)sums[sets.find(i)].add(r.mass[i]);
        std::sort(sums.begin(),sums.end(),[](auto a,auto b){return a.rank()>b.rank();});
        if(std::abs(full.lo-sums[0].rank())+std::abs(full.second-sums[1].rank())>1e-12)
            throw std::runtime_error("full rank mismatch");
        for(int k=0;k<=4;++k){
            auto bound=interval(r,k);
            if(bound.lower>full.lower+1e-12 || bound.second+1e-12<full.second ||
               bound.lo>full.lo+1e-12 || bound.hi+1e-12<full.hi)
                throw std::runtime_error("completion outside partial interval");
        }
    }
}
}

int main(int argc,char** argv){
 @autoreleasepool{try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_contact();return 0;}
    if(argc!=9)throw std::runtime_error("side key1 key2 bond_key kept start unit path");
    int side=std::stoi(argv[1]),kept=std::stoi(argv[5]);
    uint64_t a=std::stoull(argv[2]),b=std::stoull(argv[3]),c=std::stoull(argv[4]);
    std::string start=argv[6];double unit=std::stod(argv[7]);
    if((side!=16 && side!=32) || kept<1 || !(unit>0) || !std::isfinite(unit) ||
        a==b || a==c || b==c || (start!="ordered" && start!="random"))throw std::runtime_error("invalid chain inputs");
    auto dev=MTLCreateSystemDefaultDevice();if(!dev)throw std::runtime_error("Metal unavailable");
    metal_fk::GPU first(dev,side,beta,a,true),second(dev,side,beta,b,true);
    auto* s=static_cast<uint8_t*>(first.spin.contents);
    auto* t=static_cast<uint8_t*>(second.spin.contents);
    std::mt19937_64 ra(a),rb(b),bonds(c);
    for(int i=0;i<side*side*side;++i){s[i]=start=="ordered"?1:ra()>>63;t[i]=start=="ordered"?1:rb()>>63;}
    auto path=std::filesystem::path(argv[8]),part=reserve_output(path);
    std::ofstream out(part);out.exceptions(std::ios::failbit|std::ios::badbit);
    out<<"report,budget,pairs,queried,lo,hi,second,lower,full1,full2,full_score\n"<<std::setprecision(16);
    for(int i=0;i<1024;i+=8)@autoreleasepool{first.sweeps(8);second.sweeps(8);}
    for(int row=0;row<kept;++row)@autoreleasepool{
        first.sweeps(8);second.sweeps(8);
        auto report=contact_report(s,t,side,unit,bonds);
        size_t count=report.contacts.size();
        auto full=interval(report,count);
        for(int budget:{0,-1,-2,-4,-8,-16,1,2,4,8,16,32,64}){
            size_t k=budget<0?std::min<size_t>(-budget,count):(budget*count+63)/64;
            auto v=interval(report,k);
            if(v.lo>full.lo+1e-11 || v.hi+1e-11<full.hi || v.second+1e-11<full.second ||
               v.lower>full.lower+1e-11)throw std::runtime_error("empirical completion failed");
            out<<row<<','<<budget<<','<<count<<','<<k<<','<<v.lo<<','<<v.hi<<','<<v.second<<','<<v.lower
               <<','<<full.lo<<','<<full.second<<','<<full.lower<<'\n';
        }
    }
    out.close();std::filesystem::create_hard_link(part,path);std::filesystem::remove(part);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

#define SEAM_FOREST_LIBRARY
#include "seam-forest.cpp"
#include <fcntl.h>
#include <filesystem>
#include <unistd.h>

namespace {
struct Report {
    Quotient graph;
    std::vector<int> signs;
    std::vector<double> original_weight;
    double original_isolated2 = 0.;
    double original_isolated4 = 0.;
    double leaf_fourth = 0.;
};

struct Reading {
    int budget, vertices, edges;
    double k2, k4, edited2, original2, projected2, projected4;
};

std::vector<Reading> top_readings(Report report,int side,uint64_t reveal_seed,uint64_t sample_seed) {
    std::vector<Reading> result;
    std::mt19937_64 reveal(reveal_seed),sample(sample_seed);
    int previous=0;
    for(int budget : {side*side/128,side*side/32,side*side/8}) {
        std::vector<int> map;
        auto [graph,signs]=report.graph.reveal(report.signs,budget-previous,reveal,false,&map);
        std::vector<double> weights(graph.m.size());
        for(size_t i=0;i<map.size();++i)weights[map[i]]+=report.original_weight[i];
        report.original_weight=weights;
        report.graph=std::move(graph);
        report.signs=std::move(signs);
        previous=budget;
        // Both observations use exactly the same FK samples on the surviving graph.
        Quotient shadow=report.graph;
        shadow.m=std::move(weights);
        shadow.isolated2=report.original_isolated2;
        shadow.isolated4=report.original_isolated4;
        auto copy=sample;
        auto first=report.signs,second=report.signs;
        double edited2=0.,original2=0.;
        for(int k=0;k<16;k++) {
            edited2+=report.graph.step(first,sample);
            original2+=shadow.step(second,copy);
        }
        if(first!=second || copy!=sample)throw std::runtime_error("different conditional FK samples");
        const double k2=report.graph.evaluate(2)[1],k4=report.graph.evaluate(4)[1];
        // A reattached leaf has spin = anchor sign times an independent biased sign.
        // Its conditional third cumulant contributes a nonnegative correlation to
        // the negative fourth. Dropping that term gives this lower comparison.
        const double p2=report.leaf_fourth==0 ? k2 : shadow.evaluate(2)[1]+report.leaf_fourth;
        const double p4=report.leaf_fourth==0 ? k4 : shadow.evaluate(4)[1]+report.leaf_fourth;
        result.push_back({budget,int(report.graph.m.size()),int(report.graph.edges.size()),
                          k2,k4,edited2/16,original2/16,p2,p4});
    }
    return result;
}

class PendantChain {
    int side,volume;
    double unit;
    std::vector<Edge> internal,lower,upper;
    std::vector<int> cross_degree,spin;
    std::mt19937_64 outer,measurement;
    const uint64_t cut=uint64_t(-std::expm1(-2*beta)*0x1p53);

    bool open(Edge e) {return spin[e.first]==spin[e.second] && (outer()>>11)<cut;}

    Report quotient(Set& components,const std::vector<Edge>& removed) const {
        std::vector<int> ids(volume,-1);
        std::vector<Component> parts;
        std::vector<Edge> seam;
        Report report;
        auto number=[&](int site){
            int root=components.find(site);
            if(ids[root]<0) {
                ids[root]=int(parts.size());
                parts.push_back({-components.a[root],root,0});
                report.signs.push_back(spin[root]);
            }
            return ids[root];
        };
        for(auto [a,b]:upper){
            int i=number(a),j=number(b);
            seam.emplace_back(i,j);
        }
        std::vector<double> difference(volume);
        const double t=std::tanh(beta);
        for(auto [leaf,anchor]:removed) {
            if(components.a[leaf]!=-1)throw std::runtime_error("removed vertex is not isolated");
            difference[leaf]-=1.;
            difference[components.find(anchor)]+=t;
        }
        double s2=0.,s4=0.,isolated=removed.size()*(1-t*t);
        double isolated4=0.;
        report.original_weight.resize(parts.size());
        for(int i=0;i<volume;++i)if(components.a[i]<0) {
            const double w=-components.a[i],square=w*w,original_w=w+difference[i];
            s2+=square;s4+=square*square;
            if(ids[i]<0){
                const double w2=original_w*original_w;
                isolated+=w2;
                isolated4+=w2*w2;
            }
            else report.original_weight[ids[i]]=original_w/unit;
        }
        report.graph=Quotient(parts,std::move(seam),s2,s4,unit);
        report.original_isolated2=isolated/(unit*unit);
        report.original_isolated4=isolated4/std::pow(unit,4);
        report.leaf_fourth=2.*removed.size()*(1-t*t)*(1-3*t*t)/std::pow(unit,4);
        return report;
    }

public:
    PendantChain(int l,uint64_t seed,bool ordered):side(l),volume(l*l*l),unit(std::pow(double(l),2.5)),
        cross_degree(volume),spin(volume),outer(seed),measurement(seed^0xaf17a604bb51c026ULL) {
        for(int& s:spin)s=ordered ? 1 : ((outer()>>63)?1:-1);
        const std::array<int,3> step{l*l,l,1};
        for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z) {
            std::array<int,3> c{x,y,z};int a=x*l*l+y*l+z;
            for(int axis=0;axis<3;++axis)if(c[axis]+1<l) {
                int next=c[axis]+1,b=a+step[axis];
                if(next%(l/4)!=0)internal.emplace_back(a,b);
                else {
                    ++cross_degree[a];++cross_degree[b];
                    (next==l/2 ? upper : lower).emplace_back(a,b);
                }
            }
        }
    }

    void sweep(std::ostream* out=nullptr) {
        Set full(volume);
        for(auto e:internal)if(open(e))full.link(e.first,e.second);
        std::vector<Edge> removed;
        std::vector<Reading> baseline,edited;
        if(out) {
            // For a singleton in a leaf of side >= 2, two different outgoing seam
            // directions reach different leaf boxes, hence distinct quotient vertices.
            std::vector<bool> single(volume);
            for(int i=0;i<volume;++i)single[i]=cross_degree[i]==1 && full.a[i]==-1;
            Set thin=full;
            int open_cuts=0;
            for(Edge e:lower) {
                auto [a,b]=e;
                const bool discard=single[a]||single[b];
                if(discard)removed.emplace_back(single[a]?a:b,single[a]?b:a);
                if(open(e)) {
                    full.link(a,b);
                    if(discard)++open_cuts;
                    else thin.link(a,b);
                }
            }
            const uint64_t rs=measurement(),ts=measurement();
            baseline=top_readings(quotient(full,{}),side,rs,ts);
            edited=top_readings(quotient(thin,removed),side,rs,ts);
            // The leaf rule cannot alter the partition of upper-seam sites
            // before the adaptive top queries.
            std::vector<int> forward(volume,-1),reverse(volume,-1);
            for(auto [a,b]:upper)for(int i:{a,b}) {
                int u=full.find(i),v=thin.find(i);
                if((forward[u]>=0 && forward[u]!=v)||(reverse[v]>=0 && reverse[v]!=u))
                    throw std::runtime_error("upper partition changed by a pendant edge");
                forward[u]=v;reverse[v]=u;
            }
            for(auto e:upper)if(open(e))full.link(e.first,e.second);
            double outer2=0.;
            for(int a:full.a)if(a<0)outer2+=double(a)*a;
            for(size_t j=0;j<edited.size();++j) {
                const auto &x=baseline[j], &y=edited[j];
                *out<<y.budget<<','<<removed.size()<<','<<open_cuts<<','<<outer2/(unit*unit)<<','
                    <<x.vertices<<','<<y.vertices<<','<<x.edges<<','<<y.edges<<','
                    <<x.k2<<','<<y.k2<<','<<x.k4<<','<<y.k4<<','
                    <<x.original2<<','<<y.edited2<<','<<y.original2<<','<<y.projected2<<','<<y.projected4<<'\n';
            }
        } else {
            for(auto e:lower)if(open(e))full.link(e.first,e.second);
            for(auto e:upper)if(open(e))full.link(e.first,e.second);
        }
        for(int i=0;i<volume;++i)if(full.a[i]<0)spin[i]=(outer()>>63)?1:-1;
        for(int i=0;i<volume;++i)spin[i]=spin[full.find(i)];
    }
};

void verify_shadow() {
    // Two leaves share an anchor and a third leaf attaches to a second anchor.
    double z=0,second=0,shadow=0,fourth=0,x2=0,x4=0,xz=0;
    const double t=std::tanh(beta);
    for(int mask=0;mask<32;++mask) {
        auto s=[&](int i){return mask&(1<<i)?1:-1;};
        const double w=std::exp(beta*(2*s(0)*s(1)+s(2)*s(0)+s(3)*s(0)+s(4)*s(1)));
        const double f=3*s(0)+2*s(1)+s(2)+s(3)+s(4);
        z+=w;second+=w*f*f;
        const double x=(3+2*t)*s(0)+(2+t)*s(1);
        shadow+=w*(x*x+3*(1-t*t));
        x2+=w*x*x;x4+=w*std::pow(x,4);fourth+=w*std::pow(f,4);
        xz+=w*x*(-2*t*(1-t*t))*(2*s(0)+s(1));
    }
    if(std::abs(second-shadow)>1e-12*z)throw std::runtime_error("wrong conditional leaf variance");
    const double direct=3*std::pow(second/z,2)-fourth/z;
    const double projected=3*std::pow(x2/z,2)-x4/z-4*xz/z+6*(1-t*t)*(1-3*t*t);
    if(std::abs(direct-projected)>1e-10)throw std::runtime_error("wrong projected fourth");
}
}

int main(int argc,char** argv) {
    try {
        verify();verify_shadow();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=8)throw std::invalid_argument("side seed burn kept stride ordered output");
        int l=std::stoi(argv[1]),burn=std::stoi(argv[3]),n=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        auto seed=std::stoull(argv[2]);int ordered=std::stoi(argv[6]);
        if((l!=16 && l!=32 && l!=64)||burn<0||n<1||stride<1||(ordered!=0 && ordered!=1))
            throw std::invalid_argument("invalid run parameters");
        std::filesystem::path file(argv[7]),partial=file.string()+".partial";
        if(std::filesystem::exists(file))throw std::runtime_error("output exists");
        PendantChain chain(l,seed,ordered);
        const int fd=open(partial.c_str(),O_WRONLY|O_CREAT|O_EXCL,0666);
        if(fd<0)throw std::system_error(errno,std::generic_category(),"reserve output");
        if(close(fd)<0)throw std::system_error(errno,std::generic_category(),"close reserved output");
        std::ofstream out(partial);out.exceptions(std::ios::badbit|std::ios::failbit);
        out<<std::setprecision(16)<<"budget,removed,open_removed,outer2,old_v,new_v,old_e,new_e,old_k2,new_k2,old_k4,new_k4,old_t16,new_t16,shadow_t16,projected_k2,projected_k4\n";
        for(int i=0;i<burn;++i)chain.sweep();
        for(int i=0;i<n;++i) {
            for(int j=1;j<stride;++j)chain.sweep();
            chain.sweep(&out);
        }
        out.close();std::filesystem::create_hard_link(partial,file);std::filesystem::remove(partial);
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}

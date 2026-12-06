// Coupled old-edge heat baths for the two conditional FK cavity laws.
#define SEAM_GRID_FLOW_LIBRARY
#include "seam-grid-flow.cpp"

namespace {
using TiltBond = GridEdge;

// During a systematic sweep, all open edges outside the current interval
// are represented in this rollback forest. Contact counts refer to the hole.
class SweepForest {
    struct Change { int a,b,old_a,old_b; };
    std::vector<int> parent,contacts;
    std::vector<Change> history;
public:
    explicit SweepForest(const std::vector<int>& adjacent):parent(adjacent.size(),-1),contacts(adjacent){}
    int root(int i) const { while(parent[i]>=0)i=parent[i];return i; }
    int neighbors(int r) const { return contacts[r]; }
    size_t snapshot() const {return history.size();}
    void join(int i,int j) {
        i=root(i);j=root(j);if(i==j)return;
        if(parent[i]>parent[j])std::swap(i,j);
        history.push_back({i,j,parent[i],parent[j]});
        parent[i]+=parent[j];parent[j]=i;contacts[i]+=contacts[j];
    }
    void rewind(size_t pos) {
        while(history.size()>pos){
            const auto h=history.back();history.pop_back();
            contacts[h.a]-=contacts[h.b];parent[h.a]=h.old_a;parent[h.b]=h.old_b;
        }
    }
};

struct Coupling {
    double p=-std::expm1(-4*beta),plain=p/(2-p);
    std::array<double,7> t{};
    std::vector<TiltBond> edges;
    std::vector<uint8_t> low,high,ceiling,color;
    std::vector<int> adjacent;
    explicit Coupling(int n):color(n),adjacent(n) {
        for(int i=0;i<=6;++i)t[i]=std::tanh(2*beta*i);
    }
    double probability(const SweepForest& tree,TiltBond e,bool tilted) const {
        const int a=tree.root(e.a), b=tree.root(e.b);
        if(a==b)return p;
        if(!tilted)return plain;
        const double odds_multiplier=1+t[tree.neighbors(a)]*t[tree.neighbors(b)];
        return p*odds_multiplier/(p*odds_multiplier+2*(1-p));
    }
    void add_outside(int first,int last,SweepForest& a,SweepForest& b) const {
        for(int i=first;i<last;++i){
            if(low[i])a.join(edges[i].a,edges[i].b);
            if(high[i])b.join(edges[i].a,edges[i].b);
        }
    }
    void interval(int first,int last,SweepForest& a,SweepForest& b,SweepForest& top,std::mt19937_64& rng){
        if(last==first)return;
        if(last==first+1){
            const double u=std::generate_canonical<double,53>(rng);
            const double pl=probability(a,edges[first],false), ph=probability(b,edges[first],true);
            const double pt=probability(top,edges[first],true);
            if(pl>ph+1e-13||ph>pt+1e-13)throw std::logic_error("FK kernels not ordered");
            low[first]=(u<pl);high[first]=(u<ph);ceiling[first]=(u<pt);return;
        }
        const int mid=(first+last)/2;
        auto sa=a.snapshot(),sb=b.snapshot(),st=top.snapshot();
        auto others=[&](int left,int right){
            add_outside(left,right,a,b);
            for(int i=left;i<right;++i)if(ceiling[i])top.join(edges[i].a,edges[i].b);
        };
        auto reset=[&](){a.rewind(sa);b.rewind(sb);top.rewind(st);};
        others(mid,last);interval(first,mid,a,b,top,rng);reset();
        others(first,mid);interval(mid,last,a,b,top,rng);reset();
    }
    void sweep(std::mt19937_64& rng){
        SweepForest a(adjacent),b(adjacent),top(adjacent);
        interval(0,int(edges.size()),a,b,top,rng);
    }
    struct Moments {std::array<double,2> mass{},gain{1,1},w{1,1};};
    Moments read(const std::vector<uint8_t>& opened,int hole) const {
        Forest f(int(color.size()));f.reset();
        for(size_t i=0;i<edges.size();++i)if(opened[i])f.join(edges[i].a,edges[i].b);
        std::vector<int> count(color.size());
        for(int i=0;i<int(color.size());++i)if(adjacent[i])count[f.root(i)]+=adjacent[i];
        Moments m;
        std::array<double,2> reached{};
        for(int i=0;i<int(color.size());++i)if(i!=hole&&f.is_root(i)){
            auto h=color[i];const double mass=f.mass(i);m.mass[h]+=mass*mass;
            if(count[i]){
                const double term=mass*t[count[i]];
                m.gain[h]+=2*term*(1+reached[h]);reached[h]+=term;
                m.w[h]*=std::cosh(2*beta*count[i]);
            }
        }
        return m;
    }
};

struct FoldLayout {
    int l,n;
    std::vector<int> twin,interior;
    std::vector<TiltBond> all;
    std::vector<std::array<int,6>> near;
    explicit FoldLayout(int side):l(side),n(l*l*l/2),twin(n),near(n) {
        for(int x=0;x<l/2;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z){
            int v=(x*l+y)*l+z;twin[v]=((l-1-x)*l+y)*l+z;
            near[v]={x>0?v-l*l:-1,x+1<l/2?v+l*l:-1,y>0?v-l:-1,
                     y+1<l?v+l:-1,z>0?v-1:-1,z+1<l?v+1:-1};
            for(int d:{1,3,5})if(near[v][d]>=0)all.push_back({v,near[v][d]});
            if(x>0&&x+1<l/2&&y>0&&y+1<l&&z>0&&z+1<l)interior.push_back(v);
        }
    }
    Coupling draw(const std::vector<uint8_t>& spin,int hole,std::mt19937_64& rng) const {
        Coupling c(n);
        for(int i=0;i<n;++i)c.color[i]=spin[i]==spin[twin[i]];
        for(int y:near[hole])c.adjacent[y]=1;
        for(auto e:all)if(e.a!=hole&&e.b!=hole&&c.color[e.a]==c.color[e.b]){
            c.edges.push_back(e);
        }
        std::shuffle(c.edges.begin(),c.edges.end(),rng);
        for(auto e:c.edges)c.low.push_back(spin[e.a]==spin[e.b]&&std::generate_canonical<double,53>(rng)<c.p);
        c.high=c.low;c.ceiling.assign(c.low.size(),1);return c;
    }
    double weight(const std::vector<uint8_t>& spin,int hole) const {
        int h=0,g=0;
        for(int a:near[hole]){h+=2*spin[a]-1;g+=2*spin[twin[a]]-1;}
        return 1./(std::cosh(beta*h)*std::cosh(beta*g));
    }
};

void verify(){
    // Exhaust the old-edge law and its star tilt on two connected neighbours
    // and a third port linked through another old vertex.
    Coupling c(5);c.color.assign(5,1);c.adjacent={1,1,0,1,0};
    c.edges={{0,2},{2,1},{1,3},{2,3}};
    size_t size=1u<<c.edges.size();
    std::vector<double> weights(size),tilted(size),from_star(size);
    for(size_t bits=0;bits<size;++bits){
        Forest f(5);f.reset();c.low.clear();int opened=0;
        for(size_t i=0;i<c.edges.size();++i){
            bool on=(bits>>i)&1;c.low.push_back(on);
            if(on){++opened;f.join(c.edges[i].a,c.edges[i].b);}
        }
        int components=0;for(int i=0;i<4;++i)components+=f.is_root(i);
        weights[bits]=std::pow(c.p,opened)*std::pow(1-c.p,c.edges.size()-opened)*std::pow(2.,components);
        tilted[bits]=weights[bits]*c.read(c.low,4).w[1];
        const std::array<int,3> ends{0,1,3};
        for(int star=0;star<8;++star){
            Forest extended=f;
            int bonds=opened;
            for(int j=0;j<3;++j)if((star>>j)&1){extended.join(4,ends[j]);++bonds;}
            int clusters=0;
            for(int i=0;i<5;++i)clusters+=extended.is_root(i);
            from_star[bits]+=std::pow(c.p,bonds)*std::pow(1-c.p,c.edges.size()+3-bonds)*std::pow(2.,clusters);
        }
    }
    for(size_t bits=0;bits<size;++bits){
        if(std::abs(from_star[bits]/tilted[bits]-from_star[0]/tilted[0])>1e-11)
            throw std::logic_error("star marginal mismatch");
    }
    for(size_t bits=0;bits<size;++bits)for(size_t i=0;i<c.edges.size();++i)if(!((bits>>i)&1)){
        SweepForest f(c.adjacent);
        for(size_t j=0;j<c.edges.size();++j)if((bits>>j)&1)f.join(c.edges[j].a,c.edges[j].b);
        for(bool tilt:{false,true}){
            const auto& w=tilt?tilted:weights;auto hi=bits|(1u<<i);
            if(std::abs(c.probability(f,c.edges[i],tilt)-w[hi]/(w[bits]+w[hi]))>1e-11)
                throw std::logic_error("exact conditional odds mismatch");
        }
    }
    std::mt19937_64 fast_rng(961321),slow_rng(961321);c.low.assign(c.edges.size(),0);c.high=c.low;c.ceiling.assign(c.low.size(),1);
    Coupling slow=c;
    for(int j=0;j<128;++j){
        c.sweep(fast_rng);
        for(size_t k=0;k<slow.edges.size();++k){
            SweepForest a(slow.adjacent),b(slow.adjacent);
            for(size_t i=0;i<slow.edges.size();++i)if(i!=k)slow.add_outside(i,i+1,a,b);
            double u=std::generate_canonical<double,53>(slow_rng);
            slow.low[k]=u<slow.probability(a,slow.edges[k],false);
            slow.high[k]=u<slow.probability(b,slow.edges[k],true);
        }
        if(c.low!=slow.low||c.high!=slow.high)throw std::logic_error("sweep mismatch");
    }
}

} // namespace

int main(int argc,char** argv){
    try{
        verify();if(argc==2&&std::string(argv[1])=="--verify")return 0;
        if(argc!=5)throw std::runtime_error("expected side seed count output");
        int l=std::stoi(argv[1]),count=std::stoi(argv[3]);auto seed=std::stoull(argv[2]);
        if((l!=8&&l!=16&&l!=32)||count<1)throw std::runtime_error("invalid panel");
        Layout cube(l);NativeGrid native(cube,seed);FoldLayout fold(l);
        std::mt19937_64 rng(seed^0x5f41a21u);std::vector<uint8_t> sign(cube.n);
        for(int k=0;k<512;++k)native.sweep(cube,false);
        std::ofstream out(argv[4]);out.exceptions(std::ios::badbit|std::ios::failbit);
        out<<std::setprecision(16)<<"report,hole,sweep,weight,native2,direct0,direct1,modified_direct0,modified_direct1,tilt0,tilt1,upper0,upper1,coalesced\n";
        for(int rep=0;rep<count;++rep){
            for(int k=0;k<6;++k)native.sweep(cube,false);
            double native2=0;
            for(int i=0;i<cube.n;++i)if(native.forest.is_root(i)){
                sign[i]=rng()&1;double m=native.forest.mass(i);native2+=m*m;
            }
            for(int i=0;i<cube.n;++i)sign[i]=sign[native.forest.root(i)];
            int x=fold.interior[std::uniform_int_distribution<int>(0,fold.interior.size()-1)(rng)];
            auto c=fold.draw(sign,x,rng);const double w=fold.weight(sign,x);
            std::array<double,2> tilt{},upper{},gain{},modified_gain{};int base=0;
            for(int k=1;k<=32;++k){
                c.sweep(rng);auto a=c.read(c.low,x),b=c.read(c.high,x);
                const bool coalesced=(c.high==c.ceiling);
                auto t=coalesced?b:c.read(c.ceiling,x);
                std::array<double,2> dif{};
                for(int side=0;side<2;++side){
                    dif[side]=b.mass[side]-a.mass[side];
                    if(dif[side]<0)throw std::logic_error("negative paired mass shift");
                    if(t.mass[side]<b.mass[side])throw std::logic_error("invalid upper coupling");
                    upper[side]+=t.mass[side]-a.mass[side];tilt[side]+=dif[side];gain[side]+=a.gain[side];modified_gain[side]+=b.gain[side];
                }
                if(k==1||k==4||k==16||k==32){
                    out<<rep<<','<<x<<','<<k<<','<<w<<','<<native2<<','
                       <<gain[0]/(k-base)<<','<<gain[1]/(k-base)<<','
                       <<modified_gain[0]/(k-base)<<','<<modified_gain[1]/(k-base)<<','
                       <<tilt[0]/(k-base)<<','<<tilt[1]/(k-base)<<','
                       <<upper[0]/(k-base)<<','<<upper[1]/(k-base)<<','<<coalesced<<'\n';
                    tilt={};upper={};gain={};modified_gain={};base=k;
                }
            }
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}

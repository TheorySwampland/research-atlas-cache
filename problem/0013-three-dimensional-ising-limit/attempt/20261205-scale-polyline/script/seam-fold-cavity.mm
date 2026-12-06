#define main seam_cavity_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {
using Neighbors=std::array<int,6>;
struct Incident {
    int label;
    int mass;
};

struct Bridge { double mass, star; };

class FoldedGraph {
public:
    const int l, n;
    std::vector<Neighbors> near;
    std::vector<int> twin;
    std::vector<uint8_t> agree, sign, open;
    std::vector<int> time_in, subtree, low, parent, root, rest;
    std::vector<int> interior;
    explicit FoldedGraph(int side) : l(side), n(side*side*side/2), near(n), twin(n),
        agree(n), sign(n), open(n), time_in(n), subtree(n), low(n), parent(n), root(n), rest(n) {
        for(int x=0;x<l/2;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z){
            int v=(x*l+y)*l+z;
            twin[v]=((l-1-x)*l+y)*l+z;
            near[v]={x>0?v-l*l:-1,x+1<l/2?v+l*l:-1,y>0?v-l:-1,
                     y+1<l?v+l:-1,z>0?v-1:-1,z+1<l?v+1:-1};
            if(x>0&&x+1<l/2&&y>0&&y+1<l&&z>0&&z+1<l)interior.push_back(v);
        }
    }
    void draw(const uint8_t* spin,std::mt19937_64& rng){
        double p=-std::expm1(-4*beta);
        std::fill(open.begin(),open.end(),0);
        for(int i=0;i<n;++i){sign[i]=spin[i];agree[i]=(spin[i]==spin[twin[i]]);}
        for(int i=0;i<n;++i)for(int d:{1,3,5}){
            int j=near[i][d];
            if(j>=0 && agree[i]==agree[j] && sign[i]==sign[j] && std::generate_canonical<double,53>(rng)<p){
                open[i]|=1u<<d;open[j]|=1u<<(d-1);
            }
        }
    }

    // In a DFS, child u separates when no strict ancestor of its parent
    // is reachable from u's subtree by a back edge.
    void decompose(){
        std::fill(time_in.begin(),time_in.end(),-1);
        std::vector<std::pair<int,int>> stack;
        std::vector<int> separated_mass(n,0);
        int clock=0;
        for(int seed=0;seed<n;++seed)if(time_in[seed]<0){
            root[seed]=seed;parent[seed]=-1;time_in[seed]=low[seed]=clock++;subtree[seed]=1;
            stack.emplace_back(seed,0);
            while(!stack.empty()){
                auto& [v,next]=stack.back();
                if(next==6){
                    int u=v, up=parent[u];
                    stack.pop_back();
                    if(up>=0){
                        subtree[up]+=subtree[u];low[up]=std::min(low[up],low[u]);
                        if(low[u]>=time_in[up])separated_mass[up]+=subtree[u];
                    }
                    continue;
                }
                int d=next++;
                if(!(open[v]&(1u<<d)))continue;
                int u=near[v][d];
                if(time_in[u]<0){
                    root[u]=seed;parent[u]=v;time_in[u]=low[u]=clock++;subtree[u]=1;
                    stack.emplace_back(u,0);
                }else if(u!=parent[v])low[v]=std::min(low[v],time_in[u]);
            }
        }
        for(int v=0;v<n;++v)rest[v]=subtree[root[v]]-1-separated_mass[v];
    }
    Incident without(int x,int y) const {
        if(root[x]!=root[y])return {root[y]+n,subtree[root[y]]};
        for(int z:near[x])if(z>=0 && parent[z]==x && low[z]>=time_in[x] &&
            time_in[z]<=time_in[y] && time_in[y]<time_in[z]+subtree[z])return {z,subtree[z]};
        return {2*n,rest[x]};
    }
    Bridge bridge(int x) const {
        std::array<Incident,6> unique{};
        std::array<std::array<int,2>,2> best{};
        std::array<int,6> count{},color{};
        int used=0;
        for(int y:near[x]){
            auto item=without(x,y);
            int j=0;while(j<used && unique[j].label!=item.label)++j;
            ++count[j];
            if(j<used)continue;
            color[j]=agree[y];unique[used++]=item;
            auto& pair=best[agree[y]];
            if(item.mass>pair[0]){pair[1]=pair[0];pair[0]=item.mass;}
            else pair[1]=std::max(pair[1],item.mass);
        }
        static const auto t=[](){
            std::array<double,7> coeff{};
            for(int j=0;j<=6;++j)coeff[j]=std::tanh(2*beta*j);
            return coeff;
        }();
        std::array<double,2> gain{1,1}, mass_sum{};
        for(int k=0;k<used;++k){
            const int side=color[k];
            const double term=unique[k].mass*t[count[k]];
            gain[side]+=2*term*(1+mass_sum[side]);mass_sum[side]+=term;
        }
        return {std::sqrt(double(best[0][0])*best[0][1]*best[1][0]*best[1][1]),
                std::sqrt(gain[0]*gain[1])};
    }
    double site_weight(int x,const uint8_t* spin) const {
        int h1=0,h2=0;
        for(int y:near[x]){h1+=2*int(spin[y])-1;h2+=2*int(spin[twin[y]])-1;}
        return 1./(std::cosh(beta*h1)*std::cosh(beta*h2));
    }
    double variance_sample() const {
        double sum=0;
        for(int v=0;v<n;++v)if(root[v]==v && agree[v])sum+=4.*subtree[v]*subtree[v];
        return sum;
    }
};

void verify_cavity(){
    FoldedGraph g(8);std::mt19937_64 rng(41036);
    for(int trial=0;trial<12;++trial){
        std::vector<uint8_t> signs(2*g.n);
        for(auto& v:signs)v=rng()&1u;
        if(trial%3==0)std::fill(signs.begin(),signs.end(),1);
        g.draw(signs.data(),rng);g.decompose();
        for(int x:g.interior){
            Set d(g.n);
            for(int v=0;v<g.n;++v)if(v!=x)for(int j:{1,3,5}){
                int y=g.near[v][j];if((g.open[v]&(1u<<j)) && y!=x)d.link(v,y);
            }
            for(int y:g.near[x])for(int z:g.near[x]){
                auto a=g.without(x,y),b=g.without(x,z);
                if((a.label==b.label)!=(d.find(y)==d.find(z))||a.mass!=-d.a[d.find(y)])
                    throw std::runtime_error("single-vertex deletion mismatch");
            }
        }
    }
    // Sum both missing physical spins exactly at several different exterior fields.
    for(int a=-6;a<=6;a+=2)for(int b=-6;b<=6;b+=2){
        double z=0;for(int s:{-1,1})for(int t:{-1,1})z+=std::exp(beta*(s*a+t*b));
        if(std::abs(z/(4*std::cosh(beta*a)*std::cosh(beta*b))-1)>1e-12)
            throw std::runtime_error("incorrect cavity weight");
    }
}
struct Accum {double weight=0,mass=0,hit=0,raw=0,mass_sq=0,star=0,star_sq=0;};
}
int main(int argc,char** argv){
 @autoreleasepool{try{
    if(argc==2 && std::string(argv[1])=="--verify"){verify_cavity();return 0;}
    if(argc!=6)throw std::runtime_error("expected side seed kept ordered|random output");
    int l=std::stoi(argv[1]),kept=std::stoi(argv[3]);auto seed=std::stoull(argv[2]);
    if(l<8||l>128||l%2||kept<1)throw std::runtime_error("invalid run dimensions");
    auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
    auto target=std::filesystem::path(argv[5]);auto partial=reserve_output(target);
    FoldedGraph g(l);std::vector<Accum> sums(g.n);double variance=0;
    metal_fk::GPU gpu(device,l,beta,seed,true);
    auto* spins=static_cast<uint8_t*>(gpu.spin.contents);
    std::mt19937_64 initial(seed^0xbfe35u),rng(seed^0xdbb527au);
    for(int i=0;i<2*g.n;++i)spins[i]=std::string(argv[4])=="ordered"?1u:uint8_t(initial()>>63);
    for(int j=0;j<1024;j+=8)@autoreleasepool{gpu.sweeps(8);}
    for(int j=0;j<kept;++j)@autoreleasepool{
        gpu.sweeps(8);g.draw(spins,rng);g.decompose();variance+=g.variance_sample();
        for(int x:g.interior){
            auto& row=sums[x];auto [m,star]=g.bridge(x);double w=g.site_weight(x,spins);
            row.weight+=w;row.mass+=w*m;row.hit+=w*(m>0);row.raw+=m;
            row.mass_sq+=w*m*m;row.star+=w*star;row.star_sq+=w*star*star;
        }
    }
    std::ofstream out(partial);out.exceptions(std::ios::badbit|std::ios::failbit);
    out<<std::setprecision(16)<<"site,weight,weighted_mass,weighted_hit,raw_mass,weighted_mass_sq,weighted_star,weighted_star_sq,native_variance\n";
    for(int x:g.interior){auto a=sums[x];
        out<<x<<','<<a.weight/kept<<','<<a.mass/kept<<','<<a.hit/kept<<','<<a.raw/kept<<','<<a.mass_sq/kept<<','<<a.star/kept<<','
               <<a.star_sq/kept<<','<<variance/kept<<'\n';}
    out.close();std::filesystem::create_hard_link(partial,target);std::filesystem::remove(partial);
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
 return 0;
}

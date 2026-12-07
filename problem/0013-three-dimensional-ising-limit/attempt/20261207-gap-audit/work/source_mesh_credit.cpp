// Original CMR × single FK measure, with both physical source-pair masses truncated.
#define main original_native_pair_main
#include "native_separated_cluster.cpp"
#undef main
#include <functional>
#include <string>

constexpr int meshes=3;
constexpr int policies=15;
constexpr std::array<int,meshes> divisions{64,32,16};
using PolicyMass=std::array<double,policies>;
struct Bounds {int low[3],high[3];};
struct SourceMark {
    int root;
    double mass;
    Bounds box;
    PolicyMass credit{};
};
struct CellEntry {int mark, x,y,z;};
struct Marks {
    const Geometry& g;
    std::vector<int> index;
    std::vector<SourceMark> list;
    explicit Marks(const Geometry& model):g(model),index(g.volume,-1){}
    void build(const std::vector<int>& roots,const std::vector<double>& mass,
               const std::vector<int>& labels){
        for(const auto& mark:list)index[mark.root]=-1;
        list.clear();
        std::vector<int> sorted=roots;
        std::sort(sorted.begin(),sorted.end(),[&](int a,int b){
            return mass[a]==mass[b]?a<b:mass[a]>mass[b];});
        double square=0;
        for(int root:sorted){
            index[root]=list.size();
            list.push_back({root,mass[root],{{2*g.width,2*g.width,2*g.width},{-1,-1,-1}},{}});
            square+=mass[root]*mass[root];
        }
        for(auto site:g.sites){
            int v=site.id,pos[3]={v%g.width,(v/g.width)%g.width,v/(g.width*g.width)};
            auto& box=list[index[labels[v]]].box;
            for(int axis=0;axis<3;axis++){
                box.low[axis]=std::min(box.low[axis],pos[axis]);
                box.high[axis]=std::max(box.high[axis],pos[axis]);
            }
        }
        for(size_t i=0;i<list.size();i++){
            auto& v=list[i];double full=v.mass*v.mass;
            v.credit[0]=full;
            for(int j=0;j<4;j++)if(i<size_t(4<<(2*j)))v.credit[1+j]=full;
            for(int j=0;j<3;j++)if(full>=square/(256>>(2*j)))v.credit[5+j]=full;
            int diameter=0;
            for(int a=0;a<3;a++)diameter=std::max(diameter,v.box.high[a]-v.box.low[a]);
            for(int j=0;j<meshes;j++)if(diameter>=std::max(1,g.width/divisions[j]))v.credit[8+j]=full;
        }
        for(int j=0;j<meshes;j++)fill_mesh(j,labels);
        for(size_t i=0;i<list.size();i++)if(i<64)list[i].credit[14]=list[i].credit[12];
    }
    void fill_mesh(int j,const std::vector<int>& labels){
        int w=g.width, side=std::max(1,w/divisions[j]);
        int base=2*w/side+3;
        auto key=[&](int i,int x,int y,int z)->Bits{
            return ((Bits(i)*base+(x+1))*base+(y+1))*base+(z+1);
        };
        std::unordered_map<Bits,double> sums;
        std::vector<CellEntry> cells;
        for(auto site:g.sites){
            int v=site.id,i=index[labels[v]],x=(v%w)/side,y=((v/w)%w)/side,z=(v/(w*w))/side;
            auto [it,added]=sums.try_emplace(key(i,x,y,z),0);
            it->second+=site.weight/2;
            if(added)cells.push_back({i,x,y,z});
        }
        for(auto& mark:list)mark.credit[11+j]=mark.mass*mark.mass;
        for(auto [i,x,y,z]:cells){
            double near=0;
            for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)for(int dz=-1;dz<=1;dz++){
                auto it=sums.find(key(i,x+dx,y+dy,z+dz));
                if(it!=sums.end())near+=it->second;
            }
            list[i].credit[11+j]-=sums.at(key(i,x,y,z))*near;
        }
        for(auto& mark:list)mark.credit[11+j]=std::max(0.,mark.credit[11+j]);
    }
};

struct Credit {
    Marks blue,fk;
    explicit Credit(const Geometry& g):blue(g),fk(g){}
    PolicyMass evaluate(const PairProbe& p,const std::vector<int>& bs,const std::vector<int>& fs,
                        const std::unordered_map<Bits,Contact>& contacts){
        blue.build(bs,p.blue_mass,p.blue_label);
        fk.build(fs,p.fk_mass,p.fk_label);
        PolicyMass x{},y{},credit{};
        for(const auto& k:blue.list)for(int j=0;j<policies;j++)x[j]+=k.credit[j];
        for(const auto& c:fk.list)for(int j=0;j<policies;j++)y[j]+=c.credit[j];
        for(int j=0;j<policies;j++)credit[j]=x[j]*y[j];
        for(auto& [id,contact]:contacts){
            int k=blue.index[id>>32],c=fk.index[static_cast<unsigned>(id)];
            double loss=contact.overlap?1:-std::expm1(-2*beta*contact.eligible);
            for(int j=0;j<policies;j++)credit[j]-=loss*blue.list[k].credit[j]*fk.list[c].credit[j];
        }
        return credit;
    }
};

// Directly enumerate ordered magnetic endpoints against the sparse cell calculation.
int check_source_cells(){
    Geometry g(64);
    g.sites.clear();
    for(int i=0;i<18;i++){
        int x=14+(i%7),y=22+((3*i)%9),z=18+((5*i)%13);
        g.sites.push_back({(z*64+y)*64+x,i%2,(i+1)/85.5});
    }
    std::vector<int> labels(g.volume);
    std::vector<double> mass(g.volume);
    Marks marks(g);
    for(int test=0;test<64;test++){
        std::vector<int> roots;
        for(size_t i=0;i<g.sites.size();i++){
            const auto site=g.sites[i];
            int k=(test&1)?int((i+test)%5):int((i*(test+1))%7);
            labels[site.id]=k;if(mass[k]==0)roots.push_back(k);
            mass[k]+=site.weight/2;
        }
        marks.build(roots,mass,labels);
        for(int k:roots)for(int j=0;j<meshes;j++){
            double expected=0;int h=g.width/divisions[j];
            for(auto a:g.sites)for(auto b:g.sites)if(labels[a.id]==k && labels[b.id]==k){
                int dx=std::abs((a.id%64)/h-(b.id%64)/h);
                int dy=std::abs((a.id/64%64)/h-(b.id/64%64)/h);
                int dz=std::abs((a.id/4096)/h-(b.id/4096)/h);
                if(std::max({dx,dy,dz})>=2)expected+=a.weight*b.weight/4;
            }
            if(std::abs(marks.list[marks.index[k]].credit[11+j]-expected)>1e-12)return 1;
        }
        for(int k:roots)mass[k]=0;
    }
    std::cout<<"checked magnetic endpoint sums on 64 partitions and three cell widths\n";
    return 0;
}

int main(int argc,char** argv){
    if(argc==2 && std::string(argv[1])=="check")return check_source_cells();
    if(argc!=5 && argc!=6)return 1;
    const bool ranks=argc==6 && std::string(argv[5])=="rank";
    if(argc==6 && !ranks)return 2;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),count=std::atoi(argv[4]);
    if(w<8||w>128||w%8||id<0||burn<0||count<1)return 2;
    Geometry g(w);Random seeds{0xc34db174597ULL+Bits(w)*52697+Bits(id)*157163};
    Chain a(g,g.edges,false,id%2,seeds()),b(g,g.edges,false,(id/2)%2,seeds());
    PairProbe probe(g,seeds());Credit credit(g);
    std::array<double,3+policies> sums{};
    std::array<double,13> rank_sums{};
    for(int step=-burn;step<count;step++){
        a.sweep(rate);b.sweep(rate);
        if(step<0)continue;
        PolicyMass score{};
        auto row=probe.observe(a,b,[&](const auto& p,const auto& bs,const auto& fs,const auto& contacts){
            if(!ranks){score=credit.evaluate(p,bs,fs,contacts);return;}
            std::vector<double> fourth;
            for(int k:bs){double a=p.blue_mass[k]*p.blue_mass[k];fourth.push_back(a*a);}
            std::sort(fourth.begin(),fourth.end(),std::greater<double>());
            double tail=0;
            for(int i=int(fourth.size())-1;i>=0;i--){
                tail+=fourth[i];
                for(int j=0;j<5;j++)if(i==(1<<j))rank_sums[8+j]+=tail;
            }
            rank_sums[7]+=tail;
        });
        if(ranks){
            rank_sums[0]+=row[0];rank_sums[1]+=row[1];rank_sums[2]+=row[4];
            rank_sums[3]+=row[0]*row[0];rank_sums[4]+=row[0]*row[6];
            rank_sums[5]+=row[5]-row[4];rank_sums[6]+=row[2];
            continue;
        }
        if(std::abs(row[4]-score[0])>1e-10)std::abort();
        sums[0]+=row[0];sums[1]+=row[1];sums[2]+=row[4];
        for(int j=0;j<policies;j++)sums[3+j]+=score[j];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    if(ranks){for(double v:rank_sums)std::cout<<' '<<v;}
    else for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}

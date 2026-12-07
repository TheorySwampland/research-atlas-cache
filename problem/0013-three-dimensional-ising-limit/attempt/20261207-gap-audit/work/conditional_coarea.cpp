#include <limits>
// W chain warmup sweeps. Both independent ordinary FK graphs retain their physical law.
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"
#undef ROOT_FRAGMENT_NO_MAIN
#include <unordered_map>

using Cell = std::pair<int,int>;
using Weight = long double;
constexpr size_t trace_limit = 32;

struct CutDistance {
    vector<int> first,next,root;
    vector<std::array<int,3>> coordinates;
    explicit CutDistance(int w):first(2*w*w*w),next(2*w*w*w),root(2*w*w*w),coordinates(2*w*w*w){
        for(int u=0;u<int(root.size());++u)coordinates[u]={u%w,(u/w)%w,u/(w*w)};
    }
    void reset(const vector<int>& common){
        root=common;std::fill(first.begin(),first.end(),-1);
        for(int u=0;u<int(root.size());++u){int d=root[u];next[u]=first[d];first[d]=u;}
    }
    int distance(int d,int x)const{
        int smallest=std::numeric_limits<int>::max();
        for(int z=first[d];z!=-1;z=next[z]){
            int distance=0;
            for(int j=0;j<3;++j)distance+=std::abs(coordinates[z][j]-coordinates[x][j]);
            smallest=std::min(smallest,distance);
        }
        return smallest;
    }
};
struct Colour {
    Sample fk;
    vector<int> head,to,nxt,tin,tout,low,parent,in_edge,scan,first_cut,next_cut,stack;
    vector<int> support_count,sub_count,cluster_count;
    vector<Weight> own,sub,cluster_mass,cut_weight;
    std::unordered_map<int,vector<int>> terminals;
    std::unordered_map<int,vector<Site>> physical_terminals;
    int n;
    Colour(int w,Bits seed,bool cold): fk(w,2*w-1,1,false,.221654626,seed,cold),
        head(fk.size),tin(fk.size),tout(fk.size),low(fk.size),parent(fk.size),in_edge(fk.size),
        scan(fk.size),first_cut(fk.size),next_cut(fk.size),support_count(fk.size),sub_count(fk.size),
        cluster_count(fk.size),own(fk.size),sub(fk.size),cluster_mass(fk.size),cut_weight(fk.size),n(fk.size) {}
    Weight build(const vector<int>& common,const vector<Site>& sites){
        terminals.clear();physical_terminals.clear();to.clear();nxt.clear();stack.clear();
        std::fill(own.begin(),own.end(),0);std::fill(support_count.begin(),support_count.end(),0);
        std::fill(cluster_count.begin(),cluster_count.end(),0);std::fill(cluster_mass.begin(),cluster_mass.end(),0);
        std::fill(tin.begin(),tin.end(),0);std::fill(head.begin(),head.end(),-1);
        std::fill(first_cut.begin(),first_cut.end(),-1);std::fill(cut_weight.begin(),cut_weight.end(),0);
        for(auto s:sites){
            int k=fk.fk.root(s.v),d=common[s.v];physical_terminals[k].push_back(s);
            if(!support_count[d])terminals[k].push_back(d);
            ++support_count[d];++cluster_count[k];own[d]+=s.weight;cluster_mass[k]+=s.weight;
        }
        auto add=[&](int u,int v){nxt.push_back(head[u]);to.push_back(v);head[u]=int(to.size())-1;};
        for(size_t e=0;e<fk.edges.size();++e)if(fk.open[e]){
            auto [u,v]=fk.edges[e];int d=common[u],f=common[v];
            if(d==f||!cluster_count[fk.fk.root(u)])continue;
            add(d,f);add(f,d);
        }
        int timer=0;Weight q=0;
        for(const auto& entry:terminals){
            int k=entry.first,root=entry.second[0];
            q+=cluster_mass[k]*cluster_mass[k];
            auto enter=[&](int v,int p,int edge){
                tin[v]=low[v]=++timer;parent[v]=p;in_edge[v]=edge;scan[v]=head[v];
                sub[v]=own[v];sub_count[v]=support_count[v];stack.push_back(v);
            };
            enter(root,-1,-1);
            while(!stack.empty()){
                int u=stack.back();
                if(scan[u]!=-1){
                    int a=scan[u],v=to[a];scan[u]=nxt[a];
                    if(a==in_edge[u])continue;
                    if(tin[v])low[u]=std::min(low[u],tin[v]);else enter(v,u,a^1);
                    continue;
                }
                tout[u]=timer;stack.pop_back();int p=parent[u];
                if(p!=-1){
                    low[p]=std::min(low[p],low[u]);sub[p]+=sub[u];sub_count[p]+=sub_count[u];
                    if(low[u]>=tin[p]){next_cut[u]=first_cut[p];first_cut[p]=u;}
                }
                Weight mass_seen=0,a=0;int count=support_count[u];
                for(int v=first_cut[u];v!=-1;v=next_cut[v]){
                    a+=2*mass_seen*sub[v];mass_seen+=sub[v];count+=sub_count[v];
                }
                if(count<cluster_count[k])a+=2*mass_seen*(cluster_mass[k]-own[u]-mass_seen);
                cut_weight[u]=a;
            }
        }
        return q;
    }
    // ID 0 means the queried component contains this endpoint. ID -1 is the remainder.
    int branch(int d,int x)const{
        if(d==x)return 0;
        for(int child=first_cut[d];child!=-1;child=next_cut[child])
            if(tin[child]<=tin[x] && tin[x]<=tout[child])return 1+child;
        return -1;
    }
    Weight away(int k,int d,int e)const{
        int b=branch(d,e);
        if(b>0)return std::max(Weight(0),cluster_mass[k]-own[d]-sub[b-1]);
        Weight sum=0;
        for(int child=first_cut[d];child!=-1;child=next_cut[child])sum+=sub[child];
        return sum;
    }
    std::unordered_map<Bits,Weight> hist(int k,const vector<int>& cuts,
                                          const CutDistance* distance=nullptr,int radius=0) const {
        std::map<vector<int>,Weight> types;
        if(distance){
            for(auto s:physical_terminals.at(k)){
                vector<int> id;id.reserve(cuts.size());
                for(int d:cuts){
                    int b=branch(d,distance->root[s.v]);
                    if(b && distance->distance(d,s.v)<radius)b=0;
                    id.push_back(b);
                }
                types[id]+=s.weight;
            }
        } else for(int x:terminals.at(k)){
            vector<int> id; id.reserve(cuts.size());
            for(int d:cuts)id.push_back(branch(d,x));
            types[id]+=own[x];
        }
        std::unordered_map<Bits,Weight> out;
        for(auto i=types.begin();i!=types.end();++i)for(auto j=types.begin();j!=i;++j){
            Bits mask=0;
            for(size_t c=0;c<cuts.size();++c)
                if(i->first[c]&&j->first[c]&&i->first[c]!=j->first[c])mask|=Bits(1)<<c;
            if(mask)out[mask]+=2*i->second*j->second;
        }
        return out;
    }
};

struct Result { Weight first=0,second=0,cauchy=0,traced=0,upper=0,lower=0,top=0; };
Weight union_weight(const Colour& a,const Colour& b,Cell k,const vector<int>& cuts,
                    const CutDistance* distance=nullptr,int radius=0){
    auto mask1=a.hist(k.first,cuts,distance,radius),mask2=b.hist(k.second,cuts,distance,radius);
    Weight event=0;
    for(auto [x,wx]:mask1)for(auto [y,wy]:mask2)if(x&y)event+=wx*wy;
    return event;
}
void integrate(Result& total,const Colour& a,const Colour& b,Cell k,
               vector<int> cuts,const CutDistance* distance=nullptr,
               std::array<Weight,8>* distance_sums=nullptr){
    if(cuts.empty())return;
    auto gain=[&](int d){return a.cut_weight[d]*b.cut_weight[d];};
    std::sort(cuts.begin(),cuts.end(),[&](int x,int y){
        Weight gx=gain(x),gy=gain(y); return gx==gy?x<y:gx>gy;
    });
    Weight first=0,second=0,tail=0;
    for(size_t i=0;i<cuts.size();++i){
        int d=cuts[i];Weight g=gain(d); first+=g;second+=g;if(i>=trace_limit)tail+=g;
        for(size_t j=0;j<i;++j){
            int e=cuts[j];
            Weight aa=2*a.away(k.first,d,e)*a.away(k.first,e,d);
            Weight bb=2*b.away(k.second,d,e)*b.away(k.second,e,d);
            second+=2*aa*bb;
        }
    }
    if(cuts.size()>trace_limit)cuts.resize(trace_limit);
    Weight event=union_weight(a,b,k,cuts);
    if(distance){
        Weight previous=event;
        for(int j=0;j<4;++j){
            int divisor=32>>j;
            int radius=(a.fk.width+divisor-1)/divisor;
            Weight hit=union_weight(a,b,k,cuts,distance,radius);
            if(hit>previous+1e-14L)std::abort();
            (*distance_sums)[2*j]+=hit;(*distance_sums)[2*j+1]+=std::min(hit+tail,event+tail);
            previous=hit;
        }
    }
    Weight cauchy=first*first/second;
    Weight upper=std::min(first,event+tail);
    if(cauchy>upper+1e-14L || event>upper+1e-14L)std::abort();
    total.first+=first;total.second+=second;total.cauchy+=cauchy;total.traced+=event;
    total.upper+=upper;total.lower+=std::max(cauchy,event);total.top+=gain(cuts.front());
}

#ifndef CONDITIONAL_COAREA_NO_MAIN
int main(int argc,char**argv){
    if(argc!=5&&argc!=6)return 1;
    bool distances=argc==6&&std::string(argv[5])=="distance";if(argc==6&&!distances)return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w>96||w%8||chain<0||warm<0||steps<1)return 1;
    auto windows_two=windows(w,2*w);vector<Site> f;
    for(const auto& window:windows_two)for(auto s:window)f.push_back({s.v,.5*s.weight});
    Bits seed=0x731b6549c21ULL+Bits(w)*0x751f+Bits(chain)*0x15f9d;
    Colour a(w,seed^0x7192b13ULL,chain%2==0),b(w,seed^0xf16a31ULL,chain%2!=0);
    int n=a.n;Components common_graph(n);vector<int> common(n);
    vector<unsigned char> outside(n),slab(n);
    for(int i=0;i<warm;++i){a.fk.sweep();b.fk.sweep();}
    // Each layout: first, second, cell Cauchy, top-32 union, upper, strongest lower,
    // one chosen component per cell, graph Cauchy.
    std::array<std::array<Weight,8>,3> sums{};
    std::array<Weight,8> distance_sums{};std::unique_ptr<CutDistance> dist;
    if(distances)dist=std::make_unique<CutDistance>(w);
    Weight qa=0,qb=0,h=0,h2=0;int maximum=0;
    for(int i=0;i<steps;++i){
        a.fk.sweep();b.fk.sweep();common_graph.reset();
        for(size_t e=0;e<a.fk.edges.size();++e)if(a.fk.open[e]&&b.fk.open[e]){
            auto [u,v]=a.fk.edges[e];common_graph.join(u,v);
        }
        std::fill(slab.begin(),slab.end(),1);std::fill(outside.begin(),outside.end(),1);
        for(int u=0;u<n;++u){
            common[u]=common_graph.root(u);int z=u/(w*w);
            if(z<7*w/8||z>=9*w/8)slab[common[u]]=0;
        }
        for(auto s:f)outside[common[s.v]]=0;
        Weight q1=a.build(common,f),q2=b.build(common,f);
        qa+=q1;qb+=q2;h+=q1*q2;h2+=q1*q1*q2*q2;
        std::map<Cell,vector<int>> cells;
        for(int d=0;d<n;++d)if(a.cut_weight[d]>0&&b.cut_weight[d]>0)
            cells[{a.fk.fk.root(d),b.fk.fk.root(d)}].push_back(d);
        std::array<Result,3> result{};
        if(dist)dist->reset(common);
        for(auto& [k,ds]:cells){
            maximum=std::max(maximum,int(ds.size()));integrate(result[0],a,b,k,ds,dist.get(),&distance_sums);
            vector<int> ext,mid;
            for(int d:ds){if(outside[d])ext.push_back(d);if(slab[d])mid.push_back(d);}
            integrate(result[1],a,b,k,std::move(ext));integrate(result[2],a,b,k,std::move(mid));
        }
        for(int r=0;r<3;++r){
            const auto& v=result[r];auto& s=sums[r];
            s[0]+=v.first;s[1]+=v.second;s[2]+=v.cauchy;s[3]+=v.traced;s[4]+=v.upper;
            s[5]+=v.lower;s[6]+=v.top;if(v.second>0)s[7]+=v.first*v.first/v.second;
        }
    }
    std::cout<<w<<'\t'<<chain<<'\t'<<warm<<'\t'<<steps<<std::setprecision(16)
             <<'\t'<<qa<<'\t'<<qb<<'\t'<<h<<'\t'<<h2<<'\t'<<maximum;
    for(auto& s:sums)for(Weight x:s)std::cout<<'\t'<<x;
    if(dist)for(Weight x:distance_sums)std::cout<<'\t'<<x;
    std::cout<<'\n';
}
#endif

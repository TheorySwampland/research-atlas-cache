// Independent paired-sector evaluation of the erased-record certified-MAP contribution.
#define FIVE_BOX_DECODER_NO_MAIN
#include "five_box_decoder.cpp"

struct Assignment {int first, second, partner;double weight;};
array<int,4> pairing(int j){
    array<int,4> p{0,j,0,0};int index=2;
    for(int k=1;k<4;++k)if(k!=j)p[index++]=k;
    return p;
}

// Six disjoint matchings cover all nearest-neighbour bonds. Contracting one
// whole matching preserves connectivity outside every one of its disjoint pairs.
struct DoubleGate {
    struct EdgeInfo {int u,v,global,direction,parity;};
    vector<int> id;
    vector<char> in_domain;
    explicit DoubleGate(int n,const vector<int>& domain):id(n),in_domain(n,0){
        for(int v:domain)in_domain[v]=1;
    }
    array<int,4> score(const Pool& g,const Gate& single,const array<int,4>& ends,int w){
        array<int,4> price{};
        int n=single.reached.size();
        vector<EdgeInfo> edges;
        for(int i=0;i<n;++i)id[single.reached[i]]=i;
        for(int i=0;i<n;++i){
            int u=single.reached[i];
            for(int j=0;j<g.deg[u];++j){
                int e=g.adj[u][j];if(!g.cap[e])continue;
                auto [a,b]=g.edges[e];if(a!=u)continue;
                int axis=(b-a==1)?0:(b-a==w?1:2);
                edges.push_back({i,id[b],e,axis,xyz(a,w)[axis]&1});
            }
        }
        for(int family=0;family<6;++family){
            vector<int> representative(n);std::iota(representative.begin(),representative.end(),0);
            vector<std::pair<int,int>> candidates;
            for(const auto& e:edges){
                if(2*e.direction+e.parity!=family)continue;
                if(!in_domain[single.reached[e.u]]||!in_domain[single.reached[e.v]])continue;
                representative[e.v]=e.u;
                candidates.emplace_back(e.u,g.cap[e.global]);
            }
            if(candidates.empty())continue;
            vector<int> head(n,-1),to,next;
            auto arc=[&](int a,int b){next.push_back(head[a]);to.push_back(b);head[a]=int(to.size())-1;};
            for(const auto& e:edges){
                int a=representative[e.u],b=representative[e.v];if(a==b)continue;
                arc(a,b);arc(b,a);
            }
            vector<int> seen(n),low(n),parent(n,-1),sub(n),accounted(n),forbidden(n),cursor=head;
            for(int j=0;j<4;++j)sub[representative[id[ends[j]]]]|=1<<j;
            auto cancel=[](int subset){
                int out=0;
                for(int j=1;j<4;++j){
                    int pair=1|(1<<j),opposite=15^pair;
                    if((subset&pair)==pair||(subset&opposite)==opposite)out|=1<<j;
                }
                return out;
            };
            int root=representative[id[ends[0]]],time=1;
            vector<int> stack{root};seen[root]=low[root]=1;
            while(!stack.empty()){
                int u=stack.back(),e=cursor[u];
                if(e<0){
                    stack.pop_back();int p=parent[u];
                    if(p>=0){
                        if(low[u]>=seen[p]){accounted[p]|=sub[u];forbidden[p]|=cancel(sub[u]);}
                        low[p]=std::min(low[p],low[u]);sub[p]|=sub[u];
                    }
                    continue;
                }
                cursor[u]=next[e];int v=to[e];if(v==parent[u])continue;
                if(seen[v]){low[u]=std::min(low[u],seen[v]);continue;}
                seen[v]=low[v]=++time;parent[v]=u;stack.push_back(v);
            }
            for(auto [u,m]:candidates){
                int bad=forbidden[u]|cancel(15^accounted[u]);
                for(int j=1;j<4;++j)if(!(bad&(1<<j)))price[j]=std::max(price[j],m>=3?8:5);
            }
        }
        return price;
    }
};

int check_matching_contraction(){
    Sample sample(2,1,1,false,.221654626,1,true);
    Pool graph(sample);Gate single(sample.size);
    array<int,4> ends{0,1,2,3};vector<int> domain{4,5,6,7};
    DoubleGate big(sample.size,domain);int reports=0;
    for(int mask=0;mask<(1<<int(sample.edges.size()));++mask){
        Components all(sample.size);
        for(size_t e=0;e<sample.edges.size();++e){
            graph.cap[e]=(mask&(1<<e))?1+e%4:0;
            if(graph.cap[e]){auto [a,b]=sample.edges[e];all.join(a,b);}
        }
        bool connected=true;for(int a:ends)connected&=all.root(a)==all.root(ends[0]);
        if(!connected)continue;
        ++reports;
        single.label(graph,ends);auto fast=big.score(graph,single,ends,2);
        array<int,4> slow{};
        for(size_t f=0;f<sample.edges.size();++f){
            auto [u,v]=sample.edges[f];if(!graph.cap[f]||u<4||v<4)continue;
            Components left(sample.size);
            for(size_t e=0;e<sample.edges.size();++e){
                auto [a,b]=sample.edges[e];
                if(graph.cap[e]&&a!=u&&a!=v&&b!=u&&b!=v)left.join(a,b);
            }
            for(int j=1;j<4;++j){
                auto p=pairing(j);
                if(left.root(p[0])!=left.root(p[1])&&left.root(p[2])!=left.root(p[3]))
                    slow[j]=std::max(slow[j],graph.cap[f]>=3?8:5);
            }
        }
        if(fast!=slow)std::abort();
    }
    std::cout<<"PASS: checked all 4096 cube supports, including "<<reports<<" with connected terminals.\n";
    return 0;
}

int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="check")return check_matching_contraction();
    if(argc!=5&&argc!=6)return 1;
    bool extra=argc==6&&std::string(argv[5])=="two";
    if(argc==6&&!extra)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    std::mt19937_64 rng(0x78abcd221ULL+Bits(w)*491459+Bits(id)*738211);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,.221654626,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);Gate gate(n);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    DoubleGate two(n,domain);std::mt19937_64 unit_rng(0xb59e61173ULL+Bits(id)*978191+Bits(w)*314159);
    array<double,4> rescue{};
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));vector<double> full(n);
    array<double,11> sums{};vector<unsigned char> occupied;
    for(int iter=-warm;iter<steps;++iter){
        for(auto& l:layers)l.sweep();if(iter<0)continue;
        double g=0;double leg[4][4][4]={};
        for(int i=0;i<4;++i){
            std::fill(full.begin(),full.end(),0.);
            std::fill(mass[i].begin(),mass[i].end(),array<double,4>{});
            for(auto a:f){int r=layers[i].fk.root(a.v);g+=a.weight*(2*full[r]+a.weight)/4;full[r]+=a.weight;}
            for(int j=0;j<4;++j)for(auto a:ports[j])mass[i][layers[i].fk.root(a.v)][j]+=a.weight;
            for(int j=0;j<4;++j)for(auto a:ports[j]){
                int r=layers[i].fk.root(a.v);
                for(int k=j+1;k<4;++k)leg[i][j][k]+=a.weight*mass[i][r][k];
            }
        }
        sums[0]+=g;double H=0;vector<Assignment> choices;
        for(int i=0;i<4;++i)for(int j=0;j<4;++j)if(i!=j)for(int k=1;k<4;++k){
            auto pa=pairing(k);
            double q=leg[i][0][k]*leg[j][pa[2]][pa[3]]/12.;
            if(q){H+=q;choices.push_back({i,j,k,q});}
        }
        sums[1]+=H;sums[2]+=H*H;if(H==0)continue;
        double draw=uniform()*H;Assignment choice=choices.back();
        for(auto c:choices){draw-=c.weight;if(draw<=0){choice=c;break;}}
        array<int,4> ends{};auto pa=pairing(choice.partner);
        merged.reset();std::fill(graph.cap.begin(),graph.cap.end(),0);
        for(int i=0;i<4;++i){
            int x=-1,y=-1;
            if(i==choice.first||i==choice.second){
                int h=i==choice.first?0:2,j=pa[h],k=pa[h+1];
                draw=uniform()*leg[i][j][k];
                for(auto a:ports[j]){
                    double term=a.weight*mass[i][layers[i].fk.root(a.v)][k];
                    if(!term)continue;
                    x=a.v;draw-=term;if(draw<=0)break;
                }
                int r=layers[i].fk.root(x);draw=uniform()*mass[i][r][k];
                for(auto a:ports[k])if(layers[i].fk.root(a.v)==r){y=a.v;draw-=a.weight;if(draw<=0)break;}
                ends[j]=x;ends[k]=y;
            }
            layers[i].add_current(merged,x,y,&occupied);
            for(size_t e=0;e<occupied.size();++e)if(occupied[e]){
                if(extra)graph.cap[e]+=positive_units(.221654626,layers[i].odd[e],std::generate_canonical<double,53>(unit_rng));
                else graph.cap[e]=1;
            }
        }
        bool joined=true;for(int a:ends)joined&=merged.root(a)==merged.root(ends[0]);
        if(!joined)continue;
        sums[3]+=H;
        gate.label(graph,ends);
        int markup=0;
        for(int u:domain)if(gate.seen[u])markup|=gate.mask[u];
        // Disconnected reports have a forbidden matching and zero common overlap.
        // On the remaining gate-free reports exclude the longest matched pair sum.
        sums[9]+=H/3;
        if(!markup){
            if(extra){
                auto price=two.score(graph,gate,ends,w);
                int best=*std::max_element(price.begin()+1,price.end());
                if(best){
                    rescue[0]+=H;
                    int nt=std::count(price.begin()+1,price.end(),best);
                    if(price[choice.partner]==best){
                        double q=H*(best/10.)/nt;
                        rescue[1]+=q;rescue[2]+=q*q;
                        if(best==8)rescue[3]+=q;
                    }
                }
            }
            int distances[4][4]={};
            std::fill(graph.total_distance.begin(),graph.total_distance.end(),0);
            for(int j=0;j<4;++j){
                graph.distances_from(ends[j]);
                for(int k=0;k<4;++k)distances[j][k]=graph.distances[ends[k]];
            }
            int maximum=-1,ties=0,observed=0;
            for(int k=1;k<4;++k){
                auto q=pairing(k);
                int score=distances[0][k]+distances[q[2]][q[3]];
                if(score>maximum){maximum=score;ties=0;}
                if(score==maximum)++ties;
                if(choice.partner==k)observed=score;
            }
            if(observed==maximum)sums[10]+=H/ties;
            continue;
        }
        sums[4]+=H;
        // Every matching crossed by any gate has the same fully saturated count C_pi.
        // Dividing by the number of admissible matchings integrates the gate sector exactly.
        int eligible=0;
        for(int k=1;k<4;++k)eligible+=bool(markup & ~(1<<k));
        if(markup & ~(1<<choice.partner)){
            double q=H/eligible;sums[5]+=q;sums[6]+=q*q;sums[10]+=q;
        }
        int canonical=1;while(!(markup & ~(1<<canonical)))++canonical;
        if(canonical==choice.partner)sums[7]+=H;
        sums[8]+=H*eligible;
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<warm<<' '<<steps;
    for(double a:sums)std::cout<<' '<<a;
    if(extra)for(double a:rescue)std::cout<<' '<<a;
    std::cout<<'\n';
}

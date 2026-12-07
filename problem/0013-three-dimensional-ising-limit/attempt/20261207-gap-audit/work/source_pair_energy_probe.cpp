// Direct source-root encounters and exact dyadic pair counts on the original five boxes.
// Reuses the earlier integer sampler. The renamed driver is never called.
#include <algorithm>
#include <array>
#include <climits>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <deque>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <numeric>
#include <random>
#include <string>
#include <utility>
#include <vector>
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
namespace origin_intensity {
#include "origin_intensity_probe.cpp"
}
#pragma GCC diagnostic pop
using namespace origin_intensity;

using Location=std::array<int,3>;
struct Bounds {
    Location lo,hi;
    static Bounds point(Location p){return {p,p};}
    void add(Location p){for(int j=0;j<3;++j){lo[j]=std::min(lo[j],p[j]);hi[j]=std::max(hi[j],p[j]);}}
};
int box_gap(const Bounds& a,const Bounds& b){
    int z=0;for(int j=0;j<3;++j)z=std::max(z,std::max(a.lo[j]-b.hi[j],b.lo[j]-a.hi[j]));return z;
}
int box_span(const Bounds& a,const Bounds& b){
    int z=0;for(int j=0;j<3;++j)z=std::max(z,std::max(a.hi[j]-b.lo[j],b.hi[j]-a.lo[j]));return z;
}
int max_gap_to_box(const Bounds& a,const Bounds& d){
    int z=0;for(int j=0;j<3;++j)z=std::max(z,std::max(d.lo[j]-a.lo[j],a.hi[j]-d.hi[j]));return z;
}
int bucket(int d){
    // Bucket 0 is exact intersection in D, then thresholds 1,2,4,...,128.
    if(d<=1)return d;
    return 2+31-__builtin_clz(unsigned(d-1));
}
struct Cloud {
    struct Node {int begin,end,left,right;Bounds box;};
    vector<Location> p;vector<Node> nodes;
    explicit Cloud(vector<Location> positions):p(std::move(positions)){build(0,p.size());}
    int build(int from,int to){
        Bounds bb=Bounds::point(p[from]);for(int i=from+1;i<to;++i)bb.add(p[i]);
        int here=nodes.size();nodes.push_back({from,to,-1,-1,bb});
        if(to-from<=12)return here;
        int dim=0;for(int j=1;j<3;++j)if(bb.hi[j]-bb.lo[j]>bb.hi[dim]-bb.lo[dim])dim=j;
        int mid=(from+to)/2;
        std::nth_element(p.begin()+from,p.begin()+mid,p.begin()+to,
                         [dim](const Location& a,const Location& b){return a[dim]<b[dim];});
        int a=build(from,mid),b=build(mid,to);nodes[here].left=a;nodes[here].right=b;return here;
    }
};
int nearest(const Cloud& a,int i,Location y,int best){
    const auto& node=a.nodes[i];Bounds point=Bounds::point(y);
    if(box_gap(node.box,point)>=best)return best;
    if(node.left<0){
        for(int v=node.begin;v<node.end;++v)best=std::min(best,dist_inf(a.p[v],y));
        return best;
    }
    int first=node.left,next=node.right;
    if(box_gap(a.nodes[first].box,point)>box_gap(a.nodes[next].box,point))std::swap(first,next);
    return nearest(a,next,y,nearest(a,first,y,best));
}
using Histogram=std::array<long long,9>;
void pair_hist(const Cloud& a,int i,const Cloud& b,int j,const Bounds& d,Histogram& out){
    const auto& u=a.nodes[i];const auto& v=b.nodes[j];
    int lo=std::max({box_gap(u.box,v.box),box_gap(u.box,d),box_gap(v.box,d)});
    int hi=std::max({box_span(u.box,v.box),max_gap_to_box(u.box,d),max_gap_to_box(v.box,d)});
    if(bucket(lo)==bucket(hi)){
        out[bucket(lo)]+=static_cast<long long>(u.end-u.begin)*(v.end-v.begin);return;
    }
    if(u.left<0&&v.left<0){
        for(int x=u.begin;x<u.end;++x){
            auto xx=Bounds::point(a.p[x]);int dx=box_gap(xx,d);
            for(int y=v.begin;y<v.end;++y){
                auto yy=Bounds::point(b.p[y]);
                int r=std::max({dx,box_gap(yy,d),dist_inf(a.p[x],b.p[y])});++out[bucket(r)];
            }
        }
    }else if(u.left>=0&&(v.left<0||u.end-u.begin>=v.end-v.begin)){
        pair_hist(a,u.left,b,j,d,out);pair_hist(a,u.right,b,j,d,out);
    }else{pair_hist(a,i,b,v.left,d,out);pair_hist(a,i,b,v.right,d,out);}
}

struct BarePair:Analyzer {
    static constexpr int fields=66;
    bool shell_only=false;
    BarePair(Pool& g,int w,int id):Analyzer(g,w,id){}
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x0){
        auto g=compress(domain,ends[0]);int n=g.adj.size(),x=local[x0];
        array<int,4> t;for(int i=0;i<4;++i)t[i]=local[ends[i]];
        Blocks blocks(g,t);vector<char> same_block(n);
        for(int bn:blocks.tree[x])if(bn>=n){
            int marked=0;bool median=true;
            // Blocks.nodes form a block-cut tree; a block is median when each branch has <=2 labels.
            vector<char> used(blocks.tree.size());used[bn]=1;
            for(int z:blocks.tree[bn]){
                int count=0;vector<int> queue{z};used[z]=1;
                for(size_t k=0;k<queue.size();++k){int u=queue[k];
                    for(int a:t)count+=u==a;
                    for(int v:blocks.tree[u])if(!used[v]){used[v]=1;queue.push_back(v);}
                }
                median&=count<=2;marked+=count;
            }
            if(marked!=4)std::abort();
            if(median)for(int z:blocks.tree[bn])same_block[z]=1;
        }
        vector<int> subtree(blocks.tree.size());
        for(int a:t)++subtree[a];
        for(auto it=blocks.order.rbegin();it!=blocks.order.rend();++it)
            if(blocks.parent[*it]>=0)subtree[blocks.parent[*it]]+=subtree[*it];
        int chosen=-1,score=-1;
        for(int u=n;u<(int)blocks.tree.size();++u){
            int largest=4-subtree[u],inside=0;
            for(int v:blocks.tree[u]){
                if(blocks.parent[v]==u)largest=std::max(largest,subtree[v]);
                inside+=g.in_domain[v];
            }
            if(largest<=2&&inside>score){chosen=u;score=inside;}
        }
        vector<char> major(n);
        if(chosen>=0)for(int v:blocks.tree[chosen])major[v]=1;
        // A median path may consist of a single site.
        if(chosen<0)for(int v=0;v<n;++v)if(blocks.median[v]){major[v]=1;break;}
        vector<Location> loc(n);for(int i=0;i<n;++i)loc[i]=xyz(previous[i],w);
        Bounds d=Bounds::point(xyz(domain.front(),w));for(int v:domain)d.add(xyz(v,w));
        vector<double> out(fields);
        for(int j=1;j<=3;++j){
            int mask=1|(1<<j),k0=j==1?2:1,l=6-j-k0;
            PairedGroup r(g,mask,t[0],t[j]),b(g,15^mask,t[k0],t[l]);
            Components red(n),blue(n),both(n);
            for(int e=0;e<int(g.edges.size());++e){auto [u,v]=g.edges[e];
                if(r.cap[e])red.join(u,v);if(b.cap[e])blue.join(u,v);}
            int rr=red.root(t[0]),bb=blue.root(t[k0]),N=0;
            vector<char> old(n);
            for(int v=0;v<n;++v)if(g.in_domain[v]&&red.root(v)==rr&&blue.root(v)==bb){old[v]=1;++N;}
            if(N<1)std::abort();
            vector<char> ro,bo;vector<int> rp,bp;
            for(int m=0;m<8;++m){
                r.draw(aux,ro,rp);b.draw(aux,bo,bp);red.reset();blue.reset();both.reset();
                for(int e=0;e<int(g.edges.size());++e){auto [u,v]=g.edges[e];
                    if(ro[e])red.join(u,v);if(bo[e])blue.join(u,v);
                    if(ro[e]||bo[e])both.join(u,v);
                }
                if(both.root(t[0])!=both.root(t[k0]))continue;
                constexpr double step=1./24;out[0]+=step;out[1]+=2*step/N;
                rr=red.root(t[0]);bb=blue.root(t[k0]);
                int match=0,close=0,mid=0,same=0,far=0,far_same=0,dsingle=0,dr=0,db=0,neither=0,old_mid=0,n_major=0;
                bool xdirect=red.root(x)==rr&&blue.root(x)==bb;
                vector<Location> R,B,shared;
                for(int u=0;u<n;++u){
                    bool ra=red.root(u)==rr,ba=blue.root(u)==bb;
                    if(ra&&ba)++match;
                    if(g.in_domain[u]){
                        dr+=ra;db+=ba;
                        if(old[u]){old_mid+=blocks.median[u];dsingle+=ra!=ba;neither+=!ra&&!ba;}
                        if(ra&&ba){
                            ++close;n_major+=major[u];if(major[u])shared.push_back(loc[u]);mid+=blocks.median[u];same+=same_block[u];
                            bool f=dist_inf(loc[u],loc[x])>=(w+7)/8;far+=f;far_same+=f&&same_block[u];
                        }
                    }
                    if((m==0||m==4)&&ra)R.push_back(loc[u]);
                    if((m==0||m==4)&&ba)B.push_back(loc[u]);
                }
                if(!match)continue;
                out[2]+=step;out[3]+=step*(close>0);out[4]+=2*step*(close>0)/N;
                out[5]+=2*step*(xdirect?1./close:0.);
                out[38]+=step*n_major;out[39]+=step*xdirect*major[x];
                out[40]+=2.*step*(n_major>0)/N;
                out[41]+=2.*step*((xdirect&&major[x])?1./n_major:0.);
                // Average over the actual uniform root conditional on this paired output.
                for(const auto& origin:shared){
                    unsigned shells=0;int max_distance=0;
                    for(const auto& target:shared){
                        int d=dist_inf(origin,target);max_distance=std::max(max_distance,d);
                        if(d)shells|=1U<<(31-__builtin_clz(unsigned(d)));
                    }
                    int occupied=__builtin_popcount(shells);double a=step/N;
                    out[56]+=a;out[57]+=a*occupied;out[58]+=a*(occupied==0);
                    out[59]+=a*(occupied<=1);out[60]+=a*(occupied<=2);
                    out[61]+=a*(max_distance>=(w+7)/8);out[62]+=a*n_major;
                    out[63]+=a*(n_major<=4);out[64]+=a*(n_major<=8);
                    out[65]+=a*(max_distance>=2);
                }
                out[6]+=step*xdirect;
                out[7]+=step*close;out[8]+=step*mid;out[9]+=step*same;
                out[10]+=step*far;out[11]+=step*far_same;out[12]+=step*N;
                out[13]+=step*dsingle;out[14]+=step*neither;out[15]+=step*match;
                out[16]+=step*(close==1);out[17]+=step*(close>=8);out[18]+=step*old_mid;
                if(shell_only||(m!=0&&m!=4))continue;
                constexpr double f=1./6;
                Histogram hist{};size_t Rn=R.size(),Bn=B.size();
                Cloud tr(std::move(R)),tb(std::move(B));pair_hist(tr,0,tb,0,d,hist);
                array<int,3> raw{},old_near{};array<int,3> rad{1,2,4};
                int xd=std::max(nearest(tr,0,loc[x],5),nearest(tb,0,loc[x],5));
                for(int y:domain){
                    Location z=xyz(y,w);
                    int gap=std::max(nearest(tr,0,z,5),nearest(tb,0,z,5));
                    int vertex=local[y];
                    for(int q=0;q<3;++q)if(gap<=rad[q]){
                        ++raw[q];if(vertex>=0&&old[vertex])++old_near[q];
                    }
                }
                for(int q=0;q<3;++q){
                    out[42+q]+=f*raw[q];out[45+q]+=f*old_near[q];
                    out[48+q]+=2*f*(xd<=rad[q]?1./raw[q]:0.);
                    out[51+q]+=2*f*(old_near[q]>0)/N;
                }
                out[54]+=f*(xd<=1);out[55]+=f*(xd<=2);
                long long total=0;for(auto q:hist)total+=q;
                if(total!=static_cast<long long>(Rn)*Bn||hist[0]!=close)std::abort();
                double energy=0,peak=0;long long cumulative=0;
                out[19]+=f;out[20]+=f*Rn;out[21]+=f*Bn;
                for(int q=0;q<9;++q){
                    cumulative+=hist[q];
                    double factor=std::exp2(-2.6*std::max(0,q-1));
                    energy+=factor*hist[q];
                    if(q>0)peak=std::max(peak,factor*cumulative);
                    out[22+q]+=f*cumulative;
                }
                out[31]+=f*energy;out[32]+=f/(1+energy);
                out[33]+=f*peak;out[34]+=f*hist[0]/std::max(1.,energy);
                out[35]+=f*(energy<=16);out[36]+=f*(energy<=64);
                out[37]+=f*(energy<=256);
            }
        }
        return out;
    }
};
bool check_spatial_count() {
    std::mt19937 rng(793481);
    Bounds d{{14,19,15},{26,30,27}};
    for(int trial=0;trial<20;++trial) {
        vector<Location> a(13+trial),b(47-trial);
        auto draw=[&](){return Location{int(rng()%54),int(rng()%52),int(rng()%51)};};
        for(auto& u:a)u=draw();
        for(auto& v:b)v=draw();
        a[0]=b[0]=d.lo;
        Cloud first(a),second(b);
        Histogram measured{},direct{};
        pair_hist(first,0,second,0,d,measured);
        for(auto u:a) {
            int closest=INT_MAX;
            for(auto v:b) {
                int r=std::max({dist_inf(u,v),box_gap(Bounds::point(u),d),box_gap(Bounds::point(v),d)});
                int bin=0,threshold=0;
                while(threshold<r){threshold=threshold?2*threshold:1;++bin;}
                ++direct[bin];
                closest=std::min(closest,dist_inf(u,v));
            }
            if(nearest(second,0,u,INT_MAX)!=closest)return false;
        }
        if(direct!=measured)return false;
    }
    std::cout<<"20 nested box-pair histograms and nearest-site queries verified"<<'\n';
    return true;
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="check")return check_spatial_count()?0:1;
    if(argc!=5&&argc!=6)return 1;
    if(argc==6&&std::string(argv[5])!="--shell-only")return 2;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    double beta=.221654626;
    std::mt19937_64 rng(0xfa9cb2ee12ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,beta,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);BarePair analyze(graph,w,id);analyze.shell_only=argc==6;Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());vector<double> sums(3+BarePair::fields);int nonzero=0;
    vector<unsigned char> occupied;
    for(int iter=-warm;iter<steps;++iter){
        for(auto& l:layers)l.sweep();if(iter<0)continue;
        double g=0;
        for(int i=0;i<4;++i){
            std::fill(full.begin(),full.end(),0.);
            std::fill(mass[i].begin(),mass[i].end(),array<double,4>{});
            for(auto a:f){int r=layers[i].fk.root(a.v);g+=a.weight*(2*full[r]+a.weight)/4;full[r]+=a.weight;}
            for(int j=0;j<4;++j)for(auto a:ports[j])mass[i][layers[i].fk.root(a.v)][j]+=a.weight;
        }
        sums[0]+=g;
        auto by_perm=[&](int v,const array<int,4>& p){
            double h=1;for(int i=0;i<4;++i)h*=mass[i][layers[i].fk.root(v)][p[i]];return h;
        };
        double H=0;
        for(size_t j=0;j<domain.size();++j){weight[j]=0;for(auto& p:perms)weight[j]+=by_perm(domain[j],p);H+=weight[j];}
        sums[1]+=H;sums[2]+=H*H;if(H==0)continue;
        ++nonzero;double draw=uniform()*H;int x=-1;
        for(size_t j=0;j<domain.size();++j)if(weight[j]>0){x=domain[j];draw-=weight[j];if(draw<=0)break;}
        double hx=0;for(auto& p:perms)hx+=by_perm(x,p);
        draw=uniform()*hx;array<int,4> selected{};
        for(auto& p:perms)if(by_perm(x,p)>0){selected=p;draw-=by_perm(x,p);if(draw<=0)break;}
        array<int,4> ends{};merged.reset();std::fill(graph.cap.begin(),graph.cap.end(),0);analyze.reset();
        for(int i=0;i<4;++i){
            int j=selected[i],r=layers[i].fk.root(x);draw=uniform()*mass[i][r][j];
            for(auto a:ports[j])if(layers[i].fk.root(a.v)==r){ends[j]=a.v;draw-=a.weight;if(draw<=0)break;}
            layers[i].add_current(merged,x,ends[j],&occupied);
            for(size_t e=0;e<occupied.size();++e)if(occupied[e])
                {int units=positive_units(beta,layers[i].odd[e],uniform());
                    graph.cap[e]+=units;analyze.record(e,j,units);}
        }
        auto credits=analyze.read(ends,domain,w,x);
        for(size_t i=0;i<credits.size();++i)sums[i+3]+=H*credits[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<warm<<' '<<steps<<' '<<nonzero;
    for(double a:sums)std::cout<<' '<<a;std::cout<<'\n';
}


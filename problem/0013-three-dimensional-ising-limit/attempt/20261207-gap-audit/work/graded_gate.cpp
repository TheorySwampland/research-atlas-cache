// Native odd-source quotient and adaptive, conditioned nonempty repair layers.
#define main archived_fragment_main
#include "root_fragment_probe.cpp"
#undef main
#include <queue>

struct Route {
    int to, next;
};

struct GateNetwork {
    int n;
    double p, log_closed;
    vector<int> head, depth, queue, live, destinations, incoming;
    vector<std::uint64_t> hit_flag;
    vector<unsigned char> useful;
    vector<Route> arcs;
    std::uint64_t token=0;
    int source=-1, sink=-1, limit=0;
    std::vector<int> first_nodes;
    std::vector<double> prefix_failure, first_open;
    GateNetwork(int n_,double p_): n(n_),p(p_),log_closed(std::log1p(-p)),
        head(n_),depth(n_),hit_flag(n_),useful(n_) {}
    void link(int a,int b) {
        if(a==b)return;
        arcs.push_back({b,head[a]});head[a]=int(arcs.size())-1;
        arcs.push_back({a,head[b]});head[b]=int(arcs.size())-1;
    }
    void reset(int a,int b){
        source=a;sink=b;arcs.clear();std::fill(head.begin(),head.end(),-1);
    }
    double gate(int k) const {return -std::expm1(log_closed*k);}
    // Every path through one intermediate component, including direct parallel bonds.
    std::pair<double,double> short_routes() const {
        std::map<int,int> first, last;
        for(int e=head[source];e>=0;e=arcs[e].next)++first[arcs[e].to];
        for(int e=head[sink];e>=0;e=arcs[e].next)++last[arcs[e].to];
        const int direct=first[sink];
        double failure_log=direct*log_closed;
        for(auto [v,count]:first) {
            auto it=last.find(v);
            if(it!=last.end()) failure_log+=std::log1p(-gate(count)*gate(it->second));
        }
        return {gate(direct),-std::expm1(failure_log)};
    }
    // Distances in the graph with sink removed; the terminal may be reached from any layer.
    int prepare(int extra) {
        std::fill(depth.begin(),depth.end(),-1);std::fill(useful.begin(),useful.end(),0);
        queue.clear();queue.push_back(source);depth[source]=0;int shortest=n+1;
        for(size_t k=0;k<queue.size();++k) {
            int v=queue[k],d=depth[v];
            if(d>=shortest+extra)break;
            for(int e=head[v];e>=0;e=arcs[e].next){
                int u=arcs[e].to;
                if(u==sink){shortest=std::min(shortest,d+1);continue;}
                if(depth[u]<0){depth[u]=d+1;queue.push_back(u);}
            }
        }
        if(shortest>n)return 0;
        limit=shortest+extra;
        for(auto it=queue.rbegin();it!=queue.rend();++it){
            int v=*it,d=depth[v];if(d>=limit)continue;
            for(int e=head[v];e>=0;e=arcs[e].next) {
                int u=arcs[e].to;
                if((u==sink && d>=2)||(depth[u]==d+1 && u!=sink && useful[u])) {useful[v]=1;break;}
            }
        }
        first_nodes.clear();first_open.clear();prefix_failure.clear();
        std::map<int,int> first, last;
        for(int e=head[source];e>=0;e=arcs[e].next)++first[arcs[e].to];
        for(int e=head[sink];e>=0;e=arcs[e].next)++last[arcs[e].to];
        for(auto [v,m]:first)if(v!=sink && useful[v]) {
            double a=gate(m);
            // On failure of all one- and two-hop routes, distinct first nodes are independent.
            // Use closed probability in the numerator to remain accurate for wide gates.
            double c=std::exp(log_closed*last[v]);
            double den=(1-a)+a*c;
            if(den==0) continue; // Such a double gate has unconditional success probability one in floating point.
            double prob=a*c/den;
            if(prob>0) {first_nodes.push_back(v);first_open.push_back(prob);}
        }
        prefix_failure.assign(first_nodes.size()+1,0.0);
        for(int j=int(first_nodes.size())-1;j>=0;--j)
            prefix_failure[j]=std::log1p(-first_open[j])+prefix_failure[j+1];
        return shortest;
    }
    double traverse(std::mt19937_64& rng) {
        live.clear();
        if(first_nodes.empty()) return 0;
        double weight=-std::expm1(prefix_failure.front());bool hit=false;
        for(size_t j=0;j<first_nodes.size();++j){
            double q=hit?first_open[j]:first_open[j]/(-std::expm1(prefix_failure[j]));
            if(std::generate_canonical<double,53>(rng)<q) {live.push_back(first_nodes[j]);hit=true;}
        }
        if(!hit)std::abort();
        for(int j=1;j<limit;++j){
            destinations.clear();
            for(int v:live)for(int e=head[v];e>=0;e=arcs[e].next){
                int u=arcs[e].to;
                if((u==sink&&j>=2)||(u!=sink&&depth[u]==j+1&&useful[u]))destinations.push_back(u);
            }
            int remaining=int(destinations.size());
            if(remaining<=0)std::abort();
            double survival=gate(remaining);weight*=survival;
            // Inverse distribution of the first success, conditioned on at least one.
            double draw=std::generate_canonical<double,53>(rng);
            int first=std::min(remaining-1,int(std::log1p(-draw*survival)/log_closed));
            ++token;incoming.clear();
            for(int index=first;index<remaining;++index) {
                int u=destinations[index];
                if(index>first&&std::generate_canonical<double,53>(rng)>=p)continue;
                if(u==sink)return weight;
                if(hit_flag[u]!=token){hit_flag[u]=token;incoming.push_back(u);}
            }
            live.swap(incoming);
        }
        std::abort();
    }
};
#ifndef GRADED_GATE_CHECK
struct OneSource {
    Sample fk;WindowMass masses;std::mt19937_64 choice;vector<unsigned char> marked;int x=-1;
    OneSource(int w,int lev,Bits seed,Bits choose,bool cold):fk(w,lev-1,1,false,.221654626,seed,cold),masses(fk.volume),choice(choose),marked(fk.volume){}
    void sweep(const Points& sites){fk.sweep();masses.scan(fk.fk,sites);}
    void trace(const Points& sites,Components& all,int low,int high,int tag) {
        auto ends=masses.draw_pair(fk.fk,sites,choice);x=ends.first;
        // Keep FK/current random numbers identical to the native odd meeting experiment.
        Components unused(fk.volume);fk.add_current(unused,x,ends.second);
        if(tag>=0)unused.reset();
        for(size_t e=0;e<fk.edges.size();++e)if(fk.odd[e]){
            auto [u,v]=fk.edges[e];
            if(tag>=0)unused.join(u,v);
            if(u>=low&&u<high&&v>=low&&v<high)all.join(u,v);
        }
        if(tag>=0) {
            const int root=unused.root(x);
            for(int v=low;v<high;++v){marked[v]=unused.root(v)==root;if(marked[v])all.join(tag,v);}
        }
    }
};
// Each plane uses its own physical horizontal bonds to repair one deterministic shortest gap.
std::array<double,5> repair_planes(int width,const OneSource& a,const OneSource& b,double p) {
    const int area=width*width,last=9*width/8,first=7*width/8;
    vector<int> distance(area);
    double failure=1,failure_dyadic=1,one=0,bare=0,matched=0;
    for(int plane=first;plane<last;++plane) {
        int offset=plane*area;
        for(int i=0;i<area;++i)distance[i]=a.marked[offset+i]?0:3*width;
        for(int i=0;i<area;++i){
            if(i%width)distance[i]=std::min(distance[i],distance[i-1]+1);
            if(i>=width)distance[i]=std::min(distance[i],distance[i-width]+1);
        }
        for(int i=area-1;i>=0;--i){
            if(i%width<width-1)distance[i]=std::min(distance[i],distance[i+1]+1);
            if(i<area-width)distance[i]=std::min(distance[i],distance[i+width]+1);
        }
        int gap=3*width;
        for(int i=0;i<area;++i)if(b.marked[offset+i])gap=std::min(gap,distance[i]);
        if(gap>2*width)std::abort();
        const double chance=std::pow(p,gap);
        if(plane==width)one=chance;
        if(gap==0)bare=1;
        if(plane!=first) {
            int delta=plane-first;
            if((delta & (delta-1))==0)failure_dyadic*=1-chance;
        }else failure_dyadic*=1-chance;
        if(gap<=2)++matched;
        failure*=1-chance;
    }
    return {one,1-failure_dyadic,1-failure,bare,matched/(last-first)};
}
bool verify_gate() {
    GateNetwork test(6,0.25);
    test.reset(0,5);
    for(auto [u,v]:std::vector<Edge>{{0,5},{0,1},{0,1},{0,2},{1,5},{1,5},{1,3},{1,3},
                                     {2,3},{3,5},{3,5},{2,4},{4,5},{1,2}})test.link(u,v);
    const auto short_routes=test.short_routes();
    if(std::abs(short_routes.first-0.25)>1e-12 || std::abs(short_routes.second-403./1024)>1e-12)
        return false;
    test.prepare(2);
    std::mt19937_64 random(991719);double sum=0,square=0;
    const int draws=200000;
    for(int i=0;i<draws;++i){
        double x=short_routes.second+(1-short_routes.second)*test.traverse(random);
        sum+=x;square+=x*x;
    }
    double mean=sum/draws, err=std::sqrt((square/draws-mean*mean)/draws);
    std::cout<<std::setprecision(10)<<"14-edge directed reliability "<<mean
             <<" (sampling error "<<err<<"), exact "<<30285049./67108864<<'\n';
    if(std::abs(mean-30285049./67108864)>6*err) return false;
    GateNetwork chain(21,0.25);chain.reset(0,20);double product=1;
    for(int j=1;j<=20;++j){
        int n=std::ceil(2*std::log(j+1.)/(-std::log(.75)));
        for(int i=0;i<n;++i)chain.link(j-1,j);
        product*=chain.gate(n);
    }
    if(chain.prepare(2)!=20 || product<.5)return false;
    for(int i=0;i<100;++i)if(std::abs(chain.traverse(random)-product)>1e-12)return false;
    std::cout<<"20 consecutive adaptive gates: exact product "<<product<<'\n';
    return true;
}
int main(int argc,char**argv){
    if(argc==2 && std::string(argv[1])=="--self-check")return verify_gate()?0:2;
    if(argc!=7 && argc!=8)return 1;
    bool planes=argc==8 && std::string(argv[7])=="planes";
    bool middle=planes||(argc==8 && std::string(argv[7])=="middle");
    if(argc==8&&!middle)return 1;
    int w=std::stoi(argv[1]),c=std::stoi(argv[2]),warm=std::stoi(argv[3]),batches=std::stoi(argv[4]),steps=std::stoi(argv[5]),draws=std::stoi(argv[6]);
    if((w!=1&&w!=2&&(w<8||w%8||w>64))||c<0||warm<0||batches<1||steps<1||draws<1)return 1;
    if(middle && w<8)return 1;
    int levels=w==1?5:w==2?3:2*w;
    auto pts=windows(w,levels);Bits s=0x49d2c3116af2ULL+23057ULL*w+45523ULL*c;
    OneSource a(w,levels,s^0x81a27cff8a109ULL,s^0x72be73ff34ULL,c%2==0),b(w,levels,s^0x53403273bcaefULL,s^0x948fe5ec13ULL,c%2!=0);
    std::mt19937_64 rng(s^0xaba834ddbULL);
    int low=middle?(7*w/8)*w*w:0, high=middle?(9*w/8)*w*w:a.fk.volume;
    Components odds(a.fk.volume+2);GateNetwork graph(a.fk.volume+2,std::pow(std::tanh(.221654626),2));
    for(int i=0;i<warm;++i){a.fk.sweep();b.fk.sweep();}
    for(int batch=0;batch<batches;++batch){
        std::array<double,9> sum{};std::array<double,5> plane_sum{};
        for(int i=0;i<steps;++i){
            a.sweep(pts);b.sweep(pts);double h=a.masses.cross*b.masses.cross;
            sum[0]+=h;sum[1]+=h*h;if(h==0)continue;
            odds.reset();
            a.trace(pts,odds,low,high,middle?a.fk.volume:-1);
            b.trace(pts,odds,low,high,middle?a.fk.volume+1:-1);
            if(planes) {
                auto pay=repair_planes(w,a,b,graph.p);
                for(int j=0;j<5;++j)plane_sum[j]+=h*pay[j];
                continue;
            }
            int A=odds.root(middle?a.fk.volume:a.x),B=odds.root(middle?a.fk.volume+1:b.x);
            if(A==B){sum[2]+=h;continue;}
            graph.reset(A,B);
            for(auto [u,v]:a.fk.edges)if(u>=low&&u<high&&v>=low&&v<high)
                graph.link(odds.root(u),odds.root(v));
            auto [first,second]=graph.short_routes();
            int d=graph.prepare(2);
            if(d==0)std::abort();
            double path=0;
            for(int k=0;k<draws;++k)path+=graph.traverse(rng);
            sum[3]+=h*first;sum[4]+=h*second;sum[5]+=h*(second+(1-second)*path/draws);
            sum[6]+=h*(d==1);sum[7]+=h*(d==2);sum[8]+=h*(d>=3);
        }
        std::cout<<std::setprecision(16)<<w<<'\t'<<c<<'\t'<<batch<<'\t'<<steps<<'\t'<<draws;
        if(planes){
            std::cout<<'\t'<<sum[0]<<'\t'<<sum[1];
            for(double v:plane_sum)std::cout<<'\t'<<v;
        } else for(double v:sum)std::cout<<'\t'<<v;
        std::cout<<'\n';
    }
}
#endif

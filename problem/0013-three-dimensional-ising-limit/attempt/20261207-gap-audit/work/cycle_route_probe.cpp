// Five candidate connection paths, with their exact cycle-space union probability.
#define main existing_resplit_driver
#include "resplit_pair_probe.cpp"
#undef main
#include <queue>

using Route = array<vector<char>, 2>;

static Route make_route(const ActiveGraph& g, const PairedGroup& red,
                        const PairedGroup& blue, const array<vector<int>, 2>& uses,
                        int pass, std::mt19937_64& rng) {
    const int n = g.adj.size(), m = g.edges.size(), inf = INT_MAX / 4;
    array<const PairedGroup*,2> group{&red,&blue};
    array<vector<int>,2> cost{vector<int>(m,inf),vector<int>(m,inf)};
    for (int c=0;c<2;++c) for (int e=0;e<m;++e) if (group[c]->cap[e]) {
        int bit = !(group[c]->bridge[e] && group[c]->cap[e]==1);
        cost[c][e] = pass ? 1 + bit*(64 + int(rng()%129) + (96+32*pass)*uses[c][e])
                          : bit;
    }
    vector<int> dist(n, inf), pred(n,-1), which(n);
    std::deque<int> fifo;
    using Entry=std::pair<int,int>;
    std::priority_queue<Entry,vector<Entry>,std::greater<Entry>> heap;
    for (int v=0;v<n;++v) if (red.required[v]) {
        dist[v]=0;
        if (pass) heap.push({0,v}); else fifo.push_back(v);
    }
    int last=-1;
    while (pass ? !heap.empty() : !fifo.empty()) {
        int v;
        if (pass) {
            auto [d,u]=heap.top();heap.pop();v=u;
            if (d!=dist[v]) continue;
        } else {v=fifo.front();fifo.pop_front();}
        if (blue.required[v]) {last=v;break;}
        for (int e:g.adj[v]) {
            int c=cost[1][e]<cost[0][e];
            int w=cost[c][e];
            auto [a,b]=g.edges[e];int u=a+b-v;
            if (w==inf || dist[u]<=dist[v]+w) continue;
            dist[u]=dist[v]+w;pred[u]=e;which[u]=c;
            if (pass) heap.push({dist[u],u});
            else if (w) fifo.push_back(u); else fifo.push_front(u);
        }
    }
    if (last<0) std::abort();
    Route selected{vector<char>(m),vector<char>(m)};
    while (pred[last]>=0) {
        int e=pred[last];selected[which[last]][e]=1;
        auto [a,b]=g.edges[e];last=a+b-last;
    }
    return selected;
}

struct CycleProbe : Analyzer {
    static constexpr int fields=13;
    std::mt19937_64 route_rng;
    CycleProbe(Pool& g,int w,int id):Analyzer(g,w,id),
        route_rng(0xa9e19b184eULL+Bits(w)*67157+Bits(id)*43591) {}
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x) {
        auto g=compress(domain,ends[0]);
        int m=g.edges.size(), n=g.adj.size();
        vector<double> scores(fields);
        auto coord=[w](int v) {return array<int,3>{v%w,v/w%w,v/(w*w)};};
        auto xc=coord(x);
        vector<char> outside(n);
        for (int v=0;v<n;++v) {
            auto y=coord(previous[v]);
            for (int j=0;j<3;++j) outside[v]|=std::abs(xc[j]-y[j])>w/16;
        }
        vector<char> outer_edge(m);
        Components initial(n);
        for (int e=0;e<m;++e) {
            auto [u,v]=g.edges[e];outer_edge[e]=outside[u]&&outside[v];
            if (outer_edge[e]) initial.join(u,v);
        }
        bool four_out=true;
        for (int i=0;i<4;++i)
            four_out&=outside[local[ends[i]]]&&initial.root(local[ends[i]])==initial.root(local[ends[0]]);
        scores[4]=four_out;
        for (int partner=1;partner<4;++partner) {
            int mask=1|(1<<partner), next=2;
            array<int,4> a{local[ends[0]],local[ends[partner]],0,0};
            for (int c=1;c<4;++c) if (c!=partner) a[next++]=local[ends[c]];
            PairedGroup red(g,mask,a[0],a[1]),blue(g,15^mask,a[2],a[3]);
            auto old=certify(g,red,blue,a);
            Components rd(n),bl(n);
            for (int e=0;e<m;++e) {
                auto [u,v]=g.edges[e];
                if (red.cap[e]) rd.join(u,v);
                if (blue.cap[e]) bl.join(u,v);
            }
            int N=0;
            for (int v=0;v<n;++v)
                N+=g.in_domain[v]&&rd.root(v)==rd.root(a[0])&&bl.root(v)==bl.root(a[2]);
            if (!N) std::abort();
            double first=std::ldexp(1.,-old.rank), best=first, united=first;
            if (!old.cut) {
                vector<Route> choices;
                array<vector<int>,2> uses{vector<int>(m),vector<int>(m)};
                for (int pass=0;pass<5;++pass) {
                    auto r=make_route(g,red,blue,uses,pass,route_rng);
                    for (int c=0;c<2;++c) for (int e=0;e<m;++e) uses[c][e]+=r[c][e];
                    int rank=red.rank(r[0])+blue.rank(r[1]);
                    if (!pass && rank!=old.rank) std::abort();
                    best=std::max(best,std::ldexp(1.,-rank));
                    if (std::find(choices.begin(),choices.end(),r)==choices.end())
                        choices.push_back(std::move(r));
                }
                long double mass=0;
                for (int sub=1;sub<(1<<choices.size());++sub) {
                    Route active{vector<char>(m),vector<char>(m)};
                    for (unsigned i=0;i<choices.size();++i) if (sub&(1<<i))
                        for (int c=0;c<2;++c) for (int e=0;e<m;++e)
                            active[c][e]|=choices[i][c][e];
                    int rank=red.rank(active[0])+blue.rank(active[1]);
                    mass+=(__builtin_popcount(unsigned(sub))%2 ? 1.L:-1.L)*std::ldexp(1.L,-rank);
                }
                united=double(mass);
                if (united+1.e-13<best || united>1.+1.e-13) std::abort();
            }
            vector<char> ro,bo;
            vector<int> rp,bp;
            Components joined(n),ext(n);
            for (int rep=0;rep<8;++rep) {
                red.draw(aux,ro,rp);blue.draw(aux,bo,bp);
                joined.reset();ext.reset();
                for (int e=0;e<m;++e) if (ro[e]||bo[e]) {
                    auto [u,v]=g.edges[e];joined.join(u,v);
                    if (outer_edge[e]) ext.join(u,v);
                }
                bool genuine=joined.root(a[0])==joined.root(a[2]);
                bool cross=false, all=outside[a[0]];
                for (int i=0;i<4;++i) {
                    all&=outside[a[i]]&&ext.root(a[i])==ext.root(a[0]);
                    if (i<2) for (int j=2;j<4;++j)
                        cross|=outside[a[i]]&&outside[a[j]]&&ext.root(a[i])==ext.root(a[j]);
                }
                if ((all&&(!cross||!four_out)) || (cross&&!genuine)) std::abort();
                const double weight=1./24;
                scores[5]+=weight*genuine;
                scores[6]+=weight*(four_out&&genuine);
                scores[7]+=weight*(four_out&&cross);
                scores[8]+=weight*all;
                scores[9]+=weight*2*genuine/N;
                scores[10]+=weight*2*(four_out&&genuine)/N;
                scores[11]+=weight*2*(four_out&&cross)/N;
                scores[12]+=weight*2*all/N;
            }
            scores[0]+=2*first/(3*N);
            scores[1]+=2*best/(3*N);
            scores[2]+=2*united/(3*N);
            scores[3]+=(united-best)/3;
        }
        return scores;
    }
};

int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    double beta=.221654626;
    std::mt19937_64 rng(0xfa9cb2ee12ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,beta,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);CycleProbe analyze(graph,w,id);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());vector<double> sums(3+CycleProbe::fields);int nonzero=0;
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


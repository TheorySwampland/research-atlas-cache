// Exact original FK within the marked-pair channel, and finite-step ordered brackets for unwiring.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

struct WeakFK {
    const vector<std::pair<int,int>>& edges;
    const double b,p;
    int root,target,step=0,stamp=0;
    vector<int> label,head,to,next,edge_id,seen,queue;
    vector<unsigned char> old_bits,updated,candidate;
    WeakFK(const vector<std::pair<int,int>>& E,int n,double tanhJ):
       edges(E),b(tanhJ),p(2*b/(1+b)),label(n),head(n),seen(n),old_bits(E.size()),updated(E.size()),candidate(E.size()){}
    template<class F>void bern(double q,std::mt19937_64& rng,F visit){
        std::geometric_distribution<int> jump(q);
        for(int e=jump(rng);e<int(edges.size());e+=jump(rng)+1)visit(e);
    }
    void add(int x,int y,int e){
        next.push_back(head[x]);to.push_back(y);edge_id.push_back(e);head[x]=next.size()-1;
    }
    bool connected(int x,int y,int layer,int cutoff){
        if(x==y)return true;
        if(head[x]<0||head[y]<0)return false;
        if(x==root||x==target)std::swap(x,y);
        ++stamp;queue.clear();queue.push_back(x);seen[x]=stamp;
        for(size_t k=0;k<queue.size();++k){
            int u=queue[k];
            for(int arc=head[u];arc>=0;arc=next[arc]){
                int e=edge_id[arc],v=to[arc];if(e==cutoff||seen[v]==stamp)continue;
                if(!((e<cutoff?updated[e]:old_bits[e])&layer))continue;
                if(v==y)return true;
                seen[v]=stamp;queue.push_back(v);
            }
        }
        return false;
    }
    void reset(Components& odd,int x,int y,bool full){
        root=x;target=y;
        for(size_t v=0;v<label.size();++v){int q=odd.root(v);label[v]=(full||q==x||q==y)?q:v;}
    }
    std::pair<bool,bool> sweep(std::mt19937_64& rng){
        std::fill(head.begin(),head.end(),-1);to.clear();next.clear();edge_id.clear();
        std::fill(updated.begin(),updated.end(),0);std::fill(candidate.begin(),candidate.end(),0);
        std::bernoulli_distribution forced(b/p);
        bern(p,rng,[&](int e){candidate[e]=forced(rng)?2:1;});
        for(size_t e=0;e<edges.size();++e){
            if(!old_bits[e]&&!candidate[e])continue;
            auto [u,v]=edges[e];int x=label[u],y=label[v];
            if(x!=y){add(x,y,e);add(y,x,e);}
        }
        for(int e=0;e<int(edges.size());++e){
            if(!candidate[e])continue;
            if(candidate[e]==2){updated[e]=3;continue;}
            auto [u,v]=edges[e];int x=label[u],y=label[v];
            if(connected(x,y,1,e))updated[e]=3;
            else if(connected(x,y,2,e))updated[e]=2;
        }
        int end=edges.size();
        bool lower=connected(root,target,1,end);
        bool upper=lower||connected(root,target,2,end);
        old_bits.swap(updated);
        return {lower,upper};
    }
};

int main(int argc,char**argv){
    if(argc!=5)return 1;
    const int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    std::mt19937_64 aux(0xbb363ef1ULL+Bits(w)*222191+Bits(id)*197117);
    const double J=.221654626,b=std::pow(std::tanh(J),2),p=2*b/(1+b);
    Sample red(w,w-1,1,false,J,rng(),id%2==0),blue(w,w-1,1,false,J,rng(),id%2!=0);
    const int n=red.size;
    vector<Site> f;double totalf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){double q=h[x]*h[y]*h[z];
        if(q){f.push_back({(z*w+y)*w+x,q});totalf+=q;}}
    for(auto& s:f)s.weight/=totalf;
    auto dist=[w](int a,int c){return std::max({std::abs(a%w-c%w),std::abs(a/w%w-c/w%w),std::abs(a/(w*w)-c/(w*w))});};
    Components cr(n),cb(n),whole(n),odd(n),removed(n),soft(n);
    WeakFK fk(red.edges,n,b),fullfk(red.edges,n,b);
    vector<unsigned char> sr,sb,O;
    std::array<std::array<double,19>,2> tallies{};
    for(int sweep=-burn;sweep<steps;++sweep){
        red.sweep();blue.sweep();if(sweep<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);double weight=x.mass*y.mass;
        cr.reset();cb.reset();whole.reset();odd.reset();
        red.add_current(cr,x.a,x.b,&sr);blue.add_current(cb,y.a,y.b,&sb);O.resize(sr.size());
        for(size_t e=0;e<sr.size();++e){auto [u,v]=red.edges[e];O[e]=red.odd[e]!=blue.odd[e];
            if(sr[e]||sb[e])whole.join(u,v);
            if(O[e])odd.join(u,v);}
        int xr=odd.root(x.a),xc=odd.root(x.b),yr=odd.root(y.a);
        bool one=xr==xc&&xr==yr,across=xr!=xc,within=!one&&!across;
        bool C=whole.root(x.a)==whole.root(y.a);
        std::array<double,19> m{};
        m[0]=1;m[1]=weight;m[2]=C;m[3]=one;m[4]=across;m[5]=within;
        if(within){
            m[6]=C;removed.reset();soft.reset();
            std::bernoulli_distribution weak(p);
            fk.reset(odd,xr,yr,false);fullfk.reset(odd,xr,yr,true);
            int parallel=0;
            for(size_t e=0;e<sr.size();++e){
                auto [u,v]=red.edges[e];
                int ur=odd.root(u),vr=odd.root(v);
                if((ur==xr&&vr==yr)||(ur==yr&&vr==xr))++parallel;
                bool open=O[e]?weak(aux):sr[e]||sb[e];
                fullfk.old_bits[e]=open?3:0;fk.old_bits[e]=open?2:0;
                if(!sr[e]&&!sb[e])continue;
                if(!O[e]||ur==xr||ur==yr){removed.join(u,v);soft.join(u,v);}
                else if(open)soft.join(u,v);
            }
            m[7]=removed.root(x.a)==removed.root(y.a);m[8]=soft.root(x.a)==soft.root(y.a);
            if((m[7]&&!m[8])||(m[8]&&!C))return 3;
            m[9]=std::tanh(parallel*std::atanh(b));m[10]=parallel>0;
            for(int pass=0;pass<5;++pass){
                auto full_rng=aux;
                auto [lo,hi]=fk.sweep(aux);
                auto [actual,identical]=fullfk.sweep(full_rng);
                if(actual!=identical||(hi&&!actual))return 4;
                if(pass<2){m[11+2*pass]=lo;m[12+2*pass]=hi;}
                else{m[15]+=lo/3.;m[16]+=hi/3.;m[17]+=actual/3.;m[18]+=(hi!=lo)/3.;}
            }
        }
        int s[]={x.a,x.b,y.a,y.b};bool separated=true;
        for(int i=0;i<4;++i)for(int j=0;j<i;++j)separated&=8*dist(s[i],s[j])>=w;
        for(int k=0;k<=(separated?1:0);++k)for(int j=0;j<19;++j)tallies[k][j]+=weight*m[j];
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps;
    for(const auto& a:tallies)for(double v:a)std::cout<<' '<<v;
    std::cout<<'\n';
}

// Replay physical source parities using independent Bernoulli completions.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

struct AddedGraph {
    vector<int> head,next,to,dist,queue;
    explicit AddedGraph(int n):head(n),dist(n){}
    void reset(){std::fill(head.begin(),head.end(),-1);next.clear();to.clear();}
    void add(int x,int y){
        if(x==y)return;
        next.push_back(head[x]);to.push_back(y);head[x]=next.size()-1;
        next.push_back(head[y]);to.push_back(x);head[y]=next.size()-1;
    }
    void bfs(int root){
        std::fill(dist.begin(),dist.end(),-1);queue.clear();queue.push_back(root);dist[root]=0;
        for(size_t i=0;i<queue.size();++i){
            int u=queue[i];
            for(int e=head[u];e>=0;e=next[e]){
                int v=to[e];if(dist[v]>=0)continue;dist[v]=dist[u]+1;queue.push_back(v);
            }
        }
    }
};
template<class T> void open_edges(int size,double p,std::mt19937_64& gen,T action){
    std::geometric_distribution<int> jump(p);
    for(int e=jump(gen);e<size;e+=1+jump(gen))action(e);
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<4||w>64||burn<0||steps<1||id<0)return 2;
    std::mt19937_64 rng(0xc5148de37ULL+Bits(w)*78791+Bits(id)*220823);
    std::mt19937_64 aux(0x156bde931ULL+Bits(w)*97081+Bits(id)*82429);
    const double beta=.221654626,a=1-1/std::cosh(beta),b=2*a-a*a,super=2*b-b*b,low=1-std::pow(1-a/2,2);
    Sample red(w,w-1,1,false,beta,rng(),id%2==0),blue(w,w-1,1,false,beta,rng(),id%2!=0);
    int n=red.size;vector<Site> f;double sf=0;vector<double> h(w);
    for(int x=0;x<w;++x){double u=(2*x+1-w)/(.9*w);if(std::abs(u)<1)h[x]=std::exp(1.-1./(1.-u*u));}
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x){
        double mass=h[x]*h[y]*h[z];if(mass){f.push_back({(z*w+y)*w+x,mass});sf+=mass;}
    }
    for(auto& v:f)v.weight/=sf;
    Components real_r(n),real_b(n),whole(n),odd_r(n),odd_b(n),odd_u(n),replay(n);
    AddedGraph expanded_r(n),expanded_b(n),expanded_u(n);
    vector<unsigned char> ro,bo,real_blue(n),rt(n),bt(n),rx(n),bx(n);
    vector<int> cr(n),cb(n),cu(n),red_sites,common;
    vector<std::pair<int,int>> near;
    double total=0,hsq=0,g=0;
    std::array<double,29> measured{};
    for(int k=-burn;k<steps;++k){
        red.sweep();blue.sweep();if(k<0)continue;
        auto x=magnetic_pair(red,f,rng),y=magnetic_pair(blue,f,rng);double H=x.mass*y.mass;
        total+=H;hsq+=H*H;g+=(x.mass+y.mass)/2;
        real_r.reset();real_b.reset();red.add_current(real_r,x.a,x.b,&ro);blue.add_current(real_b,y.a,y.b,&bo);
        whole.reset();odd_r.reset();odd_b.reset();odd_u.reset();
        for(size_t e=0;e<ro.size();++e){
            auto [v,u]=red.edges[e];
            if(ro[e]||bo[e])whole.join(v,u);
            if(red.odd[e])odd_r.join(v,u);
            if(blue.odd[e])odd_b.join(v,u);
            if(red.odd[e]||blue.odd[e])odd_u.join(v,u);
        }
        int r0=real_r.root(x.a),b0=real_b.root(y.a),orr=odd_r.root(x.a),orb=odd_b.root(y.a);
        int u0=odd_u.root(x.a),u1=odd_u.root(y.a);bool oc=u0==u1;
        bool joined=whole.root(x.a)==whole.root(y.a);
        red_sites.clear();common.clear();near.clear();
        std::fill(rt.begin(),rt.end(),0);std::fill(bt.begin(),bt.end(),0);
        for(int v=0;v<n;++v){
            cr[v]=odd_r.root(v);cb[v]=odd_b.root(v);cu[v]=odd_u.root(v);
            real_blue[v]=real_b.root(v)==b0;
            if(real_r.root(v)==r0){red_sites.push_back(v);if(real_blue[v])common.push_back(v);}
        }
        for(int v:red_sites){
            int xx=v%w,yy=v/w%w,zz=v/(w*w);
            for(int dz=-2;dz<=2;++dz)for(int dy=-2+abs(dz);dy<=2-abs(dz);++dy){
                int rad=2-abs(dz)-abs(dy);
                for(int dx=-rad;dx<=rad;++dx){
                    int X=xx+dx,Y=yy+dy,Z=zz+dz;
                    if(X<0||Y<0||Z<0||X>=w||Y>=w||Z>=w)continue;
                    int target=(Z*w+Y)*w+X;if(real_blue[target])near.emplace_back(v,target);
                }
            }
        }
        std::array<double,29> m{};
        m[0]=joined;m[1]=!common.empty();m[2]=!near.empty();m[3]=oc;
        // U-statistic for two successes in eight independent small-rate completions.
        int hits=0;
        if(!oc)for(int j=0;j<8;++j){
            replay.parent=odd_u.parent;
            open_edges(ro.size(),low,aux,[&](int e){auto [v,u]=red.edges[e];replay.join(v,u);});
            hits+=replay.root(x.a)==replay.root(y.a);
        }
        m[4]=hits/8.;m[5]=hits*(hits-1)/56.;
        for(int rep=1;rep<=4;++rep){
            expanded_r.reset();expanded_b.reset();expanded_u.reset();
            auto sprinkle=[&](AddedGraph& group,const vector<int>& parts){
                open_edges(ro.size(),b,aux,[&](int e){
                    auto [v,u]=red.edges[e];
                    group.add(parts[v],parts[u]);expanded_u.add(cu[v],cu[u]);
                });
            };
            sprinkle(expanded_r,cr);sprinkle(expanded_b,cb);
            expanded_r.bfs(orr);expanded_b.bfs(orb);expanded_u.bfs(u0);
            int best=4*n,redsize=0,bluesize=0;bool catalog_intersects=false;
            for(int v=0;v<n;++v){
                int d1=expanded_r.dist[cr[v]],d2=expanded_b.dist[cb[v]];
                rt[v]|=d1>=0;bt[v]|=d2>=0;redsize+=rt[v];bluesize+=bt[v];
                catalog_intersects|=rt[v]&&bt[v];
                if(d1>=0&&d2>=0)best=std::min(best,d1+d2);
            }
            bool any=best<4*n;int cost=expanded_u.dist[u1];
            m[6]+=.25*any;m[7]+=.25*(cost>=0);
            m[8]+=.25*(any?std::pow(a/b,best):0.);
            m[9]+=.25*(cost>=0?std::pow(b/super,cost):0.);
            m[10]+=.25*(any&&best<=1);m[11]+=.25*(cost>=0&&cost<=1);
            if(rep!=1&&rep!=2&&rep!=4)continue;
            bool miss_point=false,miss_near=false;int missed=0;
            for(int v:common)if(!rt[v]||!bt[v]){miss_point=true;++missed;}
            for(auto [v,z]:near)if(!rt[v]||!bt[z]){miss_near=true;break;}
            int at=12+(rep==1?0:(rep==2?1:2))*5;
            m[at]=(redsize+bluesize)/(2.*n);m[at+1]=catalog_intersects;
            m[at+2]=miss_point;m[at+3]=miss_near;m[at+4]=missed;
        }
        m[27]=common.size();m[28]=near.size();
        for(int j=0;j<29;++j)measured[j]+=H*m[j];
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<total<<' '<<hsq<<' '<<g;
    for(double x:measured)std::cout<<' '<<x;
    std::cout<<'\n';
}

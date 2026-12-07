// Four ordinary FK samples with exact planted-arm magnetic importance weights.
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"
#include <climits>
using std::array;

struct Pool {
    const vector<Edge>& edges;
    vector<array<int,6>> adj;
    vector<int> deg, cap, flow, seen, pred, fifo, used, distances, total_distance;
    int tag=0;
    explicit Pool(const Sample& s):edges(s.edges),adj(s.size),deg(s.size),cap(edges.size()),flow(edges.size()),
        seen(s.size),pred(s.size),distances(s.size),total_distance(s.size) {
        for(int e=0;e<int(edges.size());++e){auto [v,u]=edges[e];adj[v][deg[v]++]=e;adj[u][deg[u]++]=e;}
    }
    void distances_from(int x) {
        std::fill(distances.begin(),distances.end(),INT_MAX/8);
        fifo.clear();fifo.push_back(x);distances[x]=0;
        for(size_t i=0;i<fifo.size();++i){
            int v=fifo[i];
            for(int j=0;j<deg[v];++j){
                int e=adj[v][j];if(!cap[e])continue;
                auto [a,b]=edges[e];int u=a+b-v;if(distances[u]!=INT_MAX/8)continue;
                distances[u]=distances[v]+1;fifo.push_back(u);
            }
        }
        for(int v=0;v<int(distances.size());++v)total_distance[v]+=distances[v];
    }
    bool feasible(int x,const array<int,4>& terminal) {
        array<bool,4> taken{};int paths=0;
        for(;paths<4;++paths){
            fifo.clear();fifo.push_back(x);seen[x]=++tag;int end=-1;
            for(size_t i=0;i<fifo.size()&&end<0;++i){
                int v=fifo[i];
                for(int j=0;j<4;++j)if(!taken[j]&&terminal[j]==v){end=j;break;}
                if(end>=0)break;
                for(int k=0;k<deg[v];++k){
                    int e=adj[v][k];auto [a,b]=edges[e];int u=a+b-v,sign=v==a?1:-1;
                    if(seen[u]==tag||cap[e]<=sign*flow[e])continue;
                    seen[u]=tag;pred[u]=e;fifo.push_back(u);
                }
            }
            if(end<0)break;
            taken[end]=true;
            for(int u=terminal[end];u!=x;){
                int e=pred[u];auto [a,b]=edges[e];flow[e]+=u==b?1:-1;used.push_back(e);u=a+b-u;
            }
        }
        for(int e:used)flow[e]=0;
        used.clear();return paths==4;
    }
};

int main(int argc,char** argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w%8||w>64||id<0||burn<0||steps<1)return 2;
    const double beta=.221654626;
    std::mt19937_64 gen(0xc532ce2ff1ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(gen);};
    vector<Sample> s; s.reserve(4);
    for(int i=0;i<4;++i)s.emplace_back(w,2*w-1,1,false,beta,gen(),(i+id)%2==0);
    int n=s[0].size;Pool pool(s[0]);Components merged(n);
    auto pair=windows(w,2*w);vector<Site> f;for(auto& h:pair)for(auto v:h)f.push_back({v.v,.5*v.weight});
    vector<int> domain;
    for(int z=w-w/8;z<w+w/8;++z) for(int y=w/2-w/8;y<w/2+w/8;++y)
        for(int x=w/2-w/8;x<w/2+w/8;++x)domain.push_back((z*w+y)*w+x);
    vector<vector<double>> mass(4,vector<double>(n));
    vector<unsigned char> occupied;
    vector<double> weights(domain.size());
    array<double,8> sums{};int nonzero=0;
    const double odd_one=beta/std::sinh(beta), odd_three=beta*beta*beta/(6*std::sinh(beta));
    const double even_two=beta*beta/(2*(std::cosh(beta)-1));
    for(int k=-burn;k<steps;++k){
        for(auto& chain:s)chain.sweep();if(k<0)continue;
        double var=0;
        for(int i=0;i<4;++i){
            std::fill(mass[i].begin(),mass[i].end(),0.);
            for(auto a:f){int r=s[i].fk.root(a.v);var+=a.weight*(2*mass[i][r]+a.weight)/4;mass[i][r]+=a.weight;}
        }
        sums[0]+=var;
        double weight=0;
        for(size_t j=0;j<domain.size();++j){
            double h=1;for(int i=0;i<4;++i)h*=mass[i][s[i].fk.root(domain[j])];
            weights[j]=h;weight+=h;
        }
        sums[1]+=weight;sums[2]+=weight*weight;if(weight==0)continue;
        ++nonzero;
        double draw=weight*uniform();int x=-1;
        for(size_t j=0;j<domain.size();++j)if(weights[j]>0){x=domain[j];draw-=weights[j];if(draw<=0)break;}
        array<int,4> endpoint{};std::fill(pool.cap.begin(),pool.cap.end(),0);merged.reset();
        for(int i=0;i<4;++i){
            int r=s[i].fk.root(x);draw=mass[i][r]*uniform();
            for(auto a:f)if(s[i].fk.root(a.v)==r){endpoint[i]=a.v;draw-=a.weight;if(draw<=0)break;}
            s[i].add_current(merged,x,endpoint[i],&occupied);
            for(int e=0;e<int(occupied.size());++e)if(occupied[e]){
                double u=uniform();
                int units=s[i].odd[e]?(u<odd_one?1:(u<odd_one+odd_three?3:4)):(u<even_two?2:4);
                pool.cap[e]=std::min(4,pool.cap[e]+units);
            }
        }
        std::fill(pool.total_distance.begin(),pool.total_distance.end(),0);
        for(int b:endpoint)pool.distances_from(b);
        // Geodesic ties are resolved uniformly, both before and after the true four-fan filter.
        int geodesic=INT_MAX,count_geo=0,fan_score=INT_MAX,count_fan=0,feasible_count=0;
        int d_x=pool.total_distance[x];bool verify=false;
        for(int v:domain){
            int d=pool.total_distance[v];if(d>=INT_MAX/8)continue;
            if(d<geodesic){geodesic=d;count_geo=0;}if(d==geodesic)++count_geo;
            int incident=std::count(endpoint.begin(),endpoint.end(),v);
            for(int j=0;j<pool.deg[v];++j)incident+=pool.cap[pool.adj[v][j]];
            if(incident<4||!pool.feasible(v,endpoint))continue;
            ++feasible_count;if(v==x)verify=true;
            if(d<fan_score){fan_score=d;count_fan=0;}if(d==fan_score)++count_fan;
        }
        if(!verify||!count_fan)std::abort();
        sums[3]+=weight/domain.size();
        sums[4]+=weight*(d_x==geodesic)/count_geo;
        sums[5]+=weight*(d_x==fan_score)/count_fan;
        sums[6]+=weight/feasible_count;
        sums[7]+=weight*feasible_count;
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nonzero;
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}

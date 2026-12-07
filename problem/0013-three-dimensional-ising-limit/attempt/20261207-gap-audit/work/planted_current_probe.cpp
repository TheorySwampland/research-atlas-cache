// Four ordinary FK samples with exact planted-arm magnetic importance weights.
#include "planted_arm_sample.hpp"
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

#ifndef PLANTED_CURRENT_NO_MAIN
int main(int argc,char** argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w%8||w>64||id<0||burn<0||steps<1)return 2;
    PlantedArms arms(w,id);
    Pool pool(arms.layers[0]);
    const auto& domain=arms.domain;
    array<double,8> sums{};int nonzero=0;
    for(int k=-burn;k<steps;++k){
        arms.sweep();
        if(k<0) continue;
        bool present=arms.draw();
        double weight=arms.weight;
        sums[0]+=arms.variance;sums[1]+=weight;sums[2]+=weight*weight;
        if(!present) continue;
        ++nonzero;
        int x=arms.x;
        const auto& endpoint=arms.endpoint;
        pool.cap=arms.cap;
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
#endif

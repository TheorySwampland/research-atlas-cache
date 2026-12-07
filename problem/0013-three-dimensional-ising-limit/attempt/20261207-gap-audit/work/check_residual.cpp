#include "residual_reduction.hpp"
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <tuple>

using residual::Graph;
using residual::combine;

double exhaustive(const Graph& graph) {
    int n=graph.size();
    std::vector<std::tuple<int,int,double>> edges;
    for(int u=0;u<n;++u)for(auto [v,p]:graph[u])if(u<v)edges.emplace_back(u,v,p);
    if(edges.size()>20)throw std::runtime_error("too many bonds");
    double sum=0;
    for(unsigned mask=0;mask<(1U<<edges.size());++mask) {
        std::vector<int> component(n);
        for(int i=0;i<n;++i)component[i]=i;
        double mass=1;
        for(size_t i=0;i<edges.size();++i) {
            auto [u,v,p]=edges[i];
            if((mask>>i)&1U) {
                int a=component[u],b=component[v];
                for(auto& h:component)if(h==a)h=b;
                mass*=p;
            } else mass*=1-p;
        }
        if(component[0]==component[1])sum+=mass;
    }
    return sum;
}

// Fine-level midpoints of different parent cells interact before reduction.
using Slices=std::map<int,std::vector<std::vector<int>>>;
void skeleton(Graph& g,int s,int t,int z0,int z1,int branches,double p,Slices& slices) {
    if(z1-z0==1) {combine(g,s,t,p);return;}
    int middle_z=(z0+z1)/2;
    std::vector<int> mid;
    for(int i=0;i<branches;++i){mid.push_back(g.size());g.emplace_back();}
    slices[middle_z].push_back(mid);
    for(int u:mid){skeleton(g,s,u,z0,middle_z,branches,p,slices);
                   skeleton(g,u,t,middle_z,z1,branches,p,slices);}
}
void decorate(Graph& g,int depth,int branches,double p) {
    Slices slices;
    skeleton(g,0,1,0,1<<depth,branches,p,slices);
    for(const auto& [level,groups]:slices) {
        int n=groups.size();
        for(int i=0;i<n;++i)for(int j=0;j<branches;j+=2){
            int shift=n==1?0:1+(j/2)%(n-1);
            combine(g,groups[i][j],groups[(i+shift)%n][j+1],p);
        }
    }
}

int main() {
    std::mt19937_64 rng(389412);
    Graph toy(7);
    for(auto [i,j,p]:std::vector<std::tuple<int,int,double>>{
        {0,2,.15},{2,3,.6},{2,4,.4},{3,5,.8},{4,5,.55},{4,6,.4},{5,1,.65},
        {6,1,.5},{2,6,.1},{3,4,.42},{3,6,.32},{0,3,.25},{5,6,.17}}) combine(toy,i,j,p);
    double original=exhaustive(toy),low=1,high=0;
    for(int i=0;i<100;++i){
        auto r=residual::reduce(toy,rng);
        if(r.terminal>original+1e-11)throw std::runtime_error("lost domination");
        low=std::min(low,r.terminal);high=std::max(high,r.terminal);
    }
    std::cout<<std::setprecision(12)<<"exact_toy "<<original<<" randomized_min_max "
             <<low<<' '<<high<<'\n';
    double p=1-1/std::cosh(.221654626);
    for(auto [b,depth]:std::vector<std::pair<int,int>>{{4,2},{4,3},{48,1},{48,2}}) {
        Graph test(2);decorate(test,depth,b,p);
        double expected=p;for(int i=0;i<depth;++i)expected=-std::expm1(b*std::log1p(-expected*expected));
        auto r=residual::reduce(test,rng);
        if(r.terminal<expected-1e-12)throw std::runtime_error("unable to recover labelled diamond");
        std::cout<<"branch_depth "<<b<<' '<<depth<<" target "<<expected<<" endpoint "
                 <<r.terminal<<" cut_rounds "<<r.cut_rounds<<" cut_vertices "<<r.cut_vertices<<'\n';
    }
}

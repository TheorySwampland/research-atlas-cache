// Compare every all-center Fourier score to original integer unit colors.
#include "fourier_bag.hpp"
#include <iostream>
#include <random>
using std::vector;

void compare(int n,const vector<FourierBag::EdgeData>& edges,const std::array<int,3>& gate){
    FourierBag bag;
    if(!bag.solve(n,edges,gate))std::abort();
    vector<int> base(n);for(int i=0;i<3;++i)base[gate[i]]^=1<<i;
    vector<std::pair<int,int>> unit;for(auto [u,v,m]:edges)for(int j=0;j<m;++j)unit.push_back({u,v});
    vector<int> exact(n);
    auto color=[&](auto&& self,size_t k)->void{
        if(k==unit.size()){
            int chosen=-1;
            for(int u=0;u<n;++u)if(base[u]){
                if(base[u]!=7||chosen>=0)return;chosen=u;
            }
            if(chosen>=0)++exact[chosen];return;
        }
        auto [u,v]=unit[k];
        for(int b:{0,1,2,4}){base[u]^=b;base[v]^=b;self(self,k+1);base[u]^=b;base[v]^=b;}
    };
    color(color,0);
    for(int u=0;u<n;++u){
        mpz_class a=exact[u],b=bag.score[u];a<<=3*(n-1);b<<=unit.size();if(a!=b)std::abort();
    }
}
int main(){
    int examples=0;std::mt19937 rng(340114);
    for(int n=2;n<=6;++n)for(int j=0;j<28;++j){
        vector<FourierBag::EdgeData> edges;int units=0;
        for(int i=1;i<n;++i){int m=1+int(rng()%2);edges.push_back({rng()%i,i,m});units+=m;}
        for(int i=0;i<n&&units<9;++i)for(int k=i+1;k<n&&units<9;++k)if(rng()%3==0){
            edges.push_back({i,k,1});++units;
        }
        std::array<int,3> g;for(int& x:g)x=rng()%n;compare(n,edges,g);++examples;
    }
    vector<FourierBag::EdgeData> clique;
    for(int i=0;i<5;++i)for(int j=i+1;j<5;++j)clique.push_back({i,j,1});
    compare(5,clique,{0,1,2});++examples;
    std::cout<<examples<<" graphs; every center count agrees with exhaustive unit coloring\n";
}

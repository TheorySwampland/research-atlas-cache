// Test sign of the Gram matrix of the basis dual to normalized deleted-vertex densities.
#include <vector>
#include <iostream>
#include <random>
#include <iomanip>
using namespace std;
using F=long double;
int main(int argc,char**argv){
 int n=atoi(argv[1]),N=1<<n,T=atoi(argv[2]);
 vector<int>b(N),sg(N);
 for(int j=0;j<N;j++){b[j]=__builtin_popcount(j);sg[j]=((b[j]>>1)&1)?-1:1;}
 mt19937 rng(42);
 vector<vector<F>>m(N,vector<F>(N)),p=m,q=m;
 for(int t=0;t<T;t++){
  vector<pair<int,int>> edge;
  for(int i=1;i<n;i++)for(int j=0;j<i;j++){
    if(j!=i-1&&rng()%100>25+t%50)continue;
    edge.emplace_back((1<<i)|(1<<j),1+rng()%15);
  }
  for(int D=0;D<N;D++){
    auto &h=m[D];fill(h.begin(),h.end(),0);h[0]=1;
    for(auto [k,w]:edge)if(!(k&D)){
      for(int j=0;j<N;j++)if(j<(j^k)){
        auto a=h[j],c=h[j^k];h[j]=a+c*w/16;h[j^k]=c+a*w/16;
      }
    }
    F z=h[0];for(auto &v:h)v/=z;
  }
  for(int D=0;D<N;D++){
    auto &pD=p[D];fill(pD.begin(),pD.end(),0);pD[D]=1;
    for(int E=D;E;E=(E-1)&D)if(pD[E]){
      for(int i=E;i;i=(i-1)&E) pD[E^i]-=pD[E]*m[E^i][i];
    }
    for(int i=0;i<N;i++){
      auto &z=q[D][i];z=pD[0]*m[0][i];
      for(int j=D;j;j=(j-1)&D)z+=pD[j]*m[0][j^i];
    }
    for(int E=0;E<D;E++){
      if((b[D]^b[E])&1)continue;
      F z=p[E][0]*q[D][0];
      for(int i=E;i;i=(i-1)&E)z+=p[E][i]*q[D][i];
      if(sg[D]*sg[E]*z<-1.e-10L){
        cout<<n<<" t="<<t<<" D="<<D<<" E="<<E<<" val="<<z*sg[D]*sg[E]<<"\n";
        for(auto[k,w]:edge)cout<<k<<" "<<w<<"\n";return 1;
      }
    }
  }
 }
 cout<<n<<" "<<T<<" pass\n";
}

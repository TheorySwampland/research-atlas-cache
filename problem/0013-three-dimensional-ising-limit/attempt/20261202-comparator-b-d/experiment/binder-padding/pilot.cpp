#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
int main(int argc,char**v){
 int l=atoi(v[1]),w=atoi(v[2]),wired=atoi(v[3]),burn=atoi(v[6]),ns=atoi(v[7]),n=l*l*l,g=n;
 double p=-expm1(-2*atof(v[4])),scale=atof(v[8]);
 std::mt19937_64 rng(strtoull(v[5],nullptr,10));
 std::vector<std::pair<int,int>> edges;
 std::vector<int> boundary,probe,par(n+1),mass(n+1),s(n,1);
 auto idx=[&](int x,int y,int z){return (x*l+y)*l+z;};
 auto root=[&](int a){while(par[a]!=a){par[a]=par[par[a]];a=par[a];}return a;};
 auto join=[&](int a,int b){a=root(a);b=root(b);if(a!=b)par[a]=b;};
 int lo=(l-w)/2;
 for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z){
  int a=idx(x,y,z);if(x+1<l)edges.push_back({a,idx(x+1,y,z)});
  if(y+1<l)edges.push_back({a,idx(x,y+1,z)});
  if(z+1<l)edges.push_back({a,idx(x,y,z+1)});
  if(x==0||x==l-1||y==0||y==l-1||z==0||z==l-1)boundary.push_back(a);
  if(x>=lo&&x<lo+w&&y>=lo&&y<lo+w&&z>=lo&&z<lo+w)probe.push_back(a);
 }
 for(int i=0;i<burn+ns;++i){
  std::iota(par.begin(),par.end(),0);
  if(wired) for(int a:boundary)join(a,g);
  for(auto [a,b]:edges)if(s[a]==s[b]&&std::generate_canonical<double,53>(rng)<p)join(a,b);
  if(i>=burn){
   std::fill(mass.begin(),mass.end(),0);std::vector<int> seen;
   for(int a:probe){int b=root(a);if(!mass[b]++)seen.push_back(b);}
   double q=0,q4=0,c=1;
   for(int b:seen){double x=mass[b],x2=x*x;q+=x2;q4+=x2*x2;c*=cos(x/scale);}
   std::cout.precision(13);std::cout<<q<<','<<(3*q*q-2*q4)<<','<<c<<'\n';
  }
  std::fill(mass.begin(),mass.end(),0);
  if(wired)mass[root(g)]=1;
  for(int a=0;a<n;++a){int b=root(a);if(!mass[b])mass[b]=(rng()&1)?1:-1;s[a]=mass[b];}
 }
}


std::vector<unsigned char> gates(Sampler& A, const Box& box, int L, int a, int b) {
  A.draw_coset(a,b); A.exhaust(a,b);
  std::vector<unsigned char> marked(box.edges.size()), occupied(box.sites);
  auto edge=[&](int a,int b) {
    for(int i:box.incidence[a]) { auto e=box.edges[i]; if(e.a==b||e.b==b)return i; }
    return -1;
  };
  auto coord=[&](int a,int k) {return (a/std::array<int,3>{L*L,L,1}[k])%L;};
  auto step=std::array<int,3>{L*L,L,1};
  for(int i:A.report_) {
    auto [v,w,ignore]=box.edges[i];
    if(occupied[v]||occupied[w])continue;
    bool chose=false;
    for(int k=0;k<3&&!chose;++k) {
      if(w-v==step[k])continue;
      for(int s:{-1,1}) {
        if(coord(v,k)+s<0||coord(v,k)+s>=L)continue;
        int u=v+s*step[k], z=w+s*step[k];
        if(occupied[u]||occupied[z])continue;
        int g=edge(u,z); if(g<0||A.retired_[g])continue;
        marked[g]=1; occupied[v]=occupied[w]=occupied[u]=occupied[z]=1; chose=true; break;
      }
    }
  }
  return marked;
}
int main(int argc,char** argv) {
  require(argc == 4, "usage: probe L sweeps seed");
  int L=std::stoi(argv[1]), ns=std::stoi(argv[2]), seed=std::stoi(argv[3]);
  Box box(L); Sampler A(box,seed,0), B(box,seed+933177,0); Random rand(mix(seed+981));
  for(int i=0;i<500;i++){A.sweep();B.sweep();}
  Partition P(box.sites);
  const std::array<double,5> rs{.05,.1,.25,.5,1.};
  double total=0,ag=0,sumOld=0,sumNew=0;
  std::array<double,5> loss{};
  for(int h=0;h<ns;h++){
    A.sweep();B.sweep();
    std::vector<int> a(box.sites),b(box.sites);
    for(int v:box.window[0])++a[A.base_.root(v)];
    for(int v:box.window[1])++b[A.base_.root(v)];
    uint64_t wa=0;
    for(int i=0;i<box.sites;i++)wa+=uint64_t(a[i])*b[i];
    sumOld+=wa;
    if(!wa)continue;
    auto pick=rand.in(wa); int root=0;
    for(;root<box.sites;root++){auto w=uint64_t(a[root])*b[root]; if(pick<w)break; pick-=w;}
    auto endpoint=[&](int k,int n){auto j=rand.in(n); for(int v:box.window[k])if(A.base_.root(v)==root&&j--==0)return v;throw std::runtime_error("missing endpoint");};
    auto mark=gates(A,box,L,endpoint(0,a[root]),endpoint(1,b[root]));
    std::fill(a.begin(),a.end(),0);
    for(int v:box.window[2])++a[B.base_.root(v)];
    uint64_t wb=0;for(int v:box.window[3])wb+=a[B.base_.root(v)];
    sumNew+=wb;
    if(!wb)continue;
    double wt=double(wa)*wb;
    total+=wt;
    ag+=wt*std::count(mark.begin(),mark.end(),1);
    std::vector<double> draws(box.edges.size(),1.);
    for(int j=0;j<int(box.edges.size());j++)if(mark[j]&&B.open_[j])draws[j]=rand.uniform();
    for(int k=0;k<int(rs.size());k++){
      P.clear();
      for(int j=0;j<int(box.edges.size());j++)if(B.open_[j]&&(!mark[j]||draws[j]>=rs[k])){
        const auto e=box.edges[j]; P.join(e.a,e.b);
      }
      std::fill(b.begin(),b.end(),0);
      for(int v:box.window[2])++b[P.root(v)];
      uint64_t rem=0;for(int v:box.window[3])rem+=b[P.root(v)];
      loss[k]+=double(wa)*(wb-rem);
    }
  }
  std::cout<<L<<","<<ns<<","<<seed<<","<<total<<","<<ag/total;
  for(auto x:loss)std::cout<<","<<x/total;
  std::cout<<"\n";
}

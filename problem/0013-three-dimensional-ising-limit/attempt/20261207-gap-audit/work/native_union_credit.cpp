// Exact pure-layer credit from two independent physical Edwards--Sokal replicas.
// Reuse the earlier independent-auxiliary estimator on the same spin chains.
#define main separated_probe_main
#include "native_separated_cluster.cpp"
#undef main
#include <unordered_set>

struct UnionProbe {
    const Geometry& g;
    Random rng;
    Components blue, second, first;
    std::vector<Edge> first_open;
    std::vector<int> klabel, clabel;
    std::vector<double> kmass, cmass, amass;

    UnionProbe(const Geometry& graph, Bits seed)
        : g(graph), rng{seed}, blue(g.volume), second(g.volume), first(g.volume),
          klabel(g.volume), clabel(g.volume), kmass(g.volume), cmass(g.volume), amass(g.volume) {}

    std::array<double,5> observe(const Chain& s, const Chain& t) {
        blue.reset(); second.reset(); first.reset(); first_open.clear();
        for (auto e:g.edges) {
            bool same_s=s.spin[e.u]==s.spin[e.v], same_t=t.spin[e.u]==t.spin[e.v];
            bool open_s=same_s && rng()<rate, open_t=same_t && rng()<rate;
            if (open_s) { first.join(e.u,e.v); first_open.push_back(e); }
            if (open_t) second.join(e.u,e.v);
            if (same_s && same_t && (open_s || open_t)) blue.join(e.u,e.v);
        }
        for (int i=0;i<g.volume;++i) {
            klabel[i]=blue.root(i);
            clabel[i]=second.root(i);
        }
        std::vector<int> marked, marked_c, marked_a;
        for (auto z:g.sites) {
            int k=klabel[z.id], c=clabel[z.id], a=first.root(z.id);
            if (!kmass[k]) marked.push_back(k);
            if (!cmass[c]) marked_c.push_back(c);
            if (!amass[a]) marked_a.push_back(a);
            kmass[k]+=z.weight/2; cmass[c]+=z.weight/2; amass[a]+=z.weight/2;
        }
        double S=0,R=0,Q1=0,Q2=0;
        std::array<double,2> color{};
        for (int k:marked) {
            double q=kmass[k]*kmass[k];
            R+=2*S*q; S+=q; color[s.spin[k]^t.spin[k]]+=q;
        }
        for (int c:marked_c) Q2+=cmass[c]*cmass[c];
        for (int a:marked_a) Q1+=amass[a]*amass[a];
        std::unordered_set<Bits> blocked;
        auto add=[&](int w,int z) {
            int k=klabel[w],c=clabel[z];
            if (kmass[k] && cmass[c]) blocked.insert((Bits(k)<<32)|Bits(c));
        };
        for (int z=0;z<g.volume;++z) add(z,z);
        for (auto e:first_open) { add(e.u,e.v); add(e.v,e.u); }
        double B=S*Q2;
        for (Bits key:blocked) {
            double m=kmass[key>>32]*cmass[static_cast<unsigned>(key)];
            B-=m*m;
        }
        for (int k:marked) kmass[k]=0;
        for (int c:marked_c) cmass[c]=0;
        for (int a:marked_a) amass[a]=0;
        return {S,R,4*color[0]*color[1],B,Q1*Q2};
    }
};

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    int w=std::atoi(argv[1]), id=std::atoi(argv[2]), burn=std::atoi(argv[3]), n=std::atoi(argv[4]);
    if (w<8 || w>128 || w%8 || id<0 || burn<0 || n<1) return 2;
    Geometry g(w);
    Random seeds{0xc34db174597ULL+Bits(w)*52697+Bits(id)*157163};
    Chain s(g,g.edges,false,id%2,seeds()), t(g,g.edges,false,(id/2)%2,seeds());
    PairProbe auxiliary(g,seeds());
    UnionProbe native(g,seeds());
    std::array<double,8> total{};
    for(int step=-burn;step<n;++step) {
        s.sweep(rate); t.sweep(rate);
        if(step<0) continue;
        auto x=native.observe(s,t);
        auto y=auxiliary.observe(s,t);
        for (size_t i=0;i<x.size();++i) total[i]+=x[i];
        total[5]+=y[0]; total[6]+=y[1]; total[7]+=y[4];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<n;
    for(double x:total) std::cout<<' '<<x;
    std::cout<<'\n';
}

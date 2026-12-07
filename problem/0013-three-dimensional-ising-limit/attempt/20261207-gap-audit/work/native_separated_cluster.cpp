// The second full FK sample shares the second physical spin with the CMR blue graph.
// Sum over every ordered pair of clusters with positive F-mass.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"
#include <unordered_map>

struct Contact {
    bool overlap = false;
    int eligible = 0;
};
using Row = std::array<double, 7>;
constexpr double beta = .221654626;
Bits cutoff(double p) { return static_cast<Bits>(std::ldexp(p,64)); }
const Bits rate = cutoff(-std::expm1(-2*beta));
const Bits blue_rate = cutoff(-std::expm1(-4*beta));

struct PairProbe {
    const Geometry& g;
    Random rng;
    Components blue, fk;
    std::vector<int> blue_label, fk_label;
    std::vector<double> blue_mass, fk_mass;
    explicit PairProbe(const Geometry& graph, Bits seed)
        : g(graph), rng{seed}, blue(g.volume), fk(g.volume), blue_label(g.volume),
          fk_label(g.volume), blue_mass(g.volume), fk_mass(g.volume) {}
    template<class Reporter>
    Row observe(const Chain& a, const Chain& b, Reporter report) {
        blue.reset();
        fk.reset();
        for (auto [u,v] : g.edges) if (b.spin[u]==b.spin[v]) {
            if (a.spin[u]==a.spin[v] && rng()<blue_rate) blue.join(u,v);
            if (rng()<rate) fk.join(u,v);
        }
        for (int i=0; i<g.volume; ++i) {
            blue_label[i]=blue.root(i);
            fk_label[i]=fk.root(i);
        }
        std::vector<int> marked_blue, marked_fk;
        for (auto site:g.sites) {
            int k=blue_label[site.id], c=fk_label[site.id];
            if (blue_mass[k]==0) marked_blue.push_back(k);
            if (fk_mass[c]==0) marked_fk.push_back(c);
            blue_mass[k]+=site.weight/2;
            fk_mass[c]+=site.weight/2;
        }
        Row row{};
        std::array<double,2> colors{};
        for (int k:marked_blue) {
            const double value=blue_mass[k]*blue_mass[k];
            colors[a.spin[k]^b.spin[k]]+=value;
            row[1]+=2*row[0]*value;
            row[0]+=value;
        }
        row[2]=4*colors[0]*colors[1];
        double fk_square_mass=0;
        for (int c:marked_fk) fk_square_mass+=fk_mass[c]*fk_mass[c];
        const double total=row[0]*fk_square_mass;
        // Start with every pair remote. Subtract the exact penalties of only the
        // pairs that intersect or share a nearest-neighbour edge in the host.
        std::unordered_map<Bits,Contact> contacts;
        auto key=[](int k,int c) {return (Bits(k)<<32) | Bits(c);};
        for (int z=0; z<g.volume; ++z) {
            int k=blue_label[z], c=fk_label[z];
            if (blue_mass[k] && fk_mass[c]) contacts[key(k,c)].overlap=true;
        }
        auto visit=[&](int w,int z) {
            const int k=blue_label[w], c=fk_label[z];
            if (blue_label[z]==k || !blue_mass[k] || !fk_mass[c]) return;
            auto& pair=contacts[key(k,c)];
            if ((a.spin[w]^b.spin[w]) != (a.spin[z]^b.spin[z])) ++pair.eligible;
        };
        for (auto [u,v]:g.edges) {visit(u,v);visit(v,u);}
        row[3]=row[4]=total;
        for (const auto& [label,entry]:contacts) {
            const int k=label>>32,c=static_cast<int>(label & 0xffffffffULL);
            const double product=blue_mass[k]*fk_mass[c];
            const double value=product*product;
            row[3]-=value;
            row[4]-=value*(entry.overlap ? 1.0 : -std::expm1(-2*beta*entry.eligible));
        }
        row[5]=total;
        row[6]=fk_square_mass;
        report(*this,marked_blue,marked_fk,contacts);
        for (int k:marked_blue) blue_mass[k]=0;
        for (int c:marked_fk) fk_mass[c]=0;
        return row;
    }
    Row observe(const Chain& a, const Chain& b) {
        return observe(a,b,[](const auto&,const auto&,const auto&,const auto&){});
    }
};

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    const int w=std::atoi(argv[1]), id=std::atoi(argv[2]), burn=std::atoi(argv[3]), count=std::atoi(argv[4]);
    if (w<8 || w>128 || w%8 || id<0 || burn<0 || count<1) return 2;
    Geometry g(w);
    Random seeds{0xc34db174597ULL+Bits(w)*52697+Bits(id)*157163};
    Chain a(g,g.edges,false,id%2,seeds()), b(g,g.edges,false,(id/2)%2,seeds());
    PairProbe probe(g,seeds());
    Row sums{};
    for (int step=-burn;step<count;++step) {
        a.sweep(rate);b.sweep(rate);
        if (step>=0) {
            const auto row=probe.observe(a,b);
            for (size_t i=0;i<sums.size();++i) sums[i]+=row[i];
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    for(double value:sums) std::cout<<' '<<value;
    std::cout<<'\n';
    return 0;
}

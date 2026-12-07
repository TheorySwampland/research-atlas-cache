// One window F, read on both copies of the sewn graph after the first cluster.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"

using Row = std::array<double, 11>;
using Pair = std::array<double, 2>;
constexpr double beta = .221654626;
Bits cut(double probability) { return static_cast<Bits>(std::ldexp(probability, 64)); }

struct SymmetricProbe {
    const Geometry& graph;
    Random rng;
    Components blue, lower_layer, exact, upper;
    std::vector<int> boundary, anchor, used, incident, eligible;
    std::vector<double> weight;
    std::vector<Pair> projected;
    std::vector<unsigned char> removed, seam;
    std::array<Bits, 7> vertical{};
    const Bits rate = cut(-std::expm1(-2*beta));
    const Bits blue_rate = cut(-std::expm1(-4*beta));

    SymmetricProbe(const Geometry& g, Bits seed)
        : graph(g), rng{seed}, blue(g.volume), lower_layer(g.volume),
          exact(g.volume), upper(g.volume), boundary(g.volume), anchor(g.volume),
          incident(g.volume), eligible(g.volume), weight(g.volume), projected(g.volume), removed(g.volume), seam(2*g.width) {
        for (int i = 0; i <= 6; ++i) vertical[i] = cut(-std::expm1(-2*beta*i));
    }
    Pair score(Components& groups) {
        for (const Site& site : graph.sites) if (!removed[site.id]) {
            const double f = site.weight/2;
            const int u = groups.root(site.id);
            if (projected[u] == Pair{}) used.push_back(u);
            projected[u][0] += f;
            const int v = anchor[lower_layer.root(site.id)];
            if (v >= 0) {
                const int root = groups.root(v);
                if (projected[root] == Pair{}) used.push_back(root);
                projected[root][1] += f;
            }
        }
        Pair answer{};
        for (int u : used) {
            auto [first, second] = projected[u];
            answer[0] += first*first;
            answer[1] += first*second;
            projected[u] = {};
        }
        used.clear();
        return answer;
    }
    void choose_slabs() {
        // Exact slab interiors. Refine only the parent of the narrowest central slice.
        const int w = graph.width;
        std::vector<int> count(2*w);
        for (int u = 0; u < graph.volume; ++u) if (removed[u]) ++count[u/(w*w)];
        int h = w;
        for (int z = 7*w/8; z < 9*w/8; ++z)
            if (count[z] < count[h] || (count[z] == count[h] && std::abs(z-w) < std::abs(h-w))) h=z;
        std::fill(seam.begin(), seam.end(), 0);
        const int side = w/4;
        for (int z = side; z < 2*w; z += side) seam[z] = 1;
        for (int width = side; width > 1;) {
            const int begin = (h/width)*width;
            const int child = width%2 ? 1 : width/2;
            for (int z = begin+child; z < begin+width; z += child) seam[z] = 1;
            width = child;
        }
    }
    Row observe(const Chain& a, const Chain& b) {
        blue.reset();
        for (auto [u,v] : graph.edges)
            if (a.spin[u]==a.spin[v] && b.spin[u]==b.spin[v] && rng()<blue_rate) blue.join(u,v);
        for (auto s : graph.sites) {
            const int u = blue.root(s.id);
            if (weight[u]==0) used.push_back(u);
            weight[u] += s.weight/2;
        }
        Row row{};
        Pair colors{};
        for (int u : used) {
            const double amount = weight[u]*weight[u];
            row[1] += 2*row[0]*amount;
            row[0] += amount;
            colors[a.spin[u]^b.spin[u]] += amount;
        }
        row[2] = 4*colors[0]*colors[1];
        double target = row[0]*std::ldexp(double(rng()), -64);
        int k = used.back();
        for (int u : used) if ((target -= weight[u]*weight[u]) <= 0) { k=u; break; }
        for (int u : used) weight[u] = 0;
        used.clear();
        for (int u = 0; u < graph.volume; ++u) removed[u] = blue.root(u)==k;
        choose_slabs();
        const int color = a.spin[k]^b.spin[k], stride = graph.width*graph.width;
        lower_layer.reset(); exact.reset(); upper.reset();
        std::fill(boundary.begin(), boundary.end(), 0);
        std::fill(anchor.begin(), anchor.end(), -1);
        for (auto [u,v] : graph.edges) {
            if (removed[u] || removed[v]) {
                if (removed[u]!=removed[v]) ++boundary[removed[u]?v:u];
                continue;
            }
            if (b.spin[u]==b.spin[v] && rng()<rate) lower_layer.join(u,v);
            const bool open = a.spin[u]==a.spin[v] && rng()<rate;
            if (open) exact.join(u,v);
            const bool is_seam = (u-v==stride && seam[u/stride]);
            if (is_seam ? rng()<rate : open) upper.join(u,v);
        }
        for (int u = 0; u < graph.volume; ++u)
            if (boundary[u] && (a.spin[u]^b.spin[u])!=color && rng()<vertical[boundary[u]]) {
                int& v = anchor[lower_layer.root(u)];
                if (v<0) v=u;
                else { exact.join(u,v); upper.join(u,v); }
            }
        // Sum over the actual vertical activation probabilities. Also test ordinary
        // physical FK clusters at graph distance at least two from the chosen blue cluster.
        std::fill(incident.begin(), incident.end(), 0);
        std::fill(eligible.begin(), eligible.end(), 0);
        for (int z=0; z<graph.volume; ++z) if (boundary[z]) {
            const int c=lower_layer.root(z);
            incident[c]+=boundary[z];
            if ((a.spin[z]^b.spin[z])!=color) eligible[c]+=boundary[z];
        }
        // Pure second-copy components have their final mass before any seam edit.
        for (auto site : graph.sites) if (!removed[site.id]) {
            const int component = lower_layer.root(site.id);

            if (weight[component] == 0) used.push_back(component);
            weight[component] += site.weight/2;
        }
        for (int u : used) {
            const double value = row[0]*weight[u]*weight[u];
            if (anchor[u]<0) row[7] += value;
            row[8] += value*std::exp(-2*beta*eligible[u]);
            row[9] += value*std::exp(-2*beta*incident[u]);
            if (!incident[u]) row[10] += value;
            weight[u] = 0;
        }
        used.clear();
        auto physical = score(exact), edited = score(upper);
        for (int i=0; i<2; ++i) {
            row[3+i] = row[0]*physical[i];
            row[5+i] = row[0]*edited[i];
        }
        return row;
    }
};

int main(int argc,char**argv) {
    if (argc!=5) return 1;
    const int w=std::atoi(argv[1]), id=std::atoi(argv[2]), burn=std::atoi(argv[3]), count=std::atoi(argv[4]);
    if(w<8 || w>128 || w%8 || id<0 || burn<0 || count<1) return 2;
    Geometry g(w);
    Random stream{0x1d95dfabc31ULL+Bits(w)*34033+Bits(id)*125053};
    Chain a(g,g.edges,false,id%2,stream()), b(g,g.edges,false,(id/2)%2,stream());
    SymmetricProbe probe(g,stream());
    Row sums{};
    for(int j=-burn;j<count;++j) {
        a.sweep(probe.rate); b.sweep(probe.rate);
        if(j>=0) {
            const auto row=probe.observe(a,b);
            for(size_t i=0;i<row.size();++i) sums[i]+=row[i];
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    for(double value:sums) std::cout<<' '<<value;
    std::cout<<'\n';
    return 0;
}

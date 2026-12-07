// Restore potential bypasses to the true odd graph using one physical-edge mask.
#include "native-bypass-peel-replay.inc"

namespace native_bypass_peel {

using Bits = std::vector<std::uint8_t>;
constexpr double beta = .221654626;
constexpr int levels = 4;
enum { W, odd_root_meet, odd_roots_meet_outside_windows, odd_roots_meet_at_sampled_end,
       odd_roots_meet_only_at_sampled_ends, odd_roots_have_contact_in_windows, odd_union, full_union, native_V, fields };
using Row = std::array<double,fields>;
using Cuts = std::array<double,levels>;

class Probe {
public:
    Probe(const Graph& graph,std::uint64_t seed)
        : g(graph),rng(seed),window_support(g.n),root_marks{Bits(g.n),Bits(g.n)},odd_mark(g.edges.size()),
          clock(g.edges.size()),odd_components(g.n),masked{Components(g.n),Components(g.n)},
          variance_clusters(g.n),cluster_mass(g.n) {
        for (const auto& window : g.windows)
            for (const auto& [v,w] : window) window_support[v] = w>0;
    }

    static void read(void* context,const Sources& first,const Sources& second,const FKChain& one,const FKChain& two,
                     const std::vector<int>& odd1,const std::vector<int>& odd2) {
        static_cast<Probe*>(context)->measure(first,second,one,two,odd1,odd2);
    }

    static void read_variance(void* context,const FKChain& a,const FKChain& b) {
        auto& probe = *static_cast<Probe*>(context);
        probe.row[native_V] = (probe.variance(a)+probe.variance(b))/2;
    }

    static void read_total(void* context,const Sources& first,const Sources& second,
                           const std::vector<int>& odd1,const std::vector<int>& odd2,
                           const std::vector<int>& sprayed) {
        auto& probe = *static_cast<Probe*>(context);
        probe.total_direction(0,second,odd1,odd2,sprayed);
        probe.total_direction(1,first,odd1,odd2,sprayed);
    }

    Row row{};
    std::array<Cuts,4> cuts{};
    std::array<double,4> total_cuts{};

private:
    const Graph& g;
    Rng rng;
    Bits window_support;
    std::array<Bits,2> root_marks;
    Bits odd_mark,clock;
    Components odd_components;
    std::array<Components,2> masked;
    std::array<std::vector<int>,3> even_by_clock;
    Components variance_clusters;
    std::vector<double> cluster_mass;
    std::vector<int> touched;

    double variance(const FKChain& fk) {
        variance_clusters.reset();
        for (int e : fk.tree) variance_clusters.join(g.edges[e].first,g.edges[e].second);
        double norm = 0;
        for (const auto& window : g.windows) {
            touched.clear();
            for (const auto& [v,w] : window) {
                const int root = variance_clusters.root(v);
                if (cluster_mass[root]==0) touched.push_back(root);
                cluster_mass[root] += w;
            }
            for (int root : touched) {
                const double mass = cluster_mass[root];
                norm += mass*mass;
                cluster_mass[root] = 0;
            }
        }
        return norm/4;
    }

    void mark_odd_root(int color,const Sources& source,const std::vector<int>& odd) {
        odd_components.reset();
        for (int e : odd) odd_components.join(g.edges[e].first,g.edges[e].second);
        const int r = odd_components.root(source.first);
        if (odd_components.root(source.second)!=r) throw std::logic_error("a true odd root missed its own endpoint");
        for (int v = 0; v < g.n; ++v) root_marks[color][v] = odd_components.root(v)==r;
    }

    void draw_clock() {
        // Only the four quarter-intervals of each independent uniform are needed.
        for (std::size_t first=0; first<clock.size(); first+=32) {
            std::uint64_t bits = rng();
            const auto limit = std::min(clock.size(),first+32);
            for (std::size_t e=first; e<limit; ++e,bits>>=2) clock[e] = bits&3;
        }
    }

    void link(const Bits& root,int e) {
        const auto [a,b] = g.edges[e];
        if (!root[a] && !root[b]) masked[0].join(a,b);
        if ((!root[a] || window_support[a]) && (!root[b] || window_support[b])) masked[1].join(a,b);
    }

    void total_direction(int red,const Sources& target,const std::vector<int>& odd1,
                         const std::vector<int>& odd2,const std::vector<int>& sprayed) {
        for (auto& dsu : masked) dsu.reset();
        const auto& root = root_marks[red];
        for (const auto* cohort : {&odd1,&odd2,&sprayed}) for (int e : *cohort) link(root,e);
        for (int trimmed=0; trimmed<2; ++trimmed) {
            auto& dsu = masked[trimmed];
            const int index = 2*trimmed+red;
            total_cuts[index] = dsu.root(target.first)!=dsu.root(target.second);
            if (total_cuts[index]>cuts[index].back())
                throw std::logic_error("full-union cut does not imply the true odd-only cut");
        }
        if (total_cuts[red]<total_cuts[2+red]) throw std::logic_error("window trimming increased a total cut");
    }

    void measure_direction(int red,const Sources& target,const FKChain& fk,const std::vector<int>& odd) {
        draw_clock();
        const auto& root = root_marks[red];
        std::fill(odd_mark.begin(),odd_mark.end(),0);
        for (auto& dsu : masked) dsu.reset();
        for (int e : odd) {
            odd_mark[e] = 1;
            link(root,e);
        }
        for (auto& bucket : even_by_clock) bucket.clear();
        for (const auto* edges : {&fk.tree,&fk.non_tree}) {
            for (int e : *edges) if (!odd_mark[e]) even_by_clock[std::min(2,int(clock[e]))].push_back(e);
        }
        for (int keep=0; keep<levels; ++keep) {
            if (keep) for (int e : even_by_clock[keep-1]) link(root,e);
            const int record = levels-1-keep;
            for (int trimmed=0; trimmed<2; ++trimmed) {
                auto& dsu = masked[trimmed];
                cuts[trimmed*2+red][record] = dsu.root(target.first)!=dsu.root(target.second);
            }
            if (cuts[red][record]<cuts[2+red][record])
                throw std::logic_error("deleting only exterior vertices made more cuts than deleting the whole root");
        }
        if (cuts[red].back()>row[odd_root_meet] || cuts[2+red].back()>row[odd_roots_meet_outside_windows])
            throw std::logic_error("mandatory odd path intersection missed the original source roots");
    }

    void measure(const Sources& first,const Sources& second,const FKChain& one,const FKChain& two,
                 const std::vector<int>& odd1,const std::vector<int>& odd2) {
        row[W] = first.mass*second.mass;
        mark_odd_root(0,first,odd1);
        mark_odd_root(1,second,odd2);
        bool other_overlap = false;
        for (int v=0; v<g.n; ++v) {
            if (!root_marks[0][v] || !root_marks[1][v]) continue;
            row[odd_root_meet] = 1;
            const bool endpoint = v==first.first || v==first.second || v==second.first || v==second.second;
            row[odd_roots_meet_at_sampled_end] = row[odd_roots_meet_at_sampled_end] || endpoint;
            row[odd_roots_have_contact_in_windows] = row[odd_roots_have_contact_in_windows] || window_support[v];
            row[odd_roots_meet_outside_windows] = row[odd_roots_meet_outside_windows] || !window_support[v];
            other_overlap |= !endpoint;
        }
        row[odd_roots_meet_only_at_sampled_ends] = row[odd_root_meet] && !other_overlap;
        measure_direction(0,second,two,odd2);
        measure_direction(1,first,one,odd1);
    }
};

} // namespace native_bypass_peel

int main(int argc,char** argv) {
    using namespace native_bypass_peel;
    try {
        if (argc!=11) throw std::invalid_argument("expected L, three native seeds, peel seed, burn, kept, bin, data, audit");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[6]),kept=std::stoi(argv[7]),bin=std::stoi(argv[8]);
        if (side<8 || burn<0 || bin<1 || kept<bin || kept%bin) throw std::invalid_argument("invalid periodic peel replay setting");
        const Graph graph(side,true);
        Experiment experiment(graph,beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        Probe probe(graph,std::stoull(argv[5]));
        std::ofstream data(argv[9],std::ios::binary),audit(argv[10]);
        data.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i=0; i<burn; ++i) experiment.burn();
        const auto variance_readout = side==64 ? Probe::read_variance : nullptr;
        for (int k=0; k<kept; k+=bin) {
            Sample total{};
            for (int i=0; i<bin; ++i) {
                probe.row = {};
                probe.cuts = {};
                probe.total_cuts = {};
                const auto row = experiment.read(nullptr,k+i,0,Probe::read,&probe,variance_readout,Probe::read_total);
                if (probe.row[W]!=row[mass_product] || probe.row[W]*probe.row[odd_root_meet]>row[weighted_parity_meet] ||
                    row[weighted_parity_meet]>row[weighted_meet])
                    throw std::logic_error("native matched weight or odd-root ordering changed");
                probe.row[odd_union] = row[weighted_parity_meet]>0;
                probe.row[full_union] = row[weighted_meet]>0;
                for (double cut : probe.total_cuts)
                    if (cut>probe.row[full_union]) throw std::logic_error("total cut failed to certify an original union hit");
                data.write(reinterpret_cast<const char*>(probe.row.data()),probe.row.size()*sizeof(double));
                for (const auto& arm : probe.cuts)
                    data.write(reinterpret_cast<const char*>(arm.data()),arm.size()*sizeof(double));
                data.write(reinterpret_cast<const char*>(probe.total_cuts.data()),probe.total_cuts.size()*sizeof(double));
                for (int j=0; j<columns; ++j) total[j] += row[j];
            }
            for (int j=0; j<columns; ++j) audit << total[j]/bin << (j+1==columns ? '\n' : ' ');
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

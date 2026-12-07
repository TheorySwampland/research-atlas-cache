// A finite-strength endpoint on a frozen set of native neutral axial bonds.
#include "height-neutral-tree-forest.inc"

namespace strong_tree {

using neutral_port::NeutralGraph;
using neutral_port::PortLaw;
using neutral_port::RunStage;
using neutral_tree::EdgeClock;
using neutral_tree::ForestReport;
using Word = std::uint64_t;
constexpr int before_fields = neutral_tree::before_fields;
enum Field { P_strong, P_middle, P_native, delta_D, reachable, native_hit, short_loss, twice_loss,
             mutable_frozen, mutable_after_fixed, mutable_touching_expanded_source, fixed_tried, fixed_open,
             fixed_hit, path_length, tree_edges, rejected_edges, fields };
using Row = std::array<double,fields>;

class Probe {
public:
    Probe(const Graph& graph,Word clock_seed)
        : g(graph),neutral_rng(clock_seed),forest(g.n),fixed(g.n) {}

    static void observe(void* context,NeutralGraph& state,const std::array<RunStage,3>& stages,
                        const std::vector<std::uint8_t>& coin,int s,int t) {
        static_cast<Probe*>(context)->read(state,stages,coin,s,t);
    }

    Row row{};

private:
    const Graph& g;
    Rng neutral_rng;
    PortLaw law;
    const double strong = 1-law.p/2, middle = std::sqrt(law.p*strong), loss_unit = -std::log(law.p);
    ForestReport forest;
    Components fixed;
    std::array<std::vector<EdgeClock>,3> mutable_keys;
    std::vector<int> incoming;

    static bool adjustable(int edge,int a,int b,int S,int T) {
        return edge%3 == 0 && a != S && a != T && b != S && b != T;
    }

    void read(NeutralGraph& state,const std::array<RunStage,3>& stages,
              const std::vector<std::uint8_t>& coin,int source,int target) {
        const int S = state.components.root(source), T = state.components.root(target);
        fixed.reset();
        forest.reset();
        for (int level = 0; level < 3; ++level) {
            auto& selected = mutable_keys[level];
            selected.clear();
            // Preserve the earlier neutral clock assigned to each physical
            // bond, whether this experiment adjusts it or leaves it native.
            for (int e : stages[level].neutral) {
                const auto [a,b] = g.edges[e];
                const int x = state.components.root(a), y = state.components.root(b);
                const double raw = uniform(neutral_rng);
                const double u = coin[e] ? law.p*raw : law.p+(1-law.p)*raw;
                if ((u < law.p) != bool(coin[e])) throw std::logic_error("neutral clock changed its native bit");
                if (adjustable(e,x,y,S,T)) selected.push_back({x,y,e,u});
            }
            row[mutable_frozen] += selected.size();
            for (int e : stages[level].eligible) {
                const auto [a,b] = g.edges[e];
                const int x = state.components.root(a), y = state.components.root(b);
                if (x == y || adjustable(e,x,y,S,T)) continue;
                ++row[fixed_tried];
                if (coin[e]) {
                    ++row[fixed_open];
                    fixed.join(x,y);
                }
            }
        }
        const int enlarged_S = fixed.root(S), enlarged_T = fixed.root(T);
        if (enlarged_S == enlarged_T) {
            for (int j : {P_strong,P_middle,P_native,reachable,native_hit,short_loss,twice_loss,fixed_hit}) row[j] = 1;
            return;
        }
        auto native = fixed;
        for (const auto& cohort : mutable_keys) {
            incoming.clear();
            for (auto e : cohort) {
                e.a = fixed.root(e.a);
                e.b = fixed.root(e.b);
                if (e.a == e.b) continue;
                ++row[mutable_after_fixed];
                row[mutable_touching_expanded_source] += e.a == enlarged_S || e.a == enlarged_T ||
                                                        e.b == enlarged_S || e.b == enlarged_T;
                if (e.u < law.p) native.join(e.a,e.b);
                incoming.push_back(forest.include(e));
            }
            forest.kruskal(incoming);
        }
        forest.finalize();
        row[tree_edges] = forest.carried.size();
        row[rejected_edges] = forest.rejected.size();
        row[native_hit] = native.root(enlarged_S) == native.root(enlarged_T);
        if (forest.tree_root[enlarged_S] != forest.tree_root[enlarged_T]) {
            if (row[native_hit]) throw std::logic_error("native connection has no mutable forest route");
            return;
        }
        row[reachable] = 1;
        double d_strong = 0, d_middle = 0, d_native = 0;
        int a = enlarged_S,b = enlarged_T;
        bool threshold_path = true;
        const auto cost = [](double c,double t) { return c > t ? std::log(c/t) : 0; };
        while (a != b) {
            if (forest.depth[a] < forest.depth[b]) std::swap(a,b);
            const int e = forest.parent_edge[a];
            if (e < 0) throw std::logic_error("mutable path lost its forest root");
            const double cap = forest.caps[e];
            d_strong += cost(cap,strong);
            d_middle += cost(cap,middle);
            d_native += cost(cap,law.p);
            ++row[path_length];
            threshold_path &= forest.edges[e].u < law.p;
            a = forest.parent[a];
        }
        row[P_strong] = std::exp(-d_strong);
        row[P_middle] = std::exp(-d_middle);
        row[P_native] = std::exp(-d_native);
        row[delta_D] = d_native-d_strong;
        row[short_loss] = row[delta_D] <= loss_unit+1e-12;
        row[twice_loss] = row[delta_D] <= 2*loss_unit+1e-12;
        if (row[native_hit] != threshold_path || row[P_native] > row[P_middle] ||
            row[P_middle] > row[P_strong] || row[delta_D] < 0)
            throw std::logic_error("native threshold or ordered strong-end continuation failed");
    }
};

} // namespace strong_tree

int main(int argc,char** argv) {
    using namespace strong_tree;
    try {
        if (argc != 14)
            throw std::invalid_argument("expected L32, three archived seeds, burn, kept, bin, four bond seeds, raw, audit");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), kept = std::stoi(argv[6]), bin = std::stoi(argv[7]);
        if (side != 32 || burn < 0 || bin <= 0 || kept < bin || kept%bin)
            throw std::invalid_argument("invalid axial tree replay sizes");
        const Graph graph(side,true);
        Experiment experiment(graph,neutral_port::beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        neutral_port::Probe old(graph,side,std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        Probe tree(graph,std::stoull(argv[11]));
        old.set_arrival_observer(Probe::observe,&tree);
        std::ofstream output(argv[12],std::ios::binary), audit(argv[13]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                old.row = {};
                tree.row = {};
                const auto row = experiment.read(nullptr,k+i,0,neutral_port::Probe::observe,&old);
                if (old.row[4]) {
                    for (int j : {P_strong,P_middle,P_native,reachable,native_hit,short_loss,twice_loss,fixed_hit})
                        tree.row[j] = 1;
                }
                output.write(reinterpret_cast<const char*>(old.row.data()),before_fields*sizeof(double));
                output.write(reinterpret_cast<const char*>(tree.row.data()),tree.row.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += row[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

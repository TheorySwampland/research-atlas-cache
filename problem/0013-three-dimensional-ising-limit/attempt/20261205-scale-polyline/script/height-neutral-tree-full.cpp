// Put both source components and every unexposed physical bond in one MSF.
#include "height-neutral-tree-forest.inc"

namespace full_tree {

using neutral_port::NeutralGraph;
using neutral_port::PortLaw;
using neutral_port::RunStage;
using neutral_tree::EdgeClock;
using neutral_tree::ForestReport;
using Word = std::uint64_t;
constexpr int fields = 13, before_fields = neutral_tree::before_fields;
using Row = std::array<double,fields>;

class Probe {
public:
    Probe(const Graph& graph,int side,Word common,Word ports)
        : g(graph),side(side),neutral_rng(common),port_rng(ports),forest(g.n),physical(g.n) {}

    static void observe(void* context,NeutralGraph& state,const std::array<RunStage,3>& stages,
                        const std::vector<std::uint8_t>& coin,int s,int t) {
        static_cast<Probe*>(context)->read(state,stages,coin,s,t);
    }

    Row row{};

private:
    const Graph& g;
    int side;
    Rng neutral_rng,port_rng;
    PortLaw law;
    ForestReport forest;
    Components physical;
    std::vector<int> pending;

    void read(NeutralGraph& state,const std::array<RunStage,3>& stages,
              const std::vector<std::uint8_t>& coin,int source,int target) {
        const int S = state.components.root(source), T = state.components.root(target);
        physical.reset();
        forest.reset();
        const auto install = [&](int e,int a,int b,Rng& rng) {
            const double raw = uniform(rng);
            const double u = coin[e] ? law.p*raw : law.p+(1-law.p)*raw;
            if ((u<law.p) != bool(coin[e])) throw std::logic_error("clock changed its native threshold bit");
            if (u<law.p) physical.join(a,b);
            pending.push_back(forest.include({a,b,e,u}));
        };
        for (int level = 0; (8<<level) <= side; ++level) {
            pending.clear();
            for (int e : stages[level].neutral) {
                const auto [a,b] = g.edges[e];
                install(e,state.components.root(a),state.components.root(b),neutral_rng);
                ++row[8];
            }
            for (int e : stages[level].eligible) {
                const auto [a,b] = g.edges[e];
                const int u = state.components.root(a), v = state.components.root(b);
                if (u==v || (u!=S && u!=T && v!=S && v!=T)) continue;
                install(e,u,v,port_rng);
                ++row[9];
            }
            forest.kruskal(pending);
        }
        forest.finalize();
        row[1] = -1;
        row[4] = physical.root(S)==physical.root(T);
        row[10] = forest.carried.size();
        row[11] = forest.rejected.size();
        if (forest.tree_root[S] != forest.tree_root[T]) {
            if (row[4]) throw std::logic_error("all native keys join sources with no tree route");
            return;
        }
        const double bound = -std::log(law.p);
        double distance = 0;
        bool threshold_path = true;
        int a = S,b = T;
        while (a != b) {
            if (forest.depth[a] < forest.depth[b]) std::swap(a,b);
            const int edge = forest.parent_edge[a];
            if (edge < 0) throw std::logic_error("unique source tree path left its root");
            const double cap = forest.caps[edge];
            distance += cap > law.p ? std::log(cap/law.p) : 0;
            threshold_path &= forest.edges[edge].u < law.p;
            ++row[5];
            row[12] += cap < 1;
            a = forest.parent[a];
        }
        row[0] = 1;
        row[1] = distance;
        row[2] = std::exp(-distance);
        row[3] = std::exp(-row[5]*bound);
        row[6] = distance <= bound+1e-12;
        row[7] = distance <= 2*bound+1e-12;
        if (row[4] != threshold_path || row[2]+1e-15 < row[3])
            throw std::logic_error("tree and full native threshold geometry disagree");
    }
};

} // namespace full_tree

int main(int argc,char** argv) {
    using namespace full_tree;
    try {
        if (argc != 15)
            throw std::invalid_argument("expected side, three archived seeds, burn, kept, bin, five bond seeds, raw, audit");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), kept = std::stoi(argv[6]), bin = std::stoi(argv[7]);
        if (side != 32 || burn < 0 || bin <= 0 || kept < bin || kept%bin)
            throw std::invalid_argument("invalid full tree replay sizes");
        const Graph graph(side,true);
        Experiment experiment(graph,neutral_port::beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        neutral_port::Probe old(graph,side,std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        Probe tree(graph,side,std::stoull(argv[11]),std::stoull(argv[12]));
        old.set_arrival_observer(Probe::observe,&tree);
        std::ofstream output(argv[13],std::ios::binary), audit(argv[14]);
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
                    for (int j : {0,2,3,4,6,7}) tree.row[j] = 1;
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

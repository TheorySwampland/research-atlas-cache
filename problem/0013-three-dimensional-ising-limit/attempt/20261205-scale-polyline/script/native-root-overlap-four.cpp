// Read positive losses for the two genuinely distinct windows left by a magnetic red pair.
#include "native-root-overlap-gate-lib.inc"
#include "native-ordered-core-lib.inc"
#ifdef NATIVE_ROOT_OVERLAP_FOUR_RED_DISTANCE
#include "native-star-red-distance.hpp"
#endif
#ifdef NATIVE_ROOT_OVERLAP_FOUR_PRODUCT_GATES
#include "native-root-overlap-four-product-gate.hpp"
#endif
#ifdef NATIVE_ROOT_OVERLAP_FOUR_REWEIGHT
#include "native-root-overlap-four-reweight.hpp"
#endif

namespace native_root_overlap_four {

using namespace native_root_overlap_gate;
using native_ordered_core::PairSampler;

struct Trial {
    int red_chain=0,red_draw=0,partner=0,blue_chain=0,blue_draw=0;
    Word endpoint_seed=0,parity_seed=0;
    double mass=0;
    Snapshot red,blue;
};

constexpr int mixed_count=2;
class DistinctGates {
public:
    DistinctGates(const Graph& graph,const Bonds& bonds,int side,double seam)
        : graph(graph), gate(graph,bonds,side,seam), masses(graph.n) {}

    void select(int partner) {
        int n=0;
        for (int j=1; j<4; ++j) if (j!=partner) windows[n++]=j;
        gate.select_pair(windows[0],windows[1]);
    }

    void prepare(const Odd& red,const std::vector<Edge>& incident,const Window& marks) {
        root=&red;
        gate.prepare(red,incident,marks);
        total={};
        squares={};
    }

    void observe(Components& exterior,const std::vector<std::uint8_t>& eps) {
        gate.observe(exterior,eps);
    }

    void observe_final(Components& joined,const std::vector<std::uint8_t>& eps) {
        touched.clear();
        for (int q=0; q<2; ++q) for (const auto& [v,w] : graph.windows[windows[q]]) {
            const int id=joined.root(v);
            auto& m=masses[id];
            if (m==std::array<double,6>{}) touched.push_back(id);
            const int part=root->contains(v) ? 2 : eps[v];
            m[2*part+q]+=w;
        }
        double outside=0,incident=0;
        for (int id : touched) {
            auto& m=masses[id];
            outside+=2*(m[0]*m[3]+m[1]*m[2]);
            incident+=m[4]*(m[1]+m[3]+m[5])+m[5]*(m[0]+m[2]);
            m={};
        }
        const std::array<double,mixed_count> score{outside+incident,outside};
        for (int q=0; q<mixed_count; ++q) {
            total[q]+=score[q];
            squares[q]+=score[q]*score[q];
        }
    }

    void write_scores(std::ostream& out,int repeats) {
        std::array<double,2*mixed_count> full{};
        for (int q=0; q<mixed_count; ++q) {
            full[q]=total[q]/repeats;
            const double centered=squares[q]-total[q]*total[q]/repeats;
            full[mixed_count+q]=std::max(0.,centered)/(repeats*(repeats-1));
        }
        write(out,full);
        write(out,gate.finish(repeats));
    }

private:
    const Graph& graph;
    Gates gate;
    const Odd* root=nullptr;
    std::array<int,2> windows{};
    std::vector<std::array<double,6>> masses;
    std::vector<int> touched;
    std::array<double,mixed_count> total{},squares{};
};

#ifdef NATIVE_ROOT_OVERLAP_FOUR_RED_DISTANCE
class DistinctRedDistance : public native_star_window::RedDistanceScores {
public:
    DistinctRedDistance(const Graph& graph,const Bonds& bonds,int,double seam)
        : RedDistanceScores(graph,bonds,seam) {}

    void select(int partner) {
        std::array<int,2> windows{};
        int n=0;
        for (int j=1; j<4; ++j) if (j!=partner) windows[n++]=j;
        select_pair(windows[0],windows[1]);
    }

    void write_scores(std::ostream& out,int repeats) const { write(out,finish_pair(repeats)); }
};
using ReplayObserver=DistinctRedDistance;
#else
using ReplayObserver=DistinctGates;
#endif

void copy_bonds(const FKChain& frame,Snapshot& copy) {
    copy.open.reserve(frame.tree.size()+frame.non_tree.size());
    copy.open.insert(copy.open.end(),frame.tree.begin(),frame.tree.end());
    copy.open.insert(copy.open.end(),frame.non_tree.begin(),frame.non_tree.end());
}

void reconstruct(const Graph& graph,const Bonds& bonds,int burn,int kept,const std::array<Word,3>& seeds,
                 std::vector<Trial>& trials,bool keep_blue=true) {
    PairTest read_root(graph);
    PairSampler pairs(graph);
    Parity parity(graph.n,graph.edges);
    for (int chain=0; chain<3; ++chain) {
        std::vector<std::vector<Trial*>> reds(kept),blues(kept);
        for (auto& row : trials) {
            if (row.red_chain==chain) reds.at(row.red_draw).push_back(&row);
            if (keep_blue && row.blue_chain==chain) blues.at(row.blue_draw).push_back(&row);
        }
        SoftFK chain_run(graph,bonds,seeds[chain]);
        FKChain frame(graph,beta,0);
        for (int i=0; i<burn; ++i) chain_run.sweep(frame);
        for (int i=0; i<kept; ++i) {
            chain_run.sweep(frame);
            if (!reds[i].empty()) pairs.load(frame);
            for (Trial* trial : reds[i]) {
                const auto ends=pairs.draw(trial->partner,trial->endpoint_seed);
                trial->red.mass=ends.mass;
                Rng parity_coins(trial->parity_seed);
                parity.sample(frame.tree,frame.non_tree,ends.first,ends.second,parity_coins);
                read_root.fill(trial->red.root,ends,parity.odd);
                copy_bonds(frame,trial->red);
            }
            for (Trial* trial : blues[i]) copy_bonds(frame,trial->blue);
        }
    }
}

} // namespace native_root_overlap_four

int main(int argc,char** argv) {
    using namespace native_root_overlap_four;
    try {
        if (argc!=12) throw std::invalid_argument("expected geometry, archive seeds, observation seed/count, plan and result");
        const int L=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),repeats=std::stoi(argv[9]);
        if (L!=2*std::stoi(argv[2]) || (L!=16 && L!=32 && L!=64))
            throw std::invalid_argument("invalid distinct-window replay geometry or settings");
#ifdef NATIVE_ROOT_OVERLAP_FOUR_REWEIGHT
        if (repeats!=0) throw std::invalid_argument("the ordinary FK partition readout uses no additional coins");
#else
        if (repeats<2) throw std::invalid_argument("at least two observations are required");
#endif
        const Graph graph=window_host(L,L/2);
        const double seam=std::pow(double(L),-.75);
        const Bonds bonds(graph,L,seam);
        std::ifstream plan(argv[10]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> trials(n);
        for (auto& row : trials) {
            plan>>row.red_chain>>row.red_draw>>row.partner>>row.blue_chain>>row.blue_draw>>row.endpoint_seed>>row.parity_seed;
            if (row.red_chain==row.blue_chain || row.partner<1 || row.partner>3)
                throw std::invalid_argument("blue graph must come from an independent original FK chain");
        }
        const std::array<Word,3> chains{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])};
#ifdef NATIVE_ROOT_OVERLAP_FOUR_PRODUCT_GATES
        reconstruct(graph,bonds,burn,kept,chains,trials,false);
        IndependentGates observer(graph,bonds,seam,std::stoull(argv[8]));
#elif defined(NATIVE_ROOT_OVERLAP_FOUR_REWEIGHT)
        reconstruct(graph,bonds,burn,kept,chains,trials);
        OrdinaryDecomposition observer(graph);
#else
        reconstruct(graph,bonds,burn,kept,chains,trials);
        ReplayObserver observer(graph,bonds,L,seam);
        Overlap overlap(graph,std::stoull(argv[8]));
#endif
        std::ofstream out(argv[11],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (auto& row : trials) {
            write(out,std::array{double(row.red_chain),double(row.red_draw),double(row.partner),
                                 double(row.blue_chain),double(row.blue_draw),row.red.mass,
                                 double(row.red.root.first),double(row.red.root.second)});
#ifdef NATIVE_ROOT_OVERLAP_FOUR_PRODUCT_GATES
            write(out,observer.read(row.red,row.partner,repeats));
#elif defined(NATIVE_ROOT_OVERLAP_FOUR_REWEIGHT)
            write(out,observer.read(row.red,row.blue,row.partner));
#else
            observer.select(row.partner);
            overlap.read(row.red,row.blue,repeats,observer);
            observer.write_scores(out,repeats);
#endif
        }
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}

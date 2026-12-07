// Calibrate the true vacuum completion on selected archived reached graphs.
#define NATIVE_BYPASS_FOUR_TIP_LIBRARY
#include "native-bypass-four-tip.cpp"
#include <span>

namespace native_bypass_four_tip_vacuum {

using namespace native_bypass_four_tip;
constexpr int reached_arms=4, outcomes=5;
using Counts=std::array<double,outcomes>;
using Header=std::array<double,13>;

struct Report {
    int chain=0,draw=0;
    Word seed_hot=0,seed_cold=0;
    Header metadata{};
    Tips original{};
    std::vector<int> odd;
    std::array<Reached,reached_arms> graphs;
};

void freeze(const Graph& g,const Bonds& bonds,int side,int width,int burn,const std::array<std::array<Word,4>,3>& seeds,
            std::vector<Report>& reports) {
    for (int i=0; i<3; ++i) {
        int last=-1;
        for (const auto& report : reports) if (report.chain==i) last=std::max(last,report.draw);
        if (last<0) continue;
        const auto& stream=seeds[i];
        SoftFK sw(g,bonds,stream[0]);
        FKChain fk(g,beta,0);
        FourSources source(g,stream[1]);
        FourParity parity(g,stream[2]);
        Route route(g,bonds,side,width,stream[3]);
        for (int j=0; j<burn; ++j) sw.sweep(fk);
        for (int d=0; d<=last; ++d) {
            sw.sweep(fk);
            Tips tips;
            const auto mass=source.draw(fk,tips);
            if (mass[0]>0) parity.sample(fk,tips);
            for (auto& report : reports) {
                if (report.chain!=i || report.draw!=d) continue;
                if (mass[0]<=0) throw std::logic_error("the frozen first-stopping report has no source weight");
                report.original=tips;
                report.odd=parity.odd;
                report.metadata={double(i),double(d),mass[0],double(tips[0]),double(tips[1]),double(tips[2]),double(tips[3])};
                route.initial(tips,report.odd);
                for (int a=0; a<2; ++a) {
                    std::array<Reached,2> states;
                    const auto route_report=route.run(tips,a!=0,&states);
                    report.metadata[7+3*a]=route_report.first[1][0];
                    report.metadata[8+3*a]=route_report.end[0];
                    report.metadata[9+3*a]=route_report.end[5];
                    if (report.metadata[7+3*a]!=double(states[0].removed.size()) ||
                            report.metadata[8+3*a]!=double(states[1].removed.size()))
                        throw std::logic_error("physical edge mask is not the saved shared query history");
                    for (int k=0; k<2; ++k) report.graphs[2*a+k]=std::move(states[k]);
                }
            }
        }
    }
}

class Vacuum {
public:
    Vacuum(const Graph& graph,const Bonds& bonds,int arms)
        : g(graph),bonds(bonds),color(g.n),allowed(g.edges.size()),parity(g.n,g.edges) {
        for (int k=0; k<arms; ++k) states.emplace_back(g.n);
        mask=static_cast<std::uint8_t>((1u<<arms)-1);
    }

    void load(std::span<const Reached> observed,const std::vector<int>& source) {
        if (observed.size()!=states.size()) throw std::logic_error("unexpected number of reached vacuum graphs");
        std::fill(allowed.begin(),allowed.end(),mask);
        for (std::size_t k=0; k<states.size(); ++k) {
            states[k].tips=observed[k].tips;
            for (int e : observed[k].removed) allowed[e]&=~(1u<<k);
        }
        original=&source;
        for (std::size_t k=0; k<states.size(); ++k) {
            auto& state=states[k];
            state.join.reset();
            for (int e : source) if (allowed[e]&(1u<<k)) unite(state.join,e);
            state.odd_already=connected(state);
        }
    }

    void begin(Word seed,bool cold) {
        Rng roles(seed);
        cluster_coins.seed(roles());
        odd_coins.seed(roles());
        sprinkle_coins.seed(roles());
        recolor();
        if (cold) std::fill(color.begin(),color.end(),0);
        for (auto& state : states) state.spin=color;
    }

    void burn(int n) {
        for (int j=0; j<n; ++j) sweep(false);
    }

    std::array<std::array<double,reached_arms>,2> read(int n) {
        std::array<std::array<double,reached_arms>,2> result{};
        for (auto& half : result) {
            for (int j=0; j<n/2; ++j) {
                const unsigned hit=sweep(true);
                for (std::size_t k=0; k<states.size(); ++k) half[k]+=(hit>>k)&1u;
            }
            for (auto& value : half) value/=n/2;
        }
        return result;
    }

private:
    struct Arm {
        explicit Arm(int n) : fk(n),join(n),spin(n) {}
        Components fk,join;
        std::vector<std::uint8_t> spin;
        std::vector<int> tree,non_tree;
        Tips tips;
        bool odd_already=false;
    };

    const Graph& g;
    const Bonds& bonds;
    std::vector<Arm> states;
    std::vector<std::uint8_t> color,allowed;
    unsigned mask=0;
    Parity parity;
    std::vector<int> sprinkle;
    const std::vector<int>* original=nullptr;
    Rng cluster_coins,odd_coins,sprinkle_coins;

    void recolor() {
        for (std::size_t i=0; i<color.size(); i+=64) {
            Word key=cluster_coins();
            for (std::size_t j=i; j<std::min(i+64,color.size()); ++j,key>>=1) color[j]=key&1u;
        }
    }

    void unite(Components& dsu,int e) {
        const auto [a,b]=g.edges[e];
        dsu.join(a,b);
    }

    static bool connected(Arm& s) {
        const int root=s.join.root(s.tips[0]);
        return s.join.root(s.tips[1])==root && s.join.root(s.tips[2])==root && s.join.root(s.tips[3])==root;
    }

    unsigned sweep(bool keep) {
        for (auto& state : states) {
            state.fk.reset();
            state.tree.clear();
            state.non_tree.clear();
        }
        for (int e=0; e<int(g.edges.size()); ++e) {
            if ((cluster_coins()>>11)>=bonds.cutoff[bonds.kind[e]]) continue;
            const auto [a,b]=g.edges[e];
            for (unsigned bits=allowed[e]; bits; bits&=bits-1) {
                auto& s=states[std::countr_zero(bits)];
                if (s.spin[a]==s.spin[b]) (s.fk.join(a,b) ? s.tree : s.non_tree).push_back(e);
            }
        }
        recolor();
        for (auto& s : states) for (int v=0; v<g.n; ++v) s.spin[v]=color[s.fk.root(v)];
        if (!keep) return 0;
        sprinkle.clear();
        for (int k=0; k<2; ++k) {
            const auto& keys=bonds.physical[k];
            const auto gap=[&] {
                const double jump=std::log1p(-uniform(sprinkle_coins))/bonds.log_even_closed[k];
                return static_cast<std::size_t>(std::min(jump,double(keys.size())));
            };
            for (std::size_t j=gap(); j<keys.size(); j+=gap()+1) sprinkle.push_back(keys[j]);
        }
        unsigned hits=0;
        for (std::size_t k=0; k<states.size(); ++k) {
            auto& s=states[k];
            const unsigned arm=1u<<k;
            if (s.odd_already) { hits|=arm; continue; }
            s.join.reset();
            for (int e : *original) if (allowed[e]&arm) unite(s.join,e);
            parity.sample(s.tree,s.non_tree,0,0,odd_coins);
            for (int e : parity.odd) unite(s.join,e);
            for (int e : sprinkle) if (allowed[e]&arm) unite(s.join,e);
            if (connected(s)) hits|=arm;
        }
        return hits;
    }
};

void measure(const Graph& g,const Bonds& bonds,const std::vector<Report>& reports,int hot_burn,int kept,
             Word initial_hot,Word initial_cold,std::ostream& out) {
    Vacuum initial(g,bonds,1),reached(g,bonds,reached_arms);
    std::vector<std::array<std::array<Counts,2>,2>> measured(reports.size());
    for (bool cold : {false,true}) {
        initial.begin(cold ? initial_cold : initial_hot,cold);
        const std::array<Reached,1> first{{{reports.front().original,{}}}};
        initial.load(first,reports.front().odd);
        initial.burn(hot_burn);
        for (std::size_t j=0; j<reports.size(); ++j) {
            const auto& report=reports[j];
            const std::array<Reached,1> full{{{report.original,{}}}};
            initial.load(full,report.odd);
            const auto zero=initial.read(kept);
            reached.load(report.graphs,report.odd);
            reached.begin(cold ? report.seed_cold : report.seed_hot,cold);
            reached.burn(hot_burn);
            const auto trail=reached.read(kept);
            for (int k=0; k<2; ++k) {
                auto& row=measured[j][cold][k];
                row[0]=zero[k][0];
                std::copy(trail[k].begin(),trail[k].end(),row.begin()+1);
            }
        }
    }
    for (std::size_t j=0; j<reports.size(); ++j) {
        write(out,reports[j].metadata);
        for (const auto& start : measured[j]) for (const auto& half : start) write(out,half);
    }
}

} // namespace native_bypass_four_tip_vacuum

int main(int argc,char** argv) {
    using namespace native_bypass_four_tip_vacuum;
    try {
        if (argc!=22) throw std::invalid_argument("expected geometry, sweep lengths, two independent initial seeds, 12 archive seeds, a plan and an output");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),native_burn=std::stoi(argv[3]);
        const int warm=std::stoi(argv[4]),kept=std::stoi(argv[5]);
        const Word initial_hot=std::stoull(argv[6]),initial_cold=std::stoull(argv[7]);
        if (side!=2*width || (side!=16 && side!=32) || native_burn<0 || warm<1 || kept<2 || kept%2)
            throw std::invalid_argument("invalid conditional vacuum geometry or sweep length");
        std::array<std::array<Word,4>,3> seeds;
        for (int k=0; k<3; ++k) for (int j=0; j<4; ++j) seeds[k][j]=std::stoull(argv[8+4*k+j]);
        std::ifstream plan(argv[20]);
        std::ofstream out(argv[21],std::ios::binary);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        int n;
        plan >> n;
        if (n<1) throw std::invalid_argument("empty physical query-selection plan");
        std::vector<Report> selected(n);
        for (auto& r : selected) {
            plan >> r.chain >> r.draw >> r.seed_hot >> r.seed_cold;
            if (r.chain<0 || r.chain>2 || r.draw<0 || r.seed_hot==r.seed_cold)
                throw std::invalid_argument("invalid physical query-selection slot");
        }
        const Graph g=window_host(side,width);
        const Bonds bonds(g,side,std::pow(double(side),-.75));
        freeze(g,bonds,side,width,native_burn,seeds,selected);
        measure(g,bonds,selected,warm,kept,initial_hot,initial_cold,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Same-state, same-coin controls for the final stage of exterior FK heat bath.
#include "native-four-wired-rollback.inc"

namespace native_four_wired_control {

using namespace native_four_wired_sweep;

class Control {
public:
    Control(const Graph& graph,const Bonds& bonds,int side,double seam)
        : g(graph), bonds(bonds), side(side), count(std::bit_width(unsigned(side))-2), hard(g.n), soft(g.n),
          measured(g.n), incident(count), near(g.n), mass(g.n) {
        const std::array<double,2> J{beta,seam};
        for (int k=0; k<2; ++k) {
            const double v=std::expm1(2*J[k]);
            closed_rate[k]=Word(std::tanh(J[k])*0x1p53);
            soft_rate[k]=Word((v/(v+std::sqrt(2.)))*0x1p53);
            open_rate[k]=Word(-std::expm1(-2*J[k])*0x1p53);
        }
    }

    void read(const Trial& trial,const Bits& red,const Bits& blue,Word seed,std::ostream& out) {
#ifdef NATIVE_FOUR_ALL_SOFT
        auto ordinary=prepare(trial,red,blue), all_soft=ordinary;
        Rng coins(seed);
        uniforms.resize(links.size());
        for (int level=0; level<count; ++level) {
            for (auto& u : uniforms) u=coins()>>11;
            advance(ordinary,0);
            advance(all_soft,0,level+1);
            for (std::size_t e=0; e<links.size(); ++e) if (ordinary[e]>all_soft[e])
                throw std::logic_error("all-soft update lost the paired exterior edge order");
            write(out,score(ordinary));
            write(out,score(all_soft));
        }
#else
        auto ordinary=prepare(trial,red,blue), gradual=ordinary, early=ordinary;
        Rng coins(seed);
        uniforms.resize(links.size());
        for (int level=0; level<count; ++level) {
            for (auto& u : uniforms) u=coins()>>11;
            if (level==count-1) {
                held=gradual;
                half=gradual;
                advance(held,level);
                advance(half,level,count);
            }
            advance(ordinary,0);
            advance(gradual,level+1);
            advance(early,count);
            for (std::size_t e=0; e<links.size(); ++e) {
                if (ordinary[e]>gradual[e] || gradual[e]>early[e] ||
                    (level==count-1 && (ordinary[e]>held[e] || held[e]>half[e] || half[e]>gradual[e])))
                    throw std::logic_error("the scan violated the paired subgraph order");
            }
            write(out,score(ordinary));
            write(out,score(gradual));
            write(out,score(early));
        }
        write(out,score(held));
        write(out,score(half));
#endif
    }

private:
    using State=std::vector<std::uint8_t>;
    struct Link { int a,b; std::uint8_t kind; };
    struct Endpoint { int v,k; double weight; };
    const Graph& g;
    const Bonds& bonds;
    int side,count;
    RollbackComponents hard,soft;
    Components measured;
    std::array<Word,2> closed_rate{},soft_rate{},open_rate{};
    std::vector<Word> uniforms;
    std::vector<Link> links;
    std::vector<std::vector<Edge>> incident;
    std::vector<bool> near;
    std::vector<int> boundary,touched;
    std::vector<Endpoint> marks;
    std::vector<Mass> mass;
    State held,half;

    State prepare(const Trial& trial,const Bits& red,const Bits& blue) {
        links.clear();
        marks.clear();
        for (auto& layer : incident) layer.clear();
        for (int v : boundary) near[v]=false;
        boundary.clear();
        State state;
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const bool in_a=trial.root.contains(a),in_b=trial.root.contains(b);
            if (!in_a && !in_b) {
                links.push_back({a,b,bonds.kind[e]});
                state.push_back(contains(red,e));
                continue;
            }
            if (contains(blue,e)) {
                const int diff=(a/(side*side)^b/(side*side))|((a/side)%side^(b/side)%side)|(a%side^b%side);
                const int layer=std::max(0,int(std::bit_width(unsigned(diff)))-2);
                incident[layer].emplace_back(a,b);
            }
            if (in_a!=in_b) {
                const int v=in_a ? b : a;
                if (!near[v]) {
                    near[v]=true;
                    boundary.push_back(v);
                }
            }
        }
        int k=0;
        for (int i=1; i<4; ++i) if (i!=trial.j) {
            for (const auto& [v,w] : g.windows[i]) if (!trial.root.contains(v)) marks.push_back({v,k,w});
            ++k;
        }
        return state;
    }

    void advance(State& state,int hard_levels,int soft_levels=0) {
        hard.reset();
        for (int k=0; k<hard_levels; ++k) for (const auto& [a,b] : incident[k]) hard.join(a,b);
        if (soft_levels>0) {
            soft.reset();
            for (int k=0; k<soft_levels; ++k) for (const auto& [a,b] : incident[k]) soft.join(a,b);
            scan<true>(state,0,int(links.size()));
        } else scan<false>(state,0,int(links.size()));
    }

    template<bool use_soft>
    void freeze(const State& state,int a,int b) {
        for (int e=a; e<b; ++e) if (state[e]) {
            const auto& link=links[e];
            hard.join(link.a,link.b);
            if constexpr (use_soft) soft.join(link.a,link.b);
        }
    }

    template<bool use_soft>
    void scan(State& state,int a,int b) {
        if (b-a<2) {
            if (a==b) return;
            const auto& e=links[a];
            Word rate=closed_rate[e.kind];
            if (hard.root(e.a)==hard.root(e.b)) rate=open_rate[e.kind];
            else if constexpr (use_soft) {
                if (soft.root(e.a)==soft.root(e.b)) rate=soft_rate[e.kind];
            }
            state[a]=uniforms[a]<rate;
            return;
        }
        const int middle=a+(b-a)/2;
        const auto h=hard.mark(),s=soft.mark();
        freeze<use_soft>(state,middle,b);
        scan<use_soft>(state,a,middle);
        hard.rollback(h);
        if constexpr (use_soft) soft.rollback(s);
        freeze<use_soft>(state,a,middle);
        scan<use_soft>(state,middle,b);
        hard.rollback(h);
        if constexpr (use_soft) soft.rollback(s);
    }

    Value score(const State& state) {
        measured.reset();
        for (int e=0; e<int(links.size()); ++e) if (state[e]) measured.join(links[e].a,links[e].b);
        touched.clear();
        for (const auto& [v,k,w] : marks) {
            const int r=measured.root(v);
            auto& m=mass[r];
            if (!(m[0] || m[1])) touched.push_back(r);
            m[k]+=w;
            if (!near[v]) m[k+2]+=w;
        }
        Value result{};
        for (int r : touched) {
            auto& m=mass[r];
            result[0]+=m[0]*m[1];
            result[1]+=m[2]*m[3];
            m={};
        }
        return result;
    }
};

} // namespace native_four_wired_control

int main(int argc,char** argv) {
    using namespace native_four_wired_control;
    try {
        if (argc!=10) throw std::invalid_argument("expected L, burn, retained, three chain seeds, coin seed, plan and output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]);
        if (side!=16 && side!=32 && side!=64) throw std::invalid_argument("unexpected archive lattice size");
        const std::array<Word,3> seeds{std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[6])};
        const Word coins=std::stoull(argv[7]);
        std::ifstream plan(argv[8]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> rows(n);
        std::vector<Word> ordinal(n);
        for (int i=0; i<n; ++i) {
            auto& row=rows[i];
            plan>>ordinal[i]>>row.a>>row.t>>row.j>>row.b>>row.u>>row.endpoint_seed>>row.parity_seed;
            if (row.a==row.b || row.j<1 || row.j>3) throw std::logic_error("invalid original source geometry");
        }
        const Graph graph=window_host(side,side/2);
        const double seam=std::pow(double(side),-.75);
        const Bonds bonds(graph,side,seam);
        const auto frames=replay(graph,bonds,burn,kept,seeds,rows);
        Control check(graph,bonds,side,seam);
        std::ofstream out(argv[9],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<n; ++i) {
            const auto& row=rows[i];
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            check.read(row,frames[row.a][row.t],frames[row.b][row.u],split_seed(coins,ordinal[i]),out);
#ifdef NATIVE_FOUR_ALL_SOFT
            out.flush();
#endif
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

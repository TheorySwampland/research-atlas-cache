// Exact common-coin sweeps for the free and successively wired exterior FK laws.
#include "native-four-bridge-replay.inc"

namespace native_four_wired_sweep {

using namespace native_four_bridge_forest;

class RollbackComponents {
public:
    explicit RollbackComponents(int n) : parent(n,-1) { history.reserve(n); }

    void reset() {
        std::fill(parent.begin(),parent.end(),-1);
        history.clear();
    }

    int root(int a) const {
        while (parent[a]>=0) a=parent[a];
        return a;
    }

    void join(int a,int b) {
        a=root(a);
        b=root(b);
        if (a==b) return;
        if (parent[a]>parent[b]) std::swap(a,b);
        history.push_back({a,b,parent[b]});
        parent[a]+=parent[b];
        parent[b]=a;
    }

    std::size_t mark() const { return history.size(); }

    void rollback(std::size_t point) {
        while (history.size()>point) {
            const auto [a,b,size]=history.back();
            history.pop_back();
            parent[a]-=size;
            parent[b]=size;
        }
    }

private:
    struct Merge { int a,b,size; };
    std::vector<int> parent;
    std::vector<Merge> history;
};

class Sweep {
public:
    static constexpr int level_width=7;

    Sweep(const Graph& graph,const Bonds& bonds,int side,double seam)
        : g(graph), bonds(bonds), side(side), levels(std::bit_width(unsigned(side))-2),
          ordinary(g.n), wired(g.n), scored(g.n), released(levels), near(g.n), masses(g.n) {
        const std::array<double,2> J{beta,seam};
        for (int k=0; k<2; ++k) {
            separate[k]=Word(std::tanh(J[k])*0x1p53);
            connected[k]=Word(-std::expm1(-2*J[k])*0x1p53);
        }
    }

    void read(const Trial& trial,const Bits& red,const Bits& blue,Word seed,std::ostream& out) {
        prepare(trial,red,blue);
        coins.seed(seed);
        write(out,correlation(free_bit));
        for (const auto& incident : released) {
            for (const auto& [a,b] : incident) wired.join(a,b);
            // Both DSUs return to their stage baselines. The FK bond states themselves persist.
            scan(0,int(exterior.size()));
            const auto free=correlation(free_bit),modified=correlation(wired_bit);
            int extra=0;
            for (const auto& edge : exterior) extra+=edge.state==wired_bit;
            for (int k=0; k<2; ++k) if (free[k]>modified[k]+2e-13)
                throw std::logic_error("the ordinary magnetic readout exceeded the modified readout");
            write(out,std::array{free[0],free[1],modified[0],modified[1],std::max(0.,modified[0]-free[0]),
                                 std::max(0.,modified[1]-free[1]),double(extra)});
        }
    }

private:
    static constexpr int free_bit=1,wired_bit=2;
    struct Bond { int a,b; std::uint8_t kind,state; };
    struct Mark { int site,window; double weight; };

    const Graph& g;
    const Bonds& bonds;
    const int side,levels;
    RollbackComponents ordinary,wired;
    Components scored;
    Rng coins;
    std::array<Word,2> separate{},connected{};
    std::vector<Bond> exterior;
    std::vector<std::vector<Edge>> released;
    std::vector<bool> near;
    std::vector<int> boundary,touched;
    std::vector<Mass> masses;
    std::vector<Mark> marks;

    int stage(int a,int b) const {
        const int diff=(a/(side*side)^b/(side*side))|((a/side)%side^(b/side)%side)|(a%side^b%side);
        return std::max(0,int(std::bit_width(unsigned(diff)))-2);
    }

    void prepare(const Trial& trial,const Bits& red,const Bits& blue) {
        ordinary.reset();
        wired.reset();
        exterior.clear();
        marks.clear();
        for (auto& layer : released) layer.clear();
        for (int a : boundary) near[a]=false;
        boundary.clear();
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const bool in_a=trial.root.contains(a),in_b=trial.root.contains(b);
            if (!in_a && !in_b) {
                exterior.push_back({a,b,bonds.kind[e],std::uint8_t(contains(red,e) ? free_bit|wired_bit : 0)});
                continue;
            }
            // The upper archive supplies incident open bonds only, including red-red bonds.
            if (contains(blue,e)) released[stage(a,b)].emplace_back(a,b);
            if (in_a!=in_b) {
                const int v=in_a ? b : a;
                if (!near[v]) {
                    near[v]=true;
                    boundary.push_back(v);
                }
            }
        }
        int q=0;
        for (int j=1; j<4; ++j) if (j!=trial.j) {
            for (const auto& [v,w] : g.windows[j]) if (!trial.root.contains(v)) marks.push_back({v,q,w});
            ++q;
        }
    }

    void freeze(int a,int b) {
        for (int e=a; e<b; ++e) {
            const auto& link=exterior[e];
            if (link.state&free_bit) ordinary.join(link.a,link.b);
            if (link.state&wired_bit) wired.join(link.a,link.b);
        }
    }

    void scan(int a,int b) {
        if (b-a<2) {
            if (a==b) return;
            auto& e=exterior[a];
            const bool free_connected=ordinary.root(e.a)==ordinary.root(e.b);
            const bool wired_connected=wired.root(e.a)==wired.root(e.b);
            if (free_connected && !wired_connected) throw std::logic_error("common-coin edge order was lost");
            const Word u=coins()>>11;
            e.state=(u<(free_connected ? connected[e.kind] : separate[e.kind]) ? free_bit : 0)|
                    (u<(wired_connected ? connected[e.kind] : separate[e.kind]) ? wired_bit : 0);
            return;
        }
        const int middle=a+(b-a)/2;
        const auto free=ordinary.mark(),modified=wired.mark();
        // Outside the active range the states are frozen. The right half still has its old state.
        freeze(middle,b);
        scan(a,middle);
        ordinary.rollback(free);
        wired.rollback(modified);
        // The left half now contributes exactly its new states.
        freeze(a,middle);
        scan(middle,b);
        ordinary.rollback(free);
        wired.rollback(modified);
    }

    Value correlation(int bit) {
        scored.reset();
        for (const auto& e : exterior) if (e.state&bit) scored.join(e.a,e.b);
        touched.clear();
        for (const auto& [site,q,w] : marks) {
            const int r=scored.root(site);
            auto& m=masses[r];
            if (!(m[0] || m[1])) touched.push_back(r);
            m[q]+=w;
            if (!near[site]) m[q+2]+=w;
        }
        Value result{};
        for (int r : touched) {
            auto& m=masses[r];
            result[0]+=m[0]*m[1];
            result[1]+=m[2]*m[3];
            m={};
        }
        return result;
    }
};

Word split_seed(Word seed,Word ordinal) {
    Word x=seed+0x9e3779b97f4a7c15ULL*(1+ordinal);
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}

} // namespace native_four_wired_sweep

int main(int argc,char** argv) {
    using namespace native_four_wired_sweep;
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
        Sweep sweep(graph,bonds,side,seam);
        std::ofstream out(argv[9],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<n; ++i) {
            const auto& row=rows[i];
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            sweep.read(row,frames[row.a][row.t],frames[row.b][row.u],split_seed(coins,ordinal[i]),out);
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

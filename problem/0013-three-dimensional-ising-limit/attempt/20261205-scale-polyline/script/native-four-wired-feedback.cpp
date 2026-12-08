// Common-coin exterior update with the current, edge-deleted magnetic masses.
#include "native-four-wired-rollback.inc"

namespace native_four_wired_feedback {

using namespace native_four_wired_sweep;

class MagneticComponents {
public:
    explicit MagneticComponents(int n) : parent(n), mass(n) { history.reserve(n); }

    void reset(const std::vector<Mass>& initial) {
        std::fill(parent.begin(),parent.end(),-1);
        mass=initial;
        history.clear();
        mass_history.clear();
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
        const bool changed=mass[b][0]>0 || mass[b][1]>0;
        history.push_back({a,b,parent[b],changed});
        parent[a]+=parent[b];
        parent[b]=a;
        if (changed) {
            mass_history.push_back(mass[a]);
            for (int q=0; q<4; ++q) mass[a][q]+=mass[b][q];
        }
    }

    Value crossings(int root_a,int root_b) const {
        const auto& a=mass[root_a];
        const auto& b=mass[root_b];
        return {a[0]*b[1]+a[1]*b[0],a[2]*b[3]+a[3]*b[2]};
    }

    std::size_t mark() const { return history.size(); }

    void rollback(std::size_t point) {
        while (history.size()>point) {
            const auto [a,b,size,changed]=history.back();
            history.pop_back();
            parent[a]-=size;
            parent[b]=size;
            if (changed) {
                mass[a]=mass_history.back();
                mass_history.pop_back();
            }
        }
    }

private:
    struct Merge { int a,b,size; bool changed; };
    std::vector<int> parent;
    std::vector<Mass> mass,mass_history;
    std::vector<Merge> history;
};

class FeedbackSweep {
public:
    FeedbackSweep(const Graph& graph,const Bonds& bonds,int side,double seam)
        : g(graph), bonds(bonds), side(side), released(std::bit_width(unsigned(side))-2),
          ordinary(g.n), wired(g.n), feedback_wired(g.n), mixed_wired(g.n), feedback_pure(g.n), mixed_pure(g.n),
          measured(g.n), near(g.n), site_mass(g.n), measured_mass(g.n) {
        const std::array<double,2> J{beta,seam};
        for (int k=0; k<2; ++k) {
            const double v=std::expm1(2*J[k]);
            free_rate[k]=Word(std::tanh(J[k])*0x1p53);
            soft_rate[k]=Word((v/(v+std::sqrt(2.)))*0x1p53);
            hard_rate[k]=Word(-std::expm1(-2*J[k])*0x1p53);
        }
    }

    void read(const Trial& trial,const Bits& red,const Bits& blue,Word seed,std::ostream& out) {
        prepare(trial,red,blue);
        coins.seed(seed);
        for (const auto& layer : released) {
            for (const auto& [a,b] : layer) {
                wired.join(a,b);
                feedback_wired.join(a,b);
                mixed_wired.join(a,b);
            }
            counts={};
            scan(0,int(edges.size()));
            for (int bit : {ordinary_bit,hard_bit,feedback_bit,mixed_bit}) write(out,score(bit));
            write(out,counts);
        }
    }

private:
    static constexpr int ordinary_bit=1,feedback_bit=2,mixed_bit=4,hard_bit=8;
    struct Bond { int a,b; std::uint8_t kind,state; };
    struct Mark { int v,q; double weight; };
    const Graph& g;
    const Bonds& bonds;
    int side;
    std::vector<std::vector<Edge>> released;
    RollbackComponents ordinary,wired,feedback_wired,mixed_wired;
    MagneticComponents feedback_pure,mixed_pure;
    Components measured;
    Rng coins;
    std::array<Word,2> free_rate{},soft_rate{},hard_rate{};
    std::vector<Bond> edges;
    std::vector<bool> near;
    std::vector<int> boundary,touched;
    std::vector<Mass> site_mass,measured_mass;
    std::vector<Mark> marks;
    std::array<double,6> counts{};

    void prepare(const Trial& trial,const Bits& red,const Bits& blue) {
        ordinary.reset();
        wired.reset();
        feedback_wired.reset();
        mixed_wired.reset();
        edges.clear();
        marks.clear();
        std::fill(site_mass.begin(),site_mass.end(),Mass{});
        for (auto& layer : released) layer.clear();
        for (int v : boundary) near[v]=false;
        boundary.clear();
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const bool in_a=trial.root.contains(a),in_b=trial.root.contains(b);
            if (!in_a && !in_b) {
                const int state=contains(red,e) ? ordinary_bit|feedback_bit|mixed_bit|hard_bit : 0;
                edges.push_back({a,b,bonds.kind[e],std::uint8_t(state)});
                continue;
            }
            if (contains(blue,e)) {
                const int diff=(a/(side*side)^b/(side*side))|((a/side)%side^(b/side)%side)|(a%side^b%side);
                const int layer=std::max(0,int(std::bit_width(unsigned(diff)))-2);
                released[layer].emplace_back(a,b);
            }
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
            for (const auto& [v,w] : g.windows[j]) if (!trial.root.contains(v)) {
                marks.push_back({v,q,w});
                site_mass[v][q]+=w;
                if (!near[v]) site_mass[v][q+2]+=w;
            }
            ++q;
        }
        feedback_pure.reset(site_mass);
        mixed_pure.reset(site_mass);
    }

    void freeze(int a,int b) {
        for (int e=a; e<b; ++e) {
            const auto& link=edges[e];
            if (link.state&ordinary_bit) ordinary.join(link.a,link.b);
            if (link.state&hard_bit) wired.join(link.a,link.b);
            if (link.state&feedback_bit) {
                feedback_wired.join(link.a,link.b);
                feedback_pure.join(link.a,link.b);
            }
            if (link.state&mixed_bit) {
                mixed_wired.join(link.a,link.b);
                mixed_pure.join(link.a,link.b);
            }
        }
    }

    Word selected_rate(const Bond& e,const MagneticComponents& pure,const RollbackComponents& permission,bool mixed) {
        const int a=pure.root(e.a),b=pure.root(e.b);
        if (a==b) return hard_rate[e.kind];
        if (permission.root(e.a)!=permission.root(e.b)) return free_rate[e.kind];
        const Value Y=pure.crossings(a,b);
        const int offset=mixed?3:0;
        ++counts[offset];
        counts[offset+1]+=Y[0]>0;
        counts[offset+2]+=Y[1]>0;
        if (Y[1]>0) return hard_rate[e.kind];
        return mixed ? soft_rate[e.kind] : free_rate[e.kind];
    }

    void scan(int a,int b) {
        if (b-a<2) {
            if (a==b) return;
            auto& e=edges[a];
            const Word p=ordinary.root(e.a)==ordinary.root(e.b) ? hard_rate[e.kind] : free_rate[e.kind];
            const Word h=wired.root(e.a)==wired.root(e.b) ? hard_rate[e.kind] : free_rate[e.kind];
            const Word f=selected_rate(e,feedback_pure,feedback_wired,false);
            const Word s=selected_rate(e,mixed_pure,mixed_wired,true);
            if (p>f || f>s || s>h) throw std::logic_error("feedback edge rates lost their paired order");
            const Word u=coins()>>11;
            e.state=(u<p ? ordinary_bit : 0)|(u<f ? feedback_bit : 0)|(u<s ? mixed_bit : 0)|(u<h ? hard_bit : 0);
            return;
        }
        const int mid=a+(b-a)/2;
        const auto ordinary_point=ordinary.mark(),wired_point=wired.mark();
        const auto feedback_wp=feedback_wired.mark(),mixed_wp=mixed_wired.mark();
        const auto feedback_pp=feedback_pure.mark(),mixed_pp=mixed_pure.mark();
        auto rollback=[&] {
            ordinary.rollback(ordinary_point);
            wired.rollback(wired_point);
            feedback_wired.rollback(feedback_wp);
            mixed_wired.rollback(mixed_wp);
            feedback_pure.rollback(feedback_pp);
            mixed_pure.rollback(mixed_pp);
        };
        freeze(mid,b);
        scan(a,mid);
        rollback();
        freeze(a,mid);
        scan(mid,b);
        rollback();
    }

    Value score(int bit) {
        measured.reset();
        for (const auto& e : edges) if (e.state&bit) measured.join(e.a,e.b);
        touched.clear();
        for (const auto& [v,q,w] : marks) {
            const int r=measured.root(v);
            auto& m=measured_mass[r];
            if (!(m[0] || m[1])) touched.push_back(r);
            m[q]+=w;
            if (!near[v]) m[q+2]+=w;
        }
        Value result{};
        for (int r : touched) {
            auto& m=measured_mass[r];
            result[0]+=m[0]*m[1];
            result[1]+=m[2]*m[3];
            m={};
        }
        return result;
    }
};

} // namespace native_four_wired_feedback

int main(int argc,char** argv) {
    using namespace native_four_wired_feedback;
    try {
        if (argc!=10) throw std::invalid_argument("expected L, burn, retained, three chain seeds, coin seed, plan and output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]);
        if (side!=16 && side!=32) throw std::invalid_argument("unexpected archive lattice size");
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
        FeedbackSweep calculation(graph,bonds,side,seam);
        std::ofstream out(argv[9],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<n; ++i) {
            const auto& row=rows[i];
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            calculation.read(row,frames[row.a][row.t],frames[row.b][row.u],split_seed(coins,ordinal[i]),out);
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

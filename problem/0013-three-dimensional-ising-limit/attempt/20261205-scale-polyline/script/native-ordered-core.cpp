// Measure exact-Hamiltonian blue correlations on nested deletions from a true ordered red trace.
#include "native-bypass-repeat-calibration-clean.hpp"
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_bypass_repeat_soft_seam_entry
#include "native-bypass-repeat-soft-seam.cpp"
#undef main
#pragma GCC diagnostic pop

namespace native_ordered_core {

using namespace native_bypass_repeat_soft_seam;
constexpr std::array side_widths{4,8};
constexpr std::array block_offset{1,3,1};
constexpr int models=4;
using Header=std::array<double,15>;
using Values=std::array<double,models>;

struct Report {
    int chain=0,draw=0,partner=0;
    Word endpoint_seed=0,parity_seed=0,hot=0,cold=0;
    Header head{};
    std::vector<std::uint32_t> query;
};

class PairSampler {
public:
    explicit PairSampler(const Graph& graph) : g(graph),fk(g.n),mass(g.n) {}

    void load(const FKChain& frame) {
        fk.reset();
        for (int e : frame.tree) fk.join(g.edges[e].first,g.edges[e].second);
        for (int r : touched) mass[r].fill(0);
        touched.clear();
        for (int i=0; i<4; ++i) for (const auto& [v,w] : g.windows[i]) {
            const int r=fk.root(v);
            if (mass[r]==std::array<double,4>{}) touched.push_back(r);
            mass[r][i]+=w;
        }
    }

    Sources draw(int partner,Word seed) {
        double total=0;
        for (int r : touched) total+=mass[r][0]*mass[r][partner];
        if (total<=0) throw std::logic_error("selected archived pair has no magnetic source mass");
        Rng rng(seed);
        int cluster=-1;
        double left=total*uniform(rng);
        for (int r : touched) {
            const double w=mass[r][0]*mass[r][partner];
            if (!w) continue;
            cluster=r;
            if (left<w) break;
            left-=w;
        }
        return {total,endpoint(cluster,0,rng),endpoint(cluster,partner,rng)};
    }

private:
    const Graph& g;
    Components fk;
    std::vector<std::array<double,4>> mass;
    std::vector<int> touched;

    int endpoint(int r,int window,Rng& rng) {
        double left=uniform(rng)*mass[r][window];
        int last=-1;
        for (const auto& [v,w] : g.windows[window]) {
            if (fk.root(v)!=r) continue;
            last=v;
            if (left<w) return v;
            left-=w;
        }
        if (last<0) throw std::logic_error("separated red endpoint has no site in its sampled FK cluster");
        return last;
    }
};

class RedQuery {
public:
    RedQuery(const Graph& graph,int side) : g(graph),incident(g.n),kind(g.edges.size()),odd(g.edges.size()),used(g.edges.size()) {
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const int d=e%3;
            const int start=d==0 ? a/(side*side) : d==1 ? (a/side)%side : a%side;
            const int left=(start+side-block_offset[d])%side;
            const int right=(left+1)%side;
            for (int k=0; k<2; ++k) if (left/side_widths[k]==right/side_widths[k]) kind[e]|=1u<<k;
            if ((kind[e]&1u) && !(kind[e]&2u)) throw std::logic_error("the two protected cell boundaries are not nested");
            incident[a][2*d]=e;
            incident[b][2*d+1]=e;
        }
    }

    void run(Report& report,const Sources& ends,const std::vector<int>& parity) {
        std::fill(used.begin(),used.end(),0);
        std::fill(odd.begin(),odd.end(),0);
        for (int e : parity) odd[e]=1;
        report.query.clear();
        int site=ends.first,first_arrival=-1;
        std::array<int,3> n{},odd_n{};
        for (;;) {
            int chosen=-1;
            for (int e : incident[site]) if (!used[e]) { chosen=e; break; }
            if (chosen<0) break;
            used[chosen]=1;
            ++n[2];
            odd_n[2]+=odd[chosen];
            for (int k=0; k<2; ++k) if (kind[chosen]&(1u<<k)) {
                ++n[k];
                odd_n[k]+=odd[chosen];
            }
            report.query.push_back((std::uint32_t(chosen)<<3)|(std::uint32_t(kind[chosen])<<1)|odd[chosen]);
            if (!odd[chosen]) continue;
            const auto [a,b]=g.edges[chosen];
            site^=a^b;
            if (site==ends.second && first_arrival<0) first_arrival=n[2];
        }
        if (site!=ends.second || first_arrival<0)
            throw std::logic_error("an exhaustive two-source odd trace did not stop at its other original endpoint");
        report.head={double(report.chain),double(report.draw),double(report.partner),ends.mass,double(ends.first),double(ends.second),
                     double(n[2]),double(odd_n[2]),double(n[0]),double(odd_n[0]),double(n[1]),double(odd_n[1]),
                     double(first_arrival),double(n[2]-n[0]),double(n[2]-n[1])};
    }

private:
    const Graph& g;
    std::vector<std::array<int,6>> incident;
    std::vector<std::uint8_t> kind,odd,used;
};

void select(const Graph& g,const Bonds& bonds,int side,int burn,const std::array<Word,3>& old,std::vector<Report>& reports) {
    for (int a=0; a<3; ++a) {
        int last=-1;
        for (const auto& report : reports) if (report.chain==a) last=std::max(last,report.draw);
        if (last<0) continue;
        SoftFK sw(g,bonds,old[a]);
        FKChain frame(g,beta,0);
        PairSampler pairs(g);
        Parity parity(g.n,g.edges);
        RedQuery query(g,side);
        for (int i=0; i<burn; ++i) sw.sweep(frame);
        for (int t=0; t<=last; ++t) {
            sw.sweep(frame);
            bool loaded=false;
            for (auto& report : reports) {
                if (report.chain!=a || report.draw!=t) continue;
                if (!loaded) { pairs.load(frame); loaded=true; }
                const auto source=pairs.draw(report.partner,report.endpoint_seed);
                Rng coins(report.parity_seed);
                parity.sample(frame.tree,frame.non_tree,source.first,source.second,coins);
                query.run(report,source,parity.odd);
            }
        }
    }
}

class CoupledBlue {
public:
    CoupledBlue(const Graph& graph,const Bonds& bonds) : g(graph),bonds(bonds),colors(g.n),allow(g.edges.size()) {
        for (int i=0; i<models; ++i) states.emplace_back(g.n);
    }

    void load(const Report& report) {
        std::fill(allow.begin(),allow.end(),(1u<<models)-1);
        for (std::uint32_t code : report.query) {
            const int e=code>>3;
            const unsigned mask=((code&2u) ? 1u<<1 : 0)|((code&4u) ? 1u<<2 : 0)|(1u<<3);
            allow[e]&=~mask;
        }
        int j=0;
        for (int a=1; a<4; ++a) if (a!=report.partner) blue[j++]=a;
    }

    std::array<Values,2> run(Word seed,bool cold,int burn,int kept) {
        rng.seed(seed);
        color();
        if (cold) std::fill(colors.begin(),colors.end(),0);
        for (auto& state : states) state.spin=colors;
        for (int i=0; i<burn; ++i) sweep(false);
        std::array<Values,2> read{};
        for (auto& v : read) {
            for (int i=0; i<kept/2; ++i) {
                const auto row=sweep(true);
                for (int k=0; k<models; ++k) v[k]+=row[k];
            }
            for (auto& y : v) y/=kept/2;
        }
        return read;
    }

private:
    struct Arm {
        explicit Arm(int n) : fk(n),spin(n),m(n) {}
        Components fk;
        std::vector<std::uint8_t> spin;
        std::vector<double> m;
        std::vector<int> touched;
    };
    const Graph& g;
    const Bonds& bonds;
    std::vector<Arm> states;
    std::vector<std::uint8_t> colors,allow;
    std::array<int,2> blue{};
    Rng rng;

    void color() {
        for (std::size_t t=0; t<colors.size(); t+=64) {
            Word bits=rng();
            for (std::size_t v=t; v<std::min(colors.size(),t+64); ++v,bits>>=1) colors[v]=bits&1u;
        }
    }

    double correlation(Arm& s) {
        s.touched.clear();
        for (const auto& [v,w] : g.windows[blue[0]]) {
            const int r=s.fk.root(v);
            if (!s.m[r]) s.touched.push_back(r);
            s.m[r]+=w;
        }
        double x=0;
        for (const auto& [v,w] : g.windows[blue[1]]) x+=w*s.m[s.fk.root(v)];
        for (int r : s.touched) s.m[r]=0;
        return x;
    }

    Values sweep(bool keep) {
        for (auto& state : states) state.fk.reset();
        for (int e=0; e<int(g.edges.size()); ++e) {
            if ((rng()>>11)>=bonds.cutoff[bonds.kind[e]]) continue;
            const auto [a,b]=g.edges[e];
            for (unsigned bits=allow[e]; bits; bits&=bits-1) {
                auto& s=states[std::countr_zero(bits)];
                if (s.spin[a]==s.spin[b]) s.fk.join(a,b);
            }
        }
        color();
        Values result{};
        for (int k=0; k<models; ++k) {
            auto& s=states[k];
            if (keep) result[k]=correlation(s);
            for (int v=0; v<g.n; ++v) s.spin[v]=colors[s.fk.root(v)];
        }
        return result;
    }
};

void measure(const Graph& g,const Bonds& bonds,int burn,int retained,const std::vector<Report>& reports,
             std::ostream& out,std::ostream& traced) {
    CoupledBlue blue(g,bonds);
    for (const auto& report : reports) {
        const auto n=static_cast<std::uint32_t>(report.query.size());
        traced.write(reinterpret_cast<const char*>(&n),sizeof(n));
        traced.write(reinterpret_cast<const char*>(report.query.data()),report.query.size()*sizeof(std::uint32_t));
        out.write(reinterpret_cast<const char*>(report.head.data()),report.head.size()*sizeof(double));
        blue.load(report);
        for (bool cold : {false,true}) for (const auto& m : blue.run(cold ? report.cold : report.hot,cold,burn,retained))
            out.write(reinterpret_cast<const char*>(m.data()),m.size()*sizeof(double));
    }
}

} // namespace native_ordered_core

int main(int argc,char** argv) {
    using namespace native_ordered_core;
    try {
        if (argc!=12) throw std::invalid_argument("expected dimensions, three original seeds, plan and two output paths");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),native_burn=std::stoi(argv[3]);
        const int burn=std::stoi(argv[4]),kept=std::stoi(argv[5]);
        if (side!=2*width || (side!=16 && side!=32) || native_burn<0 || burn<1 || kept<2 || kept%2)
            throw std::invalid_argument("invalid ordered-core run geometry");
        const std::array<Word,3> old{std::stoull(argv[6]),std::stoull(argv[7]),std::stoull(argv[8])};
        std::ifstream plan(argv[9]);
        std::ofstream out(argv[10],std::ios::binary),trace(argv[11],std::ios::binary);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        trace.exceptions(std::ios::failbit|std::ios::badbit);
        int n;
        plan >> n;
        if (n<1) throw std::invalid_argument("empty report selection plan");
        std::vector<Report> reports(n);
        for (auto& r : reports) {
            plan >> r.chain >> r.draw >> r.partner >> r.endpoint_seed >> r.parity_seed >> r.hot >> r.cold;
            if (r.chain<0 || r.chain>2 || r.draw<0 || r.partner<1 || r.partner>3 || r.hot==r.cold)
                throw std::invalid_argument("invalid ordered-core plan record");
        }
        const Graph graph=window_host(side,width);
        const Bonds bonds(graph,side,std::pow(double(side),-.75));
        select(graph,bonds,side,native_burn,old,reports);
        measure(graph,bonds,burn,kept,reports,out,trace);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Replay complete original blue FK frames and certify cuts of frozen red queries.
#include "native-bypass-repeat-calibration-clean.hpp"
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_bypass_repeat_soft_seam_entry
#include "native-bypass-repeat-soft-seam.cpp"
#undef main
#pragma GCC diagnostic pop

namespace native_ordered_core_fk {

using namespace native_bypass_repeat_soft_seam;
constexpr std::array<std::array<int,2>,6> windows{{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}};
using Score=std::array<double,5>;
using Head=std::array<double,8>;

struct Frozen {
    int j=0,k=0;
    std::vector<std::uint32_t> q;
};

class CutReadout {
public:
    CutReadout(const Graph& graph,const Bonds& bonds,double seam,Word seed)
        : g(graph),bonds(bonds),blue(g.n),part(g.n),m(g.n),head(g.n),next(g.edges.size()),active(g.edges.size()),
          root_stamp(g.n),edge_stamp(g.edges.size()),arm_mass(g.n),coins(seed) {
        const std::array<double,2> t{std::tanh(beta),std::tanh(seam)};
        for (int k=0; k<2; ++k) half_open[k]=(1+t[k])/(2+t[k]);
    }

    Head load(const FKChain& frame) {
        blue.reset();
        for (int e : frame.tree) join(blue,e);
        for (int r : marks) m[r].fill(0);
        marks.clear();
        for (int w=0; w<4; ++w) for (const auto& [v,x] : g.windows[w]) {
            const int r=blue.root(v);
            if (m[r]==std::array<double,4>{}) marks.push_back(r);
            m[r][w]+=x;
        }
        std::fill(head.begin(),head.end(),-1);
        std::fill(active.begin(),active.end(),0);
        for (const auto* keys : {&frame.tree,&frame.non_tree}) for (int e : *keys) {
            const auto [a,b]=g.edges[e];
            const int r=blue.root(a);
            if (r!=blue.root(b)) throw std::logic_error("open non-tree FK edge is missing from its original cluster");
            active[e]=1;
            next[e]=head[r];
            head[r]=e;
        }
        Head result{};
        for (int r : marks) for (int k=0; k<6; ++k)
            result[k]+=m[r][windows[k][0]]*m[r][windows[k][1]];
        result[6]=frame.tree.size();
        result[7]=frame.non_tree.size();
        return result;
    }

    Score measure(const Frozen& report,const Head& baseline,bool audit) {
        const int j=report.j,k=report.k;
        const int ix=std::find(windows.begin(),windows.end(),std::array{j,k})-windows.begin();
        Score result{baseline[ix]};
        if (baseline[ix]<=0) return result;
        ++serial;
        affected.clear();
        cut.clear();
        double before=0;
        for (auto code : report.q) {
            const int e=code>>3;
            if (!active[e]) continue;
            const int r=blue.root(g.edges[e].first);
            if (m[r][j]<=0 || m[r][k]<=0) continue;
            if (root_stamp[r]!=serial) {
                root_stamp[r]=serial;
                affected.push_back(r);
                before+=m[r][j]*m[r][k];
            }
            edge_stamp[e]=serial;
            cut.push_back(code);
        }
        if (affected.empty()) {
            if (audit) verify(report,result);
            return result;
        }
        part.reset();
        for (int r : affected) for (int e=head[r]; e>=0; e=next[e])
            if (edge_stamp[e]!=serial) join(part,e);
        result[4]=calc_loss(before,j,k);
        for (auto code : cut) if (!(code&4u)) join(part,code>>3);
        result[3]=calc_loss(before,j,k);
        for (auto code : cut) if ((code&4u) && !(code&2u)) join(part,code>>3);
        result[2]=calc_loss(before,j,k);
        for (auto code : cut) if ((code&2u) && uniform(coins)<half_open[bonds.kind[code>>3]]) join(part,code>>3);
        result[1]=calc_loss(before,j,k);
        for (int i=1; i<4; ++i) if (result[i]>result[i+1]+2e-13)
            throw std::logic_error("actual finite blue losses violated nested edge restorations");
        if (audit) verify(report,result);
        return result;
    }

private:
    const Graph& g;
    const Bonds& bonds;
    Components blue,part;
    std::vector<std::array<double,4>> m;
    std::vector<int> marks,head,next;
    std::vector<std::uint8_t> active;
    std::vector<int> root_stamp,edge_stamp,affected,arm_roots;
    std::vector<std::uint32_t> cut;
    std::vector<double> arm_mass;
    Rng coins;
    std::array<double,2> half_open;
    int serial=0;

    void join(Components& dsu,int e) const { dsu.join(g.edges[e].first,g.edges[e].second); }

    double calc_loss(double before,int j,int k) {
        arm_roots.clear();
        for (const auto& [v,w] : g.windows[j]) if (root_stamp[blue.root(v)]==serial) {
            const int r=part.root(v);
            if (!arm_mass[r]) arm_roots.push_back(r);
            arm_mass[r]+=w;
        }
        double stored=0;
        for (const auto& [v,w] : g.windows[k]) if (root_stamp[blue.root(v)]==serial) stored+=w*arm_mass[part.root(v)];
        for (int r : arm_roots) arm_mass[r]=0;
        const double loss=before-stored;
        if (loss< -2e-13) throw std::logic_error("original open graph lost connectivity before its edge deletion");
        return loss>1e-14 ? loss : 0.0;
    }

    void verify(const Frozen& report,const Score& score) const {
        Components brute(g.n);
        std::vector<std::uint8_t> deleted(g.edges.size());
        for (int model=2; model<=4; ++model) {
            std::fill(deleted.begin(),deleted.end(),0);
            for (auto code : report.q) if (model==4 || (code&(1u<<(model-1)))) deleted[code>>3]=1;
            brute.reset();
            for (int e=0; e<int(active.size()); ++e) if (active[e] && !deleted[e]) join(brute,e);
            std::vector<double> mass(g.n);
            for (const auto& [v,w] : g.windows[report.j]) mass[brute.root(v)]+=w;
            double remaining=0;
            for (const auto& [v,w] : g.windows[report.k]) remaining+=w*mass[brute.root(v)];
            if (std::abs(score[0]-score[model]-remaining)>2e-13)
                throw std::logic_error("sparse cutoff differs from full tree plus non-tree connectivity recomputation");
        }
    }
};

std::vector<Frozen> read_plan(std::istream& in,int n_edges) {
    auto integer=[&] {
        std::uint32_t u;
        in.read(reinterpret_cast<char*>(&u),sizeof(u));
        return u;
    };
    const auto n=integer();
    if (!n || n>400) throw std::invalid_argument("invalid held-out red report count");
    std::vector<Frozen> reports(n);
    for (auto& report : reports) {
        const int partner=integer();
        const auto count=integer();
        if (partner<1 || partner>3 || count>std::uint32_t(n_edges)) throw std::invalid_argument("invalid red mask header");
        for (int a=1; a<4; ++a) if (a!=partner) {
            if (!report.j) report.j=a;
            else report.k=a;
        }
        report.q.resize(count);
        in.read(reinterpret_cast<char*>(report.q.data()),count*sizeof(std::uint32_t));
        for (auto code : report.q) if ((code>>3)>=std::uint32_t(n_edges) || ((code&2u) && !(code&4u)))
            throw std::invalid_argument("invalid or nonnested physical red query mask");
    }
    return reports;
}

template<std::size_t N> void write(std::ostream& out,const std::array<double,N>& row) {
    out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
}

} // namespace native_ordered_core_fk

int main(int argc,char** argv) {
    using namespace native_ordered_core_fk;
    try {
        if (argc!=11) throw std::invalid_argument("expected geometry, three original blue seeds, half-strength coins, plan and output");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (side!=2*width || (side!=16 && side!=32) || burn<0 || kept<1)
            throw std::invalid_argument("invalid original blue replay geometry");
        const Graph g=window_host(side,width);
        const double seam=std::pow(double(side),-.75);
        const Bonds bonds(g,side,seam);
        std::ifstream plan(argv[9],std::ios::binary);
        std::ofstream out(argv[10],std::ios::binary);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        const auto reports=read_plan(plan,g.edges.size());
        CutReadout readout(g,bonds,seam,std::stoull(argv[8]));
        for (int chain=0; chain<3; ++chain) {
            SoftFK blue(g,bonds,std::stoull(argv[5+chain]));
            FKChain frame(g,beta,0);
            for (int j=0; j<burn; ++j) blue.sweep(frame);
            for (int i=0; i<kept; ++i) {
                blue.sweep(frame);
                const auto head=readout.load(frame);
                write(out,head);
                for (std::size_t r=0; r<reports.size(); ++r)
                    write(out,readout.measure(reports[r],head,i==0 && r%5==0));
            }
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

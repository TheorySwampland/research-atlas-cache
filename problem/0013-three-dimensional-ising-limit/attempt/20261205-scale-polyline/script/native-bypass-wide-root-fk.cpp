// Read a half-strength wide-window variance cut on the independent third archived original FK frame.
#include "native-bypass-repeat-calibration-clean.hpp"
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_bypass_repeat_soft_seam_entry
#include "native-bypass-repeat-soft-seam.cpp"
#undef main
#pragma GCC diagnostic pop

namespace native_bypass_wide_root_fk {

using namespace native_bypass_repeat_soft_seam;
struct Snapshot {
    double mass=0;
    Odd root;
    std::vector<int> open;
};

std::vector<Snapshot> archive(const Graph& g,const Bonds& bonds,PairTest& pairs,Word sw_seed,Word wide_seed,int burn,int kept) {
    SoftFK chain(g,bonds,sw_seed);
    FKChain forest(g,beta,0);
    Sampler sampler(g,pairs,wide_seed,0);
    for (int i=0; i<burn; ++i) chain.sweep(forest);
    std::vector<Snapshot> result(kept);
    std::vector<int> parity;
    for (auto& draw : result) {
        chain.sweep(forest);
        draw.mass=sampler.sample_one(forest,draw.root,parity);
        draw.open.reserve(forest.tree.size()+forest.non_tree.size());
        draw.open.insert(draw.open.end(),forest.tree.begin(),forest.tree.end());
        draw.open.insert(draw.open.end(),forest.non_tree.begin(),forest.non_tree.end());
    }
    return result;
}

class Cut {
public:
    Cut(const Graph& graph,const Bonds& bonds,double seam,Word seed)
        : g(graph),bonds(bonds),coins(seed),components(g.n),mass(g.n) {
        for (const auto& w : g.windows) marks.insert(marks.end(),w.begin(),w.end());
        const std::array<double,2> t{std::tanh(beta),std::tanh(seam)};
        for (int i=0; i<2; ++i) r[i]=(1+t[i])/(2+t[i]);
    }

    std::array<double,4> loss(const Odd& red,const Snapshot& blue) {
        cut.clear();
        components.reset();
        for (int e : blue.open) {
            const auto [a,b]=g.edges[e];
            if (red.contains(a) || red.contains(b)) cut.push_back(e);
            else components.join(a,b);
        }
        if (cut.empty()) return {};
        const double hard=difference(blue.mass);
        int restored=0;
        for (int e : cut) if (uniform(coins)<r[bonds.kind[e]]) {
            components.join(g.edges[e].first,g.edges[e].second);
            ++restored;
        }
        const double half=difference(blue.mass);
        if (half>hard+2e-13) throw std::logic_error("half-strength retained model loses more actual FK connection mass");
        return {std::min(hard,half),hard,double(cut.size()),double(restored)};
    }

private:
    const Graph& g;
    const Bonds& bonds;
    Rng coins;
    Components components;
    std::vector<double> mass;
    Window marks;
    std::vector<int> touched,cut;
    std::array<double,2> r;

    double difference(double before) {
        touched.clear();
        for (const auto& [v,y] : marks) {
            const int j=components.root(v);
            if (!mass[j]) touched.push_back(j);
            mass[j]+=y;
        }
        double after=0;
        for (int j : touched) {
            after+=mass[j]*mass[j];
            mass[j]=0;
        }
        if (before+2e-13<after) throw std::logic_error("a red incident edge deletion added original blue FK window mass");
        return before-after>1e-14 ? before-after : 0;
    }
};

template<std::size_t N> void write(std::ostream& out,const std::array<double,N>& row) {
    out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
}

void read(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pairs,Cut& cut,std::ostream& out) {
    const int kept=snapshots[0].size();
    for (int s : shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Snapshot*,3> x{&snapshots[0][i],&snapshots[1][(i+s)%kept],&snapshots[2][(i+2*s)%kept]};
        write(out,std::array{x[0]->mass,x[1]->mass,x[2]->mass});
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=x[a]->root;
            const auto& first=x[b]->root;
            const bool yes=first.first==first.second ? red.contains(first.first) : pairs.read(red,first)[0];
            const auto l=yes ? cut.loss(red,*x[3-a-b]) : std::array<double,4>{};
            write(out,std::array{double(yes),l[0],l[1],l[2],l[3]});
        }
    }
}

} // namespace native_bypass_wide_root_fk

int main(int argc,char** argv) {
    using namespace native_bypass_wide_root_fk;
    try {
        if (argc!=13) throw std::invalid_argument("expected geometry, six archived seeds, a thinning seed and an output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=shifts.back() || burn<0)
            throw std::invalid_argument("invalid wide-window replay geometry or original settings");
        const Graph g=window_host(L,R);
        const double seam=std::pow(double(L),-.75);
        const Bonds bonds(g,L,seam);
        PairTest pairs(g);
        Cut cut(g,bonds,seam,std::stoull(argv[11]));
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j) snapshots[j]=archive(g,bonds,pairs,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[12],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        read(snapshots,pairs,cut,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

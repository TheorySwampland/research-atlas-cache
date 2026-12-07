// Three independently sourced currents with weakened couplings at three periodic seams.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_soft_seam {

using namespace native_bypass_repeat_calibration;
using native_bypass_repeat_host::Odd;
using native_bypass_repeat_host::PairTest;
using native_bypass_repeat_host::Sampler;
constexpr std::array shifts{0,43,101};

Graph window_host(int side,int width) {
    Graph host(side,true);
    const Graph original(width,true);
    const int offset=(side-width)/2;
    for (std::size_t j=0; j<host.windows.size(); ++j) {
        host.windows[j].clear();
        for (const auto& [v,w] : original.windows[j]) {
            const int x=v/(width*width)+offset,y=(v/width)%width+offset,z=v%width+offset;
            host.windows[j].emplace_back((x*side+y)*side+z,w);
        }
    }
    return host;
}

struct Bonds {
    Bonds(const Graph& g,int side,double seam_J) : kind(g.edges.size()) {
        const std::array<double,2> interaction{beta,seam_J};
        for (int k=0; k<2; ++k) {
            cutoff[k]=static_cast<Word>(-std::expm1(-2*interaction[k])*0x1p53);
            log_even_closed[k]=std::log1p(-std::pow(std::tanh(interaction[k]),2));
        }
        for (int e=0; e<int(g.edges.size()); ++e) {
            const int x=g.edges[e].first;
            const std::array<int,3> at{x/(side*side),(x/side)%side,x%side};
            kind[e]=at[e%3]==side-1;
            physical[kind[e]].push_back(e);
        }
        if (physical[1].size()!=3*std::size_t(side)*side) throw std::logic_error("incorrect three-seam bond count");
    }

    std::array<std::vector<int>,2> physical;
    std::vector<std::uint8_t> kind;
    std::array<Word,2> cutoff;
    std::array<double,2> log_even_closed;
};

class SoftFK {
public:
    SoftFK(const Graph& g,const Bonds& bonds,Word seed)
        : g(g),bonds(bonds),rng(seed),components(g.n),spin(g.n),color(g.n) {
        for (auto& s : spin) s=rng()>>63;
    }

    // The shared current sampler reads only these two public occupied-edge lists.
    void sweep(FKChain& forest) {
        components.reset();
        forest.tree.clear();
        forest.non_tree.clear();
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            if (spin[a]==spin[b] && (rng()>>11)<bonds.cutoff[bonds.kind[e]])
                (components.join(a,b) ? forest.tree : forest.non_tree).push_back(e);
        }
        for (int v=0; v<g.n; ++v) if (components.is_root(v)) color[v]=rng()>>63;
        for (int v=0; v<g.n; ++v) spin[v]=color[components.root(v)];
    }

private:
    const Graph& g;
    const Bonds& bonds;
    Rng rng;
    Components components;
    std::vector<std::uint8_t> spin,color;
};

struct Current {
    double source_mass;
    Odd root;
    std::vector<int> parity;
    bool seam;
};

std::vector<Current> sample(const Graph& graph,const Bonds& bonds,PairTest& pair,Word sw_seed,Word source_seed,
                            int burn,int kept,std::ostream& out) {
    SoftFK chain(graph,bonds,sw_seed);
    FKChain forest(graph,beta,0);
    Sampler source(graph,pair,source_seed,0);
    for (int i=0; i<burn; ++i) chain.sweep(forest);
    std::vector<Current> results(kept);
    for (auto& row : results) {
        chain.sweep(forest);
        row.source_mass=source.sample_one(forest,row.root,row.parity);
        // Coincident sources still mark the real odd component of their common endpoint.
        row.seam=std::any_of(row.parity.begin(),row.parity.end(),[&](int e) {
            return bonds.kind[e] && row.root.contains(graph.edges[e].first);
        });
        const std::array<double,3> values{row.source_mass,double(row.seam),double(row.root.first==row.root.second)};
        out.write(reinterpret_cast<const char*>(values.data()),values.size()*sizeof(double));
    }
    return results;
}

class RealUnion {
public:
    RealUnion(const Graph& graph,const Bonds& bonds,Word seed) : g(graph),bonds(bonds),connected(g.n),coins(seed) {}

    bool joins(const Current& r,const Current& b) { return read(r,b,r.root.first,b.root.first,nullptr); }

    bool cuts(const Current& r,const Current& b) {
        if (b.root.first==b.root.second) return false;
        if (r.root.contains(b.root.first) || r.root.contains(b.root.second)) return true;
        return !read(r,b,b.root.first,b.root.second,&r.root);
    }

private:
    const Graph& g;
    const Bonds& bonds;
    Components connected;
    Rng coins;

    bool read(const Current& r,const Current& b,int first,int second,const Odd* removed) {
        if (first==second) return true;
        connected.reset();
        const auto add=[&](int e) {
            const auto [a,b]=g.edges[e];
            if (!removed || (!removed->contains(a) && !removed->contains(b))) connected.join(a,b);
        };
        for (int e : r.parity) add(e);
        for (int e : b.parity) add(e);
        if (connected.root(first)==connected.root(second)) return true;
        for (int k=0; k<2; ++k) {
            const auto& keys=bonds.physical[k];
            const auto gap=[&] {
                const double skip=std::log1p(-uniform(coins))/bonds.log_even_closed[k];
                return static_cast<std::size_t>(std::min(skip,double(keys.size())));
            };
            for (std::size_t i=gap(); i<keys.size(); i+=gap()+1) add(keys[i]);
        }
        return connected.root(first)==connected.root(second);
    }
};

using Archive=std::array<std::vector<Current>,3>;

void measure(const Archive& archive,PairTest& test,RealUnion& full,RealUnion& cut,std::ostream& out) {
    const int kept=static_cast<int>(archive[0].size());
    for (int shift : shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Current*,3> s{&archive[0][i],&archive[1][(i+shift)%kept],&archive[2][(i+2*shift)%kept]};
        const std::array<double,6> head{s[0]->source_mass,s[1]->source_mass,s[2]->source_mass,
                                       double(full.joins(*s[0],*s[1])),double(full.joins(*s[0],*s[2])),double(full.joins(*s[1],*s[2]))};
        out.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
        std::array<std::array<bool,3>,3> first_cut{};
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=s[a]->root;
            const auto& blue=s[b]->root;
            first_cut[a][b]=blue.first==blue.second ? red.contains(blue.first) : test.read(red,blue)[0];
        }
        for (int red=0; red<3; ++red) for (int first=0; first<3; ++first) {
            if (red==first) continue;
            const int second=3-red-first;
            const auto& r=*s[red];
            const auto& a=*s[first];
            const auto& b=*s[second];
            const bool hit=first_cut[red][first];
            const bool upper=hit && first_cut[red][second] && b.root.first!=b.root.second;
            const bool physical=upper && cut.cuts(r,b);
            const bool clean=hit && !r.seam && !a.seam;
            const bool clean_distinct=clean && r.root.first!=r.root.second && a.root.first!=a.root.second;
            const std::array<double,5> row{double(hit),double(physical),double(upper),double(clean),double(clean_distinct)};
            out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    }
}

void homogeneous_test() {
    constexpr int side=8;
    const Graph graph(side,true);
    const Bonds bonds(graph,side,beta);
    SoftFK test(graph,bonds,518848);
    FKChain expected(graph,beta,518848),actual(graph,beta,0);
    for (int i=0; i<32; ++i) {
        expected.sweep();
        test.sweep(actual);
        if (actual.tree!=expected.tree || actual.non_tree!=expected.non_tree)
            throw std::logic_error("homogeneous limits of the two SW kernels differ");
    }
}

} // namespace native_bypass_repeat_soft_seam

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_soft_seam;
    try {
        if (argc==2 && std::string(argv[1])=="--self-test") {
            homogeneous_test();
            return 0;
        }
        if (argc!=15) throw std::invalid_argument("expected L, R, burn and kept, three SW and three source seeds, two sprinkling seeds and two output paths");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (side!=2*width || (side!=16 && side!=32 && side!=64) || burn<0 || kept<=shifts.back())
            throw std::invalid_argument("invalid weak-seam geometry or replay length");
        const Graph g=window_host(side,width);
        const Bonds bonds(g,side,std::pow(double(side),-.75));
        PairTest pairs(g);
        std::ofstream singles(argv[13],std::ios::binary),source(argv[14],std::ios::binary);
        for (auto* stream : {&singles,&source}) stream->exceptions(std::ios::failbit|std::ios::badbit);
        Archive archive;
        for (int i=0; i<3; ++i)
            archive[i]=sample(g,bonds,pairs,std::stoull(argv[5+i]),std::stoull(argv[8+i]),burn,kept,singles);
        RealUnion full(g,bonds,std::stoull(argv[11])),cut(g,bonds,std::stoull(argv[12]));
        measure(archive,pairs,full,cut,source);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Equal aspect ratios using the archived zero-field Swendsen-Wang trajectories.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_equiscale {

using namespace native_bypass_repeat_calibration;
using native_bypass_repeat_host::NativeUnion;
using native_bypass_repeat_host::Odd;
using native_bypass_repeat_host::PairTest;
using native_bypass_repeat_host::Sampler;
using native_bypass_repeat_clean::Certificates;
using native_bypass_repeat_clean::Evidence;
constexpr std::array shifts{0,47,113,181};

struct Current {
    double mass = 0;
    Odd odd;
    std::vector<int> full_parity;
    Evidence seams;
};

Graph embedded_window(int side,int width) {
    Graph host(side,true);
    const Graph window(width,true);
    const int offset = (side-width)/2;
    for (std::size_t j=0; j<host.windows.size(); ++j) {
        host.windows[j].clear();
        for (const auto& [v,w] : window.windows[j]) {
            const int x=v/(width*width)+offset,y=(v/width)%width+offset,z=v%width+offset;
            host.windows[j].emplace_back((x*side+y)*side+z,w);
        }
    }
    return host;
}

std::vector<Current> sample(const Graph& graph,PairTest& test,Reflection& reflection,Certificates& clean,
                            Word native_seed,Word wide_seed,int burn,int kept,std::ostream& out) {
    FKChain chain(graph,beta,native_seed);
    Sampler source(graph,test,wide_seed,0);
    for (int i=0; i<burn; ++i) chain.sweep();
    std::vector<Current> draws(kept);
    for (auto& draw : draws) {
        chain.sweep();
        const auto measurement = reflection.read(chain);
        draw.mass = source.sample_one(chain,draw.odd,draw.full_parity);
        if (std::abs(measurement[0]-draw.mass)>1e-12)
            throw std::logic_error("unconditioned FK variance disagrees with the current source mass");
        draw.seams = clean.evidence(draw.odd);
        out.write(reinterpret_cast<const char*>(measurement.data()),measurement.size()*sizeof(double));
    }
    return draws;
}

class PairUnion {
public:
    PairUnion(const Graph& graph,Word seed) : g(graph),components(g.n),coins(seed) {}

    bool connected(const Current& first,const Current& second) {
        components.reset();
        const auto add = [&](int e) {
            const auto [a,b] = g.edges[e];
            components.join(a,b);
        };
        for (int e : first.full_parity) add(e);
        for (int e : second.full_parity) add(e);
        if (components.root(first.odd.first)==components.root(second.odd.first)) return true;
        const auto gap = [&] {
            const double skip = std::log1p(-uniform(coins))/log_closed;
            return static_cast<std::size_t>(std::min(skip,static_cast<double>(g.edges.size())));
        };
        for (std::size_t e=gap(); e<g.edges.size(); e+=gap()+1) add(e);
        return components.root(first.odd.first)==components.root(second.odd.first);
    }

private:
    const Graph& g;
    Components components;
    Rng coins;
    const double log_closed = std::log1p(-std::pow(std::tanh(beta),2));
};

using Archive = std::array<std::vector<Current>,3>;

void measure(const Archive& archive,PairTest& odd,NativeUnion& exact,PairUnion& complete,Certificates& clean,std::ostream& out) {
    const int kept = static_cast<int>(archive[0].size());
    for (int shift : shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Current*,3> source{&archive[0][i],&archive[1][(i+shift)%kept],&archive[2][(i+2*shift)%kept]};
        const double w = source[0]->mass*source[1]->mass*source[2]->mass;
        int full = 0;
        for (int a=1; a<3; ++a) for (int b=0; b<a; ++b) full += complete.connected(*source[a],*source[b]);
        const std::array<double,2> head{w,full/3.0};
        out.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
        std::array<std::array<bool,3>,3> no_bypass{};
        for (int red=0; red<3; ++red) for (int blue=0; blue<3; ++blue) {
            if (red==blue) continue;
            const auto& s = source[red]->odd;
            const auto& b = source[blue]->odd;
            no_bypass[red][blue] = b.first==b.second ? s.contains(b.first) : odd.read(s,b)[0];
        }
        for (int red=0; red<3; ++red) for (int first=0; first<3; ++first) {
            if (first==red) continue;
            const int second = 3-red-first;
            const auto& r = *source[red];
            const auto& a = *source[first];
            const auto& b = *source[second];
            const bool hit = no_bypass[red][first];
            const bool upper = hit && no_bypass[red][second] && b.odd.first!=b.odd.second;
            const bool physical = upper && exact.cut(r.odd,b.odd,r.full_parity,b.full_parity);
            const std::array<double,3> state{double(hit),double(physical),double(upper)};
            out.write(reinterpret_cast<const char*>(state.data()),state.size()*sizeof(double));
            const auto witness = clean.read(r.odd,r.seams,a.odd,a.seams,b.odd,b.seams,hit,no_bypass[red][second]);
            out.write(reinterpret_cast<const char*>(witness.data()),witness.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_equiscale

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_equiscale;
    try {
        if (argc!=16) throw std::invalid_argument("expected L, R, m, burn, kept, three SW and three current seeds, two sprinkling seeds, two output files");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),margin=std::stoi(argv[3]),
                  burn=std::stoi(argv[4]),kept=std::stoi(argv[5]);
        if (side!=2*width || width<8 || side>64 || margin<1 || burn<0 || kept<=shifts.back())
            throw std::invalid_argument("invalid equal-ratio geometry or replay length");
        const Graph graph = embedded_window(side,width);
        PairTest odd(graph);
        Reflection reflection(graph,side);
        Certificates clean(graph,side,margin);
        std::ofstream original(argv[14],std::ios::binary),source(argv[15],std::ios::binary);
        for (auto* stream : {&original,&source}) stream->exceptions(std::ios::failbit|std::ios::badbit);
        Archive archive;
        for (int k=0; k<3; ++k)
            archive[k] = sample(graph,odd,reflection,clean,std::stoull(argv[6+k]),std::stoull(argv[9+k]),burn,kept,original);
        NativeUnion exact(graph,std::stoull(argv[12]));
        PairUnion complete(graph,std::stoull(argv[13]));
        measure(archive,odd,exact,complete,clean,source);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

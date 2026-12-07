// New L64 ES triples and a small direct physical calibration at fixed R=16.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_calibration_64 {

using namespace native_bypass_repeat_calibration;
using native_bypass_repeat_host::Odd;
using native_bypass_repeat_host::Sampler;
using native_bypass_repeat_host::PairTest;
using native_bypass_repeat_host::Bottleneck;
using native_bypass_repeat_host::NativeUnion;
using native_bypass_repeat_physical::CoupledSW;
using native_bypass_repeat_physical::native;
using native_bypass_repeat_physical::full_far;
using native_bypass_repeat_clean::Certificates;
using native_bypass_repeat_clean::Evidence;
constexpr int side = 64;
constexpr std::array shifts{0,47,113,181};

struct Current {
    double mass = 0;
    Odd odd;
    std::vector<int> full_parity;
    Evidence seams;
};

std::vector<Current> sample(const Graph& g,PairTest& test,Reflection& reflected,Certificates& clean,Word native_seed,Word wide_seed,
                            int burn,int kept,std::ostream& out) {
    FKChain chain(g,beta,native_seed);
    Sampler source(g,test,wide_seed,0);
    for (int i=0; i<burn; ++i) chain.sweep();
    std::vector<Current> draws(kept);
    for (auto& draw : draws) {
        chain.sweep();
        auto measurement = reflected.read(chain);
        draw.mass = source.sample_one(chain,draw.odd,draw.full_parity);
        if (std::abs(measurement[0]-draw.mass)>1e-12)
            throw std::logic_error("L64 unconditioned window mass differs from the current source weight");
        draw.seams = clean.evidence(draw.odd);
        measurement[0] = draw.mass;
        out.write(reinterpret_cast<const char*>(measurement.data()),measurement.size()*sizeof(double));
    }
    return draws;
}

using Archive = std::array<std::vector<Current>,3>;

std::array<const Current*,3> owners(const Archive& draws,int i,int shift) {
    const int kept = draws[0].size();
    return {&draws[0][i],&draws[1][(i+shift)%kept],&draws[2][(i+2*shift)%kept]};
}

struct First {
    int shift,draw,red,blue;
    double weight;
};

std::vector<First> native_reports(const Archive& archive,PairTest& odd,NativeUnion& exact,Certificates& clean,std::ostream& out) {
    std::vector<First> eligible;
    for (int shift : shifts) for (int i=0; i<int(archive[0].size()); ++i) {
        const auto source = owners(archive,i,shift);
        const double w = source[0]->mass*source[1]->mass*source[2]->mass;
        out.write(reinterpret_cast<const char*>(&w),sizeof(w));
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
            const auto& b = *source[second];
            const bool hit = no_bypass[red][first];
            const bool upper = hit && no_bypass[red][second] && b.odd.first!=b.odd.second;
            const bool physical = upper && exact.cut(r.odd,b.odd,r.full_parity,b.full_parity);
            if (hit) eligible.push_back({shift,i,red,first,w});
            const std::array<double,3> state{double(hit),double(physical),double(upper)};
            out.write(reinterpret_cast<const char*>(state.data()),state.size()*sizeof(double));
            const auto& a = *source[first];
            const auto witness = clean.read(r.odd,r.seams,a.odd,a.seams,b.odd,b.seams,hit,no_bypass[red][second]);
            out.write(reinterpret_cast<const char*>(witness.data()),witness.size()*sizeof(double));
        }
    }
    return eligible;
}

void physical(const Graph& graph,const Archive& archive,const std::vector<First>& eligible,Word select_seed,Word sw_seed,
              int reports,int warm,int retained,std::ostream& out) {
    std::vector<double> weights;
    double total = 0;
    for (const auto& f : eligible) { weights.push_back(f.weight); total += f.weight; }
    if (total<=0) throw std::logic_error("no L64 first blue reports to calibrate");
    std::discrete_distribution<std::size_t> choose(weights.begin(),weights.end());
    Rng choice(select_seed),simulation(sw_seed);
    Bottleneck paths(graph,side);
    CoupledSW sw(graph,side,1,(1u<<native)|(1u<<full_far));
    for (int j=0; j<reports; ++j) {
        const auto& slot = eligible[choose(choice)];
        const auto chosen = owners(archive,slot.draw,slot.shift);
        const auto& red = chosen[slot.red]->odd;
        const auto& first = chosen[slot.blue]->odd;
        const auto ordered = paths.order(red);
        const int key = static_cast<int>(paths.read(red,ordered,first,true)[0]);
        if (key>=(side/2+1)*graph.n) throw std::logic_error("selected L64 report does not cut at any radius");
        const auto [vertices,edges] = sw.freeze(ordered,first,key);
        const std::array<double,8> header{double(slot.shift),double(slot.draw),double(slot.red),double(slot.blue),
            double(key),double(vertices[full_far-1]),double(edges[full_far-1]),slot.weight/total};
        out.write(reinterpret_cast<const char*>(header.data()),header.size()*sizeof(double));
        for (bool cold : {false,true}) for (const auto& block : sw.run(simulation(),cold,warm,retained)) {
            const std::array<double,2> value{block[native],block[full_far]};
            out.write(reinterpret_cast<const char*>(value.data()),value.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_calibration_64

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_calibration_64;
    try {
        if (argc!=18) throw std::invalid_argument("expected three native seeds, three wide seeds, three new seeds and replay settings");
        const int burn=std::stoi(argv[10]),kept=std::stoi(argv[11]),reports=std::stoi(argv[12]),
                  warm=std::stoi(argv[13]),retained=std::stoi(argv[14]);
        if (burn<0 || kept<256 || reports<1 || warm<1 || retained<2 || retained%2)
            throw std::invalid_argument("invalid L64 replay settings");
        const Graph graph = fixed_window_host(side);
        PairTest odd(graph);
        Reflection reflect(graph,side);
        Certificates clean(graph,side,1);
        std::ofstream original(argv[15],std::ios::binary),source(argv[16],std::ios::binary),modified(argv[17],std::ios::binary);
        for (auto* stream : {&original,&source,&modified}) stream->exceptions(std::ios::failbit|std::ios::badbit);
        Archive archive;
        for (int k=0; k<3; ++k) archive[k] = sample(graph,odd,reflect,clean,std::stoull(argv[1+k]),std::stoull(argv[4+k]),burn,kept,original);
        NativeUnion exact(graph,std::stoull(argv[7]));
        const auto reports_available = native_reports(archive,odd,exact,clean,source);
        original.flush();
        source.flush();
        physical(graph,archive,reports_available,std::stoull(argv[8]),std::stoull(argv[9]),reports,warm,retained,modified);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

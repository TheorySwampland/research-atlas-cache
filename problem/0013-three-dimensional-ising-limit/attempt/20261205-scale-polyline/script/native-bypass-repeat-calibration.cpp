// Extend the unchanged fixed-window R16/L32 report and start samples.
#include "native-bypass-repeat-calibration.hpp"

namespace native_bypass_repeat_calibration {

using native_bypass_repeat_host::Snapshot;
using native_bypass_repeat_host::PairTest;
using native_bypass_repeat_host::Bottleneck;
using native_bypass_repeat_host::Sampler;
using native_bypass_repeat_host::NativeUnion;
using native_bypass_repeat_host::kept_draws;

std::vector<Snapshot> sample_audit(const Graph& graph,PairTest& test,Bottleneck& paths,Reflection& probe,
                                  Word a,Word b,Word wide_a,Word wide_b,int burn,std::ostream& out,std::ostream& reflected) {
    FKChain first(graph,beta,a),second(graph,beta,b);
    Sampler sampler(graph,test,wide_a,wide_b);
    for (int i=0; i<burn; ++i) { first.sweep(); second.sweep(); }
    std::vector<Snapshot> draws(kept_draws);
    for (auto& draw : draws) {
        first.sweep();
        second.sweep();
        sampler.destination = &draw.value;
        sampler.full_parity_destination = &draw.all_odd;
        Sampler::read(&sampler,first,second);
        for (int k=0; k<2; ++k) draw.order[k]=paths.order(draw.value.colors[k]);
        out.write(reinterpret_cast<const char*>(draw.value.masses.data()),draw.value.masses.size()*sizeof(double));
        int k = 0;
        for (const auto* chain : {&first,&second}) {
            const auto measurement = probe.read(*chain);
            if (std::abs(measurement[0]-draw.value.masses[k++])>1e-12)
                throw std::logic_error("unconditioned FK reflection variance disagrees with the original wide weight");
            reflected.write(reinterpret_cast<const char*>(measurement.data()),measurement.size()*sizeof(double));
        }
    }
    return draws;
}

} // namespace native_bypass_repeat_calibration

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_calibration;
    try {
        if (argc!=21) throw std::invalid_argument("expected host geometry, original seeds, extended sweeps and four output files");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[10]),reports=std::stoi(argv[11]),warm=std::stoi(argv[12]),kept=std::stoi(argv[13]);
        if (side!=32 || burn<0 || reports<1 || warm<128 || kept<128 || kept%2)
            throw std::invalid_argument("invalid fixed-window thermal extension");
        const Graph graph = fixed_window_host(side);
        PairTest test(graph);
        Bottleneck paths(graph,side);
        Reflection probe(graph,side);
        std::ofstream own(argv[17],std::ios::binary),out(argv[18],std::ios::binary),
                      physical(argv[19],std::ios::binary),reflected(argv[20],std::ios::binary);
        for (auto* stream : {&own,&out,&physical,&reflected}) stream->exceptions(std::ios::failbit|std::ios::badbit);
        const auto a = sample_audit(graph,test,paths,probe,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[6]),std::stoull(argv[7]),burn,own,reflected);
        const auto b = sample_audit(graph,test,paths,probe,std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[8]),std::stoull(argv[9]),burn,own,reflected);
        NativeUnion exact(graph,std::stoull(argv[14]));
        const auto eligible = native_bypass_repeat_host::first_hits(graph,side,paths,exact,a,b,out);
        native_bypass_repeat_host::measure(graph,side,a,b,eligible,std::stoull(argv[15]),std::stoull(argv[16]),reports,warm,kept,physical);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

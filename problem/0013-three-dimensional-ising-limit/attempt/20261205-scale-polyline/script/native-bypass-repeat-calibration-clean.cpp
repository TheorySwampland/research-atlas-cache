// Replay the original first-hit reports and score preselected genuine seams.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_clean {

using native_bypass_repeat_host::Snapshot;
using native_bypass_repeat_host::PairTest;
using native_bypass_repeat_host::sample;
using native_bypass_repeat_host::kept_draws;
using native_bypass_repeat_host::shifts;
using native_bypass_repeat_host::fixed_window_host;

void replay(const Graph& g,int side,const std::vector<Snapshot>& a,const std::vector<Snapshot>& b,
            std::istream& prior,std::ostream& out) {
    Certificates readout(g,side,1);
    Bottleneck paths(g,side);
    std::array<std::vector<std::array<Evidence,2>>,2> records;
    for (int owner=0; owner<2; ++owner) for (const auto& current : owner==0 ? a : b)
        records[owner].push_back({readout.evidence(current.value.colors[0]),readout.evidence(current.value.colors[1])});
    const int prior_fields = side==16 ? 5 : 3,infinity=(side/2+1)*g.n;
    std::vector<double> old(2+8*prior_fields);
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        prior.read(reinterpret_cast<char*>(old.data()),old.size()*sizeof(double));
        const std::array<int,2> position{i,(i+shift)%kept_draws};
        const std::array<const Snapshot*,2> owner{&a[position[0]],&b[position[1]]};
        const std::array<double,2> w{owner[0]->value.weight(),owner[1]->value.weight()};
        if (w[0]!=old[0] || w[1]!=old[1]) throw std::logic_error("seam replay changed the original wide-window weights");
        out.write(reinterpret_cast<const char*>(w.data()),w.size()*sizeof(double));
        for (int j=0; j<8; ++j) {
            const int color=j/4,red=(j/2)%2,first=j%2,second=1-first;
            const auto& r = owner[red]->value.colors[color];
            const auto& blue = owner[first]->value.colors[1-color];
            const auto& other = owner[second]->value.colors[1-color];
            const auto& r_order = owner[red]->order[color];
            const int key=static_cast<int>(old[2+j*prior_fields]),key_second=static_cast<int>(old[2+(j^1)*prior_fields]);
            if (shift==0 && i%61==0 && paths.read(r,r_order,blue,true)[0]!=key)
                throw std::logic_error("the frozen first cutoff did not reproduce from the native source draw");
            const auto score = readout.read(r,records[red][position[red]][color],blue,records[first][position[first]][1-color],
                other,records[second][position[second]][1-color],key<infinity,key_second<infinity,key);
            out.write(reinterpret_cast<const char*>(score.data()),score.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_clean

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_clean;
    try {
        if (argc!=14) throw std::invalid_argument("expected host, native and wide seed quadruples, burn, and three file paths");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[10]);
        if ((side!=16 && side!=32) || burn<0) throw std::invalid_argument("invalid fixed-window seam replay");
        const Graph graph = fixed_window_host(side);
        PairTest pair(graph);
        Bottleneck paths(graph,side);
        std::ifstream old(argv[11],std::ios::binary);
        std::ofstream own(argv[12],std::ios::binary),out(argv[13],std::ios::binary);
        old.exceptions(std::ios::failbit|std::ios::badbit);
        own.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        const auto a = sample(graph,pair,paths,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[6]),std::stoull(argv[7]),burn,own);
        const auto b = sample(graph,pair,paths,std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[8]),std::stoull(argv[9]),burn,own);
        replay(graph,side,a,b,old,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

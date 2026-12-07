// Resume first-hit reports on the three-seam cut Hamiltonian and its edge-deleted partner.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_seam_loss {

using namespace native_bypass_repeat_host;
using native_bypass_repeat_clean::Certificates;
using native_bypass_repeat_physical::CoupledSW;
using native_bypass_repeat_physical::native;
using native_bypass_repeat_physical::full_far;
constexpr int side=32,margin=1;

void physical(const Graph& torus,const std::vector<Snapshot>& a,const std::vector<Snapshot>& b,
              std::istream& plan,std::ostream& out) {
    Graph cut(side,false);
    cut.windows=torus.windows;
    CoupledSW sw(cut,side,margin,(1u<<native)|(1u<<full_far));
    Bottleneck first_hit(torus,side);
    Certificates seam(torus,side,margin);
    int reports,warm,kept;
    plan >> reports >> warm >> kept;
    if (reports<1 || warm<1 || kept<2 || kept%2) throw std::invalid_argument("invalid isolated physical measurement plan");
    for (int j=0; j<reports; ++j) {
        int shift,i,role,key;
        Word hot,cold;
        plan >> shift >> i >> role >> key >> hot >> cold;
        if (std::find(shifts.begin(),shifts.end(),shift)==shifts.end() || i<0 || i>=kept_draws || role<0 || role>=8 || hot==cold)
            throw std::invalid_argument("invalid archived role slot or start seed");
        const std::array<const Snapshot*,2> owner{&a[i],&b[(i+shift)%kept_draws]};
        const int color=role/4;
        const auto& red=owner[(role/2)%2]->value.colors[color];
        const auto& blue=owner[role%2]->value.colors[1-color];
        const auto& ordered=owner[(role/2)%2]->order[color];
        if (red.first==red.second || blue.first==blue.second)
            throw std::logic_error("coincident pairs were excluded from the clean source stratum");
        const auto r=seam.seams(red),s=seam.seams(blue);
        for (int axis=0; axis<3; ++axis) if ((r[axis]|s[axis])&(Word{1}<<(side-1)))
            throw std::logic_error("a selected whole source component crosses a fixed seam");
        if (key>=(side/2+1)*torus.n || first_hit.read(red,ordered,blue,true)[0]!=key)
            throw std::logic_error("first cutoff key differs from the archived role slot");
        const auto [vertices,edges]=sw.freeze(ordered,blue,key);
        const std::array<double,6> head{double(shift),double(i),double(role),double(key),
                                      double(vertices[full_far-1]),double(edges[full_far-1])};
        out.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
        for (bool low_temperature_start : {false,true}) {
            for (const auto& half : sw.run(low_temperature_start ? cold : hot,low_temperature_start,warm,kept)) {
                const std::array<double,2> moments{half[native],half[full_far]};
                out.write(reinterpret_cast<const char*>(moments.data()),moments.size()*sizeof(double));
            }
        }
    }
}

} // namespace native_bypass_repeat_seam_loss

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_seam_loss;
    try {
        if (argc!=13) throw std::invalid_argument("expected four SW and four wide seeds, burn, a report plan and two outputs");
        const Graph torus=fixed_window_host(side);
        const int burn=std::stoi(argv[9]);
        PairTest pairs(torus);
        Bottleneck paths(torus,side);
        std::ifstream plan(argv[10]);
        std::ofstream native_mass(argv[11],std::ios::binary),out(argv[12],std::ios::binary);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        native_mass.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        const auto a=sample(torus,pairs,paths,std::stoull(argv[1]),std::stoull(argv[2]),std::stoull(argv[5]),std::stoull(argv[6]),burn,native_mass);
        const auto b=sample(torus,pairs,paths,std::stoull(argv[3]),std::stoull(argv[4]),std::stoull(argv[7]),std::stoull(argv[8]),burn,native_mass);
        physical(torus,a,b,plan,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

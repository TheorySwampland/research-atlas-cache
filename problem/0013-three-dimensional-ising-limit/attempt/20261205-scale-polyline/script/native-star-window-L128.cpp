// Stream the original L128 chain clocks and attach the passive-window observer.
#include "native-root-overlap-L128-stream.inc"
#include "native-star-window-lib.inc"

namespace native_star_window_L128 {

using namespace native_root_overlap_L128;
using native_star_window::ReplayObserver;
using native_star_window::replay_score_count;

void replay(const Graph& g,const Bonds& bonds,const std::array<Word,3>& sw,const std::array<Word,3>& wide,
            Word recolor,int burn,int kept,int repeats,std::ostream& scores,std::ostream& diagnostics) {
    PairTest pairs(g);
    FKChain frame(g,beta,0);
    std::array<std::unique_ptr<Stream>,3> stream;
    for (int j=0; j<3; ++j) stream[j]=std::make_unique<Stream>(g,bonds,pairs,sw[j],wide[j],j*shift_step+1);
    VarianceAudit audit(g);
    for (int step=1; step<=burn; ++step) {
        const bool check=step%64==0 || step==burn;
        for (int j=0; j<3; ++j) {
            stream[j]->step(frame);
            if (check) write(diagnostics,std::array<double,4>{0,double(j),double(step),audit.read(frame)});
        }
    }
    Overlap overlap(g,recolor);
    ReplayObserver observer(g,bonds,std::pow(double(side),-.75));
    constexpr int history=2*shift_step;
    for (int now=0; now<history+kept; ++now) {
        for (int j=0; j<3; ++j) stream[j]->retain(frame,now);
        if (now<history) continue;
        const int slot=now-history;
        for (int j=0; j<3; ++j) write(diagnostics,std::array<double,4>{1,double(j),double(slot),stream[j]->get(now).mass});
        for (int s : offsets) {
            const std::array<const Snapshot*,3> x{&stream[0]->get(now),&stream[1]->get(now-s),&stream[2]->get(now-2*s)};
            write(scores,std::array{double(slot),double(s),x[0]->mass,x[1]->mass,x[2]->mass});
            for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
                if (a==b) continue;
                const auto& red=x[a]->root;
                const auto& first=x[b]->root;
                const bool cut=first.first==first.second ? red.contains(first.first) : pairs.read(red,first)[0];
                if (cut) {
                    write(scores,overlap.read(*x[a],*x[3-a-b],repeats,observer));
                    write(scores,observer.finish(repeats));
                } else {
                    write(scores,Readout{});
                    write(scores,std::array<double,2*replay_score_count>{});
                }
            }
        }
    }
}

} // namespace native_star_window_L128

int main(int argc,char** argv) {
    using namespace native_star_window_L128;
    try {
        if (argc!=13) throw std::invalid_argument("expected burn, kept, recolors, three SW seeds, three source seeds, recolor seed and two outputs");
        const int burn=std::stoi(argv[1]),kept=std::stoi(argv[2]),repeats=std::stoi(argv[3]);
        if (burn<1 || kept<2 || kept%2 || repeats<2) throw std::invalid_argument("invalid L128 overlap plan");
        std::array<Word,3> sw{},wide{};
        for (int j=0; j<3; ++j) { sw[j]=std::stoull(argv[4+j]); wide[j]=std::stoull(argv[7+j]); }
        std::ofstream out(argv[11],std::ios::binary),diag(argv[12],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        diag.exceptions(std::ios::failbit|std::ios::badbit);
        const Graph graph=window_host(side,width);
        const Bonds bonds(graph,side,std::pow(double(side),-.75));
        replay(graph,bonds,sw,wide,std::stoull(argv[10]),burn,kept,repeats,out,diag);
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}

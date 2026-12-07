// Streaming L128 application of the existing weak-seam exact overlap observable.
#include "native-root-overlap-lib.inc"
#include <chrono>
#include <memory>

namespace native_root_overlap_L128 {

using namespace native_root_overlap;
constexpr int side=128,width=64,shift_step=7;
constexpr std::array offsets{0,shift_step};

class Stream {
public:
    Stream(const Graph& graph,const Bonds& bonds,PairTest& test,Word sw_seed,Word source_seed,int ring_size)
        : sw(graph,bonds,sw_seed),sampler(graph,test,source_seed,0),ring(ring_size) {}

    void step(FKChain& frame) { sw.sweep(frame); }

    void retain(FKChain& frame,int i) {
        sw.sweep(frame);
        auto& row=ring[i%ring.size()];
        row.root.vertices.clear();
        row.root.source_edges.clear();
        row.mass=sampler.sample_one(frame,row.root,parity);
        row.open.clear();
        row.open.reserve(frame.tree.size()+frame.non_tree.size());
        row.open.insert(row.open.end(),frame.tree.begin(),frame.tree.end());
        row.open.insert(row.open.end(),frame.non_tree.begin(),frame.non_tree.end());
    }

    const Snapshot& get(int i) const { return ring[i%ring.size()]; }

private:
    SoftFK sw;
    Sampler sampler;
    std::vector<Snapshot> ring;
    std::vector<int> parity;
};

class VarianceAudit {
public:
    explicit VarianceAudit(const Graph& graph) : g(graph),components(g.n),mass(g.n) {}

    double read(const FKChain& x) {
        components.reset();
        for (int e : x.tree) components.join(g.edges[e].first,g.edges[e].second);
        touched.clear();
        for (const auto& w : g.windows) for (const auto& [v,a] : w) {
            const int r=components.root(v);
            if (!mass[r]) touched.push_back(r);
            mass[r]+=a;
        }
        double total=0;
        for (int r : touched) {
            total+=mass[r]*mass[r];
            mass[r]=0;
        }
        return total;
    }

private:
    const Graph& g;
    Components components;
    std::vector<double> mass;
    std::vector<int> touched;
};

void run(const Graph& g,const Bonds& bonds,const std::array<Word,3>& sw,const std::array<Word,3>& wide,Word recolor,
         int burn,int kept,int repeats,std::ostream& scores,std::ostream& diagnostics) {
    const auto start=std::chrono::steady_clock::now();
    auto progress=[&](const char* stage,int now,int target) {
        const auto dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cerr << "L128 " << stage << " " << now << '/' << target << " in " << dt << "s\n";
    };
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
        if (check) progress("burn",step,burn);
    }
    Overlap overlap(g,recolor);
    NoGateObservation observer;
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
                const bool hit=first.first==first.second ? red.contains(first.first) : pairs.read(red,first)[0];
                write(scores,hit ? overlap.read(*x[a],*x[3-a-b],repeats,observer) : Readout{});
            }
        }
        if ((slot+1)%24==0 || slot+1==kept) progress("retained",slot+1,kept);
    }
}

} // namespace native_root_overlap_L128

int main(int argc,char** argv) {
    using namespace native_root_overlap_L128;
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
        run(graph,bonds,sw,wide,std::stoull(argv[10]),burn,kept,repeats,out,diag);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

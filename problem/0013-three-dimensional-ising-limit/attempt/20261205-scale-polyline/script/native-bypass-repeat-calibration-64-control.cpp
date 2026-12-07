// Freeze the original reports and run the two nearby H64 Hamiltonians with shared coins.
#include "native-bypass-repeat-calibration-clean.hpp"

namespace native_bypass_repeat_calibration_64_control {

using namespace native_bypass_repeat_host;
using native_bypass_repeat_physical::CoupledSW;
using native_bypass_repeat_physical::full;
using native_bypass_repeat_physical::full_far;
constexpr int side=64,margin=1;
using Header=std::array<double,8>;

struct Report {
    Header head;
    std::array<Odd,2> root;
};

void freeze(const Graph& graph,const std::array<Word,3>& sw_seed,const std::array<Word,3>& wide_seed,
            int burn,int kept,int count,std::istream& old_native,std::istream& old_physical,std::ostream& frozen) {
    std::vector<Report> reports(count);
    for (auto& report : reports) {
        std::array<double,16> row;
        old_physical.read(reinterpret_cast<char*>(row.data()),row.size()*sizeof(double));
        std::copy_n(row.begin(),report.head.size(),report.head.begin());
        if (row[0]<0 || row[0]>=kept || row[1]<0 || row[1]>=kept || row[2]<0 || row[2]>2 || row[3]<0 || row[3]>2
                || row[2]==row[3] || row[4]>=(side/2+1)*graph.n)
            throw std::logic_error("invalid original H64 slot");
    }
    PairTest test(graph);
    Bottleneck hits(graph,side);
    for (int k=0; k<3; ++k) {
        std::vector<std::vector<Odd*>> requested(kept);
        int stop=-1;
        for (auto& report : reports) for (int role=0; role<2; ++role) {
            if (int(report.head[2+role])!=k) continue;
            const int i=(int(report.head[1])+k*int(report.head[0]))%kept;
            requested[i].push_back(&report.root[role]);
            stop=std::max(stop,i);
        }
        if (stop<0) continue;
        FKChain chain(graph,beta,sw_seed[k]);
        Sampler source(graph,test,wide_seed[k],0);
        for (int i=0; i<burn; ++i) chain.sweep();
        old_native.seekg(std::streamoff(k)*kept*4*sizeof(double));
        std::vector<int> parity;
        for (int i=0; i<=stop; ++i) {
            chain.sweep();
            Odd marked;
            const double mass=source.sample_one(chain,marked,parity);
            std::array<double,4> old;
            old_native.read(reinterpret_cast<char*>(old.data()),old.size()*sizeof(double));
            if (mass!=old[0]) throw std::logic_error("wide FK mass differs from the frozen original trajectory");
            for (auto* target : requested[i]) *target=marked;
        }
    }
    for (const auto& [head,root] : reports) {
        const auto order=hits.order(root[0]);
        const auto key=hits.read(root[0],order,root[1],true)[0];
        if (key!=head[4]) throw std::logic_error("archived first stop changed on the physical replay");
        if (root[1].vertices.size()!=static_cast<std::size_t>((graph.n+63)/64))
            throw std::logic_error("first blue root is missing");
        frozen.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
        const auto length=static_cast<std::uint32_t>(order.size());
        frozen.write(reinterpret_cast<const char*>(&length),sizeof(length));
        frozen.write(reinterpret_cast<const char*>(order.data()),order.size()*sizeof(int));
        frozen.write(reinterpret_cast<const char*>(root[1].vertices.data()),root[1].vertices.size()*sizeof(Word));
    }
}

void measure(const Graph& graph,Word seed,int count,int warm,int kept,std::istream& frozen,std::ostream& out) {
    Rng simulation(seed);
    CoupledSW sw(graph,side,margin,(1u<<full)|(1u<<full_far));
    for (int j=0; j<count; ++j) {
        Header head;
        std::uint32_t n;
        frozen.read(reinterpret_cast<char*>(head.data()),head.size()*sizeof(double));
        frozen.read(reinterpret_cast<char*>(&n),sizeof(n));
        if (n>std::uint32_t(graph.n)) throw std::logic_error("invalid frozen red root list");
        std::vector<int> order(n);
        Odd first;
        first.vertices.resize((graph.n+63)/64);
        frozen.read(reinterpret_cast<char*>(order.data()),order.size()*sizeof(int));
        frozen.read(reinterpret_cast<char*>(first.vertices.data()),first.vertices.size()*sizeof(Word));
        const auto [vertices,edges]=sw.freeze(order,first,static_cast<int>(head[4]));
        if (vertices[full_far-1]!=head[5] || edges[full_far-1]!=head[6])
            throw std::logic_error("archived physical deletions differ at the original stop");
        const std::array<double,2> full_counts{double(vertices[full-1]),double(edges[full-1])};
        out.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
        out.write(reinterpret_cast<const char*>(full_counts.data()),full_counts.size()*sizeof(double));
        for (bool cold : {false,true}) for (const auto& half : sw.run(simulation(),cold,warm,kept)) {
            const std::array<double,2> moments{half[full],half[full_far]};
            out.write(reinterpret_cast<const char*>(moments.data()),moments.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_calibration_64_control

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_calibration_64_control;
    try {
        if (argc<2) throw std::invalid_argument("expected freeze or measure mode");
        const std::string mode(argv[1]);
        const Graph graph=fixed_window_host(side);
        if (mode=="freeze" && argc==14) {
            std::array<Word,3> sw_seed{},wide_seed{};
            for (int k=0; k<3; ++k) { sw_seed[k]=std::stoull(argv[2+k]); wide_seed[k]=std::stoull(argv[5+k]); }
            const int burn=std::stoi(argv[8]),kept=std::stoi(argv[9]),count=std::stoi(argv[10]);
            std::ifstream native(argv[11],std::ios::binary),physical(argv[12],std::ios::binary);
            std::ofstream frozen(argv[13],std::ios::binary);
            for (auto* stream : {&native,&physical}) stream->exceptions(std::ios::failbit|std::ios::badbit);
            frozen.exceptions(std::ios::failbit|std::ios::badbit);
            freeze(graph,sw_seed,wide_seed,burn,kept,count,native,physical,frozen);
        } else if (mode=="measure" && argc==8) {
            const Word seed=std::stoull(argv[2]);
            const int count=std::stoi(argv[3]),warm=std::stoi(argv[4]),kept=std::stoi(argv[5]);
            if (count<1 || warm<1 || kept<2 || kept%2) throw std::invalid_argument("invalid coupled SW plan");
            std::ifstream frozen(argv[6],std::ios::binary);
            std::ofstream out(argv[7],std::ios::binary);
            frozen.exceptions(std::ios::failbit|std::ios::badbit);
            out.exceptions(std::ios::failbit|std::ios::badbit);
            measure(graph,seed,count,warm,kept,frozen,out);
        } else {
            throw std::invalid_argument("incorrect mode or paths");
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

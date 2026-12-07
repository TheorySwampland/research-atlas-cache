// Count shared physical red sites for each pair of exterior overlap clusters.
#include "native-root-overlap-lib.inc"

#include <bit>
#include <unordered_map>

namespace native_root_overlap_incident_moment {

using namespace native_root_overlap;
constexpr std::array thresholds{1,2,4,8,16};

enum ScoreIndex {
    mass_zero, mass_first, mass_second, spin_difference_mass, spin_difference_first,
    uncolored_zero, uncolored_first, uncolored_second, tail_start
};
constexpr auto moment_count=tail_start+3*thresholds.size();
using Moments=std::array<double,moment_count>;

class IncidenceMoments {
public:
    explicit IncidenceMoments(const Graph& graph) : g(graph), mass(graph.n) {}

    void prepare(const Odd& red,const std::vector<Edge>&,const Window& exterior_marks) {
        marks=&exterior_marks;
        neighbors.clear();
        for (int w=0; w<int(red.vertices.size()); ++w) {
            Word occupied=red.vertices[w];
            while (occupied) {
                const int site=64*w+std::countr_zero(occupied);
                occupied&=occupied-1;
                bool outside=false;
                std::array<int,6> n;
                n.fill(-1);
                for (int d=0; d<g.degree[site]; ++d) {
                    const int v=g.neighbor[site][d];
                    if (red.contains(v)) continue;
                    n[d]=v;
                    outside=true;
                }
                if (outside) neighbors.push_back(n);
            }
        }
        total={};
        squares={};
    }

    template<class HostSpin>
    void observe(Components& exterior,const std::vector<std::uint8_t>& eps,HostSpin host_spin) {
        marked.clear();
        for (const auto& [site,weight] : *marks) {
            const int r=exterior.root(site);
            if (!mass[r]) marked.push_back(r);
            mass[r]+=weight;
        }
        multiplicity.clear();
        for (const auto& n : neighbors) {
            ports.clear();
            for (int site : n) {
                if (site<0) continue;
                const int r=exterior.root(site);
                if (mass[r]) ports.push_back(r);
            }
            std::sort(ports.begin(),ports.end());
            ports.erase(std::unique(ports.begin(),ports.end()),ports.end());
            for (auto a=ports.begin(); a!=ports.end(); ++a)
                for (auto b=a+1; b!=ports.end(); ++b)
                    ++multiplicity[(Word(unsigned(*a))<<32)|unsigned(*b)];
        }
        Moments x{};
        for (const auto& [key,n] : multiplicity) {
            const int a=key>>32,b=key&0xffffffffU;
            const double w=4*mass[a]*mass[b];
            const double first=w*n,second=first*n;
            x[uncolored_zero]+=w;
            x[uncolored_first]+=first;
            x[uncolored_second]+=second;
            if (eps[a]==eps[b]) continue;
            x[mass_zero]+=w;
            x[mass_first]+=first;
            x[mass_second]+=second;
            if (host_spin(a)!=host_spin(b)) {
                x[spin_difference_mass]+=w;
                x[spin_difference_first]+=first;
            }
            for (std::size_t k=0; k<thresholds.size(); ++k) if (n>thresholds[k]) {
                x[tail_start+3*k]+=w;
                x[tail_start+3*k+1]+=first;
                x[tail_start+3*k+2]+=second;
            }
        }
        for (int r : marked) mass[r]=0;
        for (std::size_t k=0; k<moment_count; ++k) {
            total[k]+=x[k];
            squares[k]+=x[k]*x[k];
        }
    }

    void observe_final(Components&,const std::vector<std::uint8_t>&) {}

    std::array<double,2*moment_count> finish(int repeats) const {
        std::array<double,2*moment_count> data{};
        for (std::size_t k=0; k<moment_count; ++k) {
            data[k]=total[k]/repeats;
            const double centered=squares[k]-total[k]*total[k]/repeats;
            data[moment_count+k]=std::max(0.,centered)/(repeats*(repeats-1));
        }
        return data;
    }

private:
    const Graph& g;
    const Window* marks=nullptr;
    std::vector<double> mass;
    std::vector<int> marked,ports;
    std::vector<std::array<int,6>> neighbors;
    std::unordered_map<Word,int> multiplicity;
    Moments total{},squares{};
};

void inspect(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pairs,Overlap& overlap,
             IncidenceMoments& moments,int repeats,std::ostream& out) {
    const int kept=snapshots[0].size();
    for (int shift : native_bypass_repeat_soft_seam::shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Snapshot*,3> x{
            &snapshots[0][i],&snapshots[1][(i+shift)%kept],&snapshots[2][(i+2*shift)%kept]
        };
        write(out,std::array{x[0]->mass,x[1]->mass,x[2]->mass});
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=x[a]->root;
            const auto& first=x[b]->root;
            const bool cut=first.first==first.second ? red.contains(first.first) : pairs.read(red,first)[0];
            if (cut) {
                write(out,overlap.read(*x[a],*x[3-a-b],repeats,moments));
                write(out,moments.finish(repeats));
            } else {
                write(out,Readout{});
                write(out,std::array<double,2*moment_count>{});
            }
        }
    }
}

} // namespace native_root_overlap_incident_moment

int main(int argc,char** argv) {
    using namespace native_root_overlap_incident_moment;
    try {
        if (argc!=14) throw std::invalid_argument("expected geometry, archived seeds, recolors and output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        const int repeats=std::stoi(argv[12]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=native_bypass_repeat_soft_seam::shifts.back()
            || burn<0 || repeats<2)
            throw std::invalid_argument("invalid incidence replay settings");
        const Graph graph=window_host(L,R);
        const Bonds bonds(graph,L,std::pow(double(L),-.75));
        PairTest pairs(graph);
        Overlap overlap(graph,std::stoull(argv[11]));
        IncidenceMoments moments(graph);
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j)
            snapshots[j]=archive(graph,bonds,pairs,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[13],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        inspect(snapshots,pairs,overlap,moments,repeats,out);
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}

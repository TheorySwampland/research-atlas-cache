// Recolor the original weak-seam FK snapshots and read their exact hard-root variance loss.
#include "native-bypass-wide-root-fk-lib.inc"

namespace native_root_overlap {

using namespace native_bypass_wide_root_fk;

enum Measure {
    sampled, direct, multiple, exact, exterior, incident_end, exterior_direct, exterior_multiple, one_red_site, count
};
using Score = std::array<double,count>;
using Readout = std::array<double,2+2*count>;

struct NoGateObservation {
    void prepare(const Odd&,const std::vector<Edge>&,const Window&) {}
    void observe(Components&,const std::vector<std::uint8_t>&) {}
    void observe_final(Components&,const std::vector<std::uint8_t>&) {}
};

class Overlap {
public:
    Overlap(const Graph& graph,Word seed)
        : g(graph), colors(seed), hard(graph.n), host(graph.n), joined(graph.n),
          host_root(graph.n), hard_root(graph.n), color(graph.n), eps(graph.n),
          mass(graph.n), outside_mass(graph.n), final_mass(graph.n) {
        for (const auto& w : g.windows) marks.insert(marks.end(),w.begin(),w.end());
    }

    template<class Observer>
    Readout read(const Snapshot& red,const Snapshot& blue,int repeats,Observer& observer) {
        prepare(red,blue);
        observer.prepare(red.root,incident,out_marks);
        Score total{}, squares{};
        for (int j=0; j<repeats; ++j) {
            const Score x=recolor_and_measure(observer);
            for (int k=0; k<count; ++k) {
                total[k]+=x[k];
                squares[k]+=x[k]*x[k];
            }
        }
        Readout result{1., blue.mass-hard_mass};
        for (int k=0; k<count; ++k) {
            result[2+k]=total[k]/repeats;
            const double centered=squares[k]-total[k]*total[k]/repeats;
            result[2+count+k]=repeats>1 ? std::max(0.,centered)/(repeats*(repeats-1)) : 0.;
        }
        return result;
    }

private:
    const Graph& g;
    Rng colors;
    Components hard,host,joined;
    std::vector<int> host_root,hard_root;
    std::vector<std::uint8_t> color,eps;
    std::vector<Edge> red_out,blue_out,incident,cross,shortcuts,links;
    Window marks,out_marks,in_marks;
    std::vector<double> mass,outside_mass;
    // Final cluster mass in the exterior plus, exterior minus, and interior sets.
    std::vector<std::array<double,3>> final_mass;
    std::vector<int> hard_touched,before,after;
    double hard_mass=0, inside_diagonal=0;

    void prepare(const Snapshot& red,const Snapshot& blue) {
        red_out.clear();
        hard.reset();
        for (int e : red.open) {
            const auto [a,b]=g.edges[e];
            if (red.root.contains(a) || red.root.contains(b)) continue;
            red_out.emplace_back(a,b);
            hard.join(a,b);
        }
        blue_out.clear();
        incident.clear();
        host.reset();
        for (int e : blue.open) {
            auto [a,b]=g.edges[e];
            host.join(a,b);
            const bool a_in=red.root.contains(a),b_in=red.root.contains(b);
            if (!a_in && !b_in) blue_out.emplace_back(a,b);
            else {
                if (!a_in) std::swap(a,b);
                incident.emplace_back(a,b);
            }
        }
        for (int v=0; v<g.n; ++v) {
            hard_root[v]=hard.root(v);
            host_root[v]=host.root(v);
        }
        out_marks.clear();
        in_marks.clear();
        hard_touched.clear();
        inside_diagonal=0;
        for (const auto& [v,w] : marks) {
            const int r=hard_root[v];
            if (!mass[r]) hard_touched.push_back(r);
            mass[r]+=w;
            if (red.root.contains(v)) {
                in_marks.emplace_back(v,w);
                inside_diagonal+=w*w;
            } else out_marks.emplace_back(v,w);
        }
        hard_mass=0;
        for (int j : hard_touched) {
            hard_mass+=mass[j]*mass[j];
            mass[j]=0;
        }
        // Only entries with exactly one endpoint in S can make a one-site shortcut.
        // An inside second endpoint is still recognized by its membership in the actual root.
        links.clear();
        for (const auto& [a,b] : incident)
            if (!red.root.contains(b)) links.emplace_back(a,b);
    }

    void draw_overlap() {
        // The two bits assigned at each potential root are independent cluster signs.
        for (int v=0; v<g.n;) {
            Word bits=colors();
            for (int stop=std::min(v+32,g.n); v<stop; ++v,bits>>=2)
                color[v]=bits&3;
        }
        for (int v=0; v<g.n; ++v)
            eps[v]=(color[host_root[v]]&1)^(color[hard_root[v]]>>1);
    }

    double one_site_mass() {
        // joined currently contains only the monochromatic open edges outside S.
        before.clear();
        for (const auto& [v,w] : out_marks) {
            const int r=joined.root(v);
            if (!outside_mass[r]) before.push_back(r);
            outside_mass[r]+=w;
        }
        shortcuts.clear();
        for (const auto& [s,b] : links) {
            int j=joined.root(b);
            if (outside_mass[j]) shortcuts.emplace_back(s,j);
        }
        std::sort(shortcuts.begin(),shortcuts.end());
        shortcuts.erase(std::unique(shortcuts.begin(),shortcuts.end()),shortcuts.end());
        cross.clear();
        auto first=shortcuts.begin();
        while (first!=shortcuts.end()) {
            auto last=first+1;
            while (last!=shortcuts.end() && last->first==first->first) ++last;
            for (auto i=first; i!=last; ++i) for (auto j=i+1; j!=last; ++j)
                if (eps[i->second]!=eps[j->second]) cross.emplace_back(i->second,j->second);
            first=last;
        }
        std::sort(cross.begin(),cross.end());
        cross.erase(std::unique(cross.begin(),cross.end()),cross.end());
        double sum=0;
        for (const auto& [a,b] : cross) sum+=outside_mass[a]*outside_mass[b];
        for (int j : before) outside_mass[j]=0;
        return 4*sum;
    }

    template<class Observer>
    Score recolor_and_measure(Observer& observer) {
        draw_overlap();
        joined.reset();
        // Given both spin fields, open original FK edges are independent Bernoulli
        // on satisfied edges. When both replicas agree along an exterior edge,
        // their union realizes 1-exp(-4J); when their products differ K=0.
        for (const auto& [a,b] : red_out) if (eps[a]==eps[b]) joined.join(a,b);
        for (const auto& [a,b] : blue_out) if (eps[a]==eps[b]) joined.join(a,b);
        const double one_site=one_site_mass();
        const auto host_spin=[this](int v) { return color[host_root[v]]&1; };
        if constexpr (requires { observer.observe(joined,eps,host_spin); })
            observer.observe(joined,eps,host_spin);
        else observer.observe(joined,eps);
        // On incident bonds, K=J and the unmodified third-role bond is already
        // the desired toss. Build the components before the cross-sign joins.
        for (const auto& [a,b] : incident) if (eps[a]==eps[b]) joined.join(a,b);
        before.clear();
        for (const auto& [v,w] : out_marks) {
            const int r=joined.root(v);
            if (!mass[r]) before.push_back(r);
            mass[r]+=w;
            outside_mass[r]+=w;
        }
        for (const auto& [v,w] : in_marks) {
            const int r=joined.root(v);
            if (!mass[r]) before.push_back(r);
            mass[r]+=w;
        }
        cross.clear();
        for (const auto& [a,b] : incident) if (eps[a]!=eps[b]) {
            const int p=joined.root(a),q=joined.root(b);
            cross.emplace_back(std::min(p,q),std::max(p,q));
        }
        std::sort(cross.begin(),cross.end());
        cross.erase(std::unique(cross.begin(),cross.end()),cross.end());
        double single=0, outside_single=0;
        for (const auto& [a,b] : cross) {
            single+=4*mass[a]*mass[b];
            outside_single+=4*outside_mass[a]*outside_mass[b];
            joined.join(a,b);
        }
        observer.observe_final(joined,eps);
        after.clear();
        double total_sample=0;
        // First evaluate the score for the sampled signs on S.
        for (int s : before) {
            const int j=joined.root(s);
            auto& f=final_mass[j];
            if (!(f[0] || f[1])) after.push_back(j);
            f[eps[s]]+=mass[s];
        }
        for (int j : after) {
            auto& f=final_mass[j];
            total_sample+=4*f[0]*f[1];
            f={};
        }
        after.clear();
        // The uncolored graph is independent of the fair tau signs at each
        // isolated hard-model site in S, allowing their exact integration.
        for (int s : before) {
            const int j=joined.root(s);
            auto& f=final_mass[j];
            if (!(f[0] || f[1] || f[2])) after.push_back(j);
            f[eps[s]]+=outside_mass[s];
            f[2]+=mass[s]-outside_mass[s];
            mass[s]=0;
            outside_mass[s]=0;
        }
        double total_outside=0,total_incident=-inside_diagonal;
        for (int j : after) {
            auto& f=final_mass[j];
            total_outside+=4*f[0]*f[1];
            total_incident+=2*f[2]*(f[0]+f[1])+f[2]*f[2];
            f={};
        }
        const auto nonnegative=[](double x) {
            if (x < -2e-12) throw std::logic_error("invalid nested overlap mass");
            return std::max(0.,x);
        };
        nonnegative(outside_single-one_site);
        total_incident=nonnegative(total_incident);
        return {total_sample,single,nonnegative(total_sample-single),total_outside+total_incident,
                total_outside,total_incident,outside_single,nonnegative(total_outside-outside_single),one_site};
    }
};

void replay(const std::array<std::vector<Snapshot>,3>& snapshots,PairTest& pair,Overlap& overlap,
            int repeats,std::ostream& out) {
    const int kept=snapshots[0].size();
    NoGateObservation observer;
    for (int shift : native_bypass_repeat_soft_seam::shifts) for (int i=0; i<kept; ++i) {
        const std::array<const Snapshot*,3> x{
            &snapshots[0][i],&snapshots[1][(i+shift)%kept],&snapshots[2][(i+2*shift)%kept]
        };
        write(out,std::array{x[0]->mass,x[1]->mass,x[2]->mass});
        for (int a=0; a<3; ++a) for (int b=0; b<3; ++b) {
            if (a==b) continue;
            const auto& red=x[a]->root;
            const auto& first=x[b]->root;
            const bool cut=first.first==first.second ? red.contains(first.first) : pair.read(red,first)[0];
            write(out,cut ? overlap.read(*x[a],*x[3-a-b],repeats,observer) : Readout{});
        }
    }
}

} // namespace native_root_overlap

int main(int argc,char** argv) {
    using namespace native_root_overlap;
    try {
        if (argc!=14) throw std::invalid_argument("expected geometry, six archived seeds, recoloring seed and count, and output path");
        const int L=std::stoi(argv[1]),R=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        const int repeats=std::stoi(argv[12]);
        if (L!=2*R || (L!=16 && L!=32 && L!=64) || kept<=native_bypass_repeat_soft_seam::shifts.back()
            || burn<0 || repeats<1)
            throw std::invalid_argument("invalid weak-seam replay geometry, original settings, or recolor count");
        const Graph graph=window_host(L,R);
        const Bonds bonds(graph,L,std::pow(double(L),-.75));
        PairTest pair(graph);
        Overlap overlap(graph,std::stoull(argv[11]));
        std::array<std::vector<Snapshot>,3> snapshots;
        for (int j=0; j<3; ++j)
            snapshots[j]=archive(graph,bonds,pair,std::stoull(argv[5+j]),std::stoull(argv[8+j]),burn,kept);
        std::ofstream out(argv[13],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        replay(snapshots,pair,overlap,repeats,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

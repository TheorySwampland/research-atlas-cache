// Replay FK source components at the unchanged wide-window stopping reports.
#include "native-bypass-repeat-wide-lib.inc"
#include <bit>

namespace native_bypass_repeat_fk {

using native_bypass_repeat::Odd;
using native_bypass_repeat::Word;
using native_bypass_repeat::PairTest;
using native_bypass_repeat::Seeds;
using native_bypass_repeat::beta;
using native_bypass_repeat::shifts;
using native_bypass_repeat::kept_draws;
using native_bypass_repeat_wide::Record;
using native_bypass_repeat_wide::Sampler;

enum Arm { full, stopped, stopped_without_points, stopped_spaced, full_spaced, arms };
constexpr unsigned all = (1u<<arms)-1;
constexpr int old_trial_fields = 5, trials = 8;
using OldRow = std::array<double,2+trials*old_trial_fields>;

struct Draw {
    Record wide;
    std::array<std::vector<int>,2> fk_edges,all_odd;
};

class Capture {
public:
    Capture(const Graph& graph,PairTest& parity,Word a,Word b)
        : g(graph),wide(g,parity,a,b),fk(g.n),recorded(g.edges.size()) {}

    static void read(void* context,const FKChain& a,const FKChain& b) {
        auto& self = *static_cast<Capture*>(context);
        self.wide.destination = &self.destination->wide;
        self.wide.full_parity_destination = &self.destination->all_odd;
        Sampler::read(&self.wide,a,b);
        self.capture(a,0);
        self.capture(b,1);
    }

    Draw* destination = nullptr;

private:
    const Graph& g;
    Sampler wide;
    Components fk;
    std::vector<int> recorded;
    int serial = 0;

    void capture(const FKChain& configuration,int color) {
        fk.reset();
        for (int e : configuration.tree) fk.join(g.edges[e].first,g.edges[e].second);
        const auto& endpoints = destination->wide.colors[color];
        const int source = fk.root(endpoints.first);
        if (fk.root(endpoints.second)!=source) throw std::logic_error("saved endpoints do not share the original FK cluster");
        ++serial;
        auto& occupied = destination->fk_edges[color];
        for (const auto* edges : {&configuration.tree,&configuration.non_tree}) for (int e : *edges) {
            if (fk.root(g.edges[e].first)!=source) continue;
            occupied.push_back(e);
            recorded[e] = serial;
        }
        for (int e : endpoints.source_edges) if (recorded[e]!=serial)
            throw std::logic_error("source-odd edge was missing in the full original FK replay");
    }
};

std::vector<Draw> replay(const Graph& graph,PairTest& parity,Seeds native,Word a,Word b,
                         int burn,int bin,const std::string& prefix) {
    Experiment experiment(graph,beta,native[0],native[1],native[2]);
    Capture capture(graph,parity,a,b);
    std::vector<Draw> rows(kept_draws);
    std::ofstream audit(prefix+".audit"),own(prefix+"-own.bin",std::ios::binary);
    audit.exceptions(std::ios::failbit|std::ios::badbit);
    own.exceptions(std::ios::failbit|std::ios::badbit);
    audit << std::setprecision(17);
    for (int i=0; i<burn; ++i) experiment.burn();
    for (int i=0; i<kept_draws; i+=bin) {
        Sample total{};
        for (int j=0; j<bin; ++j) {
            auto& row = rows[i+j];
            capture.destination = &row;
            const auto recorded = experiment.read(nullptr,i+j,0,nullptr,&capture,Capture::read);
            for (int k=0; k<columns; ++k) total[k] += recorded[k];
            const auto& wide = row.wide;
            const std::array<double,5> check{recorded[mass_product],wide.masses[0],wide.masses[1],
                double(wide.colors[0].first==wide.colors[0].second),double(wide.colors[1].first==wide.colors[1].second)};
            own.write(reinterpret_cast<const char*>(check.data()),check.size()*sizeof(double));
        }
        for (int k=0; k<columns; ++k) audit << total[k]/bin << (k+1==columns ? '\n' : ' ');
    }
    return rows;
}

class Cut {
public:
    Cut(const Graph& graph,int side,Word seed)
        : g(graph),side(side),area(side*side),inf((side/2+1)*g.n),marked(g.n),excluded(g.n),
          components{Components(g.n),Components(g.n),Components(g.n),Components(g.n),Components(g.n)},sprinkling(seed) {}

    void read(const Odd& red,const Odd& first,const Odd& second,const std::vector<int>& edges,
              const std::vector<int>& red_odd,const std::vector<int>& second_odd,
              int trial,const OldRow& old,std::ostream& out) {
        const double* before = old.data()+2+trial*old_trial_fields;
        const int key = static_cast<int>(before[0]);
        const int second_key = static_cast<int>(old[2+(trial^1)*old_trial_fields]);
        const bool first_hit = key<inf, diagonal = second.first==second.second;
        unsigned odd = 0,physical = 0;
        bool exact_full = false;
        if (first_hit) {
            build_mask(red,first,key/g.n);
            odd = diagonal ? marked[second.first] : cut(second,second.source_edges,all);
            const unsigned expected = (second_key<inf ? 1u<<full : 0u) |
                (second_key<inf && second_key/g.n<=key/g.n ? 1u<<stopped : 0u) |
                (before[3]>0 ? 1u<<stopped_without_points : 0u) |
                (before[4]>0 ? 1u<<stopped_spaced : 0u);
            if ((odd&((1u<<full_spaced)-1))!=expected)
                throw std::logic_error("the stopped-red masks changed a saved odd-graph decision");
            if (!diagonal) {
                physical = cut(second,edges,odd);
                if (odd&(1u<<full)) exact_full = union_cut(second,red_odd,second_odd);
            }
            nested(odd);
            nested(physical);
        }
        const std::array<double,3+2*arms> row = [&] {
            std::array<double,3+2*arms> result{double(first_hit),double(diagonal),double(exact_full)};
            for (int i=0; i<arms; ++i) {
                result[3+2*i] = (odd>>i)&1;
                result[4+2*i] = (physical>>i)&1;
            }
            return result;
        }();
        out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
    }

private:
    const Graph& g;
    int side,area,inf;
    std::vector<std::uint8_t> marked;
    std::vector<int> excluded,red_sites;
    int serial = 0;
    std::array<Components,arms> components;
    Rng sprinkling;
    const double log_closed = std::log1p(-std::pow(std::tanh(beta),2));

    bool union_cut(const Odd& blue,const std::vector<int>& red,const std::vector<int>& second) {
        constexpr unsigned red_set = 1u<<full;
        if ((marked[blue.first]|marked[blue.second])&red_set) return true;
        auto& dsu = components[full];
        dsu.reset();
        const auto install = [&](int e) {
            const auto [a,b] = g.edges[e];
            if (!((marked[a]|marked[b])&red_set)) dsu.join(a,b);
        };
        for (const auto* odd : {&red,&second}) for (int e : *odd) install(e);
        const auto gap = [&] {
            const double skip = std::log1p(-uniform(sprinkling))/log_closed;
            return static_cast<std::size_t>(std::min(skip,static_cast<double>(g.edges.size())));
        };
        for (std::size_t e=gap(); e<g.edges.size(); e+=1+gap()) install(e);
        return dsu.root(blue.first)!=dsu.root(blue.second);
    }

    int distance(int a,int b) const {
        const int x = std::abs(a/area-b/area);
        const int y = std::abs((a/side)%side-(b/side)%side);
        const int z = std::abs(a%side-b%side);
        return std::max({std::min(x,side-x),std::min(y,side-y),std::min(z,side-z)});
    }

    void exclude(int v) {
        const int m = side/16,x = v/area,y = (v/side)%side,z = v%side;
        for (int i=-m; i<=m; ++i) for (int j=-m; j<=m; ++j) for (int k=-m; k<=m; ++k) {
            const int u = ((x+i+side)%side*side+(y+j+side)%side)*side+(z+k+side)%side;
            excluded[u] = serial;
        }
    }

    void build_mask(const Odd& red,const Odd& first,int radius) {
        for (int v : red_sites) marked[v] = 0;
        red_sites.clear();
        ++serial;
        for (std::size_t i=0; i<red.vertices.size(); ++i) {
            Word bits = red.vertices[i];
            while (bits) {
                const int v = 64*i+std::countr_zero(bits);
                bits &= bits-1;
                red_sites.push_back(v);
                marked[v] = 1u<<full;
                if (distance(red.first,v)>radius) continue;
                marked[v] |= 1u<<stopped;
                if (first.contains(v)) exclude(v);
                else marked[v] |= 1u<<stopped_without_points;
            }
        }
        for (int v : red_sites) if (excluded[v]!=serial) {
            marked[v] |= 1u<<full_spaced;
            if (marked[v]&(1u<<stopped)) marked[v] |= 1u<<stopped_spaced;
        }
    }

    unsigned cut(const Odd& blue,const std::vector<int>& edges,unsigned wanted) {
        const unsigned endpoint = wanted&(marked[blue.first]|marked[blue.second]);
        unsigned pending = wanted&~endpoint;
        for (unsigned bits=pending; bits; bits&=bits-1) components[std::countr_zero(bits)].reset();
        for (std::size_t j=0; j<edges.size() && pending; ++j) {
            const auto [a,b] = g.edges[edges[j]];
            for (unsigned bits=pending&~(marked[a]|marked[b]); bits; bits&=bits-1)
                components[std::countr_zero(bits)].join(a,b);
            if ((j&63)==63) pending = still_separate(blue,pending);
        }
        return endpoint|still_separate(blue,pending);
    }

    unsigned still_separate(const Odd& blue,unsigned active) {
        for (unsigned bits=active; bits; bits&=bits-1) {
            const int i = std::countr_zero(bits);
            auto& dsu = components[i];
            if (dsu.root(blue.first)==dsu.root(blue.second)) active &= ~(1u<<i);
        }
        return active;
    }

    static void nested(unsigned x) {
        const auto cut = [&](Arm a) { return (x>>a)&1; };
        if (cut(stopped_spaced)>cut(stopped_without_points) || cut(stopped_without_points)>cut(stopped) ||
            cut(stopped)>cut(full) || cut(stopped_spaced)>cut(full_spaced) || cut(full_spaced)>cut(full))
            throw std::logic_error("a smaller deleted red set produced a stronger cut");
    }
};

void compare(Cut& cut,const std::vector<Draw>& first,const std::vector<Draw>& second,std::istream& in,std::ostream& out) {
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        OldRow old{};
        in.read(reinterpret_cast<char*>(old.data()),old.size()*sizeof(double));
        const std::array<const Draw*,2> owners{&first[i],&second[(i+shift)%kept_draws]};
        const std::array<double,2> weight{owners[0]->wide.weight(),owners[1]->wide.weight()};
        if (old[0]!=weight[0] || old[1]!=weight[1]) throw std::logic_error("wide-slot magnetic weight changed");
        out.write(reinterpret_cast<const char*>(weight.data()),weight.size()*sizeof(double));
        int trial = 0;
        for (int red=0; red<2; ++red) for (const auto* root : owners) for (int blue=0; blue<2; ++blue) {
            const auto& other = *owners[1-blue];
            cut.read(root->wide.colors[red],owners[blue]->wide.colors[1-red],other.wide.colors[1-red],
                     other.fk_edges[1-red],root->all_odd[red],other.all_odd[1-red],trial++,old,out);
        }
    }
}

} // namespace native_bypass_repeat_fk

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_fk;
    try {
        if (argc!=20) throw std::invalid_argument("expected the wide replay arguments, archived layer input and physical-sprinkling seed");
        const int side=std::stoi(argv[1]),burn_a=std::stoi(argv[12]),burn_b=std::stoi(argv[13]),
                  kept=std::stoi(argv[14]),bin=std::stoi(argv[15]);
        if ((side!=16 && side!=32) || burn_a<0 || burn_b<0 || kept!=kept_draws || bin<1 || kept%bin)
            throw std::invalid_argument("invalid fixed FK-bound replay plan");
        const Graph graph(side,true);
        PairTest parity(graph);
        const std::string prefix(argv[17]);
        const auto a = replay(graph,parity,{std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4])},
                              std::stoull(argv[8]),std::stoull(argv[9]),burn_a,bin,prefix+"-a");
        const auto b = replay(graph,parity,{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])},
                              std::stoull(argv[10]),std::stoull(argv[11]),burn_b,bin,prefix+"-b");
        Cut cut(graph,side,std::stoull(argv[19]));
        std::ifstream in(argv[18],std::ios::binary);
        std::ofstream out(argv[16],std::ios::binary);
        in.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        compare(cut,a,b,in,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

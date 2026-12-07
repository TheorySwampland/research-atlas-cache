// Keep the R=16 windows fixed while increasing the periodic host.
#include "native-bypass-repeat-physical-lib.inc"

namespace native_bypass_repeat_host {

using native_bypass_repeat::Odd;
using native_bypass_repeat::PairTest;
using native_bypass_repeat::Seeds;
using native_bypass_repeat::Word;
using native_bypass_repeat::beta;
using native_bypass_repeat::kept_draws;
using native_bypass_repeat::shifts;
using native_bypass_repeat_layer::Bottleneck;
using native_bypass_repeat_physical::CoupledSW;
using native_bypass_repeat_wide::Record;
using native_bypass_repeat_wide::Sampler;
constexpr int R=16, margin=1, trials=8;

struct Snapshot {
    Record value;
    std::array<std::vector<int>,2> all_odd;
    std::array<std::vector<int>,2> order;
};

Graph fixed_window_host(int side) {
    Graph host(side,true);
    const Graph original(R,true);
    const int offset = (side-R)/2;
    for (std::size_t j=0; j<host.windows.size(); ++j) {
        host.windows[j].clear();
        for (const auto& [site,weight] : original.windows[j]) {
            const int x=site/(R*R)+offset,y=(site/R)%R+offset,z=site%R+offset;
            host.windows[j].emplace_back((x*side+y)*side+z,weight);
        }
    }
    return host;
}

std::vector<Snapshot> sample(const Graph& graph,PairTest& test,Bottleneck& paths,Word a,Word b,
                             Word wide_a,Word wide_b,int burn,std::ostream& out) {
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
        for (int k=0; k<2; ++k) draw.order[k] = paths.order(draw.value.colors[k]);
        out.write(reinterpret_cast<const char*>(draw.value.masses.data()),draw.value.masses.size()*sizeof(double));
    }
    return draws;
}

class NativeUnion {
public:
    NativeUnion(const Graph& graph,Word seed) : g(graph),components(g.n),coins(seed) {}

    bool cut(const Odd& removed,const Odd& ends,const std::vector<int>& red,const std::vector<int>& blue) {
        if (ends.first==ends.second) return false;
        if (removed.contains(ends.first) || removed.contains(ends.second)) return true;
        components.reset();
        const auto add = [&](int e) {
            const auto [a,b] = g.edges[e];
            if (!removed.contains(a) && !removed.contains(b)) components.join(a,b);
        };
        for (const auto* keys : {&red,&blue}) for (int e : *keys) add(e);
        const auto gap = [&] {
            const double skip = std::log1p(-uniform(coins))/log_closed;
            return static_cast<std::size_t>(std::min(skip,static_cast<double>(g.edges.size())));
        };
        for (std::size_t e=gap(); e<g.edges.size(); e+=gap()+1) add(e);
        return components.root(ends.first)!=components.root(ends.second);
    }

private:
    const Graph& g;
    Components components;
    Rng coins;
    const double log_closed = std::log1p(-std::pow(std::tanh(beta),2));
};

struct First {
    int shift,draw,trial,key;
    double weight;
};

std::vector<First> first_hits(const Graph& g,int side,Bottleneck& paths,NativeUnion& exact,
                             const std::vector<Snapshot>& first,const std::vector<Snapshot>& second,std::ostream& out) {
    const int infinity = (side/2+1)*g.n;
    std::vector<First> selected;
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        const std::array<const Snapshot*,2> owner{&first[i],&second[(i+shift)%kept_draws]};
        const std::array<double,2> weight{owner[0]->value.weight(),owner[1]->value.weight()};
        out.write(reinterpret_cast<const char*>(weight.data()),weight.size()*sizeof(double));
        std::array<int,trials> keys{};
        for (int j=0; j<trials; ++j) {
            const int c=j/4,r=(j/2)%2,b=j%2;
            keys[j] = static_cast<int>(paths.read(owner[r]->value.colors[c],owner[r]->order[c],
                              owner[b]->value.colors[1-c],shift==0 && i%61==0)[0]);
        }
        for (int j=0; j<trials; ++j) {
            const int c=j/4,r=(j/2)%2,b=j%2;
            const bool first_hit = keys[j]<infinity;
            const auto& next = owner[1-b]->value.colors[1-c];
            const bool upper = first_hit && keys[j^1]<infinity && next.first!=next.second;
            const bool lower = first_hit && exact.cut(owner[r]->value.colors[c],next,owner[r]->all_odd[c],owner[1-b]->all_odd[1-c]);
            if (lower>upper) throw std::logic_error("physical full-root cut did not imply the odd cutoff in the widened host");
            const std::array<double,3> outcome{double(keys[j]),double(lower),double(upper)};
            out.write(reinterpret_cast<const char*>(outcome.data()),outcome.size()*sizeof(double));
            if (first_hit) selected.push_back({shift,i,j,keys[j],weight[0]*weight[1]});
        }
    }
    return selected;
}

void measure(const Graph& graph,int side,const std::vector<Snapshot>& a,const std::vector<Snapshot>& b,
             const std::vector<First>& eligible,Word choice_seed,Word sw_seed,int reports,int warm,int kept,std::ostream& out) {
    if (eligible.empty()) throw std::logic_error("no first-hit reports in the enlarged native host");
    std::vector<double> weights;
    double total = 0;
    for (const auto& f : eligible) { weights.push_back(f.weight); total += f.weight; }
    std::discrete_distribution<std::size_t> choose(weights.begin(),weights.end());
    Rng choices(choice_seed),simulation(sw_seed);
    CoupledSW sw(graph,side,margin);
    for (int j=0; j<reports; ++j) {
        const auto& f = eligible[choose(choices)];
        const std::array<const Snapshot*,2> owner{&a[f.draw],&b[(f.draw+f.shift)%kept_draws]};
        const int color=f.trial/4,red_owner=(f.trial/2)%2,blue_owner=f.trial%2;
        const auto [vertices,edges] = sw.freeze(owner[red_owner]->order[color],owner[blue_owner]->value.colors[1-color],f.key);
        const std::array<double,11> header{double(f.shift),double(f.draw),double(f.trial),double(f.key),
            double(vertices[0]),double(vertices[1]),double(vertices[2]),double(edges[0]),double(edges[1]),double(edges[2]),f.weight/total};
        out.write(reinterpret_cast<const char*>(header.data()),header.size()*sizeof(double));
        for (bool cold : {false,true}) for (const auto& block : sw.run(simulation(),cold,warm,kept))
            out.write(reinterpret_cast<const char*>(block.data()),block.size()*sizeof(double));
    }
}

} // namespace native_bypass_repeat_host

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_host;
    try {
        if (argc!=20) throw std::invalid_argument("expected host, eight existing SW/wide seeds, fresh physical seeds, burn, reports, diagnostics and files");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[10]),reports=std::stoi(argv[11]),warm=std::stoi(argv[12]),kept=std::stoi(argv[13]);
        if ((side!=32 && side!=64) || burn<0 || reports<1 || warm<1 || kept<2 || kept%2)
            throw std::invalid_argument("invalid fixed-window host plan");
        const Graph graph = fixed_window_host(side);
        PairTest test(graph);
        Bottleneck paths(graph,side);
        std::ofstream own(argv[17],std::ios::binary),out(argv[18],std::ios::binary),physical(argv[19],std::ios::binary);
        own.exceptions(std::ios::failbit|std::ios::badbit);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        physical.exceptions(std::ios::failbit|std::ios::badbit);
        const auto a = sample(graph,test,paths,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[6]),std::stoull(argv[7]),burn,own);
        const auto b = sample(graph,test,paths,std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[8]),std::stoull(argv[9]),burn,own);
        NativeUnion exact(graph,std::stoull(argv[14]));
        const auto eligible = first_hits(graph,side,paths,exact,a,b,out);
        measure(graph,side,a,b,eligible,std::stoull(argv[15]),std::stoull(argv[16]),reports,warm,kept,physical);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

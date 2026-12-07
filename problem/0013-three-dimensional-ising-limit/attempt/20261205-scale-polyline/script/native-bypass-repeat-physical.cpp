// Run coupled zero-field SW on the original and three exact edge-deleted hosts.
#include "native-bypass-repeat-layer-lib.inc"

namespace native_bypass_repeat_physical {

using native_bypass_repeat_layer::Bottleneck;
using native_bypass_repeat_layer::Odd;
using native_bypass_repeat_layer::PairTest;
using native_bypass_repeat_layer::Record;
using native_bypass_repeat_layer::Word;
using native_bypass_repeat_layer::kept_draws;
using native_bypass_repeat::beta;

constexpr int models = 4, modified = 3;
using Variances = std::array<double,models>;
using Counts = std::array<int,modified>;
enum Model { native, full, stopped_far, full_far };

class CoupledSW {
public:
    CoupledSW(const Graph& graph,int side,int margin,unsigned active = (1u<<models)-1)
        : g(graph),side(side),area(side*side),margin(margin),active(active),deleted(g.n),near(g.n),colors(g.n),allowed(g.edges.size()),
          clusters{Components(g.n),Components(g.n),Components(g.n),Components(g.n)} {
        for (auto& state : spin) state.resize(g.n);
        for (auto& totals : mass) totals.resize(g.n);
        for (const auto& w : g.windows) marks.insert(marks.end(),w.begin(),w.end());
    }

    std::pair<Counts,Counts> freeze(const std::vector<int>& ordered,const Odd& first,int key) {
        std::fill(deleted.begin(),deleted.end(),0);
        std::fill(near.begin(),near.end(),0);
        const int next_radius = (key/g.n+1)*g.n;
        for (int k : ordered) {
            if (k>=next_radius) break;
            const int v = k%g.n;
            if (first.contains(v)) exclude(v);
        }
        Counts vertices{},edges{};
        for (int k : ordered) {
            const int v = k%g.n;
            deleted[v] = 1u<<full;
            ++vertices[full-1];
            if (near[v]) continue;
            deleted[v] |= 1u<<full_far;
            ++vertices[full_far-1];
            if (k>=next_radius) continue;
            deleted[v] |= 1u<<stopped_far;
            ++vertices[stopped_far-1];
        }
        for (std::size_t j=0; j<g.edges.size(); ++j) {
            const auto [a,b] = g.edges[j];
            const unsigned removed = deleted[a]|deleted[b];
            allowed[j] = active&~removed;
            for (unsigned bits=removed; bits; bits&=bits-1) ++edges[std::countr_zero(bits)-1];
        }
        return {vertices,edges};
    }

    std::array<Variances,2> run(Word seed,bool cold,int warm,int kept) {
        rng.seed(seed);
        random_spins();
        if (cold) std::fill(colors.begin(),colors.end(),1);
        for (auto& state : spin) state = colors;
        for (int i=0; i<warm; ++i) sweep(false);
        std::array<Variances,2> result{};
        for (auto& bin : result) {
            for (int i=0; i<kept/2; ++i) {
                const auto point = sweep(true);
                for (int model=0; model<models; ++model) bin[model] += point[model];
            }
            for (auto& value : bin) value /= kept/2;
        }
        return result;
    }

private:
    const Graph& g;
    int side,area,margin;
    unsigned active;
    Rng rng;
    const Word cutoff = static_cast<Word>(-std::expm1(-2*beta)*0x1p53);
    std::vector<std::uint8_t> deleted,near,colors,allowed;
    std::array<Components,models> clusters;
    std::array<std::vector<std::uint8_t>,models> spin;
    Window marks;
    std::array<std::vector<double>,models> mass;
    std::vector<int> touched;

    void exclude(int v) {
        const int m = margin,x = v/area,y = (v/side)%side,z = v%side;
        for (int i=-m; i<=m; ++i) for (int j=-m; j<=m; ++j) for (int k=-m; k<=m; ++k) {
            const int u = ((x+i+side)%side*side+(y+j+side)%side)*side+(z+k+side)%side;
            near[u] = 1;
        }
    }

    void random_spins() {
        for (std::size_t first=0; first<colors.size(); first+=64) {
            Word bits = rng();
            const auto limit = std::min(colors.size(),first+64);
            for (std::size_t v=first; v<limit; ++v,bits>>=1) colors[v] = bits&1;
        }
    }

    double variance(int model) {
        touched.clear();
        auto& totals = mass[model];
        auto& partition = clusters[model];
        for (const auto& [v,y] : marks) {
            const int r = partition.root(v);
            if (totals[r]==0) touched.push_back(r);
            totals[r] += y;
        }
        double value = 0;
        for (int v : touched) {
            value += totals[v]*totals[v];
            totals[v] = 0;
        }
        return value;
    }

    Variances sweep(bool measure) {
        for (unsigned bits=active; bits; bits&=bits-1) clusters[std::countr_zero(bits)].reset();
        for (std::size_t e=0; e<g.edges.size(); ++e) {
            if ((rng()>>11)>=cutoff) continue;
            const auto [a,b] = g.edges[e];
            for (unsigned bits=allowed[e]; bits; bits&=bits-1) {
                const int m = std::countr_zero(bits);
                if (spin[m][a]==spin[m][b]) clusters[m].join(a,b);
            }
        }
        random_spins();
        Variances out{};
        for (unsigned bits=active; bits; bits&=bits-1) {
            const int m = std::countr_zero(bits);
            if (measure) out[m] = variance(m);
            for (int v=0; v<g.n; ++v) spin[m][v] = colors[clusters[m].root(v)];
        }
        return out;
    }
};

void measure(const Graph& graph,int side,const std::vector<Record>& a,const std::vector<Record>& b,
             std::istream& plan,std::ostream& data) {
    int reports,warm,kept;
    plan >> reports >> warm >> kept;
    if (reports<1 || warm<1 || kept<2 || kept%2) throw std::invalid_argument("bad conditional SW plan");
    Bottleneck paths(graph,side);
    CoupledSW sw(graph,side,side/16);
    for (int replicate=0; replicate<reports; ++replicate) {
        int shift,i,trial,key;
        Word hot,cold;
        plan >> shift >> i >> trial >> key >> hot >> cold;
        if (i<0 || i>=kept_draws || shift<0 || shift>=kept_draws || trial<0 || trial>=8 || hot==cold)
            throw std::invalid_argument("bad selected first-blue report");
        const std::array<const Record*,2> choices{&a[i],&b[(i+shift)%kept_draws]};
        const int color = trial/4;
        const auto& red = choices[(trial/2)%2]->colors[color];
        const auto& first = choices[trial%2]->colors[1-color];
        const auto prefix = paths.order(red);
        if (paths.read(red,prefix,first,true)[0]!=key || key>=(side/2+1)*graph.n)
            throw std::logic_error("weighted selected report did not reproduce its archived first cut");
        const auto [vertices,edges] = sw.freeze(prefix,first,key);
        const std::array<double,10> header{double(shift),double(i),double(trial),double(key),double(vertices[0]),double(vertices[1]),
            double(vertices[2]),double(edges[0]),double(edges[1]),double(edges[2])};
        data.write(reinterpret_cast<const char*>(header.data()),header.size()*sizeof(double));
        for (bool ordered : {false,true}) {
            for (const auto& moments : sw.run(ordered ? cold : hot,ordered,warm,kept))
                data.write(reinterpret_cast<const char*>(moments.data()),moments.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_physical

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_physical;
    using native_bypass_repeat_wide::replay;
    try {
        if (argc!=19) throw std::invalid_argument("expected the wide replay arguments and selected physical-report plan");
        const int side=std::stoi(argv[1]),burn_a=std::stoi(argv[12]),burn_b=std::stoi(argv[13]),
                  kept=std::stoi(argv[14]),bin=std::stoi(argv[15]);
        if ((side!=16 && side!=32) || burn_a<0 || burn_b<0 || kept!=kept_draws || bin<1 || kept%bin)
            throw std::invalid_argument("invalid physical report replay plan");
        const Graph graph(side,true);
        PairTest odd(graph);
        const std::string prefix(argv[17]);
        const auto a = replay(graph,odd,{std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4])},
                              std::stoull(argv[8]),std::stoull(argv[9]),burn_a,bin,prefix+"-a");
        const auto b = replay(graph,odd,{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])},
                              std::stoull(argv[10]),std::stoull(argv[11]),burn_b,bin,prefix+"-b");
        std::ifstream plan(argv[18]);
        std::ofstream data(argv[16],std::ios::binary);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        data.exceptions(std::ios::failbit|std::ios::badbit);
        measure(graph,side,a,b,plan,data);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

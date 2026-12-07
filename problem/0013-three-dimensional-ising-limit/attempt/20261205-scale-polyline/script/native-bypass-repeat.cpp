// Cross each archived odd root with two independent blue source graphs.
#include "native-bypass-replay.inc"

namespace native_bypass_repeat {

constexpr int kept_draws = 512;
constexpr double beta = .221654626;
constexpr std::array shifts{0,113,239,367};
using Word = std::uint64_t;
using Seeds = std::array<Word,3>;
using Cuts = std::array<double,2>;

struct Odd {
    int first = -1, second = -1;
    std::vector<int> source_edges;
    std::vector<Word> vertices;

    bool contains(int v) const { return (vertices[v/64]>>(v%64))&1; }
};

struct Record {
    double W = 0;
    double native_union = 0;
    std::array<Odd,2> colors;
};

class PairTest {
public:
    explicit PairTest(const Graph& graph)
        : g(graph),window(g.n),odd(g.n),remaining{Components(g.n),Components(g.n)} {
        for (const auto& w : g.windows) for (const auto& [v,mass] : w) window[v] = mass>0;
    }

    void fill(Odd& result,const Sources& ends,const std::vector<int>& occupied) {
        result.first = ends.first;
        result.second = ends.second;
        result.vertices.resize((g.n+63)/64);
        odd.reset();
        for (int e : occupied) odd.join(g.edges[e].first,g.edges[e].second);
        const int root = odd.root(ends.first);
        if (root!=odd.root(ends.second) || ends.first==ends.second) throw std::logic_error("invalid archived source pair");
        for (int e : occupied) {
            const auto [u,v] = g.edges[e];
            if (odd.root(u)!=root) continue;
            result.source_edges.push_back(e);
            result.vertices[u/64] |= Word{1}<<(u%64);
            result.vertices[v/64] |= Word{1}<<(v%64);
        }
        if (!result.contains(ends.first) || !result.contains(ends.second))
            throw std::logic_error("archived odd source endpoints not marked");
    }

    Cuts read(const Odd& red,const Odd& blue) {
        std::size_t word = 0;
        while (word<red.vertices.size() && !(red.vertices[word]&blue.vertices[word])) ++word;
        if (word==red.vertices.size()) return {};
        for (auto& dsu : remaining) dsu.reset();
        for (int e : blue.source_edges) {
            const auto [u,v] = g.edges[e];
            const bool a = red.contains(u),b = red.contains(v);
            if (!a && !b) remaining[0].join(u,v);
            if ((!a || window[u]) && (!b || window[v])) remaining[1].join(u,v);
        }
        Cuts result{};
        for (int arm=0; arm<2; ++arm)
            result[arm] = remaining[arm].root(blue.first)!=remaining[arm].root(blue.second);
        if (result[1]>result[0]) throw std::logic_error("trimming the deleted root increased a true odd cut");
        if ((red.contains(blue.first) || red.contains(blue.second)) && !result[0])
            throw std::logic_error("removed source endpoint survived the odd-path check");
        return result;
    }

private:
    const Graph& g;
    std::vector<std::uint8_t> window;
    Components odd;
    std::array<Components,2> remaining;
};

struct Capture {
    PairTest& test;
    Record* row = nullptr;

    static void observe(void* context,const Sources& one,const Sources& two,const FKChain&,const FKChain&,
                        const std::vector<int>& odd1,const std::vector<int>& odd2) {
        auto& prep = *static_cast<Capture*>(context);
        prep.row->W = one.mass*two.mass;
        prep.test.fill(prep.row->colors[0],one,odd1);
        prep.test.fill(prep.row->colors[1],two,odd2);
    }
};

std::vector<Record> replay(const Graph& graph,PairTest& test,Seeds seeds,int burn,int bin,const std::string& prefix) {
    Experiment experiment(graph,beta,seeds[0],seeds[1],seeds[2]);
    Capture prep{test};
    std::vector<Record> rows(kept_draws);
    std::ofstream audit(prefix+".audit"),own(prefix+"-own.bin",std::ios::binary);
    audit.exceptions(std::ios::failbit|std::ios::badbit);
    own.exceptions(std::ios::failbit|std::ios::badbit);
    audit << std::setprecision(17);
    for (int i=0; i<burn; ++i) experiment.burn();
    for (int i=0; i<kept_draws; i+=bin) {
        Sample total{};
        for (int j=0; j<bin; ++j) {
            auto& row = rows[i+j];
            prep.row = &row;
            const auto recorded = experiment.read(nullptr,i+j,0,Capture::observe,&prep);
            if (row.W!=recorded[mass_product]) throw std::logic_error("archive observer changed its source weight");
            row.native_union = recorded[weighted_meet]>0;
            Cuts a{},b{};
            if (row.W>0) {
                a = test.read(row.colors[0],row.colors[1]);
                b = test.read(row.colors[1],row.colors[0]);
            }
            const std::array<double,6> check{row.W,row.native_union,a[0],b[0],a[1],b[1]};
            own.write(reinterpret_cast<const char*>(check.data()),check.size()*sizeof(double));
            for (int k=0; k<columns; ++k) total[k] += recorded[k];
        }
        for (int k=0; k<columns; ++k) audit << total[k]/bin << (k+1==columns ? '\n' : ' ');
    }
    return rows;
}

void compare(PairTest& test,const std::vector<Record>& first,const std::vector<Record>& second,std::ostream& out) {
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        const auto& a = first[i];
        const auto& b = second[(i+shift)%kept_draws];
        const std::array<const Record*,2> owners{&a,&b};
        const std::array<double,2> weights{a.W,b.W};
        // Layout: fixed color, which archive supplies red, which supplies blue,
        // then the two versions of the deletion mask.
        std::array<Cuts,8> score{};
        int k = 0;
        if (a.W>0 && b.W>0) {
            for (int red=0; red<2; ++red)
                for (const auto* source : owners) for (const auto* candidate : owners)
                    score[k++] = test.read(source->colors[red],candidate->colors[1-red]);
        }
        out.write(reinterpret_cast<const char*>(weights.data()),weights.size()*sizeof(double));
        for (const auto& hit : score) out.write(reinterpret_cast<const char*>(hit.data()),hit.size()*sizeof(double));
    }
}

} // namespace native_bypass_repeat

int main(int argc,char** argv) {
    using namespace native_bypass_repeat;
    try {
        if (argc!=14) throw std::invalid_argument("expected side, two seed triplets, two burns, kept, bin, data, audit prefix");
        const int side=std::stoi(argv[1]),burn_a=std::stoi(argv[8]),burn_b=std::stoi(argv[9]),
                  kept=std::stoi(argv[10]),bin=std::stoi(argv[11]);
        if ((side!=16 && side!=32) || burn_a<0 || burn_b<0 || kept!=kept_draws || bin<1 || kept%bin)
            throw std::invalid_argument("invalid fixed repeat plan");
        const Graph graph(side,true);
        PairTest test(graph);
        const std::string prefix(argv[13]);
        const auto a = replay(graph,test,{std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4])},burn_a,bin,prefix+"-a");
        const auto b = replay(graph,test,{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])},burn_b,bin,prefix+"-b");
        std::ofstream out(argv[12],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        compare(test,a,b,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Source-fixed neutral-component updates on the saved periodic current pairs.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main current_geometry_original_cli
#include "height-neutral-port-replay.inc"
#undef main
#pragma GCC diagnostic pop

namespace neutral_port {

constexpr double beta = 0.221654626;
constexpr int prefix_fields = 10, snapshots = 3, fields = 8;
using Word = std::uint64_t;
using Row = std::array<double,prefix_fields+snapshots+2*3*fields>;

struct PortCounts {
    int left = 0, right = 0;
};

struct NeutralGraph {
    explicit NeutralGraph(int n) : components(n), ports(n) {}
    Components components;
    std::vector<PortCounts> ports;

    void reset() {
        components.reset();
        std::fill(ports.begin(),ports.end(),PortCounts{});
    }

    bool bind(int u,int v) {
        u = components.root(u);
        v = components.root(v);
        if (u == v) return false;
        const PortCounts joined{ports[u].left+ports[v].left,ports[u].right+ports[v].right};
        ports[u] = ports[v] = {};
        components.join(u,v);
        ports[components.root(u)] = joined;
        return true;
    }
};

class PortLaw {
public:
    const double p = std::pow(std::tanh(beta),2), log_closed = std::log1p(-p);

    double log_has(int count) const {
        return count ? std::log(-std::expm1(count*log_closed)) : -INFINITY;
    }

    double log_failure(PortCounts counts) const {
        if (!counts.left || !counts.right) return 0;
        return log_add(counts.left*log_closed, counts.right*log_closed+log_has(counts.left));
    }

    static bool positive(PortCounts a,PortCounts b) {
        return (a.left && b.right) || (a.right && b.left);
    }

    double matching_priority(PortCounts a,PortCounts b,int multiplicity) const {
        const double first = log_has(a.left)+(a.right+b.left)*log_closed+log_has(b.right);
        const double second = log_has(a.right)+(a.left+b.right)*log_closed+log_has(b.left);
        return log_has(multiplicity)+log_add(first,second)-log_failure(a)-log_failure(b);
    }

    std::array<double,snapshots> read(const NeutralGraph& graph,int direct) const {
        double log_none = direct*log_closed;
        int dual_port = 0;
        for (const auto& counts : graph.ports) {
            if (!counts.left || !counts.right) continue;
            log_none += log_failure(counts);
            ++dual_port;
        }
        return {-std::expm1(log_none),double(direct>0 || dual_port>0),double(dual_port)};
    }

private:
    static double log_add(double x,double y) {
        if (x < y) std::swap(x,y);
        return x == -INFINITY ? x : x+std::log1p(std::exp(y-x));
    }
};

struct RunStage {
    std::vector<int> eligible;
    std::vector<int> neutral;
};

struct Candidate {
    Word pair;
    int parent,edge;
};

struct Bundle {
    int a,b,begin,end;
    double log_ratio;
};

class Probe {
public:
    Probe(const Graph& graph,int side,Word fine,Word new_coins,Word old_width16)
        : g(graph), side(side), area(side*side), fine_rng(fine), neutral_rng(new_coins),
          legacy16_rng(old_width16), first(g.n), second(g.n), start(g.n), odd(g.edges.size()),
          coin(g.edges.size()), projection(area), used(g.n) {
        for (int e = 0; e < int(g.edges.size()); ++e) {
            const auto [a,b] = g.edges[e];
            for (int j = 0; j < 2; ++j) {
                if (e%3 && box(a,4<<j) == box(b,4<<j)) {
                    fine_edges[j].push_back(e);
                    break;
                }
            }
            int level = 0;
            while (box(a,8<<level) != box(b,8<<level)) ++level;
            if (e%3 && level == 0) continue;
            stages[level].eligible.push_back(e);
            if (side == 32 && level == 1 && e%3) old16_edges.push_back(e);
            else new_edges.push_back(e);
        }
    }

    static void observe(void* context,const Sources& one,const Sources& two,
                        const std::vector<int>& odd1,const std::vector<int>& odd2) {
        static_cast<Probe*>(context)->measure(one,two,odd1,odd2);
    }

    Row row{};

private:
    const Graph& g;
    int side,area;
    PortLaw law;
    Rng fine_rng,neutral_rng,legacy16_rng;
    Components first,second;
    NeutralGraph start;
    std::array<std::vector<int>,2> fine_edges;
    std::array<RunStage,3> stages;
    std::vector<int> old16_edges,new_edges;
    std::vector<std::uint8_t> odd,coin,projection,used;
    std::vector<Candidate> candidates;
    std::vector<Bundle> bundles;

    int box(int v,int width) const {
        const int tiles = side/width;
        return (v/area/width*tiles+(v/side)%side/width)*tiles+v%side/width;
    }

    template<class Open> void even_spray(const std::vector<int>& edges,Rng& rng,Open open) {
        const auto gap = [&]() {
            const double n = std::log1p(-uniform(rng))/law.log_closed;
            return static_cast<std::size_t>(std::min(n,static_cast<double>(edges.size())));
        };
        for (std::size_t i = gap(); i < edges.size(); i += 1+gap()) open(edges[i]);
    }

    void install(const std::vector<int>& occupied,Components& color) {
        for (int e : occupied) {
            const auto [a,b] = g.edges[e];
            color.join(a,b);
            start.components.join(a,b);
            odd[e] = 1;
        }
    }

    void read(const NeutralGraph& graph,int direct,double* slot) const {
        const auto values = law.read(graph,direct);
        std::copy(values.begin(),values.end(),slot);
    }

    void sample_all(NeutralGraph& graph,const std::vector<int>& edges,double* slot) const {
        slot[3] = edges.size();
        for (int e : edges) {
            if (!coin[e]) continue;
            ++slot[4];
            slot[5] += graph.bind(g.edges[e].first,g.edges[e].second);
        }
    }

    void sample_matching(NeutralGraph& graph,const std::vector<int>& edges,int width,double* slot) {
        candidates.clear();
        for (int e : edges) {
            int a = graph.components.root(g.edges[e].first), b = graph.components.root(g.edges[e].second);
            if (a == b || !law.positive(graph.ports[a],graph.ports[b])) continue;
            if (a > b) std::swap(a,b);
            candidates.push_back({(Word(a)<<32)|Word(b),box(g.edges[e].first,width),e});
        }
        std::sort(candidates.begin(),candidates.end(),[](const auto& a,const auto& b) {
            if (a.parent != b.parent) return a.parent < b.parent;
            return a.pair == b.pair ? a.edge < b.edge : a.pair < b.pair;
        });
        bundles.clear();
        for (int begin = 0; begin < int(candidates.size());) {
            const Word key = candidates[begin].pair;
            int end = begin+1;
            while (end < int(candidates.size()) && candidates[end].pair == key &&
                   candidates[end].parent == candidates[begin].parent) ++end;
            const int a = key>>32, b = key&0xffffffff;
            const double score = law.matching_priority(graph.ports[a],graph.ports[b],end-begin);
            if (!std::isfinite(score)) throw std::logic_error("positive bundle has no finite matching priority");
            bundles.push_back({a,b,begin,end,score});
            begin = end;
        }
        std::sort(bundles.begin(),bundles.end(),[&](const auto& a,const auto& b) {
            if (a.log_ratio != b.log_ratio) return a.log_ratio > b.log_ratio;
            return candidates[a.begin].edge < candidates[b.begin].edge;
        });
        std::fill(used.begin(),used.end(),0);
        slot[6] = bundles.size();
        // A selected bundle uses frozen endpoint labels. Its open keys are
        // examined only after the matching choices are posted.
        std::vector<const Bundle*> matched;
        for (const auto& bundle : bundles) {
            if (used[bundle.a] || used[bundle.b]) continue;
            used[bundle.a] = used[bundle.b] = 1;
            matched.push_back(&bundle);
        }
        slot[7] = matched.size();
        for (const auto* bundle : matched) {
            slot[3] += bundle->end-bundle->begin;
            for (int i = bundle->begin; i < bundle->end; ++i) {
                const int e = candidates[i].edge;
                if (!coin[e]) continue;
                ++slot[4];
                slot[5] += graph.bind(g.edges[e].first,g.edges[e].second);
            }
        }
    }

    void measure(const Sources& one,const Sources& two,const std::vector<int>& odd1,const std::vector<int>& odd2) {
        row[0] = one.mass*two.mass;
        first.reset();
        second.reset();
        start.reset();
        std::fill(odd.begin(),odd.end(),0);
        install(odd1,first);
        install(odd2,second);
        const int a = one.first,b = two.first;
        const int u = first.root(a),v = second.root(b);
        std::fill(projection.begin(),projection.end(),0);
        for (int k = 0; k < g.n; ++k) {
            auto& mark = projection[k%area];
            mark |= int(first.root(k)==u)+2*int(second.root(k)==v);
            if (mark == 3) {
                row[1] = 1;
                break;
            }
        }
        row[2] = start.components.root(a)==start.components.root(b);
        for (int stage = 0; stage < 2; ++stage) {
            even_spray(fine_edges[stage],fine_rng,[&](int e) {
                start.components.join(g.edges[e].first,g.edges[e].second);
                ++row[5+stage];
            });
            row[3+stage] = start.components.root(a)==start.components.root(b);
        }
        std::fill(coin.begin(),coin.end(),0);
        for (int e : old16_edges) coin[e] = uniform(legacy16_rng) < law.p;
        even_spray(new_edges,neutral_rng,[&](int e) { coin[e] = 1; });
        const auto at = [&](int arm,int level) {
            return row.data()+prefix_fields+snapshots+(arm*3+level)*fields;
        };
        if (row[4]) {
            row[prefix_fields] = row[prefix_fields+1] = 1;
            for (int level = 0; (8<<level) <= side; ++level)
                for (int arm = 0; arm < 2; ++arm)
                    at(arm,level)[0] = at(arm,level)[1] = 1;
            return;
        }
        const int S = start.components.root(a), T = start.components.root(b);
        int direct = 0;
        for (int level = 0; (8<<level) <= side; ++level) {
            auto& stage = stages[level];
            stage.neutral.clear();
            for (int e : stage.eligible) {
                if (odd[e]) continue;
                int a = start.components.root(g.edges[e].first), b = start.components.root(g.edges[e].second);
                if (a == b) continue;
                if (a != S && a != T) std::swap(a,b);
                if (a == S) {
                    if (b == T) ++direct;
                    else {
                        ++start.ports[b].left;
                        ++row[8];
                    }
                } else if (a == T) {
                    if (b == S) ++direct;
                    else {
                        ++start.ports[b].right;
                        ++row[9];
                    }
                } else {
                    stage.neutral.push_back(e);
                }
            }
        }
        row[7] = direct;
        read(start,direct,row.data()+prefix_fields);
        auto full = start;
        for (int level = 0; (8<<level) <= side; ++level) {
            const auto& neutral = stages[level].neutral;
            const double previous_full = level ? at(0,level-1)[0] : row[prefix_fields];
            const double previous_guided = level ? at(1,level-1)[0] : row[prefix_fields];
            sample_all(full,neutral,at(0,level));
            read(full,direct,at(0,level));
            if (level == 0) {
                start = full;
                std::copy_n(at(0,level),fields,at(1,level));
            } else {
                sample_matching(start,neutral,8<<level,at(1,level));
                read(start,direct,at(1,level));
            }
            if (at(0,level)[0]+1e-14 < previous_full || at(1,level)[0]+1e-14 < previous_guided ||
                at(0,level)[0]+1e-14 < at(1,level)[0] || at(0,level)[1] < at(1,level)[1])
                throw std::logic_error("full and guided physical neutral contractions lost their coupling");
        }
    }
};

void fixture() {
    PortLaw law;
    NeutralGraph graph(4);
    graph.reset();
    graph.ports[0] = {1,0};
    graph.ports[1] = {0,1};
    graph.ports[2] = {1,1};
    const double q = 1-std::pow(1-law.p,2);
    if (std::abs(std::exp(law.matching_priority(graph.ports[0],graph.ports[1],2))-q*law.p*law.p)>1e-14)
        throw std::logic_error("matching priority fails the two-port fixture");
    const auto before = law.read(graph,1);
    if (!graph.bind(0,1)) throw std::logic_error("fixture failed to merge distinct neutral components");
    const auto after = law.read(graph,1);
    const double expected = 1-(1-law.p)*std::pow(1-law.p*law.p,2);
    if (before[2]!=1 || after[2]!=2 || std::abs(after[0]-expected)>1e-14)
        throw std::logic_error("port aggregation failed an exact connection fixture");
}

} // namespace neutral_port

int main(int argc,char** argv) {
    using namespace neutral_port;
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            fixture();
            return 0;
        }
        if (argc != 13)
            throw std::invalid_argument("expected side, three archived seeds, burn, kept, archived bin, three bond seeds, raw, audit");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), kept = std::stoi(argv[6]), bin = std::stoi(argv[7]);
        if ((side != 16 && side != 32) || burn < 0 || bin <= 0 || kept < bin || kept%bin)
            throw std::invalid_argument("invalid replay sizes");
        const Graph graph(side,true);
        Experiment experiment(graph,beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        Probe probe(graph,side,std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        std::ofstream output(argv[11],std::ios::binary), audit(argv[12]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                probe.row = {};
                const auto old = experiment.read(nullptr,k+i,0,Probe::observe,&probe);
                if (probe.row[0] != old[mass_product]) throw std::logic_error("observer changed the original source weight");
                output.write(reinterpret_cast<const char*>(probe.row.data()),probe.row.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += old[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

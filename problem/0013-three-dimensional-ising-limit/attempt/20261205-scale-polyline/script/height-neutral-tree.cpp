// Final-reported Kruskal trees with the clock law of the native neutral graph.
#include "height-neutral-tree-input.inc"

namespace neutral_tree {

using neutral_port::NeutralGraph;
using neutral_port::PortCounts;
using neutral_port::PortLaw;
using neutral_port::RunStage;
using Word = std::uint64_t;
constexpr int before_fields = neutral_port::prefix_fields+neutral_port::snapshots;
constexpr int score_fields = 10, levels = 3, stage_fields = 3;
using Score = std::array<double,score_fields+levels*stage_fields>;

struct EdgeClock {
    int a,b,physical;
    double u;
};

class ForestReport {
public:
    explicit ForestReport(int n)
        : n(n), components(n), head(n), parent(n), depth(n), parent_edge(n), tree_root(n), paint(n) {}

    void reset() {
        edges.clear();
        carried.clear();
        rejected.clear();
    }

    int include(EdgeClock edge) {
        const int id = static_cast<int>(edges.size());
        edges.push_back(edge);
        return id;
    }

    void kruskal(std::vector<int>& incoming) {
        const auto earliest = [&](int a,int b) {
            if (edges[a].u != edges[b].u) return edges[a].u < edges[b].u;
            return edges[a].physical < edges[b].physical;
        };
        std::sort(incoming.begin(),incoming.end(),earliest);
        work.clear();
        std::merge(carried.begin(),carried.end(),incoming.begin(),incoming.end(),std::back_inserter(work),earliest);
        carried.clear();
        components.reset();
        for (int id : work) {
            const auto& e = edges[id];
            (components.join(e.a,e.b) ? carried : rejected).push_back(id);
        }
    }

    void finalize() {
        if (carried.size()+rejected.size() != edges.size()) throw std::logic_error("tree report lost a physical key");
        std::fill(head.begin(),head.end(),-1);
        arcs.clear();
        for (int id : carried) {
            const auto& e = edges[id];
            add_arc(e.a,e.b,id);
            add_arc(e.b,e.a,id);
        }
        std::fill(parent.begin(),parent.end(),-1);
        order.clear();
        for (int root = 0; root < n; ++root) {
            if (parent[root] >= 0) continue;
            parent[root] = root;
            depth[root] = 0;
            parent_edge[root] = -1;
            tree_root[root] = root;
            order.push_back(root);
            for (std::size_t k = order.size()-1; k < order.size(); ++k) {
                const int from = order[k];
                for (int j = head[from]; j >= 0; j = arcs[j].next) {
                    const auto& arc = arcs[j];
                    if (parent[arc.to] >= 0) continue;
                    parent[arc.to] = from;
                    depth[arc.to] = depth[from]+1;
                    parent_edge[arc.to] = arc.edge;
                    tree_root[arc.to] = root;
                    order.push_back(arc.to);
                }
            }
        }
        caps.assign(edges.size(),1);
        for (int v = 0; v < n; ++v) paint[v] = v;
        std::sort(rejected.begin(),rejected.end(),[&](int a,int b) { return edges[a].u < edges[b].u; });
        for (int id : rejected) {
            const auto& e = edges[id];
            int a = find_paint(e.a), b = find_paint(e.b);
            if (tree_root[a] != tree_root[b]) throw std::logic_error("a rejected key has no final tree path");
            while (a != b) {
                if (depth[a] < depth[b]) std::swap(a,b);
                const int f = parent_edge[a];
                if (f < 0 || edges[f].u > e.u)
                    throw std::logic_error("off-tree bound violates its Kruskal path");
                caps[f] = e.u;
                paint[a] = find_paint(parent[a]);
                a = paint[a];
            }
        }
    }

    std::vector<EdgeClock> edges;
    std::vector<int> carried,rejected;
    std::vector<int> parent,depth,parent_edge,tree_root,order;
    std::vector<double> caps;

private:
    struct Arc { int to,edge,next; };
    int n;
    Components components;
    std::vector<int> head,paint,work;
    std::vector<Arc> arcs;

    void add_arc(int a,int b,int edge) {
        int j = static_cast<int>(arcs.size());
        arcs.push_back({b,edge,head[a]});
        head[a] = j;
    }

    int find_paint(int x) {
        while (paint[x] != x) {
            paint[x] = paint[paint[x]];
            x = paint[x];
        }
        return x;
    }
};

class TreeMessages {
public:
    explicit TreeMessages(int n) : messages(n), loads(n), all_open(n), actual(n) {}

    // Return hard, real-port/full-neutral, corrected, plain and actual-clock scores.
    std::array<double,6> read(const ForestReport& forest,const std::vector<PortCounts>& ports,int direct) {
        all_open.reset();
        actual.reset();
        all_open.ports = actual.ports = ports;
        for (int id : forest.carried) {
            const auto& edge = forest.edges[id];
            all_open.bind(edge.a,edge.b);
            if (edge.u < law.p) actual.bind(edge.a,edge.b);
        }
        const auto mid = law.read(all_open,direct);
        const auto real = law.read(actual,direct);
        if (!mid[1]) return {};

        for (int v = 0; v < int(ports.size()); ++v) {
            const auto [m,n] = ports[v];
            const double no_a = std::exp(m*law.log_closed), no_b = std::exp(n*law.log_closed);
            const double a = -std::expm1(m*law.log_closed), b = -std::expm1(n*law.log_closed);
            messages[v][0] = messages[v][1] = {no_a*no_b,a*no_b,no_a*b};
            loads[v] = {a,b,a*b};
        }
        std::array<double,2> log_none{direct*law.log_closed,direct*law.log_closed};
        double load_sum = -std::expm1(direct*law.log_closed);
        for (auto it = forest.order.rbegin(); it != forest.order.rend(); ++it) {
            const int v = *it, f = forest.parent_edge[v];
            load_sum += loads[v].mass();
            if (f < 0) {
                for (int arm = 0; arm < 2; ++arm) {
                    const auto [zero,left,right] = messages[v][arm];
                    log_none[arm] += std::log(std::min(1.,zero+left+right));
                }
                continue;
            }
            const double cap = forest.caps[f];
            const double corrected = cap <= law.p ? 1. : law.p/cap;
            const auto [zero,left,right] = messages[v][0];
            const double good = zero+left+right;
            if (!(good>0)) throw std::logic_error("a subtree lost its positive no-hit mass");
            loads[forest.parent[v]].add(corrected*left/good,corrected*right/good);
            merge(messages[forest.parent[v]][0],messages[v][0],corrected);
            merge(messages[forest.parent[v]][1],messages[v][1],law.p);
        }
        const double B = -std::expm1(log_none[0]), Z = std::min(1.,load_sum);
        if (B+1e-12<(1-std::exp(-1.))*Z || B>9*Z+1e-12)
            throw std::logic_error("the local mixed-message sum missed its two-sided bound");
        return {mid[1],mid[0],B,-std::expm1(log_none[1]),real[0],Z};
    }

private:
    using Message = std::array<double,3>;
    struct Loads {
        double S,T,cross;
        void add(double s,double t) {
            cross += S*t+T*s;
            S += s;
            T += t;
        }
        double mass() const { return cross/((1+S)*(1+T)); }
    };
    PortLaw law;
    std::vector<std::array<Message,2>> messages;
    std::vector<Loads> loads;
    NeutralGraph all_open,actual;

    static void merge(Message& parent,const Message& child,double r) {
        const auto [x0,xS,xT] = parent;
        const auto [y0,yS,yT] = child;
        const double closed = (1-r)*(y0+yS+yT);
        parent = {x0*closed+r*x0*y0,
                  xS*closed+r*(xS*(y0+yS)+x0*yS),
                  xT*closed+r*(xT*(y0+yT)+x0*yT)};
    }
};

class TreeProbe {
public:
    TreeProbe(const Graph& g,int side,Word seed)
        : g(g),side(side),rng(seed),forest(g.n),messages(g.n) {}

    static void observe(void* context,NeutralGraph& graph,const std::array<RunStage,3>& stages,
                        const std::vector<std::uint8_t>& coin,int direct) {
        static_cast<TreeProbe*>(context)->measure(graph,stages,coin,direct);
    }

    Score score{};

private:
    const Graph& g;
    int side;
    Rng rng;
    PortLaw law;
    ForestReport forest;
    TreeMessages messages;
    std::vector<int> incoming;

    void measure(NeutralGraph& graph,const std::array<RunStage,3>& stages,const std::vector<std::uint8_t>& coin,int direct) {
        forest.reset();
        for (int level = 0; (8<<level) <= side; ++level) {
            incoming.clear();
            for (int e : stages[level].neutral) {
                const auto [a,b] = g.edges[e];
                const int left = graph.components.root(a), right = graph.components.root(b);
                if (left == right) throw std::logic_error("a reported remaining component edge is a loop");
                const double raw = uniform(rng);
                const double u = coin[e] ? law.p*raw : law.p+(1-law.p)*raw;
                if ((u<law.p) != bool(coin[e])) throw std::logic_error("clock does not preserve its prior native bit");
                incoming.push_back(forest.include({left,right,e,u}));
            }
            forest.kruskal(incoming);
            score[score_fields+level*stage_fields] = incoming.size();
            score[score_fields+level*stage_fields+1] = forest.carried.size();
            score[score_fields+level*stage_fields+2] = forest.rejected.size();
        }
        forest.finalize();
        const auto values = messages.read(forest,graph.ports,direct);
        std::copy_n(values.begin(),5,score.begin());
        score[9] = values[5];
        score[5] = forest.edges.size();
        score[6] = forest.carried.size();
        for (int f : forest.carried) {
            score[7] += forest.caps[f] < 1;
            score[8] += forest.caps[f] <= law.p;
        }
        if (score[1]+1e-13 < std::max(score[2],score[4]) || score[2]+1e-13 < score[3])
            throw std::logic_error("soft forest scores violated their pointwise envelope");
    }
};

void fixture() {
    PortLaw law;
    const double p = law.p;
    ForestReport forest(4);
    TreeMessages messages(4);
    const auto check = [&](std::vector<EdgeClock> edges,int left,int right,int direct,
                           const std::vector<double>& expected_caps,double corrected,double plain,double real) {
        forest.reset();
        std::vector<int> later,first;
        for (std::size_t i = 0; i < edges.size(); ++i)
            (i%2 ? first : later).push_back(forest.include(edges[i]));
        forest.kruskal(first);
        forest.kruskal(later);
        forest.finalize();
        for (std::size_t i = 0; i < expected_caps.size(); ++i)
            if (std::abs(expected_caps[i]-forest.caps[i])>1e-14)
                throw std::logic_error("tree cap fixture failed");
        std::vector<PortCounts> ports(4);
        ports[left].left = ports[right].right = 1;
        const auto answer = messages.read(forest,ports,direct);
        if (!answer[0] || std::abs(answer[2]-corrected)>1e-14 ||
            std::abs(answer[3]-plain)>1e-14 || std::abs(answer[4]-real)>1e-14)
            throw std::logic_error("soft forest probability fixture failed");
    };
    check({{0,1,0,.1},{1,2,1,.2},{0,2,2,.6}},0,2,0,{.6,.6,1},p*p*(p/.6)*(p/.6),p*p*p*p,0);
    check({{0,1,0,.025},{0,1,1,.20}},0,1,0,{.2,1},p*p*(p/.2),p*p*p,p*p);
    const double native_path = p+(1-p)*p*p*p*p;
    check({{0,1,0,.01},{1,2,1,.02}},0,2,1,{1,1},native_path,native_path,p+(1-p)*p*p);
    check({{0,1,0,.01},{1,2,1,.02},{2,3,2,.03},{0,2,3,.2},{1,3,4,.4}},0,3,0,
          {.2,.2,.4,1,1},p*p*(p/.2)*(p/.2)*(p/.4),p*p*p*p*p,p*p);
}

} // namespace neutral_tree

int main(int argc,char** argv) {
    using namespace neutral_tree;
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            fixture();
            return 0;
        }
        if (argc != 14)
            throw std::invalid_argument("expected side, three archived seeds, burn, kept, bin, four bond seeds, raw, audit");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), kept = std::stoi(argv[6]), bin = std::stoi(argv[7]);
        if ((side != 16 && side != 32) || burn < 0 || bin <= 0 || kept < bin || kept%bin)
            throw std::invalid_argument("invalid tree replay sizes");
        const Graph graph(side,true);
        Experiment experiment(graph,neutral_port::beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        neutral_port::Probe old(graph,side,std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        TreeProbe trees(graph,side,std::stoull(argv[11]));
        old.set_arrival_observer(TreeProbe::observe,&trees);
        std::ofstream output(argv[12],std::ios::binary), audit(argv[13]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                old.row = {};
                trees.score = {};
                const auto row = experiment.read(nullptr,k+i,0,neutral_port::Probe::observe,&old);
                if (old.row[4]) {
                    std::fill_n(trees.score.begin(),5,1);
                    trees.score[9] = 1;
                }
                output.write(reinterpret_cast<const char*>(old.row.data()),before_fields*sizeof(double));
                output.write(reinterpret_cast<const char*>(trees.score.data()),trees.score.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += row[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

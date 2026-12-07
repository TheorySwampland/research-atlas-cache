// Count parity-relevant bridges after deleting the other current's odd root.
#include "native-bypass-replay.inc"

namespace native_bypass {

constexpr double beta = .221654626;
enum { W, odd_root_meet, odd_roots_meet_outside_windows, odd_roots_meet_at_sampled_end,
       odd_roots_meet_only_at_sampled_ends, odd_roots_have_contact_in_windows, odd_union, full_union, fields };
enum { endpoint_deleted, deletion_disconnects, bridges, rank, certificate, actual, report_fields };
using Report = std::array<double,report_fields>;
using Bits = std::vector<std::uint8_t>;

class Bypass {
public:
    Bypass(int n,const std::vector<Edge>& edges)
        : g(edges),head(n),seen(n),low(n),incoming(n),next(n),marked(edges.size()),components(n) {}

    void load(const std::vector<int>& tree,const std::vector<int>& extras) {
        std::fill(head.begin(),head.end(),-1);
        graph.clear();
        for (const auto* list : {&tree,&extras}) for (int e : *list) {
            const auto [a,b] = g[e];
            add(a,b,e);
            add(b,a,e);
        }
    }

    Report read(int start,int target,const Bits& removed,const Bits& odd) {
        Report report{};
        const bool endpoint = removed[start] || removed[target];
        report[endpoint_deleted] = endpoint;
        if (endpoint || !find_bridges(start,target,removed)) {
            report[deletion_disconnects] = report[certificate] = report[actual] = 1;
            report[rank] = -1;
            return report;
        }
        report[bridges] = necessary.size();
        if (necessary.empty()) return report;
        components.reset();
        for (int e : necessary) marked[e] = 1;
        for (std::size_t i = 0; i < graph.size(); i += 2) {
            const int e = graph[i].edge;
            if (marked[e]) continue;
            components.join(g[e].first,g[e].second);
        }
        int deficit = 0;
        for (int e : necessary) {
            marked[e] = 0;
            deficit += components.join(g[e].first,g[e].second);
            report[actual] = report[actual] || !odd[e];
        }
        const int r = static_cast<int>(necessary.size())-deficit;
        report[rank] = r;
        report[certificate] = 1-std::ldexp(1.0,-r);
        if (!r && report[actual]) throw std::logic_error("rank-zero bridge set has an even edge");
        return report;
    }

private:
    struct Arc {int to,edge,link;};
    const std::vector<Edge>& g;
    std::vector<int> head,seen,low,incoming,next,stack,necessary;
    Bits marked;
    Components components;
    std::vector<Arc> graph;

    void add(int a,int b,int edge) {
        const int id = static_cast<int>(graph.size());
        graph.push_back({b,edge,head[a]});
        head[a] = id;
    }

    bool find_bridges(int start,int target,const Bits& removed) {
        std::fill(seen.begin(),seen.end(),0);
        stack.clear();
        necessary.clear();
        incoming[start] = -1;
        next[start] = head[start];
        int serial = 1;
        low[start] = seen[start] = serial;
        stack.push_back(start);
        while (!stack.empty()) {
            const int v = stack.back();
            const int arc = next[v],parent = incoming[v];
            if (arc<0) {
                stack.pop_back();
                if (parent>=0) {
                    const int prev = graph[parent^1].to;
                    low[prev] = std::min(low[prev],low[v]);
                }
                continue;
            }
            const auto [to,edge,link] = graph[arc];
            next[v] = link;
            if (removed[to] || (parent>=0 && arc==(parent^1))) continue;
            if (seen[to]) low[v] = std::min(low[v],seen[to]);
            else {
                low[to] = seen[to] = ++serial;
                incoming[to] = arc;
                next[to] = head[to];
                stack.push_back(to);
            }
        }
        if (!seen[target]) return false;
        for (int v = target; v != start;) {
            const int parent = incoming[v];
            const int prev = graph[parent^1].to;
            if (low[v]>seen[prev]) necessary.push_back(graph[parent].edge);
            v = prev;
        }
        return true;
    }
};

class Probe {
public:
    explicit Probe(const Graph& graph)
        : g(graph),analyze(g.n,g.edges),window_support(g.n),trimmed(g.n),
          roots{Components(g.n),Components(g.n)}, root_marks{Bits(g.n),Bits(g.n)},
          odd_marks{Bits(g.edges.size()),Bits(g.edges.size())} {
        for (const auto& w : g.windows) for (const auto& [v,weight] : w) window_support[v] = weight>0;
    }

    static void read(void* ctx,const Sources& one,const Sources& two,const FKChain& f1,const FKChain& f2,
                     const std::vector<int>& odd1,const std::vector<int>& odd2) {
        static_cast<Probe*>(ctx)->measure(one,two,f1,f2,odd1,odd2);
    }

    std::array<double,fields> row{};
    std::array<Report,4> reports{};

private:
    const Graph& g;
    Bypass analyze;
    Bits window_support,trimmed;
    std::array<Components,2> roots;
    std::array<Bits,2> root_marks,odd_marks;

    void mark(int k,const Sources& ends,const std::vector<int>& odd) {
        auto& root = roots[k];
        root.reset();
        std::fill(odd_marks[k].begin(),odd_marks[k].end(),0);
        for (int e : odd) {
            root.join(g.edges[e].first,g.edges[e].second);
            odd_marks[k][e] = 1;
        }
        const int main = root.root(ends.first);
        if (root.root(ends.second)!=main) throw std::logic_error("odd source component missed its other endpoint");
        for (int v = 0; v < g.n; ++v) root_marks[k][v] = root.root(v)==main;
    }

    void measure(const Sources& one,const Sources& two,const FKChain& f1,const FKChain& f2,
                 const std::vector<int>& odd1,const std::vector<int>& odd2) {
        row[W] = one.mass*two.mass;
        mark(0,one,odd1);
        mark(1,two,odd2);
        bool nonsampled = false;
        for (int v = 0; v < g.n; ++v) {
            if (!root_marks[0][v] || !root_marks[1][v]) continue;
            row[odd_root_meet] = 1;
            const bool endpoint = v==one.first || v==one.second || v==two.first || v==two.second;
            row[odd_roots_meet_at_sampled_end] = row[odd_roots_meet_at_sampled_end] || endpoint;
            row[odd_roots_have_contact_in_windows] = row[odd_roots_have_contact_in_windows] || window_support[v];
            row[odd_roots_meet_outside_windows] = row[odd_roots_meet_outside_windows] || !window_support[v];
            nonsampled |= !endpoint;
        }
        row[odd_roots_meet_only_at_sampled_ends] = row[odd_root_meet] && !nonsampled;
        const std::array<const Sources*,2> source{&one,&two};
        const std::array<const FKChain*,2> fk{&f1,&f2};
        for (int k = 0; k < 2; ++k) {
            const int other = 1-k;
            const auto [mass,c,d] = *source[other];
            analyze.load(fk[other]->tree,fk[other]->non_tree);
            reports[k] = analyze.read(c,d,root_marks[k],odd_marks[other]);
            for (int v = 0; v < g.n; ++v) trimmed[v] = root_marks[k][v] && !window_support[v];
            reports[2+k] = analyze.read(c,d,trimmed,odd_marks[other]);
            if (reports[k][actual]>row[odd_root_meet] || reports[2+k][actual]>row[odd_roots_meet_outside_windows] ||
                reports[2+k][endpoint_deleted])
                throw std::logic_error("a realized certificate did not meet the appropriate true odd roots");
        }
    }
};

void check() {
    // Deleting 4 and 5 leaves a three-edge chain with two independent bypasses
    // in the original graph. Other fixtures give a forced bridge and no path.
    const auto fixture = [](const std::vector<Edge>& edges,const Bits& mask,int disconnect,int count,int r) {
        std::vector<int> all;
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) all.push_back(i);
        Bypass bypass(6,edges);
        bypass.load(all,{});
        Bits odd(edges.size());
        int total = 0,hit = 0;
        for (unsigned bits = 0; bits < (1u<<edges.size()); ++bits) {
            unsigned boundary = 0;
            for (std::size_t j = 0; j < edges.size(); ++j) {
                odd[j] = (bits>>j)&1;
                if (odd[j]) boundary ^= (1u<<edges[j].first) ^ (1u<<edges[j].second);
            }
            if (boundary!=9) continue;
            const auto row = bypass.read(0,3,mask,odd);
            if (row[deletion_disconnects]!=disconnect || row[bridges]!=count || row[rank]!=r)
                throw std::logic_error("native bypass fixture got the wrong bridge set or rank");
            ++total;
            hit += row[actual];
        }
        if (!total || double(hit)/total!=(disconnect ? 1 : 1-std::ldexp(1.0,-r)))
            throw std::logic_error("native bypass fixture did not match the enumerated parity probability");
    };
    fixture({{0,1},{1,2},{2,3},{0,4},{4,1},{1,5},{5,2}},Bits{0,0,0,0,1,1},0,3,2);
    fixture({{0,1},{1,2},{2,3}},Bits(6),0,3,0);
    fixture({{0,1},{1,2},{2,3},{3,0}},Bits(6),0,0,0);
    fixture({{0,1},{1,2},{2,3}},Bits{0,0,1,0,0,0},1,0,-1);
    fixture({{0,1},{1,2},{2,3}},Bits{0,0,0,1,0,0},1,0,-1);
}

} // namespace native_bypass

int main(int argc,char** argv) {
    using namespace native_bypass;
    try {
        if (argc==2 && std::string_view(argv[1])=="--self-test") { check(); return 0; }
        if (argc!=10) throw std::invalid_argument("expected size, three saved seeds, burn, kept, bin, data, audit");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[5]),kept=std::stoi(argv[6]),bin=std::stoi(argv[7]);
        if (side<8 || burn<0 || bin<1 || kept<bin || kept%bin) throw std::invalid_argument("bad replay setting");
        const Graph graph(side,true);
        Experiment experiment(graph,beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        Probe probe(graph);
        std::ofstream data(argv[8],std::ios::binary),audit(argv[9]);
        data.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i=0; i<burn; ++i) experiment.burn();
        for (int k=0; k<kept; k+=bin) {
            Sample total{};
            for (int i=0; i<bin; ++i) {
                probe.row = {};
                probe.reports = {};
                const auto row = experiment.read(nullptr,k+i,0,Probe::read,&probe);
                if (row[mass_product]!=probe.row[W] || probe.row[W]*probe.row[odd_root_meet]>row[weighted_parity_meet] ||
                    row[weighted_parity_meet]>row[weighted_meet])
                    throw std::logic_error("native bypass replay changed its original weight or odd-root ordering");
                probe.row[odd_union] = row[weighted_parity_meet]>0;
                probe.row[full_union] = row[weighted_meet]>0;
                data.write(reinterpret_cast<const char*>(probe.row.data()),probe.row.size()*sizeof(double));
                for (const auto& r : probe.reports) data.write(reinterpret_cast<const char*>(r.data()),r.size()*sizeof(double));
                for (int j=0; j<columns; ++j) total[j] += row[j];
            }
            for (int j=0; j<columns; ++j) audit << total[j]/bin << (j+1==columns ? '\n' : ' ');
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

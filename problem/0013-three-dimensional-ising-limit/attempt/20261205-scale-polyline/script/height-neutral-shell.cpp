// Two fixed rectangular shells, with native source ports and capped shell clocks.
#include "height-neutral-tree-forest.inc"

namespace neutral_shell {

using neutral_tree::ForestReport;
using Word = std::uint64_t;
using Site = std::array<int,3>;
constexpr int side = 32;
constexpr std::array<Site,2> low{{{2,2,2},{1,1,1}}}, high{{{30,14,30},{31,15,31}}};
enum Field { W, odd_hit, outside_hit, fixed_hit, native_hit, native, weak, strong, hard,
             inner_ports, outer_ports, inner_mutable, outer_mutable, tree_path_edges, fields };
using Row = std::array<double,fields>;

Site locate(int v) { return {v/(side*side),(v/side)%side,v%side}; }

bool inside(const Site& v,int shell,bool strict = false) {
    for (int d = 0; d < 3; ++d)
        if (v[d] < low[shell][d]+strict || v[d] > high[shell][d]-strict) return false;
    return true;
}

bool tangent(const Site& a,const Site& b,int shell) {
    if (!inside(a,shell) || !inside(b,shell)) return false;
    int distance = 0;
    bool shared_face = false;
    for (int d = 0; d < 3; ++d) {
        distance += std::abs(a[d]-b[d]);
        shared_face |= (a[d] == b[d]) && (a[d] == low[shell][d] || a[d] == high[shell][d]);
    }
    return distance == 1 && shared_face;
}

class Probe {
public:
    Probe(const Graph& graph,Word fine,Word neutral,Word level16,Word clock)
        : g(graph),fine_rng(fine),neutral_rng(neutral),level16_rng(level16),clock_rng(clock),
          fixed(graph.n),forest(graph.n),shell_of(g.edges.size(),-1),coin(g.edges.size()) {
        for (int k = 0; k < 4; ++k) {
            for (const auto& [v,w] : g.windows[k]) {
                const Site a = locate(v);
                for (int shell = 0; shell < 2; ++shell) {
                    const bool expected_inside = k%2 == 0;
                    if ((expected_inside && !inside(a,shell,true)) || (!expected_inside && inside(a,shell)))
                        throw std::logic_error("a window support site lies on the wrong side of a shell");
                }
            }
        }
        for (int e = 0; e < static_cast<int>(g.edges.size()); ++e) {
            const auto a = locate(g.edges[e].first), b = locate(g.edges[e].second);
            for (int shell = 0; shell < 2; ++shell) {
                if (!tangent(a,b,shell)) continue;
                if (shell_of[e] >= 0) throw std::logic_error("the two shells share a physical bond");
                shell_of[e] = shell;
                shell_edges[shell].push_back(e);
            }
            // Partition the Bernoulli tape in exactly the archival edge order.
            // These cohorts assign the old physical coins even when a shell
            // bond will be withheld during both fine exposures.
            const int axis = e%3;
            if (axis == 0) new_edges.push_back(e);
            else if (a[axis]/4 == b[axis]/4) fine_edges[0].push_back(e);
            else if (a[axis]/8 == b[axis]/8) fine_edges[1].push_back(e);
            else if (a[axis]/16 == b[axis]/16) level16_edges.push_back(e);
            else new_edges.push_back(e);
        }
        if (shell_edges[0].size() != 5824 || shell_edges[1].size() != 6960)
            throw std::logic_error("shell edge count differs from the rectangular face count");
    }

    static void observe(void* self,const Sources& one,const Sources& two,
                        const std::vector<int>& odd1,const std::vector<int>& odd2) {
        static_cast<Probe*>(self)->read(one,two,odd1,odd2);
    }

    Row row{};

private:
    const Graph& g;
    Rng fine_rng,neutral_rng,level16_rng,clock_rng;
    neutral_port::PortLaw law;
    Components fixed;
    ForestReport forest;
    std::vector<int> shell_of;
    std::vector<std::uint8_t> coin;
    std::array<std::vector<int>,2> fine_edges,shell_edges,adjustable;
    std::vector<int> level16_edges,new_edges,incoming;

    void spray(const std::vector<int>& edges,Rng& rng) {
        const auto gap = [&]() {
            const double skip = std::log1p(-uniform(rng))/law.log_closed;
            return static_cast<std::size_t>(std::min(skip,static_cast<double>(edges.size())));
        };
        for (std::size_t i = gap(); i < edges.size(); i += 1+gap()) coin[edges[i]] = 1;
    }

    void success() {
        for (int k : {fixed_hit,native_hit,native,weak,strong,hard}) row[k] = 1;
    }

    void read(const Sources& one,const Sources& two,const std::vector<int>& odd1,const std::vector<int>& odd2) {
        row[W] = one.mass*two.mass;
        fixed.reset();
        for (const auto* color : {&odd1,&odd2}) {
            for (int e : *color) fixed.join(g.edges[e].first,g.edges[e].second);
        }
        const int src = one.first,dst = two.first;
        // The two odd paths each bind their original pair of window endpoints.
        if (fixed.root(src) != fixed.root(one.second) || fixed.root(dst) != fixed.root(two.second))
            throw std::logic_error("the two original source pairs are not joined in the odd graph");
        row[odd_hit] = fixed.root(src) == fixed.root(dst);
        std::fill(coin.begin(),coin.end(),0);
        for (const auto& cohort : fine_edges) spray(cohort,fine_rng);
        for (int e : level16_edges) coin[e] = uniform(level16_rng) < law.p;
        spray(new_edges,neutral_rng);
        for (int e = 0; e < static_cast<int>(g.edges.size()); ++e) {
            if (shell_of[e] >= 0 || !coin[e]) continue;
            fixed.join(g.edges[e].first,g.edges[e].second);
        }
        row[outside_hit] = fixed.root(src) == fixed.root(dst);
        if (row[outside_hit]) { success(); return; }

        // Freeze the source identities before reading a single shell bit.
        auto outside = fixed;
        const int S = fixed.root(src),T = fixed.root(dst);
        for (int shell = 0; shell < 2; ++shell) {
            adjustable[shell].clear();
            for (int e : shell_edges[shell]) {
                const auto [x,y] = g.edges[e];
                const int a = outside.root(x),b = outside.root(y);
                if (a == b) continue;
                if (a == S || a == T || b == S || b == T) {
                    ++row[inner_ports+shell];
                    if (coin[e]) fixed.join(a,b);
                } else {
                    ++row[inner_mutable+shell];
                    adjustable[shell].push_back(e);
                }
            }
        }
        const int U = fixed.root(S),V = fixed.root(T);
        if (U == V) { success(); return; }

        auto physical = fixed;
        forest.reset();
        for (const auto& cohort : adjustable) {
            incoming.clear();
            for (int e : cohort) {
                const auto [a,b] = g.edges[e];
                const int x = fixed.root(a),y = fixed.root(b);
                if (x == y) continue;
                const double v = uniform(clock_rng);
                const double u = coin[e] ? law.p*v : law.p+(1-law.p)*v;
                if ((u < law.p) != bool(coin[e])) throw std::logic_error("shell clock changed its native bit");
                if (coin[e]) physical.join(x,y);
                incoming.push_back(forest.include({x,y,e,u}));
            }
            forest.kruskal(incoming);
        }
        forest.finalize();
        row[native_hit] = physical.root(U) == physical.root(V);
        if (forest.tree_root[U] != forest.tree_root[V]) {
            if (row[native_hit]) throw std::logic_error("native shell graph joined without a forest path");
            return;
        }
        int a = U,b = V;
        bool threshold_path = true;
        row[hard] = row[strong] = row[weak] = row[native] = 1;
        while (a != b) {
            if (forest.depth[a] < forest.depth[b]) std::swap(a,b);
            const int f = forest.parent_edge[a];
            const double cap = forest.caps[f];
            row[native] *= std::min(1.0,law.p/cap);
            row[weak] *= std::min(1.0,(law.p+.01)/cap);
            row[strong] *= std::min(1.0,.99/cap);
            ++row[tree_path_edges];
            threshold_path &= forest.edges[f].u < law.p;
            a = forest.parent[a];
        }
        if (row[native_hit] != threshold_path || row[native] > row[weak] || row[weak] > row[strong])
            throw std::logic_error("shell forest disagrees with physical threshold or rate order");
    }
};

} // namespace neutral_shell

int main(int argc,char** argv) {
    using namespace neutral_shell;
    try {
        if (argc != 13)
            throw std::invalid_argument("expected three archived seeds, burn, kept, bin, four bond seeds, raw, audit");
        const int burn = std::stoi(argv[4]),kept = std::stoi(argv[5]),bin = std::stoi(argv[6]);
        if (burn < 0 || bin <= 0 || kept < bin || kept%bin)
            throw std::invalid_argument("invalid shell replay sizes");
        const Graph g(side,true);
        Experiment experiment(g,neutral_port::beta,std::stoull(argv[1]),std::stoull(argv[2]),std::stoull(argv[3]));
        Probe shell(g,std::stoull(argv[7]),std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        std::ofstream output(argv[11],std::ios::binary),audit(argv[12]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                shell.row = {};
                const auto row = experiment.read(nullptr,k+i,0,Probe::observe,&shell);
                if (row[mass_product] != shell.row[W]) throw std::logic_error("shell replay changed original source weight");
                output.write(reinterpret_cast<const char*>(shell.row.data()),shell.row.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += row[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

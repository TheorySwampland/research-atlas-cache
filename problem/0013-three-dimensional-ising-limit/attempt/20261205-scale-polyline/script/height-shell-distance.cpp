// Measure enhanced bonds after contracting the selected shell base graph.
#include "height-shell-distance-input.inc"
#include <queue>
#include <string_view>

namespace shell_distance {

using neutral_tree::EdgeClock;
constexpr double strong = .99;
enum class Base { split, native };
enum Field { u_hit, inner_hit, outer_hit, strong_hit, native_hit, distance, shortest_path_return,
             best_bundle_return, all_up_to_two_return, best_certificate_return, fields };
using Row = std::array<double,fields>;

class Probe {
public:
    Probe(int n,Base threshold)
        : base_rate(threshold == Base::native ? law.p : -std::expm1(.5*law.log_closed)),
          measure_return(threshold == Base::split),base(n),inner(n),outer(n),physical(n),both(n),
          head(n),depth(n),distance_cost(n),source_q(n) {}

    static void observe(void* context,const Components& fixed,int source,int target,
                        const std::vector<EdgeClock>& edges,const std::vector<int>& shell) {
        static_cast<Probe*>(context)->read(fixed,source,target,edges,shell);
    }

    void reset() {
        row = {};
        row[distance] = -1;
    }

    void joined_at_base() {
        for (int key : {u_hit,inner_hit,outer_hit,strong_hit,native_hit,shortest_path_return,
                        best_bundle_return,all_up_to_two_return,best_certificate_return}) row[key] = 1;
        row[distance] = 0;
    }

    Row row{};

private:
    struct Arc { int to,next; double q,cost; };
    neutral_port::PortLaw law;
    const double base_rate;
    const bool measure_return;
    const double b = (law.p-base_rate)/(strong-base_rate), log_closed = std::log1p(-b);
    Components base,inner,outer,physical,both;
    std::vector<int> head,depth,queue;
    std::vector<double> distance_cost,source_q;
    std::vector<std::pair<int,int>> keys;
    std::vector<Arc> arcs;

    void add(int from,int to,double q,double cost) {
        const int id = static_cast<int>(arcs.size());
        arcs.push_back({to,head[from],q,cost});
        head[from] = id;
    }

    int shortest(int S,int T) {
        std::fill(depth.begin(),depth.end(),-1);
        depth[S] = 0;
        queue.clear();
        queue.push_back(S);
        for (std::size_t i = 0; i < queue.size(); ++i) {
            const int a = queue[i];
            for (int j = head[a]; j >= 0; j = arcs[j].next) {
                const int c = arcs[j].to;
                if (depth[c] >= 0) continue;
                depth[c] = depth[a]+1;
                if (c == T) return depth[c];
                queue.push_back(c);
            }
        }
        throw std::logic_error("strong connectivity disappeared on bundling parallel edges");
    }

    double best_path(int S,int T) {
        std::fill(distance_cost.begin(),distance_cost.end(),INFINITY);
        using Label = std::pair<double,int>;
        std::priority_queue<Label,std::vector<Label>,std::greater<Label>> pending;
        distance_cost[S] = 0;
        pending.emplace(0,S);
        while (!pending.empty()) {
            const auto [cost,a] = pending.top();
            pending.pop();
            if (cost != distance_cost[a]) continue;
            if (a == T) return std::exp(-cost);
            for (int j = head[a]; j >= 0; j = arcs[j].next) {
                const auto& e = arcs[j];
                const double proposed = cost+e.cost;
                if (proposed >= distance_cost[e.to]) continue;
                distance_cost[e.to] = proposed;
                pending.emplace(proposed,e.to);
            }
        }
        throw std::logic_error("no weighted path on a connected strong graph");
    }

    double all_up_to_two(int S,int T) {
        std::fill(source_q.begin(),source_q.end(),0);
        for (int j = head[S]; j >= 0; j = arcs[j].next) source_q[arcs[j].to] = arcs[j].q;
        double log_failure = std::log1p(-source_q[T]);
        for (int j = head[T]; j >= 0; j = arcs[j].next) {
            const auto& e = arcs[j];
            if (e.to != S) log_failure += std::log1p(-source_q[e.to]*e.q);
        }
        return -std::expm1(log_failure);
    }

    void read(const Components& fixed,int source,int target,const std::vector<EdgeClock>& edges,
              const std::vector<int>& shell) {
        base = fixed;
        for (const auto& e : edges) if (e.u < base_rate) base.join(e.a,e.b);
        const int S = base.root(source),T = base.root(target);
        if (S == T) { joined_at_base(); return; }
        inner.reset();
        outer.reset();
        physical.reset();
        both.reset();
        keys.clear();
        for (const auto& e : edges) {
            if (e.u < base_rate || e.u >= strong) continue;
            int a = base.root(e.a),c = base.root(e.b);
            if (a == c) continue;
            if (a > c) std::swap(a,c);
            if (e.u < law.p) physical.join(a,c);
            if (shell[e.physical] < 0) throw std::logic_error("non-shell strong key");
            (shell[e.physical] == 0 ? inner : outer).join(a,c);
            both.join(a,c);
            keys.emplace_back(a,c);
        }
        row[native_hit] = physical.root(S) == physical.root(T);
        row[inner_hit] = inner.root(S) == inner.root(T);
        row[outer_hit] = outer.root(S) == outer.root(T);
        row[strong_hit] = both.root(S) == both.root(T);
        if (!row[strong_hit]) return;

        std::sort(keys.begin(),keys.end());
        std::fill(head.begin(),head.end(),-1);
        arcs.clear();
        for (auto start = keys.begin(); start != keys.end();) {
            const auto [a,c] = *start;
            const auto end = std::find_if(start+1,keys.end(),[&](const auto& e) { return e != *start; });
            const double q = measure_return ? -std::expm1((end-start)*log_closed) : 1;
            const double cost = -std::log(q);
            add(a,c,q,cost);
            add(c,a,q,cost);
            start = end;
        }
        const int D = shortest(S,T);
        row[distance] = D;
        if (!measure_return) return;
        row[shortest_path_return] = std::pow(b,D);
        row[best_bundle_return] = best_path(S,T);
        row[all_up_to_two_return] = all_up_to_two(S,T);
        row[best_certificate_return] = std::max(row[best_bundle_return],row[all_up_to_two_return]);
        if ((row[all_up_to_two_return] > 0) != (D <= 2) ||
            row[best_bundle_return]+1e-14 < row[shortest_path_return])
            throw std::logic_error("enhanced distance and return probabilities disagree");
    }
};

} // namespace shell_distance

int main(int argc,char** argv) {
    try {
        const bool native_base = argc == 14 && std::string_view(argv[13]) == "--native-base";
        if (argc != 13 && !native_base)
            throw std::invalid_argument("expected three archived seeds, burn, kept, bin, four bond seeds, raw, audit, optional --native-base");
        const int probe_fields = native_base ? shell_distance::distance+1 : shell_distance::fields;
        const int burn = std::stoi(argv[4]),kept = std::stoi(argv[5]),bin = std::stoi(argv[6]);
        if (burn < 0 || bin <= 0 || kept < bin || kept%bin) throw std::invalid_argument("invalid shell replay sizes");
        const Graph g(neutral_shell::side,true);
        Experiment experiment(g,neutral_port::beta,std::stoull(argv[1]),std::stoull(argv[2]),std::stoull(argv[3]));
        neutral_shell::Probe shell(g,std::stoull(argv[7]),std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        shell_distance::Probe probe(g.n,native_base ? shell_distance::Base::native : shell_distance::Base::split);
        shell.set_clock_observer(shell_distance::Probe::observe,&probe);
        std::ofstream output(argv[11],std::ios::binary),audit(argv[12]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                shell.row = {};
                probe.reset();
                const auto row = experiment.read(nullptr,k+i,0,neutral_shell::Probe::observe,&shell);
                if (shell.row[neutral_shell::fixed_hit]) probe.joined_at_base();
                if (row[mass_product] != shell.row[neutral_shell::W] ||
                    probe.row[shell_distance::native_hit] != shell.row[neutral_shell::native_hit] ||
                    probe.row[shell_distance::strong_hit] > shell.row[neutral_shell::hard])
                    throw std::logic_error("shell distance changed the original coins or geometry");
                output.write(reinterpret_cast<const char*>(shell.row.data()),shell.row.size()*sizeof(double));
                output.write(reinterpret_cast<const char*>(probe.row.data()),probe_fields*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += row[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

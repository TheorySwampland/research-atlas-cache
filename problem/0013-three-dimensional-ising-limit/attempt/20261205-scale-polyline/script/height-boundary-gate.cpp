// Surface gates around small welded cores, on the unchanged archived native host.
#include "height-core-spacing-input.inc"
#include <string_view>

namespace boundary_gate {

using neutral_shell::Site;
using neutral_shell::side;
using neutral_shell::locate;
constexpr int d = 8, small = 2, replicas = 3, levels = 7;
constexpr std::array<double,levels> dose{0,.25,.5,1,2,4,8};
enum { end_mask, deep_end_mask, pair_exterior_mask, solid_hit, augmented_hit, arm_prefix };
enum { joined, first_root_touches, second_root_touches, neighboring_hubs, report_fields };
using Row = std::array<double,arm_prefix + replicas*levels*report_fields>;
using Endpoints = std::array<int,4>;
using Word = std::uint64_t;

int vertex(const Site& s) { return (s[0]*side+s[1])*side+s[2]; }

bool on_shell(const Site& s) {
    if (!neutral_shell::inside(s,0)) return false;
    for (int j = 0; j < 3; ++j)
        if (s[j] == neutral_shell::low[0][j] || s[j] == neutral_shell::high[0][j]) return true;
    return false;
}

class Geometry {
public:
    Geometry(const Graph& graph,int width,Word seed)
        : b(width),hub_of(graph.n,-1),deep(graph.n),solid(graph.n),baseline(graph.n),parts(graph.n),
          exterior_class(graph.n,-1) {
        std::vector<std::uint8_t> selected(graph.n);
        std::vector<int> hub_at_origin(graph.n,-1);
        for (int v = 0; v < graph.n; ++v) {
            Site s = locate(v);
            if (!on_shell(s)) continue;
            for (auto& x : s) x = x/d*d;
            selected[vertex(s)] = 1;
        }
        const int last_small_start = b-small-1;
        std::uniform_int_distribution<int> position(1,last_small_start);
        Rng rng(seed);
        for (int v = 0; v < graph.n; ++v) {
            if (!selected[v]) continue;
            const Site origin = locate(v);
            Site local_start{};
            for (auto& x : local_start) x = position(rng);
            const int hub = site_at(origin,local_start);
            cells.push_back({v,hub});
            hub_at_origin[v] = hub;
            for (int x = 0; x < b; ++x) for (int y = 0; y < b; ++y) for (int z = 0; z < b; ++z) {
                const Site offset{x,y,z};
                const int site = site_at(origin,offset);
                hub_of[site] = hub;
                bool interior = true, in_small = true;
                for (int j = 0; j < 3; ++j) {
                    interior &= offset[j]>0 && offset[j]<b-1;
                    in_small &= offset[j]>=local_start[j] && offset[j]<local_start[j]+small;
                }
                if (!interior) surfaces.emplace_back(site,hub);
                if (in_small) {
                    if (!interior) throw std::logic_error("the sampled small core meets the surface");
                    if (site != hub) small_wires.emplace_back(site,hub);
                }
                deep[site] = interior;
            }
        }
        for (int i = 0; i < levels; ++i) rates[i] = std::min(1.0,dose[i]*std::sqrt(d-b)/d);
        rates.back() = 1;
        for (const auto& [v,hub] : cells) {
            const Site origin = locate(v);
            for (int axis = 0; axis < 3; ++axis) {
                Site other = origin;
                other[axis] = (other[axis]+d)%side;
                const int near = hub_at_origin[vertex(other)];
                if (near >= 0) neighbors.emplace_back(hub,near);
            }
        }
        if (cells.size()!=32 || surfaces.size()!=cells.size()*(b*b*b-(b-2)*(b-2)*(b-2)) ||
            small_wires.size()!=cells.size()*(small*small*small-1) || neighbors.empty())
            throw std::logic_error("incorrect gate geometry on the archived shell");
    }

    void collect_sites(std::vector<std::uint8_t>& mask) const {
        for (auto [site,hub] : surfaces) mask[site] = 1;
    }

    void write_geometry(std::ostream& out) const {
        for (const auto& [origin,hub] : cells) {
            out << b;
            for (int x : locate(origin)) out << ' ' << x;
            for (int x : locate(hub)) out << ' ' << x;
            out << '\n';
        }
    }

    void begin(Components& native,const Endpoints& endpoints,Row& result) {
        baseline = native;
        for (auto [x,y] : small_wires) baseline.join(x,y);
        solid = native;
        int outside = 0;
        const int S = native.root(endpoints[0]), T = native.root(endpoints[2]);
        for (int v = 0; v < static_cast<int>(hub_of.size()); ++v) {
            if (hub_of[v]>=0) solid.join(v,hub_of[v]);
            else {
                const int root = native.root(v);
                outside |= int(root==S)+2*int(root==T);
            }
        }
        result[pair_exterior_mask] = outside;
        result[solid_hit] = solid.root(S)==solid.root(T);
        for (int j = 0; j < 4; ++j) {
            if (hub_of[endpoints[j]]>=0) result[end_mask] += 1<<j;
            if (deep[endpoints[j]]) result[deep_end_mask] += 1<<j;
        }
    }

    void advance(const std::vector<double>& clocks,const Endpoints& endpoints,int replica,Row& result) {
        for (auto& current : gates) current.clear();
        for (auto [v,hub] : surfaces) {
            const auto step = std::upper_bound(rates.begin(),rates.end(),clocks[v]);
            if (step == rates.end()) throw std::logic_error("a unit-rate gate was not activated");
            gates[step-rates.begin()].emplace_back(v,hub);
        }
        parts = baseline;
        for (int step = 0; step < levels; ++step) {
            for (auto [v,hub] : gates[step]) parts.join(v,hub);
            double* const report = result.data()+arm_prefix+(replica*levels+step)*report_fields;
            const int s = parts.root(endpoints[0]),t = parts.root(endpoints[2]);
            report[joined] = s==t;
            for (auto [origin,hub] : cells) {
                const int root = parts.root(hub);
                report[first_root_touches] = report[first_root_touches] || root==s;
                report[second_root_touches] = report[second_root_touches] || root==t;
            }
            int joined_pairs = 0;
            for (auto [a,c] : neighbors) joined_pairs += parts.root(a)==parts.root(c);
            report[neighboring_hubs] = double(joined_pairs)/neighbors.size();
        }
    }

    void audit_full(const Endpoints& endpoints,Row& result) {
        // Every full-gate wire lies within one filled core. Check the reverse
        // inclusion by matching each solid external component to one gate root.
        std::fill(exterior_class.begin(),exterior_class.end(),-1);
        for (int v = 0; v < static_cast<int>(hub_of.size()); ++v) {
            if (hub_of[v]>=0) continue;
            int& label = exterior_class[solid.root(v)];
            const int gate_root = parts.root(v);
            if (label<0) label = gate_root;
            if (label!=gate_root) throw std::logic_error("full gates and solid cores differ on the exterior partition");
        }
        const bool natural = parts.root(endpoints[0])==parts.root(endpoints[2]);
        if (natural>result[solid_hit] || (result[pair_exterior_mask]==3 && natural!=result[solid_hit]))
            throw std::logic_error("full gates and solid cores differ on source roots reaching the exterior");
        // Keep this endpoint augmentation only in its own diagnostic field.
        for (int v : endpoints) if (hub_of[v]>=0) parts.join(v,hub_of[v]);
        result[augmented_hit] = parts.root(endpoints[0])==parts.root(endpoints[2]);
        if (result[augmented_hit]!=result[solid_hit])
            throw std::logic_error("endpoint augmentation did not reproduce the solid core");
    }

private:
    int b;
    std::vector<int> hub_of;
    std::vector<std::uint8_t> deep;
    Components solid,baseline,parts;
    std::vector<int> exterior_class;
    std::vector<Edge> cells,small_wires,surfaces,neighbors;
    std::array<std::vector<Edge>,levels> gates;
    std::array<double,levels> rates{};

    static int site_at(const Site& origin,const Site& local) {
        return vertex({origin[0]+local[0],origin[1]+local[1],origin[2]+local[2]});
    }
};

class Probe {
public:
    Probe(const Graph& graph,Word geom,Word gates)
        : g(graph),rng(gates),native(g.n),clocks(g.n),arms{{Geometry(g,7,geom),Geometry(g,6,geom^0xb80e3f9a5c126d47ULL)}} {
        std::vector<std::uint8_t> mask(g.n);
        for (const auto& arm : arms) arm.collect_sites(mask);
        for (int v = 0; v < g.n; ++v) if (mask[v]) clock_sites.push_back(v);
    }

    static void on_native(void* context,const Components& odd,const std::vector<std::uint8_t>& coin,
                          const std::vector<int>&,const std::vector<int>&,int S,int T) {
        auto& probe = *static_cast<Probe*>(context);
        if (S!=probe.ends[0] || T!=probe.ends[2]) throw std::logic_error("archived endpoint observation changed");
        probe.read(odd,coin);
    }

    void geometry(std::ostream& out) const { for (const auto& arm : arms) arm.write_geometry(out); }

    Endpoints ends{};
    std::array<Row,2> row{};
    double native_hit = 0;

private:
    const Graph& g;
    Rng rng;
    Components native;
    std::vector<double> clocks;
    std::array<Geometry,2> arms;
    std::vector<int> clock_sites;

    void read(const Components& odd,const std::vector<std::uint8_t>& coin) {
        native = odd;
        for (int e = 0; e < static_cast<int>(coin.size()); ++e)
            if (coin[e]) native.join(g.edges[e].first,g.edges[e].second);
        native_hit = native.root(ends[0])==native.root(ends[2]);
        for (std::size_t j = 0; j < arms.size(); ++j) arms[j].begin(native,ends,row[j]);
        for (int copy = 0; copy < replicas; ++copy) {
            for (int v : clock_sites) clocks[v] = uniform(rng);
            for (std::size_t j = 0; j < arms.size(); ++j) arms[j].advance(clocks,ends,copy,row[j]);
        }
        for (std::size_t j = 0; j < arms.size(); ++j) arms[j].audit_full(ends,row[j]);
    }
};

struct Observer {
    neutral_shell::Probe& shell;
    Probe& gates;

    static void read(void* context,const Sources& one,const Sources& two,
                     const std::vector<int>& odd1,const std::vector<int>& odd2) {
        auto& self = *static_cast<Observer*>(context);
        self.gates.ends = {one.first,one.second,two.first,two.second};
        neutral_shell::Probe::observe(&self.shell,one,two,odd1,odd2);
    }
};

} // namespace boundary_gate

int main(int argc,char** argv) {
    using namespace boundary_gate;
    try {
        const Graph graph(side,true);
        if (argc==3 && std::string_view(argv[1])=="--geometry") {
            Probe gate(graph,std::stoull(argv[2]),0);
            gate.geometry(std::cout);
            return 0;
        }
        if (argc != 15)
            throw std::invalid_argument("expected three archived seeds, burn, kept, bin, four bond seeds, geometry seed, gate seed, raw, audit");
        const int burn = std::stoi(argv[4]),kept = std::stoi(argv[5]),bin = std::stoi(argv[6]);
        if (burn < 0 || bin <= 0 || kept < bin || kept%bin) throw std::invalid_argument("invalid gate replay sizes");
        Experiment experiment(graph,neutral_port::beta,std::stoull(argv[1]),std::stoull(argv[2]),std::stoull(argv[3]));
        neutral_shell::Probe shell(graph,std::stoull(argv[7]),std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        Probe gate(graph,std::stoull(argv[11]),std::stoull(argv[12]));
        shell.set_native_observer(Probe::on_native,&gate);
        Observer observer{shell,gate};
        std::ofstream data(argv[13],std::ios::binary),audit(argv[14]);
        data.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                shell.row = {};
                gate.row = {};
                gate.native_hit = 0;
                const auto obs = experiment.read(nullptr,k+i,0,Observer::read,&observer);
                if (gate.native_hit!=shell.row[neutral_shell::native_hit] || obs[mass_product]!=shell.row[neutral_shell::W])
                    throw std::logic_error("surface gates changed the archived native host");
                const std::array<double,2> head{obs[mass_product],gate.native_hit};
                data.write(reinterpret_cast<const char*>(head.data()),head.size()*sizeof(double));
                for (const auto& row : gate.row) data.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += obs[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

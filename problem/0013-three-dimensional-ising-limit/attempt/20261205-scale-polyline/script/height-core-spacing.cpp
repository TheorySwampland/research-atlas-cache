// Enlarge hard cores on one native graph, with all intercell edges held native.
#include "height-core-spacing-input.inc"

namespace core_spacing {

using neutral_shell::side;
using neutral_shell::Site;
using neutral_shell::locate;
using neutral_shell::inside;
constexpr int max_width = 8, schemes = 4, arm_fields = max_width+4;
enum { native_hit, native_weight, fields };
enum { shell_all_main = max_width, shell_all_face, selected_cells, face_keys };
using Arm = std::array<double,arm_fields>;

int vertex(const Site& point) { return (point[0]*side+point[1])*side+point[2]; }

bool on_inner_shell(const Site& site) {
    if (!inside(site,0)) return false;
    for (int d = 0; d < 3; ++d)
        if (site[d] == neutral_shell::low[0][d] || site[d] == neutral_shell::high[0][d]) return true;
    return false;
}

class Core {
public:
    Core(const Graph& graph,int width,int offset)
        : width(width),parts(graph.n),faces(graph.n) {
        std::vector<int> anchor(graph.n),level(graph.n);
        std::vector<std::uint8_t> selected(graph.n);
        for (int v = 0; v < graph.n; ++v) {
            const Site site = locate(v);
            Site origin{};
            for (int d = 0; d < 3; ++d) {
                const int local = (site[d]-offset+side)%width;
                origin[d] = (site[d]-local+side)%side;
                level[v] = std::max(level[v],1+local);
            }
            anchor[v] = vertex(origin);
            if (on_inner_shell(site)) selected[anchor[v]] = 1;
        }
        for (int v = 0; v < graph.n; ++v) {
            if (!selected[anchor[v]]) continue;
            if (level[v] == 1) anchors.push_back(v);
            else additions[level[v]-1].emplace_back(anchor[v],v);
        }
        const auto all_together = [&](Components& graph) {
            return std::all_of(anchors.begin(),anchors.end(),[&](int a) { return graph.root(a) == graph.root(anchors.front()); });
        };
        faces.reset();
        for (int e = 0; e < static_cast<int>(graph.edges.size()); ++e) {
            const auto [x,y] = graph.edges[e];
            const int a = anchor[x],b = anchor[y];
            if (a == b || !selected[a] || !selected[b]) continue;
            crossings.push_back({e,a,b});
            faces.join(a,b);
        }
        if (anchors.empty() || !all_together(faces))
            throw std::logic_error("fully hard cells do not form the geometric inner shell");
        for (int b = 2; b <= width; ++b) {
            const int newly_included = b*b*b-(b-1)*(b-1)*(b-1);
            if (additions[b-1].size() != anchors.size()*newly_included)
                throw std::logic_error("growing hard cores do not partition their cells");
        }
    }

    Arm read(const Components& native,const std::vector<std::uint8_t>& occupied,int S,int T) {
        Arm result{};
        result[selected_cells] = anchors.size();
        result[face_keys] = crossings.size();
        parts = native;
        for (int b = 1; b <= width; ++b) {
            // This rooted contraction is equivalent to opening all physical
            // nearest-neighbor edges of the filled core, which is connected.
            for (auto [a,c] : additions[b-1]) parts.join(a,c);
            result[b-1] = parts.root(S) == parts.root(T);
        }
        faces.reset();
        for (const auto& face : crossings) if (occupied[face.edge]) faces.join(face.a,face.b);
        const auto all_joined = [&](Components& graph) {
            return std::all_of(anchors.begin(),anchors.end(),[&](int a) { return graph.root(a) == graph.root(anchors.front()); });
        };
        result[shell_all_main] = all_joined(parts);
        result[shell_all_face] = all_joined(faces);
        if (result[shell_all_face] > result[shell_all_main] || result[shell_all_main] > result[width-1])
            throw std::logic_error("a connected hard inner shell did not join the two actual source pairs");
        return result;
    }

private:
    struct Crossing { int edge,a,b; };
    int width;
    Components parts,faces;
    std::array<std::vector<Edge>,max_width> additions;
    std::vector<int> anchors;
    std::vector<Crossing> crossings;
};

class Probe {
public:
    explicit Probe(const Graph& g)
        : graph(g),native(g.n),occupied(g.edges.size()),
          cores{{Core(g,4,0),Core(g,4,2),Core(g,8,0),Core(g,8,4)}} {}

    static void observe(void* context,const Components& odd,const std::vector<std::uint8_t>& coin,
                        const std::vector<int>& odd1,const std::vector<int>& odd2,int S,int T) {
        static_cast<Probe*>(context)->read(odd,coin,odd1,odd2,S,T);
    }

    std::array<double,fields> row{};
    std::array<Arm,schemes> arms{};

private:
    const Graph& graph;
    Components native;
    std::vector<std::uint8_t> occupied;
    std::array<Core,schemes> cores;

    void read(const Components& odd,const std::vector<std::uint8_t>& coin,const std::vector<int>& odd1,
              const std::vector<int>& odd2,int S,int T) {
        native = odd;
        occupied = coin;
        for (int e = 0; e < static_cast<int>(coin.size()); ++e)
            if (coin[e]) native.join(graph.edges[e].first,graph.edges[e].second);
        for (const auto* parity : {&odd1,&odd2}) for (int e : *parity) occupied[e] = 1;
        row[native_hit] = native.root(S) == native.root(T);
        for (int i = 0; i < schemes; ++i) arms[i] = cores[i].read(native,occupied,S,T);
    }
};

} // namespace core_spacing

int main(int argc,char** argv) {
    using namespace core_spacing;
    try {
        if (argc != 13)
            throw std::invalid_argument("expected three archived seeds, burn, kept, bin, four bond seeds, raw, audit");
        const int burn = std::stoi(argv[4]),kept = std::stoi(argv[5]),bin = std::stoi(argv[6]);
        if (burn < 0 || bin <= 0 || kept < bin || kept%bin) throw std::invalid_argument("invalid core replay sizes");
        const Graph graph(side,true);
        Experiment experiment(graph,neutral_port::beta,std::stoull(argv[1]),std::stoull(argv[2]),std::stoull(argv[3]));
        neutral_shell::Probe shell(graph,std::stoull(argv[7]),std::stoull(argv[8]),std::stoull(argv[9]),std::stoull(argv[10]));
        Probe probe(graph);
        shell.set_native_observer(Probe::observe,&probe);
        std::ofstream data(argv[11],std::ios::binary),audit(argv[12]);
        data.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int i = 0; i < burn; ++i) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                shell.row = {};
                probe.row = {};
                probe.arms = {};
                const auto obs = experiment.read(nullptr,k+i,0,neutral_shell::Probe::observe,&shell);
                probe.row[native_weight] = obs[mass_product];
                if (probe.row[native_hit] != shell.row[neutral_shell::native_hit] ||
                    probe.row[native_weight] != shell.row[neutral_shell::W])
                    throw std::logic_error("hard-core experiment changed the archived original graph");
                data.write(reinterpret_cast<const char*>(probe.row.data()),probe.row.size()*sizeof(double));
                for (const auto& arm : probe.arms)
                    data.write(reinterpret_cast<const char*>(arm.data()),arm.size()*sizeof(double));
                for (int j = 0; j < columns; ++j) total[j] += obs[j];
            }
            for (int j = 0; j < columns; ++j) audit << total[j]/bin << (j+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

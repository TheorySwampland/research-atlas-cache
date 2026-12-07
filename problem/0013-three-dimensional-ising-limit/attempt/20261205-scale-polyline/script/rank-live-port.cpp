// Couple a live window-port report and a static rank control on the same bonds.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

namespace live_port {

constexpr int levels = 2;
constexpr int probes = 5;
constexpr int reports = 3;
constexpr int arms = 2;
constexpr int native_fields = 15;
constexpr int arm_fields = 34;
using Report = std::array<int, reports>;
using Threshold = std::array<Report, levels>;
using Row = std::array<double, 2 + levels*native_fields + arms*arm_fields>;

enum Mode { live, near, all };
constexpr std::array arm_mode{live, all};

struct PhysicalBond {
    int a, b, level;
    bool near_window;
};

struct Layout {
    Geometry g;
    std::vector<PhysicalBond> bonds;

    Layout(int side, bool periodic) : g(side, periodic) {
        for (const auto [a, b] : g.edges) {
            const int level = tile(g, a, side/4) == tile(g, b, side/4) ? -1
                            : tile(g, a, side/2) == tile(g, b, side/2) ? 0 : 1;
            bool near_window = false;
            const auto p = g.coordinate(a), q = g.coordinate(b);
            for (const int corner : marked) {
                bool close = true;
                for (int axis = 0; axis < 3; ++axis) {
                    if (p[axis] != q[axis]) continue;
                    const int center = side/4 + (side/2)*((corner >> (2-axis)) & 1);
                    const int d = std::abs(p[axis]-center);
                    close &= (periodic ? std::min(d, side-d) : d) <= side/8;
                }
                near_window |= close;
            }
            bonds.push_back({a, b, level, near_window});
        }
    }
};

struct Bond {
    int a, b;                    // Distinct vertex set for each color.
    double acceptance;
    int level;
    bool near_window;
};

struct Seam {
    Report rank{};
    int ports = 0;
    int live_ports = 0;
    int near_ports = 0;
    int changed_ports = 0;
    std::array<int, 4> live_ports_by_window{};
};

bool rank_join(Dsu& graph, int a, int b) {
    a = graph.root(a);
    b = graph.root(b);
    if (a == b) return false;
    graph.join(a, b);
    return true;
}

Seam measure_seam(Dsu& children, const std::vector<Bond>& bonds, const std::vector<int>& opened,
                  const std::vector<std::pair<int, unsigned>>& window_seeds,
                  std::vector<unsigned>& windows, std::vector<unsigned>& reached) {
    std::fill(windows.begin(), windows.end(), 0);
    for (const auto [vertex, mask] : window_seeds) windows[children.root(vertex)] |= mask;
    reached.clear();
    for (int i : opened) {
        const auto& edge = bonds[i];
        reached.push_back(windows[children.root(edge.a)] | windows[children.root(edge.b)]);
    }
    auto without_live = children;
    auto without_near = children;
    int seam_rank = 0, rank_without_live = 0, rank_without_near = 0;
    Seam result;
    result.ports = static_cast<int>(opened.size());
    for (std::size_t k = 0; k < opened.size(); ++k) {
        const auto& edge = bonds[opened[k]];
        const unsigned mask = reached[k];
        seam_rank += rank_join(children, edge.a, edge.b);
        if (mask) ++result.live_ports;
        else rank_without_live += rank_join(without_live, edge.a, edge.b);
        if (edge.near_window) ++result.near_ports;
        else rank_without_near += rank_join(without_near, edge.a, edge.b);
        result.changed_ports += (mask != 0) != edge.near_window;
        for (int w = 0; w < 4; ++w) result.live_ports_by_window[w] += (mask >> w) & 1U;
    }
    // Projection of the cycle space onto marked seam coordinates:
    // nullity(all edges) minus nullity(after removing marked edges).
    result.rank = {result.live_ports - seam_rank + rank_without_live,
                   result.near_ports - seam_rank + rank_without_near,
                   result.ports - seam_rank};
    if (result.rank[live] < 0 || result.rank[near] < 0 ||
        result.rank[live] > result.rank[all] || result.rank[near] > result.rank[all])
        throw std::logic_error("invalid projected cycle rank");
    return result;
}

struct Trial {
    std::array<Seam, levels> seam{};
    double x = 0;
};

class Environment {
public:
    Environment(const Layout& layout, const std::array<Chain, 4>& chains)
        : g(layout.g), amplitudes(g.volume), windows(4*g.volume) {
        std::vector<Spin> signs(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitudes[i][c] = std::abs(signs[i][c]);
        }
        for (int w = 0; w < 4; ++w) {
            for (const auto entry : g.windows[w]) {
                for (int c = 0; c < 4; ++c) {
                    if (amplitudes[entry.site][c]) window_seeds.emplace_back(c*g.volume+entry.site, 1U << w);
                }
            }
        }
        for (const auto& e : layout.bonds) {
            for (int c = 0; c < 4; ++c) {
                const int product = signs[e.a][c]*signs[e.b][c];
                if (product <= 0) continue;
                const double probability = -std::expm1(-2*beta*product);
                edges.push_back({e.a, e.b, c, 0, probability, true});
                bonds.push_back({c*g.volume+e.a, c*g.volume+e.b, probability, e.level, e.near_window});
            }
        }
        open.resize(bonds.size());
    }

    Trial proposal(std::mt19937_64& rng) {
        Dsu children(4*g.volume);
        for (auto& group : seam_edges) group.clear();
        for (int i = 0; i < static_cast<int>(bonds.size()); ++i) {
            const auto& e = bonds[i];
            open[i] = uniform(rng) < e.acceptance;
            if (!open[i]) continue;
            if (e.level < 0) children.join(e.a, e.b);
            else seam_edges[e.level].push_back(i);
        }
        Trial trial;
        for (int j = 0; j < levels; ++j)
            trial.seam[j] = measure_seam(children, bonds, seam_edges[j], window_seeds, windows, reached);
        return trial;
    }

    double witness() const { return contact(g, amplitudes, edges, open); }

private:
    const Geometry& g;
    std::vector<Spin> amplitudes;
    std::vector<std::pair<int, unsigned>> window_seeds;
    std::vector<ColoredEdge> edges;
    std::vector<Bond> bonds;
    std::vector<std::uint8_t> open;
    std::array<std::vector<int>, levels> seam_edges;
    std::vector<unsigned> windows, reached;
};

bool bit(const Trial& trial, int level, Mode mode, const Threshold& threshold) {
    return trial.seam[level].rank[mode] >= threshold[level][mode];
}

double selection(bool a, bool b, int direction) {
    return 0.5 + 0.25*direction*(int(a)-int(b));
}

struct PairScore {
    double p = 0, source_mass = 0, matched_mass = 0, x = 0, split = 0;

    void add(const Trial& a, const Trial& b, int level, Mode mode, const Threshold& threshold, double weight) {
        const double ia = bit(a, level, mode, threshold), ib = bit(b, level, mode, threshold);
        p += weight*(ia+ib)/2;
        source_mass += weight*(a.x*ia+b.x*ib)/2;
        matched_mass += weight*(a.x*ib+b.x*ia)/2;
        x += weight*(a.x+b.x)/2;
        split += weight*(ia != ib);
    }

    void write(double* row) const {
        row[0] = p;
        row[1] = source_mass;
        row[2] = matched_mass;
        row[3] = x;
        row[4] = split;
    }

    double gain(int direction) const { return (source_mass-matched_mass)*direction/2; }
};

void score_path(const std::array<Trial,4>& draws, Mode mode, const std::array<int,2>& direction,
                const Threshold& threshold, const std::array<double,3>& coin, double* row) {
    PairScore first;
    first.add(draws[0], draws[1], 0, mode, threshold, 0.5);
    first.add(draws[2], draws[3], 0, mode, threshold, 0.5);
    const auto lower_choice = [&](int h) {
        return std::array{selection(bit(draws[0],0,mode,threshold),bit(draws[1],0,mode,threshold),h),
                          selection(bit(draws[2],0,mode,threshold),bit(draws[3],0,mode,threshold),h)};
    };
    const auto score_root = [&](const std::array<double, 2>& choice) {
        PairScore root;
        for (int a = 0; a < 2; ++a) {
            for (int b = 0; b < 2; ++b) {
                const double weight_a = a ? 1-choice[0] : choice[0];
                const double weight_b = b ? 1-choice[1] : choice[1];
                root.add(draws[a], draws[2+b], 1, mode, threshold, weight_a*weight_b);
            }
        }
        return root;
    };
    const auto lower = lower_choice(direction[0]);
    const auto root = score_root(lower);
    const auto alternate_root = score_root(lower_choice(-direction[0]));
    const int left = coin[0] < lower[0] ? 0 : 1;
    const int right = coin[1] < lower[1] ? 2 : 3;
    const int fair_left = coin[0] < 0.5 ? 0 : 1;
    const int fair_right = coin[1] < 0.5 ? 2 : 3;
    const double root_choice = selection(bit(draws[left],1,mode,threshold),bit(draws[right],1,mode,threshold),direction[1]);
    const int chosen = coin[2] < root_choice ? left : right;
    const int fair_chosen = coin[2] < 0.5 ? fair_left : fair_right;

    row[0] = first.x;
    row[1] = root.x;
    row[2] = root.x + root.gain(direction[1]);
    row[3] = alternate_root.x + alternate_root.gain(-direction[1]);
    row[4] = draws[fair_chosen].x;
    row[5] = (draws[fair_left].x+draws[fair_right].x)/2;
    row[6] = (draws[left].x+draws[right].x)/2;
    row[7] = draws[chosen].x;
    row[8] = chosen != fair_chosen;
    row[9] = (left != fair_left) + (right != fair_right);
    row[9] /= 2;
    row[10] = (coin[2] < root_choice) != (coin[2] < 0.5);
    first.write(row+11);
    root.write(row+16);
    alternate_root.write(row+21);
    row[26] = threshold[0][mode];
    row[27] = threshold[1][mode];
    for (const auto& draw : draws) {
        row[28] += draw.seam[0].rank[mode]/4.;
        row[29] += draw.seam[1].rank[mode]/4.;
    }
    row[30] = (draws[left].seam[0].rank[mode]+draws[right].seam[0].rank[mode])/2.;
    row[31] = draws[chosen].seam[1].rank[mode];
    row[32] = draws[chosen].x != draws[fair_chosen].x;
    row[33] = bit(draws[chosen], 0, mode, threshold);
    if (std::abs(root.x - first.x - first.gain(direction[0])) > 1e-12)
        throw std::logic_error("root failed to retain the selected fine witness");
}

class Runner {
public:
    Runner(const Layout& layout, const std::array<Word,7>& seed,
           const std::array<std::array<int,2>,arms>& direction)
        : layout(layout), threshold_rng(seed[4]), production_rng(seed[5]), selection_rng(seed[6]), direction(direction) {}

    Row run(const std::array<Chain,4>& chains) {
        Environment env(layout, chains);
        Threshold threshold{};
        std::array<std::array<std::array<int, probes>, reports>, levels> pilot{};
        for (int i = 0; i < probes; ++i) {
            const auto proposal = env.proposal(threshold_rng);
            for (int j = 0; j < levels; ++j)
                for (int k = 0; k < reports; ++k) pilot[j][k][i] = proposal.seam[j].rank[k];
        }
        for (int j = 0; j < levels; ++j) {
            for (int k = 0; k < reports; ++k) {
                auto& counts = pilot[j][k];
                std::sort(counts.begin(), counts.end());
                threshold[j][k] = std::max(1, counts[probes/2]);
            }
        }
        Row row{};
        std::array<std::array<Trial, 4>, arms> draws{};
        std::array<int, arms> filled{};
        for (int i = 0; filled[0] < 4 || filled[1] < 4; ++i) {
            if (i > 2048) throw std::runtime_error("initial deficit rejection exceeded 2048 attempts");
            auto proposal = env.proposal(production_rng);
            const auto u = uniform(production_rng);
            bool read = i == 0;
            std::array<bool, arms> accepted{};
            for (int m = 0; m < arms; ++m) {
                if (filled[m] == 4) continue;
                const Mode mode = arm_mode[m];
                const int deficit = int(bit(proposal,0,mode,threshold))+int(bit(proposal,1,mode,threshold));
                accepted[m] = u < std::ldexp(1.0, -deficit);
                read |= accepted[m];
            }
            if (read) proposal.x = env.witness();
            if (i == 0) {
                row[0] = proposal.x;
                for (int j = 0; j < levels; ++j) {
                    const auto& seam = proposal.seam[j];
                    auto* field = row.data()+2+j*native_fields;
                    field[0] = seam.rank[live];
                    field[1] = seam.rank[near];
                    field[2] = seam.rank[all];
                    field[3] = seam.live_ports;
                    field[4] = seam.near_ports;
                    field[5] = seam.ports;
                    field[6] = seam.changed_ports;
                    field[7] = seam.rank[live] != seam.rank[near];
                    field[8] = seam.rank[live] != seam.rank[all];
                    field[9] = bit(proposal,j,live,threshold) != bit(proposal,j,near,threshold);
                    field[10] = bit(proposal,j,live,threshold) != bit(proposal,j,all,threshold);
                    for (int w = 0; w < 4; ++w) field[11+w] = seam.live_ports_by_window[w];
                }
            }
            for (int m = 0; m < arms; ++m)
                if (accepted[m]) draws[m][filled[m]++] = proposal;
            ++row[1];
        }
        const std::array coin{uniform(selection_rng),uniform(selection_rng),uniform(selection_rng)};
        for (int m = 0; m < arms; ++m)
            score_path(draws[m], arm_mode[m], direction[m], threshold, coin,
                       row.data()+2+levels*native_fields+m*arm_fields);
        return row;
    }

private:
    const Layout& layout;
    std::mt19937_64 threshold_rng, production_rng, selection_rng;
    std::array<std::array<int,2>,arms> direction;
};

void self_test() {
    // Two child edges make a rectangular cycle across two seam edges.
    // An extra edge inside the first child brings the window to its port.
    const std::vector<Bond> seam{{0,2,1,0,true},{1,3,1,0,false}};
    const std::vector<std::pair<int,unsigned>> seed{{4,1}};
    std::vector<unsigned> windows(5), reached;
    std::array<Seam,32> report{};
    for (unsigned mask = 0; mask < report.size(); ++mask) {
        Dsu dsu(5);
        if (mask & 1) dsu.join(0,1);
        if (mask & 2) dsu.join(2,3);
        if (mask & 4) dsu.join(0,4);
        std::vector<int> opened;
        if (mask & 8) opened.push_back(0);
        if (mask & 16) opened.push_back(1);
        report[mask] = measure_seam(dsu,seam,opened,seed,windows,reached);
        const bool cycle = (mask & 27) == 27;
        if (report[mask].rank[live] != (cycle && (mask & 4)) ||
            report[mask].rank[near] != cycle || report[mask].rank[all] != cycle)
            throw std::logic_error("live marked cycle disagrees with exhaustive rectangle");
        for (unsigned e = 1; e <= 16; e <<= 1)
            if ((mask & e) && report[mask^e].rank[live] > report[mask].rank[live])
                throw std::logic_error("live marked cycle failed sample monotonicity");
    }
}

} // namespace live_port

int main(int argc, char** argv) {
    using namespace live_port;
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            live_port::self_test();
            return 0;
        }
        if (argc != 17) throw std::invalid_argument("expected side boundary burn kept output four directions seven seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        const std::string_view boundary(argv[2]);
        if ((side != 8 && side != 16 && side != 32) || (boundary != "torus" && boundary != "free") || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid run parameters");
        std::array<std::array<int,2>,arms> direction{};
        for (int m = 0; m < arms; ++m) {
            for (int j = 0; j < levels; ++j) {
                const int h = std::stoi(argv[6+2*m+j]);
                if (h != -1 && h != 1) throw std::invalid_argument("directions must be +1 or -1");
                direction[m][j] = h;
            }
        }
        std::array<Word,7> seeds{};
        for (int i = 0; i < 7; ++i) seeds[i] = std::stoull(argv[10+i]);
        const Layout layout(side,boundary == "torus");
        const auto& g = layout.g;
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        Runner runner(layout,seeds,direction);
        std::ofstream output(argv[5],std::ios::binary);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const auto row = runner.run(chains);
            output.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

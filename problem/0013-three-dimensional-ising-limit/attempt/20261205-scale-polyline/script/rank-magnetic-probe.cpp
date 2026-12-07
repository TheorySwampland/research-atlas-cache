// Exact four-window mass against root reports at the same amplitude.
#include "rank-magnetic-probe-tree.inc"

namespace magnetic_probe {

constexpr int orbit_size = 16;
constexpr int reports = 3;
constexpr int categories = 8;
constexpr int fields = 11 + 3*categories;
using Masses = std::array<double, orbit_size>;
using RowData = std::array<double, fields>;

struct WindowEntry {
    int member;
    int window;
    double weight;
};

class WindowOrbit {
public:
    explicit WindowOrbit(const Geometry& geometry) : lattice(geometry), at_site(geometry.volume) {
        for (int orbit = 0; orbit < orbit_size; ++orbit) {
            for (int w = 0; w < 4; ++w) {
                for (const Entry& entry : lattice.windows[w]) {
                    auto p = lattice.coordinate(entry.site);
                    if (orbit & 8) p[0] = (p[0] + lattice.side/2) % lattice.side;
                    for (int axis = 0; axis < 3; ++axis) {
                        if (orbit & (1 << axis)) {
                            const int half = lattice.side/2;
                            p[axis] = p[axis]/half*half + (half-1-p[axis]%half);
                        }
                    }
                    const int id = (p[0]*lattice.side+p[1])*lattice.side+p[2];
                    at_site[id].push_back({orbit, w, entry.weight});
                }
            }
        }
    }

    Masses read(const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges,
                const std::vector<int>& open, const std::vector<int>& corners) const {
        const int volume = lattice.volume;
        Dsu cluster(4*volume);
        for (const int i : open) {
            const auto& e = edges[i];
            cluster.join(e.color*volume+e.a, e.color*volume+e.b);
        }
        Relations relations(4*volume);
        for (const int v : corners) {
            relations.add({cluster.root(v), cluster.root(volume+v), cluster.root(2*volume+v),
                           cluster.root(3*volume+v)});
        }
        struct MagneticComponent {
            std::array<std::array<double, 4>, orbit_size> mass{};
            std::array<unsigned, orbit_size> occupied{};
            Sparse signature;
            Word hash = 0;
        };
        std::array<std::vector<MagneticComponent>, 4> components;
        std::vector<int> lookup(4*volume, -1);
        for (int c = 0; c < 4; ++c) {
            for (int site = 0; site < volume; ++site) {
                if (at_site[site].empty() || !amplitude[site][c]) continue;
                const int root = cluster.root(c*volume+site);
                if (!relations.active(root)) continue;
                if (lookup[root] < 0) {
                    lookup[root] = static_cast<int>(components[c].size());
                    auto& component = components[c].emplace_back();
                    component.signature = relations.signature(root);
                    for (const int k : component.signature) component.hash ^= hash_var(k);
                }
                auto& component = components[c][lookup[root]];
                for (const auto& entry : at_site[site]) {
                    component.mass[entry.member][entry.window] += entry.weight*amplitude[site][c];
                    component.occupied[entry.member] |= 1u << entry.window;
                }
            }
            if (components[c].empty()) return {};
        }
        using Pair = std::pair<const MagneticComponent*, const MagneticComponent*>;
        std::unordered_multimap<Word, Pair> pairs;
        pairs.reserve(components[0].size()*components[1].size());
        for (const auto& a : components[0]) {
            for (const auto& b : components[1]) pairs.emplace(a.hash^b.hash, Pair{&a, &b});
        }
        Masses masses{};
        for (const auto& c : components[2]) {
            for (const auto& d : components[3]) {
                const auto [first, last] = pairs.equal_range(c.hash^d.hash);
                if (first == last) continue;
                const auto right = difference(c.signature, d.signature);
                for (auto it = first; it != last; ++it) {
                    const auto& a = *it->second.first;
                    const auto& b = *it->second.second;
                    if (right != difference(a.signature, b.signature)) continue;
                    for (int orbit = 0; orbit < orbit_size; ++orbit) {
                        if ((a.occupied[orbit] | b.occupied[orbit] |
                             c.occupied[orbit] | d.occupied[orbit]) != 15) continue;
                        const auto& aa = a.mass[orbit];
                        const auto& bb = b.mass[orbit];
                        const auto& cc = c.mass[orbit];
                        const auto& dd = d.mass[orbit];
                        for (int i = 0; i < 4; ++i) {
                            for (int j = 0; j < 4; ++j) {
                                if (i == j || aa[i] == 0 || bb[j] == 0) continue;
                                const unsigned rest = 15 ^ (1u << i) ^ (1u << j);
                                const int k = std::countr_zero(rest), l = std::countr_zero(rest & (rest-1));
                                masses[orbit] += aa[i]*bb[j]*(cc[k]*dd[l] + cc[l]*dd[k]);
                            }
                        }
                    }
                }
            }
        }
        for (auto& value : masses) value /= 24;
        return masses;
    }

private:
    const Geometry& lattice;
    std::vector<std::vector<WindowEntry>> at_site;
};

class RootMasks {
public:
    RootMasks(const Geometry& g, const std::vector<ColoredEdge>& edges, const std::vector<int>& corners)
        : edges(edges), corners(corners), rank(g.volume), edge_group(edges.size()) {
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const int a = tile(g, edges[i].a, g.side/2);
            const int b = tile(g, edges[i].b, g.side/2);
            edge_group[i] = a == b ? std::popcount(unsigned(a))%2 : 2;
        }
    }

    std::array<int, reports> duplicates(const Draw& draw, int depth) {
        std::array<std::vector<int>, 2> subset;
        for (const int i : draw.edges) {
            const int group = edge_group[i];
            if (group != 1) subset[0].push_back(i);
            if (group != 0) subset[1].push_back(i);
        }
        std::array<int, reports> d{draw.duplicates[depth], draw.probe_root_ranks[2], draw.probe_root_ranks[2]};
        for (int k = 0; k < 2; ++k) {
            d[k+1] += draw.probe_root_ranks[k] - rank.measure(edges, subset[k], corners);
            if (d[k+1] < 0 || d[k+1] > d[0]) throw std::logic_error("root subset kernel exceeds full kernel");
        }
        if (d[1]+d[2] > d[0]) throw std::logic_error("disjoint child masks violate kernel dimension bound");
        return d;
    }

private:
    const std::vector<ColoredEdge>& edges;
    const std::vector<int>& corners;
    ContractedRank rank;
    std::vector<int> edge_group;
};

struct Proposal {
    Masses x;
    unsigned report;
    int duplicate;
};

unsigned orient_report(unsigned report, int orbit) {
    if (orbit < 8) return report;
    return (report & 1) | ((report & 2) << 1) | ((report & 4) >> 1);
}

class Trial {
public:
    Trial(const Geometry& g, Word calibration_seed, Word proposal_seed, int proposals)
        : g(g), windows(g), calibration(calibration_seed), rng(proposal_seed), proposal_count(proposals) {}

    RowData run(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto p = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(p[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g, amplitude);
        const int depth = std::countr_zero(unsigned(g.side));
        RankTree tree(g, amplitude, edges);
        RootMasks masks(g, edges, corners);
        std::array<int, max_depth+1> threshold{}, probe{};
        const auto frozen = tree.freeze_median(calibration, threshold, probe);
        Work work;
        const int ncal = g.side == 8 ? 5 : 3;
        std::array<std::array<int, 5>, 2> calibration_d{};
        for (int i = 0; i < ncal; ++i) {
            const auto d = masks.duplicates(tree.propose_root(frozen, calibration, work), depth);
            for (int j = 0; j < 2; ++j) calibration_d[j][i] = d[j+1];
        }
        std::array<int, reports> cut{frozen.back(), 0, 0};
        for (int j = 0; j < 2; ++j) {
            std::sort(calibration_d[j].begin(), calibration_d[j].begin()+ncal);
            cut[j+1] = std::max(1, calibration_d[j][ncal/2]);
        }
        std::vector<Proposal> batch;
        batch.reserve(proposal_count);
        for (int j = 0; j < proposal_count; ++j) {
            const auto graph = tree.propose_root(frozen, rng, work);
            const auto d = masks.duplicates(graph, depth);
            unsigned report = 0;
            for (int k = 0; k < reports; ++k) report |= unsigned(d[k] >= cut[k]) << k;
            const auto masses = windows.read(amplitude, edges, graph.edges, corners);
            if (samples < 4) {
                std::vector<std::uint8_t> open(edges.size(), 0);
                for (const int i : graph.edges) open[i] = 1;
                if (std::abs(masses[0] - contact(g, amplitude, edges, open)) > 1e-12) {
                    throw std::logic_error("orbit reader differs from established magnetic reader");
                }
            }
            batch.push_back({masses, report, d[0]});
        }
        ++samples;
        return aggregate(batch, cut, tree.max_horizon);
    }

private:
    const Geometry& g;
    WindowOrbit windows;
    std::mt19937_64 calibration, rng;
    int proposal_count, samples = 0;

    static RowData aggregate(const std::vector<Proposal>& batch, const std::array<int, reports>& cut, int horizon) {
        RowData out{};
        const double n = batch.size();
        out[6] = horizon;
        for (int j = 0; j < reports; ++j) out[7+j] = cut[j];
        std::array<int, categories> count{};
        for (const auto& proposal : batch) {
            double mean = 0;
            for (const double x : proposal.x) mean += x/orbit_size;
            out[0] += mean/n;
            out[1] += mean*mean/n;
            out[2] += (mean > 0)/n;
            out[3] += proposal.x[0]/n;
            out[4] += proposal.x[0]*proposal.x[0]/n;
            out[5] += (proposal.x[0] > 0)/n;
            out[10] += proposal.duplicate/n;
            ++count[proposal.report];
        }
        for (const auto& proposal : batch) {
            for (int orbit = 0; orbit < orbit_size; ++orbit) {
                const auto own = orient_report(proposal.report, orbit);
                const double x = proposal.x[orbit];
                out[11+own] += 1/(n*orbit_size);
                out[11+categories+own] += x/(n*orbit_size);
                for (unsigned label = 0; label < categories; ++label) {
                    const auto other = count[label] - int(label == proposal.report);
                    const auto bin = orient_report(label, orbit);
                    out[11+2*categories+bin] += x*other/(n*(n-1)*orbit_size);
                }
            }
        }
        return out;
    }
};

} // namespace magnetic_probe

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            return 0;
        }
        if (argc != 12) throw std::invalid_argument("expected L, six seeds, burn, length, proposals, output");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16) throw std::invalid_argument("unsupported side length");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[2+i]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), kept = std::stoi(argv[9]), batch = std::stoi(argv[10]);
        if (burn < 0 || kept < 1 || batch < 2) throw std::invalid_argument("invalid sample length or proposal count");
        magnetic_probe::Trial trial(g, seeds[4], seeds[5], batch);
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.run(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

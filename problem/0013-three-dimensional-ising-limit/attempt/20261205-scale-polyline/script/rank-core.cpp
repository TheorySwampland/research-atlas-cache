// Independent full width-four FK law under the original fixed amplitudes.
// The runner imports the previous sparse-rank implementation without its CLI.
#include "rank-core-quantile.inc"

namespace core_experiment {

constexpr int core_count = 64, parent_count = 8;

enum Column {
    zero_w, saturated_w, median_w, raw_d8, raw_d16, final_d16, threshold8, threshold16, root_overlap_switch,
    saturated_ever_off, root_median_active, median_first, width_four_calls, width_four_sweeps,
    width_four_queries, width_four_max_past, interface_calls, interface_max_past, sparse_calls, num_columns
};
using Sample = std::array<double, num_columns>;

template<unsigned words> class FullHeatBath {
public:
    using E = LocalEdge<words>;
    explicit FullHeatBath(const std::vector<ColoredEdge>& physical) : physical(physical) {}

    int draw(const std::vector<E>& local, std::mt19937_64& rng, std::vector<int>& selected) {
        if (local.empty()) return 0;
        ++calls;
        const int m = static_cast<int>(local.size());
        uniforms.clear();
        low.resize(m);
        high.resize(m);
        for (int horizon = 1; horizon <= 256; horizon *= 2) {
            const int old_size = static_cast<int>(uniforms.size());
            uniforms.resize(horizon*m);
            for (int k = old_size; k < horizon*m; ++k) uniforms[k] = uniform(rng);
            std::fill(low.begin(), low.end(), 0);
            std::fill(high.begin(), high.end(), 1);
            for (int t = horizon-1; t >= 0; --t) {
                sweep(local, low, t*m);
                sweep(local, high, t*m);
            }
            if (low != high) continue;
            max_past = std::max(max_past, horizon);
            rank.clear();
            int value = 0;
            for (int i = 0; i < m; ++i) {
                if (!low[i]) continue;
                value += rank.insert(local[i].relation);
                selected.push_back(local[i].index);
            }
            return value;
        }
        throw std::runtime_error("full heat-bath CFTP did not coalesce within 256 sweeps");
    }

    int calls = 0, sweeps = 0, queries = 0, max_past = 0;

private:
    const std::vector<ColoredEdge>& physical;
    std::vector<std::uint8_t> low, high;
    std::vector<double> uniforms;
    Rank<words> rank;

    bool dependent(const std::vector<E>& local, const std::vector<std::uint8_t>& state, int skip) {
        ++queries;
        rank.clear();
        for (int k = 0; k < static_cast<int>(local.size()); ++k) {
            if (k != skip && state[k]) rank.insert(local[k].relation);
        }
        return !rank.insert(local[skip].relation);
    }

    void sweep(const std::vector<E>& local, std::vector<std::uint8_t>& state, int start) {
        ++sweeps;
        for (int k = 0; k < static_cast<int>(local.size()); ++k) {
            const auto& e = physical[local[k].index];
            const double u = uniforms[start+k];
            state[k] = u < e.lo || (u < e.hi && dependent(local, state, k));
        }
    }
};

void full_core_self_test() {
    std::vector<ColoredEdge> physical;
    std::vector<LocalEdge<4>> local;
    for (int c = 0; c < 4; ++c) {
        physical.push_back({0, 1, c, 1.0/3, 0.5, false});
        Row<4> row{};
        add_endpoint<4>(row, 0, c, true);
        add_endpoint<4>(row, 1, c, true);
        local.push_back({c, row});
    }
    // Four equal fugacities w=1, with rank loss only when all four
    // colors open. The full-support probability is exactly 1/41.
    std::mt19937_64 rng(0x6a132d);
    FullHeatBath<4> sampler(physical);
    int full = 0;
    std::vector<int> chosen;
    for (int i = 0; i < 16000; ++i) {
        chosen.clear();
        const int rank = sampler.draw(local, rng, chosen);
        full += chosen.size() == 4;
        if (rank != std::min(3, static_cast<int>(chosen.size()))) {
            throw std::logic_error("width-four CFTP toy returned an incorrect rank");
        }
    }
    if (std::abs(full/16000.0 - 1.0/41) > 0.006) {
        throw std::logic_error("width-four CFTP toy disagreed with exact two-corner law");
    }
}

struct Seam {
    std::vector<int> crossing;
    std::vector<Component> components;
    std::vector<int> corners;
};

class CoreTree {
public:
    CoreTree(const Geometry& g, const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges)
        : amplitude(amplitude), edges(edges), full_core(edges), exact_seam(edges), sparse(g.volume) {
        for (int site = 0; site < g.volume; ++site) {
            if (amplitude[site][0] != 1) continue;
            seams[tile(g, site, 8)].corners.push_back(site);
            seams.back().corners.push_back(site);
        }
        std::vector<int> local(g.volume);
        for (int site = 0; site < g.volume; ++site) {
            const auto [x, y, z] = g.coordinate(site);
            local[site] = 16*(x%4)+4*(y%4)+z%4;
        }
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const auto& e = edges[i];
            const int child = tile(g, e.a, 4);
            if (child == tile(g, e.b, 4)) {
                Row<4> relation{};
                add_endpoint<4>(relation, local[e.a], e.color, amplitude[e.a][0] == 1);
                add_endpoint<4>(relation, local[e.b], e.color, amplitude[e.b][0] == 1);
                cores[child].push_back({i, relation});
            } else {
                const int parent = tile(g, e.a, 8);
                seams[parent == tile(g, e.b, 8) ? parent : parent_count].crossing.push_back(i);
            }
        }
        std::fill(local.begin(), local.end(), -1);
        std::size_t counted_edges = 0;
        for (const auto& core : cores) counted_edges += core.size();
        for (auto& seam : seams) {
            components(seam, local);
            counted_edges += seam.crossing.size();
        }
        if (counted_edges != edges.size()) throw std::logic_error("edge assignment did not partition the torus");
    }

    std::array<int, parent_count+1> freeze(std::mt19937_64& rng, bool only_root) {
        std::array<int, parent_count+1> caps{};
        for (int i = only_root ? parent_count : 0; i <= parent_count; ++i) {
            std::array<int, 3> loss{};
            for (auto& x : loss) x = propose(i, caps, rng).duplicates[i == parent_count ? 4 : 3];
            std::sort(loss.begin(), loss.end());
            caps[i] = std::max(1, loss[1]);
        }
        return caps;
    }

    Draw propose(int level_id, const std::array<int, parent_count+1>& caps, std::mt19937_64& rng) {
        Draw result;
        int separate = 0;
        const auto add = [&](const Draw& child) {
            separate += child.rank;
            result.duplicates[3] += child.duplicates[3];
            result.edges.insert(result.edges.end(), child.edges.begin(), child.edges.end());
        };
        if (level_id == parent_count) {
            for (int i = 0; i < parent_count; ++i) add(accept(i, caps, rng));
        } else {
            const int x = level_id>>2, y = (level_id>>1)&1, z = level_id&1;
            for (int i = 0; i < 8; ++i) {
                const int j = 16*(2*x+(i>>2))+4*(2*y+((i>>1)&1))+2*z+(i&1);
                separate += full_core.draw(cores[j], rng, result.edges);
            }
        }
        auto& seam = seams[level_id];
        for (const auto& component : seam.components) {
            if (!component.independent) {
                separate += exact_seam.draw(component.rows, rng, result.edges);
                continue;
            }
            ++independent_interface_calls;
            for (const auto& row : component.rows) {
                if (uniform(rng) >= edges[row.index].lo) continue;
                result.edges.push_back(row.index);
                ++separate;
            }
        }
        result.rank = sparse.measure(edges, result.edges, seam.corners);
        const int d = separate-result.rank;
        if (d < 0) throw std::logic_error("negative overlap rank from exact width-four laws");
        result.duplicates[level_id == parent_count ? 4 : 3] = d;
        return result;
    }

    void stats(Sample& r) const {
        r[width_four_calls] = full_core.calls;
        r[width_four_sweeps] = full_core.sweeps;
        r[width_four_queries] = full_core.queries;
        r[width_four_max_past] = full_core.max_past;
        r[interface_calls] = exact_seam.calls+independent_interface_calls;
        r[interface_max_past] = exact_seam.max_past;
        r[sparse_calls] = sparse.calls;
    }

private:
    const std::vector<Spin>& amplitude;
    const std::vector<ColoredEdge>& edges;
    std::array<std::vector<LocalEdge<4>>, core_count> cores;
    std::array<Seam, parent_count+1> seams;
    FullHeatBath<4> full_core;
    FullHeatBath<1> exact_seam;
    ContractedRank sparse;
    int independent_interface_calls = 0;

    Draw accept(int id, const std::array<int, parent_count+1>& caps, std::mt19937_64& rng) {
        for (int trial = 0; trial < 1024; ++trial) {
            auto p = propose(id, caps, rng);
            if (caps[id] == 0 || p.duplicates[3] >= caps[id] || (rng() & 1) == 0) return p;
        }
        throw std::runtime_error("width-eight acceptance did not complete");
    }

    void components(Seam& seam, std::vector<int>& local) {
        std::vector<int> vertices;
        for (const int i : seam.crossing) {
            for (const int v : {edges[i].a, edges[i].b}) {
                if (local[v] >= 0) continue;
                local[v] = static_cast<int>(vertices.size());
                vertices.push_back(v);
            }
        }
        Dsu connected(static_cast<int>(vertices.size()));
        for (const int i : seam.crossing) connected.join(local[edges[i].a], local[edges[i].b]);
        std::vector<int> group(vertices.size(), -1), slot(vertices.size(), -1), size(vertices.size());
        for (const int i : seam.crossing) {
            const auto& e = edges[i];
            const int root = connected.root(local[e.a]);
            if (group[root] < 0) {
                group[root] = static_cast<int>(seam.components.size());
                seam.components.emplace_back();
            }
            for (const int v : {e.a, e.b}) {
                if (slot[local[v]] < 0) slot[local[v]] = size[root]++;
            }
            if (size[root] > 8) throw std::logic_error("interface component larger than eight sites");
            Row<1> row{};
            add_endpoint<1>(row, slot[local[e.a]], e.color, amplitude[e.a][0] == 1);
            add_endpoint<1>(row, slot[local[e.b]], e.color, amplitude[e.b][0] == 1);
            seam.components[group[root]].rows.push_back({i, row});
        }
        for (const int v : vertices) local[v] = -1;
        Rank<1> rank;
        for (auto& component : seam.components) {
            rank.clear();
            component.independent = true;
            for (const auto& e : component.rows) {
                if (!rank.insert(e.relation)) component.independent = false;
            }
        }
    }
};

class Pilot {
public:
    Pilot(const Geometry& g, Word calibration_seed, Word production_seed, bool only_root)
        : g(g), calibration(calibration_seed), production(production_seed), only_root(only_root) {}

    Sample measure(const std::array<Chain, 4>& chain) {
        std::vector<Spin> amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            const auto r = transform({chain[0].spin[i], chain[1].spin[i], chain[2].spin[i], chain[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(r[c]);
        }
        const auto edges = eligible(g, amplitude);
        CoreTree tree(g, amplitude, edges);
        const auto caps = tree.freeze(calibration, only_root);
        Sample result{};
        for (int i = 0; i < parent_count; ++i) result[threshold8] += caps[i]/8.0;
        result[threshold16] = caps.back();
        const auto mark = [&](const Draw& draw) {
            std::vector<std::uint8_t> open(edges.size());
            for (const int i : draw.edges) {
                if (open[i]) throw std::logic_error("repeated eligible bond in a full-core root proposal");
                open[i] = 1;
            }
            return contact(g, amplitude, edges, open);
        };
        bool saturated_done = false, median_done = false;
        bool first_median_bit = false;
        for (int i = 1; i <= 1024 && (i <= 2 || !median_done || !saturated_done); ++i) {
            const auto p = tree.propose(parent_count, caps, production);
            const bool saturated_bit = p.duplicates[4] > 0;
            const bool median_bit = p.duplicates[4] >= caps.back();
            const bool half = (production() & 1) == 0;
            double w = -1;
            if (i == 1) {
                w = mark(p);
                result[zero_w] = w;
                result[raw_d8] = p.duplicates[3]/8.0;
                result[raw_d16] = p.duplicates[4];
                result[saturated_ever_off] = !saturated_bit;
                result[root_median_active] = median_bit;
                first_median_bit = median_bit;
            }
            if (i == 2) result[root_overlap_switch] = median_bit != first_median_bit;
            if (!saturated_done && (saturated_bit || half)) {
                if (w < 0) w = mark(p);
                result[saturated_w] = w;
                saturated_done = true;
            }
            if (!median_done && (median_bit || half)) {
                if (w < 0) w = mark(p);
                result[median_w] = w;
                result[final_d16] = p.duplicates[4];
                result[median_first] = i == 1;
                median_done = true;
            }
        }
        if (!median_done || !saturated_done) throw std::runtime_error("root acceptance did not complete");
        tree.stats(result);
        return result;
    }

private:
    const Geometry& g;
    std::mt19937_64 calibration, production;
    bool only_root;
};

} // namespace core_experiment

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            core_experiment::full_core_self_test();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected mode four native seeds two sampler seeds burn kept output");
        const std::string_view mode(argv[1]);
        if (mode != "both" && mode != "root") throw std::invalid_argument("invalid stage mode");
        const Geometry g(16, true);
        std::array<Chain, 4> chains{Chain(g, std::stoull(argv[2])), Chain(g, std::stoull(argv[3])),
                                   Chain(g, std::stoull(argv[4])), Chain(g, std::stoull(argv[5]))};
        core_experiment::Pilot pilot(g, std::stoull(argv[6]), std::stoull(argv[7]), mode == "root");
        const int burn = std::stoi(argv[8]), kept = std::stoi(argv[9]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid replica length");
        std::ofstream output(argv[10], std::ios::binary);
        output.exceptions(std::ios::badbit | std::ios::failbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = pilot.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

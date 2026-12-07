// Terminal-active rank and independent rank noise at a cut root.
#include "rank-active-kernel-orbit.inc"
#include "rank-active-kernel-core.inc"

namespace active_kernel {

constexpr int reports = 3;
constexpr int fields = 37;
using Sample = std::array<double, fields>;
using Ranks = std::array<int, reports>;

std::vector<bool> window_sites(const Geometry& g, bool use_orbit) {
    std::vector<bool> sites(g.volume);
    for (int orbit = 0; orbit < (use_orbit ? magnetic_probe::orbit_size : 1); ++orbit) {
        for (const auto& window : g.windows) {
            for (const auto& entry : window) {
                auto p = g.coordinate(entry.site);
                const int half = g.side/2;
                if (orbit & 8) p[0] = (p[0]+half)%g.side;
                for (int j = 0; j < 3; ++j) {
                    if (orbit & (1 << j)) p[j] = (p[j]/half)*half + (half-1-p[j]%half);
                }
                sites[(p[0]*g.side+p[1])*g.side+p[2]] = true;
            }
        }
    }
    return sites;
}

using SupportRow = std::vector<int>;

// A dependency selects an Eulerian bipartite incidence subgraph. Each
// selected row must have even incidence in every block. The rows with odd
// incidence in at least one block are coloops. Merge all blocks used by each
// remaining row, so the dependency separates over the resulting families.
class SupportBlocks {
public:
    SupportBlocks(int coordinates, const std::vector<SupportRow>& rows, const std::vector<bool>& enabled)
        : adjacency(coordinates+rows.size()),
          discovery(adjacency.size()), low(adjacency.size()), row_block(rows.size(), -1) {
        for (std::size_t i = 0; i < rows.size(); ++i) {
            if (!enabled[i]) continue;
            for (const int col : rows[i]) add_edge(col, coordinates+static_cast<int>(i));
        }
        for (int v = 0; v < static_cast<int>(adjacency.size()); ++v) {
            if (!discovery[v] && !adjacency[v].empty()) dfs(v, -1);
        }
        Dsu family(block_count);
        for (std::size_t i = 0; i < rows.size(); ++i) {
            if (!enabled[i]) continue;
            std::array<int, 4> ids{};
            const auto& neighbours = adjacency[coordinates+i];
            for (std::size_t j = 0; j < neighbours.size(); ++j) ids[j] = block[neighbours[j]];
            std::sort(ids.begin(), ids.begin()+neighbours.size());
            bool viable = true;
            for (std::size_t j = 0; j < neighbours.size(); j += 2) {
                if (ids[j] != ids[j+1]) viable = false;
            }
            if (!viable) continue;
            row_block[i] = ids[0];
            for (std::size_t j = 2; j < neighbours.size(); j += 2) family.join(ids[0], ids[j]);
        }
        for (auto& id : row_block) if (id >= 0) id = family.root(id);
    }

    int family(int row) const { return row_block[row]; }
    int count() const { return block_count; }

private:
    std::vector<std::vector<int>> adjacency;
    std::vector<int> discovery, low, row_block, block, stack;
    std::vector<std::array<int, 2>> endpoints;
    int timer = 0, block_count = 0;

    void add_edge(int a, int b) {
        const int id = static_cast<int>(endpoints.size());
        endpoints.push_back({a, b});
        block.push_back(-1);
        adjacency[a].push_back(id);
        adjacency[b].push_back(id);
    }

    void dfs(int v, int from) {
        low[v] = discovery[v] = ++timer;
        for (const int edge : adjacency[v]) {
            if (edge == from) continue;
            const auto& ends = endpoints[edge];
            const int u = ends[0] == v ? ends[1] : ends[0];
            if (!discovery[u]) {
                stack.push_back(edge);
                dfs(u, edge);
                low[v] = std::min(low[v], low[u]);
                if (low[u] < discovery[v]) continue;
                while (true) {
                    const int member = stack.back();
                    stack.pop_back();
                    block[member] = block_count;
                    if (member == edge) break;
                }
                ++block_count;
            } else if (discovery[u] < discovery[v]) {
                stack.push_back(edge);
                low[v] = std::min(low[v], discovery[u]);
            }
        }
    }
};

SupportBlocks screened_blocks(int coordinates, const std::vector<SupportRow>& rows) {
    std::vector<bool> enabled(rows.size(), true);
    SupportBlocks support(coordinates, rows, enabled);
    // Deleting a proven coloop can reveal additional articulation points.
    // A bounded number of passes only makes the final filter conservative.
    for (int pass = 1; pass < 3; ++pass) {
        bool changed = false;
        for (int i = 0; i < static_cast<int>(rows.size()); ++i) {
            if (!enabled[i] || support.family(i) >= 0) continue;
            enabled[i] = false;
            changed = true;
        }
        if (!changed) break;
        support = SupportBlocks(coordinates, rows, enabled);
    }
    return support;
}

// Exact row-matroid components. A spanning forest gives the basis of all
// weight-two rows (physical bonds and virtual taps). Contract those rows,
// extend the basis with corner rows, then lift each fundamental circuit
// along unique paths in the forest. Fundamental circuits generate exactly
// the matroid component partition.
class FundamentalFamilies {
public:
    FundamentalFamilies(int coordinates, const std::vector<SupportRow>& rows)
        : rows(rows), adjacency(coordinates), root(coordinates, -1), parent(coordinates),
          parent_edge(coordinates, -1), depth(coordinates), order(coordinates), tree_edge(rows.size()),
          stamp(rows.size()), odd(rows.size()), families(static_cast<int>(rows.size())) {
        for (int i = 0; i < static_cast<int>(rows.size()); ++i) {
            if (rows[i].size() != 2) continue;
            adjacency[rows[i][0]].push_back(i);
            adjacency[rows[i][1]].push_back(i);
        }
        std::vector<int> size(coordinates);
        std::vector<int> queue;
        int visit = 0;
        for (int v = 0; v < coordinates; ++v) {
            if (root[v] >= 0) continue;
            root[v] = v;
            parent[v] = v;
            queue.assign(1, v);
            for (std::size_t j = 0; j < queue.size(); ++j) {
                const int a = queue[j];
                order[a] = visit++;
                for (const int edge : adjacency[a]) {
                    const int b = rows[edge][0] ^ rows[edge][1] ^ a;
                    if (root[b] >= 0) continue;
                    tree_edge[edge] = true;
                    root[b] = v;
                    parent[b] = a;
                    parent_edge[b] = edge;
                    depth[b] = depth[a]+1;
                    queue.push_back(b);
                }
            }
            size[v] = static_cast<int>(queue.size());
        }
        for (int i = 0; i < static_cast<int>(rows.size()); ++i) {
            if (rows[i].size() == 2 && !tree_edge[i]) {
                path(rows[i][0], rows[i][1], [&](int e) { families.join(i, e); });
            }
        }
        std::vector<int> roots;
        for (int v = 0; v < coordinates; ++v) if (size[v] > 0) roots.push_back(v);
        std::sort(roots.begin(), roots.end(), [&](int a, int b) { return size[a] < size[b]; });
        std::vector<int> column(coordinates);
        for (int i = 0; i < static_cast<int>(roots.size()); ++i) column[roots[i]] = i;
        std::vector<Sparse> pivot(roots.size()), provenance(roots.size());
        for (int i = 0; i < static_cast<int>(rows.size()); ++i) {
            if (rows[i].size() == 2) continue;
            Sparse reduced, proof{i};
            for (const int v : rows[i]) reduced = difference(reduced, {column[root[v]]});
            while (!reduced.empty()) {
                const int lead = reduced.front();
                if (pivot[lead].empty()) break;
                reduced = difference(reduced, pivot[lead]);
                proof = difference(proof, provenance[lead]);
            }
            if (reduced.empty()) {
                lift(i, proof);
            } else {
                const int lead = reduced.front();
                pivot[lead] = std::move(reduced);
                provenance[lead] = std::move(proof);
            }
        }
    }

    int family(int row) { return families.root(row); }

private:
    const std::vector<SupportRow>& rows;
    std::vector<std::vector<int>> adjacency;
    std::vector<int> root, parent, parent_edge, depth, order;
    std::vector<bool> tree_edge;
    std::vector<int> stamp;
    std::vector<bool> odd;
    Dsu families;
    int epoch = 0;

    template<class Visit> void path(int a, int b, Visit visit) {
        if (root[a] != root[b]) throw std::logic_error("forest path endpoints differ in component");
        while (a != b) {
            if (depth[a] < depth[b]) std::swap(a, b);
            visit(parent_edge[a]);
            a = parent[a];
        }
    }

    void lift(int dependent, const Sparse& proof) {
        Sparse coordinates;
        for (const int i : proof) {
            families.join(dependent, i);
            const auto& row = rows[i];
            coordinates.insert(coordinates.end(), row.begin(), row.end());
        }
        std::sort(coordinates.begin(), coordinates.end(), [&](int a, int b) { return order[a] < order[b]; });
        ++epoch;
        Sparse touched;
        for (std::size_t i = 0; i < coordinates.size(); i += 2) {
            path(coordinates[i], coordinates[i+1], [&](int edge) {
                if (stamp[edge] != epoch) {
                    stamp[edge] = epoch;
                    odd[edge] = false;
                    touched.push_back(edge);
                }
                odd[edge] = !odd[edge];
            });
        }
        for (const int edge : touched) if (odd[edge]) families.join(dependent, edge);
    }
};

struct Filter {
    std::vector<bool> connected, blocks;
};

Filter classify(const Geometry& g, const std::vector<ColoredEdge>& edges, const std::vector<int>& corners,
                const std::vector<Spin>& amplitude, const std::vector<bool>& sites, bool use_matroid) {
    const int ground = 4*g.volume;
    Dsu connected(ground);
    std::vector<SupportRow> rows;
    rows.reserve(edges.size()+corners.size()+g.volume);
    for (const auto& edge : edges) {
        const int shift = edge.color*g.volume;
        rows.push_back({shift+edge.a, shift+edge.b});
        connected.join(shift+edge.a, shift+edge.b);
    }
    for (const int site : corners) {
        rows.push_back({site, g.volume+site, 2*g.volume+site, 3*g.volume+site});
        for (int c = 1; c < 4; ++c) connected.join(site, c*g.volume+site);
    }
    const int tap_start = static_cast<int>(rows.size());
    std::vector<bool> marked(ground);
    for (int i = 0; i < g.volume; ++i) {
        if (!sites[i]) continue;
        for (int c = 0; c < 4; ++c) {
            if (!amplitude[i][c]) continue;
            const int col = c*g.volume+i;
            marked[connected.root(col)] = true;
            rows.push_back({col, ground});
        }
    }
    const auto support = screened_blocks(ground+1, rows);
    std::vector<bool> tapped(support.count());
    for (int i = tap_start; i < static_cast<int>(rows.size()); ++i) {
        const int id = support.family(i);
        if (id >= 0) tapped[id] = true;
    }
    Filter filter{std::vector<bool>(edges.size()), std::vector<bool>(edges.size())};
    for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
        filter.connected[i] = marked[connected.root(rows[i][0])];
        const int id = support.family(i);
        filter.blocks[i] = id >= 0 && tapped[id];
        if (filter.blocks[i] && !filter.connected[i]) throw std::logic_error("block filter escaped graph filter");
    }
    if (use_matroid) {
        FundamentalFamilies exact(ground+1, rows);
        tapped.assign(rows.size(), false);
        for (int i = tap_start; i < static_cast<int>(rows.size()); ++i) tapped[exact.family(i)] = true;
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const bool live = tapped[exact.family(i)];
            if (live && !filter.blocks[i]) throw std::logic_error("matroid family escaped block filter");
            filter.blocks[i] = live;
        }
    }
    return filter;
}

class SubsetRank {
public:
    SubsetRank(const Geometry& g, const std::vector<ColoredEdge>& edges,
               const std::vector<int>& corners, ContractedRank& ranker)
        : edges(edges), ranker(ranker), group(edges.size()), tile_of(g.volume), corner(g.volume), used(g.volume) {
        for (const int v : corners) {
            corner[v] = true;
            tile_of[v] = tile(g, v, g.side/2);
        }
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const int a = tile(g, edges[i].a, g.side/2), b = tile(g, edges[i].b, g.side/2);
            group[i] = a == b ? a : 8;
        }
    }

    int overlap(const std::vector<int>& open, const std::vector<bool>& mask, bool keep) {
        for (auto& s : selected) s.clear();
        for (auto& s : local_corners) s.clear();
        for (const int v : corners) used[v] = false;
        corners.clear();
        total.clear();
        for (const int id : open) {
            if (mask[id] != keep) continue;
            total.push_back(id);
            selected[group[id]].push_back(id);
            for (const int v : {edges[id].a, edges[id].b}) {
                if (!corner[v] || used[v]) continue;
                used[v] = true;
                corners.push_back(v);
                local_corners[tile_of[v]].push_back(v);
            }
        }
        if (total.empty()) return 0;
        int duplicate = -ranker.measure(edges, total, corners);
        for (std::size_t i = 0; i < selected.size(); ++i) {
            if (!selected[i].empty()) {
                duplicate += ranker.measure(edges, selected[i], i == 8 ? corners : local_corners[i]);
            }
        }
        return duplicate;
    }

private:
    const std::vector<ColoredEdge>& edges;
    ContractedRank& ranker;
    std::vector<int> group, tile_of, total, corners;
    std::vector<bool> corner, used;
    std::array<std::vector<int>, 8> local_corners;
    std::array<std::vector<int>, 9> selected;
};

// L8 variant with full rank laws in each width-four root child.
class NativeEight {
public:
    NativeEight(const Geometry& g, const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges,
                const std::vector<int>& corners)
        : edges(edges), corners(corners), core(edges), seam(edges), rank(g.volume) {
        std::vector<int> local(g.volume), seam_slot(g.volume, -1), seam_group(g.volume, -1);
        Dsu seam_geometry(g.volume);
        for (int v = 0; v < g.volume; ++v) {
            const auto [x, y, z] = g.coordinate(v);
            local[v] = 16*(x%4)+4*(y%4)+z%4;
        }
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const auto& e = edges[i];
            const int a = tile(g, e.a, 4), b = tile(g, e.b, 4);
            if (a != b) {
                seam_geometry.join(e.a, e.b);
                continue;
            }
            Row<4> row{};
            add_endpoint<4>(row, local[e.a], e.color, amplitude[e.a][0] == 1);
            add_endpoint<4>(row, local[e.b], e.color, amplitude[e.b][0] == 1);
            cores[a].push_back({i, row});
        }
        std::vector<int> size;
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const auto& e = edges[i];
            if (tile(g, e.a, 4) == tile(g, e.b, 4)) continue;
            const int r = seam_geometry.root(e.a);
            if (seam_group[r] < 0) {
                seam_group[r] = static_cast<int>(seams.size());
                seams.emplace_back();
                size.push_back(0);
            }
            const int group = seam_group[r];
            for (const int v : {e.a, e.b}) if (seam_slot[v] < 0) seam_slot[v] = size[group]++;
            if (size[group] > 8) throw std::logic_error("oversized seam component");
            Row<1> row{};
            add_endpoint<1>(row, seam_slot[e.a], e.color, amplitude[e.a][0] == 1);
            add_endpoint<1>(row, seam_slot[e.b], e.color, amplitude[e.b][0] == 1);
            seams[group].push_back({i, row});
        }
    }

    Draw propose(std::mt19937_64& rng) {
        Draw draw;
        int sum = 0;
        for (const auto& rows : cores) sum += core.draw(rows, rng, draw.edges);
        for (const auto& rows : seams) sum += seam.draw(rows, rng, draw.edges);
        draw.rank = rank.measure(edges, draw.edges, corners);
        draw.duplicates[3] = sum-draw.rank;
        return draw;
    }

    int past() const { return std::max(core.max_past, seam.max_past); }

private:
    const std::vector<ColoredEdge>& edges;
    const std::vector<int>& corners;
    core_experiment::FullHeatBath<4> core;
    core_experiment::FullHeatBath<1> seam;
    ContractedRank rank;
    std::array<std::vector<LocalEdge<4>>, 8> cores;
    std::vector<std::vector<LocalEdge<1>>> seams;
};

class Trial {
public:
    Trial(const Geometry& g, Word calibration_seed, Word production_seed, int n, bool native, bool use_orbit,
          bool use_matroid)
        : g(g), orbit(g), sites(window_sites(g, use_orbit)), calibration(calibration_seed), production(production_seed),
          ranker(g.volume), n(n), native(native), use_orbit(use_orbit), use_matroid(use_matroid),
          depth(std::countr_zero(unsigned(g.side))) {}

    Sample measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto p = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(p[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g, amplitude);
        if (native && g.side == 8) {
            NativeEight tree(g, amplitude, edges, corners);
            auto sample = compare(amplitude, corners, edges, [&](auto& rng) { return tree.propose(rng); });
            sample[34] = tree.past();
            return sample;
        }
        if (native) {
            core_experiment::CoreTree tree(g, amplitude, edges);
            const std::array<int, core_experiment::parent_count+1> caps{};
            auto sample = compare(amplitude, corners, edges, [&](auto& rng) {
                return tree.propose(core_experiment::parent_count, caps, rng);
            });
            core_experiment::Sample diagnostics{};
            tree.stats(diagnostics);
            sample[34] = std::max(diagnostics[core_experiment::width_four_max_past],
                                  diagnostics[core_experiment::interface_max_past]);
            return sample;
        }
        RankTree tree(g, amplitude, edges);
        const auto caps = tree.fixed(0);
        Work work;
        auto sample = compare(amplitude, corners, edges, [&](auto& rng) { return tree.propose_root(caps, rng, work); });
        sample[34] = tree.max_horizon;
        return sample;
    }

private:
    const Geometry& g;
    magnetic_probe::WindowOrbit orbit;
    std::vector<bool> sites;
    std::mt19937_64 calibration, production;
    ContractedRank ranker;
    int n;
    bool native, use_orbit, use_matroid;
    int depth, checked = 0;

    template<class Proposal> Sample compare(const std::vector<Spin>& amplitude, const std::vector<int>& corners,
                                            const std::vector<ColoredEdge>& edges, Proposal&& propose) {
        const auto filter = classify(g, edges, corners, amplitude, sites, use_matroid);
        SubsetRank rank(g, edges, corners, ranker);
        const auto reports_of = [&](const Draw& d) {
            const int total = d.duplicates[depth];
            const int connected = total-rank.overlap(d.edges, filter.connected, false);
            const int blocks = total-rank.overlap(d.edges, filter.blocks, false);
            if (blocks < 0 || blocks > connected || connected > total) throw std::logic_error("rank ordering failed");
            return Ranks{total, connected, blocks};
        };
        std::array<Ranks, 5> training{};
        for (auto& r : training) r = reports_of(propose(calibration));
        Ranks cut{};
        for (int k = 0; k < reports; ++k) {
            std::array<int, 5> values{};
            for (int j = 0; j < 5; ++j) values[j] = training[j][k];
            std::sort(values.begin(), values.end());
            cut[k] = std::max(1, values[2]);
        }

        Sample s{};
        std::array<double, reports> sum_d{}, sum_d2{}, sum_bit{}, sum_xbit{};
        double sum_removed[2]{}, sum_removed2[2]{}, sum_active_removed[2]{}, sum_x_removed[2]{};
        for (int j = 0; j < n; ++j) {
            const auto draw = propose(production);
            const auto d = reports_of(draw);
            const auto mass = orbit.read(amplitude, edges, draw.edges, corners);
            double x = mass[0];
            if (use_orbit) {
                x = 0;
                for (const double value : mass) x += value/mass.size();
            }
            if (checked < 8) {
                std::vector<std::uint8_t> open(edges.size());
                std::vector<int> pruned;
                for (const int id : draw.edges) {
                    if (open[id]) throw std::logic_error("proposal emitted a bond twice");
                    open[id] = 1;
                    if (filter.blocks[id]) pruned.push_back(id);
                }
                if (std::abs(mass[0]-contact(g, amplitude, edges, open)) > 1e-12) {
                    throw std::logic_error("source orbit differs from direct exact reader");
                }
                const auto pruned_mass = orbit.read(amplitude, edges, pruned, corners);
                for (std::size_t i = 0; i < (use_orbit ? mass.size() : 1); ++i) {
                    if (std::abs(mass[i]-pruned_mass[i]) > 1e-12) throw std::logic_error("filter changed source mass");
                }
                if (rank.overlap(draw.edges, filter.connected, true) != d[1] ||
                    rank.overlap(draw.edges, filter.blocks, true) != d[2]) {
                    throw std::logic_error("active plus removed ranks did not give total rank");
                }
                ++checked;
            }
            s[0] += x;
            s[1] += x*x;
            s[2] += mass[0];
            s[3] += mass[0]*mass[0];
            s[4] += x > 0;
            for (int k = 0; k < reports; ++k) {
                sum_d[k] += d[k];
                sum_d2[k] += d[k]*d[k];
                if (d[k] >= cut[k]) {
                    ++sum_bit[k];
                    sum_xbit[k] += x;
                }
            }
            for (int k = 0; k < 2; ++k) {
                const int b = d[0]-d[k+1];
                sum_removed[k] += b;
                sum_removed2[k] += b*b;
                sum_active_removed[k] += d[k+1]*b;
                sum_x_removed[k] += x*b;
            }
        }
        for (int k = 0; k < reports; ++k) {
            const int col = 5+6*k;
            s[col] = sum_d[k]/n;
            s[col+1] = (sum_d2[k]-sum_d[k]*sum_d[k]/n)/(n-1);
            s[col+2] = sum_bit[k]/n;
            s[col+3] = sum_xbit[k]/n;
            s[col+4] = (s[0]*sum_bit[k]-sum_xbit[k])/(n*(n-1));
            s[col+5] = cut[k];
        }
        for (int k = 0; k < 2; ++k) {
            const int col = 23+4*k;
            s[col] = sum_removed[k]/n;
            s[col+1] = (sum_removed2[k]-sum_removed[k]*sum_removed[k]/n)/(n-1);
            s[col+2] = (sum_active_removed[k]-sum_d[k+1]*sum_removed[k]/n)/(n-1);
            s[col+3] = (sum_x_removed[k]-s[0]*sum_removed[k]/n)/(n-1);
        }
        if (!edges.empty()) {
            s[31] = static_cast<double>(std::count(filter.connected.begin(), filter.connected.end(), true))/edges.size();
            s[32] = static_cast<double>(std::count(filter.blocks.begin(), filter.blocks.end(), true))/edges.size();
        }
        s[33] = static_cast<double>(edges.size());
        std::vector<int> possible_edges;
        possible_edges.reserve(edges.size());
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            if (!filter.blocks[i]) possible_edges.push_back(i);
        }
        s[35] = rank.overlap(possible_edges, filter.connected, false);
        s[36] = rank.overlap(possible_edges, filter.blocks, false);
        for (int i = 0; i < 5; ++i) s[i] /= n;
        return s;
    }
};

void support_self_test() {
    // Two triangles sharing just one coordinate. The first triangle also
    // has a terminal path (taps to coordinate 7). The second is neutral.
    // Its bridge to coordinate 5 is a coloop. A 4-coordinate row whose
    // odd arms are leaves cannot couple the two triangles.
    const std::vector<SupportRow> rows{
        {0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 2}, {4, 5},
        {0, 7}, {1, 7}, {0, 4, 6, 8},
    };
    const auto support = screened_blocks(9, rows);
    const int a = support.family(0), b = support.family(3);
    if (a < 0 || b < 0 || a == b || support.family(2) != a ||
        support.family(5) != b || support.family(7) != a || support.family(8) != a ||
        support.family(6) != -1 || support.family(9) != -1) {
        throw std::logic_error("support blocks failed articulation, tap or coloop test");
    }
    // Compare the exact partition with exhaustive dependencies after
    // inserting two corner rows. Only minimal dependencies are circuits.
    auto test = rows;
    test.push_back({0, 1, 3, 4});
    test.push_back({1, 2, 4, 5});
    FundamentalFamilies exact(9, test);
    Dsu observed(static_cast<int>(test.size()));
    std::vector<unsigned> circuits;
    for (unsigned bits = 1; bits < (1u << test.size()); ++bits) {
        unsigned row = 0;
        for (unsigned i = 0; i < test.size(); ++i) {
            if (bits & (1u << i)) for (const int v : test[i]) row ^= 1u << v;
        }
        if (row || std::any_of(circuits.begin(), circuits.end(),
                               [&](unsigned c) { return (bits & c) == c; })) continue;
        circuits.push_back(bits);
        for (unsigned i = 0; i < test.size(); ++i) {
            if (bits & (1u << i)) observed.join(static_cast<int>(std::countr_zero(bits)), i);
        }
    }
    for (unsigned i = 0; i < test.size(); ++i) {
        for (unsigned j = 0; j < i; ++j) {
            if ((exact.family(i) == exact.family(j)) != (observed.root(i) == observed.root(j))) {
                throw std::logic_error("fundamental circuits disagree with exhaustive row matroid");
            }
        }
    }
}

} // namespace active_kernel

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            core_experiment::full_core_self_test();
            active_kernel::support_self_test();
            return 0;
        }
        if (argc != 15) throw std::invalid_argument("expected L, native/cut, identity/orbit, blocks/matroid, six seeds, burn, length, proposals, output");
        const int side = std::stoi(argv[1]);
        const std::string_view mode = argv[2];
        const std::string_view windows = argv[3];
        const std::string_view screen = argv[4];
        if ((side != 8 && side != 16) || (mode != "native" && mode != "cut") ||
            (windows != "identity" && windows != "orbit") || (screen != "blocks" && screen != "matroid")) {
            throw std::invalid_argument("unsupported size or proposal law");
        }
        const Geometry geometry(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+5]);
        std::array<Chain, 4> chains{Chain(geometry, seeds[0]), Chain(geometry, seeds[1]),
                                   Chain(geometry, seeds[2]), Chain(geometry, seeds[3])};
        const int burn = std::stoi(argv[11]), length = std::stoi(argv[12]), n = std::stoi(argv[13]);
        if (burn < 0 || length < 1 || n < 2) throw std::invalid_argument("invalid chain or batch length");
        active_kernel::Trial trial(geometry, seeds[4], seeds[5], n, mode == "native", windows == "orbit",
                                   screen == "matroid");
        std::ofstream out(argv[14], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

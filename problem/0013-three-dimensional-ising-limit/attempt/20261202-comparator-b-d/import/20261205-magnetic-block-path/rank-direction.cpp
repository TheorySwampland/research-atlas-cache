// Reuse the native replica geometry and complete source-signature evaluation.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

#include <memory>

namespace {

constexpr int max_depth = 4;

struct Component {
    std::vector<LocalEdge<1>> rows;
    bool independent = false;
};

struct TreeNode {
    int layer;
    std::vector<int> children;
    std::vector<int> crossing;
    std::vector<Component> components;
    std::vector<int> corners;
};

struct Draw {
    std::vector<int> edges;
    int rank = 0;
    std::array<int, max_depth + 1> duplicates{};
};

struct Work {
    std::array<int, max_depth + 1> proposals{}, accepted{};
};

class ContractedRank {
public:
    explicit ContractedRank(int volume)
        : volume_(volume), parent_(4*volume), parent_epoch_(4*volume),
          degree_(4*volume), head_(4*volume), column_epoch_(4*volume),
          pivot_(4*volume), pivot_epoch_(4*volume) {}

    int measure(const std::vector<ColoredEdge>& edges, const std::vector<int>& open,
                const std::vector<int>& corners) {
        ++epoch_;
        ++calls;
        int edge_rank = 0;
        for (const int i : open) {
            const auto& e = edges[i];
            edge_rank += join(e.color * volume_ + e.a, e.color * volume_ + e.b);
        }
        rows_.clear();
        next_.clear();
        columns_.clear();
        pending_.clear();
        live_.assign(corners.size(), true);
        for (const int corner : corners) {
            std::array<int, 4> row{};
            for (int c = 0; c < 4; ++c) {
                const int k = root(c * volume_ + corner);
                row[c] = k;
                if (column_epoch_[k] != epoch_) {
                    column_epoch_[k] = epoch_;
                    degree_[k] = 0;
                    head_[k] = -1;
                    columns_.push_back(k);
                }
                ++degree_[k];
                next_.push_back(head_[k]);
                head_[k] = static_cast<int>(next_.size()) - 1;
            }
            rows_.push_back(row);
        }
        int corner_rank = 0;
        for (const int col : columns_) if (degree_[col] == 1) pending_.push_back(col);
        while (!pending_.empty()) {
            const int col = pending_.back();
            pending_.pop_back();
            if (degree_[col] != 1) continue;
            int at = head_[col];
            while (at >= 0 && !live_[at / 4]) at = next_[at];
            if (at < 0) throw std::logic_error("degree-one column has no live row");
            const int row = at / 4;
            live_[row] = false;
            ++corner_rank;
            for (const int col2 : rows_[row]) {
                if (--degree_[col2] == 1) pending_.push_back(col2);
            }
        }

        total_rows += static_cast<int>(corners.size());
        total_core += static_cast<int>(corners.size()) - corner_rank;
        for (std::size_t i = 0; i < rows_.size(); ++i) {
            if (!live_[i]) continue;
            Sparse row(rows_[i].begin(), rows_[i].end());
            while (!row.empty()) {
                const int k = row.front();
                if (pivot_epoch_[k] != epoch_) {
                    pivot_epoch_[k] = epoch_;
                    pivot_[k] = std::move(row);
                    ++corner_rank;
                    break;
                }
                row = difference(row, pivot_[k]);
            }
        }
        // Original corner rows are independent before any physical bond is imposed.
        return edge_rank + corner_rank - static_cast<int>(corners.size());
    }

    int calls = 0, total_rows = 0, total_core = 0;

private:
    int volume_;
    unsigned epoch_ = 0;
    std::vector<int> parent_;
    std::vector<unsigned> parent_epoch_;
    std::vector<int> degree_, head_;
    std::vector<unsigned> column_epoch_;
    std::vector<Sparse> pivot_;
    std::vector<unsigned> pivot_epoch_;
    std::vector<std::array<int, 4>> rows_;
    std::vector<int> next_, columns_, pending_;
    std::vector<bool> live_;

    int root(int v) {
        if (parent_epoch_[v] != epoch_) {
            parent_epoch_[v] = epoch_;
            parent_[v] = -1;
            return v;
        }
        while (parent_[v] >= 0) {
            if (parent_[parent_[v]] >= 0) parent_[v] = parent_[parent_[v]];
            v = parent_[v];
        }
        return v;
    }

    bool join(int x, int y) {
        x = root(x);
        y = root(y);
        if (x == y) return false;
        if (parent_[x] > parent_[y]) std::swap(x, y);
        parent_[x] += parent_[y];
        parent_[y] = x;
        return true;
    }
};

class RankTree {
public:
    RankTree(const Geometry& g, const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges)
        : depth(g.side == 8 ? 3 : 4), probes(g.side == 8 ? 5 : 3), amplitude(amplitude), edges(edges),
          contracted(g.volume), small_rows(edges.size()) {
        for (int layer = 1; layer <= depth; ++layer) {
            offset[layer] = nodes.size();
            const int m = g.side >> layer;
            for (int x = 0; x < m; ++x) {
                for (int y = 0; y < m; ++y) {
                    for (int z = 0; z < m; ++z) {
                        TreeNode node{layer, {}, {}, {}, {}};
                        if (layer > 1) {
                            for (int i = 0; i < 8; ++i) {
                                const int a = 2*x+(i>>2), b = 2*y+((i>>1)&1), c = 2*z+(i&1);
                                node.children.push_back(offset[layer-1] + (a*2*m+b)*2*m+c);
                            }
                        }
                        nodes.push_back(std::move(node));
                    }
                }
            }
        }
        std::vector<int> within4(g.volume);
        for (int v = 0; v < g.volume; ++v) {
            const auto [x, y, z] = g.coordinate(v);
            within4[v] = 16*(x%4) + 4*(y%4) + z%4;
            if (amplitude[v][0] != 1) continue;
            for (int layer = 3; layer <= depth; ++layer) {
                nodes[offset[layer] + tile(g, v, 1 << layer)].corners.push_back(v);
            }
        }
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const auto& edge = edges[i];
            for (int level = 1; level <= depth; ++level) {
                const int group = tile(g, edge.a, 1 << level);
                if (group != tile(g, edge.b, 1 << level)) continue;
                nodes[offset[level]+group].crossing.push_back(static_cast<int>(i));
                if (level <= 2) {
                    add_endpoint<4>(small_rows[i], within4[edge.a], edge.color, amplitude[edge.a][0] == 1);
                    add_endpoint<4>(small_rows[i], within4[edge.b], edge.color, amplitude[edge.b][0] == 1);
                }
                break;
            }
        }
        std::vector<int> local(g.volume, -1);
        std::size_t total_edges = 0;
        for (auto& node : nodes) {
            build_components(node, local);
            total_edges += node.crossing.size();
        }
        if (total_edges != edges.size()) throw std::runtime_error("dyadic node assignment lost an eligible original edge");
    }

    std::vector<int> fixed(int k) const {
        std::vector<int> caps(nodes.size());
        for (std::size_t i = offset[2]; i < nodes.size(); ++i) caps[i] = k;
        return caps;
    }

    std::vector<int> freeze_median(std::mt19937_64& rng, std::array<int, max_depth + 1>& sum_threshold,
                                   std::array<int, max_depth + 1>& sum_probe) {
        auto thresholds = fixed(0);
        Work calibration;
        // Child thresholds are fixed before these parent proposals are generated.
        for (std::size_t i = offset[2]; i < nodes.size(); ++i) {
            const int j = nodes[i].layer;
            std::array<int, 5> rank_losses{};
            for (int k = 0; k < probes; ++k) {
                const auto proposal = propose(static_cast<int>(i), thresholds, rng, calibration);
                rank_losses[k] = proposal.duplicates[j];
                sum_probe[j] += rank_losses[k];
            }
            std::sort(rank_losses.begin(), rank_losses.begin() + probes);
            thresholds[i] = std::max(1, rank_losses[probes / 2]);
            sum_threshold[j] += thresholds[i];
        }
        return thresholds;
    }

    bool root_bit(const Draw& proposal, const std::vector<int>& thresholds) const {
        const int cutoff = thresholds.back();
        return cutoff > 0 && proposal.duplicates[depth] >= cutoff;
    }

    Draw propose_root(const std::vector<int>& caps, std::mt19937_64& rng, Work& work) {
        return propose(static_cast<int>(nodes.size()-1), caps, rng, work);
    }

    int max_horizon = 0;
    int exact_interface_draws = 0;

    int sparse_calls() const { return contracted.calls; }
    int sparse_rows() const { return contracted.total_rows; }
    int sparse_core() const { return contracted.total_core; }

private:
    int depth, probes;
    const std::vector<Spin>& amplitude;
    const std::vector<ColoredEdge>& edges;
    std::array<int, max_depth + 1> offset{};
    std::vector<TreeNode> nodes;
    ContractedRank contracted;
    std::vector<Row<4>> small_rows;
    Rank<4> rank4;

    void build_components(TreeNode& node, std::vector<int>& local) {
        if (node.crossing.empty()) return;
        std::vector<int> vertices;
        for (const int i : node.crossing) {
            const auto& e = edges[i];
            for (const int v : {e.a, e.b}) {
                if (local[v] >= 0) continue;
                local[v] = static_cast<int>(vertices.size());
                vertices.push_back(v);
            }
        }
        Dsu connectivity(static_cast<int>(vertices.size()));
        for (const int i : node.crossing) connectivity.join(local[edges[i].a], local[edges[i].b]);
        std::vector<int> group(vertices.size(), -1), in_group(vertices.size(), -1), size(vertices.size(), 0);
        for (const int i : node.crossing) {
            const auto& e = edges[i];
            const int root = connectivity.root(local[e.a]);
            if (group[root] < 0) {
                group[root] = static_cast<int>(node.components.size());
                node.components.emplace_back();
            }
            for (const int v : {e.a, e.b}) {
                if (in_group[local[v]] < 0) in_group[local[v]] = size[root]++;
            }
            if (size[root] > 8) throw std::logic_error("crossing component exceeded eight sites");
            Row<1> row{};
            add_endpoint<1>(row, in_group[local[e.a]], e.color, amplitude[e.a][0] == 1);
            add_endpoint<1>(row, in_group[local[e.b]], e.color, amplitude[e.b][0] == 1);
            node.components[group[root]].rows.push_back({i, row});
        }
        for (const int v : vertices) local[v] = -1;
        Rank<1> possible;
        for (auto& component : node.components) {
            possible.clear();
            component.independent = true;
            for (const auto& e : component.rows) {
                if (!possible.insert(e.relation)) component.independent = false;
            }
        }
    }

    int draw_interface(const Component& component, std::mt19937_64& rng, std::vector<int>& chosen) {
        ++exact_interface_draws;
        const auto& local = component.rows;
        if (component.independent) {
            // Every subset has rank equal to its size, so this component factorizes.
            int rank = 0;
            for (const auto& e : local) {
                if (uniform(rng) < edges[e.index].lo) {
                    chosen.push_back(e.index);
                    ++rank;
                }
            }
            return rank;
        }
        std::vector<std::vector<double>> past;
        std::vector<std::uint8_t> low(local.size()), high(local.size());
        Rank<1> rank;
        const auto sweep = [&](std::vector<std::uint8_t>& state, const std::vector<double>& uniforms) {
            for (std::size_t i = 0; i < local.size(); ++i) {
                const auto& e = edges[local[i].index];
                const double u = uniforms[i];
                if (u < e.lo) state[i] = 1;
                else if (u >= e.hi) state[i] = 0;
                else {
                    rank.clear();
                    for (std::size_t k = 0; k < local.size(); ++k) {
                        if (k != i && state[k]) rank.insert(local[k].relation);
                    }
                    state[i] = !rank.insert(local[i].relation);
                }
            }
        };
        for (int horizon = 1; horizon <= 256; horizon *= 2) {
            while (static_cast<int>(past.size()) < horizon) {
                past.emplace_back(local.size());
                for (double& u : past.back()) u = uniform(rng);
            }
            std::fill(low.begin(), low.end(), 0);
            std::fill(high.begin(), high.end(), 1);
            for (int t = horizon-1; t >= 0; --t) {
                sweep(low, past[t]);
                sweep(high, past[t]);
            }
            if (low != high) continue;
            max_horizon = std::max(max_horizon, horizon);
            rank.clear();
            int independent = 0;
            for (std::size_t i = 0; i < local.size(); ++i) {
                if (!low[i]) continue;
                chosen.push_back(local[i].index);
                independent += rank.insert(local[i].relation);
            }
            return independent;
        }
        throw std::runtime_error("interface CFTP did not coalesce; exact capped run requires complete proposals");
    }

    int small_rank(const std::vector<int>& chosen) {
        rank4.clear();
        int total = 0;
        for (const int edge : chosen) total += rank4.insert(small_rows[edge]);
        return total;
    }

    Draw propose(int id, const std::vector<int>& caps, std::mt19937_64& rng, Work& work) {
        const auto& node = nodes[id];
        Draw proposal;
        int separate_ranks = 0;
        for (const int child : node.children) {
            const auto picked = accept(child, caps, rng, work);
            proposal.edges.insert(proposal.edges.end(), picked.edges.begin(), picked.edges.end());
            separate_ranks += picked.rank;
            for (int j = 1; j < node.layer; ++j) proposal.duplicates[j] += picked.duplicates[j];
        }
        for (const auto& component : node.components) separate_ranks += draw_interface(component, rng, proposal.edges);
        if (node.layer == 1) proposal.rank = separate_ranks;
        else if (node.layer == 2) proposal.rank = small_rank(proposal.edges);
        else proposal.rank = contracted.measure(edges, proposal.edges, node.corners);
        const int d = separate_ranks - proposal.rank;
        if (d < 0) throw std::runtime_error("negative dimension of rank-overlap kernel");
        proposal.duplicates[node.layer] = d;
        return proposal;
    }

    Draw accept(int id, const std::vector<int>& caps, std::mt19937_64& rng, Work& work) {
        const int layer = nodes[id].layer;
        for (int tries = 0; tries < 1024; ++tries) {
            ++work.proposals[layer];
            auto proposed = propose(id, caps, rng, work);
            // Give one bit only when a fixed threshold is reached.
            if (caps[id] == 0 || proposed.duplicates[layer] >= caps[id] || (rng() & 1) == 0) {
                ++work.accepted[layer];
                return proposed;
            }
        }
        throw std::runtime_error("capped rejection exceeded its geometric attempt bound");
    }
};

std::vector<ColoredEdge> eligible(const Geometry& g, const std::vector<Spin>& amplitude) {
    std::vector<ColoredEdge> edges;
    edges.reserve(g.edges.size());
    const std::array<double, 5> lo{0, std::tanh(beta), std::tanh(2*beta), 0, std::tanh(4*beta)};
    const std::array<double, 5> hi{0, -std::expm1(-2*beta), -std::expm1(-4*beta), 0, -std::expm1(-8*beta)};
    for (const auto [a, b] : g.edges) {
        for (int c = 0; c < 4; ++c) {
            const int mult = amplitude[a][c] * amplitude[b][c];
            if (mult > 0) edges.push_back({a, b, c, lo[mult], hi[mult], false});
        }
    }
    return edges;
}

enum Field {
    neutral_x, down_x, up_x, neutral_bit, neutral_bit_x, down_bit, down_bit_x, up_bit, up_bit_x,
    raw_covariance, threshold4, threshold8, threshold16, probe4, probe8, probe16,
    neutral_d, down_d, up_d, down_first, up_first, both_first,
    shared_trials, down_trials, up_trials, past_horizon, interface_draws,
    sparse_count, sparse_rows, sparse_core, width
};
using DirectionSample = std::array<double, width>;

constexpr bool accepts_down(bool bit, bool heads) { return !bit || heads; }
constexpr bool accepts_up(bool bit, bool heads) { return bit || heads; }

class Experiment {
public:
    Experiment(const Geometry& geometry, const std::array<Word, 3>& seeds)
        : g(geometry), depth(g.side == 8 ? 3 : 4), probes(g.side == 8 ? 5 : 3),
          calibration(seeds[0]), production{std::mt19937_64(seeds[1]), std::mt19937_64(seeds[2])} {}

    DirectionSample measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            const auto spin = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(spin[c]);
        }
        const auto edges = eligible(g, amplitude);
        RankTree tree(g, amplitude, edges);
        std::array<int, max_depth + 1> threshold{}, probe{};
        const auto frozen = tree.freeze_median(calibration, threshold, probe);
        const auto read = [&](const Draw& draw) {
            std::vector<std::uint8_t> open(edges.size());
            for (const int i : draw.edges) {
                if (open[i]) throw std::logic_error("inherited root repeated a physical edge");
                open[i] = 1;
            }
            return contact(g, amplitude, edges, open);
        };

        DirectionSample summary{};
        std::array<double, 2> initial_bit{}, initial_x{};
        for (int match = 0; match < 2; ++match) {
            Work work;
            bool finished_down = false;
            bool finished_up = false;
            auto& rng = production[match];
            for (int iteration = 1; iteration <= 1024; ++iteration) {
                const auto proposal = tree.propose_root(frozen, rng, work);
                const bool bit = tree.root_bit(proposal, frozen);
                const bool heads = (rng() & 1) == 0;
                const bool take_down = !finished_down && accepts_down(bit, heads);
                const bool take_up = !finished_up && accepts_up(bit, heads);
                if (!(take_down || take_up)) continue;
                const double x = read(proposal);
                if (iteration == 1) {
                    initial_bit[match] = bit;
                    initial_x[match] = x;
                    summary[neutral_x] += x / 2;
                    summary[neutral_bit] += bit / 2.0;
                    summary[neutral_bit_x] += bit * x / 2;
                    summary[neutral_d] += proposal.duplicates[depth] / 2.0;
                    summary[down_first] += take_down / 2.0;
                    summary[up_first] += take_up / 2.0;
                    summary[both_first] += (take_down && take_up) / 2.0;
                }
                if (take_down) {
                    finished_down = true;
                    summary[down_x] += x / 2;
                    summary[down_bit] += bit / 2.0;
                    summary[down_bit_x] += bit * x / 2;
                    summary[down_d] += proposal.duplicates[depth] / 2.0;
                    summary[down_trials] += iteration / 2.0;
                }
                if (take_up) {
                    finished_up = true;
                    summary[up_x] += x / 2;
                    summary[up_bit] += bit / 2.0;
                    summary[up_bit_x] += bit * x / 2;
                    summary[up_d] += proposal.duplicates[depth] / 2.0;
                    summary[up_trials] += iteration / 2.0;
                }
                if (finished_up && finished_down) {
                    summary[shared_trials] += iteration / 2.0;
                    break;
                }
            }
            if (!finished_up || !finished_down) throw std::runtime_error("shared root rejection did not finish");
        }
        summary[raw_covariance] = (initial_x[0] - initial_x[1]) * (initial_bit[0] - initial_bit[1]) / 2;
        for (int layer = 2; layer <= depth; ++layer) {
            const int child_side = g.side >> layer;
            const int parents = child_side * child_side * child_side;
            summary[threshold4 + layer - 2] = threshold[layer] / static_cast<double>(parents);
            summary[probe4 + layer - 2] = probe[layer] / static_cast<double>(parents * probes);
        }
        summary[past_horizon] = tree.max_horizon;
        summary[interface_draws] = tree.exact_interface_draws;
        summary[sparse_count] = tree.sparse_calls();
        summary[sparse_rows] = tree.sparse_rows();
        summary[sparse_core] = tree.sparse_core();
        return summary;
    }

private:
    const Geometry& g;
    int depth, probes;
    std::mt19937_64 calibration;
    std::array<std::mt19937_64, 2> production;
};

void sparse_self_test() {
    auto dense = std::make_unique<Rank<32>>();
    for (const int side : {4, 8}) {
        for (const bool torus : {false, true}) {
            const Geometry geometry(side, torus);
            std::mt19937_64 gen(20261205 + side + torus);
            ContractedRank compact(geometry.volume);
            for (int trial = 0; trial < 16; ++trial) {
                std::vector<Spin> amplitude(geometry.volume);
                std::vector<int> corners;
                for (int site = 0; site < geometry.volume; ++site) {
                    const unsigned decision = gen() % 8;
                    if (decision < 4) amplitude[site][decision] = 2;
                    else {
                        amplitude[site].fill(1);
                        corners.push_back(site);
                    }
                }
                const auto edges = eligible(geometry, amplitude);
                std::vector<int> open;
                int rank = 0;
                dense->clear();
                for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
                    if (uniform(gen) > (trial % 4 + 1) / 4.0) continue;
                    open.push_back(i);
                    const auto& e = edges[i];
                    Row<32> row{};
                    add_endpoint<32>(row, e.a, e.color, amplitude[e.a][0] == 1);
                    add_endpoint<32>(row, e.b, e.color, amplitude[e.b][0] == 1);
                    rank += dense->insert(row);
                }
                if (compact.measure(edges, open, corners) != rank) {
                    throw std::logic_error("contracted corner rank differs from dense vertex-row elimination");
                }
            }
        }
    }
}

void acceptance_self_test() {
    for (const bool bit : {false, true}) {
        const int n_down = accepts_down(bit, false) + accepts_down(bit, true);
        const int n_up = accepts_up(bit, false) + accepts_up(bit, true);
        if (n_down != 2 - bit || n_up != 1 + bit) throw std::logic_error("incorrect root acceptance envelope");
        for (const bool heads : {false, true}) {
            if (!accepts_down(bit, heads) && !accepts_up(bit, heads)) {
                throw std::logic_error("first root proposal should enter at least one arm");
            }
        }
    }
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            acceptance_self_test();
            return 0;
        }
        if (argc != 12) throw std::invalid_argument("expected L four native seeds three sampler seeds burn kept output");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16) throw std::invalid_argument("only L8 and L16 periodic cubes are configured");
        const Geometry g(side, true);
        std::array<Word, 7> seeds{};
        for (int i = 0; i < 7; ++i) seeds[i] = std::stoull(argv[i+2]);
        auto sorted = seeds;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::invalid_argument("the calibration, production and native streams must differ");
        }
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        Experiment experiment(g, {seeds[4], seeds[5], seeds[6]});
        const int burn = std::stoi(argv[9]);
        const int kept = std::stoi(argv[10]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid sample lengths");
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const DirectionSample result = experiment.measure(chains);
            out.write(reinterpret_cast<const char*>(result.data()), result.size() * sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

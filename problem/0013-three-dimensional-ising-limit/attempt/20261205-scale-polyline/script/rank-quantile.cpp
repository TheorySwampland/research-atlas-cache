// Reuse the native replica geometry and complete source-signature evaluation.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

#include <memory>

namespace {

constexpr int probes = 5;

struct TreeNode {
    int layer;
    std::vector<int> children;
    std::vector<int> crossing;
    std::vector<std::vector<LocalEdge<1>>> components;
};

struct Draw {
    std::vector<int> edges;
    int rank = 0;
    std::array<int, 4> duplicates{};
};

struct Work {
    std::array<int, 4> proposals{}, accepted{};
};

class RankTree {
public:
    RankTree(const Geometry& g, const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges)
        : g(g), amplitude(amplitude), edges(edges), depth(g.side == 4 ? 2 : 3),
          rank8(std::make_unique<Rank<32>>()) {
        for (int layer = 1; layer <= depth; ++layer) {
            offset[layer] = nodes.size();
            const int m = g.side >> layer;
            for (int x = 0; x < m; ++x) {
                for (int y = 0; y < m; ++y) {
                    for (int z = 0; z < m; ++z) {
                        TreeNode node{layer, {}, {}, {}};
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
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const auto& edge = edges[i];
            for (int level = 1; level <= depth; ++level) {
                const int group = tile(g, edge.a, 1 << level);
                if (group == tile(g, edge.b, 1 << level)) {
                    nodes[offset[level]+group].crossing.push_back(static_cast<int>(i));
                    break;
                }
            }
        }
        std::size_t total_edges = 0;
        for (auto& node : nodes) {
            build_components(node);
            total_edges += node.crossing.size();
        }
        if (total_edges != edges.size()) throw std::runtime_error("dyadic node assignment lost an eligible original edge");
    }

    std::vector<int> fixed(int k) const {
        std::vector<int> caps(nodes.size());
        for (std::size_t i = offset[2]; i < nodes.size(); ++i) caps[i] = k;
        return caps;
    }

    std::vector<int> freeze_median(std::mt19937_64& rng, std::array<int, 4>& sum_threshold,
                                   std::array<int, 4>& sum_probe) {
        auto thresholds = fixed(0);
        Work calibration;
        // Child thresholds are fixed before these five parent proposals are generated.
        for (std::size_t i = offset[2]; i < nodes.size(); ++i) {
            const int j = nodes[i].layer;
            std::array<int, probes> rank_losses{};
            for (int k = 0; k < probes; ++k) {
                const auto proposal = propose(static_cast<int>(i), thresholds, rng, calibration);
                rank_losses[k] = proposal.duplicates[j];
                sum_probe[j] += rank_losses[k];
            }
            std::sort(rank_losses.begin(), rank_losses.end());
            thresholds[i] = std::max(1, rank_losses[probes / 2]);
            sum_threshold[j] += thresholds[i];
        }
        return thresholds;
    }

    bool root_bit(const Draw& proposal, const std::vector<int>& thresholds) const {
        const int cutoff = thresholds.back();
        return cutoff > 0 && proposal.duplicates[depth] >= cutoff;
    }

    Draw continue_root(const Draw& proposal, const std::vector<int>& thresholds, std::mt19937_64& rng,
                       Work& work, bool& first_accepted) {
        ++work.proposals[depth];
        first_accepted = thresholds.back() == 0 || root_bit(proposal, thresholds) || (rng() & 1) == 0;
        if (first_accepted) {
            ++work.accepted[depth];
            return proposal;
        }
        return draw_root(thresholds, rng, work);
    }

    Draw draw_root(const std::vector<int>& caps, std::mt19937_64& rng, Work& work) {
        return accept(static_cast<int>(nodes.size()-1), caps, rng, work);
    }

    Draw propose_root(const std::vector<int>& caps, std::mt19937_64& rng, Work& work) {
        return propose(static_cast<int>(nodes.size()-1), caps, rng, work);
    }

    int max_horizon = 0;
    int exact_interface_draws = 0;

private:
    const Geometry& g;
    const std::vector<Spin>& amplitude;
    const std::vector<ColoredEdge>& edges;
    int depth;
    std::array<int, 4> offset{};
    std::vector<TreeNode> nodes;
    Rank<1> rank2;
    Rank<4> rank4;
    std::unique_ptr<Rank<32>> rank8;

    void build_components(TreeNode& node) {
        if (node.crossing.empty()) return;
        Dsu connectivity(g.volume);
        for (int i : node.crossing) connectivity.join(edges[i].a, edges[i].b);
        std::vector<int> group_index(g.volume, -1), local_index(g.volume, -1), size(g.volume, 0);
        for (int i : node.crossing) {
            const auto& edge = edges[i];
            const int root = connectivity.root(edge.a);
            if (group_index[root] < 0) {
                group_index[root] = static_cast<int>(node.components.size());
                node.components.emplace_back();
            }
            for (int v : {edge.a, edge.b}) if (local_index[v] < 0) local_index[v] = size[root]++;
            if (size[root] > 8) throw std::runtime_error("crossing component exceeded eight possible sites");
            Row<1> constraint{};
            add_endpoint<1>(constraint, local_index[edge.a], edge.color, amplitude[edge.a][0] == 1);
            add_endpoint<1>(constraint, local_index[edge.b], edge.color, amplitude[edge.b][0] == 1);
            node.components[group_index[root]].push_back({i, constraint});
        }
    }

    int draw_interface(const std::vector<LocalEdge<1>>& local, std::mt19937_64& rng, std::vector<int>& chosen) {
        ++exact_interface_draws;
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

    template<unsigned words> int merged_rank(int width, const std::vector<int>& chosen, Rank<words>& rank) {
        rank.clear();
        int total = 0;
        const auto local_index = [this, width](int site) {
            const auto [x,y,z] = g.coordinate(site);
            return ((x%width)*width+y%width)*width+z%width;
        };
        for (const int index : chosen) {
            const auto& edge = edges[index];
            Row<words> row{};
            add_endpoint<words>(row, local_index(edge.a), edge.color, amplitude[edge.a][0] == 1);
            add_endpoint<words>(row, local_index(edge.b), edge.color, amplitude[edge.b][0] == 1);
            total += rank.insert(row);
        }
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
        else if (node.layer == 2) proposal.rank = merged_rank<4>(4, proposal.edges, rank4);
        else proposal.rank = merged_rank<32>(8, proposal.edges, *rank8);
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

enum Field {
    native_x, zero_x, one_x, median_x, root_base_x, root_old_x,
    base_bit, base_bit_x, capped_bit, capped_bit_x, raw_root_covariance,
    child_threshold, root_threshold, child_probe_rank, root_probe_rank,
    zero_child_rank, one_child_rank, median_child_rank,
    zero_root_rank, one_root_rank, base_root_rank, old_root_rank, median_root_rank,
    old_root_bit_on_base, median_reuses_first, old_reuses_first,
    zero_child_trials, zero_child_calls, zero_root_trials, zero_root_calls,
    one_child_trials, one_child_calls, one_root_trials, one_root_calls,
    median_child_trials, median_child_calls, median_root_trials, median_root_calls,
    past_horizon, interface_count, width
};
using QuantileSample = std::array<double, width>;

class QuantileTrial {
public:
    QuantileTrial(const Geometry& geometry, const std::array<Word, 6>& seeds)
        : g(geometry), calibration_rng(seeds[0]), root_rng{std::mt19937_64(seeds[1]), std::mt19937_64(seeds[2])},
          zero_rng(seeds[3]), one_rng(seeds[4]), native_rng(seeds[5]) {}

    QuantileSample measure(const std::array<Chain, 4>& chains) {
        std::vector<ColoredEdge> edges;
        std::vector<Spin> sign(g.volume), amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            sign[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(sign[i][c]);
        }
        for (const auto [a, b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int mult = amplitude[a][c] * amplitude[b][c];
                if (mult > 0) edges.push_back({a, b, c, std::tanh(beta*mult), -std::expm1(-2*beta*mult),
                                              sign[a][c]*sign[b][c] > 0});
            }
        }
        const auto read = [&](const Draw& draw) {
            std::vector<std::uint8_t> open(edges.size());
            for (const int e : draw.edges) {
                if (open[e]) throw std::logic_error("proposal contains a repeated edge");
                open[e] = 1;
            }
            return contact(g, amplitude, edges, open);
        };
        RankTree tree(g, amplitude, edges);
        std::array<int, 4> chosen{}, probes_total{};
        const auto frozen = tree.freeze_median(calibration_rng, chosen, probes_total);
        auto saturated_root = frozen;
        saturated_root.back() = 1;
        Work zero_work, one_work, median_work, auxiliary;
        const auto zero = tree.draw_root(tree.fixed(0), zero_rng, zero_work);
        const auto one = tree.draw_root(tree.fixed(1), one_rng, one_work);
        QuantileSample sample{};
        sample[zero_x] = read(zero);
        sample[one_x] = read(one);
        sample[zero_child_rank] = zero.duplicates[2] / 8.0;
        sample[one_child_rank] = one.duplicates[2] / 8.0;
        sample[zero_root_rank] = zero.duplicates[3];
        sample[one_root_rank] = one.duplicates[3];
        sample[child_threshold] = chosen[2] / 8.0;
        sample[root_threshold] = chosen[3];
        sample[child_probe_rank] = probes_total[2] / (8.0 * probes);
        sample[root_probe_rank] = probes_total[3] / static_cast<double>(probes);

        std::array<double, 2> indicator{}, base_score{};
        for (int i = 0; i < 2; ++i) {
            auto& rng = root_rng[i];
            const auto base = tree.propose_root(frozen, rng, median_work);
            const double x = read(base);
            const bool bit = tree.root_bit(base, frozen);
            const bool old_bit = tree.root_bit(base, saturated_root);
            bool median_first = false;
            bool old_first = false;
            const auto median = tree.continue_root(base, frozen, rng, median_work, median_first);
            const auto old = tree.continue_root(base, saturated_root, rng, auxiliary, old_first);
            const double selected = median_first ? x : read(median);
            const bool selected_bit = tree.root_bit(median, frozen);
            base_score[i] = x;
            indicator[i] = bit;
            sample[root_base_x] += x / 2;
            sample[root_old_x] += (old_first ? x : read(old)) / 2;
            sample[median_x] += selected / 2;
            sample[base_bit] += bit / 2.0;
            sample[base_bit_x] += bit * x / 2;
            sample[capped_bit] += selected_bit / 2.0;
            sample[capped_bit_x] += selected_bit * selected / 2;
            sample[old_root_bit_on_base] += old_bit / 2.0;
            sample[median_reuses_first] += median_first / 2.0;
            sample[old_reuses_first] += old_first / 2.0;
            sample[base_root_rank] += base.duplicates[3] / 2.0;
            sample[old_root_rank] += old.duplicates[3] / 2.0;
            sample[median_root_rank] += median.duplicates[3] / 2.0;
            sample[median_child_rank] += median.duplicates[2] / 16.0;
        }
        sample[raw_root_covariance] = (base_score[0]-base_score[1]) * (indicator[0]-indicator[1]) / 2;

        std::vector<std::uint8_t> native(edges.size());
        for (std::size_t i = 0; i < edges.size(); ++i) {
            native[i] = edges[i].compatible && uniform(native_rng) < edges[i].hi;
        }
        sample[native_x] = contact(g, amplitude, edges, native);
        set_work(sample, zero_child_trials, zero_work);
        set_work(sample, one_child_trials, one_work);
        set_work(sample, median_child_trials, median_work);
        sample[past_horizon] = tree.max_horizon;
        sample[interface_count] = tree.exact_interface_draws;
        return sample;
    }

private:
    const Geometry& g;
    std::mt19937_64 calibration_rng;
    std::array<std::mt19937_64, 2> root_rng;
    std::mt19937_64 zero_rng, one_rng, native_rng;

    static void set_work(QuantileSample& sample, int start, const Work& work) {
        for (int j = 2; j <= 3; ++j) {
            sample[start++] = work.proposals[j];
            sample[start++] = work.accepted[j];
        }
    }
};

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            for (int m = 1; m <= 10; ++m) {
                for (int d = 0; d < 20; ++d) {
                    if (d + 1 - (d+1 >= m) < d - (d >= m)) {
                        throw std::logic_error("threshold correction is not monotone");
                    }
                }
            }
            return 0;
        }
        if (argc != 16) {
            throw std::invalid_argument("expected side boundary four spin seeds six sampler seeds burn kept output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        if (side != 8 || (boundary != "torus" && boundary != "free")) {
            throw std::invalid_argument("rank-quantile compares two levels of a side-8 box");
        }
        std::array<Word, 10> seed{};
        for (int i = 0; i < 10; ++i) seed[i] = std::stoull(argv[3+i]);
        auto ascending = seed;
        std::sort(ascending.begin(), ascending.end());
        if (std::adjacent_find(ascending.begin(), ascending.end()) != ascending.end()) {
            throw std::invalid_argument("all native, calibration, and production seeds must differ");
        }
        const Geometry g(side, boundary == "torus");
        std::array<Chain, 4> chains{
            Chain(g, seed[0]), Chain(g, seed[1]), Chain(g, seed[2]), Chain(g, seed[3])
        };
        std::array<Word, 6> sampler{};
        std::copy(seed.begin() + 4, seed.end(), sampler.begin());
        QuantileTrial trial(g, sampler);
        const int burn = std::stoi(argv[13]);
        const int kept = std::stoi(argv[14]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid replica length");
        std::ofstream output(argv[15], std::ios::binary);
        output.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Reuse the native replica geometry and complete source-signature evaluation.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

#include <memory>

namespace {

constexpr int probes = 2;
using CapSample = std::array<double, 47>;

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

    std::vector<int> freeze(std::mt19937_64& rng, std::array<int, 4>& active,
                            std::array<int, 4>& positive, std::array<int, 4>& summed) {
        auto caps = fixed(0);
        Work calibration;
        // Contiguous node ranges ascend in scale. Each calibration proposal uses
        // freshly generated descendants from the caps already frozen below it.
        for (std::size_t i = offset[2]; i < nodes.size(); ++i) {
            const int j = nodes[i].layer;
            int hits = 0;
            for (int replicate = 0; replicate < probes; ++replicate) {
                const auto proposal = propose(static_cast<int>(i), caps, rng, calibration);
                const int d = proposal.duplicates[j];
                hits += d > 0;
                summed[j] += d;
            }
            positive[j] += hits;
            caps[i] = hits > 0;
            active[j] += caps[i];
        }
        return caps;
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
            // For a single bit, 2^(min(D,k)-k) is 1 or 1/2 exactly.
            if (caps[id] == 0 || proposed.duplicates[layer] > 0 || (rng() & 1) == 0) {
                ++work.accepted[layer];
                return proposed;
            }
        }
        throw std::runtime_error("capped rejection exceeded its geometric attempt bound");
    }
};

class TrialCap {
public:
    TrialCap(const Geometry& g, const std::array<Word, 5>& seeds)
        : g(g), probe_rng(seeds[0]), choice_rng(seeds[1]), zero_rng(seeds[2]), one_rng(seeds[3]), native_rng(seeds[4]) {}

    CapSample measure(const std::array<Chain, 4>& chains) {
        std::vector<ColoredEdge> edges;
        std::vector<Spin> sign(g.volume), amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            sign[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(sign[i][c]);
        }
        for (auto [a,b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int mult = amplitude[a][c]*amplitude[b][c];
                if (mult > 0) edges.push_back({a, b, c, std::tanh(beta*mult), -std::expm1(-2*beta*mult),
                                               sign[a][c]*sign[b][c] > 0});
            }
        }
        RankTree tree(g, amplitude, edges);
        std::array<int, 4> active{}, positive{}, sum{};
        const auto cap = tree.freeze(probe_rng, active, positive, sum);
        std::array<Work, 3> work{};
        const std::array<Draw, 3> final{tree.draw_root(tree.fixed(0), zero_rng, work[0]),
                                        tree.draw_root(tree.fixed(1), one_rng, work[1]),
                                        tree.draw_root(cap, choice_rng, work[2])};
        std::vector<std::uint8_t> original(edges.size());
        for (std::size_t i = 0; i < edges.size(); ++i) {
            original[i] = edges[i].compatible && uniform(native_rng) < edges[i].hi;
        }
        CapSample result{};
        result[0] = contact(g, amplitude, edges, original);
        result[4] = edges.size();
        result[5] = std::count(original.begin(), original.end(), 1);
        for (int v = 0; v < 3; ++v) {
            std::vector<std::uint8_t> open(edges.size());
            for (const int e : final[v].edges) {
                if (open[e]) throw std::runtime_error("accepted tree included a repeated edge");
                open[e] = 1;
            }
            result[1+v] = contact(g, amplitude, edges, open);
            result[6+v] = final[v].edges.size();
            for (int j = 0; j < 3; ++j) {
                result[18+3*v+j] = final[v].duplicates[j+1];
                result[27+3*v+j] = work[v].proposals[j+1];
                result[36+3*v+j] = work[v].accepted[j+1];
            }
        }
        for (int j = 0; j < 3; ++j) {
            result[9+j] = active[j+1];
            result[12+j] = positive[j+1];
            result[15+j] = sum[j+1];
        }
        result[45] = tree.max_horizon;
        result[46] = tree.exact_interface_draws;
        return result;
    }

private:
    const Geometry& g;
    std::mt19937_64 probe_rng, choice_rng, zero_rng, one_rng, native_rng;
};

} // namespace

#ifndef RANK_CAP_LIBRARY
int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") { self_test(); return 0; }
        if (argc != 15) throw std::invalid_argument("expected side boundary four spin seeds five sampler seeds burn kept output");
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        if ((side != 4 && side != 8) || (boundary != "torus" && boundary != "free")) throw std::invalid_argument("invalid box");
        const Geometry g(side, boundary == "torus");
        std::array<Chain, 4> chains{Chain(g, std::stoull(argv[3])), Chain(g, std::stoull(argv[4])),
                                   Chain(g, std::stoull(argv[5])), Chain(g, std::stoull(argv[6]))};
        std::array<Word, 5> seeds{};
        for (int i = 0; i < 5; ++i) seeds[i] = std::stoull(argv[7+i]);
        TrialCap trial(g, seeds);
        const int burn = std::stoi(argv[12]), kept = std::stoi(argv[13]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid replica length");
        std::ofstream output(argv[14], std::ios::binary);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write rank cap rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

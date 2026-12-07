// Signed edits to two successive sets of rank reports, at fixed native spins.
#include "rank-window-path-rank.inc"

namespace window_path {

constexpr int steps = 2;
constexpr int probes = 5;
constexpr int roles = 8;
constexpr int draws = 8;
constexpr int metrics = 23;
using State = std::array<int, steps>;
using Sample = std::array<double, steps*metrics+4>;

struct Bond {
    double acceptance;
    int level;
    bool marked;
};

struct Trial {
    std::array<int, steps> rank{};
    double witness = 0;
};

struct Record {
    bool trigger;
    double witness;
};

// A corner row incident to a lone color column outside the original windows
// cannot enter any representation of a four-window form. Strip such rows
// iteratively before the exact signature computation; keep all physical bonds.
double pruned_contact(const Geometry& g, const std::vector<Spin>& amplitudes,
                      const std::vector<int>& corners, const std::vector<ColoredEdge>& edges,
                      const std::vector<std::uint8_t>& open) {
    const int volume = g.volume;
    Dsu cluster(4*volume);
    for (std::size_t i = 0; i < edges.size(); ++i) {
        const auto& e = edges[i];
        if (open[i]) cluster.join(e.color*volume+e.a, e.color*volume+e.b);
    }
    std::vector<bool> kept_column(4*volume);
    for (const auto& window : g.windows) {
        for (const auto entry : window) {
            for (int c = 0; c < 4; ++c) {
                if (amplitudes[entry.site][c] != 0) kept_column[cluster.root(c*volume+entry.site)] = true;
            }
        }
    }
    std::vector<std::array<int,4>> rows(corners.size());
    std::vector<int> degree(4*volume), head(4*volume,-1), next(4*corners.size()), leaves;
    for (int i = 0; i < int(corners.size()); ++i) {
        for (int c = 0; c < 4; ++c) {
            const int k = cluster.root(c*volume+corners[i]);
            rows[i][c] = k;
            next[4*i+c] = head[k];
            head[k] = 4*i+c;
            ++degree[k];
        }
    }
    for (int k = 0; k < 4*volume; ++k) {
        if (degree[k] == 1 && !kept_column[k]) leaves.push_back(k);
    }
    auto reduced = amplitudes;
    while (!leaves.empty()) {
        const int k = leaves.back();
        leaves.pop_back();
        if (degree[k] != 1) continue;
        int j = head[k];
        while (j >= 0 && reduced[corners[j/4]][0] == 0) j = next[j];
        if (j < 0) throw std::logic_error("pruned source quotient lost its only live row");
        const int i = j/4;
        reduced[corners[i]][0] = 0;
        for (int q : rows[i]) {
            if (--degree[q] == 1 && !kept_column[q]) leaves.push_back(q);
        }
    }
    // A corner on a window has all four of its columns protected, so its
    // amplitudes are untouched. The altered entries only omit neutral rows.
    return contact(g,reduced,edges,open);
}

class Environment {
public:
    Environment(const Geometry& g, const std::array<Chain, 4>& chains, bool window_marks, bool exact_witness_bound = true)
        : g(g), rank(g.volume), amplitudes(g.volume) {
        std::vector<Spin> signs(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitudes[i][c] = std::abs(signs[i][c]);
            if (amplitudes[i][0] == 1) corners.push_back(i);
        }
        for (const auto [a,b] : g.edges) {
            const int level = tile(g, a, g.side/4) == tile(g, b, g.side/4) ? -1
                              : tile(g, a, g.side/2) == tile(g, b, g.side/2) ? 0 : 1;
            const bool mark = level >= 0 && (!window_marks || faces_window(a, b));
            for (int c = 0; c < 4; ++c) {
                const int product = signs[a][c]*signs[b][c];
                if (product <= 0) continue;
                const double probability = -std::expm1(-2*beta*product);
                edges.push_back({a, b, c, 0, probability, true});
                bonds.push_back({probability, level, mark});
            }
        }
        open.assign(edges.size(), 1);
        // Each normalized window contributes amplitude at most two. Only the capped source sampler uses the tighter bound.
        bound = exact_witness_bound ? contact(g, amplitudes, edges, open) : 16;
    }

    // All same-width parents are disjoint before the higher seams are added.
    // With single-edge seam groups, the marked kernel image has dimension
    // number of marked open edges - rank(all) + rank(without marked edges).
    Trial proposal(std::mt19937_64& rng) {
        int count[steps]{};
        std::fill(open.begin(), open.end(), 0);
        for (auto& set : full) set.clear();
        for (auto& set : dropped) set.clear();
        for (int i = 0; i < int(edges.size()); ++i) {
            const auto& b = bonds[i];
            if (uniform(rng) >= b.acceptance) continue;
            open[i] = 1;
            for (int j = std::max(0, b.level); j < steps; ++j) {
                full[j].push_back(i);
                if (b.level != j || !b.marked) dropped[j].push_back(i);
            }
            if (b.marked) ++count[b.level];
        }
        Trial result;
        for (int j = 0; j < steps; ++j) {
            if (!count[j]) continue;
            result.rank[j] = count[j] + rank.measure(edges, dropped[j], corners)
                                      - rank.measure(edges, full[j], corners);
            if (result.rank[j] < 0 || result.rank[j] > count[j])
                throw std::logic_error("invalid projected kernel dimension");
        }
        witness_ready = false;
        return result;
    }

    double witness() {
        if (!witness_ready) {
            current_witness = 0;
            if (bound > 0) {
                current_witness = g.side >= 32 ? pruned_contact(g, amplitudes, corners, edges, open)
                                               : contact(g, amplitudes, edges, open);
            }
            if (current_witness < 0 || current_witness > bound + 1e-12)
                throw std::logic_error("all-compatible witness cap failed");
            witness_ready = true;
        }
        return current_witness;
    }

    double bound;

private:
    const Geometry& g;
    ContractedRank rank;
    std::vector<Spin> amplitudes;
    std::vector<int> corners;
    std::vector<ColoredEdge> edges;
    std::vector<Bond> bonds;
    std::vector<std::uint8_t> open;
    std::array<std::vector<int>, steps> full, dropped;
    double current_witness = 0;
    bool witness_ready = false;

    bool faces_window(int a, int b) const {
        const auto u = g.coordinate(a), v = g.coordinate(b);
        for (int mark : marked) {
            bool faces = true;
            for (int axis = 0; axis < 3; ++axis) {
                if (u[axis] != v[axis]) continue;
                const int center = g.side/4 + (g.side/2)*((mark >> (2-axis)) & 1);
                const int distance = std::abs(u[axis]-center);
                faces &= std::min(distance, g.side-distance) <= g.side/8;
            }
            if (faces) return true;
        }
        return false;
    }
};

class Runner {
public:
    Runner(const Geometry& g, const std::array<Word, roles>& seeds, bool window_marks, int source_cap)
        : g(g), threshold_rng(seeds[4]), source_rng(seeds[5]), direction_rng(seeds[6]),
          production_rng(seeds[7]), window_marks(window_marks), source_cap(source_cap) {}

    Sample sample(const std::array<Chain, 4>& chains) {
        Environment env(g, chains, window_marks);
        std::array<std::array<int, probes>, steps> training{};
        for (int n = 0; n < probes; ++n) {
            const auto trial = env.proposal(threshold_rng);
            for (int j = 0; j < steps; ++j) training[j][n] = trial.rank[j];
        }
        State cutoff{};
        for (int j = 0; j < steps; ++j) {
            std::sort(training[j].begin(), training[j].end());
            cutoff[j] = std::max(1, training[j][probes/2]);
        }
        const auto bit = [&](const Trial& trial, int j) { return trial.rank[j] >= cutoff[j]; };
        const auto accepts = [&](const Trial& trial, const State& state, double u) {
            return u < std::ldexp(1.0, -state[0]*bit(trial, 0)-state[1]*bit(trial, 1));
        };
        int total_proposals = 0;
        const auto one = [&](const State& state, int j, std::mt19937_64& rng, bool read) -> Record {
            for (int attempt = 0; attempt < 2048; ++attempt) {
                ++total_proposals;
                const auto trial = env.proposal(rng);
                if (accepts(trial, state, uniform(rng))) return {bit(trial, j), read ? env.witness() : 0};
            }
            throw std::runtime_error("signed physical proposal rejection exceeded 2048 attempts");
        };

        std::array<State, steps+1> path{};
        std::array<State, steps> plus{}, minus{};
        path[0] = {1,1};
        Sample row{};
        std::array<Record, steps> independent{};
        for (int j = 0; j < steps; ++j) {
            const auto state = path[j];
            const bool fallback = one(state, j, source_rng, false).trigger;
            bool j_bit = fallback, success = false;
            double source_survival = 1, source_contrast = 0;
            if (env.bound > 0) {
                for (int n = 0; n < source_cap; ++n) {
                    const auto p = one(state, j, source_rng, true);
                    const double acceptance = p.witness/env.bound;
                    source_contrast += source_survival*acceptance*(int(p.trigger)-int(fallback));
                    source_survival *= 1-acceptance;
                    if (uniform(source_rng) < acceptance && !success) {
                        j_bit = p.trigger;
                        success = true;
                    }
                }
            }
            const bool up = std::uniform_int_distribution<int>(0, 2)(direction_rng) < 1 + int(j_bit);
            plus[j] = minus[j] = state;
            plus[j][j] = 0;
            minus[j][j] = 2;
            path[j+1] = up ? plus[j] : minus[j];
            const int offset = j*metrics;
            row[offset+10] = cutoff[j];
            row[offset+11] = success;
            row[offset+12] = j_bit;
            row[offset+13] = fallback;
            row[offset+14] = up;
            // No sample used to choose thresholds or directions appears in the production queue.
            independent[j] = one(state, j, production_rng, true);
            row[offset+15] = independent[j].trigger;
            row[offset+20] = source_contrast;
        }

        const std::array<State, draws> states{State{0,0}, path[0], path[1], path[2],
                                               plus[0], minus[0], plus[1], minus[1]};
        std::array<Trial, draws> accepted{};
        std::array<int, draws> pending_at{};
        int pending = draws;
        for (int k = 1; pending > 0; ++k) {
            if (k > 2048) throw std::runtime_error("common rejection queue exceeded 2048 attempts");
            ++total_proposals;
            auto trial = env.proposal(production_rng);
            const auto u = uniform(production_rng);
            for (int h = 0; h < draws; ++h) {
                if (pending_at[h] != 0 || !accepts(trial, states[h], u)) continue;
                pending_at[h] = k;
                --pending;
                trial.witness = env.witness();
                accepted[h] = trial;
            }
        }
        for (int j = 0; j < steps; ++j) {
            const int o = j*metrics;
            const auto& zero = accepted[1+j];
            const double xp = accepted[4+2*j].witness, xm = accepted[5+2*j].witness;
            row[o] = zero.witness;
            row[o+1] = accepted[2+j].witness;
            row[o+2] = xp;
            row[o+3] = xm;
            row[o+4] = bit(zero, j);
            row[o+5] = (row[o+4]*zero.witness+row[o+15]*independent[j].witness)/2;
            row[o+6] = (row[o+15]*zero.witness+row[o+4]*independent[j].witness)/2;
            row[o+7] = (row[o+12]-row[o+13])*(xp-xm)/3;
            row[o+8] = zero.rank[j];
            row[o+9] = accepted[2+j].rank[j];
            row[o+16] = pending_at[1+j] != pending_at[2+j];
            row[o+17] = pending_at[1+j];
            row[o+18] = pending_at[2+j];
            row[o+19] = env.bound > 0 ? zero.witness/env.bound : 0;
            row[o+20] *= (xp-xm)/3;
            row[o+21] = (zero.witness+independent[j].witness)/2;
            row[o+22] = (1+row[o+12])*(xp-xm)/3+xm-zero.witness;
        }
        row[steps*metrics] = accepted[0].witness;
        row[steps*metrics+1] = env.bound;
        row[steps*metrics+2] = total_proposals;
        row[steps*metrics+3] = pending_at[3];
        return row;
    }

private:
    const Geometry& g;
    std::mt19937_64 threshold_rng, source_rng, direction_rng, production_rng;
    bool window_marks;
    int source_cap;
};

} // namespace

int main(int argc, char** argv) {
    using namespace window_path;
    try {
        if (argc != 7+roles) throw std::invalid_argument("expected side mode cap burn kept output and eight seeds");
        const int side = std::stoi(argv[1]), cap = std::stoi(argv[3]);
        const std::string mode = argv[2];
        const int burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
        if ((side != 8 && side != 16) || (mode != "window" && mode != "unmarked") || cap < 1 || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid run parameters");
        std::array<Word,roles> seeds{};
        for (int i = 0; i < roles; ++i) seeds[i] = std::stoull(argv[7+i]);
        const Geometry g(side, true);
        std::array<Chain,4> chains{Chain(g,seeds[0]), Chain(g,seeds[1]), Chain(g,seeds[2]), Chain(g,seeds[3])};
        std::ofstream out(argv[6], std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        Runner runner(g, seeds, mode == "window", cap);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = runner.sample(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#include "signed-rank-trial-quantile.inc"

namespace {

constexpr int source_cap = 16;
constexpr int stream_count = 11;
// Keep this in sync with the raw columns in signed-rank-trial.py.
using TrialRow = std::array<double, 23>;

struct RootArm {
    double witness;
    bool first_accepted;
    bool changed_graph;
    int proposals;
};

class SignedTrial {
public:
    SignedTrial(const Geometry& geometry, const std::array<Word, stream_count>& seed)
        : g(geometry), calibration(seed[4]), source(seed[5]), fallback(seed[6]), direction(seed[7]),
          first_production(seed[8]), plus_production(seed[9]), minus_production(seed[10]) {}

    TrialRow sample(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            const Spin a = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(a[c]);
        }
        std::vector<ColoredEdge> edges;
        for (const auto [a,b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int product = amplitude[a][c]*amplitude[b][c];
                if (product > 0) edges.push_back({a, b, c, std::tanh(beta*product),
                                                 -std::expm1(-2*beta*product), false});
            }
        }
        std::vector<std::uint8_t> open(edges.size(), 1);
        const double bound = contact(g, amplitude, edges, open);
        const auto read = [&](const Draw& graph) {
            std::fill(open.begin(), open.end(), 0);
            for (const int i : graph.edges) {
                if (open[i]) throw std::logic_error("root proposal repeated a physical edge");
                open[i] = 1;
            }
            const double x = contact(g, amplitude, edges, open);
            if (!(x >= 0 && x <= bound + 1e-12)) throw std::logic_error("all-open witness upper bound failed");
            return x;
        };

        RankTree tree(g, amplitude, edges);
        std::array<int, 4> chosen{}, probe{};
        const auto threshold = tree.freeze_median(calibration, chosen, probe);
        Work source_work, fallback_work, production_work;
        bool success = false;
        bool j = false;
        int attempts = 0;
        for (; bound > 0 && attempts < source_cap && !success;) {
            ++attempts;
            const auto graph = tree.propose_root(threshold, source, source_work);
            success = uniform(source)*bound < read(graph);
            if (success) j = tree.root_bit(graph, threshold);
        }
        // Also generate the independent fallback on success for a zero-mean control.
        const bool j0 = tree.root_bit(tree.propose_root(threshold, fallback, fallback_work), threshold);
        if (!success) j = j0;
        const double q = (1 + int(j))/3.0;
        const bool pick_plus = std::uniform_int_distribution<int>(0, 2)(direction) < 1 + int(j);

        // No graph, decision or random stream used above enters the production proposals.
        const auto first = tree.propose_root(threshold, first_production, production_work);
        const bool i = tree.root_bit(first, threshold);
        const double x0 = read(first);
        const auto arm = [&](bool plus, std::mt19937_64& rng) -> RootArm {
            const auto accepted = [&](bool trigger) { return trigger == plus || (rng() & 1) == 0; };
            if (accepted(i)) return {x0, true, false, 1};
            Work work;
            int proposals = 1;
            while (true) {
                ++proposals;
                const auto graph = tree.propose_root(threshold, rng, work);
                if (accepted(tree.root_bit(graph, threshold)))
                    return {read(graph), false, graph.edges != first.edges, proposals};
            }
        };
        const auto plus = arm(true, plus_production);
        const auto minus = arm(false, minus_production);
        const auto& selected = pick_plus ? plus : minus;

        // The mean gain with q0=(1+J0)/3 is zero. Subtract it using the same two arms.
        const double gain_control = (int(j) - int(j0))*(plus.witness - minus.witness)/3.0;
        return {bound, double(attempts), double(success), double(j), double(j0), double(pick_plus),
                double(threshold.back()), double(i), x0*i, x0, selected.witness, plus.witness, minus.witness,
                selected.witness - x0, q*(plus.witness - x0) + (1 - q)*(minus.witness - x0),
                gain_control, double(!selected.first_accepted), double(selected.changed_graph),
                double(selected.witness != x0), double(selected.proposals), double(first.duplicates[2]),
                double(tree.max_horizon), double(tree.exact_interface_draws)};
    }

private:
    const Geometry& g;
    std::mt19937_64 calibration, source, fallback, direction, first_production, plus_production, minus_production;
};

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 4 + stream_count) throw std::invalid_argument("expected burn kept output and eleven distinct seeds");
        const int burn = std::stoi(argv[1]), kept = std::stoi(argv[2]);
        if (burn < 0 || kept <= 0) throw std::invalid_argument("invalid chain length");
        std::array<Word, stream_count> seed{};
        for (int i = 0; i < stream_count; ++i) seed[i] = std::stoull(argv[4+i]);
        auto sorted = seed;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) throw std::invalid_argument("duplicate seed");
        const Geometry g(4, true);
        for (const auto& window : g.windows) {
            if (window.size() != 1 || window.front().weight != 1) throw std::logic_error("expected single-site windows");
        }
        std::array<Chain, 4> chains{Chain(g, seed[0]), Chain(g, seed[1]), Chain(g, seed[2]), Chain(g, seed[3])};
        SignedTrial trial(g, seed);
        std::ofstream output(argv[3], std::ios::binary);
        output.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.sample(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

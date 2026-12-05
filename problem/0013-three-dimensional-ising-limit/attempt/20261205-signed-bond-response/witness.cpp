#define FOUR_ARM_MEDIAN_NO_MAIN
#include "../20261205-multiscale-return/median.cpp"
#include "signed-geometry.hpp"

namespace {

constexpr int group_count = 6;
constexpr int arm_count = 4;
constexpr int streams_per_arm = 4;
using Counts = std::array<int, group_count>;

struct CurrentCounts {
    Counts odd{};
    Counts even{};
};

struct CurrentSupport {
    const PhysicalGraph& graph;
    const double sprinkle_rate;
    std::vector<int> group;
    std::vector<unsigned char> occupied;
    std::vector<unsigned char> boundary;

    CurrentSupport(const PhysicalGraph& graph, const SignedBonds& marked, double sprinkle_rate)
        : graph(graph), sprinkle_rate(sprinkle_rate),
          group(graph.grid.bonds.size()), occupied(graph.grid.bonds.size()),
          boundary(graph.grid.volume) {
        Counts group_sizes{};
        for (std::size_t i = 0; i < group.size(); ++i) {
            group[i] = marked.group(graph.grid.bonds[i]);
            if (group[i] < -1 || group[i] >= group_count) {
                throw std::logic_error("Invalid signed bond group");
            }
            if (group[i] >= 0) ++group_sizes[group[i]];
        }
        for (int group = 0; group < group_count; ++group) {
            if (group_sizes[group] != marked.expected_group_size(group)) {
                throw std::logic_error("Unexpected number of physical bonds in a signed group");
            }
        }
    }

    CurrentCounts finish(ArmBlock& arm, int anchor, RNG& sprinkle_rng) {
        CurrentCounts result;
        if (arm.mean_mass == 0) return result;
        std::fill(occupied.begin(), occupied.end(), 0);
        std::fill(boundary.begin(), boundary.end(), 0);
        for (const auto edge : arm.support) {
            const int stride = edge.b - edge.a;
            const int axis = stride == 1 ? 2 : stride == length ? 1 : 0;
            const int index = graph.adjacent[edge.a][2 * axis];
            if (index < 0 || graph.grid.bonds[index].b != edge.b || occupied[index]) {
                throw std::logic_error("Invalid or duplicate edge in the odd support");
            }
            occupied[index] = 1;
            boundary[edge.a] ^= 1;
            boundary[edge.b] ^= 1;
            if (group[index] >= 0) ++result.odd[group[index]];
        }
        if (!boundary[anchor] || !boundary[arm.endpoint]
                || std::count(boundary.begin(), boundary.end(), 1) != 2) {
            throw std::logic_error("Odd support must have the two sampled sources as its boundary");
        }

        // A parity-even edge has zero current with probability sech(beta).
        // Sample geometric gaps on the full lattice and discard hits on odd edges.
        const auto& bonds = graph.grid.bonds;
        for (std::size_t next = 0; next < bonds.size();) {
            const double gap = -std::log1p(-sprinkle_rng.unit()) / sprinkle_rate;
            if (gap >= double(bonds.size() - next)) break;
            const std::size_t index = next + std::size_t(gap);
            next = index + 1;
            if (occupied[index]) continue;
            arm.support.push_back(bonds[index]);
            if (group[index] >= 0) ++result.even[group[index]];
        }
        return result;
    }
};

void run_witness(double beta, int burn, int blocks, int sweeps, std::uint64_t base_seed) {
    PhysicalGraph graph(length, beta, {});
    MedianCore core(graph, {beta, beta, beta});
    const SignedBonds marked(graph.grid);
    CurrentSupport support(graph, marked, core.log_cosh[0]);
    // ArmBlock keeps the inherited FK reservoir and odd sampler. The independent
    // sprinkling pass below records the even support as well as extending the support.
    core.log_cosh.fill(0);
    const int offset = (length - 5 * radius / 2) / 2;
    const auto geometry = make_geometry(graph.grid, radius, {offset, offset, offset});
    const auto window_weights = window_weight(radius);

    RNG root_rng(base_seed);
    auto seed = [base_seed](int arm, int stream) {
        return base_seed + 1 + streams_per_arm * arm + stream;
    };
    std::array<ForestChain, arm_count> chains{
        ForestChain(graph, seed(0, 0), seed(0, 1)),
        ForestChain(graph, seed(1, 0), seed(1, 1)),
        ForestChain(graph, seed(2, 0), seed(2, 1)),
        ForestChain(graph, seed(3, 0), seed(3, 1)),
    };
    std::array<RNG, arm_count> reservoir_rng{
        RNG(seed(0, 2)), RNG(seed(1, 2)), RNG(seed(2, 2)), RNG(seed(3, 2)),
    };
    std::array<RNG, arm_count> sprinkle_rng{
        RNG(seed(0, 3)), RNG(seed(1, 3)), RNG(seed(2, 3)), RNG(seed(3, 3)),
    };
    ParityUnion parity(graph);
    PairReturn revisit(graph.grid.volume, core.sites);
    std::array<ArmBlock, arm_count> arms;
    for (auto& chain : chains) {
        for (int step = 0; step < burn; ++step) chain.sweep(false);
    }

    std::cout << "weight,median";
    for (const char label : {'o', 'e'}) {
        for (int group = 0; group < group_count; ++group) std::cout << ',' << label << group;
    }
    std::cout << '\n' << std::setprecision(17);
    for (int block = 0; block < blocks; ++block) {
        const int anchor = core.sites[root_rng.rng() >> 58];
        double weight = 1;
        CurrentCounts total;
        for (int i = 0; i < arm_count; ++i) {
            arms[i].sample(chains[i], reservoir_rng[i], parity, core, anchor,
                           geometry[tetrahedra[0][i]], window_weights, sweeps);
            weight *= arms[i].mean_mass;
            const auto counts = support.finish(arms[i], anchor, sprinkle_rng[i]);
            for (int group = 0; group < group_count; ++group) {
                total.odd[group] += counts.odd[group];
                total.even[group] += counts.even[group];
            }
        }
        int median = 0;
        if (weight > 0) {
            auto counts = revisit.counts(anchor, arms);
            std::sort(counts.begin(), counts.end());
            median = counts[1];
        } else {
            total = {};
        }
        std::cout << weight << ',' << median;
        for (const int count : total.odd) std::cout << ',' << count;
        for (const int count : total.even) std::cout << ',' << count;
        std::cout << '\n';
    }
}

} // namespace

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 6) {
            throw std::runtime_error("usage: witness beta burn anchors sweeps_per_arm base_seed");
        }
        const double beta = nonnegative_coupling(argv[1]);
        const int burn = parse_integer<int>(argv[2]);
        const int anchors = parse_integer<int>(argv[3]);
        const int sweeps = parse_integer<int>(argv[4]);
        const auto base_seed = parse_integer<std::uint64_t>(argv[5]);
        if (beta <= 0 || burn < 0 || anchors < 1 || sweeps < 1
                || base_seed > UINT64_MAX - streams_per_arm * arm_count) {
            throw std::runtime_error("Expected positive beta and sample sizes, nonnegative burn, and valid seeds");
        }
        run_witness(beta, burn, anchors, sweeps, base_seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#define FORCED_MEETING_NO_MAIN
#include "meeting.cpp"

namespace {

struct BankBlock {
    double weight;
    double variance;
    SourceDraw source;
    std::vector<Edge> odd;
};

bool reservoir_replaces(double sample_weight, double total_weight, double uniform) {
    return sample_weight > 0 && uniform * total_weight < sample_weight;
}

std::vector<BankBlock> collect_bank(
    ForestChain& chain, const std::array<const std::vector<int>*, 2>& windows,
    const std::vector<double>& weight, int burn, int blocks, int sweeps,
    RNG& reservoir_rng, SourceSampler& sampler, ParityUnion& parity
) {
    for (int i = 0; i < burn; ++i) chain.sweep(false);
    std::vector<BankBlock> bank;
    bank.reserve(blocks);
    std::vector<int> chosen_forest, chosen_chords;
    for (int i = 0; i < blocks; ++i) {
        double weight_sum = 0, variance_sum = 0;
        SourceDraw source;
        for (int sweep = 0; sweep < sweeps; ++sweep) {
            chain.sweep(true);
            const auto candidate = sampler.draw(windows, weight, chain);
            weight_sum += candidate.weight;
            variance_sum += candidate.variance_sum;
            // A weighted reservoir samples an FK snapshot with probability proportional
            // to its source mass. Its endpoints are already a conditional weighted draw.
            if (reservoir_replaces(candidate.weight, weight_sum, reservoir_rng.unit())) {
                source = candidate;
                chosen_forest = chain.forest;
                chosen_chords = chain.chords;
            }
        }
        BankBlock block{weight_sum / sweeps, variance_sum / (2 * sweeps), source, {}};
        if (weight_sum > 0) {
            parity.parity(
                chosen_forest, chosen_chords, source.a, source.b,
                [&] { return chain.current_rng.bit(); }, [&](Edge e) { block.odd.push_back(e); }
            );
        }
        bank.push_back(std::move(block));
    }
    return bank;
}

Meeting compare_blocks(ParityUnion& parity, const BankBlock& first, const BankBlock& second) {
    if (first.weight == 0 || second.weight == 0) return {};
    // Only vertices in a retained odd edge can have changed their union-find state.
    for (int u : parity.active) parity.components.p[u] = -1;
    parity.active.clear();
    for (auto edge : first.odd) parity.include(edge);
    for (auto edge : second.odd) parity.include(edge);
    if (parity.components.root(first.source.a) != parity.components.root(first.source.b)
        || parity.components.root(second.source.a) != parity.components.root(second.source.b)) {
        throw std::logic_error("bank parity did not connect its two sources");
    }
    return parity.bridge(first.source.a, second.source.a);
}

void run_bank(int length, int side, double beta, const std::vector<double>& strengths,
              int burn, int blocks, int sweeps, int shifts, const std::array<std::uint64_t, 6>& seeds) {
    const PhysicalGraph graph(length, beta, strengths);
    ForestChain first(graph, seeds[0], seeds[4]), second(graph, seeds[1], seeds[5]);
    RNG reservoir_a(seeds[2]), reservoir_b(seeds[3]);
    const int offset = (length - 5 * side / 2) / 2;
    const auto windows = make_geometry(graph.grid, side, {offset, offset, offset});
    const auto weights = window_weight(side);
    const auto [a, b, c, d] = tetrahedra[0];
    SourceSampler sampler(graph.grid.volume);
    ParityUnion parity(graph);
    const auto bank_a = collect_bank(first, {&windows[a], &windows[c]}, weights, burn, blocks,
                                     sweeps, reservoir_a, sampler, parity);
    std::cerr << "first bank ready\n";
    const auto bank_b = collect_bank(second, {&windows[b], &windows[d]}, weights, burn, blocks,
                                     sweeps, reservoir_b, sampler, parity);
    std::cerr << "second bank ready\n";
    std::cout << "block1,block2,w1,w2,b0,b1,V1,V2,bridges\n" << std::setprecision(17);
    for (int k = 0; k < shifts; ++k) {
        const int shift = std::int64_t(k) * blocks / shifts;
        for (int i = 0; i < blocks; ++i) {
            const int j = (std::int64_t(i) + shift) % blocks;
            const auto event = compare_blocks(parity, bank_a[i], bank_b[j]);
            std::cout << i << ',' << j << ',' << bank_a[i].weight << ',' << bank_b[j].weight << ','
                      << event.odd << ',' << event.one_bridge << ',' << bank_a[i].variance << ','
                      << bank_b[j].variance << ',' << event.bridges << '\n';
        }
    }
}

} // namespace

#ifndef MEETING_BANK_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 15) {
            throw std::runtime_error(
                "usage: meeting-bank L R beta strengths_csv burn blocks sweeps_per_block shifts "
                "fk1 fk2 reservoir1 reservoir2 current1 current2"
            );
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        const auto scale = std::find(seam_scales.begin(), seam_scales.end(), side);
        if (scale == seam_scales.end() || length != 6 * side) {
            throw std::runtime_error("R must be 4, 8 or 16 and L must equal 6R");
        }
        const double beta = nonnegative_coupling(argv[3]);
        if (beta == 0) throw std::runtime_error("beta must be positive");
        const auto strengths = parse_strengths(argv[4], scale - seam_scales.begin() + 1, beta);
        const int burn = parse_integer<int>(argv[5]);
        const int blocks = parse_integer<int>(argv[6]);
        const int sweeps = parse_integer<int>(argv[7]);
        const int shifts = parse_integer<int>(argv[8]);
        if (burn < 0 || blocks <= 0 || sweeps <= 0 || shifts <= 0 || shifts > blocks) {
            throw std::runtime_error("expected burn >= 0, positive blocks and sweeps, and shifts <= blocks");
        }
        std::array<std::uint64_t, 6> seeds{};
        for (std::size_t i = 0; i < seeds.size(); ++i) seeds[i] = parse_integer<std::uint64_t>(argv[9 + i]);
        auto sorted = seeds;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::runtime_error("the six seeds must be distinct");
        }
        run_bank(length, side, beta, strengths, burn, blocks, sweeps, shifts, seeds);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

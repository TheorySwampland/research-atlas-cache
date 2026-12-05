// Build through launch-meeting.py.
#define MEETING_BANK_NO_MAIN
#include "../20261205-forced-magnetic-contact/meeting-bank.cpp"

#include "signed-geometry.hpp"

namespace {

constexpr int radius = 8;
constexpr int length = 6 * radius;
constexpr double beta = 0.221654626;
constexpr int group_count = 6;
using GroupCounts = std::array<int, group_count>;

struct MarkedEdges {
    std::vector<int> group;
    std::array<std::vector<Edge>, group_count> bonds;

    explicit MarkedEdges(const Grid& grid) {
        const SignedBonds signed_bonds(grid);
        group.reserve(grid.bonds.size());
        for (Edge edge : grid.bonds) {
            const int j = signed_bonds.group(edge);
            group.push_back(j);
            if (j >= 0) bonds.at(j).push_back(edge);
        }
    }
};

struct CurrentBlock {
    std::vector<Edge> support;
    GroupCounts odd{};
    GroupCounts even_positive{};
};

std::vector<CurrentBlock> add_even_currents(const PhysicalGraph& graph, const MarkedEdges& marked,
                                           const std::vector<BankBlock>& bank, RNG& rng) {
    std::vector<CurrentBlock> currents(bank.size());
    std::vector<bool> odd(graph.grid.bonds.size());
    DSU components(graph.grid.volume);
    // Independently on every even edge, Pr(n_e = 0 | even) = sech(beta).
    const double rate = -graph.log_no_sprinkle[0] / 2;
    for (std::size_t block = 0; block < bank.size(); ++block) {
        const auto& draw = bank[block];
        if (draw.weight == 0) continue;
        auto& current = currents[block];
        current.support = draw.odd;
        std::fill(odd.begin(), odd.end(), false);
        components.clear();
        for (Edge edge : draw.odd) {
            const int stride = edge.b - edge.a;
            const int axis = (stride == 1) ? 2 : (stride == length ? 1 : 0);
            const int id = graph.adjacent[edge.a][2 * axis];
            if (id < 0 || graph.grid.bonds[id].b != edge.b || odd[id]) {
                throw std::logic_error("Invalid odd edge in reservoir current");
            }
            odd[id] = true;
            const int group = marked.group[id];
            if (group >= 0) ++current.odd[group];
            components.join(edge.a, edge.b);
        }
        if (components.root(draw.source.a) != components.root(draw.source.b)) {
            throw std::logic_error("Odd current failed to connect its sources");
        }
        // Geometric skips are independent Bernoulli trials in the fixed bond order.
        for (std::size_t next = 0; next < graph.grid.bonds.size();) {
            const double gap = -std::log1p(-rng.unit()) / rate;
            if (gap >= double(graph.grid.bonds.size() - next)) break;
            next += std::size_t(gap);
            if (!odd[next]) {
                current.support.push_back(graph.grid.bonds[next]);
                const int group = marked.group[next];
                if (group >= 0) ++current.even_positive[group];
            }
            ++next;
        }
    }
    return currents;
}

bool full_meeting(DSU& components, const CurrentBlock& first, int a, const CurrentBlock& second, int b) {
    components.clear();
    for (Edge edge : first.support) components.join(edge.a, edge.b);
    for (Edge edge : second.support) components.join(edge.a, edge.b);
    return components.root(a) == components.root(b);
}

void run_meeting_sample(int burn, int blocks, int sweeps, int shifts, std::uint64_t seed) {
    const PhysicalGraph graph(length, beta, {});
    const MarkedEdges marked(graph.grid);
    ForestChain chain_a(graph, seed, seed + 2), chain_b(graph, seed + 1, seed + 3);
    RNG reservoir_a(seed + 4), reservoir_b(seed + 5);
    RNG sprinkle_a(seed + 6), sprinkle_b(seed + 7);
    const int offset = (length - 5 * radius / 2) / 2;
    const auto windows = make_geometry(graph.grid, radius, {offset, offset, offset});
    const auto weights = window_weight(radius);
    const auto [a, b, c, d] = tetrahedra[0];
    SourceSampler sampler(graph.grid.volume);
    ParityUnion parity(graph);
    const auto bank_a = collect_bank(chain_a, {&windows[a], &windows[c]}, weights, burn, blocks,
                                     sweeps, reservoir_a, sampler, parity);
    const auto bank_b = collect_bank(chain_b, {&windows[b], &windows[d]}, weights, burn, blocks,
                                     sweeps, reservoir_b, sampler, parity);
    const auto current_a = add_even_currents(graph, marked, bank_a, sprinkle_a);
    const auto current_b = add_even_currents(graph, marked, bank_b, sprinkle_b);
    DSU components(graph.grid.volume);
    std::cout << "block1,block2,weight,meet";
    for (int j = 0; j < group_count; ++j) std::cout << ",o" << j;
    for (int j = 0; j < group_count; ++j) std::cout << ",e" << j;
    std::cout << '\n' << std::setprecision(17);
    for (int k = 0; k < shifts; ++k) {
        const int shift = std::int64_t(k) * blocks / shifts;
        for (int i = 0; i < blocks; ++i) {
            const int j = (std::int64_t(i) + shift) % blocks;
            const auto& first = current_a[i];
            const auto& second = current_b[j];
            const double weight = bank_a[i].weight * bank_b[j].weight;
            const bool meet = weight > 0 && full_meeting(components, first, bank_a[i].source.a,
                                                         second, bank_b[j].source.a);
            std::cout << i << ',' << j << ',' << weight << ',' << meet;
            for (int g = 0; g < group_count; ++g) {
                std::cout << ',' << (weight > 0 ? first.odd[g] + second.odd[g] : 0);
            }
            for (int g = 0; g < group_count; ++g) {
                std::cout << ',' << (weight > 0 ? first.even_positive[g] + second.even_positive[g] : 0);
            }
            std::cout << '\n';
        }
    }
}

void run_spin_sample(int burn, int sweeps, std::uint64_t seed) {
    const Grid grid(length, false);
    const MarkedEdges marked(grid);
    Chain chain(grid, beta, seed);
    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "sweep";
    for (int j = 0; j < group_count; ++j) std::cout << ",s" << j;
    std::cout << '\n';
    for (int i = 0; i < sweeps; ++i) {
        chain.sweep();
        std::cout << i;
        for (const auto& bonds : marked.bonds) {
            int energy = 0;
            for (Edge edge : bonds) energy += chain.spin[edge.a] == chain.spin[edge.b] ? 1 : -1;
            std::cout << ',' << energy;
        }
        std::cout << '\n';
    }
}

} // namespace

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        const std::string_view mode = argc > 1 ? argv[1] : "";
        if (mode == "meeting" && argc == 7) {
            const int burn = parse_integer<int>(argv[2]);
            const int blocks = parse_integer<int>(argv[3]);
            const int sweeps = parse_integer<int>(argv[4]);
            const int shifts = parse_integer<int>(argv[5]);
            const auto seed = parse_integer<std::uint64_t>(argv[6]);
            if (burn < 0 || blocks <= 0 || sweeps <= 0 || shifts <= 0 || shifts > blocks
                || seed > UINT64_MAX - 7) {
                throw std::invalid_argument("Expected valid meeting sampling sizes and seed");
            }
            run_meeting_sample(burn, blocks, sweeps, shifts, seed);
        } else if (mode == "spin" && argc == 5) {
            const int burn = parse_integer<int>(argv[2]);
            const int sweeps = parse_integer<int>(argv[3]);
            const auto seed = parse_integer<std::uint64_t>(argv[4]);
            if (burn < 0 || sweeps <= 0) throw std::invalid_argument("Expected valid spin sampling sizes");
            run_spin_sample(burn, sweeps, seed);
        } else {
            throw std::invalid_argument("Usage: meeting-sample meeting burn blocks sweeps shifts seed\n"
                                        "       meeting-sample spin burn sweeps seed");
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

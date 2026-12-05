// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#define FORCED_MEETING_NO_MAIN
#include "../20261205-forced-magnetic-contact/meeting.cpp"

#include <bitset>

namespace {

constexpr int radius = 8;
constexpr int length = 6 * radius;
constexpr int width = radius / 2;
constexpr int core_size = width * width * width;

struct MedianCore {
    std::array<int, core_size> sites{};
    std::array<std::vector<Edge>, 3> bonds;
    std::array<double, 3> log_cosh{};

    MedianCore(PhysicalGraph& graph, const std::array<double, 3>& coupling) {
        const int origin = (length - width) / 2;
        std::vector<int> local(graph.grid.volume, -1);
        for (int x = 0; x < width; ++x) {
            for (int y = 0; y < width; ++y) {
                for (int z = 0; z < width; ++z) {
                    const int index = (x * width + y) * width + z;
                    const int site = graph.grid.site(origin + x, origin + y, origin + z);
                    sites[index] = site;
                    local[site] = index;
                }
            }
        }
        for (std::size_t i = 0; i < graph.grid.bonds.size(); ++i) {
            const Edge edge = graph.grid.bonds[i];
            unsigned char level = 0;
            if (local[edge.a] >= 0 && local[edge.b] >= 0) {
                // The split coordinate gives the dyadic valuation in core.cpp.
                const int local_stride = local[edge.b] - local[edge.a];
                const int split = (local[edge.a] / local_stride) % width + 1;
                level = (split & 1) ? 1 : 2;
            }
            graph.level[i] = level;
            bonds[level].push_back(edge);
        }
        if (bonds[1].size() != 96 || bonds[2].size() != 48) {
            throw std::logic_error("Unexpected dyadic core bond counts");
        }
        for (std::size_t level = 0; level < coupling.size(); ++level) {
            graph.occupation[level] = -std::expm1(-2 * coupling[level]);
            const double half_sinh = std::sinh(coupling[level] / 2);
            log_cosh[level] = std::log1p(2 * half_sinh * half_sinh);
        }
    }

    void sprinkle(RNG& rng, std::vector<Edge>& support) const {
        for (std::size_t level = 0; level < bonds.size(); ++level) {
            const double rate = log_cosh[level];
            if (rate == 0) continue;
            const auto& edges = bonds[level];
            // Failure for a single parity-even current edge has probability sech(J).
            // Sprinkles on parity-odd edges leave their support unchanged.
            for (std::size_t next = 0; next < edges.size();) {
                const double gap = -std::log1p(-rng.unit()) / rate;
                if (gap >= double(edges.size() - next)) break;
                next += std::size_t(gap);
                support.push_back(edges[next++]);
            }
        }
    }
};

struct ArmBlock {
    double mean_mass = 0;
    int endpoint = -1;
    int nonzero_sweeps = 0;
    std::vector<Edge> support;
    std::vector<int> saved_forest;
    std::vector<int> saved_chords;

    void sample(ForestChain& chain, RNG& reservoir_rng, ParityUnion& parity,
                const MedianCore& core, int anchor, const std::vector<int>& window,
                const std::vector<double>& weight, int sweeps) {
        double total_mass = 0;
        endpoint = -1;
        nonzero_sweeps = 0;
        support.clear();
        for (int sweep = 0; sweep < sweeps; ++sweep) {
            chain.sweep(true);
            const int component = chain.cluster[anchor];
            double mass = 0;
            for (std::size_t i = 0; i < window.size(); ++i) {
                if (chain.cluster[window[i]] == component) mass += weight[i];
            }
            total_mass += mass;
            nonzero_sweeps += mass > 0;
            if (mass == 0 || reservoir_rng.unit() * total_mass >= mass) continue;
            double draw = reservoir_rng.unit() * mass;
            for (std::size_t i = 0; i < window.size(); ++i) {
                if (chain.cluster[window[i]] != component) continue;
                endpoint = window[i];
                draw -= weight[i];
                if (draw < 0) break;
            }
            saved_forest = chain.forest;
            saved_chords = chain.chords;
        }
        mean_mass = total_mass / sweeps;
        if (mean_mass == 0) return;
        if (endpoint < 0) throw std::logic_error("Positive reservoir mass without an endpoint");
        RNG& rng = chain.current_rng;
        parity.parity(saved_forest, saved_chords, anchor, endpoint,
                      [&] { return rng.bit(); }, [&](Edge edge) { support.push_back(edge); });
        core.sprinkle(rng, support);
    }
};

struct PairReturn {
    DSU components;
    const std::array<int, core_size>& core;

    PairReturn(int volume, const std::array<int, core_size>& sites)
        : components(volume), core(sites) {}

    std::bitset<core_size> visits(int anchor, const ArmBlock& first, const ArmBlock& second) {
        components.clear();
        for (Edge e : first.support) components.join(e.a, e.b);
        for (Edge e : second.support) components.join(e.a, e.b);
        const int root = components.root(anchor);
        if (components.root(first.endpoint) != root || components.root(second.endpoint) != root) {
            throw std::logic_error("The union of the two currents failed to connect both endpoints");
        }
        std::bitset<core_size> reached;
        for (std::size_t i = 0; i < core.size(); ++i) {
            reached[i] = (components.root(core[i]) == root);
        }
        return reached;
    }

    std::array<int, 3> counts(int anchor, const std::array<ArmBlock, 4>& arms) {
        std::array<int, 3> result{};
        for (int partner = 1; partner <= 3; ++partner) {
            const auto one = visits(anchor, arms[0], arms[partner]);
            const auto other = visits(anchor, arms[partner % 3 + 1], arms[(partner + 1) % 3 + 1]);
            result[partner - 1] = int((one & other).count());
            if (result[partner - 1] < 1) throw std::logic_error("The common anchor must be counted");
        }
        return result;
    }
};

void run_median(const std::array<double, 3>& coupling, int burn, int blocks, int sweeps,
                std::uint64_t root_seed, std::uint64_t bank_seed) {
    PhysicalGraph graph(length, coupling[0], {});
    const MedianCore core(graph, coupling);
    const int offset = (length - 5 * radius / 2) / 2;
    const auto geometry = make_geometry(graph.grid, radius, {offset, offset, offset});
    const auto weight = window_weight(radius);
    std::array<ForestChain, 4> chains{
        ForestChain(graph, bank_seed, bank_seed + 1),
        ForestChain(graph, bank_seed + 3, bank_seed + 4),
        ForestChain(graph, bank_seed + 6, bank_seed + 7),
        ForestChain(graph, bank_seed + 9, bank_seed + 10),
    };
    std::array<RNG, 4> reservoir_rng{
        RNG(bank_seed + 2), RNG(bank_seed + 5), RNG(bank_seed + 8), RNG(bank_seed + 11)
    };
    RNG root_rng(root_seed);
    ParityUnion parity(graph);
    PairReturn revisit(graph.grid.volume, core.sites);
    std::array<ArmBlock, 4> arms;
    for (auto& chain : chains) for (int step = 0; step < burn; ++step) chain.sweep(false);

    std::cout << "anchor,m0,m1,m2,m3,nz0,nz1,nz2,nz3,n01,n02,n03,median,product,reciprocal_product\n"
              << std::setprecision(17);
    for (int block = 0; block < blocks; ++block) {
        const std::size_t index = root_rng.rng() >> 58; // exact uniform draw among 64 labels
        const int w = core.sites[index];
        double product = 1;
        for (std::size_t i = 0; i < arms.size(); ++i) {
            arms[i].sample(chains[i], reservoir_rng[i], parity, core, w,
                           geometry[tetrahedra[0][i]], weight, sweeps);
            product *= arms[i].mean_mass;
        }
        std::array<int, 3> counts{};
        int median = 0;
        double reciprocal_product = 0;
        if (product > 0) {
            counts = revisit.counts(w, arms);
            auto sorted = counts;
            std::sort(sorted.begin(), sorted.end());
            median = sorted[1];
            reciprocal_product = product / median;
        }
        std::cout << index;
        for (const auto& arm : arms) std::cout << ',' << arm.mean_mass;
        for (const auto& arm : arms) std::cout << ',' << arm.nonzero_sweeps;
        for (int count : counts) std::cout << ',' << count;
        std::cout << ',' << median << ',' << product << ',' << reciprocal_product << '\n';
    }
}

} // namespace

#ifndef FOUR_ARM_MEDIAN_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 9) {
            throw std::runtime_error("usage: median beta J0 J1 burn anchors sweeps_per_arm root_seed bank_seed");
        }
        const std::array<double, 3> coupling{
            nonnegative_coupling(argv[1]), nonnegative_coupling(argv[2]), nonnegative_coupling(argv[3])
        };
        const int burn = parse_integer<int>(argv[4]);
        const int anchors = parse_integer<int>(argv[5]);
        const int sweeps = parse_integer<int>(argv[6]);
        const auto root_seed = parse_integer<std::uint64_t>(argv[7]);
        const auto bank_seed = parse_integer<std::uint64_t>(argv[8]);
        if (burn < 0 || anchors < 1 || sweeps < 1 || bank_seed > UINT64_MAX - 11
                || (root_seed >= bank_seed && root_seed <= bank_seed + 11)) {
            throw std::runtime_error("Expected nonnegative burn, positive sampling sizes, and distinct seeds");
        }
        run_median(coupling, burn, anchors, sweeps, root_seed, bank_seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

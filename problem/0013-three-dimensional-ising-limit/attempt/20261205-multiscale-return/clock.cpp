// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// Each little-endian record has w (float64), x (int32), i and k (uint32),
// followed by source counts [a], core labels [m], and 00 counts [k,a] (uint32).
#define FORCED_MEETING_NO_MAIN
#include "../20261205-forced-magnetic-contact/meeting.cpp"

namespace {

std::vector<int> centered_sites(const Grid& grid, int side) {
    const int origin = (grid.length - side) / 2;
    std::vector<int> sites;
    sites.reserve(side * side * side);
    for (int x = origin; x < origin + side; ++x) {
        for (int y = origin; y < origin + side; ++y) {
            for (int z = origin; z < origin + side; ++z) sites.push_back(grid.site(x, y, z));
        }
    }
    return sites;
}

std::vector<std::vector<int>> centered_annuli(const Grid& grid, int radius) {
    std::vector<std::vector<int>> annuli;
    for (int bound = 1; bound <= radius; bound *= 2) annuli.emplace_back();
    const int origin = (grid.length - 2 * radius) / 2;
    const int center_twice = grid.length - 1;
    for (int x = origin; x < origin + 2 * radius; ++x) {
        for (int y = origin; y < origin + 2 * radius; ++y) {
            for (int z = origin; z < origin + 2 * radius; ++z) {
                const int distance_twice = std::max({
                    std::abs(2 * x - center_twice),
                    std::abs(2 * y - center_twice),
                    std::abs(2 * z - center_twice),
                });
                int annulus = 0;
                for (int bound_twice = 2; distance_twice >= bound_twice; bound_twice *= 2) ++annulus;
                annuli[annulus].push_back(grid.site(x, y, z));
            }
        }
    }
    return annuli;
}

struct ClockSource {
    double weight = 0;
    std::int32_t x = -1;
    int y = -1;
};

struct ClockSourceSampler {
    std::vector<double> window_mass;
    std::vector<int> touched;

    explicit ClockSourceSampler(int volume) : window_mass(volume) {}

    ClockSource draw(const std::vector<int>& core, const std::vector<int>& window,
                     const std::vector<double>& weight, ForestChain& chain) {
        for (std::size_t i = 0; i < window.size(); ++i) {
            const int root = chain.cluster[window[i]];
            if (window_mass[root] == 0 && weight[i] > 0) touched.push_back(root);
            window_mass[root] += weight[i];
        }
        double total = 0;
        for (int u : core) total += window_mass[chain.cluster[u]];
        ClockSource result;
        result.weight = total / core.size();
        if (total > 0) {
            // The uniform core weight cancels in the conditional draw of x.
            double draw_x = chain.current_rng.unit() * total;
            for (std::size_t i = 0; i < core.size(); ++i) {
                const double mass = window_mass[chain.cluster[core[i]]];
                if (mass == 0) continue;
                result.x = std::int32_t(i);
                draw_x -= mass;
                if (draw_x < 0) break;
            }
            const int root = chain.cluster[core[result.x]];
            double draw_y = chain.current_rng.unit() * window_mass[root];
            for (std::size_t i = 0; i < window.size(); ++i) {
                if (chain.cluster[window[i]] != root || weight[i] == 0) continue;
                result.y = window[i];
                draw_y -= weight[i];
                if (draw_y < 0) break;
            }
        }
        for (int root : touched) window_mass[root] = 0;
        touched.clear();
        return result;
    }
};

struct Sprinkle {
    double probability;
    double rate;

    explicit Sprinkle(double beta)
        : probability(std::tanh(beta) * std::tanh(beta)), rate(-std::log1p(-probability)) {}

    template<typename Include>
    void draw(const std::vector<Edge>& bonds, RNG& rng, Include include) const {
        if (probability == 0) return;
        if (probability >= 0.25) {
            for (auto edge : bonds) if (rng.unit() < probability) include(edge);
            return;
        }
        // Go directly to each success in the independent Bernoulli edge field.
        std::size_t i = 0;
        while (i < bonds.size()) {
            const double gap = -std::log1p(-rng.unit()) / rate;
            if (gap >= double(bonds.size() - i)) break;
            i += std::size_t(gap);
            include(bonds[i++]);
        }
    }
};

void add_parity(ParityUnion& parity, const ForestChain& chain, RNG& rng, DSU& union_graph, int x, int y) {
    parity.parity(chain.forest, chain.chords, x, y, [&] { return rng.bit(); },
                  [&](Edge edge) { union_graph.join(edge.a, edge.b); });
}

template<typename T>
void write_values(const T* values, std::size_t count) {
    std::cout.write(reinterpret_cast<const char*>(values), std::streamsize(count * sizeof(T)));
}

struct ClockSummary {
    const std::vector<int>& core;
    const std::vector<std::vector<int>>& annuli;
    std::vector<int> root_label;
    std::vector<int> labeled_roots;
    std::vector<std::uint32_t> labels;
    std::vector<std::uint32_t> counts;
    std::vector<std::uint32_t> source_counts;

    ClockSummary(int volume, const std::vector<int>& core, const std::vector<std::vector<int>>& annuli)
        : core(core), annuli(annuli), root_label(volume, -1), labels(core.size()), source_counts(annuli.size()) {}

    void write(DSU& no_source, DSU& with_source, const ClockSource& source, std::uint32_t window) {
        for (std::size_t i = 0; i < core.size(); ++i) {
            const int root = no_source.root(core[i]);
            if (root_label[root] < 0) {
                root_label[root] = int(labeled_roots.size());
                labeled_roots.push_back(root);
            }
            labels[i] = root_label[root];
        }
        const auto components = std::uint32_t(labeled_roots.size());
        counts.assign(components * annuli.size(), 0);
        std::fill(source_counts.begin(), source_counts.end(), 0);
        const int source_root = source.x >= 0 ? with_source.root(core[source.x]) : -1;
        for (std::size_t annulus = 0; annulus < annuli.size(); ++annulus) {
            for (int u : annuli[annulus]) {
                const int label = root_label[no_source.root(u)];
                if (label >= 0) ++counts[label * annuli.size() + annulus];
                if (source_root >= 0 && with_source.root(u) == source_root) ++source_counts[annulus];
            }
        }
        for (int root : labeled_roots) root_label[root] = -1;
        labeled_roots.clear();
        write_values(&source.weight, 1);
        write_values(&source.x, 1);
        write_values(&window, 1);
        write_values(&components, 1);
        write_values(source_counts.data(), source_counts.size());
        write_values(labels.data(), labels.size());
        write_values(counts.data(), counts.size());
        if (!std::cout) throw std::runtime_error("failed to write clock record");
    }
};

void run_clock(int length, int side, double beta, int burn, int samples,
               const std::array<std::uint64_t, 5>& seeds) {
    static_assert(sizeof(double) == 8 && std::numeric_limits<double>::is_iec559, "expected IEEE binary64");
    const std::uint16_t endian_check = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian_check) != 1) {
        throw std::runtime_error("binary output requires a little-endian host");
    }
    const PhysicalGraph graph(length, beta, {});
    ForestChain first(graph, seeds[0], seeds[2]), second(graph, seeds[1], seeds[3]);
    RNG sprinkle_rng(seeds[4]);
    const Sprinkle sprinkle(beta);
    ParityUnion parity(graph);
    DSU& no_source = parity.components;
    DSU with_source(graph.grid.volume);

    const auto core = centered_sites(graph.grid, side / 2);
    const auto annuli = centered_annuli(graph.grid, side);
    const int offset = (length - 5 * side / 2) / 2;
    const auto geometry = make_geometry(graph.grid, side, {offset, offset, offset});
    const auto weight = window_weight(side);
    ClockSourceSampler sampler(graph.grid.volume);
    ClockSummary summary(graph.grid.volume, core, annuli);
    for (int i = 0; i < burn; ++i) {
        first.sweep(false);
        second.sweep(false);
    }
    for (int i = 0; i < samples; ++i) {
        first.sweep(true);
        second.sweep(true);
        const auto window = std::uint32_t(i % 4);
        const auto source = sampler.draw(core, geometry[tetrahedra[0][window]], weight, first);

        // The second parity and the independent sprinkle are common to both marginals.
        no_source.clear();
        add_parity(parity, second, second.current_rng, no_source, 0, 0);
        sprinkle.draw(graph.grid.bonds, sprinkle_rng, [&](Edge edge) { no_source.join(edge.a, edge.b); });
        if (source.x >= 0) {
            with_source.p = no_source.p;
            // Reusing the first chord bits couples two uniform cosets of the cycle space.
            // Leave the advancing RNG stream with the sourceless draw.
            RNG shared_chords = first.current_rng;
            add_parity(parity, first, shared_chords, with_source, core[source.x], source.y);
            if (with_source.root(core[source.x]) != with_source.root(source.y)) {
                throw std::logic_error("source parity did not join the selected endpoints");
            }
        }
        add_parity(parity, first, first.current_rng, no_source, 0, 0);
        summary.write(no_source, with_source, source, window);
    }
}

} // namespace

#ifndef MULTISCALE_CLOCK_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 11) {
            throw std::runtime_error("usage: clock L R beta burn sweeps fk1 fk2 parity1 parity2 sprinkle");
        }
        const int length = parse_integer<int>(argv[1]);
        const int radius = parse_integer<int>(argv[2]);
        if ((radius != 4 && radius != 8 && radius != 16) || length != 6 * radius) {
            throw std::runtime_error("R must be 4, 8 or 16 and L must equal 6R");
        }
        const double beta = nonnegative_coupling(argv[3]);
        const int burn = parse_integer<int>(argv[4]);
        const int samples = parse_integer<int>(argv[5]);
        if (burn < 0 || samples <= 0) throw std::runtime_error("expected burn >= 0 and sweeps > 0");
        std::array<std::uint64_t, 5> seeds{};
        for (std::size_t j = 0; j < seeds.size(); ++j) seeds[j] = parse_integer<std::uint64_t>(argv[6 + j]);
        auto sorted = seeds;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::runtime_error("the five seeds must be distinct");
        }
        run_clock(length, radius, beta, burn, samples, seeds);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

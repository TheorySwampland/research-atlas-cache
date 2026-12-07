// Larger equal-geometry boxes, with independent magnetic parent pools.
#define SEAM_HOLE_SOURCE_CUT_NO_MAIN
#include "seam-hole-source-cut.cpp"

namespace {

class Pilot {
public:
    Pilot(const Layout& l, std::uint64_t seed) : layout(l), chain(l, seed), first_mass(l.graph.n) {}

    void sweep(int steps) {
        for (int i = 0; i < steps; ++i) chain.sweep();
    }

    void read() {
        std::fill(first_mass.begin(), first_mass.end(), std::array<int, 2>{});
        for (int v : layout.windows[0]) {
            ++first_mass[chain.root(v)][0];
            ++first_mass[chain.root(layout.mirror[v])][1];
        }
        for (int v : layout.windows[1]) {
            const auto& a = first_mass[chain.root(v)];
            const auto& b = first_mass[chain.root(layout.mirror[v])];
            same += a[0] + b[1];
            cross += a[1] + b[0];
        }
        variance += chain.window_variance();
    }

    std::int64_t same = 0, cross = 0;
    double variance = 0.;

private:
    const Layout& layout;
    ParentFK chain;
    std::vector<std::array<int, 2>> first_mass;
};

enum Hit { direct, projected, off_face, off_terminals, surviving_terminals, hit_fields };
constexpr std::array<const char*, hit_fields> hit_names{
    "direct", "projected", "off_face", "off_terminals", "surviving_terminals"
};

struct RootMask {
    int a, b;
    std::vector<std::uint64_t> physical, folded;
};

RootMask pack(const Layout& l, const SourceSupport& source, int a, int b) {
    RootMask out{a, b, std::vector<std::uint64_t>((l.graph.n + 63) / 64),
                 std::vector<std::uint64_t>((l.half + 63) / 64)};
    for (int v = 0; v < l.graph.n; ++v) {
        if (source.masks[0][v]) out.physical[v / 64] |= std::uint64_t{1} << (v % 64);
        if (v < l.half && source.masks[1][v]) out.folded[v / 64] |= std::uint64_t{1} << (v % 64);
    }
    return out;
}

class Overlap {
public:
    explicit Overlap(const Layout& l) : face((l.graph.n + 63) / 64) {
        for (int v = l.half - l.plane; v < l.half + l.plane; ++v) {
            face[v / 64] |= std::uint64_t{1} << (v % 64);
        }
    }

    std::array<bool, hit_fields> read(const RootMask& a, const RootMask& b) const {
        std::array<bool, hit_fields> hit{};
        const std::array terminals{a.a, a.b, b.a, b.b};
        for (std::size_t k = 0; k < a.physical.size(); ++k) {
            const auto common = a.physical[k] & b.physical[k];
            if (!common) continue;
            hit[direct] = true;
            hit[off_face] |= (common & ~face[k]) != 0;
            auto interior = common;
            for (int v : terminals) {
                if (static_cast<std::size_t>(v / 64) == k) interior &= ~(std::uint64_t{1} << (v % 64));
            }
            hit[off_terminals] |= interior != 0;
        }
        for (std::size_t k = 0; k < a.folded.size() && !hit[projected]; ++k) {
            hit[projected] = (a.folded[k] & b.folded[k]) != 0;
        }
        const auto contains = [](const RootMask& root, int v) { return (root.physical[v / 64] >> (v % 64)) & 1; };
        hit[surviving_terminals] = hit[direct] && !contains(a, b.a) && !contains(a, b.b)
                                              && !contains(b, a.a) && !contains(b, a.b);
        return hit;
    }

private:
    std::vector<std::uint64_t> face;
};

struct SinglePool {
    std::vector<std::uint64_t> prefix;
    std::vector<RootMask> masks;
    std::uint64_t weight = 0, square = 0;

    void add(RootMask root, std::uint64_t count) {
        weight += count;
        square += count * count;
        prefix.push_back(weight);
        masks.push_back(std::move(root));
    }

    const RootMask& draw(Rng& rng) const {
        std::uniform_int_distribution<std::uint64_t> ticket(0, weight - 1);
        const auto item = std::upper_bound(prefix.begin(), prefix.end(), ticket(rng));
        return masks[item - prefix.begin()];
    }
};

struct CrossPoolTotals {
    std::uint64_t combinations = 0, mass = 0;
    long double block_square = 0., first_square = 0., second_square = 0.;
    int positive_blocks = 0, draws = 0;
    std::array<double, hit_fields> hits{};
};

class CrossBlocks {
public:
    CrossBlocks(const Layout& l, int width)
        : layout(l), nwindow(l.windows[0].size()), cells(nwindow * nwindow),
          first_snapshots(width), second_snapshots(width), list_head(l.graph.n), list_next(nwindow),
          first_weights(width), second_weights(width), source_a(l), source_b(l), overlap(l) {}

    void add(ParentFK& first, ParentFK& second, int index) {
        record(first, index, 0);
        record(second, index, 1);
    }

    void close(int active_parents, int draws, Rng& pick, Rng& first_rng, Rng& second_rng,
               CrossPoolTotals& totals) {
        totals.combinations += static_cast<std::uint64_t>(active_parents) * active_parents;
        std::fill(first_weights.begin(), first_weights.end(), 0);
        std::fill(second_weights.begin(), second_weights.end(), 0);
        prefix.clear();
        choices.clear();
        std::uint64_t weight = 0;
        for (int label : touched) {
            const auto& a = cells[label].parents[0];
            const auto& b = cells[label].parents[1];
            if (a.empty() || b.empty()) continue;
            weight += a.size() * b.size();
            choices.push_back(label);
            prefix.push_back(weight);
            for (int index : a) first_weights[index] += b.size();
            for (int index : b) second_weights[index] += a.size();
        }
        if (weight) {
            ++totals.positive_blocks;
            totals.mass += weight;
            totals.block_square += static_cast<long double>(weight) * weight;
            for (int k = 0; k < active_parents; ++k) {
                totals.first_square += static_cast<long double>(first_weights[k]) * first_weights[k];
                totals.second_square += static_cast<long double>(second_weights[k]) * second_weights[k];
            }
            draw_sources(weight, draws, pick, first_rng, second_rng, totals);
        }
        for (int label : touched) {
            cells[label].parents[0].clear();
            cells[label].parents[1].clear();
        }
        touched.clear();
    }

private:
    struct Cell { std::array<std::vector<int>, 2> parents; };
    struct Snapshot { std::vector<int> tree, extra; };
    const Layout& layout;
    int nwindow;
    std::vector<Cell> cells;
    std::vector<Snapshot> first_snapshots, second_snapshots;
    std::vector<int> list_head, list_next, touched, choices;
    std::vector<std::uint64_t> first_weights, second_weights, prefix;
    SourceSupport source_a, source_b;
    Overlap overlap;

    void record(ParentFK& fk, int index, int color) {
        std::fill(list_head.begin(), list_head.end(), -1);
        for (int j = 0; j < nwindow; ++j) {
            const int mark = layout.windows[1][j];
            const int root = fk.root(color ? mark : layout.mirror[mark]);
            list_next[j] = list_head[root];
            list_head[root] = j;
        }
        bool eligible = false;
        for (int i = 0; i < nwindow; ++i) {
            const int mark = layout.windows[0][i];
            const int root = fk.root(color ? layout.mirror[mark] : mark);
            for (int j = list_head[root]; j >= 0; j = list_next[j]) {
                const int label = i * nwindow + j;
                auto& cell = cells[label];
                if (cell.parents[0].empty() && cell.parents[1].empty()) touched.push_back(label);
                cell.parents[color].push_back(index);
                eligible = true;
            }
        }
        if (eligible) {
            auto& snapshot = (color ? second_snapshots : first_snapshots)[index];
            snapshot.tree = fk.tree;
            snapshot.extra = fk.extra;
        }
    }

    void draw_sources(std::uint64_t weight, int draws, Rng& pick, Rng& first_rng, Rng& second_rng,
                      CrossPoolTotals& totals) {
        std::uniform_int_distribution<std::uint64_t> ticket(0, weight - 1);
        std::array<int, hit_fields> hits{};
        for (int n = 0; n < draws; ++n) {
            const auto selected = std::upper_bound(prefix.begin(), prefix.end(), ticket(pick));
            const int label = choices[selected - prefix.begin()];
            const auto& cell = cells[label];
            std::uniform_int_distribution<std::size_t> select_a(0, cell.parents[0].size() - 1);
            std::uniform_int_distribution<std::size_t> select_b(0, cell.parents[1].size() - 1);
            const auto& a = first_snapshots[cell.parents[0][select_a(pick)]];
            const auto& b = second_snapshots[cell.parents[1][select_b(pick)]];
            const int i = layout.windows[0][label / nwindow], j = layout.windows[1][label % nwindow];
            source_a.draw(a.tree, a.extra, i, layout.mirror[j], first_rng);
            source_b.draw(b.tree, b.extra, j, layout.mirror[i], second_rng);
            const auto result = overlap.read(pack(layout, source_a, i, layout.mirror[j]),
                                             pack(layout, source_b, j, layout.mirror[i]));
            for (int k = 0; k < hit_fields; ++k) hits[k] += result[k];
        }
        totals.draws += draws;
        for (int k = 0; k < hit_fields; ++k) totals.hits[k] += static_cast<double>(weight) * hits[k] / draws;
    }
};

class LargeTrial {
public:
    LargeTrial(const Layout& l, std::uint64_t seed, int block)
        : layout(l), pool_first_rng(seed ^ 0x178f8614e550ea6fULL), pool_second_rng(seed ^ 0xf62f8cb8f3052461ULL),
          product_rng(seed ^ 0x3367d3895f7fb098ULL), cross_pick(seed ^ 0xcd51c2acc0abe176ULL),
          cross_first_rng(seed ^ 0xdd448ace820e350cULL), cross_second_rng(seed ^ 0x812bd23fc180ce5dULL),
          first(l, seed ^ 0x90192ab7ef886b98ULL), second(l, seed ^ 0x4f8775d23b119bceULL),
          source_a(l), source_b(l), cross(l, block), overlap(l), first_mass(l.graph.n), block(block) {}

    void run(int burn, int draws, int thin, int product_draws, int cross_draws) {
        sweep(burn);
        for (int n = 0; n < draws; ++n) {
            sweep(thin);
            read_parent(first);
            read_parent(second);
            save_source(first, source_a, 0, pool_first_rng, left);
            save_source(second, source_b, 1, pool_second_rng, right);
            const int index = n % block;
            cross.add(first, second, index);
            if (index == block - 1 || n + 1 == draws) {
                cross.close(index + 1, cross_draws, cross_pick, cross_first_rng, cross_second_rng, crossed);
            }
        }
        if (!left.weight || !right.weight) return;
        straight_draws = product_draws;
        for (int n = 0; n < product_draws; ++n) {
            const auto& a = left.draw(product_rng);
            const auto& b = right.draw(product_rng);
            const auto hit = overlap.read(a, b);
            for (int k = 0; k < hit_fields; ++k) straight[k] += hit[k];
        }
    }

    SinglePool left, right;
    std::int64_t twice_b = 0;
    double variance = 0.;
    CrossPoolTotals crossed;
    std::array<int, hit_fields> straight{};
    int straight_draws = 0;

private:
    const Layout& layout;
    Rng pool_first_rng, pool_second_rng, product_rng, cross_pick, cross_first_rng, cross_second_rng;
    ParentFK first, second;
    SourceSupport source_a, source_b;
    CrossBlocks cross;
    Overlap overlap;
    std::vector<std::array<int, 2>> first_mass;
    std::vector<int> marks;
    int block;

    void sweep(int steps) {
        for (int j = 0; j < steps; ++j) {
            first.sweep();
            second.sweep();
        }
    }

    void read_parent(ParentFK& fk) {
        std::fill(first_mass.begin(), first_mass.end(), std::array<int, 2>{});
        for (int v : layout.windows[0]) {
            ++first_mass[fk.root(v)][0];
            ++first_mass[fk.root(layout.mirror[v])][1];
        }
        for (int v : layout.windows[1]) {
            twice_b += first_mass[fk.root(v)][1] + first_mass[fk.root(layout.mirror[v])][0];
        }
        variance += fk.window_variance();
    }

    void save_source(ParentFK& fk, SourceSupport& support, int window, Rng& rng, SinglePool& pool) {
        fk.mirrored(window, marks);
        if (marks.empty()) return;
        std::uniform_int_distribution<std::size_t> choose(0, marks.size() - 1);
        const int i = marks[choose(rng)];
        support.draw(fk, i, rng);
        pool.add(pack(layout, support, i, layout.mirror[i]), marks.size());
    }
};

} // namespace

int main(int argc, char** argv) {
    const std::string_view mode = argc > 1 ? argv[1] : "";
    if ((mode != "--pilot" || argc != 8) && (mode != "--main" || argc != 11)) {
        throw std::invalid_argument("expected --pilot or --main L seed burn draws thinning seam-strength [block product-draws cross-draws]");
    }
    const int side = std::stoi(argv[2]), burn = std::stoi(argv[4]), draws = std::stoi(argv[5]), thin = std::stoi(argv[6]);
    const auto seed = std::stoull(argv[3]);
    const double strength = std::stod(argv[7]);
    if (side < 8 || side % 8 || burn < 0 || draws <= 0 || thin <= 0 || !(strength >= 0 && strength <= beta)) {
        throw std::invalid_argument("invalid equal-geometry pilot parameters");
    }
    const Graph graph(side, false);
    const Layout layout(graph, side, strength);
    if (mode == "--main") {
        const int block = std::stoi(argv[8]), product_draws = std::stoi(argv[9]), cross_draws = std::stoi(argv[10]);
        if (block < 1 || product_draws < 1 || cross_draws < 1) throw std::invalid_argument("invalid pool sizes");
        LargeTrial trial(layout, seed, block);
        trial.run(burn, draws, thin, product_draws, cross_draws);
        std::cout << "side\tseed\twindow_size\tdraws\tvariance\ttwice_b\tleft_weight\tleft_weight_square"
                  << "\tright_weight\tright_weight_square\tleft_positive\tright_positive\tstraight_draws"
                  << "\tcross_combinations\tcross_mass\tcross_block_square\tcross_first_square\tcross_second_square"
                  << "\tcross_positive_blocks\tcross_draws";
        for (const auto* name : hit_names) std::cout << "\tstraight_" << name << "\tcross_" << name;
        std::cout << '\n' << std::setprecision(17) << side << '\t' << seed << '\t' << layout.windows[0].size() << '\t'
                  << draws << '\t' << trial.variance << '\t' << trial.twice_b << '\t' << trial.left.weight << '\t'
                  << trial.left.square << '\t' << trial.right.weight << '\t' << trial.right.square << '\t'
                  << trial.left.masks.size() << '\t' << trial.right.masks.size() << '\t' << trial.straight_draws << '\t'
                  << trial.crossed.combinations << '\t' << trial.crossed.mass << '\t' << trial.crossed.block_square << '\t'
                  << trial.crossed.first_square << '\t' << trial.crossed.second_square << '\t' << trial.crossed.positive_blocks
                  << '\t' << trial.crossed.draws;
        for (int k = 0; k < hit_fields; ++k) std::cout << '\t' << trial.straight[k] << '\t' << trial.crossed.hits[k];
        std::cout << '\n';
        return 0;
    }
    Pilot pilot(layout, seed);
    pilot.sweep(burn);
    for (int i = 0; i < draws; ++i) {
        pilot.sweep(thin);
        pilot.read();
    }
    std::cout << "side\tseed\twindow_size\tdraws\tsame\tcross\tvariance\n" << std::setprecision(17)
              << side << '\t' << seed << '\t' << layout.windows[0].size() << '\t' << draws << '\t'
              << pilot.same << '\t' << pilot.cross << '\t' << pilot.variance << '\n';
}

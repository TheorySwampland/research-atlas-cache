#include <functional>

#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

struct ChildSupport {
    std::array<int, 8> score{};
    unsigned hard_mask = 0;
    int mass = 0;
};

struct Level {
    int passed_blocks = 0;
    int usable_clusters = 0;
    int max_score = 0;
    int max_mass = 0;
    int max_hard_arity = 0;
    std::int64_t sum_block_max_score_square = 0;
    std::int64_t sum_block_max_mass_square = 0;
    std::array<int, 9> best_hard_arity{};
};

class SpatialPath {
public:
    SpatialPath(const Graph& g, int side)
        : g(g), side(side), components(g.n), edge_level(g.edges.size()),
          score(g.n), mass(g.n), usable(g.n), stamp(g.n), support(g.n),
          block_score(g.n / 8), block_mass(g.n / 8), block_arity(g.n / 8) {
        for (int block = 2; block <= side; block *= 2) {
            edges_by_level.emplace_back();
            result.emplace_back();
        }
        for (std::size_t e = 0; e < g.edges.size(); ++e) {
            const auto [a, b] = g.edges[e];
            const auto v = coordinates(a);
            const auto w = coordinates(b);
            const int difference = (v[0] ^ w[0]) | (v[1] ^ w[1]) | (v[2] ^ w[2]);
            int level = 0;
            for (int crossing = difference >> 1; crossing > 0; crossing >>= 1) ++level;
            edge_level[e] = level;
        }
    }

    const std::vector<Level>& read(const std::vector<int>& a, const std::vector<int>& b) {
        for (auto& edges : edges_by_level) edges.clear();
        for (const auto* active : {&a, &b}) {
            for (int e : *active) edges_by_level[edge_level[e]].push_back(e);
        }
        components.reset();
        open_seams(0);
        roots.clear();
        std::fill(mass.begin(), mass.end(), 0);
        for (int i = 0; i < g.n; ++i) {
            const int r = components.root(i);
            if (mass[r]++ != 0) continue;
            roots.push_back(r);
            score[r] = 1;
            usable[r] = 1;
        }
        result[0] = observe(0, 1);
        std::fill(stamp.begin(), stamp.end(), 0);
        int target = 1;
        for (int level = 1; level < static_cast<int>(result.size()); ++level) {
            target *= 3;
            open_seams(level);
            next.clear();
            for (int r : roots) {
                const int parent = components.root(r);
                if (stamp[parent] != level) {
                    stamp[parent] = level;
                    support[parent] = {};
                    next.push_back(parent);
                }
                const auto coord = coordinates(r);
                const int child = (((coord[0] >> level) & 1) << 2)
                                | (((coord[1] >> level) & 1) << 1)
                                | ((coord[2] >> level) & 1);
                auto& info = support[parent];
                info.score[child] = std::max(info.score[child], score[r]);
                if (usable[r]) info.hard_mask |= 1U << child;
                info.mass += mass[r];
            }
            for (int p : next) {
                auto& info = support[p];
                std::partial_sort(info.score.begin(), info.score.begin() + 3,
                                  info.score.end(), std::greater<int>());
                score[p] = info.score[0] + info.score[1] + info.score[2];
                mass[p] = info.mass;
                usable[p] = count_bits(info.hard_mask) >= 3;
                if (score[p] > mass[p] || (score[p] == target) != static_cast<bool>(usable[p])) {
                    throw std::logic_error("recursive score invariant failed");
                }
            }
            roots.swap(next);
            result[level] = observe(level, target);
        }
        return result;
    }

private:
    std::array<int, 3> coordinates(int i) const {
        return {i / (side * side), (i / side) % side, i % side};
    }

    static int count_bits(unsigned mask) {
        int count = 0;
        for (; mask > 0; mask &= mask - 1) ++count;
        return count;
    }

    void open_seams(int level) {
        for (int e : edges_by_level[level]) {
            const auto [a, b] = g.edges[e];
            components.join(a, b);
        }
    }

    Level observe(int level, int target) {
        const int shift = level + 1;
        const int grid = side >> shift;
        const int nblocks = grid * grid * grid;
        std::fill_n(block_score.begin(), nblocks, 0);
        std::fill_n(block_mass.begin(), nblocks, 0);
        std::fill_n(block_arity.begin(), nblocks, 0);
        Level outcome;
        for (int r : roots) {
            const auto v = coordinates(r);
            const int block = ((v[0] >> shift) * grid + (v[1] >> shift)) * grid + (v[2] >> shift);
            const int arity = level > 0 ? count_bits(support[r].hard_mask) : 0;
            outcome.usable_clusters += usable[r];
            block_arity[block] = std::max(block_arity[block], arity);
            block_score[block] = std::max(block_score[block], score[r]);
            block_mass[block] = std::max(block_mass[block], mass[r]);
        }
        for (int i = 0; i < nblocks; ++i) {
            outcome.passed_blocks += block_score[i] == target;
            outcome.max_score = std::max(outcome.max_score, block_score[i]);
            outcome.max_mass = std::max(outcome.max_mass, block_mass[i]);
            outcome.max_hard_arity = std::max(outcome.max_hard_arity, block_arity[i]);
            outcome.sum_block_max_score_square += static_cast<std::int64_t>(block_score[i]) * block_score[i];
            outcome.sum_block_max_mass_square += static_cast<std::int64_t>(block_mass[i]) * block_mass[i];
            ++outcome.best_hard_arity[block_arity[i]];
        }
        return outcome;
    }

    const Graph& g;
    int side;
    Components components;
    std::vector<int> edge_level;
    std::vector<std::vector<int>> edges_by_level;
    std::vector<int> score;
    std::vector<int> mass;
    std::vector<unsigned char> usable;
    std::vector<int> stamp;
    std::vector<ChildSupport> support;
    std::vector<int> roots;
    std::vector<int> next;
    std::vector<int> block_score;
    std::vector<int> block_mass;
    std::vector<int> block_arity;
    std::vector<Level> result;
};

void self_check() {
    constexpr int side = 8;
    const Graph g(side, false);
    SpatialPath path(g, side);
    const Level empty = path.read({}, {}).back();
    if (empty.max_score != 1 || empty.max_mass != 1 || empty.passed_blocks != 0) {
        throw std::logic_error("empty graph failed");
    }
    std::vector<int> a;
    std::vector<int> b;
    std::vector<int> line;
    for (int e = 0; e < static_cast<int>(g.edges.size()); ++e) {
        (e % 2 == 0 ? a : b).push_back(e);
        const auto [u, v] = g.edges[e];
        if (u % (side * side) == 0 && v % (side * side) == 0) line.push_back(e);
    }
    const Level full = path.read(a, b).back();
    if (full.max_score != 9 || full.max_mass != g.n || full.passed_blocks != 1
        || full.max_hard_arity != 8) {
        throw std::logic_error("all two-color edges failed");
    }
    const Level thin = path.read(line, {}).back();
    if (thin.max_score != 4 || thin.max_mass != side || thin.passed_blocks != 0) {
        throw std::logic_error("one-dimensional crossing failed");
    }
    std::cout << "empty, two-color full cube, and thin crossing passed\n";
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-check") {
            self_check();
            return 0;
        }
        if (argc != 9) {
            throw std::invalid_argument("expected side beta fk1 fk2 cycle1 cycle2 burn kept");
        }
        const int side = std::stoi(argv[1]);
        const double beta = std::stod(argv[2]);
        const int burn = std::stoi(argv[7]);
        const int kept = std::stoi(argv[8]);
        if (side < 2 || side > 128 || (side & (side - 1)) || !std::isfinite(beta)
            || beta < 0 || beta > 5 || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid sampling parameters");
        }
        const Graph graph(side, false);
        FKChain a(graph, beta, std::stoull(argv[3]));
        FKChain b(graph, beta, std::stoull(argv[4]));
        Rng rng_a(std::stoull(argv[5]));
        Rng rng_b(std::stoull(argv[6]));
        Parity pa(graph.n, graph.edges);
        Parity pb(graph.n, graph.edges);
        SpatialPath path(graph, side);
        for (int i = -burn; i < kept; ++i) {
            a.sweep();
            b.sweep();
            if (i < 0) continue;
            pa.sample(a.tree, a.non_tree, 0, 0, rng_a);
            pb.sample(b.tree, b.non_tree, 0, 0, rng_b);
            for (const auto& level : path.read(pa.odd, pb.odd)) {
                std::cout << level.passed_blocks << ',' << level.usable_clusters << ','
                          << level.max_score << ',' << level.max_mass << ',' << level.max_hard_arity
                          << ',' << level.sum_block_max_score_square << ','
                          << level.sum_block_max_mass_square;
                for (int count : level.best_hard_arity) std::cout << ',' << count;
                std::cout << '\n';
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

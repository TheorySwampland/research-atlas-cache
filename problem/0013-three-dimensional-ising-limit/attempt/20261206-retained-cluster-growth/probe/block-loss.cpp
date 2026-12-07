#define main separator_spin_cli
#include "separator-spin.cpp"
#undef main

namespace {

constexpr double numerical_tolerance = 2e-9;

struct Model {
    Matrix coupling;
    std::vector<double> weight;
    std::vector<Star> stars;
    std::vector<Bits> adjacency;
};

Bits bit(int vertex) { return Bits{1} << vertex; }

Model read_model(int size, int edges, int stars) {
    if (size < 1 || size > 64 || edges < 0 || stars < 0) throw std::runtime_error("invalid factor graph shape");
    Model graph{Matrix(size, std::vector<double>(size)), std::vector<double>(size), {}, std::vector<Bits>(size)};
    for (double& mass : graph.weight)
        if (!(std::cin >> mass) || mass < 0 || !std::isfinite(mass)) throw std::runtime_error("invalid seed weight");
    for (int i = 0; i < edges; ++i) {
        int a, b;
        double j, bonus;
        if (!(std::cin >> a >> b >> j >> bonus) || a < 0 || b >= size || a >= b || j <= 0 || bonus < 0
            || !std::isfinite(j) || !std::isfinite(bonus)) throw std::runtime_error("invalid pair coupling");
        graph.adjacency[a] |= bit(b);
        graph.adjacency[b] |= bit(a);
        graph.coupling[a][b] += j;
        graph.coupling[b][a] += j;
        const double credit = -.5 * std::expm1(-2 * j) * bonus;
        graph.weight[a] += credit;
        graph.weight[b] += credit;
    }
    for (int i = 0; i < stars; ++i) {
        int degree, copies;
        double mass;
        if (!(std::cin >> degree >> copies >> mass) || degree < 3 || degree > size || copies < 1 || mass < 0
            || !std::isfinite(mass)) throw std::runtime_error("invalid star profile");
        Star star{{}, copies, mass};
        Bits support = 0;
        for (int arm = 0; arm < degree; ++arm) {
            int v;
            double j;
            if (!(std::cin >> v >> j) || v < 0 || v >= size || j <= 0 || !std::isfinite(j) || (support & bit(v)))
                throw std::runtime_error("invalid star incidence");
            support |= bit(v);
            star.arms.push_back({v, j, -std::expm1(-2 * j)});
        }
        for (const auto& arm : star.arms) graph.adjacency[arm.site] |= support & ~bit(arm.site);
        graph.stars.push_back(std::move(star));
    }
    return graph;
}

class PrimalBlocks {
public:
    explicit PrimalBlocks(const std::vector<Bits>& adjacency)
        : adjacency_(adjacency), entered_(adjacency.size()), low_(adjacency.size()) {
        for (int a = 0; a < static_cast<int>(adjacency.size()); ++a) {
            if (entered_[a]) continue;
            ++components;
            visit(a, -1);
            if (!edges_.empty()) throw std::logic_error("unclosed block edge stack");
        }
    }

    std::vector<Bits> blocks;
    int components = 0;

private:
    const std::vector<Bits>& adjacency_;
    std::vector<int> entered_, low_;
    std::vector<std::pair<int, int>> edges_;
    int time_ = 0;

    void visit(int a, int parent) {
        entered_[a] = low_[a] = ++time_;
        for (Bits neighbors = adjacency_[a]; neighbors; neighbors &= neighbors - 1) {
            const int b = std::countr_zero(neighbors);
            if (b == parent) continue;
            if (!entered_[b]) {
                edges_.emplace_back(a, b);
                visit(b, a);
                low_[a] = std::min(low_[a], low_[b]);
                if (low_[b] >= entered_[a]) {
                    Bits support = 0;
                    std::pair<int, int> edge;
                    do {
                        edge = edges_.back();
                        edges_.pop_back();
                        support |= bit(edge.first) | bit(edge.second);
                    } while (edge != std::pair{a, b});
                    blocks.push_back(support);
                }
            } else if (entered_[b] < entered_[a]) {
                low_[a] = std::min(low_[a], entered_[b]);
                edges_.emplace_back(a, b);
            }
        }
    }
};

double bounded(double value, double maximum) {
    if (!std::isfinite(value) || value < -numerical_tolerance || value > maximum + numerical_tolerance)
        throw std::runtime_error("local response outside ferromagnetic bounds");
    return std::clamp(value, 0., maximum);
}

struct Block {
    std::vector<int> vertices;
    std::vector<int> stars;
    Matrix correlation, star_response;
};

double aligned_unit(const Star& star) {
    double sum = 0;
    for (const auto& a : star.arms) sum += a.j;
    return std::tanh(sum);
}

Block solve_block(const Model& graph, Bits support, std::vector<int> marks) {
    Block block;
    block.stars = std::move(marks);
    for (Bits vertices = support; vertices; vertices &= vertices - 1)
        block.vertices.push_back(std::countr_zero(vertices));
    const int size = static_cast<int>(block.vertices.size());
    block.correlation.assign(size, std::vector<double>(size));
    if (size == 2) {
        if (!block.stars.empty()) throw std::logic_error("a high-degree star was assigned to a bridge");
        const double value = std::tanh(graph.coupling[block.vertices[0]][block.vertices[1]]);
        block.correlation = {{1., value}, {value, 1.}};
        return block;
    }

    Matrix coupling(size, std::vector<double>(size));
    std::vector<Bits> adjacency(size);
    for (int a = 0; a < size; ++a)
        for (int b = 0; b < size; ++b) {
            coupling[a][b] = graph.coupling[block.vertices[a]][block.vertices[b]];
            if (graph.adjacency[block.vertices[a]] & bit(block.vertices[b])) adjacency[a] |= bit(b);
        }
    std::vector<Star> stars;
    for (const int id : block.stars) {
        auto star = graph.stars[id];
        star.mass = 0;
        for (auto& arm : star.arms)
            arm.site = std::lower_bound(block.vertices.begin(), block.vertices.end(), arm.site) - block.vertices.begin();
        stars.push_back(std::move(star));
    }
    int width;
    const auto layout = elimination(adjacency, width);
    if (width > 18) throw std::runtime_error("block-local exact elimination width exceeds 18");
    std::vector<double> marks_on_vertices(size);
    for (int target = 0; target < size; ++target) {
        marks_on_vertices[target] = 1;
        auto bags = layout;
        const auto values = responses(coupling, marks_on_vertices, stars, bags);
        for (int a = 0; a < size; ++a) block.correlation[a][target] = bounded(values[a], 1.);
        marks_on_vertices[target] = 0;
    }
    for (std::size_t target = 0; target < stars.size(); ++target) {
        stars[target].mass = 1;
        auto bags = layout;
        auto values = responses(coupling, marks_on_vertices, stars, bags);
        for (auto& value : values) value = bounded(value, aligned_unit(stars[target]));
        block.star_response.push_back(std::move(values));
        stars[target].mass = 0;
    }
    return block;
}

struct Path {
    double live = 1, bridge = 0, cycle = 0;
};

struct Budget {
    double response = 0, aligned = 0, bridge = 0, cycle = 0, star_local = 0, star_aligned = 0;
    int vertices = 0, bridges = 0, cycles = 0;
};

class BlockTree {
public:
    BlockTree(const Model& graph, const std::vector<Bits>& supports)
        : graph_(graph), incident_(graph.weight.size()) {
        std::vector<std::vector<int>> mark_ids(supports.size());
        for (int mark = 0; mark < static_cast<int>(graph.stars.size()); ++mark) {
            Bits sites = 0;
            for (const auto& arm : graph.stars[mark].arms) sites |= bit(arm.site);
            int owner = -1;
            for (int b = 0; b < static_cast<int>(supports.size()); ++b) {
                if ((sites & supports[b]) != sites) continue;
                if (owner >= 0) throw std::logic_error("star has multiple primal blocks");
                owner = b;
            }
            if (owner < 0) throw std::logic_error("star missing from its primal block");
            mark_ids[owner].push_back(mark);
        }
        for (std::size_t b = 0; b < supports.size(); ++b) {
            auto block = solve_block(graph, supports[b], std::move(mark_ids[b]));
            largest_block = std::max(largest_block, static_cast<int>(block.vertices.size()));
            for (std::size_t i = 0; i < block.vertices.size(); ++i)
                incident_[block.vertices[i]].emplace_back(b, i);
            blocks_.push_back(std::move(block));
        }
    }

    Budget from(int anchor) const {
        Budget budget;
        visit(anchor, -1, {}, budget);
        return budget;
    }

    int largest_block = 1;

private:
    const Model& graph_;
    std::vector<std::vector<std::pair<int, int>>> incident_;
    std::vector<Block> blocks_;

    static void offer(Budget& budget, const Path& path, double aligned, double response) {
        budget.aligned += aligned;
        budget.response += path.live * response;
        budget.bridge += path.bridge * aligned;
        budget.cycle += path.cycle * aligned;
    }

    void visit(int a, int parent, const Path& path, Budget& budget) const {
        ++budget.vertices;
        offer(budget, path, graph_.weight[a], graph_.weight[a]);
        for (const auto [b, entry] : incident_[a]) {
            if (b == parent) continue;
            const auto& block = blocks_[b];
            const bool bridge = block.vertices.size() == 2;
            budget.bridges += bridge;
            budget.cycles += !bridge;
            for (std::size_t s = 0; s < block.stars.size(); ++s) {
                const auto& star = graph_.stars[block.stars[s]];
                const double aligned = star.mass * aligned_unit(star);
                const double response = star.mass * block.star_response[s][entry];
                offer(budget, path, aligned, response);
                budget.star_aligned += aligned;
                budget.star_local += path.live * (aligned - response);
            }
            for (int i = 0; i < static_cast<int>(block.vertices.size()); ++i) {
                if (i == entry) continue;
                const double g = block.correlation[entry][i];
                const double lost = path.live * (1 - g);
                const Path next{path.live * g, path.bridge + (bridge ? lost : 0),
                                path.cycle + (bridge ? 0 : lost)};
                visit(block.vertices[i], b, next, budget);
            }
        }
    }
};

void measure(const Model& graph) {
    int width;
    auto bags = elimination(graph.adjacency, width);
    if (width > 18) throw std::runtime_error("full exact elimination width exceeds 18");
    const auto reference = responses(graph.coupling, graph.weight, graph.stars, bags);
    const int anchor = std::max_element(reference.begin(), reference.end()) - reference.begin();
    const PrimalBlocks primal(graph.adjacency);
    const BlockTree tree(graph, primal.blocks);
    double total = std::accumulate(graph.weight.begin(), graph.weight.end(), 0.);
    double star_total = 0;
    for (const auto& star : graph.stars) star_total += star.mass * aligned_unit(star);
    total += star_total;

    Budget best;
    double max_response_gap = 0, max_budget_gap = 0;
    for (int a = 0; a < static_cast<int>(reference.size()); ++a) {
        const auto got = tree.from(a);
        const double response_gap = std::abs(reference[a] - got.response);
        const double budget_gap = std::abs(got.aligned - reference[a] - got.bridge - got.cycle - got.star_local);
        if (response_gap > numerical_tolerance * std::max(1., std::abs(reference[a]))
            || budget_gap > numerical_tolerance * std::max(1., got.aligned))
            throw std::runtime_error("block-tree and exact anchored budget disagree");
        max_response_gap = std::max(max_response_gap, response_gap);
        max_budget_gap = std::max(max_budget_gap, budget_gap);
        if (a == anchor) best = got;
    }
    std::cout << anchor << ' ' << reference[anchor] << ' ' << total << ' ' << best.aligned
              << ' ' << total - best.aligned << ' ' << best.aligned - reference[anchor]
              << ' ' << best.bridge << ' ' << best.cycle << ' ' << best.star_local
              << ' ' << star_total << ' ' << best.star_aligned << ' ' << primal.components
              << ' ' << best.vertices << ' ' << best.bridges << ' ' << best.cycles
              << ' ' << tree.largest_block << ' ' << width << ' ' << max_response_gap << ' ' << max_budget_gap << '\n';
}

}  // namespace

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        int size, edges, stars, draws, queries;
        std::uint64_t seed, anchors;
        while (std::cin >> size >> edges >> stars >> draws >> seed >> anchors >> queries)
            measure(read_model(size, edges, stars));
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

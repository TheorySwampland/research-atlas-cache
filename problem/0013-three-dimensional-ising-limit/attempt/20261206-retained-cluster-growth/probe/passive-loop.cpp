#define main outer_response_cli
#include "outer-response.cpp"
#undef main

#include <random>

namespace {

constexpr int loop_width_limit = 18;
constexpr std::uint64_t loop_table_limit = 128ULL << 20;

struct PureGraph {
    std::vector<Pair> edges;
    std::vector<std::vector<int>> incident;
    std::vector<bool> relevant;
};

int other(const Pair& edge, int v) { return edge.a == v ? edge.b : edge.a; }

PureGraph read_graph(int n, int m, int terminals) {
    if (n < 0 || m < 0 || terminals < 0) throw std::runtime_error("invalid pure-gate graph shape");
    PureGraph graph{{}, std::vector<std::vector<int>>(n), std::vector<bool>(n)};
    Forest components(n);
    for (int id = 0; id < m; ++id) {
        int a, b;
        double j;
        if (!(std::cin >> a >> b >> j) || a < 0 || a >= b || b >= n || !std::isfinite(j) || j <= 0)
            throw std::runtime_error("invalid pure-gate bundle");
        graph.edges.push_back({a, b, j});
        graph.incident[a].push_back(id);
        graph.incident[b].push_back(id);
        components.join(a, b);
    }
    std::vector<bool> touching(n);
    for (int i = 0; i < terminals; ++i) {
        int v;
        if (!(std::cin >> v) || v < 0 || v >= n) throw std::runtime_error("invalid seed-touching gate");
        touching[components.root(v)] = true;
    }
    for (int i = 0; i < n; ++i) graph.relevant[i] = touching[components.root(i)];
    return graph;
}

std::vector<std::vector<int>> cyclic_blocks(const PureGraph& graph) {
    struct Visit { int site, incoming; std::size_t next = 0; };
    const int n = static_cast<int>(graph.incident.size());
    std::vector<int> entered(n), low(n), edge_stack;
    std::vector<Visit> vertices;
    std::vector<std::vector<int>> blocks;
    int clock = 0;
    for (int start = 0; start < n; ++start) {
        if (entered[start] || !graph.relevant[start] || graph.incident[start].empty()) continue;
        entered[start] = low[start] = ++clock;
        vertices.push_back({start, -1});
        while (!vertices.empty()) {
            auto& where = vertices.back();
            const int a = where.site, incoming = where.incoming;
            const auto& incidence = graph.incident[a];
            if (where.next < incidence.size()) {
                const int id = incidence[where.next++];
                if (id == incoming) continue;
                const int b = other(graph.edges[id], a);
                if (!entered[b]) {
                    entered[b] = low[b] = ++clock;
                    edge_stack.push_back(id);
                    vertices.push_back({b, id});
                } else if (entered[b] < entered[a]) {
                    low[a] = std::min(low[a], entered[b]);
                    edge_stack.push_back(id);
                }
                continue;
            }
            vertices.pop_back();
            if (incoming < 0) {
                if (!edge_stack.empty()) throw std::logic_error("the block edge stack did not close");
                continue;
            }
            const int up = other(graph.edges[incoming], a);
            low[up] = std::min(low[up], low[a]);
            if (low[a] < entered[up]) continue;
            std::vector<int> block;
            int id;
            do {
                id = edge_stack.back();
                edge_stack.pop_back();
                block.push_back(id);
            } while (id != incoming);
            if (block.size() > 1) blocks.push_back(std::move(block));
        }
    }
    return blocks;
}

Model block_model(const PureGraph& graph, const std::vector<int>& block) {
    std::vector<int> sites;
    for (int id : block) {
        sites.push_back(graph.edges[id].a);
        sites.push_back(graph.edges[id].b);
    }
    std::sort(sites.begin(), sites.end());
    sites.erase(std::unique(sites.begin(), sites.end()), sites.end());
    Model model{std::vector<double>(sites.size()), {}, {}, 0};
    auto index = [&](int v) { return static_cast<int>(std::lower_bound(sites.begin(), sites.end(), v) - sites.begin()); };
    for (int id : block) {
        const auto& edge = graph.edges[id];
        model.edges.push_back({index(edge.a), index(edge.b), edge.j});
    }
    return model;
}

bool fits(const Layout& layout) {
    return layout.width <= loop_width_limit && layout.table_bytes <= loop_table_limit;
}

Layout arrange(const Model& model) {
    const auto graph = primal(model);
    auto layout = make_layout(graph, 0, 0);
    for (int mode : {1, 2}) {
        if (fits(layout)) break;
        auto trial = make_layout(graph, 0, mode);
        if (fits(trial) || std::pair{trial.width, trial.table_bytes} < std::pair{layout.width, layout.table_bytes})
            layout = std::move(trial);
    }
    return layout;
}

void prepare(Layout& layout, const Model& model) {
    channel_factors(layout, model);
    for (auto& bag : layout.bags) {
        const Evaluator local(model, layout.bags, bag);
        const State states = local.assignments();
        bag.up.resize(std::max(State{1}, states / 2));
        for (State sep = 0; sep < states; ++sep) {
            auto value = local.local(2 * sep + 1);
            if (states == 1) {
                bag.up[0] = {value.log_weight + std::log(2.), .5};
            } else {
                const auto [i, sign] = Evaluator::canonical(sep, local.separator_mask());
                value.mass = 0;
                add(bag.up[i], value);
            }
        }
        for (State sep = 1; sep < states; sep += 2) {
            const double log_probability = local.local(2 * sep + 1).log_weight - bag.up[sep >> 1].log_weight;
            if (log_probability > 1e-7) throw std::runtime_error("thermal block probability exceeds one");
            bag.up[sep >> 1].mass = std::exp(std::min(0., log_probability));
        }
    }
}

template<class RNG>
void spins(const Layout& layout, std::vector<unsigned char>& values, RNG& uniform) {
    for (auto it = layout.bags.rbegin(); it != layout.bags.rend(); ++it) {
        const auto& bag = *it;
        const auto width = bag.vertices.size() - 1;
        double chance = .5;
        if (width) {
            State v = 0;
            for (std::size_t p = 1; p < bag.vertices.size(); ++p)
                v |= State{values[bag.vertices[p]]} << (p - 1);
            const auto [i, sign] = Evaluator::canonical(v, (State{1} << width) - 1);
            chance = sign > 0 ? bag.up[i].mass : 1 - bag.up[i].mass;
        }
        values[bag.vertices.front()] = uniform() < chance;
    }
}

template<class RNG>
void draw_even(const Model& model, const Layout& layout, const std::vector<int>& ids,
               const std::vector<double>& chance, RNG& uniform, std::vector<int>& out) {
    const int n = static_cast<int>(model.mass.size());
    std::vector<unsigned char> color(n), parity(n);
    spins(layout, color, uniform);
    Forest forest(n);
    std::vector<std::vector<std::pair<int, int>>> tree(n);
    for (std::size_t e = 0; e < model.edges.size(); ++e) {
        const auto& edge = model.edges[e];
        if (color[edge.a] != color[edge.b] || uniform() >= chance[e]) continue;
        if (forest.root(edge.a) != forest.root(edge.b)) {
            forest.join(edge.a, edge.b);
            tree[edge.a].emplace_back(edge.b, ids[e]);
            tree[edge.b].emplace_back(edge.a, ids[e]);
        } else if (uniform() < .5) {
            parity[edge.a] ^= 1;
            parity[edge.b] ^= 1;
            out.push_back(ids[e]);
        }
    }
    std::vector<int> source(n, -2), incoming(n, -1), visit;
    for (int a = 0; a < n; ++a) {
        if (source[a] != -2) continue;
        source[a] = -1;
        visit.push_back(a);
        for (std::size_t j = 0; j < visit.size(); ++j) {
            for (const auto& [b, id] : tree[visit[j]]) {
                if (source[b] != -2) continue;
                source[b] = visit[j];
                incoming[b] = id;
                visit.push_back(b);
            }
        }
        for (auto it = visit.rbegin(); it != visit.rend(); ++it) {
            const int v = *it;
            if (!parity[v]) continue;
            if (source[v] < 0) throw std::logic_error("the sampled cycle element was not even");
            out.push_back(incoming[v]);
            parity[source[v]] ^= 1;
        }
        visit.clear();
    }
}

void sample(const PureGraph& graph, int draws, std::uint64_t key) {
    std::mt19937_64 rng(key);
    auto uniform = [&] { return (rng() >> 11) * 0x1.0p-53; };
    const auto blocks = cyclic_blocks(graph);
    std::vector<std::vector<int>> samples(draws);
    int exact = 0, simple = 0, skipped = 0, maximum_width = 0, cycles_edges = 0, skipped_edges = 0;
    for (const auto& block : blocks) {
        const auto model = block_model(graph, block);
        cycles_edges += block.size();
        if (model.mass.size() == model.edges.size()) {
            ++simple;
            double weight = 1;
            for (const auto& edge : model.edges) weight *= std::tanh(edge.j);
            for (auto& row : samples)
                if (uniform() < weight / (1 + weight)) row.insert(row.end(), block.begin(), block.end());
            continue;
        }
        auto layout = arrange(model);
        if (!fits(layout)) {
            ++skipped;
            skipped_edges += block.size();
            continue;
        }
        ++exact;
        maximum_width = std::max(maximum_width, layout.width);
        std::vector<double> probabilities;
        for (const auto& edge : model.edges) probabilities.push_back(-std::expm1(-2 * edge.j));
        prepare(layout, model);
        for (auto& row : samples) draw_even(model, layout, block, probabilities, uniform, row);
    }
    const auto relevant = std::count_if(graph.edges.begin(), graph.edges.end(),
                                        [&](const auto& edge) { return graph.relevant[edge.a]; });
    std::cout << graph.edges.size() << ' ' << relevant << ' ' << simple << ' ' << exact << ' '
              << skipped << ' ' << cycles_edges << ' ' << skipped_edges << ' ' << maximum_width << '\n';
    for (auto& row : samples) {
        std::sort(row.begin(), row.end());
        std::cout << row.size();
        for (int id : row) std::cout << ' ' << id;
        std::cout << '\n';
    }
    std::cout << std::flush;
}

}  // namespace

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        int n, m, terminals, draws;
        std::uint64_t key;
        while (std::cin >> n >> m >> terminals >> draws >> key) {
            if (draws < 1) throw std::invalid_argument("at least one independent even-subgraph draw is required");
            sample(read_graph(n, m, terminals), draws, key);
        }
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#include <algorithm>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <stdexcept>
#include <tuple>
#include <type_traits>
#include <unordered_set>
#include <vector>

#ifndef OUTER_WIDTH_LIMIT
#define OUTER_WIDTH_LIMIT 21
#endif
#ifndef OUTER_TABLE_LIMIT_MIB
#define OUTER_TABLE_LIMIT_MIB 384
#endif

namespace {

using State = std::uint32_t;
using Graph = std::vector<std::unordered_set<int>>;
constexpr double neg_inf = -std::numeric_limits<double>::infinity();
constexpr int width_limit = OUTER_WIDTH_LIMIT;
constexpr std::uint64_t table_limit = std::uint64_t{OUTER_TABLE_LIMIT_MIB} << 20;
static_assert(width_limit > 0 && width_limit < 31 && table_limit > 0);

struct Moment { double log_weight = neg_inf, mass = 0; };

void add(Moment& total, Moment item) {
    if (total.log_weight < item.log_weight) std::swap(total, item);
    if (!std::isfinite(item.log_weight)) return;
    const double ratio = std::exp(item.log_weight - total.log_weight);
    total.log_weight += std::log1p(ratio);
    total.mass += (item.mass - total.mass) * ratio / (1 + ratio);
}

struct Pair { int a, b; double j; };
struct Arm { int site; double j; };
struct Star { std::vector<Arm> arms; int copies; double mass; };

struct Forest {
    std::vector<int> parent;
    explicit Forest(int n) : parent(n, -1) {}
    int root(int a) {
        while (parent[a] >= 0) {
            if (parent[parent[a]] >= 0) parent[a] = parent[parent[a]];
            a = parent[a];
        }
        return a;
    }
    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }
};

struct Model {
    std::vector<double> mass;
    std::vector<Pair> edges;
    std::vector<Star> stars;
    int seeds;
};

Model read_model(int n, int p, int f, int seeds) {
    if (n < seeds || seeds <= 0 || p < 0 || f < 0) throw std::invalid_argument("invalid outer response graph shape");
    Model model{{}, {}, {}, seeds};
    model.mass.resize(n);
    for (auto& mass : model.mass)
        if (!(std::cin >> mass) || mass < 0 || !std::isfinite(mass)) throw std::runtime_error("invalid mass");

    Forest forest(n);
    for (int i = 0; i < p; ++i) {
        int a, b;
        double j, bonus;
        if (!(std::cin >> a >> b >> j >> bonus) || a < 0 || a >= b || b >= n || j <= 0 || bonus < 0
            || !std::isfinite(j) || !std::isfinite(bonus)) throw std::runtime_error("invalid pair coupling");
        model.edges.push_back({a, b, j});
        forest.join(a, b);
        const double offered = -.5 * std::expm1(-2 * j) * bonus;
        model.mass[a] += offered;
        model.mass[b] += offered;
    }
    std::vector<int> owned(n, -1);
    for (int i = 0; i < f; ++i) {
        int arity, copies;
        double mass;
        if (!(std::cin >> arity >> copies >> mass) || arity < 1 || arity > n || copies < 1 || mass < 0
            || !std::isfinite(mass)) throw std::runtime_error("invalid star");
        Star star{{}, copies, mass};
        for (int j = 0; j < arity; ++j) {
            int a;
            double strength;
            if (!(std::cin >> a >> strength) || a < 0 || a >= n || strength <= 0 || !std::isfinite(strength)
                || owned[a] == i) throw std::runtime_error("invalid star arm");
            owned[a] = i;
            star.arms.push_back({a, strength});
            forest.join(a, star.arms.front().site);
        }
        model.stars.push_back(std::move(star));
    }

    std::vector<bool> relevant(n);
    for (int i = 0; i < seeds; ++i) relevant[forest.root(i)] = true;
    std::vector<int> map(n, -1);
    int retained = 0;
    for (int i = 0; i < n; ++i) {
        if (!relevant[forest.root(i)]) continue;
        map[i] = retained;
        model.mass[retained++] = model.mass[i];
    }
    model.mass.resize(retained);
    std::erase_if(model.edges, [&](const Pair& pair) { return map[pair.a] < 0; });
    for (auto& edge : model.edges) {
        edge.a = map[edge.a];
        edge.b = map[edge.b];
    }
    std::erase_if(model.stars, [&](const Star& star) { return map[star.arms.front().site] < 0; });
    for (auto& star : model.stars)
        for (auto& a : star.arms) a.site = map[a.site];
    return model;
}

struct Bag {
    std::vector<int> vertices, children, stars;
    std::vector<std::pair<int, double>> pairs;
    std::vector<Moment> up, down;
    bool has_seed = false;
};

struct Layout {
    std::vector<Bag> bags;
    int width = 0, mode = 0;
    std::uint64_t table_bytes = 0, states = 0;
    bool possible() const { return width <= width_limit && table_bytes <= table_limit; }
};

int fill(const Graph& graph, int site) {
    int holes = 0;
    for (const int a : graph[site])
        for (const int b : graph[site])
            if (a < b && !graph[a].contains(b)) ++holes;
    return holes;
}

Layout make_layout(Graph graph, int seeds, int mode, bool keep_seeds_to_end = false) {
    const int n = static_cast<int>(graph.size());
    using Priority = std::tuple<int, int, int>;
    std::priority_queue<Priority, std::vector<Priority>, std::greater<>> ready;
    const auto key = [&](int v) -> Priority {
        const int degree = static_cast<int>(graph[v].size());
        const bool prefer_gate = v >= seeds && (degree <= 2 || keep_seeds_to_end);
        return {prefer_gate ? 0 : 1, degree, mode == 2 ? n - 1 - v : v};
    };
    auto actual = [&](const Priority& item) {
        return mode == 2 ? n - 1 - std::get<2>(item) : std::get<2>(item);
    };
    for (int v = 0; v < n; ++v) ready.push(key(v));
    Layout result;
    result.mode = mode;
    result.bags.reserve(n);
    std::vector<int> position(n, -1);
    std::vector<Priority> peers;
    while (!ready.empty()) {
        const auto next = ready.top();
        ready.pop();
        int site = actual(next);
        if (position[site] >= 0 || key(site) != next) continue;
        const auto [kind, degree, order] = next;
        if (mode == 1 && degree > 2) {
            peers.clear();
            peers.push_back(next);
            while (!ready.empty() && peers.size() < 16) {
                const auto item = ready.top();
                if (std::get<0>(item) != kind || std::get<1>(item) != degree) break;
                ready.pop();
                const int v = actual(item);
                if (position[v] < 0 && key(v) == item) peers.push_back(item);
            }
            int least = fill(graph, site);
            for (const auto& candidate : peers) {
                const int v = actual(candidate);
                const int missing = fill(graph, v);
                if (missing < least) {
                    least = missing;
                    site = v;
                }
            }
            for (const auto& item : peers)
                if (actual(item) != site) ready.push(item);
        }
        result.width = std::max(result.width, degree);
        if (degree > width_limit + 3) return result;
        result.states += std::uint64_t{1} << degree;
        result.table_bytes += (std::uint64_t{2} * sizeof(Moment)) << std::max(0, degree - 1);
        Bag bag;
        bag.has_seed = site < seeds;
        bag.vertices.assign(graph[site].begin(), graph[site].end());
        std::sort(bag.vertices.begin(), bag.vertices.end());
        bag.vertices.insert(bag.vertices.begin(), site);
        for (auto a = bag.vertices.begin() + 1; a != bag.vertices.end(); ++a) {
            graph[*a].erase(site);
            for (auto b = a + 1; b != bag.vertices.end(); ++b) {
                graph[*a].insert(*b);
                graph[*b].insert(*a);
            }
        }
        position[site] = static_cast<int>(result.bags.size());
        result.bags.push_back(std::move(bag));
        graph[site].clear();
        for (std::size_t i = 1; i < result.bags.back().vertices.size(); ++i)
            ready.push(key(result.bags.back().vertices[i]));
    }
    if (static_cast<int>(result.bags.size()) != n) throw std::logic_error("min-degree heap lost an active vertex");
    for (int k = 0; k < n; ++k) {
        auto& bag = result.bags[k];
        int parent = n;
        for (std::size_t i = 1; i < bag.vertices.size(); ++i)
            parent = std::min(parent, position[bag.vertices[i]]);
        if (parent != n) {
            result.bags[parent].children.push_back(k);
            result.bags[parent].has_seed |= bag.has_seed;
        }
    }
    return result;
}

Graph primal(const Model& model) {
    Graph graph(model.mass.size());
    auto insert = [&](int a, int b) {
        graph[a].insert(b);
        graph[b].insert(a);
    };
    for (const auto& p : model.edges) insert(p.a, p.b);
    for (const auto& star : model.stars)
        for (std::size_t a = 0; a < star.arms.size(); ++a)
            for (std::size_t b = a + 1; b < star.arms.size(); ++b)
                insert(star.arms[a].site, star.arms[b].site);
    return graph;
}

unsigned position(const Bag& bag, int site) {
    const auto it = std::find(bag.vertices.begin(), bag.vertices.end(), site);
    if (it == bag.vertices.end()) throw std::logic_error("factor support missing from its bag");
    return static_cast<unsigned>(it - bag.vertices.begin());
}

void channel_factors(Layout& layout, const Model& model) {
    std::vector<int> order(model.mass.size());
    for (std::size_t i = 0; i < layout.bags.size(); ++i) order[layout.bags[i].vertices.front()] = i;
    for (const auto& edge : model.edges) {
        const int a = order[edge.a], b = order[edge.b];
        auto& bag = layout.bags[std::min(a, b)];
        bag.pairs.emplace_back(position(bag, a < b ? edge.b : edge.a), edge.j);
    }
    for (std::size_t id = 0; id < model.stars.size(); ++id) {
        const auto& star = model.stars[id];
        int chosen = static_cast<int>(layout.bags.size());
        for (const auto& arm : star.arms) chosen = std::min(chosen, order[arm.site]);
        layout.bags[chosen].stars.push_back(id);
    }
}

template<class T>
struct SplitLookup {
    std::vector<T> low, high;
    State mask;
    unsigned split;
    SplitLookup(const std::vector<T>& weights, T identity, bool is_mask = false)
        : split(static_cast<unsigned>(weights.size()) / 2) {
        mask = (State{1} << split) - 1;
        auto make = [&](unsigned a, unsigned b) {
            std::vector<T> table(State{1} << (b - a), identity);
            for (State s = 1; s < table.size(); ++s) {
                const auto value = weights[a + std::countr_zero(s)];
                if constexpr (std::is_integral_v<T>) {
                    if (is_mask) table[s] = table[s & (s - 1)] | value;
                    else table[s] = table[s & (s - 1)] + value;
                } else {
                    table[s] = table[s & (s - 1)] + value;
                }
            }
            return table;
        };
        low = make(0, split);
        high = make(split, static_cast<unsigned>(weights.size()));
    }
    T operator()(State state) const {
        return low[state & mask] + high[state >> split];
    }
};

SplitLookup<State> projection(const Bag& bag, const std::vector<int>& sites) {
    std::vector<State> mask(bag.vertices.size());
    for (std::size_t k = 0; k < sites.size(); ++k) mask[position(bag, sites[k])] = State{1} << k;
    return SplitLookup(mask, State{0}, true);
}

struct ProjectedChild {
    int id;
    State flip;
    SplitLookup<State> projection;
};

struct ProjectedStar {
    SplitLookup<State> projection;
    std::vector<Moment> orientation;
};

struct Evaluator {
    const std::vector<Bag>& bags;
    const Bag& bag;
    SplitLookup<double> pair_terms;
    double site_mass, shift = 0;
    std::vector<ProjectedChild> children;
    std::vector<ProjectedStar> stars;

    static SplitLookup<double> pairs(const Bag& bag) {
        std::vector<double> contribution(bag.vertices.size());
        for (const auto& [v, j] : bag.pairs) contribution[v] += 2 * j;
        return SplitLookup(contribution, 0.);
    }

    Evaluator(const Model& model, const std::vector<Bag>& source, const Bag& item)
        : bags(source), bag(item), pair_terms(pairs(item)), site_mass(model.mass[bag.vertices.front()]) {
        for (const auto& pair : bag.pairs) shift -= pair.second;
        for (const int child : bag.children) {
            const auto& u = bags[child];
            const std::vector<int> sites(u.vertices.begin() + 1, u.vertices.end());
            children.push_back({child, (State{1} << sites.size()) - 1, projection(bag, sites)});
        }
        for (const int id : bag.stars) {
            const auto& star = model.stars[id];
            std::vector<int> sites;
            for (const auto& a : star.arms) sites.push_back(a.site);
            std::vector<Moment> values(State{1} << sites.size());
            for (State s = 0; s < values.size(); ++s) {
                double h = 0;
                for (std::size_t i = 0; i < sites.size(); ++i)
                    h += ((s >> i) & 1 ? 1 : -1) * star.arms[i].j;
                const double log_cosh = std::abs(h) + std::log1p(std::exp(-2 * std::abs(h))) - std::log(2.);
                values[s] = {star.copies * log_cosh, star.mass * std::tanh(h)};
            }
            stars.push_back({projection(bag, sites), std::move(values)});
        }
    }

    static std::pair<State, double> canonical(State state, State flip) {
        return (state & 1) ? std::pair{state >> 1, 1.} : std::pair{(state ^ flip) >> 1, -1.};
    }

    Moment local(State state) const {
        Moment item{shift + pair_terms(state), site_mass};
        for (const auto& star : stars) {
            const auto mark = star.orientation[star.projection(state)];
            item.log_weight += mark.log_weight;
            item.mass += mark.mass;
        }
        for (const auto& child : children) {
            const auto [i, sign] = canonical(child.projection(state), child.flip);
            const auto value = bags[child.id].up[i];
            item.log_weight += value.log_weight;
            item.mass += sign * value.mass;
        }
        return item;
    }

    State separator_mask() const { return (State{1} << (bag.vertices.size() - 1)) - 1; }
    State assignments() const { return separator_mask() + 1; }
};

std::vector<double> solve(Layout& layout, const Model& model) {
    auto& bags = layout.bags;
    for (auto& bag : bags) {
        const Evaluator evaluator(model, bags, bag);
        const State states = evaluator.assignments();
        bag.up.resize(std::max(State{1}, states / 2));
        for (State sep = 0; sep < states; ++sep) {
            auto direct = evaluator.local(2 * sep + 1);
            if (states == 1) {
                bag.up[0] = {direct.log_weight + std::log(2.), 0};
            } else {
                const auto [i, sign] = Evaluator::canonical(sep, evaluator.separator_mask());
                direct.mass *= sign;
                add(bag.up[i], direct);
            }
        }
    }
    std::vector<double> result(model.seeds);
    for (auto it = bags.rbegin(); it != bags.rend(); ++it) {
        auto& bag = *it;
        if (!bag.has_seed) continue;
        const Evaluator evaluator(model, bags, bag);
        const State states = evaluator.assignments();
        const int site = bag.vertices.front();
        Moment anchor;
        for (const auto& child : evaluator.children)
            if (bags[child.id].has_seed) bags[child.id].down.resize(bags[child.id].up.size());
        for (State sep = 0; sep < states; ++sep) {
            const State local_state = 2 * sep + 1;
            auto whole = evaluator.local(local_state);
            if (states > 1) {
                const auto [i, sign] = Evaluator::canonical(sep, evaluator.separator_mask());
                if (bag.down.empty()) throw std::logic_error("seed-bearing branch was missing its downward message");
                whole.log_weight += bag.down[i].log_weight;
                whole.mass += sign * bag.down[i].mass;
            }
            if (site < model.seeds) add(anchor, whole);
            for (const auto& child : evaluator.children) {
                auto& u = bags[child.id];
                if (!u.has_seed) continue;
                const auto [i, sign] = Evaluator::canonical(child.projection(local_state), child.flip);
                const auto above = u.up[i];
                add(u.down[i], {whole.log_weight - above.log_weight, sign * whole.mass - above.mass});
            }
        }
        if (site < model.seeds) result[site] = anchor.mass;
        std::vector<Moment>().swap(bag.down);
    }
    return result;
}

void measure(const Model& model, int original_size) {
    const auto graph = primal(model);
    auto layout = make_layout(graph, model.seeds, 0);
    if (!layout.possible()) {
        for (int mode : {1, 2}) {
            auto other = make_layout(graph, model.seeds, mode);
            if ((other.possible() && !layout.possible()) ||
                    (other.possible() == layout.possible() && std::pair{other.width, other.table_bytes}
                     < std::pair{layout.width, layout.table_bytes})) layout = std::move(other);
            if (layout.possible()) break;
        }
    }
    std::cout << (layout.possible() ? "exact" : layout.width > width_limit ? "width" : "memory")
              << ' ' << layout.width << ' ' << original_size << ' ' << model.mass.size() << ' '
              << layout.mode << ' ' << layout.table_bytes << ' ' << layout.states;
    if (layout.possible()) {
        channel_factors(layout, model);
        for (const double value : solve(layout, model)) {
            if (!std::isfinite(value)) throw std::runtime_error("nonfinite exact seed response");
            std::cout << ' ' << value;
        }
    }
    std::cout << '\n' << std::flush;
}

}  // namespace

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        int n, p, f, seeds;
        while (std::cin >> n >> p >> f >> seeds) measure(read_model(n, p, f, seeds), n);
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

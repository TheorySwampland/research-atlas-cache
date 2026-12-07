#define main outer_response_cli
#include "outer-response.cpp"
#undef main

#include <chrono>
#include <random>

namespace {

using Time = std::chrono::steady_clock;
double seconds(Time::time_point start) {
    return std::chrono::duration<double>(Time::now() - start).count();
}

double bond_probability(double j) { return -std::expm1(-2 * j); }

struct PendantPair { int child; double probability; };
struct PendantStar { int copies; double mass_each, probability; };
struct Pendants {
    std::vector<int> map, original_site;
    std::vector<double> raw_mass, remaining_mass;
    std::vector<std::vector<PendantPair>> children;
    std::vector<std::vector<PendantStar>> stars;
};

Pendants peel_pendants(Model& model) {
    // A leaf's spin sum is constant in its neighbor spin. Its expected marked
    // mass connected to the neighbor is the same for either orientation. Keep
    // the attachments separately for physical mass sampling after the core FK draw.
    const int n = static_cast<int>(model.mass.size());
    Pendants record;
    record.raw_mass = model.mass;
    record.children.resize(n);
    record.stars.resize(n);
    std::vector<bool> star_support(model.mass.size());
    for (const auto& star : model.stars) {
        if (star.arms.size() == 1) {
            const auto& a = star.arms.front();
            const double probability = std::tanh(a.j);
            model.mass[a.site] += star.mass * probability;
            record.stars[a.site].push_back({star.copies, star.mass / star.copies, probability});
        } else {
            for (const auto& a : star.arms) star_support[a.site] = true;
        }
    }
    std::erase_if(model.stars, [](const auto& star) { return star.arms.size() == 1; });

    std::vector<std::vector<std::pair<int, double>>> incident(n);
    for (const auto& edge : model.edges) {
        incident[edge.a].emplace_back(edge.b, edge.j);
        incident[edge.b].emplace_back(edge.a, edge.j);
    }
    std::vector<int> degree(n);
    std::vector<bool> removed(n);
    std::vector<int> pending;
    auto removable = [&](int v) { return v >= model.seeds && !star_support[v] && degree[v] <= 1; };
    for (int i = 0; i < n; ++i) {
        degree[i] = static_cast<int>(incident[i].size());
        if (removable(i)) pending.push_back(i);
    }
    for (std::size_t index = 0; index < pending.size(); ++index) {
        const int i = pending[index];
        if (removed[i]) continue;
        removed[i] = true;
        for (const auto& [v, j] : incident[i]) {
            if (removed[v]) continue;
            const double probability = std::tanh(j);
            model.mass[v] += model.mass[i] * probability;
            record.children[v].push_back({i, probability});
            --degree[v];
            if (removable(v)) pending.push_back(v);
        }
    }
    auto& map = record.map;
    map.assign(n, -1);
    int kept = 0;
    for (int v = 0; v < n; ++v) {
        if (removed[v]) continue;
        map[v] = kept;
        record.original_site.push_back(v);
        record.remaining_mass.push_back(record.raw_mass[v]);
        model.mass[kept++] = model.mass[v];
    }
    model.mass.resize(kept);
    std::erase_if(model.edges, [&](const Pair& pair) { return removed[pair.a] || removed[pair.b]; });
    for (auto& pair : model.edges) {
        pair.a = map[pair.a];
        pair.b = map[pair.b];
    }
    for (auto& star : model.stars)
        for (auto& arm : star.arms) arm.site = map[arm.site];
    return record;
}

Layout restrict_layout(const Layout& before, const std::vector<int>& map, int seeds, int n) {
    Layout after;
    after.mode = before.mode;
    after.bags.reserve(n);
    std::vector<int> index(n);
    for (const auto& old : before.bags) {
        const int v = map[old.vertices.front()];
        if (v < 0) continue;
        Bag bag;
        bag.has_seed = v < seeds;
        for (const int w : old.vertices)
            if (map[w] >= 0) bag.vertices.push_back(map[w]);
        const int degree = static_cast<int>(bag.vertices.size()) - 1;
        after.width = std::max(after.width, degree);
        after.states += std::uint64_t{1} << degree;
        after.table_bytes += (std::uint64_t{2} * sizeof(Moment)) << std::max(0, degree - 1);
        index[v] = static_cast<int>(after.bags.size());
        after.bags.push_back(std::move(bag));
    }
    if (static_cast<int>(after.bags.size()) != n) throw std::logic_error("elimination restriction lost a vertex");
    for (int b = 0; b < n; ++b) {
        const auto& bag = after.bags[b];
        int parent = n;
        for (std::size_t i = 1; i < bag.vertices.size(); ++i)
            parent = std::min(parent, index[bag.vertices[i]]);
        if (parent != n) {
            if (parent <= b) throw std::logic_error("separator order changed after pruning");
            after.bags[parent].children.push_back(b);
            after.bags[parent].has_seed |= bag.has_seed;
        }
    }
    return after;
}

void prepare_probabilities(Layout& layout, const Model& model) {
    // Store sampling probabilities in the first-moment slots after the
    // exact anchor solve. The remaining evaluator uses only log weights.
    for (auto& bag : layout.bags) {
        if (bag.vertices.size() == 1) {
            bag.up[0].mass = .5;
            continue;
        }
        const Evaluator evaluator(model, layout.bags, bag);
        const State states = evaluator.assignments();
        for (State sep = 1; sep < states; sep += 2) {
            const double log_q = evaluator.local(2 * sep + 1).log_weight - bag.up[sep >> 1].log_weight;
            if (log_q > 1e-7) throw std::runtime_error("marked spin probability exceeded one");
            bag.up[sep >> 1].mass = std::exp(std::min(0., log_q));
        }
    }
}

struct SeedClusters {
    std::vector<int> parent;
    std::vector<double> mass;
    const std::vector<double>& initial;
    explicit SeedClusters(const std::vector<double>& weights)
        : parent(weights.size()), mass(weights.size()), initial(weights) {}
    void reset() {
        std::fill(parent.begin(), parent.end(), -1);
        std::copy(initial.begin(), initial.end(), mass.begin());
    }
    int root(int a) {
        while (parent[a] >= 0) {
            if (parent[parent[a]] >= 0) parent[a] = parent[parent[a]];
            a = parent[a];
        }
        return a;
    }
    int join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return a;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
        mass[a] += mass[b];
        return a;
    }
};

struct Running {
    double mean = 0, ss = 0;
    int n = 0;
    void observe(double x) {
        ++n;
        const double change = x - mean;
        mean += change / n;
        ss += change * (x - mean);
    }
    double variance_of_mean() const { return n > 1 ? ss / (n * (n - 1.)) : 0; }
};

struct Result {
    Running excess, anchor, revealed;
};

Result partition_draws(const Layout& layout, const Model& model, const Pendants& pendants,
                       int anchor, unsigned count, std::uint64_t seed) {
    std::mt19937_64 rng(seed);
    auto uniform = [&] { return (rng() >> 11) * 0x1.0p-53; };
    std::vector<Pair> links = model.edges;
    for (auto& link : links) link.j = bond_probability(link.j);
    std::vector<std::vector<double>> star_probabilities(model.stars.size());
    for (std::size_t id = 0; id < model.stars.size(); ++id)
        for (const auto& arm : model.stars[id].arms) star_probabilities[id].push_back(bond_probability(arm.j));
    std::vector<unsigned char> signs(model.mass.size());
    SeedClusters components(pendants.remaining_mass);
    std::vector<unsigned char> contains_seed(model.mass.size());
    std::vector<int> visit;
    std::vector<int> attachment_sites;
    for (int site = 0; site < static_cast<int>(model.mass.size()); ++site) {
        const int v = pendants.original_site[site];
        if (!pendants.children[v].empty() || !pendants.stars[v].empty()) attachment_sites.push_back(site);
    }
    auto pendant_stars = [&](int v) {
        double total = 0;
        for (const auto& star : pendants.stars[v]) {
            const int connected = star.copies == 1 ? uniform() < star.probability
                : std::binomial_distribution<int>(star.copies, star.probability)(rng);
            total += connected * star.mass_each;
        }
        return total;
    };
    Result result;
    for (unsigned draw = 0; draw < count; ++draw) {
        for (auto it = layout.bags.rbegin(); it != layout.bags.rend(); ++it) {
            const auto& bag = *it;
            const auto sep_size = bag.vertices.size() - 1;
            double plus = .5;
            if (sep_size) {
                State state = 0;
                for (std::size_t i = 1; i < bag.vertices.size(); ++i)
                    state |= State{signs[bag.vertices[i]]} << (i - 1);
                const auto [i, orientation] = Evaluator::canonical(state, (State{1} << sep_size) - 1);
                plus = orientation > 0 ? bag.up[i].mass : 1 - bag.up[i].mass;
            }
            signs[bag.vertices.front()] = uniform() < plus;
        }
        components.reset();
        for (const auto& bond : links)
            if (signs[bond.a] == signs[bond.b] && uniform() < bond.j) components.join(bond.a, bond.b);
        for (std::size_t id = 0; id < model.stars.size(); ++id) {
            const auto& star = model.stars[id];
            double h = 0;
            for (const auto& arm : star.arms) h += (signs[arm.site] ? arm.j : -arm.j);
            const double plus = .5 * (1 + std::tanh(h));
            const double single_mass = star.mass / star.copies;
            for (int copy = 0; copy < star.copies; ++copy) {
                const bool spin = uniform() < plus;
                int first = -1;
                for (std::size_t k = 0; k < star.arms.size(); ++k) {
                    const auto& arm = star.arms[k];
                    if (signs[arm.site] != spin || uniform() >= star_probabilities[id][k]) continue;
                    first = first < 0 ? arm.site : components.join(first, arm.site);
                }
                if (first >= 0) components.mass[components.root(first)] += single_mass;
            }
        }
        std::fill(contains_seed.begin(), contains_seed.end(), 0);
        for (int i = 0; i < model.seeds; ++i) contains_seed[components.root(i)] = 1;
        for (const int site : attachment_sites) {
            const int root = components.root(site);
            if (!contains_seed[root]) continue;
            const int v = pendants.original_site[site];
            double bonus = pendant_stars(v);
            visit.clear();
            for (const auto& edge : pendants.children[v])
                if (uniform() < edge.probability) visit.push_back(edge.child);
            for (std::size_t i = 0; i < visit.size(); ++i) {
                const int w = visit[i];
                bonus += pendants.raw_mass[w] + pendant_stars(w);
                for (const auto& edge : pendants.children[w])
                    if (uniform() < edge.probability) visit.push_back(edge.child);
            }
            components.mass[root] += bonus;
        }
        double largest = 0;
        for (int i = 0; i < model.seeds; ++i) largest = std::max(largest, components.mass[components.root(i)]);
        const double fixed = components.mass[components.root(anchor)];
        result.excess.observe(largest - fixed);
        result.anchor.observe(fixed);
        result.revealed.observe(largest);
    }
    return result;
}

void analyze(Model model, unsigned draws, std::uint64_t seed, int anchor, int mode) {
    const auto start = Time::now();
    const int before_vertices = static_cast<int>(model.mass.size());
    const auto previous = make_layout(primal(model), model.seeds, mode);
    if (!previous.possible() || anchor < 0 || anchor >= model.seeds)
        throw std::runtime_error("the frozen warm layout or anchor no longer resolves");
    const auto pendants = peel_pendants(model);
    auto layout = restrict_layout(previous, pendants.map, model.seeds, static_cast<int>(model.mass.size()));
    if (!layout.possible() || layout.width > previous.width || layout.table_bytes > previous.table_bytes)
        throw std::logic_error("pendant reduction increased the archived elimination cost");
    channel_factors(layout, model);
    const auto response = solve(layout, model);
    prepare_probabilities(layout, model);
    const auto prepared = Time::now();
    const auto samples = partition_draws(layout, model, pendants, anchor, draws, seed);
    std::cout << before_vertices << ' ' << model.mass.size() << ' ' << model.edges.size() << ' '
              << previous.width << ' ' << previous.table_bytes << ' ' << layout.width << ' '
              << seconds(start) - seconds(prepared) << ' ' << seconds(prepared);
    for (const auto& stat : {samples.excess, samples.anchor, samples.revealed})
        std::cout << ' ' << stat.mean << ' ' << stat.variance_of_mean();
    for (const auto& value : response) std::cout << ' ' << value;
    std::cout << '\n' << std::flush;
}

}  // namespace

#ifndef WARM_PARTITION_ENTRY
#define WARM_PARTITION_ENTRY main
#endif
int WARM_PARTITION_ENTRY() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        unsigned draws;
        int anchor, mode, n, pairs, stars, seeds;
        std::uint64_t seed;
        while (std::cin >> draws >> seed >> anchor >> mode >> n >> pairs >> stars >> seeds)
            analyze(read_model(n, pairs, stars, seeds), draws, seed, anchor, mode);
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

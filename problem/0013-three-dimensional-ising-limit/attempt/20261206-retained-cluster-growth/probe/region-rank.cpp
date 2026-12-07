#include <unordered_map>

#define WARM_PARTITION_ENTRY warm_partition_cli
#include "warm-partition.cpp"
#undef WARM_PARTITION_ENTRY

namespace {

struct RegionPair { int a, b; double p; bool inside; };

std::vector<int> seed_partition(Forest& forest, int seeds) {
    std::vector<int> labels(seeds);
    std::unordered_map<int, int> first;
    for (int i = 0; i < seeds; ++i) {
        const int root = forest.root(i);
        labels[i] = first.try_emplace(root, i).first->second;
    }
    return labels;
}

struct Rank {
    int h, k, join, cycle;
};

Rank rank_of(const std::vector<int>& h, const std::vector<int>& k, const std::vector<int>& ports, int limit) {
    const int n = std::min(static_cast<int>(ports.size()), limit);
    Forest joined(n);
    std::unordered_map<int,int> h_first, k_first;
    for (int i = 0; i < n; ++i) {
        const int v = ports[i];
        joined.join(i, h_first.try_emplace(h[v], i).first->second);
        joined.join(i, k_first.try_emplace(k[v], i).first->second);
    }
    const int hc = static_cast<int>(h_first.size()), kc = static_cast<int>(k_first.size());
    const int both = std::count_if(joined.parent.begin(), joined.parent.end(), [](int p) { return p < 0; });
    return {hc, kc, both, n - hc - kc + both};
}

struct MassReadout {
    std::int64_t all = 0, two = 0, rest = 0, a1 = 0, a2 = 0, untouched = 0;
    bool two_joined = false;
};

MassReadout readout(const std::vector<int>& h, const std::vector<int>& k,
                    const std::vector<std::int64_t>& mass, const std::vector<int>& ports) {
    const int n = static_cast<int>(mass.size());
    Forest glue(n);
    std::vector<std::int64_t> external(n), joined(n);
    std::vector<bool> is_port_cluster(n);
    for (int a = 0; a < n; ++a) {
        glue.join(a, h[a]);
        glue.join(a, k[a]);
        external[k[a]] += mass[a];
    }
    for (int v : ports) is_port_cluster[k[v]] = true;
    std::vector<int> candidates;
    MassReadout score;
    for (int a = 0; a < n; ++a) {
        joined[glue.root(a)] += mass[a];
        if (k[a] != a) continue;
        if (is_port_cluster[a]) candidates.push_back(a);
        else score.untouched = std::max(score.untouched, external[a]);
    }
    std::sort(candidates.begin(), candidates.end(), [&](int a, int b) {
        if (external[a] != external[b]) return external[a] > external[b];
        return a < b;
    });
    if (!candidates.empty()) score.a1 = external[candidates.front()];
    if (candidates.size() >= 2) {
        score.a2 = external[candidates[1]];
        score.two_joined = glue.root(candidates.front()) == glue.root(candidates[1]);
    }
    for (std::size_t i = 2; i < candidates.size(); ++i) score.rest += external[candidates[i]];
    score.all = *std::max_element(joined.begin(), joined.end());
    score.two = std::max(score.untouched, score.a1 + (score.two_joined ? score.a2 : 0));
    if (score.all < score.two || score.all - score.two > score.rest)
        throw std::logic_error("two-candidate mass is outside the three-cluster bound");
    return score;
}

void check_partition() {
    const std::vector<int> h{0, 0, 0, 3}, k{0, 1, 2, 3}, ports{0, 1, 2};
    const std::vector<std::int64_t> mass{9, 8, 7, 3};
    const auto fully = readout(h, k, mass, ports);
    if (fully.all != 24 || fully.two != 17 || fully.rest != 7 || rank_of(h, k, ports, 3).cycle != 0
        || rank_of(h, {0, 1, 1, 3}, ports, 3).cycle != 1)
        throw std::logic_error("synthetic split partition check failed");
}

void draws(const Layout& layout, const Model& model, const Pendants& peeled,
           const std::vector<bool>& inside, const std::vector<int>& ports,
           unsigned repetitions, std::uint64_t seed) {
    std::mt19937_64 rng(seed);
    auto uniform = [&] { return (rng() >> 11) * 0x1.0p-53; };
    std::vector<RegionPair> links;
    for (const auto& edge : model.edges) {
        const bool a = inside[peeled.original_site[edge.a]], b = inside[peeled.original_site[edge.b]];
        if (edge.a >= model.seeds && edge.b >= model.seeds && a != b)
            throw std::logic_error("a physical gate edge crosses the selected region boundary");
        links.push_back({edge.a, edge.b, bond_probability(edge.j), a || b});
    }
    std::vector<std::vector<double>> probabilities(model.stars.size());
    for (std::size_t i = 0; i < model.stars.size(); ++i) {
        for (const auto& arm : model.stars[i].arms) {
            if (arm.site >= model.seeds) throw std::logic_error("an inner compressed star touches a gate");
            probabilities[i].push_back(bond_probability(arm.j));
        }
    }
    std::vector<std::int64_t> weights;
    for (int i = 0; i < model.seeds; ++i) weights.push_back(std::llround(peeled.remaining_mass[i]));
    std::vector<unsigned char> spin(model.mass.size());
    Forest left(static_cast<int>(spin.size())), right(static_cast<int>(spin.size()));
    for (unsigned draw = 0; draw < repetitions; ++draw) {
        for (auto it = layout.bags.rbegin(); it != layout.bags.rend(); ++it) {
            const auto& bag = *it;
            const auto width = bag.vertices.size() - 1;
            double plus = .5;
            if (width) {
                State state = 0;
                for (std::size_t i = 1; i < bag.vertices.size(); ++i)
                    state |= State{spin[bag.vertices[i]]} << (i - 1);
                const auto [i, sign] = Evaluator::canonical(state, (State{1} << width) - 1);
                plus = sign > 0 ? bag.up[i].mass : 1 - bag.up[i].mass;
            }
            spin[bag.vertices.front()] = uniform() < plus;
        }
        std::fill(left.parent.begin(), left.parent.end(), -1);
        std::fill(right.parent.begin(), right.parent.end(), -1);
        for (const auto& edge : links) {
            if (spin[edge.a] != spin[edge.b] || uniform() >= edge.p) continue;
            (edge.inside ? left : right).join(edge.a, edge.b);
        }
        for (std::size_t f = 0; f < model.stars.size(); ++f) {
            const auto& star = model.stars[f];
            double field = 0.;
            for (const auto& a : star.arms) field += spin[a.site] ? a.j : -a.j;
            const double plus = .5 * (1 + std::tanh(field));
            for (int copy = 0; copy < star.copies; ++copy) {
                const bool hidden = uniform() < plus;
                int first = -1;
                for (std::size_t i = 0; i < star.arms.size(); ++i) {
                    const int site = star.arms[i].site;
                    if (spin[site] != hidden || uniform() >= probabilities[f][i]) continue;
                    if (first < 0) first = site;
                    else right.join(first, site);
                }
            }
        }
        const auto h = seed_partition(left, model.seeds), k = seed_partition(right, model.seeds);
        const auto score = readout(h, k, weights, ports);
        const auto rank = rank_of(h, k, ports, model.seeds);
        const int r1 = rank_of(h, k, ports, 1).cycle, r2 = rank_of(h, k, ports, 2).cycle,
                  r4 = rank_of(h, k, ports, 4).cycle;
        if (!(0 == r1 && r1 <= r2 && r2 <= r4 && r4 <= rank.cycle))
            throw std::logic_error("nested port cycle ranks failed monotonicity");
        std::cout << score.all << ' ' << score.two << ' ' << score.rest << ' ' << score.a1
                  << ' ' << score.a2 << ' ' << score.untouched << ' ' << score.two_joined
                  << ' ' << rank.h << ' ' << rank.k << ' ' << rank.join << ' ' << rank.cycle
                  << ' ' << r1 << ' ' << r2 << ' ' << r4;
        for (const int label : h) std::cout << ' ' << label;
        for (const int label : k) std::cout << ' ' << label;
        std::cout << '\n';
    }
}

void measure_rank(Model model, const std::vector<bool>& inside, const std::vector<int>& ports,
                  unsigned repeats, std::uint64_t seed, int mode) {
    if (model.mass.size() != inside.size()) throw std::runtime_error("input seed-free components were not stripped");
    const auto layout = make_layout(primal(model), model.seeds, mode);
    if (!layout.possible()) throw std::runtime_error("the archived full layout no longer fits");
    const auto pendants = peel_pendants(model);
    auto core = restrict_layout(layout, pendants.map, model.seeds, static_cast<int>(model.mass.size()));
    channel_factors(core, model);
    const auto response = solve(core, model);
    prepare_probabilities(core, model);
    std::cout << layout.width << ' ' << layout.table_bytes << ' ' << inside.size() << ' '
              << model.mass.size() << ' ' << core.width;
    for (double value : response) std::cout << ' ' << value;
    std::cout << '\n';
    draws(core, model, pendants, inside, ports, repeats, seed);
}

}  // namespace

#ifndef REGION_RANK_ENTRY
#define REGION_RANK_ENTRY main
#endif
int REGION_RANK_ENTRY() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        check_partition();
        unsigned repeats;
        std::uint64_t seed;
        int mode, k, h, n, edges, stars, seeds;
        while (std::cin >> repeats >> seed >> mode >> k >> h >> n >> edges >> stars >> seeds) {
            if (k < 1 || k > seeds || h < 1 || h > n - seeds)
                throw std::runtime_error("invalid region terminal list");
            std::vector<int> ports(k);
            std::vector<bool> inside(n);
            for (int& v : ports)
                if (!(std::cin >> v) || v < 0 || v >= seeds) throw std::runtime_error("invalid port");
            for (int i = 0; i < h; ++i) {
                int v;
                if (!(std::cin >> v) || v < seeds || v >= n || inside[v]) throw std::runtime_error("invalid region site");
                inside[v] = true;
            }
            measure_rank(read_model(n, edges, stars, seeds), inside, ports, repeats, seed, mode);
        }
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

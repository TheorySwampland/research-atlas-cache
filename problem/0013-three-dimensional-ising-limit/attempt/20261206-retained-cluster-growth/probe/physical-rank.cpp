#define REGION_RANK_ENTRY region_rank_cli
#include "region-rank.cpp"
#undef REGION_RANK_ENTRY

namespace {

void draws_with_mass(const Layout& layout, const Model& model, const Pendants& peeled,
                     const std::vector<bool>& inside, const std::vector<int>& ports, int anchor,
                     unsigned count, std::uint64_t seed, std::uint64_t pendant_seed) {
    std::mt19937_64 rng(seed), pendant_rng(pendant_seed);
    auto uniform = [&] { return (rng() >> 11) * 0x1.0p-53; };
    auto pendant_uniform = [&] { return (pendant_rng() >> 11) * 0x1.0p-53; };
    const int n = static_cast<int>(model.mass.size());
    std::vector<RegionPair> links;
    for (const auto& edge : model.edges) {
        const bool a = inside[peeled.original_site[edge.a]], b = inside[peeled.original_site[edge.b]];
        if (edge.a >= model.seeds && edge.b >= model.seeds && a != b)
            throw std::logic_error("a gate edge crosses the selected region boundary");
        links.push_back({edge.a, edge.b, bond_probability(edge.j), a || b});
    }
    std::vector<std::vector<double>> probabilities(model.stars.size());
    for (std::size_t i = 0; i < model.stars.size(); ++i)
        for (const auto& arm : model.stars[i].arms) {
            if (arm.site >= model.seeds) throw std::logic_error("an inner compressed star touches a gate");
            probabilities[i].push_back(bond_probability(arm.j));
        }
    std::vector<int> attachments, h_sites;
    for (int site = 0; site < n; ++site) {
        const int raw = peeled.original_site[site];
        if (!peeled.children[raw].empty() || !peeled.stars[raw].empty()) attachments.push_back(site);
        if (inside[raw]) h_sites.push_back(site);
    }
    auto pendant_star_mass = [&](int v) {
        double mass = 0;
        for (const auto& star : peeled.stars[v]) {
            const int connected = star.copies == 1 ? pendant_uniform() < star.probability
                : std::binomial_distribution<int>(star.copies, star.probability)(pendant_rng);
            mass += connected * star.mass_each;
        }
        return mass;
    };
    std::vector<unsigned char> spin(n), contains_seed(n);
    std::vector<double> h_mass(n);
    std::vector<int> visit;
    Forest left(n), right(n);
    SeedClusters glued(peeled.remaining_mass);
    for (unsigned draw = 0; draw < count; ++draw) {
        // Use the identical spin and core ES stream as region-rank.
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
        glued.reset();
        for (const auto& link : links) {
            if (spin[link.a] != spin[link.b] || uniform() >= link.p) continue;
            (link.inside ? left : right).join(link.a, link.b);
            glued.join(link.a, link.b);
        }
        for (std::size_t f = 0; f < model.stars.size(); ++f) {
            const auto& star = model.stars[f];
            double field = 0.;
            for (const auto& arm : star.arms) field += spin[arm.site] ? arm.j : -arm.j;
            const double plus = .5 * (1 + std::tanh(field));
            for (int copy = 0; copy < star.copies; ++copy) {
                const bool hidden = uniform() < plus;
                int first = -1;
                for (std::size_t i = 0; i < star.arms.size(); ++i) {
                    const int site = star.arms[i].site;
                    if (spin[site] != hidden || uniform() >= probabilities[f][i]) continue;
                    if (first < 0) first = site;
                    else {
                        right.join(first, site);
                        glued.join(first, site);
                    }
                }
                if (first >= 0) glued.mass[glued.root(first)] += star.mass / star.copies;
            }
        }
        std::fill(contains_seed.begin(), contains_seed.end(), 0);
        std::fill(h_mass.begin(), h_mass.end(), 0.);
        for (int i = 0; i < model.seeds; ++i) contains_seed[glued.root(i)] = 1;
        for (int i : h_sites) h_mass[glued.root(i)] += peeled.remaining_mass[i];
        for (int i : attachments) {
            const int root = glued.root(i);
            if (!contains_seed[root]) continue;
            const int v = peeled.original_site[i];
            glued.mass[root] += pendant_star_mass(v);
            visit.clear();
            for (const auto& arm : peeled.children[v])
                if (pendant_uniform() < arm.probability) visit.push_back(arm.child);
            for (std::size_t a = 0; a < visit.size(); ++a) {
                const int w = visit[a];
                glued.mass[root] += peeled.raw_mass[w] + pendant_star_mass(w);
                if (inside[w]) h_mass[root] += peeled.raw_mass[w];
                for (const auto& arm : peeled.children[w])
                    if (pendant_uniform() < arm.probability) visit.push_back(arm.child);
            }
        }
        int winner = glued.root(0);
        for (int i = 1; i < model.seeds; ++i) {
            const int root = glued.root(i);
            if (glued.mass[root] > glued.mass[winner]) winner = root;
        }
        const auto h = seed_partition(left, model.seeds), k = seed_partition(right, model.seeds);
        const auto rank = rank_of(h, k, ports, model.seeds);
        std::cout << rank.cycle << ' ' << glued.mass[winner] << ' ' << h_mass[winner] << ' '
                  << glued.mass[glued.root(anchor)];
        for (int label : h) std::cout << ' ' << label;
        for (int label : k) std::cout << ' ' << label;
        std::cout << '\n';
    }
}

}  // namespace

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        unsigned count;
        std::uint64_t seed, pendant_seed;
        int anchor, order, k, h, n, edges, stars, seeds;
        while (std::cin >> count >> seed >> pendant_seed >> anchor >> order >> k >> h >> n >> edges >> stars >> seeds) {
            if (k < 1 || k > seeds || h < 1 || h > n - seeds || anchor < 0 || anchor >= seeds)
                throw std::runtime_error("invalid ranked region terminal list");
            std::vector<int> ports(k);
            std::vector<bool> inside(n);
            for (int& site : ports)
                if (!(std::cin >> site) || site < 0 || site >= seeds) throw std::runtime_error("invalid port");
            for (int i = 0; i < h; ++i) {
                int site;
                if (!(std::cin >> site) || site < seeds || site >= n || inside[site])
                    throw std::runtime_error("invalid region site");
                inside[site] = true;
            }
            auto model = read_model(n, edges, stars, seeds);
            if (model.mass.size() != inside.size())
                throw std::runtime_error("seed-free components were not removed");
            const auto layout = make_layout(primal(model), model.seeds, order);
            if (!layout.possible()) throw std::runtime_error("the frozen full layout no longer fits");
            const auto peeled = peel_pendants(model);
            auto core = restrict_layout(layout, peeled.map, model.seeds, static_cast<int>(model.mass.size()));
            if (!core.possible()) throw std::runtime_error("the frozen core layout no longer fits");
            channel_factors(core, model);
            const auto response = solve(core, model);
            prepare_probabilities(core, model);
            std::cout << layout.width << ' ' << layout.table_bytes << ' ' << core.width;
            for (double value : response) std::cout << ' ' << value;
            std::cout << '\n';
            draws_with_mass(core, model, peeled, inside, ports, anchor, count, seed, pendant_seed);
        }
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

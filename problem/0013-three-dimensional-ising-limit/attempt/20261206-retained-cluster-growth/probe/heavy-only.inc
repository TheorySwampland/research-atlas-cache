constexpr int seam_patch_count = 12;
constexpr std::array heavy_face_fields{"direct", "trace", "collision", "sharp_collision"};
constexpr std::array heavy_threshold_names{
    "half", "exp_minus_1", "quarter", "exp_minus_2", "eighth", "sixteenth", "thirty_second", "sixty_fourth",
};

struct HeavyBestPath {
    double integrated = 0;
    std::array<std::int64_t, heavy_threshold_names.size()> threshold_mass{};
};

struct HeavyFace {
    double direct = 0, trace = 0, collision = 0, sharp_collision = 0;

    void add(const HeavyFace& patch) {
        direct += patch.direct;
        trace += patch.trace;
        collision += patch.collision;
        sharp_collision += patch.sharp_collision;
    }
};

std::int64_t heavy_only_gain(const std::vector<int>& masses, const std::vector<HeavyPathBundle>& bundles,
                             int cutoff, bool shadow) {
    Forest components(static_cast<int>(masses.size()));
    components.reset();
    for (const auto& edge : bundles)
        if ((shadow ? edge.shadow_open : edge.actual_open)
            && masses[edge.left] > cutoff && masses[edge.right] > cutoff)
            components.join(edge.left, edge.right);
    std::vector<int> joined(masses.size());
    std::int64_t gain = 0;
    for (std::size_t i = 0; i < masses.size(); ++i) {
        if (masses[i] <= cutoff) continue;
        auto& accumulated = joined[components.root(static_cast<int>(i))];
        gain += 2 * static_cast<std::int64_t>(masses[i]) * accumulated;
        accumulated += masses[i];
    }
    return gain;
}

HeavyBestPath heavy_best_path_gain(const std::vector<int>& masses, const std::vector<HeavyPathBundle>& bundles,
                                   const std::vector<int>& contacts, int cutoff, bool half_only = false) {
    std::vector<int> id(masses.size(), -1), heavy_mass;
    for (std::size_t i = 0; i < masses.size(); ++i)
        if (masses[i] > cutoff) {
            id[i] = static_cast<int>(heavy_mass.size());
            heavy_mass.push_back(masses[i]);
        }

    using Neighbor = std::pair<int, double>;
    std::vector<std::vector<Neighbor>> adjacency(heavy_mass.size());
    for (std::size_t i = 0; i < bundles.size(); ++i) {
        const auto& edge = bundles[i];
        const int a = id[edge.left], b = id[edge.right];
        if (a < 0 || b < 0) continue;
        // Compute -log(tanh(beta * n)) without rounding strong bonds to 1.
        const double e = std::exp(-2 * beta * contacts[i]);
        const double cost = std::log1p(e) - std::log1p(-e);
        adjacency[a].emplace_back(b, cost);
        adjacency[b].emplace_back(a, cost);
    }

    using Distance = std::pair<double, int>;
    std::priority_queue<Distance, std::vector<Distance>, std::greater<Distance>> queue;
    const auto infinity = std::numeric_limits<double>::infinity();
    std::vector<double> distances(heavy_mass.size());
    const double log_two = std::log(2.0);
    const std::array cutoffs{log_two, 1.0, 2 * log_two, 2.0, 3 * log_two,
                             4 * log_two, 5 * log_two, 6 * log_two};
    HeavyBestPath result;
    for (std::size_t a = 0; a < heavy_mass.size(); ++a) {
        if (adjacency[a].empty()) continue;
        std::fill(distances.begin(), distances.end(), infinity);
        distances[a] = 0;
        queue.emplace(0, static_cast<int>(a));
        double reached_mass = 0;
        while (!queue.empty()) {
            const auto [distance, b] = queue.top();
            queue.pop();
            if (distance != distances[b]) continue;
            if (static_cast<std::size_t>(b) > a) {
                reached_mass += heavy_mass[b] * std::exp(-distance);
                const auto end = half_only ? cutoffs.begin() + 1 : cutoffs.end();
                const auto boundary = std::lower_bound(cutoffs.begin(), end, distance);
                if (boundary != end)
                    result.threshold_mass[boundary - cutoffs.begin()] +=
                        2 * std::int64_t{heavy_mass[a]} * heavy_mass[b];
            }
            for (const auto& [next, cost] : adjacency[b]) {
                const double proposed = distance + cost;
                if (proposed >= distances[next]) continue;
                distances[next] = proposed;
                queue.emplace(proposed, next);
            }
        }
        result.integrated += 2 * heavy_mass[a] * reached_mass;
    }
    if (!half_only)
        for (std::size_t i = 1; i < result.threshold_mass.size(); ++i)
            result.threshold_mass[i] += result.threshold_mass[i - 1];
    return result;
}

class HeavyFaceAudit {
public:
    explicit HeavyFaceAudit(int volume) : counts_(volume) {}

    std::array<HeavyFace, seam_patch_count> measure(
        Forest& forest, const std::vector<Bond>& edges, const std::vector<double>& weight,
        int side, int width, int cutoff) {
        const int area = side * side;
        const int child = width / 2;
        for (auto& patch : patches_) patch.clear();
        for (const auto& [a, b] : edges) {
            const int axis = b - a == area ? 0 : b - a == side ? 1 : 2;
            const std::array coordinates{a / area, (a / side) % side, a % side};
            const int u = (coordinates[(axis + 1) % 3] / child) % 2;
            const int v = (coordinates[(axis + 2) % 3] / child) % 2;
            const auto left = static_cast<PairKey>(forest.root(a));
            const auto right = static_cast<PairKey>(forest.root(b));
            patches_[4 * axis + 2 * u + v].push_back((left << 32) | right);
        }
        std::array<HeavyFace, seam_patch_count> result{};
        for (std::size_t i = 0; i < patches_.size(); ++i) {
            if (patches_[i].size() != static_cast<std::size_t>(child * child))
                throw std::runtime_error("heavy face audit expected a complete child-pair patch");
            result[i] = measure_patch(forest, patches_[i], weight, cutoff);
        }
        return result;
    }

private:
    std::vector<int> counts_;
    std::array<std::vector<PairKey>, seam_patch_count> patches_;

    static int left(PairKey pair) { return static_cast<int>(pair >> 32); }
    static int right(PairKey pair) { return static_cast<int>(pair & 0xffffffffULL); }

    HeavyFace measure_patch(const Forest& forest, std::vector<PairKey>& sites,
                            const std::vector<double>& weight, int cutoff) {
        for (const auto pair : sites) {
            ++counts_[left(pair)];
            ++counts_[right(pair)];
        }
        std::sort(sites.begin(), sites.end());
        HeavyFace result;
        double weighted_n = 0, weighted_n_squared = 0;
        for (std::size_t first = 0; first < sites.size();) {
            const auto pair = sites[first];
            std::size_t last = first + 1;
            while (last < sites.size() && sites[last] == pair) ++last;
            const int a = left(pair), b = right(pair);
            if (forest.mass(a) > cutoff && forest.mass(b) > cutoff) {
                const auto n = last - first;
                if (n > static_cast<std::size_t>(std::min(counts_[a], counts_[b])))
                    throw std::runtime_error("contact multiplicity exceeds face trace");
                const double ab = static_cast<double>(forest.mass(a)) * forest.mass(b);
                result.direct += 2 * ab * weight[n];
                result.trace += 2 * weight[1] * ab * n / std::sqrt(static_cast<double>(counts_[a]) * counts_[b]);
                weighted_n += ab * n;
                weighted_n_squared += ab * n * n;
            }
            first = last;
        }
        if (weighted_n_squared > 0) {
            result.collision = 2 * weight[1] * weighted_n * weighted_n / weighted_n_squared;
            const double c = 2 / std::expm1(2 * beta);
            result.sharp_collision = 2 * weighted_n * weighted_n / (weighted_n_squared + c * weighted_n);
        }
        for (const auto pair : sites) {
            counts_[left(pair)] = 0;
            counts_[right(pair)] = 0;
        }
        if (std::max({result.trace, result.collision, result.sharp_collision}) > (1 + 1e-12) * result.direct)
            throw std::runtime_error("face minorant exceeds direct score");
        return result;
    }
};

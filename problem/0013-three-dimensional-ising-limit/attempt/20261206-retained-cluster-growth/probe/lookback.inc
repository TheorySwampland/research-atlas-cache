class LookbackProbe {
public:
    using SeamLevels = std::vector<std::vector<std::vector<Bond>>>;

    LookbackProbe(int side, std::uint64_t seed, std::ostream& stats, std::ostream& replay)
        : side_(side), volume_(side * side * side), identity_(volume_), stats_(stats), replay_(replay) {
        for (std::size_t k = 1; k < draws_.size(); ++k)
            draws_[k].seed(seed + 0x9e3779b97f4a7c15ULL * k);
        stats_ << "sample,k,b,base,before,available,sim_available,sim_selected,sim_open,all_j,all_j_cross,"
                  "all_half_mass,all_half_mass_cross,selected_j,selected_j_cross,selected_half_mass,"
                  "selected_half_mass_cross,direct3_mass,direct3_j\n";
    }

    template<class Rank>
    void observe(Forest& reached, std::size_t start, const SeamLevels& layers,
                 const std::vector<double>& weight, Rank rank) {
        const auto root_level = layers.size() - 1;
        const auto k = root_level - start;
        const auto base = second(reached);
        if (k == 0) {
            const auto& edges = layers.back().front();
            auto matching = rank(reached, edges);
            write(k, base, reached, make_bundles(std::move(matching.bond_pair)),
                  std::move(matching.ranked_pair), weight, {});
            return;
        }
        Forest auxiliary = reached;
        OpenCounts counts;
        for (auto level = start; level < root_level; ++level) {
            const int cutoff = static_cast<int>(std::sqrt(16 << level));
            for (const auto& edges : layers[level]) {
                if (level == start) {
                    auto matching = rank(auxiliary, edges);
                    std::sort(matching.ranked_pair.begin(), matching.ranked_pair.end());
                    auto retain = [&](const Bundle& bundle) {
                        return std::binary_search(matching.ranked_pair.begin(), matching.ranked_pair.end(), bundle.key);
                    };
                    open(auxiliary, make_bundles(std::move(matching.bond_pair)), weight, draws_[k], counts, retain);
                } else {
                    auto retain = [&](const Bundle& bundle) {
                        return auxiliary.mass(left(bundle.key)) > cutoff || auxiliary.mass(right(bundle.key)) > cutoff;
                    };
                    open(auxiliary, make_bundles(physical(auxiliary, edges)), weight, draws_[k], counts, retain);
                }
            }
        }
        write(k, base, auxiliary, make_bundles(physical(auxiliary, layers.back().front())), {}, weight, counts);
    }

    void finish(const Forest& forest, const Forest& native, const std::array<int, 2>& native_open,
                const std::array<int, 2>& available, const std::array<int, 2>& selected,
                const std::array<int, 2>& open) {
        replay_ << native_open[0] << ',' << native_open[1];
        for (int level = 0; level < 2; ++level)
            replay_ << ',' << available[level] << ',' << selected[level] << ',' << open[level];
        native.write(replay_);
        forest.write(replay_);
        replay_ << '\n';
        ++sample_;
    }

private:
    struct Bundle {
        PairKey key;
        int contacts;
    };
    struct OpenCounts {
        int available = 0, selected = 0, open = 0;
    };
    struct Link {
        int vertex;
        double cost;
        bool selected;
    };
    struct Readout {
        double best = 0, cross = 0;
        std::int64_t half_mass = 0, half_mass_cross = 0;
    };

    int side_, volume_, sample_ = 0;
    std::vector<int> identity_;
    std::array<std::mt19937_64, 4> draws_;
    std::ostream& stats_;
    std::ostream& replay_;

    static int left(PairKey key) { return static_cast<int>(key >> 32); }
    static int right(PairKey key) { return static_cast<int>(key & 0xffffffffULL); }

    int octant(int a) const {
        const int half = side_ / 2;
        return 4 * (a / (side_ * side_) >= half)
             + 2 * (a / side_ % side_ >= half) + (a % side_ >= half);
    }

    std::int64_t second(const Forest& forest) const {
        std::int64_t result = 0;
        for (int root = 0; root < volume_; ++root) {
            if (!forest.is_root(root)) continue;
            const auto sites = std::int64_t(forest.mass(root));
            result += sites * sites;
        }
        return result;
    }

    static std::vector<PairKey> physical(Forest& forest, const std::vector<Bond>& edges) {
        std::vector<PairKey> keys;
        keys.reserve(edges.size());
        for (const auto& [x, y] : edges) {
            int a = forest.root(x), b = forest.root(y);
            if (a > b) std::swap(a, b);
            if (a == b) throw std::runtime_error("unopened auxiliary seam has an already joined pair");
            keys.push_back((static_cast<PairKey>(a) << 32) | static_cast<PairKey>(b));
        }
        return keys;
    }

    static std::vector<Bundle> make_bundles(std::vector<PairKey> keys) {
        std::sort(keys.begin(), keys.end());
        std::vector<Bundle> candidates;
        for (std::size_t first = 0; first < keys.size();) {
            const auto key = keys[first];
            std::size_t last = first + 1;
            while (last < keys.size() && keys[last] == key) ++last;
            candidates.push_back({key, static_cast<int>(last - first)});
            first = last;
        }
        return candidates;
    }

    template<class Retain>
    static void open(Forest& forest, const std::vector<Bundle>& candidates, const std::vector<double>& weight,
                     std::mt19937_64& rng, OpenCounts& counts, Retain retain) {
        std::vector<PairKey> opened;
        counts.available += candidates.size();
        for (const auto& bundle : candidates) {
            if (!retain(bundle)) continue;
            ++counts.selected;
            const double draw = static_cast<double>(rng() >> 11) * 0x1p-53;
            if (draw < weight[bundle.contacts]) opened.push_back(bundle.key);
        }
        counts.open += opened.size();
        for (const auto key : opened) forest.join(left(key), right(key));
    }

    static Readout path(const std::vector<std::vector<Link>>& graph, const std::vector<int>& mass,
                        const std::vector<int>& origin, bool selected_only) {
        Readout result;
        const double radius = std::log(2.0);
        const double infinity = std::numeric_limits<double>::infinity();
        std::vector<double> distance(graph.size(), infinity);
        using Step = std::pair<double, int>;
        std::priority_queue<Step, std::vector<Step>, std::greater<Step>> queue;
        std::vector<int> read;
        for (int a = 0; a < static_cast<int>(graph.size()); ++a) {
            distance[a] = 0;
            queue.emplace(0, a);
            while (!queue.empty()) {
                const auto [cost, b] = queue.top();
                queue.pop();
                if (cost != distance[b]) continue;
                read.push_back(b);
                if (b > a) {
                    const auto pair_mass = 2 * std::int64_t(mass[a]) * mass[b];
                    const double term = pair_mass * std::exp(-cost);
                    result.best += term;
                    if (cost <= radius) result.half_mass += pair_mass;
                    if (origin[a] != origin[b]) {
                        result.cross += term;
                        if (cost <= radius) result.half_mass_cross += pair_mass;
                    }
                }
                for (const auto& link : graph[b]) {
                    if (selected_only && !link.selected) continue;
                    const double next = cost + link.cost;
                    if (next >= distance[link.vertex]) continue;
                    distance[link.vertex] = next;
                    queue.emplace(next, link.vertex);
                }
            }
            for (const auto b : read) distance[b] = infinity;
            read.clear();
        }
        return result;
    }

    void write(std::size_t k, std::int64_t base, const Forest& forest, const std::vector<Bundle>& candidates,
               std::vector<PairKey> selected, const std::vector<double>& weight, const OpenCounts& counts) {
        const int cutoff = static_cast<int>(std::sqrt(side_));
        std::sort(selected.begin(), selected.end());
        std::fill(identity_.begin(), identity_.end(), -1);
        std::vector<int> mass, origin;
        std::vector<std::vector<Link>> graph;
        auto vertex = [&](int root) {
            auto& id = identity_[root];
            if (id >= 0) return id;
            id = static_cast<int>(graph.size());
            graph.emplace_back();
            mass.push_back(forest.mass(root));
            origin.push_back(octant(root));
            return id;
        };
        std::int64_t direct3_mass = 0;
        double direct3_j = 0;
        for (const auto& bundle : candidates) {
            const int a = left(bundle.key), b = right(bundle.key);
            if (forest.mass(a) <= cutoff || forest.mass(b) <= cutoff) continue;
            const int i = vertex(a), j = vertex(b);
            if (origin[i] == origin[j]) throw std::runtime_error("root seam joins the same octant");
            const double e = std::exp(-2 * beta * bundle.contacts);
            const double cost = std::log1p(e) - std::log1p(-e);
            const bool keep = std::binary_search(selected.begin(), selected.end(), bundle.key);
            graph[i].push_back({j, cost, keep});
            graph[j].push_back({i, cost, keep});
            if (bundle.contacts >= 3) {
                const auto pair_mass = 2 * std::int64_t(mass[i]) * mass[j];
                direct3_mass += pair_mass;
                direct3_j += pair_mass * weight[bundle.contacts];
            }
        }
        const auto all_score = path(graph, mass, origin, false);
        const auto selected_score = k == 0 ? path(graph, mass, origin, true) : Readout{};
        stats_ << sample_ << ',' << k << ',' << (side_ >> (k + 1)) << ',' << base << ',' << (k == 0 ? base : second(forest))
               << ',' << candidates.size() << ',' << counts.available << ',' << counts.selected << ',' << counts.open;
        for (const auto& score : {all_score, selected_score})
            stats_ << ',' << score.best << ',' << score.cross << ',' << score.half_mass << ',' << score.half_mass_cross;
        stats_ << ',' << direct3_mass << ',' << direct3_j << '\n';
    }
};

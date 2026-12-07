class BridgeProbe {
public:
    BridgeProbe(int side, std::ostream& out)
        : side_(side), volume_(side * side * side), vertex_for_root_(volume_), out_(out) {
        out_ << "sample,native_lower_open,native_root_open,P75_lower_available,P75_lower_selected,"
                "P75_lower_open,P75_root_available,P75_root_selected,P75_root_open,native_second,"
                "P75_second,before,actual_gain,prehistory,within_radius,grouped_internal,heavy_vertices,groups";
        for (int face = 0; face < face_count; ++face)
            for (const std::string key : {"raw", "weighted", "sorted", "singleton", "singleton_all"})
                out_ << ",face_" << face << '_' << key;
        out_ << '\n';
    }

    void observe(Forest& forest, const std::vector<Matching>& child_matches,
                 const std::vector<Bond>& root_edges, const std::vector<double>& weight) {
        const int cutoff = static_cast<int>(std::sqrt(side_ / 2));
        std::fill(vertex_for_root_.begin(), vertex_for_root_.end(), -1);
        std::vector<int> mass;
        prehistory_ = 0;
        for (int root = 0; root < volume_; ++root) {
            if (!forest.is_root(root)) continue;
            const int sites = forest.mass(root);
            prehistory_ += std::int64_t(sites) * sites;
            if (sites <= cutoff) continue;
            vertex_for_root_[root] = static_cast<int>(mass.size());
            mass.push_back(sites);
        }

        Graph graph(mass.size());
        for (const auto& match : child_matches) {
            auto physical = match.bond_pair;
            auto selected = match.ranked_pair;
            std::sort(physical.begin(), physical.end());
            std::sort(selected.begin(), selected.end());
            for (std::size_t first = 0; first < physical.size();) {
                const auto key = physical[first];
                const auto last = std::upper_bound(physical.begin() + first, physical.end(), key);
                const int a = vertex_for_root_[left_of(key)], b = vertex_for_root_[right_of(key)];
                const double cost = -std::log(weight[last - (physical.begin() + first)]);
                if (a >= 0 && b >= 0 && cost <= radius
                    && std::binary_search(selected.begin(), selected.end(), key)) {
                    graph[a].emplace_back(cost, b);
                    graph[b].emplace_back(cost, a);
                }
                first = last - physical.begin();
            }
        }

        auto partition = group(graph, mass);
        heavy_vertices_ = mass.size();
        groups_ = partition.mass.size();
        read_faces(forest, root_edges, weight, partition);
    }

    void before_root(const Forest& forest) { before_root_ = second(forest); }

    void finish(const Forest& forest, const Forest& native, const std::array<int, 2>& native_open,
                const std::array<int, 2>& available, const std::array<int, 2>& selected,
                const std::array<int, 2>& open) {
        const auto after = second(forest);
        out_ << sample_++ << ',' << native_open[0] << ',' << native_open[1];
        for (int level = 0; level < 2; ++level)
            out_ << ',' << available[level] << ',' << selected[level] << ',' << open[level];
        out_ << ',' << second(native) << ',' << after << ',' << before_root_ << ',' << after - before_root_
             << ',' << prehistory_ << ',' << within_radius_ << ',' << grouped_internal_
             << ',' << heavy_vertices_ << ',' << groups_;
        for (const auto& face : faces_)
            out_ << ',' << face.raw << ',' << face.weighted << ',' << face.sorted
                 << ',' << face.singleton << ',' << face.singleton_all;
        out_ << '\n';
    }

private:
    static constexpr double rho = .75;
    static constexpr int face_count = 12;
    static inline const double radius = std::log(2.0);
    using Link = std::pair<double, int>;
    using Graph = std::vector<std::vector<Link>>;
    struct Partition {
        std::vector<int> label, mass;
        std::vector<double> probability, weighted_mass;
    };
    struct Contacts {
        std::vector<double> probability;
        double weighted_count = 0.0;
    };
    struct Face {
        double raw = 0, weighted = 0, sorted = 0, singleton = 0, singleton_all = 0;
    };

    int side_, volume_, sample_ = 0;
    std::int64_t before_root_ = 0, prehistory_ = 0, within_radius_ = 0, grouped_internal_ = 0;
    std::size_t heavy_vertices_ = 0, groups_ = 0;
    std::vector<int> vertex_for_root_;
    std::array<Face, face_count> faces_{};
    std::ostream& out_;

    static int left_of(PairKey key) { return static_cast<int>(key >> 32); }
    static int right_of(PairKey key) { return static_cast<int>(key & 0xffffffffULL); }
    static PairKey pair_key(int a, int b) {
        return (static_cast<PairKey>(a) << 32) | static_cast<PairKey>(b);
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

    Partition group(const Graph& graph, const std::vector<int>& mass) {
        const auto vertices = static_cast<int>(graph.size());
        Graph balls(vertices);
        std::vector<std::vector<int>> containing(vertices);
        std::vector<double> distance(vertices, std::numeric_limits<double>::infinity());
        std::priority_queue<std::pair<int, int>> candidates;
        std::vector<int> remaining(vertices, 0);
        within_radius_ = 0;
        grouped_internal_ = 0;
        for (int center = 0; center < vertices; ++center) {
            std::priority_queue<Link, std::vector<Link>, std::greater<>> pending;
            distance[center] = 0;
            pending.emplace(0, center);
            while (!pending.empty()) {
                const auto [cost, a] = pending.top();
                pending.pop();
                if (cost != distance[a]) continue;
                balls[center].emplace_back(cost, a);
                containing[a].push_back(center);
                remaining[center] += mass[a];
                for (const auto& [length, b] : graph[a]) {
                    const double next = cost + length;
                    if (next > radius || next >= distance[b]) continue;
                    distance[b] = next;
                    pending.emplace(next, b);
                }
            }
            within_radius_ += std::int64_t(mass[center]) * (remaining[center] - mass[center]);
            candidates.emplace(remaining[center], -center);
            for (const auto& member : balls[center])
                distance[member.second] = std::numeric_limits<double>::infinity();
        }

        // The child graphs are disjoint, so interleaving their choices preserves every child's greedy order.
        // Frozen neighborhoods include paths through vertices assigned to earlier balls.
        Partition result;
        result.label.assign(vertices, -1);
        result.probability.resize(vertices);
        while (!candidates.empty()) {
            const auto [total, negative_center] = candidates.top();
            candidates.pop();
            const int center = -negative_center;
            if (result.label[center] >= 0 || total != remaining[center]) continue;
            const auto label = static_cast<int>(result.mass.size());
            double weighted_mass = 0.0;
            std::int64_t diagonal = 0;
            for (const auto& [cost, a] : balls[center]) {
                if (result.label[a] >= 0) continue;
                result.label[a] = label;
                result.probability[a] = std::exp(-cost);
                weighted_mass += mass[a] * result.probability[a];
                diagonal += std::int64_t(mass[a]) * mass[a];
                for (const int other : containing[a]) {
                    remaining[other] -= mass[a];
                    if (result.label[other] < 0) candidates.emplace(remaining[other], -other);
                }
            }
            result.mass.push_back(total);
            result.weighted_mass.push_back(weighted_mass);
            grouped_internal_ += std::int64_t(total) * total - diagonal;
        }
        if (std::find(result.label.begin(), result.label.end(), -1) != result.label.end()
            || 2 * grouped_internal_ < within_radius_)
            throw std::runtime_error("invalid mass-greedy ball partition");
        return result;
    }

    int face_of(int a, int b) const {
        const int area = side_ * side_;
        const std::array coordinate{a / area, a / side_ % side_, a % side_};
        const int direction = b - a == area ? 0 : (b - a == side_ ? 1 : 2);
        const int half = side_ / 2;
        return 4 * direction + 2 * (coordinate[(direction + 1) % 3] / half)
             + coordinate[(direction + 2) % 3] / half;
    }

    void read_faces(Forest& forest, const std::vector<Bond>& root_edges, const std::vector<double>& weight,
                    const Partition& partition) {
        std::array<std::unordered_map<PairKey, int>, face_count> singleton;
        std::array<std::unordered_map<PairKey, Contacts>, face_count> grouped;
        for (const auto& [a, b] : root_edges) {
            const int face = face_of(a, b);
            const int left_root = forest.root(a), right_root = forest.root(b);
            ++singleton[face][pair_key(left_root, right_root)];
            const int i = vertex_for_root_[left_root], j = vertex_for_root_[right_root];
            if (i < 0 || j < 0) continue;
            auto& touch = grouped[face][pair_key(partition.label[i], partition.label[j])];
            const double probability = partition.probability[i] * partition.probability[j];
            touch.probability.push_back(probability);
            touch.weighted_count += probability;
        }
        faces_ = {};
        for (int f = 0; f < face_count; ++f) {
            auto& face = faces_[f];
            for (const auto& [key, count] : singleton[f]) {
                const int a = left_of(key), b = right_of(key);
                const double score = 2 * rho * forest.mass(a) * forest.mass(b) * weight[count];
                face.singleton_all += score;
                if (vertex_for_root_[a] >= 0 && vertex_for_root_[b] >= 0) face.singleton += score;
            }
            for (auto& [key, touch] : grouped[f]) {
                const int i = left_of(key), j = right_of(key);
                const auto count = touch.probability.size();
                const double prefactor = 2 * rho * partition.weighted_mass[i] * partition.weighted_mass[j];
                face.raw += 2.0 * partition.mass[i] * partition.mass[j] * weight[count];
                face.weighted += prefactor * (touch.weighted_count / count) * weight[count];
                std::sort(touch.probability.begin(), touch.probability.end(), std::greater<>());
                double sorted_factor = 0;
                for (std::size_t rank = 0; rank < count; ++rank)
                    sorted_factor += touch.probability[rank] * (weight[rank + 1] - weight[rank]);
                face.sorted += prefactor * sorted_factor;
            }
        }
    }
};

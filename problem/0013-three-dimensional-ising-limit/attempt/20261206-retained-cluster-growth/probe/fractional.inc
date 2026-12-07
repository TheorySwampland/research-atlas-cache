class FractionalProbe {
public:
    FractionalProbe(int side, std::ostream& stats, std::ostream& replay)
        : volume_(side * side * side), crossing_thresholds_{threshold_1p5(side), side * side},
          stats_(stats), replay_(replay) {
        stats_ << "sample,width,before,after,delta,lower,heavy_path_mass_half,vertices,nontrivial_balls,"
                  "tail_1p5,tail_2,tail_1p5_small,tail_2_small,"
                  "cross_1p5_before,cross_1p5_delta,cross_1p5_lower,cross_2_before,cross_2_delta,cross_2_lower\n";
    }

    void begin_sample(const Forest& forest) { after_ = moment(forest, crossing_before_); }

    void begin_layer(int width) {
        width_ = width;
        before_ = after_;
        delta_ = lower_ = 0;
        half_mass_ = 0;
        vertices_ = nontrivial_balls_ = 0;
        thresholds_ = {threshold_1p5(width), width * width};
        tail_mass_ = small_tail_mass_ = {};
        crossing_delta_ = {};
        crossing_lower_ = {};
    }

    void begin_group(const Forest& forest, const Matching& match, const std::vector<PairKey>& selected) {
        const int cutoff = static_cast<int>(std::sqrt(width_));
        heavy_keys_.clear();
        for (const auto key : match.bond_pair)
            if (forest.mass(left(key)) > cutoff && forest.mass(right(key)) > cutoff)
                heavy_keys_.push_back(key);
        std::sort(heavy_keys_.begin(), heavy_keys_.end());

        std::unordered_map<int, int> ids;
        std::vector<int> mass;
        Graph graph;
        auto vertex = [&](int root) {
            const auto [it, created] = ids.try_emplace(root, static_cast<int>(graph.size()));
            if (created) {
                graph.emplace_back();
                mass.push_back(forest.mass(root));
            }
            return it->second;
        };
        for (std::size_t first = 0; first < heavy_keys_.size();) {
            const auto key = heavy_keys_[first];
            std::size_t last = first + 1;
            while (last < heavy_keys_.size() && heavy_keys_[last] == key) ++last;
            const auto contacts = last - first;
            if (contacts >= 3 && std::binary_search(selected.begin(), selected.end(), key)) {
                const double e = std::exp(-2 * beta * contacts);
                const double cost = std::log1p(e) - std::log1p(-e);
                if (cost <= radius) {
                    const int a = vertex(left(key)), b = vertex(right(key));
                    graph[a].emplace_back(cost, b);
                    graph[b].emplace_back(cost, a);
                }
            }
            first = last;
        }
        read_balls(graph, mass);
    }

    void observe_join(Forest& forest, int a, int b) {
        a = forest.root(a);
        b = forest.root(b);
        if (a == b) return;
        const int mass_a = forest.mass(a), mass_b = forest.mass(b);
        delta_ += power(mass_a + mass_b) - power(mass_a) - power(mass_b);
        for (std::size_t i = 0; i < crossing_thresholds_.size(); ++i) {
            const int threshold = crossing_thresholds_[i];
            crossing_delta_[i] += tail(mass_a + mass_b, threshold) - tail(mass_a, threshold) - tail(mass_b, threshold);
        }
    }

    void finish_layer() {
        after_ = before_ + delta_;
        stats_ << sample_ << ',' << width_ << ',' << before_ << ',' << after_ << ',' << delta_ << ',' << lower_
               << ',' << half_mass_ << ',' << vertices_ << ',' << nontrivial_balls_;
        for (const auto& tail : {tail_mass_, small_tail_mass_})
            for (const auto mass : tail) stats_ << ',' << mass;
        for (std::size_t i = 0; i < crossing_thresholds_.size(); ++i) {
            stats_ << ',' << crossing_before_[i] << ',' << crossing_delta_[i] << ',' << crossing_lower_[i];
            crossing_before_[i] += crossing_delta_[i];
        }
        stats_ << '\n';
    }

    void finish(const Forest& forest, const Forest& native, const std::array<int, 2>& native_open,
                const std::array<int, 2>& available, const std::array<int, 2>& selected,
                const std::array<int, 2>& open) {
        std::array<std::int64_t, 2> direct_tails;
        const double direct = moment(forest, direct_tails);
        if (std::abs(direct - after_) > 1e-9 * direct || direct_tails != crossing_before_)
            throw std::runtime_error("fractional moment or crossing mass did not telescope");
        replay_ << native_open[0] << ',' << native_open[1];
        for (int level = 0; level < 2; ++level)
            replay_ << ',' << available[level] << ',' << selected[level] << ',' << open[level];
        native.write(replay_);
        forest.write(replay_);
        replay_ << '\n';
        ++sample_;
    }

private:
    using Step = std::pair<double, int>;
    using Graph = std::vector<std::vector<Step>>;
    static inline const double radius = std::log(2.0);
    int volume_, width_ = 0, sample_ = 0;
    double before_ = 0, after_ = 0, delta_ = 0, lower_ = 0;
    std::int64_t half_mass_ = 0;
    std::size_t vertices_ = 0, nontrivial_balls_ = 0;
    std::array<int, 2> thresholds_{};
    std::array<std::int64_t, 2> tail_mass_{}, small_tail_mass_{};
    const std::array<int, 2> crossing_thresholds_;
    std::array<std::int64_t, 2> crossing_before_{}, crossing_delta_{};
    std::array<double, 2> crossing_lower_{};
    std::vector<PairKey> heavy_keys_;
    std::ostream& stats_;
    std::ostream& replay_;

    static int left(PairKey key) { return static_cast<int>(key >> 32); }
    static int right(PairKey key) { return static_cast<int>(key & 0xffffffffULL); }
    static double theta(int mass) { return std::sqrt(std::sqrt(static_cast<double>(mass))); }
    static double power(int mass) { return mass * theta(mass); }
    static int tail(int mass, int threshold) { return mass >= threshold ? mass : 0; }
    static int threshold_1p5(int width) { return static_cast<int>(std::ceil(width * std::sqrt(width))); }

    double moment(const Forest& forest, std::array<std::int64_t, 2>& tails) const {
        double value = 0;
        tails = {};
        for (int root = 0; root < volume_; ++root) {
            if (!forest.is_root(root)) continue;
            const int mass = forest.mass(root);
            value += power(mass);
            for (std::size_t i = 0; i < tails.size(); ++i)
                tails[i] += tail(mass, crossing_thresholds_[i]);
        }
        return value;
    }

    void read_balls(const Graph& graph, const std::vector<int>& mass) {
        const double infinity = std::numeric_limits<double>::infinity();
        std::vector<double> distance(graph.size(), infinity);
        std::vector<int> visited;
        std::priority_queue<Step, std::vector<Step>, std::greater<Step>> queue;
        vertices_ += graph.size();
        for (int a = 0; a < static_cast<int>(graph.size()); ++a) {
            distance[a] = 0;
            queue.emplace(0, a);
            int ball_mass = 0;
            const std::array deficit{crossing_thresholds_[0] - mass[a], crossing_thresholds_[1] - mass[a]};
            std::array<double, 2> partner{};
            while (!queue.empty()) {
                const auto [cost, b] = queue.top();
                queue.pop();
                if (cost != distance[b]) continue;
                visited.push_back(b);
                ball_mass += mass[b];
                if (b != a)
                    for (std::size_t i = 0; i < deficit.size(); ++i)
                        if (deficit[i] > 0 && mass[b] >= deficit[i] && partner[i] == 0)
                            partner[i] = std::exp(-cost);
                for (const auto& [length, next] : graph[b]) {
                    const double proposed = cost + length;
                    if (proposed > radius || proposed >= distance[next]) continue;
                    distance[next] = proposed;
                    queue.emplace(proposed, next);
                }
            }
            if (ball_mass > mass[a]) ++nontrivial_balls_;
            lower_ += .5 * mass[a] * (theta(ball_mass) - theta(mass[a]));
            half_mass_ += std::int64_t(mass[a]) * (ball_mass - mass[a]);
            for (std::size_t i = 0; i < thresholds_.size(); ++i) {
                if (ball_mass - mass[a] < thresholds_[i]) continue;
                tail_mass_[i] += mass[a];
                if (2 * mass[a] < thresholds_[i]) small_tail_mass_[i] += mass[a];
            }
            const int other = ball_mass - mass[a];
            for (std::size_t i = 0; i < deficit.size(); ++i) {
                if (deficit[i] <= 0) continue;
                const double chord = other > 2 * deficit[i] ? (.5 * other - deficit[i]) / (other - deficit[i]) : 0;
                crossing_lower_[i] += mass[a] * std::max(chord, partner[i]);
            }
            for (const int b : visited) distance[b] = infinity;
            visited.clear();
        }
    }
};

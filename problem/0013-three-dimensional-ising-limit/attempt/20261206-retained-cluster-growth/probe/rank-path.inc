constexpr int maximum_rank = 8;
constexpr std::array ranks{1, 2, 4, maximum_rank};

struct RankedComponent {
    int mass = 0;
    int representative = 0;
    int root = -1;
};

bool earlier(const RankedComponent& left, const RankedComponent& right) {
    if (left.mass != right.mass) return left.mass > right.mass;
    return left.representative < right.representative;
}

using ClusterSlots = std::array<int, maximum_rank>;

void insert_rank(std::array<RankedComponent, maximum_rank>& top, RankedComponent component) {
    const auto position = std::lower_bound(top.begin(), top.end(), component, earlier);
    if (position == top.end()) return;
    std::move_backward(position, top.end() - 1, top.end());
    *position = component;
}

struct LayerMass {
    int total = 0;
    int largest = 0;
    int count = 0;
};

class RankStage {
public:
    explicit RankStage(int cap) : cap(cap) {}
    const int cap;
    int offered = 0;
    LayerMass reading;

    void start(const std::vector<RankedComponent>& seed) {
        current_.resize(seed.size() / maximum_rank);
        parent_.resize(seed.size());
        mass_.assign(seed.size(), 0);
        representative_.resize(seed.size());
        reading = {};
        for (std::size_t i = 0; i < current_.size(); ++i) {
            current_[i].fill(-1);
            for (int j = 0; j < cap; ++j) {
                const int id = static_cast<int>(i) * maximum_rank + j;
                if (!seed[id].mass) break;
                parent_[id] = id;
                mass_[id] = seed[id].mass;
                representative_[id] = seed[id].representative;
                current_[i][j] = id;
                reading.total += mass_[id];
                reading.count += 1;
                if (!j) reading.largest += mass_[id];
            }
        }
        offered = 0;
    }

    void begin_layer() {
        next_.resize(current_.size() / 8);
        offered = reading.total;
        reading = {};
    }

    void use_open_edge(int left, int right) {
        int a = active_root(left), b = active_root(right);
        if (a < 0 || b < 0 || a == b) return;
        if (mass_[a] < mass_[b]) std::swap(a, b);
        parent_[b] = a;
        mass_[a] += mass_[b];
        representative_[a] = std::min(representative_[a], representative_[b]);
    }

    void finish_group(int group, const std::array<int, 8>& children) {
        std::array<int, 8 * maximum_rank> candidates{};
        auto end = candidates.begin();
        for (int child : children) {
            for (int id : current_[child]) {
                if (id < 0) break;
                const int head = root(id);
                if (std::find(candidates.begin(), end, head) == end) *end++ = head;
            }
        }
        const auto retained = candidates.begin() + std::min<int>(cap, end - candidates.begin());
        std::partial_sort(candidates.begin(), retained, end, [this](int a, int b) {
            return earlier({mass_[a], representative_[a], a}, {mass_[b], representative_[b], b});
        });
        auto& slots = next_[group];
        slots.fill(-1);
        for (auto item = candidates.begin(); item != retained; ++item) {
            const int id = *item;
            slots[item - candidates.begin()] = id;
            reading.total += mass_[id];
            ++reading.count;
        }
        if (retained != candidates.begin()) reading.largest += mass_[candidates.front()];
        for (auto item = retained; item != end; ++item) mass_[*item] = 0;
    }

    void finish_layer() {
        current_.swap(next_);
    }

    // Before opening any root seam, count the physical contacts of the eight active children.
    void write_root_graph(std::ostream& out, const std::vector<Bond>& seams,
                          const std::vector<int>& site_label, const std::array<int, 8>& children) {
        std::array<int, 8> terminals{};
        for (int j = 0; j < 8; ++j) {
            terminals[j] = current_[children[j]].front();
            if (terminals[j] < 0) throw std::runtime_error("empty rank-one child");
            out << ',' << mass_[terminals[j]];
        }
        std::array<std::array<int, 8>, 8> contact{};
        for (const auto& [left, right] : seams) {
            const int a = active_root(site_label[left]), b = active_root(site_label[right]);
            if (a < 0 || b < 0) continue;
            const auto x = std::find(terminals.begin(), terminals.end(), a) - terminals.begin();
            const auto y = std::find(terminals.begin(), terminals.end(), b) - terminals.begin();
            if (x == 8 || y == 8 || y <= x || !std::has_single_bit(static_cast<unsigned>(x ^ y)))
                throw std::runtime_error("root seam contact does not join adjacent child terminals");
            ++contact[x][y];
        }
        for (int x = 0; x < 8; ++x)
            for (int y = x + 1; y < 8; ++y)
                if (std::has_single_bit(static_cast<unsigned>(x ^ y))) out << ',' << contact[x][y];
        out << '\n';
    }

private:
    std::vector<int> parent_, mass_, representative_;
    std::vector<ClusterSlots> current_, next_;

    int root(int i) {
        while (parent_[i] != i) {
            parent_[i] = parent_[parent_[i]];
            i = parent_[i];
        }
        return i;
    }

    int active_root(int seed) {
        if (seed < 0 || seed % maximum_rank >= cap) return -1;
        const int id = root(seed);
        return mass_[id] ? id : -1;
    }
};

class RankPath {
public:
    explicit RankPath(int base) : base(base) {}
    const int base;
    std::array<RankStage, ranks.size()> stages{RankStage(1), RankStage(2), RankStage(4), RankStage(8)};
    std::vector<int> site_label;

    void start(Forest& native, int side) {
        const int boxes = side / base;
        site_label.assign(side * side * side, -1);
        std::vector<RankedComponent> seed(boxes * boxes * boxes * maximum_rank);
        int first = 0;
        for (int x = 0; x < side; x += base)
            for (int y = 0; y < side; y += base)
                for (int z = 0; z < side; z += base, first += maximum_rank) {
                    std::array<RankedComponent, maximum_rank> top{};
                    for_cube(side, x, y, z, [&](int i) {
                        const int root = native.root(i);
                        if (site_label[root] == -1) {
                            site_label[root] = -2;
                            insert_rank(top, {native.mass(root), i, root});
                        }
                    });
                    for (int j = 0; j < maximum_rank && top[j].mass; ++j) {
                        seed[first + j] = top[j];
                        site_label[top[j].root] = first + j;
                    }
                    for_cube(side, x, y, z, [&](int i) { site_label[i] = site_label[native.root(i)]; });
                }
        for (auto& stage : stages) stage.start(seed);
    }

private:
    template<class Visit>
    void for_cube(int side, int x, int y, int z, Visit visit) const {
        for (int dx = 0; dx < base; ++dx)
            for (int dy = 0; dy < base; ++dy)
                for (int dz = 0; dz < base; ++dz)
                    visit(((x + dx) * side + y + dy) * side + z + dz);
    }
};

class RankObserver {
public:
    RankObserver(int side, std::ostream& layer_output, std::ostream& graph_output)
        : side_(side), out_(layer_output), roots_(graph_output) {
        std::array bases{8, 16, side / 4, side / 2};
        std::sort(bases.begin(), bases.end());
        const auto end = std::unique(bases.begin(), bases.end());
        for (auto it = bases.begin(); it != end; ++it) paths_.emplace_back(*it);
        out_ << "sample,base,cap,width,offered,retained,largest,count,native_total,native_largest,native_second\n";
        roots_ << "sample,base";
        for (int x = 0; x < 8; ++x) roots_ << ",m" << x;
        for (int x = 0; x < 8; ++x)
            for (int y = x + 1; y < 8; ++y)
                if (std::has_single_bit(static_cast<unsigned>(x ^ y))) roots_ << ",n" << x << y;
        roots_ << '\n';
    }

    void begin_layer(int width) {
        width_ = width;
        for (auto& path : paths_)
            if (path.base < width_)
                for (auto& stage : path.stages) stage.begin_layer();
    }

    void begin_group(int group, const std::vector<Bond>& edges) {
        const int boxes = side_ / width_, finer = 2 * boxes;
        const int x = 2 * (group / (boxes * boxes));
        const int y = 2 * (group / boxes % boxes);
        const int z = 2 * (group % boxes);
        for (int i = 0; i < 8; ++i)
            children_[i] = ((x + (i >> 2)) * finer + y + ((i >> 1) & 1)) * finer + z + (i & 1);
        if (width_ == side_) {
            for (auto& path : paths_) {
                roots_ << sample_ << ',' << path.base;
                path.stages.front().write_root_graph(roots_, edges, path.site_label, children_);
            }
        }
    }

    void open_edge(int a, int b) {
        for (auto& path : paths_) {
            if (path.base >= width_) break;
            const int left = path.site_label[a], right = path.site_label[b];
            if (left < 0 || right < 0) continue;
            for (auto& stage : path.stages) stage.use_open_edge(left, right);
        }
    }

    void finish_group(int group) {
        for (auto& path : paths_)
            if (path.base < width_)
                for (auto& stage : path.stages) stage.finish_group(group, children_);
    }

    void finish_layer(Forest& native, int width) {
        std::int64_t native_second = 0;
        std::array<RankedComponent, maximum_rank> native_top{};
        if (width == side_) {
            for (int i = 0; i < side_ * side_ * side_; ++i) {
                if (!native.is_root(i)) continue;
                const int mass = native.mass(i);
                native_second += static_cast<std::int64_t>(mass) * mass;
                if (mass > native_top.back().mass) insert_rank(native_top, {mass, i, i});
            }
        }
        for (auto& path : paths_) {
            if (path.base > width) break;
            if (path.base == width) path.start(native, side_);
            else
                for (auto& stage : path.stages) stage.finish_layer();
            for (const auto& stage : path.stages) {
                int native_total = 0;
                for (int i = 0; i < stage.cap; ++i) native_total += native_top[i].mass;
                out_ << sample_ << ',' << path.base << ',' << stage.cap << ',' << width << ','
                     << stage.offered << ',' << stage.reading.total << ',' << stage.reading.largest << ','
                     << stage.reading.count << ',' << native_total << ',' << native_top.front().mass << ','
                     << native_second << '\n';
            }
        }
        if (width == side_) ++sample_;
    }

private:
    const int side_;
    std::ostream& out_;
    std::ostream& roots_;
    int width_ = 0, sample_ = 0;
    std::array<int, 8> children_{};
    std::vector<RankPath> paths_;
};

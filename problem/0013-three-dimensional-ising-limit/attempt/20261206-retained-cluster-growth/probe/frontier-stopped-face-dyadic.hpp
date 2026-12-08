#pragma once

struct FaceLevel {
    std::int64_t weight = 0;
    double entropy = 0., collision = 0., split = 0., outside_one = 0., outside_two = 0., diagonal = 0.;
    std::array<double, 4> occupancy{};
    double two_level_entropy = 0.;

    void add(std::array<int, 4> child, int c, int v, const std::vector<double> &logs) {
        const auto denominator = static_cast<std::int64_t>(c) * c;
        std::int64_t squares = 0;
        double child_entropy = 0.;
        for (int w : child) {
            squares += static_cast<std::int64_t>(w) * w;
            child_entropy += w * logs[w];
        }
        const auto opposite = 2 * (static_cast<std::int64_t>(child[0]) * child[3] +
                                   static_cast<std::int64_t>(child[1]) * child[2]);
        std::sort(child.begin(), child.end(), std::greater<int>());
        weight += static_cast<std::int64_t>(c) * v;
        entropy += v * (c * logs[c] - child_entropy);
        collision += v * static_cast<double>(squares) / c;
        split += v * static_cast<double>(denominator - squares) / c;
        outside_one += static_cast<std::int64_t>(v) * (c - child[0]);
        outside_two += static_cast<std::int64_t>(v) * (c - child[0] - child[1]);
        diagonal += v * static_cast<double>(opposite) / c;
    }

    void write(std::ostream &out) const {
        double occupancy_entropy = 0.;
        for (int i = 0; i < 4; ++i)
            occupancy_entropy += occupancy[i] * std::log2(i + 1);
        out << ',' << weight << ',' << entropy << ',' << collision << ',' << split
            << ',' << outside_one << ',' << outside_two << ',' << diagonal << ',' << occupancy_entropy;
        for (double v : occupancy)
            out << ',' << v;
        out << ',' << two_level_entropy;
    }
};

struct FaceBranch {
    // Occupied children form a contiguous range in the previous Morton level.
    std::uint32_t first, last;

    int count() const { return last - first; }
};

struct FaceThickLevel {
    // Prefer the larger face trace when two clusters have the same number of thick tiles.
    std::pair<int, int> maximum{}, fixed{};

    void add(int tiles, int source_mass, int face) {
        const auto candidate = std::pair{tiles, source_mass};
        maximum = std::max(maximum, candidate);
        if (face == 0)
            fixed = std::max(fixed, candidate);
    }

    void write(std::ostream &out) const {
        out << ',' << maximum.first << ',' << maximum.second << ',' << fixed.first << ',' << fixed.second;
    }
};

int face_thick_minimum(int r) {
    const std::int64_t side = r, bound = side * side * side * side * side;
    int c = r;
    while (std::int64_t(c) * c * c * c < bound)
        ++c;
    return c;
}

void face_occupancy_routes(const std::vector<std::vector<FaceBranch>> &branches,
                           const std::vector<double> &root_weight, std::vector<FaceLevel> &result) {
    std::array<double, 17> logs{};
    for (int n = 1; n <= 16; ++n)
        logs[n] = std::log2(n);
    const int top = static_cast<int>(branches.size()) - 1;
    std::vector<double> reach = root_weight, next;
    for (int level = top; level >= 0; --level) {
        if (level > 0)
            next.resize(branches[level - 1].size());
        for (std::size_t i = 0; i < reach.size(); ++i) {
            const auto &node = branches[level][i];
            result[level].occupancy[node.count() - 1] += reach[i];
            if (level > 0)
                std::fill(next.begin() + node.first, next.begin() + node.last, reach[i] / node.count());
        }
        reach.swap(next);
    }

    reach = root_weight;
    for (int level = top; level >= 0; level -= 2) {
        if (level >= 2)
            next.resize(branches[level - 2].size());
        for (std::size_t i = 0; i < reach.size(); ++i) {
            const auto &node = branches[level][i];
            if (level == 0) {
                result[level].two_level_entropy += reach[i] * logs[node.count()];
                continue;
            }
            const auto &children = branches[level - 1];
            int grandchildren = 0;
            double log_weight_sum = 0.;
            for (auto child = node.first; child < node.last; ++child) {
                const int count = children[child].count();
                grandchildren += count;
                log_weight_sum += count * logs[count];
            }
            const double second = log_weight_sum / grandchildren;
            // Uniform grandchildren induce child probabilities proportional to their degree.
            result[level].two_level_entropy += reach[i] * (logs[grandchildren] - second);
            result[level - 1].two_level_entropy += reach[i] * second;
            if (level >= 2)
                std::fill(next.begin() + children[node.first].first, next.begin() + children[node.last - 1].last,
                          reach[i] / grandchildren);
        }
        reach.swap(next);
    }
}

std::vector<FaceLevel> face_dyadic_read(Forest &native, const std::vector<int> &seam_root,
                                       const std::vector<int> &dense, const std::vector<int> &bare_mass, int L,
                                       std::vector<FaceThickLevel> *thick = nullptr) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    auto component = [&](int site) {
        const int g = dense[native.root(site)];
        if (g < 0)
            throw std::logic_error("a face cluster lost its seam representative");
        return g;
    };
    std::vector<std::array<int, 6>> target(n);
    for (int v = 0; v < n; ++v) {
        const int i = seam_root[v], g = component(i);
        const std::array tile{i / area / s, i / L % L / s, i % L / s};
        for (int axis = 0; axis < 3; ++axis)
            if (tile[axis] == 0 || tile[axis] == 3) {
                const int face = 2 * axis + static_cast<int>(tile[axis] == 0);
                target[g][face] += bare_mass[v];
            }
    }

    int levels = 0;
    for (int length = L; length > 1; length /= 2)
        ++levels;
    if (L != (1 << levels))
        throw std::invalid_argument("dyadic face requires a power-of-two host side");
    std::vector<std::uint32_t> morton(L);
    for (int i = 0; i < L; ++i)
        for (int bit = 0; bit < levels; ++bit)
            morton[i] |= std::uint32_t((i >> bit) & 1) << (2 * bit);
    std::vector<double> logs;
    std::vector<int> minimum(levels + 1), source_mass;
    if (thick) {
        thick->assign(levels + 1, {});
        source_mass.resize(n);
        for (int k = 0; k <= levels; ++k)
            minimum[k] = face_thick_minimum(1 << k);
    } else {
        logs.resize(area + 1);
        for (int c = 1; c <= area; ++c)
            logs[c] = std::log2(c);
    }
    std::vector<FaceLevel> result(thick ? 0 : levels);
    struct Cell {
        std::uint64_t key;
        int count;
    };
    std::vector<Cell> cells;
    cells.reserve(area);
    std::vector<std::vector<FaceBranch>> branches(levels);
    std::vector<double> root_weight;
    const std::array strides{area, L, 1};
    constexpr std::uint64_t low_mask = 0xffffffffULL;

    for (int axis = 0; axis < 3; ++axis)
        for (int direction = 0; direction < 2; ++direction) {
            const int face = 2 * axis + direction, plane = 2 * s - 1 + direction;
            cells.clear();
            root_weight.clear();
            std::fill(source_mass.begin(), source_mass.end(), 0);
            for (int i = 0; i < L; ++i)
                for (int j = 0; j < L; ++j) {
                    const int site = plane * strides[axis] + i * strides[(axis + 1) % 3] +
                                     j * strides[(axis + 2) % 3];
                    const int g = component(site);
                    if (target[g][face]) {
                        const auto key = (std::uint64_t(g) << 32) | morton[i] | (morton[j] << 1);
                        cells.push_back({key, 1});
                        if (thick)
                            ++source_mass[g];
                    }
                }
            if (thick)
                for (int c : source_mass)
                    thick->front().add(c, c, face);
            std::sort(cells.begin(), cells.end(), [](const Cell &a, const Cell &b) { return a.key < b.key; });
            for (int level = 0; level < levels; ++level) {
                auto parent_key = [](std::uint64_t key) { return (key & ~low_mask) | ((key & low_mask) >> 2); };
                auto &nodes = branches[level];
                nodes.clear();
                std::size_t out = 0;
                int thick_group = -1, tiles = 0;
                for (std::size_t first = 0; first < cells.size();) {
                    const auto key = parent_key(cells[first].key);
                    std::array<int, 4> child{};
                    int count = 0;
                    std::size_t end = first;
                    do {
                        const auto &cell = cells[end++];
                        if (!thick)
                            child[cell.key & 3] += cell.count;
                        count += cell.count;
                    } while (end < cells.size() && parent_key(cells[end].key) == key);
                    const int g = static_cast<int>(key >> 32);
                    if (thick) {
                        if (count >= minimum[level + 1]) {
                            // Morton prefixes retain the cluster id as their primary sort key.
                            if (g != thick_group) {
                                thick_group = g;
                                tiles = 0;
                            }
                            (*thick)[level + 1].add(++tiles, source_mass[g], face);
                        }
                    } else {
                        const int far = target[g][face];
                        result[level].add(child, count, far, logs);
                        nodes.push_back({static_cast<std::uint32_t>(first), static_cast<std::uint32_t>(end)});
                        if (level + 1 == levels)
                            root_weight.push_back(static_cast<double>(count) * far);
                    }
                    cells[out++] = {key, count};
                    first = end;
                }
                cells.resize(out);
            }
            if (!thick)
                face_occupancy_routes(branches, root_weight, result);
        }
    for (const auto &row : result)
        if (row.weight != result.front().weight ||
            std::abs(row.collision + row.split - row.weight) > 1e-10*std::max<std::int64_t>(1, row.weight))
            throw std::logic_error("dyadic aggregation did not conserve face pair mass");
    return result;
}

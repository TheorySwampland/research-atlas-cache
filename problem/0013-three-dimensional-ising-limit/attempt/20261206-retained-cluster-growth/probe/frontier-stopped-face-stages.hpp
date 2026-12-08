#pragma once

struct StageFaceTrace {
    int sites = 0, thick = 0, slice = 0;

    void add(int face_sites, int face_thick, int slice_sites) {
        sites = std::max(sites, face_sites);
        thick = std::max(thick, face_thick);
        slice = std::max(slice, slice_sites);
    }

    bool covers(const StageFaceTrace &other) const {
        return sites >= other.sites && thick >= other.thick && slice >= other.slice;
    }

    void write(std::ostream &out) const { out << ',' << sites << ',' << thick << ',' << slice; }
};

struct StageFaceGeometry {
    int L, s, area;
    std::vector<int> face_vertex;
    std::vector<std::vector<int>> vertex_sites;

    StageFaceGeometry(int L, int vertices, const std::vector<int> &leaf_root, const std::vector<int> &dense)
        : L(L), s(L / 4), area(L * L), face_vertex(6 * area), vertex_sites(vertices) {
        const std::array strides{area, L, 1};
        for (int axis = 0; axis < 3; ++axis)
            for (int direction = 0; direction < 2; ++direction)
                for (int i = 0; i < L; ++i)
                    for (int j = 0; j < L; ++j) {
                        const int face = 2 * axis + direction, plane = 2 * s - 1 + direction;
                        const int site = plane * strides[axis] + i * strides[(axis + 1) % 3] +
                                         j * strides[(axis + 2) % 3];
                        const int id = face * area + i * L + j, v = dense[leaf_root[site]];
                        if (v < 0)
                            throw std::logic_error("central-face site absent from the frozen seam graph");
                        face_vertex[id] = v;
                        vertex_sites[v].push_back(id);
                    }
    }
};

std::array<StageFaceTrace, 4> stage_face_balls(const StageFaceGeometry &g, const std::vector<Bundle> &edges,
                                               const std::vector<std::vector<int>> &adjacency,
                                               const std::array<int, 64> &source,
                                               const std::vector<int> &known, int r, int minimum, bool open_only) {
    const int b = g.L / r;
    std::vector<int> tiles(6 * b * b), seen(adjacency.size(), -1), queue;
    std::array<StageFaceTrace, 4> answer{};
    for (int q = 0; q < 64; ++q) {
        std::array<int, 6> sites{}, thick{};
        std::array<std::array<int, 16>, 6> slice{};
        std::fill(tiles.begin(), tiles.end(), 0);
        queue.assign(1, source[q]);
        seen[source[q]] = q;
        std::size_t counted = 0;
        for (int depth = 0; depth <= 3; ++depth) {
            const std::size_t end = queue.size(), first = counted;
            for (; counted < end; ++counted) {
                const int v = queue[counted];
                if (open_only && known[v] != known[source[q]])
                    throw std::logic_error("actual ball left its known query component");
                for (int id : g.vertex_sites[v]) {
                    const int face = id / g.area, position = id % g.area;
                    const int i = position / g.L, j = position % g.L;
                    ++sites[face];
                    ++slice[face][4 * (i / g.s) + j / g.s];
                    const int tile = (face * b + i / r) * b + j / r;
                    if (++tiles[tile] == minimum)
                        ++thick[face];
                }
            }
            for (int face = 0; face < 6; ++face)
                answer[depth].add(sites[face], thick[face], *std::max_element(slice[face].begin(), slice[face].end()));
            if (depth == 3)
                break;
            for (std::size_t i = first; i < end; ++i)
                for (int id : adjacency[queue[i]]) {
                    const auto &e = edges[id];
                    const int v = e.other(queue[i]);
                    if ((!open_only || e.open) && seen[v] != q) {
                        queue.push_back(v);
                        seen[v] = q;
                    }
                }
        }
    }
    return answer;
}

std::pair<StageFaceTrace, StageFaceTrace> stage_face_partition(
    const StageFaceGeometry &g, const std::vector<int> &group, const std::vector<std::array<bool, 6>> &far,
    int r, int minimum) {
    const int b = g.L / r, face_tiles = b * b, slice_tiles = g.s / r;
    std::vector<std::uint64_t> keys(g.area);
    StageFaceTrace all, remote;
    for (int face = 0; face < 6; ++face) {
        for (int i = 0; i < g.L; ++i)
            for (int j = 0; j < g.L; ++j) {
                const int v = g.face_vertex[face * g.area + i * g.L + j];
                keys[i * g.L + j] = std::uint64_t(group[v]) * face_tiles + (i / r) * b + j / r;
            }
        std::sort(keys.begin(), keys.end());
        for (auto it = keys.begin(); it != keys.end();) {
            const int component = static_cast<int>(*it / face_tiles);
            int sites = 0, thick = 0;
            std::array<int, 16> slice{};
            do {
                const auto key = *it;
                const auto begin = it;
                do {
                    ++it;
                } while (it != keys.end() && *it == key);
                const int count = static_cast<int>(it - begin), tile = key % face_tiles;
                sites += count;
                thick += count >= minimum;
                slice[4 * (tile / b / slice_tiles) + (tile % b / slice_tiles)] += count;
            } while (it != keys.end() && *it / face_tiles == std::uint64_t(component));
            const int slice_max = *std::max_element(slice.begin(), slice.end());
            all.add(sites, thick, slice_max);
            if (!far.empty() && far[component][face])
                remote.add(sites, thick, slice_max);
        }
    }
    return {all, remote};
}

void write_face_stages(std::ostream &out, Forest &known, Forest &native, const std::vector<Bundle> &edges,
                       const std::vector<std::vector<int>> &adjacency, const std::vector<int> &seam_root,
                       const std::vector<int> &leaf_root, const std::vector<int> &dense,
                       const std::array<int, 64> &source, int L) {
    const int n = static_cast<int>(seam_root.size()), s = L / 4, area = L * L;
    const StageFaceGeometry g(L, n, leaf_root, dense);
    std::vector<int> leaf(n), h(n), c(n);
    std::vector<std::array<bool, 6>> far_h(n), far_c(n);
    for (int v = 0; v < n; ++v) {
        const int site = seam_root[v];
        leaf[v] = v;
        h[v] = known.root(v);
        c[v] = dense[native.root(site)];
        if (c[v] < 0)
            throw std::logic_error("native face component has no frozen representative");
        const std::array tile{site / area / s, site / L % L / s, site % L / s};
        for (int axis = 0; axis < 3; ++axis)
            if (tile[axis] == 0 || tile[axis] == 3) {
                const int face = 2 * axis + static_cast<int>(tile[axis] == 0);
                far_h[h[v]][face] = true;
                far_c[c[v]][face] = true;
            }
    }
    for (int r : {8, 16}) {
        if ((L == 64 && r != 8) || (L == 256 && r != 16))
            continue;
        if (s % r != 0)
            throw std::invalid_argument("thick tile must divide the width of a frozen leaf");
        const int minimum = face_thick_minimum(r);
        const auto potential = stage_face_balls(g, edges, adjacency, source, h, r, minimum, false);
        const auto open = stage_face_balls(g, edges, adjacency, source, h, r, minimum, true);
        const auto [initial, unused] = stage_face_partition(g, leaf, {}, r, minimum);
        const auto [stopped, stopped_far] = stage_face_partition(g, h, far_h, r, minimum);
        const auto [complete, complete_far] = stage_face_partition(g, c, far_c, r, minimum);
        if (!initial.covers(open.front()) || !stopped.covers(initial) || !stopped.covers(open.back()) ||
            !complete.covers(stopped) || !complete_far.covers(stopped_far) ||
            !stopped.covers(stopped_far) || !complete.covers(complete_far) || !open.front().covers(potential.front()))
            throw std::logic_error("face stage maxima violate refinement");
        for (int d = 0; d <= 3; ++d)
            if (!potential[d].covers(open[d]) ||
                (d > 0 && (!potential[d].covers(potential[d - 1]) || !open[d].covers(open[d - 1]))))
                throw std::logic_error("face ball maxima violate nesting");
        for (const auto &level : potential)
            level.write(out);
        for (const auto &level : open)
            level.write(out);
        for (const auto &level : {initial, stopped, complete, stopped_far, complete_far})
            level.write(out);
    }
}

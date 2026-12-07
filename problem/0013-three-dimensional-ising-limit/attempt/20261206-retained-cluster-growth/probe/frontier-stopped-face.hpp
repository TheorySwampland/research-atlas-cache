#pragma once

struct FaceRead {
    std::int64_t known = 0, native = 0;
    double tree = 0.;

    void write(std::ostream &out) const { out << ',' << known << ',' << tree << ',' << native; }
};

FaceRead face_window_read(Forest &known, Forest &native, const std::vector<ReportEdge> &remaining,
                         const std::vector<int> &seam_root, const std::vector<int> &leaf_root,
                         const std::vector<int> &dense, const std::vector<int> &bare_mass, int L,
                         bool maximum) {
    constexpr int directions = 6;
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    using Counts = std::array<int, directions>;
    using Totals = std::array<double, directions>;
    std::vector<int> group(n), realized(n);
    for (int v = 0; v < n; ++v) {
        group[v] = known.root(v);
        realized[v] = dense[native.root(seam_root[v])];
        if (realized[v] < 0)
            throw std::logic_error("a seam cluster lost its frozen native representative");
    }

    std::vector<Counts> source(n), native_source(n), target(n), native_target(n);
    const std::array strides{area, L, 1};
    for (int axis = 0; axis < 3; ++axis)
        for (int direction = 0; direction < 2; ++direction) {
            const int face = 2 * axis + direction, plane = 2 * s - 1 + direction;
            for (int i = 0; i < L; ++i)
                for (int j = 0; j < L; ++j) {
                    const int site = plane * strides[axis] + i * strides[(axis + 1) % 3] +
                                     j * strides[(axis + 2) % 3];
                    const int v = dense[leaf_root[site]];
                    if (v < 0)
                        throw std::logic_error("a central-face site was absent from the frozen seam graph");
                    ++source[group[v]][face];
                    ++native_source[realized[v]][face];
                }
        }

    for (int v = 0; v < n; ++v) {
        const int i = seam_root[v];
        const std::array tile{i / area / s, i / L % L / s, i % L / s};
        for (int axis = 0; axis < 3; ++axis) {
            if (tile[axis] == 0 || tile[axis] == 3) {
                const int face = 2 * axis + static_cast<int>(tile[axis] == 0);
                target[group[v]][face] += bare_mass[v];
                native_target[realized[v]][face] += bare_mass[v];
            }
        }
    }
    for (int face = 0; face < directions; ++face) {
        int h_sources = 0, final_sources = 0, h_targets = 0, final_targets = 0;
        for (int v = 0; v < n; ++v) {
            h_sources += source[v][face];
            final_sources += native_source[v][face];
            h_targets += target[v][face];
            final_targets += native_target[v][face];
        }
        if (h_sources != area || final_sources != area || h_targets != final_targets || h_targets > area * s)
            throw std::logic_error("face source or target volume changed under contraction");
    }

    std::vector<ReportEdge> all;
    all.reserve(remaining.size());
    for (const auto &e : remaining)
        add_report_edge(all, group[e.a], group[e.b], e.count);
    combine_report_edges(all);
    const auto forest = kruskal_report_forest(all, n);
    const auto h = orient_report_forest(forest);
    const auto &parent = h.parent, &order = h.order, &count = h.count;

    FaceRead answer;
    std::vector<Totals> down(n), outside(n);
    std::vector<double> transfer(n);
    for (int v = 0; v < n; ++v)
        for (int face = 0; face < directions; ++face) {
            if (maximum) {
                answer.known = std::max<std::int64_t>(answer.known, source[v][face]);
                answer.native = std::max<std::int64_t>(answer.native, native_source[v][face]);
                down[v][face] = source[v][face];
            } else {
                answer.known += static_cast<std::int64_t>(source[v][face]) * target[v][face];
                answer.native += static_cast<std::int64_t>(native_source[v][face]) * native_target[v][face];
                down[v][face] = target[v][face];
            }
        }
    for (auto it = order.rbegin(); it != order.rend(); ++it) {
        const int v = *it, p = parent[v];
        if (p >= 0) {
            transfer[v] = std::tanh(beta * count[v]);
            for (int face = 0; face < directions; ++face)
                down[p][face] += transfer[v] * down[v][face];
        }
    }
    for (int v : order) {
        Totals total{};
        for (int face = 0; face < directions; ++face) {
            total[face] = down[v][face] + outside[v][face];
            if (maximum)
                answer.tree = std::max(answer.tree, total[face]);
            else
                answer.tree += source[v][face] * total[face];
        }
        for (const auto &[w, k] : forest[v]) {
            if (parent[w] != v)
                continue;
            for (int face = 0; face < directions; ++face)
                outside[w][face] = transfer[w] * std::max(0., total[face] - transfer[w] * down[w][face]);
        }
    }
    if (answer.known > answer.native ||
        answer.known > answer.tree + 1e-10 * std::max<std::int64_t>(1, answer.known))
        throw std::logic_error("face response fell below already known connectivity");
    return answer;
}

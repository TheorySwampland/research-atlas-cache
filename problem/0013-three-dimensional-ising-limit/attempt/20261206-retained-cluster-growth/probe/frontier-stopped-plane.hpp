#pragma once

struct ReachedArms {
    static constexpr int cap = 16;
    std::array<int, cap> group{};
    int count = 0;

    void add(int id) {
        if (count < cap && std::find(group.begin(), group.begin() + count, id) == group.begin() + count)
            group[count++] = id;
    }
};

void write_plane(std::ostream &out, Forest &native, Forest &known, Forest &passive, int root,
                 const std::vector<Bundle> &edges, const std::vector<int> &seam_root,
                 const std::vector<int> &bare_mass, const std::vector<int> &outlet,
                 const std::vector<int> &final_count, const std::vector<bool> &final_open,
                 int choice, int L) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    const std::array origin{choice / 16, choice / 4 % 4, choice % 4};
    const int plane = std::array{1, 2, 2, 3}[origin[0]];
    auto index = [=](int site) { return std::array{site / area / s, site / L % L / s, site % L / s}; };
    std::vector<std::array<int, 3>> coords;
    coords.reserve(n);
    for (int site : seam_root)
        coords.push_back(index(site));

    Forest cut = known;
    std::vector<std::pair<int, int>> crossing;
    for (const auto &e : edges) {
        if (e.queried || !e.open)
            continue;
        const int u = known.root(e.a), v = known.root(e.b);
        if (u == root || v == root || u == v)
            continue;
        const int x = coords[e.a][0], y = coords[e.b][0];
        // A frozen pair of leaf clusters lies on a single leaf interface.
        if (std::min(x, y) == plane - 1 && std::max(x, y) == plane)
            crossing.emplace_back(u, v);
        else
            cut.join(u, v);
    }

    std::vector<std::vector<int>> graph(n);
    Forest reconstructed = cut;
    for (const auto &[u, v] : crossing) {
        const int a = cut.root(u), b = cut.root(v);
        if (a != b) {
            graph[a].push_back(b);
            graph[b].push_back(a);
            reconstructed.join(a, b);
        }
    }
    std::vector<int> query_near(n), cut_near(n), component(n), arm_count(n), outlet_groups(n), cut_arm_sum(n);
    std::vector<int> rebuilt_label(n, -1), original_label(n, -1);
    const int physical_root = native.root(seam_root[root]);
    const int cut_root = cut.root(root);
    int realized_near = 0, known_near_mass = 0, near_partition = 0, near_realized_by_star = 0;
    for (int v = 0; v < n; ++v) {
        const int a = cut.root(v), c = passive.root(v), b = reconstructed.root(v);
        if ((rebuilt_label[c] >= 0 && rebuilt_label[c] != b) ||
            (original_label[b] >= 0 && original_label[b] != c))
            throw std::logic_error("plane cut reconstructed a different passive partition");
        rebuilt_label[c] = b;
        original_label[b] = c;
        component[a] = c;

        if (std::abs(coords[v][0] - origin[0]) + std::abs(coords[v][1] - origin[1]) +
                std::abs(coords[v][2] - origin[2]) > 3)
            continue;
        const int mass = bare_mass[v], query = known.root(v);
        query_near[query] += mass;
        if (a == cut_root) {
            known_near_mass += mass;
        } else {
            cut_near[a] += mass;
            near_partition += mass;
            if (native.root(seam_root[v]) == physical_root)
                realized_near += mass;
            if (final_open[c])
                near_realized_by_star += mass;
        }
    }
    if (realized_near != near_realized_by_star)
        throw std::logic_error("near root mass differs from the realized star");

    const double aux = std::atanh(.2);
    std::vector<double> component_direct(n), log_offsets(n), weight(n, 1.);
    for (int v = 0; v < n; ++v) {
        if (!outlet[v])
            continue;
        const int a = cut.root(v), c = passive.root(v), m = outlet[v];
        arm_count[a] += m;
        cut_arm_sum[c] += m;
        ++outlet_groups[c];
        component_direct[c] += query_near[v] * std::tanh(aux * m);
        log_offsets[c] += log_cosh_offset(beta * m);
    }

    double direct = 0, refund = 0;
    for (int c = 0; c < n; ++c) {
        if (cut_arm_sum[c] != final_count[c])
            throw std::logic_error("plane cut changed the root-arm inventory");
        if (outlet_groups[c] > 1) {
            const double log_price = log_offsets[c] - log_cosh_offset(beta * final_count[c]);
            if (log_price > 1e-8)
                throw std::logic_error("plane component feedback exceeds one");
            weight[c] = std::exp(std::min(0., log_price));
        }
        direct += component_direct[c];
        refund += (1 - weight[c]) * component_direct[c];
    }

    std::vector<int> groups;
    groups.reserve(n);
    std::vector<ReachedArms> reach(n), next(n);
    std::array<double, 4> native_mass{}, certified_mass{refund, refund, refund, refund};
    std::array<int, 3> saturated_near{};
    int nonempty_groups = 0, essential_crossings = 0;
    for (int a = 0; a < n; ++a) {
        if (!cut.is_root(a) || a == cut_root)
            continue;
        const int c = component[a];
        groups.push_back(a);
        if (arm_count[a]) {
            reach[a].add(a);
            ++nonempty_groups;
        }
        const double full = cut_near[a] * std::tanh(aux * final_count[c]);
        native_mass[3] += full;
        certified_mass[3] += weight[c] * full;
        essential_crossings += static_cast<int>(graph[a].size());
    }
    for (int r = 0; r < 3; ++r) {
        for (int a : groups) {
            if (!cut_near[a])
                continue;
            int count = 0;
            for (int j = 0; j < reach[a].count; ++j)
                count += arm_count[reach[a].group[j]];
            const double light = cut_near[a] * std::tanh(aux * count);
            native_mass[r] += light;
            certified_mass[r] += weight[component[a]] * light;
            if (reach[a].count == ReachedArms::cap)
                saturated_near[r] += cut_near[a];
        }
        if (r == 2)
            break;
        for (int a : groups) {
            auto &result = next[a] = reach[a];
            for (int b : graph[a]) {
                if (result.count == ReachedArms::cap)
                    break;
                for (int j = 0; j < reach[b].count; ++j)
                    result.add(reach[b].group[j]);
            }
        }
        reach.swap(next);
    }
    constexpr double tolerance = 1e-6;
    for (int r = 0; r < 4; ++r) {
        if (certified_mass[r] < direct - tolerance || certified_mass[r] > native_mass[r] + tolerance ||
            (r && (native_mass[r] < native_mass[r-1] - tolerance ||
                   certified_mass[r] < certified_mass[r-1] - tolerance)))
            throw std::logic_error("inconsistent plane response brackets");
    }

    out << ',' << plane << ',' << near_partition << ',' << known_near_mass << ',' << realized_near << ','
        << essential_crossings / 2 << ',' << nonempty_groups << ',' << direct;
    for (double value : native_mass)
        out << ',' << value;
    for (double value : certified_mass)
        out << ',' << value;
    for (int value : saturated_near)
        out << ',' << value;
}

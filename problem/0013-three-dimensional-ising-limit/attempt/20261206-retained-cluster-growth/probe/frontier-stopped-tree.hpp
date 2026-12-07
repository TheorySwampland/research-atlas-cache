#pragma once

struct ReportEdge {
    int a, b, count;
};

struct TreeMass {
    int edges = 0, tree_edges = 0;
    double direct = 0, one = 0, tree = 0, best = 0;

    void write(std::ostream &out) const {
        out << ',' << edges << ',' << tree_edges << ',' << direct << ',' << one << ',' << tree << ',' << best;
    }
};

double tree_message(double J, double h) {
    // Half the log-cosh difference after the large linear terms cancel.
    const double correction = std::log1p(std::exp(-2 * (J + h))) -
                              std::log1p(std::exp(-2 * std::abs(J - h)));
    return std::max(0., std::min(J, h) + .5 * correction);
}

void add_report_edge(std::vector<ReportEdge> &edges, int a, int b, int count) {
    if (a != b)
        edges.push_back({std::min(a, b), std::max(a, b), count});
}

void combine_report_edges(std::vector<ReportEdge> &edges) {
    std::sort(edges.begin(), edges.end(), [](const auto &a, const auto &b) {
        return std::pair{a.a, a.b} < std::pair{b.a, b.b};
    });
    std::size_t next = 0;
    for (const auto &edge : edges) {
        if (next && edges[next - 1].a == edge.a && edges[next - 1].b == edge.b)
            edges[next - 1].count += edge.count;
        else
            edges[next++] = edge;
    }
    edges.resize(next);
}

using ReportForest = std::vector<std::vector<std::pair<int, int>>>;

ReportForest kruskal_report_forest(std::vector<ReportEdge> &edges, int n) {
    std::sort(edges.begin(), edges.end(), [](const auto &a, const auto &b) {
        return std::tuple{-a.count, a.a, a.b} < std::tuple{-b.count, b.a, b.b};
    });
    Forest forest(n);
    forest.reset();
    ReportForest tree(n);
    for (const auto &e : edges) {
        if (forest.root(e.a) == forest.root(e.b))
            continue;
        forest.join(e.a, e.b);
        tree[e.a].emplace_back(e.b, e.count);
        tree[e.b].emplace_back(e.a, e.count);
    }

    return tree;
}

struct ReportHierarchy {
    std::vector<int> parent, order, count;
};

ReportHierarchy orient_report_forest(const ReportForest &tree) {
    const int n = static_cast<int>(tree.size());
    std::vector<int> parent(n, -2), order, count(n);
    order.reserve(n);
    for (int r = 0; r < n; ++r) {
        if (parent[r] != -2)
            continue;
        std::size_t first = order.size();
        parent[r] = -1;
        order.push_back(r);
        for (; first < order.size(); ++first) {
            const int u = order[first];
            for (const auto &[v, k] : tree[u]) {
                if (v == parent[u])
                    continue;
                if (parent[v] != -2)
                    throw std::logic_error("Kruskal forest contains a cycle");
                parent[v] = u;
                count[v] = k;
                order.push_back(v);
            }
        }
    }

    return {std::move(parent), std::move(order), std::move(count)};
}

TreeMass price_tree(std::vector<ReportEdge> edges, const std::vector<int> &mass, const std::vector<int> &arms) {
    const int n = static_cast<int>(mass.size());
    const double auxiliary = std::atanh(.2);
    combine_report_edges(edges);
    std::vector<double> fields(n);
    for (int i = 0; i < n; ++i)
        fields[i] = auxiliary * arms[i];
    std::vector<double> one = fields;
    for (const auto &e : edges) {
        const double J = beta * e.count;
        one[e.a] += tree_message(J, fields[e.b]);
        one[e.b] += tree_message(J, fields[e.a]);
    }

    TreeMass answer;
    answer.edges = static_cast<int>(edges.size());
    const auto tree = kruskal_report_forest(edges, n);
    const auto form = orient_report_forest(tree);
    const auto &parent = form.parent, &order = form.order, &count = form.count;
    answer.tree_edges = n - static_cast<int>(std::count(parent.begin(), parent.end(), -1));

    std::vector<double> down = fields, toward_parent(n), from_parent(n);
    for (auto it = order.rbegin(); it != order.rend(); ++it) {
        const int v = *it, u = parent[v];
        if (u >= 0) {
            toward_parent[v] = tree_message(beta * count[v], down[v]);
            down[u] += toward_parent[v];
        }
    }

    for (int u : order) {
        const double total = down[u] + from_parent[u];
        if (mass[u]) {
            const double single = std::tanh(fields[u]), local = std::tanh(one[u]), forest_value = std::tanh(total);
            answer.direct += mass[u] * single;
            answer.one += mass[u] * local;
            answer.tree += mass[u] * forest_value;
            answer.best += mass[u] * std::max(local, forest_value);
        }
        for (const auto &[v, k] : tree[u])
            if (parent[v] == u)
                from_parent[v] = tree_message(beta * k, std::max(0., total - toward_parent[v]));
    }
    return answer;
}

struct CopyMass {
    int group, column, near = 0, bare = 0;
};

std::array<TreeMass, 3> tree_prices(Forest &known, int root, const std::vector<ReportEdge> &remaining,
                                    const std::vector<int> &seam_root, const std::vector<int> &bare_mass,
                                    int choice, int L) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    const int x = choice / 16, y = choice / 4 % 4, z = choice % 4;
    std::vector<int> group(n), column(n), near(n), mass(n), arms(n);
    std::vector<std::tuple<int, int, int>> members;
    members.reserve(n);
    for (int v = 0; v < n; ++v) {
        group[v] = known.root(v);
        if (group[v] == root)
            continue;
        const int site = seam_root[v];
        const int i = site / area / s, j = site / L % L / s, k = site % L / s;
        column[v] = 4 * i + j;
        if (std::abs(i - x) + std::abs(j - y) + std::abs(k - z) <= 3)
            near[v] = bare_mass[v];
        mass[group[v]] += near[v];
        members.emplace_back(group[v], column[v], v);
    }

    std::vector<ReportEdge> full, axial, split;
    full.reserve(remaining.size());
    for (const auto &e : remaining) {
        const int u = group[e.a], v = group[e.b];
        if (u == root || v == root) {
            if (u != v)
                arms[u == root ? v : u] += e.count;
            continue;
        }
        add_report_edge(full, u, v, e.count);
        if (column[e.a] == column[e.b])
            add_report_edge(axial, u, v, e.count);
    }

    std::sort(members.begin(), members.end());
    std::vector<CopyMass> copies;
    std::vector<int> copy_id(n, -1);
    for (const auto &[u, col, v] : members) {
        if (copies.empty() || copies.back().group != u || copies.back().column != col)
            copies.push_back({u, col});
        copy_id[v] = static_cast<int>(copies.size() - 1);
        copies.back().near += near[v];
        copies.back().bare += bare_mass[v];
    }
    std::vector<int> split_mass(copies.size()), split_arms(copies.size());
    for (std::size_t first = 0; first < copies.size();) {
        const int g = copies[first].group;
        auto next = first + 1, selected = first;
        while (next < copies.size() && copies[next].group == g) {
            const auto &a = copies[next], &b = copies[selected];
            if (a.near > b.near || (a.near == 0 && b.near == 0 && a.bare > b.bare))
                selected = next;
            ++next;
        }
        // Ascending columns break ties. There is one field and one mass entry per original group.
        split_mass[selected] = mass[g];
        split_arms[selected] = arms[g];
        first = next;
    }
    split.reserve(axial.size());
    for (const auto &e : remaining)
        if (copy_id[e.a] >= 0 && copy_id[e.b] >= 0 && column[e.a] == column[e.b])
            add_report_edge(split, copy_id[e.a], copy_id[e.b], e.count);

    std::array answer{
        price_tree(std::move(full), mass, arms),
        price_tree(std::move(axial), mass, arms),
        price_tree(std::move(split), split_mass, split_arms),
    };
    for (const auto &a : answer)
        if (std::abs(a.direct - answer[0].direct) > 1e-6)
            throw std::logic_error("column splitting changed the direct star");
    return answer;
}

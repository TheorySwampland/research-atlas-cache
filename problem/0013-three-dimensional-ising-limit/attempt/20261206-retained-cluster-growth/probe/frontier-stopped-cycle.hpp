#pragma once

struct TreeDistance {
    int ancestor;
    double cost;
};

struct ReportTreePaths {
    std::vector<int> depth;
    std::vector<std::vector<int>> up;
    std::vector<std::vector<double>> length;

    explicit ReportTreePaths(const ReportHierarchy &h) {
        const int n = static_cast<int>(h.parent.size());
        depth.resize(n);
        std::vector<int> parent(n);
        std::vector<double> distance(n);
        int deepest = 0;
        for (int v : h.order) {
            const int p = h.parent[v];
            parent[v] = p < 0 ? v : p;
            if (p >= 0) {
                depth[v] = depth[p] + 1;
                deepest = std::max(deepest, depth[v]);
                distance[v] = log_bundle_distance(beta * h.count[v]);
            }
        }
        up.push_back(std::move(parent));
        length.push_back(std::move(distance));
        for (int span = 2; span <= deepest; span *= 2) {
            const auto &prev = up.back();
            const auto &cost = length.back();
            std::vector<int> next(n);
            std::vector<double> next_cost(n);
            for (int v = 0; v < n; ++v) {
                next[v] = prev[prev[v]];
                next_cost[v] = cost[v] + cost[prev[v]];
            }
            up.push_back(std::move(next));
            length.push_back(std::move(next_cost));
        }
    }

    TreeDistance path(int a, int b) const {
        double distance = 0.;
        if (depth[a] < depth[b])
            std::swap(a, b);
        int difference = depth[a] - depth[b];
        for (std::size_t k = 0; difference; ++k, difference >>= 1)
            if (difference & 1) {
                distance += length[k][a];
                a = up[k][a];
            }
        if (a == b)
            return {a, distance};
        for (int k = static_cast<int>(up.size()) - 1; k >= 0; --k)
            if (up[k][a] != up[k][b]) {
                distance += length[k][a] + length[k][b];
                a = up[k][a];
                b = up[k][b];
            }
        if (up[0][a] != up[0][b])
            throw std::logic_error("potential edge connects two different forest components");
        return {up[0][a], distance + length[0][a] + length[0][b]};
    }
};

struct CyclePrices {
    std::vector<double> improved;
    int covered = 0;
};

CyclePrices price_fundamental_cycles(const std::vector<ReportEdge> &edges, int n) {
    auto sorted = edges;
    const auto forest = kruskal_report_forest(sorted, n);
    const auto hierarchy = orient_report_forest(forest);
    const auto &parent = hierarchy.parent;
    const ReportTreePaths paths(hierarchy);
    const double infinity = std::numeric_limits<double>::infinity();
    struct Cycle {
        double negative_log;
        int edge, ancestor;
    };
    std::vector<Cycle> cycles;
    std::vector<double> bypass_edge(edges.size(), infinity), bypass_tree(n, infinity);

    for (std::size_t i = 0; i < edges.size(); ++i) {
        const auto &e = edges[i];
        if (parent[e.a] == e.b || parent[e.b] == e.a)
            continue;
        const auto path = paths.path(e.a, e.b);
        bypass_edge[i] = path.cost;
        cycles.push_back({path.cost + log_bundle_distance(beta * e.count), static_cast<int>(i), path.ancestor});
    }
    std::sort(cycles.begin(), cycles.end(), [](const Cycle &a, const Cycle &b) {
        return std::pair{a.negative_log, a.edge} < std::pair{b.negative_log, b.edge};
    });

    std::vector<int> skip(n);
    for (int v = 0; v < n; ++v)
        skip[v] = v;
    auto unassigned = [&](int v) {
        while (skip[v] != v) {
            skip[v] = skip[skip[v]];
            v = skip[v];
        }
        return v;
    };
    auto paint = [&](int endpoint, int other, int ancestor, double edge_cost) {
        int v = unassigned(endpoint);
        while (paths.depth[v] > paths.depth[ancestor]) {
            // Add the two remaining tree segments. This avoids subtracting a nearly equal edge cost.
            bypass_tree[v] = edge_cost + paths.path(endpoint, v).cost + paths.path(other, parent[v]).cost;
            skip[v] = unassigned(parent[v]);
            v = skip[v];
        }
    };
    for (const auto &cycle : cycles) {
        const auto &f = edges[cycle.edge];
        const double d = log_bundle_distance(beta * f.count);
        paint(f.a, f.b, cycle.ancestor, d);
        paint(f.b, f.a, cycle.ancestor, d);
    }

    CyclePrices result;
    result.improved.reserve(edges.size());
    for (std::size_t i = 0; i < edges.size(); ++i) {
        const auto &e = edges[i];
        double bypass = bypass_edge[i];
        if (parent[e.a] == e.b)
            bypass = bypass_tree[e.a];
        else if (parent[e.b] == e.a)
            bypass = bypass_tree[e.b];
        // (1-g)/(1+g) = exp(-2J) * (1-s)/(1+s) keeps large-coupling costs stable.
        const double J = beta * e.count, t_residual = std::exp(-2 * J);
        if (std::isfinite(bypass))
            ++result.covered;
        const double s_residual = -std::expm1(-bypass) / (1 + std::exp(-bypass));
        const double residual = t_residual * s_residual;
        const double cost = std::log1p(residual) - std::log1p(-residual);
        if (cost < 0. || cost > log_bundle_distance(J) + 1e-12)
            throw std::logic_error("fundamental-cycle edge price did not strengthen the bound");
        result.improved.push_back(cost);
    }
    return result;
}

struct CycleRead {
    int edges = 0, covered_edges = 0, target_mass = 0, unchanged_mass = 0;
    double direct = 0., original = 0., fixed_path = 0., reselected = 0.;

    void write(std::ostream &out) const {
        out << ',' << edges << ',' << covered_edges << ',' << target_mass << ',' << unchanged_mass << ','
            << direct << ',' << original << ',' << fixed_path << ',' << reselected;
    }
};

CycleRead cycle_prices(Forest &known, int root, const std::vector<ReportEdge> &remaining,
                       const std::vector<int> &seam_root, const std::vector<int> &bare_mass,
                       int choice, int L) {
    const auto plan = plan_bypasses(known, root, remaining, seam_root, bare_mass, choice, L);
    const int n = static_cast<int>(plan.mass.size());
    const auto prices = price_fundamental_cycles(plan.edges, n);
    BypassPlan enhanced;
    enhanced.edges = plan.edges;
    enhanced.mass = plan.mass;
    enhanced.arms = plan.arms;
    find_bypass_routes(enhanced, prices.improved);

    std::vector<double> old_route(plan.states.size()), d(n);
    for (std::size_t i = 0; i < plan.states.size(); ++i) {
        const auto &state = plan.states[i];
        if (state.previous >= 0)
            old_route[i] = old_route[state.previous] + prices.improved[state.edge];
    }
    const double aux = std::atanh(.2);
    for (int v = 0; v < n; ++v)
        d[v] = std::tanh(aux * plan.arms[v]);
    auto field = [&](int y, int z, double cost) {
        const double q = d[z] * std::exp(-cost);
        return (d[y] + q) / (1 + d[y] * q);
    };
    CycleRead result;
    result.edges = static_cast<int>(plan.edges.size());
    result.covered_edges = prices.covered;
    for (int y = 0; y < n; ++y) {
        const int mass = plan.mass[y], old = plan.target[y], chosen = enhanced.target[y];
        if (!mass)
            continue;
        result.direct += mass * d[y];
        if (old < 0) {
            if (chosen >= 0)
                throw std::logic_error("cycle strengthening changed geometric reachability");
            result.original += mass * d[y];
            result.fixed_path += mass * d[y];
            result.reselected += mass * d[y];
            continue;
        }
        if (chosen < 0)
            throw std::logic_error("cycle strengthening lost an original outlet");
        const auto &before = plan.states[old], &after = enhanced.states[chosen];
        const double a = field(y, before.source, before.path_cost);
        const double b = field(y, before.source, old_route[old]);
        const double c = field(y, after.source, after.path_cost);
        if (a > b + 1e-9 || b > c + 1e-9)
            throw std::logic_error("reselection did not retain the previous path bound");
        result.original += mass * a;
        result.fixed_path += mass * b;
        result.reselected += mass * c;
        result.target_mass += mass;
        if (before.source == after.source)
            result.unchanged_mass += mass;
    }
    return result;
}

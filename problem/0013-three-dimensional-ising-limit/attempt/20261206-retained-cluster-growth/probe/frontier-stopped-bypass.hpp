#pragma once

struct BypassState {
    int source, previous, edge;
    double path_cost;
};

struct BypassPlan {
    std::vector<ReportEdge> edges;
    std::vector<int> mass, arms, target;
    std::vector<BypassState> states;
};

void find_bypass_routes(BypassPlan &plan, const std::vector<double> &cost) {
    const int n = static_cast<int>(plan.mass.size());
    if (cost.size() != plan.edges.size())
        throw std::invalid_argument("missing costs for the outlet paths");
    plan.target.assign(n, -1);
    plan.states.clear();
    struct Arc {
        int neighbor, edge;
    };
    std::vector<std::vector<Arc>> graph(n);
    for (std::size_t k = 0; k < plan.edges.size(); ++k) {
        const auto &e = plan.edges[k];
        graph[e.a].push_back({e.b, static_cast<int>(k)});
        graph[e.b].push_back({e.a, static_cast<int>(k)});
    }

    // Earlier acceptance is a stable predecessor tie-break after score, source and vertex.
    using Step = std::tuple<double, int, int, int, int>;
    std::priority_queue<Step, std::vector<Step>, std::greater<Step>> queue;
    const double aux = std::atanh(.2);
    for (int v = 0; v < n; ++v)
        if (plan.arms[v])
            queue.emplace(log_bundle_distance(aux * plan.arms[v]), v, v, -1, -1);
    std::vector<std::array<int, 2>> assigned(n, {-1, -1});
    while (!queue.empty()) {
        const auto [distance, source, v, previous, edge] = queue.top();
        queue.pop();
        auto &labels = assigned[v];
        if (labels[1] >= 0 || labels[0] == source)
            continue;
        if (labels[0] < 0)
            labels[0] = source;
        else
            labels[1] = source;
        const int current = static_cast<int>(plan.states.size());
        const double path_cost = previous < 0 ? 0. : plan.states[previous].path_cost + cost[edge];
        plan.states.push_back({source, previous, edge, path_cost});
        if (plan.mass[v] && source != v && plan.target[v] < 0)
            plan.target[v] = current;
        for (const auto &arc : graph[v])
            if (assigned[arc.neighbor][1] < 0 && assigned[arc.neighbor][0] != source)
                queue.emplace(distance + cost[arc.edge], source, arc.neighbor, current, arc.edge);
    }
}

BypassPlan plan_bypasses(Forest &known, int root, const std::vector<ReportEdge> &remaining,
                         const std::vector<int> &seam_root, const std::vector<int> &bare_mass,
                         int choice, int L) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    const int x = choice / 16, y = choice / 4 % 4, z = choice % 4;
    BypassPlan plan;
    plan.mass.resize(n);
    plan.arms.resize(n);
    std::vector<int> group(n);
    for (int v = 0; v < n; ++v) {
        group[v] = known.root(v);
        if (group[v] == root)
            continue;
        const int site = seam_root[v];
        const int i = site / area / s, j = site / L % L / s, k = site % L / s;
        if (std::abs(i - x) + std::abs(j - y) + std::abs(k - z) <= 3)
            plan.mass[group[v]] += bare_mass[v];
    }
    plan.edges.reserve(remaining.size());
    for (const auto &e : remaining) {
        const int u = group[e.a], v = group[e.b];
        if (u == root || v == root) {
            if (u != v)
                plan.arms[u == root ? v : u] += e.count;
        } else {
            add_report_edge(plan.edges, u, v, e.count);
        }
    }
    combine_report_edges(plan.edges);

    std::vector<double> cost;
    cost.reserve(plan.edges.size());
    for (const auto &edge : plan.edges)
        cost.push_back(log_bundle_distance(beta * edge.count));
    find_bypass_routes(plan, cost);
    return plan;
}

void write_bypass(std::ostream &out, const BypassPlan &plan, Forest &known, Forest &passive, int root,
                  const std::vector<Bundle> &bundles, const std::vector<int> &outlet,
                  const std::vector<int> &component_arms) {
    const int n = static_cast<int>(outlet.size());
    if (plan.arms != outlet)
        throw std::logic_error("bypass plan lost an unqueried root arm");
    std::vector<bool> open(plan.edges.size()), all_open(plan.states.size());
    for (const auto &e : bundles) {
        if (e.queried || !e.open)
            continue;
        int u = known.root(e.a), v = known.root(e.b);
        if (u == root || v == root || u == v)
            continue;
        if (u > v)
            std::swap(u, v);
        const auto it = std::lower_bound(plan.edges.begin(), plan.edges.end(), std::pair{u, v},
                                         [](const ReportEdge &a, const std::pair<int, int> &b) {
                                             return std::pair{a.a, a.b} < b;
                                         });
        if (it == plan.edges.end() || it->a != u || it->b != v)
            throw std::logic_error("actual passive edge missing from the frozen potential graph");
        open[it - plan.edges.begin()] = true;
    }
    for (std::size_t i = 0; i < plan.states.size(); ++i) {
        const auto &path = plan.states[i];
        if (path.previous >= 0 && (static_cast<std::size_t>(path.previous) >= i || path.edge < 0))
            throw std::logic_error("bypass path does not have an earlier predecessor");
        all_open[i] = path.previous < 0 || (all_open[path.previous] && open[path.edge]);
    }

    std::vector<double> log_offset(n), d(n);
    std::vector<int> exits(n);
    const double aux = std::atanh(.2);
    for (int u = 0; u < n; ++u) {
        if (outlet[u]) {
            const int C = passive.root(u);
            log_offset[C] += log_cosh_offset(beta * outlet[u]);
            ++exits[C];
            d[u] = std::tanh(aux * outlet[u]);
        }
    }
    std::vector<double> price(n, 1.);
    for (int c = 0; c < n; ++c)
        if (exits[c] > 1)
            price[c] = std::exp(std::min(0., log_offset[c] - log_cosh_offset(beta * component_arms[c])));

    double direct = 0., anchor = 0., lower_gain = 0., upper_gain = 0., bypass_gain = 0.;
    int target_mass = 0, connected_mass = 0, path_open_mass = 0;
    for (int y = 0; y < n; ++y) {
        const int mass = plan.mass[y], selected = plan.target[y];
        const double dy = d[y];
        if (!mass)
            continue;
        direct += mass * dy;
        if (selected < 0) {
            anchor += mass * dy;
            continue;
        }
        const auto &path = plan.states[selected];
        const int z = path.source, c = passive.root(y);
        const bool I = c == passive.root(z), J = all_open[selected];
        if (z == y || !outlet[z] || path.previous < 0 || (J && !I))
            throw std::logic_error("fixed path and passive connectivity disagree");
        const double p = std::exp(-path.path_cost), dz = d[z];
        const double denominator = 1 + dy * dz * p, numerator = dz * (1 - dy * dy);
        anchor += mass * (dy + dz * p) / denominator;
        upper_gain += mass * numerator * (static_cast<double>(I) - p) / (denominator * denominator);
        if (I && !J) {
            const double charge = mass * numerator / (denominator * (1 + dy * dz));
            bypass_gain += charge;
            lower_gain += price[c] * charge;
        }
        target_mass += mass;
        if (I)
            connected_mass += mass;
        if (J)
            path_open_mass += mass;
    }
    out << ',' << target_mass << ',' << connected_mass << ',' << path_open_mass
        << ',' << direct << ',' << anchor << ',' << lower_gain << ',' << upper_gain << ',' << bypass_gain;
}

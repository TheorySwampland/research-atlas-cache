#pragma once

constexpr int outlet_budget = 16;
constexpr std::array<int, 5> outlet_budgets{1, 2, 4, 8, 16};

struct OutletMessage {
    std::array<double, outlet_budget> increment{};
    int count = 0;
    double unrestricted = 0.;
};

struct TaggedIncrement {
    double value;
    int from;
};

void largest_increments(std::vector<TaggedIncrement> &entries, std::size_t limit) {
    const auto better = [](const TaggedIncrement &a, const TaggedIncrement &b) {
        if (a.value != b.value)
            return a.value > b.value;
        return a.from < b.from;
    };
    if (entries.size() > limit) {
        std::nth_element(entries.begin(), entries.begin() + limit, entries.end(), better);
        entries.resize(limit);
    }
    std::sort(entries.begin(), entries.end(), better);
}

void append_outlet(std::vector<TaggedIncrement> &entries, const OutletMessage &message, int source) {
    for (int i = 0; i < message.count; ++i)
        entries.push_back({message.increment[i], source});
}

OutletMessage send_outlet(const std::vector<TaggedIncrement> &entries, double self, double J,
                          double unrestricted, int exclude) {
    OutletMessage out;
    out.unrestricted = tree_message(J, unrestricted);
    if (unrestricted == 0.)
        return out;
    double field = 0., previous = 0., last_change = std::numeric_limits<double>::infinity();
    std::size_t index = 0;
    while (out.count < outlet_budget) {
        while (index < entries.size() && entries[index].from == exclude)
            ++index;
        if (index == entries.size() && self == 0.)
            break;
        if (self > 0. && (index == entries.size() || self >= entries[index].value)) {
            field += self;
            self = 0.;
        } else {
            field += entries[index++].value;
        }
        const double transformed = tree_message(J, field);
        const double change = transformed - previous;
        if (change < -1e-9 || change > last_change + 1e-9)
            throw std::logic_error("outlet tree messages lost discrete concavity");
        if (change <= 0.)
            break;
        const double nonincreasing = std::min(change, last_change);
        out.increment[out.count++] = nonincreasing;
        last_change = nonincreasing;
        previous = transformed;
    }
    return out;
}

double log_bundle_distance(double coupling) {
    const double x = std::exp(-2 * coupling);
    return std::log1p(x) - std::log1p(-x);
}

std::vector<double> best_outlet_paths(const std::vector<ReportEdge> &edges, const std::vector<double> &fields) {
    const int n = static_cast<int>(fields.size());
    std::vector<std::vector<std::pair<int, double>>> graph(n);
    for (const auto &e : edges) {
        const double distance = log_bundle_distance(beta * e.count);
        graph[e.a].emplace_back(e.b, distance);
        graph[e.b].emplace_back(e.a, distance);
    }
    using Step = std::tuple<double, int, int>;
    std::priority_queue<Step, std::vector<Step>, std::greater<Step>> queue;
    for (int v = 0; v < n; ++v)
        if (fields[v] > 0.)
            queue.emplace(log_bundle_distance(fields[v]), v, v);
    std::vector<std::array<int, 2>> assigned(n, {-1, -1});
    std::vector<double> quality(n);
    while (!queue.empty()) {
        const auto [distance, source, v] = queue.top();
        queue.pop();
        auto &labels = assigned[v];
        if (labels[1] >= 0 || labels[0] == source)
            continue;
        if (labels[0] < 0)
            labels[0] = source;
        else
            labels[1] = source;
        // Store the first distinct source other than this target.
        if (source != v && quality[v] == 0.)
            quality[v] = std::exp(-distance);
        for (const auto &[w, cost] : graph[v])
            if (assigned[w][1] < 0 && assigned[w][0] != source)
                queue.emplace(distance + cost, source, w);
    }
    return quality;
}

struct OutletRead {
    double direct = 0., unrestricted = 0., path = 0., joint = 0., forest_over_path = 0., path_over_forest = 0.;
    std::array<double, outlet_budgets.size()> budget{};

    void write(std::ostream &out) const {
        out << ',' << direct;
        for (double score : budget)
            out << ',' << score;
        out << ',' << unrestricted << ',' << path << ',' << joint << ','
            << forest_over_path << ',' << path_over_forest;
    }
};

OutletRead price_outlet_budget(std::vector<ReportEdge> edges,
                               const std::vector<int> &mass, const std::vector<int> &arms) {
    const int n = static_cast<int>(mass.size());
    const double aux = std::atanh(.2);
    combine_report_edges(edges);
    std::vector<double> fields(n);
    for (int v = 0; v < n; ++v)
        fields[v] = aux * arms[v];
    const auto path = best_outlet_paths(edges, fields);
    const auto tree = kruskal_report_forest(edges, n);
    const auto hierarchy = orient_report_forest(tree);
    const auto &parent = hierarchy.parent, &order = hierarchy.order, &count = hierarchy.count;

    std::vector<OutletMessage> up(n), down(n);
    std::vector<TaggedIncrement> entries;
    for (auto it = order.rbegin(); it != order.rend(); ++it) {
        const int u = *it;
        if (parent[u] < 0)
            continue;
        double unrestricted = fields[u];
        entries.clear();
        for (const auto &[v, k] : tree[u]) {
            if (parent[v] != u)
                continue;
            unrestricted += up[v].unrestricted;
            append_outlet(entries, up[v], v);
        }
        largest_increments(entries, outlet_budget);
        up[u] = send_outlet(entries, fields[u], beta * count[u], unrestricted, -1);
    }

    OutletRead result;
    for (int u : order) {
        double total = fields[u] + down[u].unrestricted;
        entries.clear();
        append_outlet(entries, down[u], parent[u]);
        for (const auto &[v, k] : tree[u]) {
            if (parent[v] != u)
                continue;
            total += up[v].unrestricted;
            append_outlet(entries, up[v], v);
        }
        // At most K entries share any source, so the top 2K suffice after excluding one neighbor.
        largest_increments(entries, 2 * outlet_budget);
        if (mass[u]) {
            const double direct = std::tanh(fields[u]), full = std::tanh(total);
            const double along_path = (direct + path[u]) / (1 + direct * path[u]);
            result.direct += mass[u] * direct;
            result.unrestricted += mass[u] * full;
            result.path += mass[u] * along_path;
            result.joint += mass[u] * std::max(full, along_path);
            result.forest_over_path += mass[u] * std::max(0., full - along_path);
            result.path_over_forest += mass[u] * std::max(0., along_path - full);
            double field = fields[u];
            std::size_t used = 0;
            for (std::size_t i = 0; i < outlet_budgets.size(); ++i) {
                while (used < entries.size() && used < static_cast<std::size_t>(outlet_budgets[i]))
                    field += entries[used++].value;
                if (field > total + 1e-8)
                    throw std::logic_error("budgeted response exceeds the full forest response");
                result.budget[i] += mass[u] * std::tanh(field);
            }
        }
        for (const auto &[v, k] : tree[u])
            if (parent[v] == u)
                down[v] = send_outlet(entries, fields[u], beta * k,
                                      std::max(0., total - up[v].unrestricted), v);
    }
    return result;
}

OutletRead outlet_prices(Forest &known, int root, const std::vector<ReportEdge> &remaining,
                         const std::vector<int> &seam_root, const std::vector<int> &bare_mass,
                         int choice, int L) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    const int x = choice / 16, y = choice / 4 % 4, z = choice % 4;
    std::vector<int> group(n), mass(n), arms(n);
    for (int v = 0; v < n; ++v) {
        group[v] = known.root(v);
        if (group[v] == root)
            continue;
        const int site = seam_root[v];
        const int i = site / area / s, j = site / L % L / s, k = site % L / s;
        if (std::abs(i - x) + std::abs(j - y) + std::abs(k - z) <= 3)
            mass[group[v]] += bare_mass[v];
    }
    std::vector<ReportEdge> full;
    full.reserve(remaining.size());
    for (const auto &e : remaining) {
        const int u = group[e.a], v = group[e.b];
        if (u == root || v == root) {
            if (u != v)
                arms[u == root ? v : u] += e.count;
        } else {
            add_report_edge(full, u, v, e.count);
        }
    }
    return price_outlet_budget(std::move(full), mass, arms);
}

#pragma once

struct CutEdge {
    int a, b, port_a, port_b;

    int other(int group) const { return a == group ? b : a; }
};

std::vector<int> endpoint_cycle_ranks(int n, const std::vector<CutEdge> &edges) {
    Forest ports(n);
    ports.reset();
    std::vector<int> rank(n);
    auto join_ports = [&](int group, int p, int q) {
        if (ports.root(p) != ports.root(q)) {
            ports.join(p, q);
            ++rank[group];
        }
    };

    std::vector<std::vector<int>> graph(n);
    for (int id = 0; id < static_cast<int>(edges.size()); ++id) {
        const auto &edge = edges[id];
        if (edge.a == edge.b) {
            join_ports(edge.a, edge.port_a, edge.port_b);
        } else {
            graph[edge.a].push_back(id);
            graph[edge.b].push_back(id);
        }
    }

    struct Visit {
        int vertex, entering;
        std::size_t next = 0;
    };
    std::vector<int> seen(n), low(n), block(n, -1), first_port(n), pending;
    std::vector<Visit> stack;
    int tick = 0, block_id = 0;
    auto visit_port = [&](int group, int port) {
        if (block[group] == block_id) {
            join_ports(group, first_port[group], port);
        } else {
            block[group] = block_id;
            first_port[group] = port;
        }
    };

    for (int initial = 0; initial < n; ++initial) {
        if (seen[initial] || graph[initial].empty())
            continue;
        stack.push_back({initial, -1});
        seen[initial] = low[initial] = ++tick;
        while (!stack.empty()) {
            auto &visit = stack.back();
            const int u = visit.vertex, entering = visit.entering;
            if (visit.next < graph[u].size()) {
                const int id = graph[u][visit.next++];
                if (id == entering)
                    continue;
                const int v = edges[id].other(u);
                if (!seen[v]) {
                    pending.push_back(id);
                    seen[v] = low[v] = ++tick;
                    stack.push_back({v, id});
                } else if (seen[v] < seen[u]) {
                    // Skip only the entering edge, so a parallel edge is a back edge.
                    pending.push_back(id);
                    low[u] = std::min(low[u], seen[v]);
                }
                continue;
            }

            stack.pop_back();
            if (entering < 0)
                continue;
            const int parent = edges[entering].other(u);
            low[parent] = std::min(low[parent], low[u]);
            if (low[u] >= seen[parent]) {
                int id;
                do {
                    if (pending.empty())
                        throw std::logic_error("missing edge on the cycle block stack");
                    id = pending.back();
                    pending.pop_back();
                    const auto &e = edges[id];
                    visit_port(e.a, e.port_a);
                    visit_port(e.b, e.port_b);
                } while (id != entering);
                ++block_id;
            }
        }
        if (!pending.empty())
            throw std::logic_error("unfinished cycle block");
    }
    return rank;
}

struct CutPrice {
    double direct = 0, gain = 0, weighted_gain = 0;
    std::array<double, 3> gain_rank{}, weighted_rank{};

    void add(double baseline, double full, int rank) {
        if (full + 1e-8 < baseline)
            throw std::logic_error("cut response fell below the direct baseline");
        const double increment = std::max(0., full - baseline);
        const double weighted = std::ldexp(increment, -rank);
        const int bucket = std::min(2, rank);
        direct += baseline;
        gain += increment;
        weighted_gain += weighted;
        gain_rank[bucket] += increment;
        weighted_rank[bucket] += weighted;
    }

    void write(std::ostream &out) const {
        out << ',' << direct << ',' << direct + gain << ',' << direct + weighted_gain;
    }
};

void write_cut_prices(std::ostream &out, Forest &known, int root, const std::vector<Bundle> &bundles,
                      const std::vector<int> &seam_root, const std::vector<int> &bare_mass,
                      const std::vector<int> &outlet, int choice, int L) {
    const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
    const std::array seed{choice / 16, choice / 4 % 4, choice % 4};
    const int plane = std::array{1, 2, 2, 3}[seed[0]];
    const double beta_aux = std::atanh(.2);
    std::vector<std::array<int, 3>> leaf;
    std::vector<int> near(n);
    leaf.reserve(n);
    for (int v = 0; v < n; ++v) {
        const int i = seam_root[v];
        const auto xyz = std::array{i / area / s, i / L % L / s, i % L / s};
        leaf.push_back(xyz);
        const int a = known.root(v);
        const int distance = std::abs(xyz[0] - seed[0]) + std::abs(xyz[1] - seed[1]) + std::abs(xyz[2] - seed[2]);
        if (a != root && distance <= 3)
            near[a] += bare_mass[v];
    }

    // Mask 0 removes the chosen x interface. Masks 1 and 2 remove one or two entire axis families.
    for (int mask = 0; mask < 3; ++mask) {
        Forest cut = known;
        std::vector<std::pair<int, int>> removed;
        for (const auto &e : bundles) {
            if (e.queried || !e.open)
                continue;
            const int a = known.root(e.a), b = known.root(e.b);
            if (a == b)
                continue;
            const auto &u = leaf[e.a], &v = leaf[e.b];
            const bool selected_x = std::min(u[0], v[0]) == plane - 1 && std::max(u[0], v[0]) == plane;
            const bool drop = mask == 0 ? selected_x : (u[0] != v[0] || (mask == 2 && u[1] != v[1]));
            if (a == root || b == root || drop)
                removed.emplace_back(a, b);
            else
                cut.join(a, b);
        }

        std::vector<CutEdge> edges;
        edges.reserve(removed.size());
        for (const auto &[u, v] : removed)
            edges.push_back({cut.root(u), cut.root(v), u, v});
        const auto rank = endpoint_cycle_ranks(n, edges);
        if (rank[cut.root(root)] != 0)
            throw std::logic_error("cut graph gave the single root port a nonzero rank");

        const std::array caps{1, 2, 4, 8};
        std::vector<int> mass(n), arms(n);
        std::vector<double> direct(n);
        std::vector<std::array<double, 4>> direct_capped(mask == 0 ? n : 0);
        for (int v = 0; v < n; ++v) {
            if (near[v] == 0 && outlet[v] == 0)
                continue;
            const int a = cut.root(v), arm = outlet[v];
            if (a == cut.root(root))
                throw std::logic_error("cut graph joined the isolated root");
            mass[a] += near[v];
            arms[a] += arm;
            direct[a] += near[v] * std::tanh(beta_aux * arm);
            if (mask == 0)
                for (int j = 0; j < 4; ++j)
                    direct_capped[a][j] += near[v] * std::tanh(beta_aux * std::min(arm, caps[j]));
        }

        CutPrice report;
        std::array<CutPrice, 4> capped;
        std::array<int, 3> gain_groups{};
        int max_gain_rank = 0;
        for (int a = 0; a < n; ++a) {
            if (!arms[a] || !mass[a])
                continue;
            const double full = mass[a] * std::tanh(beta_aux * arms[a]);
            report.add(direct[a], full, rank[a]);
            if (full > direct[a] + 1e-8) {
                ++gain_groups[std::min(2, rank[a])];
                max_gain_rank = std::max(max_gain_rank, rank[a]);
            }
            if (mask == 0)
                for (int j = 0; j < 4; ++j)
                    capped[j].add(direct_capped[a][j],
                                  mass[a] * std::tanh(beta_aux * std::min(arms[a], caps[j])), rank[a]);
        }
        report.write(out);
        for (double x : report.gain_rank)
            out << ',' << x;
        for (double x : report.weighted_rank)
            out << ',' << x;
        for (int x : gain_groups)
            out << ',' << x;
        out << ',' << max_gain_rank;
        if (mask == 0)
            for (const auto &p : capped)
                p.write(out);
    }
}

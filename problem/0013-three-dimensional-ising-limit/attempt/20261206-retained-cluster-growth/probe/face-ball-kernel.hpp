#pragma once

struct FreeFaceArc { int neighbor; double transfer; };

struct FreeFaceBall {
    std::array<int, 6> layers{};
    double priced = 0.;
    std::array<int, 3> capped_at_depth_three{};
    double mean_root_mass = 0.;
};

template<class FaceSite>
FreeFaceBall free_face_ball(const FaceSite* left, const FaceSite* right, int side, bool detailed = false) {
    std::array<std::unordered_map<std::uint32_t, int>, 2> nodes;
    std::vector<int> trace, wing;
    std::unordered_map<PairKey, int> contacts;
    const int area = side * side;
    for (int i = 0; i < area; ++i) {
        std::array<int, 2> endpoints{};
        for (int w = 0; w < 2; ++w) {
            const auto label = (w == 0 ? left[i] : right[i]).label;
            auto [it, inserted] = nodes[w].try_emplace(label, static_cast<int>(trace.size()));
            if (inserted) {
                trace.push_back(0);
                wing.push_back(w);
            }
            endpoints[w] = it->second;
            ++trace[endpoints[w]];
        }
        ++contacts[(static_cast<PairKey>(endpoints[0]) << 32) | static_cast<PairKey>(endpoints[1])];
    }
    std::vector<std::vector<FreeFaceArc>> adjacent(trace.size());
    for (auto [key, n] : contacts) {
        const int u = static_cast<int>(key >> 32), v = static_cast<int>(key & 0xffffffffU);
        const double value = std::tanh(beta * n);
        adjacent[u].push_back({v, value});
        adjacent[v].push_back({u, value});
    }
    // Ties use first appearance on the physical face.
    std::array<int, 2> seed{-1, -1};
    for (int u = 0; u < static_cast<int>(trace.size()); ++u) {
        auto &best = seed[wing[u]];
        if (best < 0 || trace[u] > trace[best]) best = u;
    }
    FreeFaceBall result;
    if (detailed)
        for (int c : trace)
            result.mean_root_mass += static_cast<double>(c) * c / (2. * area);
    for (int root : seed) {
        std::array<int, 2> cumulative{};
        std::vector<int> layer{root}, terminal_masses;
        std::vector<bool> seen(trace.size());
        seen[root] = true;
        for (int depth = 0; depth < static_cast<int>(result.layers.size()); ++depth) {
            std::vector<int> next;
            for (int u : layer) {
                cumulative[wing[u]] += trace[u];
                if (detailed && wing[u] != wing[root] && depth <= 3)
                    terminal_masses.push_back(trace[u]);
                if (depth + 1 == static_cast<int>(result.layers.size())) continue;
                for (auto arc : adjacent[u]) {
                    if (!seen[arc.neighbor]) {
                        seen[arc.neighbor] = true;
                        next.push_back(arc.neighbor);
                    }
                }
            }
            result.layers[depth] = std::max(result.layers[depth], cumulative[wing[root] ^ (depth % 2)]);
            if (detailed && depth == 3) {
                std::sort(terminal_masses.begin(), terminal_masses.end(), std::greater<int>());
                constexpr std::array<int, 3> caps{1,4,16};
                int total = 0, taken = 0;
                for (std::size_t j = 0; j < caps.size(); ++j) {
                    while (taken < caps[j] && taken < static_cast<int>(terminal_masses.size()))
                        total += terminal_masses[taken++];
                    result.capped_at_depth_three[j] = std::max(result.capped_at_depth_three[j], total);
                }
            }
            layer.swap(next);
        }
        std::vector<double> probability(trace.size());
        std::priority_queue<std::pair<double, int>> pending;
        probability[root] = 1.;
        pending.emplace(1., root);
        while (!pending.empty()) {
            const auto [p, u] = pending.top();
            pending.pop();
            if (p < probability[u]) continue;
            for (auto arc : adjacent[u]) {
                const double candidate = p * arc.transfer;
                if (candidate > probability[arc.neighbor]) {
                    probability[arc.neighbor] = candidate;
                    pending.emplace(candidate, arc.neighbor);
                }
            }
        }
        std::array<double, 2> priced{};
        for (int u = 0; u < static_cast<int>(trace.size()); ++u)
            priced[wing[u]] += probability[u] * trace[u];
        result.priced = std::max({result.priced, priced[0], priced[1]});
    }
    for (int depth = 0; depth < static_cast<int>(result.layers.size()); ++depth) {
        if (result.layers[depth] < 1 || result.layers[depth] > area ||
            (depth > 0 && result.layers[depth] < result.layers[depth-1]) ||
            result.priced + 1e-8 < std::pow(std::tanh(beta), depth) * result.layers[depth])
            throw std::logic_error("independent face ball violates a capacity bound");
    }
    return result;
}

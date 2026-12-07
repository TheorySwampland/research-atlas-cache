struct HeavyPathBundle {
    int left = 0, right = 0;
    bool actual_open = false, shadow_open = false;
};

// Entries are direct HH pairs, then cumulative gains at zero, one, and two
// intermediate heavy terminals.
using HeavyPathGains = std::array<std::int64_t, 4>;
constexpr std::array heavy_path_names{"direct_hh", "zero_internal", "one_internal", "two_internal"};

HeavyPathGains heavy_path_gains(const std::vector<int>& masses, const std::vector<HeavyPathBundle>& bundles,
                               int cutoff, bool shadow) {
    HeavyPathGains gains{};
    const int size = static_cast<int>(masses.size());
    std::vector<int> heavy_ids(size, -1), heavy_masses;
    for (int i = 0; i < size; ++i)
        if (masses[i] > cutoff) {
            heavy_ids[i] = static_cast<int>(heavy_masses.size());
            heavy_masses.push_back(masses[i]);
        }
    const int heavy_count = static_cast<int>(heavy_masses.size());
    if (heavy_count < 2) return gains;

    auto is_open = [shadow](const HeavyPathBundle& edge) { return shadow ? edge.shadow_open : edge.actual_open; };
    Forest light(size);
    light.reset();
    for (const auto& edge : bundles)
        if (is_open(edge) && heavy_ids[edge.left] < 0 && heavy_ids[edge.right] < 0)
            light.join(edge.left, edge.right);

    // Incidence vertices for light components avoid materializing each
    // component's clique of boundary heavy terminals.
    std::vector<std::vector<int>> links(heavy_count + size);
    auto vertex = [&](int slot) {
        return heavy_ids[slot] < 0 ? heavy_count + light.root(slot) : heavy_ids[slot];
    };
    for (const auto& edge : bundles) {
        if (!is_open(edge)) continue;
        const bool left_heavy = heavy_ids[edge.left] >= 0;
        const bool right_heavy = heavy_ids[edge.right] >= 0;
        if (!left_heavy && !right_heavy) continue;
        const int left = vertex(edge.left);
        const int right = vertex(edge.right);
        links[left].push_back(right);
        links[right].push_back(left);
        if (left_heavy && right_heavy)
            gains[0] += 2 * static_cast<std::int64_t>(masses[edge.left]) * masses[edge.right];
    }
    for (auto& neighbors : links) {
        std::sort(neighbors.begin(), neighbors.end());
        neighbors.erase(std::unique(neighbors.begin(), neighbors.end()), neighbors.end());
    }

    std::vector<int> seen(links.size(), -1), frontier, next;
    for (int source = 0; source < heavy_count; ++source) {
        if (links[source].empty()) continue;
        seen[source] = source;
        frontier.assign(1, source);
        for (std::size_t hop = 1; hop < gains.size() && !frontier.empty(); ++hop) {
            next.clear();
            std::int64_t reached_mass = 0;
            auto visit_heavy = [&](int heavy) {
                if (seen[heavy] == source) return;
                seen[heavy] = source;
                next.push_back(heavy);
                if (heavy > source) reached_mass += heavy_masses[heavy];
            };
            for (int heavy : frontier)
                for (int neighbor : links[heavy]) {
                    if (neighbor < heavy_count) {
                        visit_heavy(neighbor);
                    } else if (seen[neighbor] != source) {
                        seen[neighbor] = source;
                        for (int terminal : links[neighbor]) visit_heavy(terminal);
                    }
                }
            gains[hop] += 2 * reached_mass * heavy_masses[source];
            frontier.swap(next);
        }
    }
    gains[2] += gains[1];
    gains[3] += gains[2];
    return gains;
}

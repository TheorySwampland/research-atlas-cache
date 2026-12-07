#pragma once

struct DiagonalCount {
    std::int64_t total = 0, root = 0, seeded = 0, unseeded = 0, heaviest = 0;
    int clusters = 0;
    std::array<std::int64_t, 5> distance{};
    std::array<int, 2> root_sites{}, known_sites{};

    void add(std::int64_t product, bool is_root, bool has_seed, int depth) {
        if (!product)
            return;
        if ((depth == 0) != is_root || (is_root && !has_seed))
            throw std::logic_error("diagonal cover has inconsistent root ownership");
        total += product;
        if (is_root)
            root += product;
        if (has_seed)
            seeded += product;
        else
            unseeded += product;
        heaviest = std::max(heaviest, product);
        distance[depth] += product;
        ++clusters;
    }

    void write(std::ostream &out) const {
        out << ',' << total << ',' << root << ',' << seeded << ',' << unseeded << ',' << heaviest << ','
            << clusters;
        for (const auto &value : distance)
            out << ',' << value;
        for (const auto &value : root_sites)
            out << ',' << value;
        for (const auto &value : known_sites)
            out << ',' << value;
    }
};

void write_diagonal(std::ostream &out, Forest &native, Forest &known, int known_root,
                    const std::vector<Bundle> &edges, const std::vector<int> &seam_root,
                    const std::vector<int> &leaf_root, const std::vector<int> &dense,
                    const std::array<int, 64> &source, int L) {
    const int n = static_cast<int>(seam_root.size());
    std::vector<int> physical(n), contraction(n);
    for (int v = 0; v < n; ++v) {
        physical[v] = native.root(seam_root[v]);
        contraction[v] = known.root(v);
        if (physical[v] != native.root(seam_root[contraction[v]]))
            throw std::logic_error("stopping contraction crossed a native cluster");
    }
    const int physical_root = physical[known_root];
    std::unordered_set<int> seed_cluster;
    for (const int v : source)
        seed_cluster.insert(physical[v]);

    std::vector<std::vector<int>> available(n);
    for (const auto &edge : edges) {
        if (edge.queried)
            continue;
        const int u = contraction[edge.a], v = contraction[edge.b];
        if (u != v) {
            available[u].push_back(v);
            available[v].push_back(u);
        }
    }
    std::unordered_map<int, int> distance;
    std::vector<int> queue{known_root}, depth(n, -1);
    depth[known_root] = 0;
    for (std::size_t i = 0; i < queue.size(); ++i) {
        const int v = queue[i];
        // First visit gives the smallest depth over all subclusters of this native cluster.
        distance.try_emplace(physical[v], depth[v]);
        if (depth[v] == 3)
            continue;
        for (const int w : available[v]) {
            if (depth[w] < 0) {
                depth[w] = depth[v] + 1;
                queue.push_back(w);
            }
        }
    }

    const int s = L / 4, width = s / 4, lo = (s - width) / 2, hi = lo + width;
    const int area = L * L;
    auto coordinate = [](int q) {
        return std::array{q / 16, q / 4 % 4, q % 4};
    };
    std::vector<std::pair<int, int>> distant_pairs;
    std::array<bool, 64> used{};
    for (int u = 0; u < 64; ++u)
        for (int v = u + 1; v < 64; ++v) {
            const auto a = coordinate(u), b = coordinate(v);
            const int d = std::abs(a[0] - b[0]) + std::abs(a[1] - b[1]) + std::abs(a[2] - b[2]);
            if (d >= 7) {
                distant_pairs.emplace_back(u, v);
                used[u] = used[v] = true;
            }
        }

    struct Window {
        std::unordered_map<int, int> mass;
        int known_sites = 0;

        void add(int c, bool is_known) {
            ++mass[c];
            if (is_known)
                ++known_sites;
        }
    };
    std::array<Window, 64> full, center;
    for (int q = 0; q < 64; ++q) {
        if (!used[q])
            continue;
        const auto [i, j, k] = coordinate(q);
        const bool corner = (i == 0 || i == 3) && (j == 0 || j == 3) && (k == 0 || k == 3);
        for (int x = 0; x < s; ++x)
            for (int y = 0; y < s; ++y)
                for (int z = 0; z < s; ++z) {
                    const int site = (i * s + x) * area + (j * s + y) * L + k * s + z;
                    const int leaf = dense[leaf_root[site]];
                    // A cluster meeting another leaf necessarily touches a seam.
                    if (leaf < 0)
                        continue;
                    const int c = physical[leaf];
                    const bool is_known = contraction[leaf] == known_root;
                    full[q].add(c, is_known);
                    if (corner && lo <= x && x < hi && lo <= y && y < hi && lo <= z && z < hi)
                        center[q].add(c, is_known);
                }
    }
    auto write_pair = [&](const Window &left, const Window &right) {
        DiagonalCount count;
        count.known_sites = {left.known_sites, right.known_sites};
        if (const auto before = left.mass.find(physical_root); before != left.mass.end())
            count.root_sites[0] = before->second;
        if (const auto after = right.mass.find(physical_root); after != right.mass.end())
            count.root_sites[1] = after->second;
        const auto *a = &left.mass, *b = &right.mass;
        if (a->size() > b->size())
            std::swap(a, b);
        for (const auto &[c, m] : *a) {
            const auto other = b->find(c);
            if (other == b->end())
                continue;
            const auto found = distance.find(c);
            const int d = found == distance.end() ? 4 : found->second;
            count.add(static_cast<std::int64_t>(m) * other->second, c == physical_root, seed_cluster.contains(c), d);
        }
        count.write(out);
    };
    for (int u : {0, 3, 12, 15}) {
        const int v = 63 - u;
        write_pair(center[u], center[v]);
        write_pair(full[u], full[v]);
    }
    for (const auto &[u, v] : distant_pairs)
        write_pair(full[u], full[v]);
}

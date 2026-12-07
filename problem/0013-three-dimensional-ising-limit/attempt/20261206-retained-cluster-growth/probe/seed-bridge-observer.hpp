#pragma once
#define FK_PARENT_PRUNE_LIBRARY
#include "seed-bridge-native.hpp"
#include <limits>
#include <unordered_map>

namespace {

struct Counts {
    int direct = 0, relays = 0, seed_free = 0, short_three = 0;
};

class BridgeRecord {
  protected:
    int L, s, area, volume, root_open = 0;
    std::vector<int> leaf_root;
    std::array<int, 64> mass{}, canonical{};
    std::array<std::array<int, 4>, 64> keys{}, reps{};
    std::vector<std::pair<int, int>> opened;

  public:
    explicit BridgeRecord(int side) : L(side), s(L / 4), area(L * L), volume(L * area), leaf_root(volume) {}

    void freeze(Forest &f) {
        opened.clear();
        root_open = 0;
        mass.fill(0);
        for (auto &row : keys)
            row.fill(std::numeric_limits<int>::max());
        for (int v = 0; v < volume; ++v) {
            const int x = v / area, y = v / L % L, z = v % L, q = 16 * (x / s) + 4 * (y / s) + z / s;
            const int root = leaf_root[v] = f.root(v), m = f.mass(root);
            if (m < mass[q])
                continue;
            if (m > mass[q]) {
                mass[q] = m;
                keys[q].fill(std::numeric_limits<int>::max());
            }
            const std::array<int, 4> priority{v, v + (L - 1 - 2 * x) * area, v + (L - 1 - 2 * y) * L,
                                              v + L - 1 - 2 * z};
            for (int d = 0; d < 4; ++d)
                if (priority[d] < keys[q][d]) {
                    keys[q][d] = priority[d];
                    reps[q][d] = v;
                }
        }
    }

    void add(int a, int b, bool outer) {
        int x = leaf_root[a], y = leaf_root[b];
        if (x == y)
            throw std::logic_error("physical seam stayed in one leaf cluster");
        if (outer)
            ++root_open;
        opened.emplace_back(std::min(x, y), std::max(x, y));
    }

    void finish(Forest &f, int sample) {
        std::cout << "A," << sample << ',' << root_open;
        f.write(std::cout);
        for (int q = 0; q < 64; ++q)
            std::cout << ',' << mass[q] << ',' << reps[q][0];
        std::cout << '\n';
        std::sort(opened.begin(), opened.end());
        opened.erase(std::unique(opened.begin(), opened.end()), opened.end());
        std::unordered_map<int, int> index;
        std::vector<std::vector<int>> graph;
        auto vertex = [&](int root) {
            const auto [it, fresh] = index.try_emplace(root, graph.size());
            if (fresh)
                graph.emplace_back();
            return it->second;
        };
        for (int q = 0; q < 64; ++q) {
            canonical[q] = vertex(leaf_root[reps[q][0]]);
            for (int d = 1; d < 4; ++d)
                vertex(leaf_root[reps[q][d]]);
        }
        for (const auto &[raw_a, raw_b] : opened) {
            int a = vertex(raw_a), b = vertex(raw_b);
            graph[a].push_back(b);
            graph[b].push_back(a);
        }
        std::vector<int> tag(graph.size(), -1), seen(graph.size(), 0), incident_b(graph.size(), 0), queue;
        for (int q = 0; q < 64; ++q)
            tag[canonical[q]] = q;
        int epoch = 0;
        const std::array<int, 3> stride{16, 4, 1};
        for (int d = 0; d < 3; ++d)
            for (int q = 0; q < 64; ++q) {
                if ((q / stride[d]) % 4 != 1)
                    continue;
                const int other = q + stride[d];
                const int v = reps[q][0], w = reps[other][d + 1];
                const int a = canonical[q], b = index.at(leaf_root[w]), host_a = f.root(v),
                          host_b = f.root(w);
                Counts obs;
                ++epoch;
                {
                    for (int y : graph[b])
                        incident_b[y] = epoch;
                    obs.direct = incident_b[a] == epoch;
                    // Each distinct component after deleting both terminals is visited just once.
                    for (int x : graph[a]) {
                        if (x == b)
                            continue;
                        if (incident_b[x] == epoch)
                            throw std::logic_error("two-step path between opposite leaf parities");
                        for (int y : graph[x])
                            if (y != a && y != b && incident_b[y] == epoch)
                                obs.short_three = 1;
                        if (seen[x] == epoch)
                            continue;
                        seen[x] = epoch;
                        queue.clear();
                        queue.push_back(x);
                        bool hit = false, another_seed = false;
                        for (std::size_t k = 0; k < queue.size(); ++k) {
                            const int y = queue[k];
                            hit = hit || incident_b[y] == epoch;
                            another_seed = another_seed || (tag[y] >= 0 && tag[y] != q && tag[y] != other);
                            for (int z : graph[y]) {
                                if (z == a || z == b || seen[z] == epoch)
                                    continue;
                                seen[z] = epoch;
                                queue.push_back(z);
                            }
                        }
                        if (hit) {
                            ++obs.relays;
                            if (!another_seed)
                                ++obs.seed_free;
                        }
                    }
                }
                if ((host_a == host_b) != static_cast<bool>(obs.direct || obs.relays))
                    throw std::logic_error("relay classification differs from original FK connectivity");
                std::cout << "P," << sample << ',' << d << ',' << q << ',' << other << ',' << mass[q] << ','
                          << mass[other] << ',' << host_a << ',' << host_b << ',' << obs.direct << ','
                          << obs.relays << ',' << obs.seed_free << ',' << obs.short_three << '\n';
            }
    }
};
} // namespace

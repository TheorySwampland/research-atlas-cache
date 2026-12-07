namespace magnetic_extension {

constexpr int members = 16;
using Mass = std::array<double, members>;

class SourceReadout {
public:
    explicit SourceReadout(const Geometry& g) : g(g), at(g.volume) {
        for (int m = 0; m < members; ++m) {
            for (int w = 0; w < 4; ++w) {
                for (const auto& e : g.windows[w]) {
                    auto p = g.coordinate(e.site);
                    if (m & 8) p[0] = (p[0] + g.side/2)%g.side;
                    for (int axis = 0; axis < 3; ++axis) {
                        if (m & (1 << axis)) {
                            const int half = g.side/2;
                            p[axis] = p[axis]/half*half + half-1-p[axis]%half;
                        }
                    }
                    at[(p[0]*g.side+p[1])*g.side+p[2]].push_back({m, w, e.weight});
                }
            }
        }
    }

    Mass sum(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
             const std::vector<int>& open, const std::vector<int>& corners) const {
        const int n = g.volume;
        Dsu color(4*n), joint(4*n);
        for (const int i : open) {
            const auto& e = edges[i];
            color.join(e.color*n+e.a, e.color*n+e.b);
        }
        std::vector<std::array<int, 4>> rows;
        rows.reserve(corners.size());
        std::vector<bool> active(4*n);
        for (const int site : corners) {
            const std::array<int, 4> edge{color.root(site), color.root(n+site),
                                         color.root(2*n+site), color.root(3*n+site)};
            for (const int u : edge) {
                active[u] = true;
                joint.join(edge[0], u);
            }
            rows.push_back(edge);
        }

        std::vector<int> label(4*n, -1), group(4*n, -1);
        std::vector<Source> candidates;
        std::vector<std::array<std::vector<int>, 4>> components;
        for (int site = 0; site < n; ++site) {
            if (at[site].empty()) continue;
            for (int c = 0; c < 4; ++c) {
                if (!r[site][c]) continue;
                const int node = color.root(c*n+site);
                if (!active[node]) continue;
                if (label[node] < 0) {
                    label[node] = static_cast<int>(candidates.size());
                    const int root = joint.root(node);
                    if (group[root] < 0) {
                        group[root] = static_cast<int>(components.size());
                        components.emplace_back();
                    }
                    components[group[root]][c].push_back(label[node]);
                    auto& s = candidates.emplace_back();
                    s.node = node;
                }
                auto& s = candidates[label[node]];
                for (const auto& entry : at[site]) {
                    s.mass[entry.member][entry.window] += entry.weight*r[site][c];
                    s.window[entry.member] |= 1u << entry.window;
                }
            }
        }

        // In a connected component of the corner hypergraph, any sum of
        // corner rows has the same parity in every color. Thus all four
        // single-color endpoints of a four-window witness lie in one component.
        std::vector<bool> useful(components.size());
        for (std::size_t j = 0; j < components.size(); ++j) {
            const auto& item = components[j];
            std::array<std::array<unsigned, members>, 4> possible{};
            for (int c = 0; c < 4; ++c) {
                for (const int i : item[c]) {
                    for (int m = 0; m < members; ++m) possible[c][m] |= candidates[i].window[m];
                }
            }
            for (int m = 0; m < members; ++m) {
                if (possible[0][m] && possible[1][m] && possible[2][m] && possible[3][m] &&
                    (possible[0][m] | possible[1][m] | possible[2][m] | possible[3][m]) == 15) {
                    useful[j] = true;
                    break;
                }
            }
        }
        if (std::count(useful.begin(), useful.end(), true) == 0) return {};
        Relations rel(4*n);
        for (const auto& edge : rows) {
            const int label = group[joint.root(edge[0])];
            if (label >= 0 && useful[label]) rel.add(Sparse(edge.begin(), edge.end()));
        }
        std::vector<unsigned> support(4*n);
        Mass answer{};
        for (std::size_t j = 0; j < components.size(); ++j) {
            if (!useful[j]) continue;
            auto& item = components[j];
            for (int c = 0; c < 4; ++c) {
                for (const int i : item[c]) {
                    auto& s = candidates[i];
                    s.signature = rel.signature(s.node);
                    for (const int k : s.signature) {
                        s.hash ^= hash_var(k);
                        support[k] |= 1u << c;
                    }
                }
            }
            for (int c = 0; c < 4; ++c) {
                auto& one = item[c];
                const auto stop = std::remove_if(one.begin(), one.end(), [&](int i) {
                    for (const int k : candidates[i].signature) {
                        if ((support[k] & ~(1u << c)) == 0) return true;
                    }
                    return false;
                });
                one.erase(stop, one.end());
            }
            pair_sum(candidates, item, answer);
        }
        for (auto& x : answer) x /= 24;
        return answer;
    }

private:
    struct Source {
        std::array<std::array<double,4>, members> mass{};
        std::array<unsigned, members> window{};
        Sparse signature;
        int node = -1;
        Word hash = 0;
    };
    const Geometry& g;
    std::vector<std::vector<magnetic_probe::WindowEntry>> at;

    static bool pair_possible(const Source& a, const Source& b) {
        for (int m = 0; m < members; ++m) {
            if (a.window[m] && b.window[m] && !std::has_single_bit(a.window[m] | b.window[m])) return true;
        }
        return false;
    }

    static void pair_sum(const std::vector<Source>& s, const std::array<std::vector<int>,4>& groups, Mass& mass) {
        for (const auto& group : groups) if (group.empty()) return;
        std::unordered_multimap<Word, std::pair<int,int>> pairs;
        for (const int a : groups[0]) {
            for (const int b : groups[1]) {
                if (pair_possible(s[a],s[b])) pairs.emplace(s[a].hash ^ s[b].hash, std::pair{a,b});
            }
        }
        for (const int c : groups[2]) {
            for (const int d : groups[3]) {
                const auto [first,last] = pairs.equal_range(s[c].hash ^ s[d].hash);
                if (first == last || !pair_possible(s[c], s[d])) continue;
                const auto right = difference(s[c].signature,s[d].signature);
                for (auto it = first; it != last; ++it) {
                    const auto [a,b] = it->second;
                    if (right != difference(s[a].signature,s[b].signature)) continue;
                    for (int m = 0; m < members; ++m) {
                        if ((s[a].window[m] | s[b].window[m] | s[c].window[m] | s[d].window[m]) != 15) continue;
                        const auto& aa = s[a].mass[m];
                        const auto& bb = s[b].mass[m];
                        const auto& cc = s[c].mass[m];
                        const auto& dd = s[d].mass[m];
                        for (int i = 0; i < 4; ++i) {
                            for (int j = 0; j < 4; ++j) {
                                if (i == j || aa[i] == 0 || bb[j] == 0) continue;
                                const unsigned u = 15 ^ (1u << i) ^ (1u << j);
                                const int k = std::countr_zero(u), l = std::countr_zero(u & (u-1));
                                mass[m] += aa[i]*bb[j]*(cc[k]*dd[l]+cc[l]*dd[k]);
                            }
                        }
                    }
                }
            }
        }
    }
};

} // namespace magnetic_extension

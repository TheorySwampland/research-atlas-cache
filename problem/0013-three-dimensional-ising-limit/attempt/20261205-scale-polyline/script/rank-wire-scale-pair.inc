    struct PairView {
        using Keyed = std::pair<Word, int>;
        std::vector<Keyed> a, b;
        struct Range { std::size_t alo, ahi, blo, bhi; };
        std::vector<Range> ranges;
        std::size_t count = 0;

        PairView(int ca, int cb, const std::vector<Source>& s, const std::array<std::vector<int>, 4>& groups) {
            const unsigned mask = (1u << ca) | (1u << cb);
            a.reserve(groups[ca].size());
            b.reserve(groups[cb].size());
            for (const int i : groups[ca]) a.emplace_back(s[i].pair_key[mask], i);
            for (const int i : groups[cb]) b.emplace_back(s[i].pair_key[mask], i);
            std::sort(a.begin(), a.end());
            std::sort(b.begin(), b.end());
            std::size_t i = 0, j = 0;
            while (i < a.size() && j < b.size()) {
                if (a[i].first < b[j].first) {
                    ++i;
                } else if (a[i].first > b[j].first) {
                    ++j;
                } else {
                    std::size_t hi = i+1, hj = j+1;
                    while (hi < a.size() && a[hi].first == a[i].first) ++hi;
                    while (hj < b.size() && b[hj].first == b[j].first) ++hj;
                    ranges.push_back({i, hi, j, hj});
                    count += (hi-i)*(hj-j);
                    i = hi;
                    j = hj;
                }
            }
        }

        template<class F> void each(F use) const {
            for (const auto [alo, ahi, blo, bhi] : ranges) {
                for (std::size_t i = alo; i < ahi; ++i) {
                    for (std::size_t j = blo; j < bhi; ++j) use(a[i].second, b[j].second);
                }
            }
        }
    };

    static unsigned pair_orbits(const Source& a, const Source& b) {
        unsigned same_only = 0;
        for (int w = 0; w < 4; ++w) same_only |= a.only[w] & b.only[w];
        return (a.occupied & b.occupied) & ~same_only;
    }

    static void mark_signature_classes(std::vector<Source>& s, std::array<std::vector<int>,4>& groups,
                                      const std::vector<unsigned>& support) {
        for (auto& group : groups) {
            std::sort(group.begin(), group.end(), [&](int a, int b) {
                if (s[a].hash != s[b].hash) return s[a].hash < s[b].hash;
                return s[a].signature < s[b].signature;
            });
            std::size_t n = 0;
            for (const int i : group) {
                if (n && s[group[n-1]].signature == s[i].signature) {
                    auto& representative = s[group[n-1]];
                    for (int m = 0; m < members; ++m) {
                        representative.window[m] |= s[i].window[m];
                        for (int w = 0; w < 4; ++w) representative.mass[m][w] += s[i].mass[m][w];
                    }
                } else {
                    group[n++] = i;
                }
            }
            group.resize(n);
            for (const int i : group) {
                auto& a = s[i];
                for (const int k : a.signature) {
                    if (std::popcount(support[k]) == 2) a.pair_key[support[k]] ^= hash_var(k);
                }
                for (int m = 0; m < members; ++m) {
                    const unsigned mask = a.window[m];
                    if (!mask) continue;
                    a.occupied |= 1u << m;
                    if (std::has_single_bit(mask)) a.only[std::countr_zero(mask)] |= 1u << m;
                }
            }
        }
    }

    static void pair_sum(const std::vector<Source>& s, const std::array<std::vector<int>,4>& groups, Mass& mass) {
        for (const auto& group : groups) if (group.empty()) return;
        const std::array<PairView, 6> views{
            PairView(0, 1, s, groups), PairView(2, 3, s, groups),
            PairView(0, 2, s, groups), PairView(1, 3, s, groups),
            PairView(0, 3, s, groups), PairView(1, 2, s, groups),
        };
        int left = 0, right = 1;
        for (int i = 2; i < 6; i += 2) {
            if (views[i].count+views[i+1].count < views[left].count+views[right].count) {
                left = i;
                right = i+1;
            }
        }
        if (views[right].count < views[left].count) std::swap(left, right);
        if (!views[left].count || !views[right].count) return;
        struct Pair {
            Word hash;
            int a, b, next;
            unsigned orbits;
        };
        // Flat bucket chains avoid a heap allocation for each candidate pair.
        const auto capacity = std::bit_ceil(views[left].count+1);
        std::vector<int> head(capacity, -1);
        std::vector<Pair> pairs;
        pairs.reserve(views[left].count);
        const auto bucket = [&](Word key) { return key & (capacity-1); };
        views[left].each([&](int a, int b) {
            const unsigned orbits = pair_orbits(s[a], s[b]);
            if (!orbits) return;
            const Word hash = s[a].hash ^ s[b].hash;
            const auto i = bucket(hash);
            pairs.push_back({hash, a, b, head[i], orbits});
            head[i] = static_cast<int>(pairs.size()-1);
        });
        views[right].each([&](int c, int d) {
            const unsigned right_orbits = pair_orbits(s[c], s[d]);
            if (!right_orbits) return;
            const Word key = s[c].hash ^ s[d].hash;
            for (int i = head[bucket(key)]; i >= 0; i = pairs[i].next) {
                const auto& [hash, a, b, next, left_orbits] = pairs[i];
                unsigned candidates = right_orbits & left_orbits;
                if (!candidates || hash != key) continue;
                if (difference(s[a].signature, s[b].signature) != difference(s[c].signature, s[d].signature)) continue;
                while (candidates) {
                    const int m = std::countr_zero(candidates);
                    candidates &= candidates-1;
                    if ((s[a].window[m] | s[b].window[m] | s[c].window[m] | s[d].window[m]) != 15) continue;
                    mass[m] += 24*corner_source::permanent(s[a].mass[m], s[b].mass[m], s[c].mass[m], s[d].mass[m]);
                }
            }
        });
    }

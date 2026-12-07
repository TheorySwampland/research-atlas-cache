// Decompose the eligible core rows into a direct sum before exact CFTP.
// Each dependent input yields one fundamental circuit; the resulting
// circuits span every linear dependence since each owns one nonbasis row.
template<unsigned words> class CoreCircuits {
public:
    explicit CoreCircuits(const std::vector<LocalEdge<words>>& local)
        : component(local.size()) {
        constexpr int max_core_edges = 4*3*3*4*4;
        constexpr int payload_words = (max_core_edges+63)/64;
        using Payload = Row<payload_words>;
        if (local.size() > max_core_edges) throw std::logic_error("unexpected number of width-four color edges");

        std::array<Row<words>, words*64> pivots{};
        std::array<Payload, words*64> provenance{};
        std::array<bool, words*64> exists{};
        Dsu connected(static_cast<int>(local.size()));
        for (int i = 0; i < static_cast<int>(local.size()); ++i) {
            auto row = local[i].relation;
            Payload use{};
            use[i/64] = Word{1} << (i%64);
            unsigned lead = leading<words>(row);
            while (lead < words*64 && exists[lead]) {
                for (unsigned k = lead/64; k < words; ++k) row[k] ^= pivots[lead][k];
                for (unsigned k = 0; k < payload_words; ++k) use[k] ^= provenance[lead][k];
                lead = leading<words>(row);
            }
            if (lead < words*64) {
                pivots[lead] = row;
                provenance[lead] = use;
                exists[lead] = true;
                continue;
            }
            for (int w = 0; w < payload_words; ++w) {
                for (Word bits = use[w]; bits; bits &= bits-1) {
                    connected.join(i, w*64 + std::countr_zero(bits));
                }
            }
        }
        std::vector<int> group(local.size(), -1);
        for (int i = 0; i < static_cast<int>(local.size()); ++i) {
            const int root = connected.root(i);
            if (group[root] < 0) {
                group[root] = static_cast<int>(members.size());
                members.emplace_back();
            }
            component[i] = group[root];
            members[component[i]].push_back(i);
        }
    }

    const std::vector<int>& group(int i) const { return members[component[i]]; }

private:
    std::vector<int> component;
    std::vector<std::vector<int>> members;
};

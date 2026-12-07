class StarPortMixed {
public:
    explicit StarPortMixed(std::uint64_t seed) : seed_(seed) {}

    void write(std::ostream& out, int side, int chain, int sample,
               const std::vector<StarPortPassive>& passives, const std::vector<StarPortSeam>& seam) const {
        const auto bundles = count_bundles(seam);
        const auto cycles = select_cycles(passives.size(), bundles);
        std::array<std::string, repetitions> independent_profiles, cycle_profiles;
        std::array<int, repetitions> overrides{};
        for (int rep = 0; rep < repetitions; ++rep) {
            std::mt19937_64 rng_edges(key(sample, rep, 0)), rng_cycles(key(sample, rep, 1));
            Forest independent(passives.size());
            independent.reset();
            for (const auto& bundle : bundles)
                if (uniform(rng_edges) < bundle.probability) independent.join(bundle.a, bundle.b);
            independent_profiles[rep] = profile(passives, independent);
            Forest cycle_graph = independent;
            for (const auto& cycle : cycles) {
                double all_open = 1;
                for (const auto edge : cycle) all_open *= bundles[edge].probability;
                if (uniform(rng_cycles) >= all_open / (1 + all_open)) continue;
                ++overrides[rep];
                for (const auto edge : cycle) cycle_graph.join(bundles[edge].a, bundles[edge].b);
            }
            cycle_profiles[rep] = overrides[rep] ? profile(passives, cycle_graph) : independent_profiles[rep];
        }
        out << "{\"side\":" << side << ",\"chain\":" << chain << ",\"sample\":" << sample
            << ",\"shadow_seed\":\"" << seed_ << "\",\"passive_bundles\":" << bundles.size()
            << ",\"cycle_blocks\":" << cycles.size() << ",\"cycle_overrides\":";
        write_array(out, overrides);
        out << ",\"independent\":";
        write_array(out, independent_profiles);
        out << ",\"cycle\":";
        write_array(out, cycle_profiles);
        out << "}\n";
    }

private:
    static constexpr int repetitions = 4;
    static constexpr int max_center_degree = 24;

    struct Bundle {
        int a, b, count;
        double probability = 0;

        int other(int vertex) const { return vertex == a ? b : a; }
    };

    struct Component {
        int mass = 0;
        std::array<int, 8> contact{};
    };

    static std::uint64_t pair_key(int a, int b) {
        return (static_cast<std::uint64_t>(std::min(a, b)) << 32) | static_cast<std::uint64_t>(std::max(a, b));
    }

    static std::vector<Bundle> count_bundles(const std::vector<StarPortSeam>& seam) {
        std::unordered_map<std::uint64_t, std::size_t> indexed;
        indexed.reserve(seam.size());
        std::vector<Bundle> bundles;
        for (const auto& edge : seam) {
            if (edge.second_passive < 0) continue;
            const int a = edge.passive, b = edge.second_passive;
            const auto [found, inserted] = indexed.try_emplace(pair_key(a, b), bundles.size());
            if (inserted) bundles.push_back({a, b, 0});
            ++bundles[found->second].count;
        }
        for (auto& bundle : bundles) {
            const double closed = std::pow(2.0 / 3.0, bundle.count);
            bundle.probability = (1 - closed) / (1 + closed);
        }
        return bundles;
    }

    static std::vector<std::array<int, 4>> select_cycles(std::size_t vertices, const std::vector<Bundle>& bundles) {
        std::vector<std::vector<int>> incident(vertices);
        for (std::size_t edge = 0; edge < bundles.size(); ++edge) {
            incident[bundles[edge].a].push_back(edge);
            incident[bundles[edge].b].push_back(edge);
        }
        std::vector<bool> used(bundles.size());
        std::unordered_map<std::uint64_t, std::pair<int, int>> first_wedge;
        std::vector<std::array<int, 4>> cycles;
        for (std::size_t vertex = 0; vertex < vertices; ++vertex) {
            const auto& edges = incident[vertex];
            if (edges.size() > max_center_degree) continue;
            for (std::size_t i = 0; i < edges.size(); ++i) {
                const int a = edges[i];
                for (std::size_t j = i + 1; j < edges.size(); ++j) {
                    const int b = edges[j];
                    if (used[a] || used[b]) continue;
                    const auto k = pair_key(bundles[a].other(vertex), bundles[b].other(vertex));
                    const auto [prior, inserted] = first_wedge.try_emplace(k, a, b);
                    if (inserted) continue;
                    const auto [c, d] = prior->second;
                    if (used[c] || used[d]) {
                        prior->second = {a, b};
                        continue;
                    }
                    cycles.push_back({a, b, c, d});
                    for (const auto edge : cycles.back()) used[edge] = true;
                    first_wedge.erase(prior);
                }
            }
        }
        return cycles;
    }

    template<class Value, std::size_t N>
    static void write_array(std::ostream& out, const std::array<Value, N>& values) {
        out << '[' << values.front();
        for (std::size_t i = 1; i < N; ++i) out << ',' << values[i];
        out << ']';
    }

    static std::string profile(const std::vector<StarPortPassive>& passives, const Forest& partition) {
        std::vector<Component> components(passives.size());
        for (std::size_t i = 0; i < passives.size(); ++i) {
            auto& component = components[partition.root_read_only(i)];
            component.mass += passives[i].mass;
            for (int j = 0; j < 8; ++j) component.contact[j] += passives[i].contact[j];
        }
        std::map<std::array<int, 8>, StarPortProfile> multi;
        std::map<std::pair<int, int>, StarPortProfile> pendants;
        for (const auto& component : components) {
            const auto first = std::find_if(component.contact.begin(), component.contact.end(),
                                            [](int n) { return n > 0; });
            if (first == component.contact.end()) continue;
            const auto second = std::find_if(first + 1, component.contact.end(), [](int n) { return n > 0; });
            if (second == component.contact.end()) {
                pendants[{first - component.contact.begin(), *first}].add(component.mass);
            } else {
                multi[component.contact].add(component.mass);
            }
        }
        std::ostringstream out;
        out << "{\"multi\":[";
        bool first = true;
        for (const auto& [counts, aggregate] : multi) {
            if (!first) out << ',';
            first = false;
            out << '[';
            write_array(out, counts);
            out << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out << "],\"pendant\":[";
        first = true;
        for (const auto& [key, aggregate] : pendants) {
            if (!first) out << ',';
            first = false;
            const auto& [terminal, multiplicity] = key;
            out << '[' << terminal << ',' << multiplicity << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out << "]}";
        return out.str();
    }

    static std::uint64_t mix(std::uint64_t value) {
        value += 0x9e3779b97f4a7c15ULL;
        value = (value ^ (value >> 30)) * 0xbf58476d1ce4e5b9ULL;
        value = (value ^ (value >> 27)) * 0x94d049bb133111ebULL;
        return value ^ (value >> 31);
    }

    std::uint64_t key(int sample, int rep, int stream) const {
        const auto index = (static_cast<std::uint64_t>(sample) * repetitions + rep) * 2 + stream;
        return mix(seed_ ^ mix(index));
    }

    static double uniform(std::mt19937_64& rng) { return (rng() >> 11) * 0x1p-53; }

    std::uint64_t seed_;
};

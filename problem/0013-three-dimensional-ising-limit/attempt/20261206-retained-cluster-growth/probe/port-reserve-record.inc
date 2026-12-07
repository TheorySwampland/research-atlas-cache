class PortReserveProbe {
public:
    static constexpr int capacity = 32;
    static constexpr int repetitions = 2;

    PortReserveProbe(int side, std::ostream& out) : side_(side), half_(side / 2), out_(out) {
        for (auto& labels : labels_) labels.resize(side * side * side, -1);
    }

    template<class Locate>
    void begin_parent(int parent, Locate passive_at) {
        boundary_.clear();
        const std::array offset{(parent & 4) ? half_ : 0, (parent & 2) ? half_ : 0, (parent & 1) ? half_ : 0};
        for (int axis = 0; axis < 3; ++axis) {
            const int u = (axis + 1) % 3, v = (axis + 2) % 3;
            std::array<int, 3> xyz{};
            xyz[axis] = offset[axis] ? half_ : half_ - 1;
            for (xyz[u] = offset[u]; xyz[u] < offset[u] + half_; ++xyz[u]) {
                for (xyz[v] = offset[v]; xyz[v] < offset[v] + half_; ++xyz[v]) {
                    const int site = (xyz[0] * side_ + xyz[1]) * side_ + xyz[2];
                    const int passive = passive_at(site);
                    if (passive >= 0) boundary_.push_back({site, passive});
                }
            }
        }
    }

    void start_site_scan(std::size_t passives) {
        minimum_.assign(passives, std::numeric_limits<int>::max());
    }

    void observe_site(int passive, int site) { minimum_[passive] = std::min(minimum_[passive], site); }

    void capture(int parent, int rep, const std::vector<StarPortPassive>& passives, const Forest& background) {
        std::vector<Gate> groups(passives.size());
        for (std::size_t i = 0; i < passives.size(); ++i) {
            auto& group = groups[background.root_read_only(i)];
            const auto& passive = passives[i];
            group.mass += passive.mass;
            group.minimum = std::min(group.minimum, minimum_[i]);
            for (int j = 0; j < 8; ++j) group.contact[j] += passive.contact[j];
            if (minimum_[i] == std::numeric_limits<int>::max())
                throw std::runtime_error("a retained-port candidate has no native constituent site");
        }
        std::vector<int> candidates;
        std::vector<bool> seen(passives.size());
        for (const auto& [site, passive] : boundary_) {
            const int group = background.root_read_only(passive);
            if (!seen[group]) {
                candidates.push_back(group);
                seen[group] = true;
            }
        }
        const auto order = [&](int left, int right) {
            const auto& a = groups[left];
            const auto& b = groups[right];
            if (a.mass != b.mass) return a.mass > b.mass;
            return a.minimum < b.minimum;
        };
        const auto kept = std::min<std::size_t>(capacity, candidates.size());
        std::partial_sort(candidates.begin(), candidates.begin() + kept, candidates.end(), order);

        auto& selected = gates_[rep][parent];
        selected.clear();
        std::vector<int> group_id(passives.size(), -1);
        for (std::size_t rank = 0; rank < kept; ++rank) {
            const int group = candidates[rank];
            group_id[group] = 64 + capacity * parent + rank;
            selected.push_back(groups[group]);
        }
        for (const auto& [site, passive] : boundary_)
            labels_[rep][site] = group_id[background.root_read_only(passive)];
    }

    void outer(const std::vector<Bond>& seam, const std::vector<std::int8_t>& terminals) {
        for (int rep = 0; rep < repetitions; ++rep) {
            auto& contacts = outer_[rep];
            contacts.clear();
            for (const auto& [a, b] : seam) {
                const int first = terminals[a] >= 0 ? terminals[a] : labels_[rep][a];
                const int second = terminals[b] >= 0 ? terminals[b] : labels_[rep][b];
                if (first >= 0 && second >= 0) ++contacts[{std::min(first, second), std::max(first, second)}];
            }
        }
    }

    void write(int side, int chain, int sample) {
        out_ << "{\"side\":" << side << ",\"chain\":" << chain << ",\"sample\":" << sample << ",\"shadows\":[";
        for (int rep = 0; rep < repetitions; ++rep) {
            if (rep) out_ << ',';
            out_ << "{\"gates\":[";
            for (int parent = 0; parent < 8; ++parent) {
                if (parent) out_ << ',';
                out_ << '[';
                bool first = true;
                for (const auto& gate : gates_[rep][parent]) {
                    if (!first) out_ << ',';
                    first = false;
                    out_ << '[' << gate.mass << ",[";
                    for (int i = 0; i < 8; ++i) {
                        if (i) out_ << ',';
                        out_ << gate.contact[i];
                    }
                    out_ << "]]";
                }
                out_ << ']';
            }
            out_ << "],\"outer\":[";
            bool first = true;
            for (const auto& [edge, count] : outer_[rep]) {
                if (!first) out_ << ',';
                first = false;
                out_ << '[' << edge.first << ',' << edge.second << ',' << count << ']';
            }
            out_ << "]}";
        }
        out_ << "]}\n";
    }

private:
    struct Gate {
        int mass = 0;
        int minimum = std::numeric_limits<int>::max();
        std::array<int, 8> contact{};
    };

    int side_, half_;
    std::ostream& out_;
    std::vector<std::pair<int, int>> boundary_;
    std::vector<int> minimum_;
    std::array<std::vector<std::int16_t>, repetitions> labels_;
    std::array<std::array<std::vector<Gate>, 8>, repetitions> gates_;
    std::array<std::map<Bond, int>, repetitions> outer_;
};

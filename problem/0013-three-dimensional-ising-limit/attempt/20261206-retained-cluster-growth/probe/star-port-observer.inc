struct StarPortSeam {
    int first = -1;
    int second = -1;
    int passive = -1;
    int second_passive = -1;
};

struct StarPortPassive {
    int octant;
    int mass;
    std::array<int, 8> contact{};
    std::array<bool, 8> opened{};
};

struct StarPortBackground {
    int mass = 0;
    std::array<int, 8> contact{};
    std::array<bool, 8> opened{};
};

struct StarPortProfile {
    int count = 0;
    int mass = 0;

    void add(int cluster_mass) {
        ++count;
        mass += cluster_mass;
    }
};

#ifdef FK_STAR_PORT_MIXED
#include "star-port-mixed.inc"
#endif

constexpr std::array star_port_pairs{
    Bond{0, 1}, Bond{0, 2}, Bond{0, 4}, Bond{1, 3}, Bond{1, 5}, Bond{2, 3},
    Bond{2, 6}, Bond{3, 7}, Bond{4, 5}, Bond{4, 6}, Bond{5, 7}, Bond{6, 7},
};

class StarPortProbe {
public:
    StarPortProbe(int side, int chain, std::ostream& records, std::ostream& audit)
        : side_(side), area_(side * side), volume_(side * area_), chain_(chain),
          records_(records), audit_(audit), native_direct_(8), native_star_(8), background_(0) {}

#ifdef FK_STAR_PORT_MIXED
    void set_shadow_seed(std::uint64_t seed) { mixed_ = StarPortMixed(seed); }
    void set_base_output(std::ostream& output) { base_records_ = &output; }
#endif

    void capture(const Forest& native, const std::vector<Bond>& edges) {
        masses_.fill(0);
        sites_.fill(-1);
        direct_.fill(0);
        opened_direct_.fill(0);
        passives_.clear();
        seam_.assign(edges.size(), {});
        native_direct_.reset();
        native_star_.reset();
        std::array<int, 8> roots{};
        // The first encountered site of a component is its least linear site.
        for (int site = 0; site < volume_; ++site) {
            const int slot = octant(site);
            const int root = native.root_read_only(site);
            const int mass = native.mass(root);
            if (mass > masses_[slot]) {
                masses_[slot] = mass;
                sites_[slot] = site;
                roots[slot] = root;
            }
        }

        std::unordered_map<int, int> passive_ids;
        passive_ids.reserve(edges.size());
        auto passive_id = [&](int id, int slot) {
            const auto [mapped, inserted] = passive_ids.try_emplace(id, passives_.size());
            if (inserted) passives_.push_back({slot, native.mass(id)});
            return mapped->second;
        };
        std::array<int, 12> face_sites{};
        for (std::size_t index = 0; index < edges.size(); ++index) {
            const auto [a, b] = edges[index];
            const int left = octant(a), right = octant(b);
            const int face = pair_index(left, right);
            ++face_sites[face];
            const int root_a = native.root_read_only(a), root_b = native.root_read_only(b);
            if (octant(root_a) != left || octant(root_b) != right)
                throw std::runtime_error("the unopened root seam already joins native octants");
            const bool active_a = root_a == roots[left], active_b = root_b == roots[right];
            if (active_a && active_b) {
                ++direct_[face];
                seam_[index] = {left, right, -1};
            } else if (active_a || active_b) {
                const int active_octant = active_a ? left : right;
                const int passive_octant = active_a ? right : left;
                const int passive = passive_id(active_a ? root_b : root_a, passive_octant);
                ++passives_[passive].contact[active_octant];
                seam_[index] = {active_octant, -1, passive};
            } else {
                seam_[index] = {-1, -1, passive_id(root_a, left), passive_id(root_b, right)};
            }
        }
        background_ = Forest(passives_.size());
        background_.reset();
        for (const int count : face_sites)
            if (count != area_ / 4)
                throw std::runtime_error("a native root face has the wrong number of seam sites");
    }

    void observe_open(std::size_t index) {
        const auto [first, second, passive, second_passive] = seam_[index];
        if (second >= 0) {
            ++opened_direct_[pair_index(first, second)];
            native_direct_.join(first, second);
            native_star_.join(first, second);
        } else if (second_passive >= 0) {
            background_.join(passive, second_passive);
        } else {
            passives_[passive].opened[first] = true;
        }
    }

    void finish(const Forest& native, const std::array<int, 2>& native_open) {
#ifdef FK_STAR_PORT_MIXED
        mixed_.write(records_, side_, chain_, sample_, passives_, seam_);
        if (base_records_) write_base(*base_records_, native, native_open);
#else
        write_base(records_, native, native_open);
#endif
        ++sample_;
        audit_ << native_open[0] << ',' << native_open[1];
        native.write(audit_);
        audit_ << '\n';
    }

private:
    void write_base(std::ostream& out, const Forest& native, const std::array<int, 2>& native_open) {
        std::map<std::pair<int, std::array<int, 8>>, StarPortProfile> profiles;
        std::map<std::pair<int, int>, StarPortProfile> pendants;
        std::array<int, 8> star_masses = masses_;
        for (const auto& passive : passives_) {
            const auto degree = std::count_if(passive.contact.begin(), passive.contact.end(),
                                              [](int count) { return count > 0; });
            if (degree == 1) {
                const auto contact = std::find_if(passive.contact.begin(), passive.contact.end(),
                                                  [](int count) { return count > 0; });
                const int terminal = contact - passive.contact.begin();
                pendants[{terminal, *contact}].add(passive.mass);
            } else if (degree > 1) {
                profiles[{passive.octant, passive.contact}].add(passive.mass);
            }
            const auto first = std::find(passive.opened.begin(), passive.opened.end(), true);
            if (first == passive.opened.end()) continue;
            star_masses[first - passive.opened.begin()] += passive.mass;
            for (auto next = first + 1; next != passive.opened.end(); ++next)
                if (*next) native_star_.join(first - passive.opened.begin(), next - passive.opened.begin());
        }
        std::array<int, 8> direct_labels{}, star_labels{}, all_labels{};
        for (int i = 0; i < 8; ++i) {
            direct_labels[i] = native_direct_.root_read_only(i);
            star_labels[i] = native_star_.root_read_only(i);
            all_labels[i] = native.root_read_only(sites_[i]);
        }
        std::vector<StarPortBackground> components(passives_.size());
        for (std::size_t id = 0; id < passives_.size(); ++id) {
            const auto& passive = passives_[id];
            auto& component = components[background_.root_read_only(id)];
            component.mass += passive.mass;
            for (int i = 0; i < 8; ++i) {
                component.contact[i] += passive.contact[i];
                component.opened[i] = component.opened[i] || passive.opened[i];
            }
        }
        std::map<std::array<int, 8>, StarPortProfile> background_multi;
        std::map<std::pair<int, int>, StarPortProfile> background_pendants;
        Forest background_graph = native_direct_;
        std::array<int, 8> background_masses = masses_;
        for (const auto& component : components) {
            const auto degree = std::count_if(component.contact.begin(), component.contact.end(),
                                              [](int count) { return count > 0; });
            if (degree == 1) {
                const auto contact = std::find_if(component.contact.begin(), component.contact.end(),
                                                  [](int count) { return count > 0; });
                background_pendants[{contact - component.contact.begin(), *contact}].add(component.mass);
            } else if (degree > 1) {
                background_multi[component.contact].add(component.mass);
            }
            const auto first = std::find(component.opened.begin(), component.opened.end(), true);
            if (first == component.opened.end()) continue;
            background_masses[first - component.opened.begin()] += component.mass;
            for (auto next = first + 1; next != component.opened.end(); ++next)
                if (*next) background_graph.join(first - component.opened.begin(), next - component.opened.begin());
        }
        int native_background_largest = 0;
        for (int i = 0; i < 8; ++i) {
            const int label = background_graph.root_read_only(i);
            int mass = 0;
            for (int j = 0; j < 8; ++j) {
                const bool connected = label == background_graph.root_read_only(j);
                if (connected != (all_labels[i] == all_labels[j]))
                    throw std::runtime_error("background contraction did not reproduce native terminal connectivity");
                if (connected) mass += background_masses[j];
            }
            if (mass != native.mass(all_labels[i]))
                throw std::runtime_error("background contraction did not reproduce native terminal mass");
            native_background_largest = std::max(native_background_largest, mass);
        }
        int native_final_largest = 0;
        for (int site = 0; site < volume_; ++site)
            if (native.is_root(site))
                native_final_largest = std::max(native_final_largest, native.mass(site));

        out << "{\"side\":" << side_ << ",\"chain\":" << chain_ << ",\"sample\":" << sample_
            << ",\"masses\":";
        write_array(out, masses_);
        out << ",\"active_sites\":";
        write_array(out, sites_);
        out << ",\"direct\":";
        write_array(out, direct_);
        out << ",\"direct_open\":";
        write_array(out, opened_direct_);
        out << ",\"passive\":[";
        bool first = true;
        for (const auto& [profile, aggregate] : profiles) {
            if (!first) out << ',';
            first = false;
            const auto& [slot, contact] = profile;
            out << '[' << slot << ',';
            write_array(out, contact);
            out << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out << "],\"pendant\":[";
        write_pendants(out, pendants);
        out << "],\"background\":{\"multi\":[";
        first = true;
        for (const auto& [profile, aggregate] : background_multi) {
            if (!first) out << ',';
            first = false;
            out << '[';
            write_array(out, profile);
            out << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out << "],\"pendant\":[";
        write_pendants(out, background_pendants);
        out << "]},\"native_open_direct\":" << largest_mass(direct_labels, masses_)
            << ",\"native_open_star\":" << largest_mass(star_labels, masses_)
            << ",\"native_open_all\":" << largest_mass(all_labels, masses_)
            << ",\"native_open_star_mass\":" << largest_mass(star_labels, star_masses)
            << ",\"native_open_background_mass\":" << native_background_largest
            << ",\"native_open_root\":" << native_open[1]
            << ",\"native_final_largest\":" << native_final_largest << "}\n";
    }

    int octant(int site) const {
        const int half = side_ / 2;
        return 4 * (site / area_ >= half) + 2 * ((site / side_) % side_ >= half) + (site % side_ >= half);
    }

    static int pair_index(int left, int right) {
        const auto pair = std::find(star_port_pairs.begin(), star_port_pairs.end(), Bond{left, right});
        if (pair == star_port_pairs.end())
            throw std::runtime_error("native root seam edge does not cross one octant face");
        return pair - star_port_pairs.begin();
    }

    static int largest_mass(const std::array<int, 8>& labels, const std::array<int, 8>& masses) {
        int largest = 0;
        for (int i = 0; i < 8; ++i) {
            int sum = 0;
            for (int j = 0; j < 8; ++j)
                if (labels[j] == labels[i]) sum += masses[j];
            largest = std::max(largest, sum);
        }
        return largest;
    }

    template<std::size_t N>
    static void write_array(std::ostream& output, const std::array<int, N>& values) {
        output << '[' << values.front();
        for (std::size_t i = 1; i < N; ++i) output << ',' << values[i];
        output << ']';
    }

    static void write_pendants(std::ostream& output,
                               const std::map<std::pair<int, int>, StarPortProfile>& pendants) {
        bool first = true;
        for (const auto& [profile, aggregate] : pendants) {
            if (!first) output << ',';
            first = false;
            const auto& [terminal, count] = profile;
            output << '[' << terminal << ',' << count << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
    }

    int side_, area_, volume_, chain_, sample_ = 0;
    std::ostream& records_;
    std::ostream& audit_;
    Forest native_direct_, native_star_, background_;
    std::array<int, 8> masses_{}, sites_{};
    std::array<int, 12> direct_{}, opened_direct_{};
    std::vector<StarPortPassive> passives_;
    std::vector<StarPortSeam> seam_;
#ifdef FK_STAR_PORT_MIXED
    StarPortMixed mixed_{0};
    std::ostream* base_records_ = nullptr;
#endif
};

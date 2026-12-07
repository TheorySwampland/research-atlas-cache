#include "star-port-observer.inc"

#ifdef FK_PORT_RESERVE_RECORD
#include "port-reserve-record.inc"
#endif

class TwoPortProbe {
public:
    TwoPortProbe(int side, int chain, std::uint64_t seed, std::ostream& out, std::ostream& audit)
        : side_(side), area_(side * side), half_(side / 2), quarter_(side / 4), chain_(chain), seed_(seed),
          out_(out), audit_(audit), terminal_(side * area_, -1) {}

#ifdef FK_PORT_RESERVE_RECORD
    void set_reserve(PortReserveProbe& reserve) { reserve_ = &reserve; }
#endif

    void before_parent(const Forest& native, const std::vector<Bond>& seam) {
        if (parent_ == 0) {
            out_ << "{\"side\":" << side_ << ",\"chain\":" << chain_ << ",\"sample\":" << sample_
                 << ",\"parents\":[";
        } else {
            out_ << ',';
        }
        std::array<int, 8> mass{}, sites{}, roots{};
        visit_sites(parent_, [&](int site) {
            const int slot = octant(site, quarter_), root = native.root_read_only(site);
            const int size = native.mass(root);
            // Increasing site order fixes the tie in favor of the least site.
            if (size <= mass[slot]) return;
            mass[slot] = size;
            sites[slot] = site;
            roots[slot] = root;
        });
        visit_sites(parent_, [&](int site) {
            const int slot = octant(site, quarter_);
            terminal_[site] = native.root_read_only(site) == roots[slot] ? 8 * parent_ + slot : -1;
        });

        std::array<int, 12> direct{}, total{};
        std::unordered_map<int, int> passive_indices;
        std::vector<StarPortPassive> passives;
        auto passive_index = [&](int root, int slot) {
            const auto [entry, inserted] = passive_indices.try_emplace(root, passives.size());
            if (inserted) passives.push_back({slot, native.mass(root)});
            return entry->second;
        };
        std::unordered_map<PairKey, std::size_t> bundle_indices;
        std::vector<Bundle> bundles;
        for (const auto& [a, b] : seam) {
            const int left = octant(a, quarter_), right = octant(b, quarter_);
            const auto face = std::find(star_port_pairs.begin(), star_port_pairs.end(), Bond{left, right});
            if (face == star_port_pairs.end() || octant(a, half_) != parent_ || octant(b, half_) != parent_)
                throw std::runtime_error("inner seam crosses an unexpected face");
            const auto face_index = face - star_port_pairs.begin();
            ++total[face_index];
            const bool active_a = terminal_[a] >= 0, active_b = terminal_[b] >= 0;
            if (active_a && active_b) {
                ++direct[face_index];
            } else if (active_a) {
                const int passive = passive_index(native.root_read_only(b), right);
                ++passives[passive].contact[left];
            } else if (active_b) {
                const int passive = passive_index(native.root_read_only(a), left);
                ++passives[passive].contact[right];
            } else {
                const int first = passive_index(native.root_read_only(a), left);
                const int second = passive_index(native.root_read_only(b), right);
                const auto key = (static_cast<PairKey>(std::min(first, second)) << 32) |
                                 static_cast<PairKey>(std::max(first, second));
                const auto [entry, inserted] = bundle_indices.try_emplace(key, bundles.size());
                if (inserted) bundles.push_back({first, second});
                ++bundles[entry->second].count;
            }
        }
        for (const int count : total)
            if (count != quarter_ * quarter_)
                throw std::runtime_error("inner face has the wrong count of physical seam sites");
        for (auto& bundle : bundles) {
            const double closed = std::pow(2.0 / 3.0, bundle.count);
            bundle.probability = (1 - closed) / (1 + closed);
        }

#ifdef FK_PORT_RESERVE_RECORD
        reserve_->begin_parent(parent_, [&](int site) {
            if (terminal_[site] >= 0) return -1;
            return passive_index(native.root_read_only(site), octant(site, quarter_));
        });
        reserve_->start_site_scan(passives.size());
        visit_sites(parent_, [&](int site) {
            if (terminal_[site] >= 0) return;
            const auto passive = passive_indices.find(native.root_read_only(site));
            if (passive != passive_indices.end()) reserve_->observe_site(passive->second, site);
        });
#endif

        out_ << "{\"masses\":";
        write_array(mass);
        out_ << ",\"active_sites\":";
        write_array(sites);
        out_ << ",\"direct\":";
        write_array(direct);
        out_ << ",\"independent\":[";
        for (int rep = 0; rep < repetitions; ++rep) {
            if (rep) out_ << ',';
            auto rng = shadow_rng(rep);
            Forest background(passives.size());
            background.reset();
            for (const auto& bundle : bundles) {
                const double u = (rng() >> 11) * 0x1p-53;
                if (u < bundle.probability) background.join(bundle.a, bundle.b);
            }
#ifdef FK_PORT_RESERVE_RECORD
            reserve_->capture(parent_, rep, passives, background);
#endif
            write_profile(passives, background);
        }
        out_ << "]}";
    }

    void after_parent(const Forest& native) {
        int maximum = 0, total = 0;
        visit_sites(parent_, [&](int site) {
            if (!native.is_root(site)) return;
            maximum = std::max(maximum, native.mass(site));
            total += native.mass(site);
        });
        if (total != half_ * half_ * half_)
            throw std::runtime_error("physical inner parent lost sites");
        parent_maxima_.at(parent_++) = maximum;
    }

    void before_root(const std::vector<Bond>& seam) {
        if (parent_ != 8)
            throw std::runtime_error("physical outer seam reached before all inner parents");
#ifdef FK_PORT_RESERVE_RECORD
        reserve_->outer(seam, terminal_);
#endif
        std::map<Bond, int> contacts;
        for (const auto& [a, b] : seam) {
            const int first = terminal_[a], second = terminal_[b];
            if (first >= 0 && second >= 0) ++contacts[{first, second}];
        }
        out_ << "],\"outer\":[";
        bool first = true;
        for (const auto& [edge, count] : contacts) {
            if (!first) out_ << ',';
            first = false;
            out_ << '[' << edge.first << ',' << edge.second << ',' << count << ']';
        }
        out_ << ']';
    }

    void finish(const Forest& native, const std::array<int, 2>& native_open) {
        int root_largest = 0;
        for (int site = 0; site < side_ * area_; ++site)
            if (native.is_root(site)) root_largest = std::max(root_largest, native.mass(site));
        out_ << ",\"native\":{\"parent_maxima\":";
        write_array(parent_maxima_);
        out_ << ",\"root_largest\":" << root_largest << ",\"root_open\":" << native_open[1] << "}}\n";
        audit_ << native_open[0] << ',' << native_open[1];
        native.write(audit_);
        audit_ << '\n';
#ifdef FK_PORT_RESERVE_RECORD
        reserve_->write(side_, chain_, sample_);
#endif
        ++sample_;
        parent_ = 0;
    }

private:
    static constexpr int repetitions = 2;

    struct Bundle {
        int a, b, count = 0;
        double probability = 0;
    };

    int octant(int site, int bit) const {
        return 4 * ((site / area_ & bit) != 0) + 2 * ((site / side_ % side_ & bit) != 0)
             + ((site % side_ & bit) != 0);
    }

    template<class Fn>
    void visit_sites(int parent, Fn visit) const {
        const int x0 = (parent & 4) ? half_ : 0;
        const int y0 = (parent & 2) ? half_ : 0;
        const int z0 = (parent & 1) ? half_ : 0;
        for (int x = x0; x < x0 + half_; ++x)
            for (int y = y0; y < y0 + half_; ++y)
                for (int z = z0; z < z0 + half_; ++z)
                    visit(x * area_ + y * side_ + z);
    }

    std::mt19937_64 shadow_rng(int rep) const {
        std::seed_seq key{
            static_cast<std::uint32_t>(seed_), static_cast<std::uint32_t>(seed_ >> 32),
            static_cast<std::uint32_t>(sample_), static_cast<std::uint32_t>(parent_), static_cast<std::uint32_t>(rep),
        };
        return std::mt19937_64(key);
    }

    template<std::size_t N>
    void write_array(const std::array<int, N>& value) {
        out_ << '[' << value.front();
        for (std::size_t i = 1; i < N; ++i) out_ << ',' << value[i];
        out_ << ']';
    }

    void write_profile(const std::vector<StarPortPassive>& passives, const Forest& background) {
        std::vector<StarPortBackground> components(passives.size());
        for (std::size_t i = 0; i < passives.size(); ++i) {
            auto& component = components[background.root_read_only(i)];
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
        out_ << "{\"multi\":[";
        bool first = true;
        for (const auto& [counts, aggregate] : multi) {
            if (!first) out_ << ',';
            first = false;
            out_ << '[';
            write_array(counts);
            out_ << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out_ << "],\"pendant\":[";
        first = true;
        for (const auto& [key, aggregate] : pendants) {
            if (!first) out_ << ',';
            first = false;
            const auto& [slot, count] = key;
            out_ << '[' << slot << ',' << count << ',' << aggregate.count << ',' << aggregate.mass << ']';
        }
        out_ << "]}";
    }

    int side_, area_, half_, quarter_, chain_, sample_ = 0, parent_ = 0;
    std::uint64_t seed_;
    std::ostream& out_;
    std::ostream& audit_;
    std::vector<std::int8_t> terminal_;
    std::array<int, 8> parent_maxima_{};
#ifdef FK_PORT_RESERVE_RECORD
    PortReserveProbe* reserve_ = nullptr;
#endif
};

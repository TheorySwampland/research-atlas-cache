#include "heavy-paths.inc"
#include "heavy-only.inc"

constexpr std::array contact_bins{"1", "2_3", "4_7", "8_15", "16_31", "32_plus"};

class LayerObserver {
    struct Bundle {
        int contacts = 0;
        std::int64_t potential = 0;
        bool open = false;
    };

    struct ContactBin {
        int selected = 0, open = 0, shadow_open = 0;
        std::int64_t potential = 0, direct = 0, shadow_direct = 0;
        double lower = 0;

        void add(const ContactBin& bin) {
            selected += bin.selected;
            open += bin.open;
            shadow_open += bin.shadow_open;
            potential += bin.potential;
            direct += bin.direct;
            shadow_direct += bin.shadow_direct;
            lower += bin.lower;
        }
    };

    struct HeavyScore {
        double total = 0, largest = 0, sum_parent_largest = 0;

        void include(double score) {
            total += score;
            largest = std::max(largest, score);
        }

        void add_parent(const HeavyScore& parent) {
            total += parent.total;
            largest = std::max(largest, parent.largest);
            sum_parent_largest += parent.largest;
        }
    };

    struct Region {
        int parents = 0, available = 0, open_bonds = 0;
        std::int64_t before = 0, actual_gain = 0, shadow_gain = 0, actual_heavy = 0, shadow_heavy = 0;
        std::array<ContactBin, contact_bins.size()> bins{};
        int largest_omitted_mass = 0;
        double largest_omitted_score = 0, omitted_direct_lower = 0, two_edge_upper = 0, tree_gain = 0;
        HeavyPathGains actual_paths{}, shadow_paths{};
        HeavyScore candidate_score, retained_score;
        std::int64_t actual_heavy_only = 0, shadow_heavy_only = 0;
        HeavyBestPath heavy_best_path;
        std::array<HeavyFace, seam_patch_count> heavy_faces{};
    };

    struct ShadowNode {
        int parent, mass;
        double neighbor_weight = 0;
    };

    struct TreeLink {
        int to, next;
        double probability;
    };

    struct TreeVertex {
        int head = -1, parent = -2;
        double mass = 0, parent_probability = 0;
    };

public:
    LayerObserver(int side, std::uint64_t seed, std::ostream& out, bool audit_omissions,
                  bool audit_paths = false, bool audit_heavy_only = false, bool root_validation = false)
        : side_(side), area_(side * side), volume_(side * area_), out_(out),
          audit_omissions_(audit_omissions), audit_paths_(audit_paths),
          audit_heavy_only_(audit_heavy_only || root_validation), root_validation_(root_validation),
          shadow_rng_(seed), slots_(volume_, -1),
          marked_mass_(audit_omissions || audit_paths || audit_heavy_only_ ? volume_ : 0),
          heavy_face_audit_(audit_heavy_only ? volume_ : 0) {}

    void write_header() const {
        auto& out = out_;
        out << "sample,width,region,parents,before,after,native_second,available,open_bonds,"
            "actual_gain,shadow_gain";
        for (const auto* bin : contact_bins)
            for (const auto* key : {"selected", "open", "shadow_open", "potential",
                                    "direct_lower", "actual_direct", "shadow_direct"})
                out << ',' << key << '_' << bin;
        if (audit_omissions_)
            out << ",largest_omitted_mass,largest_omitted_score,omitted_direct_lower,two_edge_upper,tree_gain";
        if (audit_omissions_ || audit_paths_ || audit_heavy_only_) out << ",actual_heavy,shadow_heavy";
        if (audit_paths_) {
            for (const auto* arm : {"actual", "shadow"})
                for (const auto* name : heavy_path_names) out << ',' << arm << '_' << name;
            for (const auto* group : {"candidate", "retained"})
                for (const auto* field : {"total", "largest", "sum_parent_largest"})
                    out << ',' << group << "_hh_score_" << field;
        }
        if (audit_heavy_only_) {
            out << ",actual_heavy_only,shadow_heavy_only,heavy_best_path";
            if (root_validation_) {
                out << ",heavy_path_mass_half";
            } else {
                for (const auto* name : heavy_threshold_names) out << ",heavy_path_mass_" << name;
                for (int patch = 0; patch < seam_patch_count; ++patch)
                    for (const auto* field : heavy_face_fields) out << ",face_" << patch << '_' << field;
            }
        }
        out << '\n';
    }

    void begin_sample(const Forest& leaf) {
        constexpr int leaf_width = 8;
        const int across = side_ / leaf_width;
        previous_.assign(across * across * across, 0);
        for (int x = 0; x < side_; ++x)
            for (int y = 0; y < side_; ++y) {
                const int base = (x / leaf_width * across + y / leaf_width) * across;
                for (int z = 0; z < side_; ++z) {
                    const int i = x * area_ + y * side_ + z;
                    if (leaf.is_root(i))
                        previous_[base + z / leaf_width] += square(leaf.mass(i));
                }
            }
        ++sample_;
    }

    void begin_layer(int width) {
        width_ = width;
        heavy_cutoff_ = static_cast<int>(std::sqrt(width));
        across_ = side_ / width;
        parent_ = 0;
        current_.assign(across_ * across_ * across_, 0);
        regions_ = {};
    }

    void begin_group(Forest& forest, const Matching& match, const std::vector<PairKey>& selected,
                     const std::vector<double>& weight, const std::vector<Bond>& edges) {
        const int x = parent_ / (across_ * across_);
        const int y = parent_ / across_ % across_;
        const int z = parent_ % across_;
        auto on_boundary = [this](int coordinate) {
            return coordinate == 0 || coordinate + 1 == across_;
        };
        region_ = on_boundary(x) || on_boundary(y) || on_boundary(z);
        group_ = {};
        group_.parents = 1;
        group_.available = match.available;
        const int across_children = 2 * across_;
        for (int dx : {0, 1})
            for (int dy : {0, 1})
                for (int dz : {0, 1}) {
                    const int child = ((2 * x + dx) * across_children + 2 * y + dy)
                                    * across_children + 2 * z + dz;
                    group_.before += previous_[child];
                }

        bundles_.assign(selected.size(), {});
        if (captures_graph()) path_bundles_.assign(selected.size(), {});
        if (audits_heavy_only()) {
            path_contacts_.resize(selected.size());
            if (!root_validation_)
                group_.heavy_faces = heavy_face_audit_.measure(forest, edges, weight, side_, width_, heavy_cutoff_);
        }
        edge_bundles_.assign(match.bond_pair.size(), -1);
        omitted_keys_.clear();
        for (std::size_t i = 0; i < match.bond_pair.size(); ++i) {
            const auto pair = match.bond_pair[i];
            const auto found = std::lower_bound(selected.begin(), selected.end(), pair);
            if (found != selected.end() && *found == pair) {
                const int index = static_cast<int>(found - selected.begin());
                edge_bundles_[i] = index;
                ++bundles_[index].contacts;
            } else if (audit_omissions_ || audit_paths_) {
                omitted_keys_.push_back(pair);
            }
        }
        if (audit_omissions_ || audit_paths_) audit_omitted(forest, weight);
        for (std::size_t i = 0; i < selected.size(); ++i) {
            const int a = static_cast<int>(selected[i] >> 32);
            const int b = static_cast<int>(selected[i] & 0xffffffffULL);
            auto& bundle = bundles_[i];
            if (bundle.contacts <= 0 || !forest.is_root(a) || !forest.is_root(b))
                throw std::runtime_error("selected bundle did not match the reached child roots");
            bundle.potential = twice_product(forest.mass(a), forest.mass(b));
            auto& bin = group_.bins[bin_for(bundle.contacts)];
            const double probability = weight[bundle.contacts];
            ++bin.selected;
            bin.potential += bundle.potential;
            bin.lower += static_cast<double>(bundle.potential) * probability;
            if (audit_omissions_ || captures_graph()) {
                const int left = shadow_slot(a, forest.mass(a));
                const int right = shadow_slot(b, forest.mass(b));
                if (audit_omissions_) {
                    add_neighbor(left, forest.mass(b) * probability);
                    add_neighbor(right, forest.mass(a) * probability);
                }
                if (captures_graph()) path_bundles_[i] = {left, right};
                if (audits_heavy_only()) path_contacts_[i] = bundle.contacts;
                if (audit_paths_ && forest.mass(a) > heavy_cutoff_ && forest.mass(b) > heavy_cutoff_) {
                    const double score = static_cast<double>(bundle.potential) * probability;
                    group_.candidate_score.include(score);
                    group_.retained_score.include(score);
                }
            }
            const double uniform = static_cast<double>(shadow_rng_() >> 11) * 0x1p-53;
            if (uniform < probability && (!root_validation_ || audits_heavy_only())) {
                ++bin.shadow_open;
                bin.shadow_direct += bundle.potential;
                const int left = shadow_slot(a, forest.mass(a));
                const int right = shadow_slot(b, forest.mass(b));
                group_.shadow_gain += shadow_join(left, right);
                if (captures_graph()) path_bundles_[i].shadow_open = true;
            }
        }
        if (audit_omissions_ || captures_graph()) {
            heavy_endpoints_.clear();
            path_masses_.clear();
            for (int site : touched_) {
                const int mass = forest.mass(site);
                if (mass > heavy_cutoff_) heavy_endpoints_.emplace_back(site, mass);
                if (captures_graph()) path_masses_.push_back(mass);
            }
            group_.shadow_heavy = heavy_gain([this](int site) { return shadow_root(slots_[site]); });
            if (audit_omissions_) group_.tree_gain = ranked_tree_gain(forest, match, selected, weight);
            if (audit_paths_) group_.shadow_paths = heavy_path_gains(path_masses_, path_bundles_, heavy_cutoff_, true);
            if (audits_heavy_only()) {
                group_.shadow_heavy_only = heavy_only_gain(path_masses_, path_bundles_, heavy_cutoff_, true);
                if (width_ == side_)
                    group_.heavy_best_path = heavy_best_path_gain(
                        path_masses_, path_bundles_, path_contacts_, heavy_cutoff_, root_validation_);
            }
        }
        for (int root : touched_) slots_[root] = -1;
        touched_.clear();
        nodes_.clear();
    }

    bool observe_edge(std::size_t edge, Forest& forest, int a, int b) {
        const int index = edge_bundles_[edge];
        if (index < 0) return false;
        ++group_.open_bonds;
        bundles_[index].open = true;
        if (captures_graph()) path_bundles_[index].actual_open = true;
        const int left = forest.root(a);
        const int right = forest.root(b);
        if (left != right) group_.actual_gain += twice_product(forest.mass(left), forest.mass(right));
        return true;
    }

    void finish_group(Forest& forest) {
        if (audit_omissions_ || captures_graph())
            group_.actual_heavy = heavy_gain([&forest](int site) { return forest.root(site); });
        if (audit_paths_) group_.actual_paths = heavy_path_gains(path_masses_, path_bundles_, heavy_cutoff_, false);
        if (audits_heavy_only())
            group_.actual_heavy_only = heavy_only_gain(path_masses_, path_bundles_, heavy_cutoff_, false);
        for (const auto& bundle : bundles_)
            if (bundle.open) {
                auto& bin = group_.bins[bin_for(bundle.contacts)];
                ++bin.open;
                bin.direct += bundle.potential;
            }
        std::int64_t actual_direct = 0, shadow_direct = 0;
        for (const auto& bin : group_.bins) {
            actual_direct += bin.direct;
            shadow_direct += bin.shadow_direct;
        }
        if (actual_direct > group_.actual_gain || shadow_direct > group_.shadow_gain)
            throw std::runtime_error("direct gain exceeds closure gain");
        if (group_.actual_heavy > group_.actual_gain || group_.shadow_heavy > group_.shadow_gain)
            throw std::runtime_error("heavy endpoint gain exceeds closure gain");
        if (audit_paths_) {
            check_heavy_paths(group_.actual_paths, group_.actual_heavy);
            check_heavy_paths(group_.shadow_paths, group_.shadow_heavy);
        }
        if (audits_heavy_only()
            && (group_.actual_heavy_only > group_.actual_heavy || group_.shadow_heavy_only > group_.shadow_heavy))
            throw std::runtime_error("all-heavy path gain exceeds closure gain");

        current_[parent_++] = group_.before + group_.actual_gain;
        auto& region = regions_[region_];
        region.parents += group_.parents;
        region.available += group_.available;
        region.open_bonds += group_.open_bonds;
        region.before += group_.before;
        region.actual_gain += group_.actual_gain;
        region.shadow_gain += group_.shadow_gain;
        region.actual_heavy += group_.actual_heavy;
        region.shadow_heavy += group_.shadow_heavy;
        region.largest_omitted_mass = std::max(region.largest_omitted_mass, group_.largest_omitted_mass);
        region.largest_omitted_score = std::max(region.largest_omitted_score, group_.largest_omitted_score);
        region.omitted_direct_lower += group_.omitted_direct_lower;
        region.two_edge_upper += group_.two_edge_upper;
        region.tree_gain += group_.tree_gain;
        if (audit_paths_) {
            for (std::size_t i = 0; i < heavy_path_names.size(); ++i) {
                region.actual_paths[i] += group_.actual_paths[i];
                region.shadow_paths[i] += group_.shadow_paths[i];
            }
            region.candidate_score.add_parent(group_.candidate_score);
            region.retained_score.add_parent(group_.retained_score);
        }
        if (audits_heavy_only()) {
            region.actual_heavy_only += group_.actual_heavy_only;
            region.shadow_heavy_only += group_.shadow_heavy_only;
            region.heavy_best_path.integrated += group_.heavy_best_path.integrated;
            for (std::size_t i = 0; i < group_.heavy_best_path.threshold_mass.size(); ++i)
                region.heavy_best_path.threshold_mass[i] += group_.heavy_best_path.threshold_mass[i];
            for (std::size_t i = 0; i < group_.heavy_faces.size(); ++i)
                region.heavy_faces[i].add(group_.heavy_faces[i]);
        }
        for (std::size_t i = 0; i < contact_bins.size(); ++i)
            region.bins[i].add(group_.bins[i]);
    }

    void finish_layer(const Forest& retained, const Forest& native) {
        const auto observed = std::accumulate(current_.begin(), current_.end(), std::int64_t{0});
        if (((!root_validation_ || width_ == side_) && forest_second(retained) != observed)
            || parent_ != static_cast<int>(current_.size()))
            throw std::runtime_error("mergers failed square-sum telescoping check");
        for (std::size_t i = 0; i < regions_.size(); ++i) {
            const auto& region = regions_[i];
            if (region.parents == 0) continue;
            out_ << sample_ << ',' << width_ << ',' << (i == 0 ? "interior" : "boundary")
                 << ',' << region.parents << ',' << region.before << ','
                 << region.before + region.actual_gain << ','
                 << (width_ == side_ ? forest_second(native) : 0)
                 << ',' << region.available << ',' << region.open_bonds << ','
                 << region.actual_gain << ',' << region.shadow_gain;
            for (const auto& bin : region.bins)
                out_ << ',' << bin.selected << ',' << bin.open << ',' << bin.shadow_open
                     << ',' << bin.potential << ',' << bin.lower << ',' << bin.direct
                     << ',' << bin.shadow_direct;
            if (audit_omissions_)
                out_ << ',' << region.largest_omitted_mass << ',' << region.largest_omitted_score
                     << ',' << region.omitted_direct_lower << ',' << region.two_edge_upper
                     << ',' << region.tree_gain;
            if (audit_omissions_ || audit_paths_ || audit_heavy_only_)
                out_ << ',' << region.actual_heavy << ',' << region.shadow_heavy;
            if (audit_paths_) {
                for (const auto& paths : {region.actual_paths, region.shadow_paths})
                    for (auto gain : paths) out_ << ',' << gain;
                for (const auto& score : {region.candidate_score, region.retained_score})
                    out_ << ',' << score.total << ',' << score.largest << ',' << score.sum_parent_largest;
            }
            if (audit_heavy_only_) {
                out_ << ',' << region.actual_heavy_only << ',' << region.shadow_heavy_only
                     << ',' << region.heavy_best_path.integrated;
                if (root_validation_) {
                    out_ << ',' << region.heavy_best_path.threshold_mass.front();
                } else {
                    for (const auto mass : region.heavy_best_path.threshold_mass) out_ << ',' << mass;
                    for (const auto& face : region.heavy_faces)
                        out_ << ',' << face.direct << ',' << face.trace << ',' << face.collision << ',' << face.sharp_collision;
                }
            }
            out_ << '\n';
        }
        previous_.swap(current_);
    }

private:
    int side_, area_, volume_;
    std::ostream& out_;
    bool audit_omissions_, audit_paths_, audit_heavy_only_, root_validation_;
    std::mt19937_64 shadow_rng_;
    std::vector<int> slots_, touched_, edge_bundles_;
    std::vector<int> marked_mass_, marked_roots_;
    std::vector<std::pair<int, int>> heavy_endpoints_;
    std::vector<PairKey> omitted_keys_;
    std::vector<ShadowNode> nodes_;
    std::vector<Bundle> bundles_;
    std::vector<HeavyPathBundle> path_bundles_;
    std::vector<int> path_masses_, path_contacts_;
    HeavyFaceAudit heavy_face_audit_;
    std::vector<TreeLink> tree_links_;
    std::vector<TreeVertex> tree_vertices_;
    std::vector<int> tree_order_;
    std::vector<std::int64_t> previous_, current_;
    std::array<Region, 2> regions_{};
    Region group_{};
    int sample_ = -1, width_ = 0, heavy_cutoff_ = 0, across_ = 0, parent_ = 0, region_ = 0;

    bool audits_heavy_only() const { return audit_heavy_only_ && (!root_validation_ || width_ == side_); }
    bool captures_graph() const { return audit_paths_ || audits_heavy_only(); }

    static std::size_t bin_for(int contacts) {
        return std::min(contact_bins.size() - 1,
                        static_cast<std::size_t>(std::bit_width(static_cast<unsigned>(contacts)) - 1));
    }

    static std::int64_t square(int mass) { return static_cast<std::int64_t>(mass) * mass; }

    static std::int64_t twice_product(int a, int b) {
        return 2 * static_cast<std::int64_t>(a) * b;
    }

    static void check_heavy_paths(const HeavyPathGains& gains, std::int64_t full) {
        if (!std::is_sorted(gains.begin(), gains.end()) || gains.back() > full)
            throw std::runtime_error("capped heavy path gains do not nest inside closure gain");
    }

    std::int64_t forest_second(const Forest& forest) const {
        std::int64_t second = 0;
        for (int i = 0; i < volume_; ++i)
            if (forest.is_root(i)) second += square(forest.mass(i));
        return second;
    }

    void audit_omitted(const Forest& forest, const std::vector<double>& weight) {
        std::sort(omitted_keys_.begin(), omitted_keys_.end());
        for (std::size_t first = 0; first < omitted_keys_.size();) {
            const auto key = omitted_keys_[first];
            std::size_t last = first + 1;
            while (last < omitted_keys_.size() && omitted_keys_[last] == key) ++last;
            const int a = forest.mass(static_cast<int>(key >> 32));
            const int b = forest.mass(static_cast<int>(key & 0xffffffffULL));
            const double score = static_cast<double>(a) * b * weight[last - first];
            if (audit_paths_ && a > heavy_cutoff_ && b > heavy_cutoff_)
                group_.candidate_score.include(2 * score);
            group_.largest_omitted_mass = std::max({group_.largest_omitted_mass, a, b});
            group_.largest_omitted_score = std::max(group_.largest_omitted_score, score);
            group_.omitted_direct_lower += 2 * score;
            first = last;
        }
    }

    int shadow_slot(int site, int mass) {
        if (slots_[site] >= 0) return slots_[site];
        const int slot = static_cast<int>(nodes_.size());
        slots_[site] = slot;
        touched_.push_back(site);
        nodes_.push_back({slot, mass});
        return slot;
    }

    void add_neighbor(int midpoint, double weighted_mass) {
        // Count each pair of neighbors once, with both endpoint orientations.
        auto& previous_weight = nodes_[midpoint].neighbor_weight;
        group_.two_edge_upper += 2 * weighted_mass * previous_weight;
        previous_weight += weighted_mass;
    }

    template<class Root>
    std::int64_t heavy_gain(Root root_for) {
        std::int64_t gain = 0;
        for (const auto& [site, mass] : heavy_endpoints_) {
            const int root = root_for(site);
            auto& joined_mass = marked_mass_[root];
            if (joined_mass == 0) marked_roots_.push_back(root);
            gain += twice_product(mass, joined_mass);
            joined_mass += mass;
        }
        for (int root : marked_roots_) marked_mass_[root] = 0;
        marked_roots_.clear();
        return gain;
    }

    double ranked_tree_gain(const Forest& forest, const Matching& match,
                            const std::vector<PairKey>& selected, const std::vector<double>& weight) {
        tree_vertices_.assign(nodes_.size(), {});
        tree_links_.clear();
        tree_order_.clear();
        for (std::size_t i = 0; i < nodes_.size(); ++i) {
            const int mass = forest.mass(touched_[i]);
            nodes_[i] = {static_cast<int>(i), mass};
            tree_vertices_[i].mass = mass;
        }
        for (std::size_t rank = 0; rank < selected.size(); ++rank) {
            const auto key = match.ranked_pair[rank];
            const int a = slots_[static_cast<int>(key >> 32)];
            const int b = slots_[static_cast<int>(key & 0xffffffffULL)];
            if (shadow_join(a, b) == 0) continue;
            const auto index = std::lower_bound(selected.begin(), selected.end(), key) - selected.begin();
            const double probability = weight[bundles_[index].contacts];
            add_tree_link(a, b, probability);
            add_tree_link(b, a, probability);
        }

        for (std::size_t root = 0; root < tree_vertices_.size(); ++root) {
            if (tree_vertices_[root].parent != -2) continue;
            tree_vertices_[root].parent = -1;
            const auto first = tree_order_.size();
            tree_order_.push_back(static_cast<int>(root));
            for (auto cursor = first; cursor < tree_order_.size(); ++cursor) {
                const int here = tree_order_[cursor];
                for (int edge = tree_vertices_[here].head; edge >= 0; edge = tree_links_[edge].next) {
                    const auto& link = tree_links_[edge];
                    auto& child = tree_vertices_[link.to];
                    if (child.parent != -2) continue;
                    child.parent = here;
                    child.parent_probability = link.probability;
                    tree_order_.push_back(link.to);
                }
            }
        }

        double gain = 0;
        for (auto visit = tree_order_.rbegin(); visit != tree_order_.rend(); ++visit) {
            const auto& child = tree_vertices_[*visit];
            if (child.parent < 0) continue;
            auto& parent = tree_vertices_[child.parent];
            const double transmitted_mass = child.mass * child.parent_probability;
            gain += 2 * transmitted_mass * parent.mass;
            parent.mass += transmitted_mass;
        }
        return gain;
    }

    void add_tree_link(int from, int to, double probability) {
        auto& head = tree_vertices_[from].head;
        tree_links_.push_back({to, head, probability});
        head = static_cast<int>(tree_links_.size()) - 1;
    }

    int shadow_root(int slot) {
        while (nodes_[slot].parent != slot) {
            nodes_[slot].parent = nodes_[nodes_[slot].parent].parent;
            slot = nodes_[slot].parent;
        }
        return slot;
    }

    std::int64_t shadow_join(int left, int right) {
        left = shadow_root(left);
        right = shadow_root(right);
        if (left == right) return 0;
        if (nodes_[left].mass < nodes_[right].mass) std::swap(left, right);
        const auto gain = twice_product(nodes_[left].mass, nodes_[right].mass);
        nodes_[left].mass += nodes_[right].mass;
        nodes_[right].parent = left;
        return gain;
    }
};

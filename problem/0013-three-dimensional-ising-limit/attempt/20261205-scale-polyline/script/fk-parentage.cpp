#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {

constexpr double beta = .221654626;
constexpr int rank_count = 33;
constexpr int face_count = 12;

struct Component {
    int mass = 0;
    int root = -1;
    int octant = -1;
};

struct ProspectiveContact {
    int eligible_bonds = 0;
    int equal_bonds = 0;
    int strongest = 0;
    int strongest_equal = 0;
};

using Edge = std::pair<int, int>;

class Chain {
public:
    using Observer = std::function<void(const std::vector<Component>&, const std::vector<Edge>&,
                                        double, double, const std::vector<int>&)>;

    Chain(int side, std::uint64_t seed, int gate_mass, bool join_seam = true)
        : side_(side), area_(side * side), volume_(side * area_),
          half_(side / 2), gate_mass_(gate_mass), join_seam_(join_seam), rng_(seed),
          spin_(volume_), next_color_(volume_), tree_(volume_), part_index_(volume_, -1) {
        for (auto& sign : spin_) sign = static_cast<std::uint8_t>(rng_() >> 63);
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    if (x != half_ - 1 && y != half_ - 1 && z != half_ - 1) continue;
                    const int a = x * area_ + y * side_ + z;
                    if (x == half_ - 1) seam_.emplace_back(a, a + area_);
                    if (y == half_ - 1) seam_.emplace_back(a, a + side_);
                    if (z == half_ - 1) seam_.emplace_back(a, a + 1);
                }
            }
        }
        if (seam_.size() != static_cast<std::size_t>(3 * area_))
            throw std::runtime_error("incorrect seam edge count");
        seam_parts_.resize(seam_.size());
        seam_open_.resize(seam_.size());
        parts_.reserve(2 * seam_.size());
    }

    // Conditional FK bonds are fresh draws given these parent Ising spins.
    void observe_spins(const std::uint8_t* signs, const Observer& observe) {
        std::copy_n(signs, volume_, spin_.begin());
        update(nullptr,observe,true);
    }

    void sweep(std::ostream* output = nullptr, const Observer& observe = {}) {
        update(output,observe,false);
    }

private:
    void update(std::ostream* output, const Observer& observe, bool observation_only) {
        std::fill(tree_.begin(), tree_.end(), -1);
        for (int x = 0; x < side_; ++x) {
            const bool along_x = x + 1 != half_ && x + 1 != side_;
            for (int y = 0; y < side_; ++y) {
                const bool along_y = y + 1 != half_ && y + 1 != side_;
                const int start = x * area_ + y * side_;
                for (int z = 0; z < side_; ++z) {
                    const int a = start + z;
                    if (along_x && bond(a, a + area_)) join(a, a + area_);
                    if (along_y && bond(a, a + side_)) join(a, a + side_);
                    if (z + 1 != half_ && z + 1 != side_ && bond(a, a + 1)) join(a, a + 1);
                }
            }
        }

        ProspectiveContact prospective;
        if ((output && join_seam_) || observe) {
            // Freeze the components incident to the seam before drawing its bond variables.
            for (std::size_t j = 0; j < seam_.size(); ++j) {
                const auto [a, b] = seam_[j];
                const int x = remember(root(a));
                const int y = remember(root(b));
                seam_parts_[j] = {x, y};
                if (output && join_seam_) {
                    const int minimum = std::min(parts_[x].mass, parts_[y].mass);
                    const bool equal = spin_[a] == spin_[b];
                    prospective.strongest = std::max(prospective.strongest, minimum);
                    if (equal) prospective.strongest_equal = std::max(prospective.strongest_equal, minimum);
                    if (minimum >= gate_mass_) {
                        ++prospective.eligible_bonds;
                        prospective.equal_bonds += equal;
                    }
                }
            }
        }
        if (observe) {
            double interior_second = 0, interior_fourth = 0;
            for (const int entry : tree_) {
                if (entry >= 0) continue;
                const double squared = static_cast<double>(entry) * entry;
                interior_second += squared;
                interior_fourth += squared * squared;
            }
            std::vector<int> initial_signs;
            initial_signs.reserve(parts_.size());
            for (const auto part : parts_) initial_signs.push_back(spin_[part.root] ? 1 : -1);
            observe(parts_, seam_parts_, interior_second, interior_fourth, initial_signs);
        }
        if (observation_only) {
            clear_report();
            return;
        }
        if (join_seam_) {
            for (std::size_t j = 0; j < seam_.size(); ++j) {
                const auto [a, b] = seam_[j];
                const bool open = bond(a, b);
                if (open) join(a, b);
                if (output) seam_open_[j] = open;
            }
        } else if (output) {
            write_product(*output);
        }

        std::array<Component, rank_count> ranked{};
        std::int64_t variance_sample = 0;
        for (int i = 0; i < volume_; ++i) {
            if (tree_[i] >= 0) continue;
            next_color_[i] = static_cast<std::uint8_t>(rng_() >> 63);
            if (output && join_seam_) {
                const int mass = -tree_[i];
                variance_sample += static_cast<std::int64_t>(mass) * mass;
                if (mass > ranked.back().mass) keep(ranked, {mass, i, octant(i)});
            }
        }
        if (output && join_seam_) write(*output, ranked, variance_sample, prospective);
        clear_report();
        for (int i = 0; i < volume_; ++i) spin_[i] = next_color_[root(i)];
    }

    void clear_report() {
        for (const auto part : parts_) part_index_[part.root] = -1;
        parts_.clear();
    }

private:
    int side_, area_, volume_, half_, gate_mass_;
    bool join_seam_;
    static inline const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    std::mt19937_64 rng_;
    std::vector<std::uint8_t> spin_, next_color_;
    std::vector<int> tree_, part_index_;
    std::vector<Edge> seam_, seam_parts_;
    std::vector<std::uint8_t> seam_open_;
    std::vector<Component> parts_;

    bool bond(int a, int b) {
        return spin_[a] == spin_[b] && (rng_() >> 11) < cutoff;
    }

    int root(int i) {
        while (tree_[i] >= 0) {
            const int parent = tree_[i];
            if (tree_[parent] >= 0) tree_[i] = tree_[parent];
            i = parent;
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (tree_[a] > tree_[b]) std::swap(a, b);
        tree_[a] += tree_[b];
        tree_[b] = a;
    }

    int octant(int i) const {
        return 4 * (i / area_ / half_) + 2 * (i / side_ % side_ / half_) + i % side_ / half_;
    }

    int remember(int i) {
        if (part_index_[i] < 0) {
            part_index_[i] = static_cast<int>(parts_.size());
            parts_.push_back({-tree_[i], i, octant(i)});
        }
        return part_index_[i];
    }

    int face(int a, int b) const {
        const int child = octant(a);
        if (b - a == area_) return child & 3;
        if (b - a == side_) return 4 + ((child >> 1) & 2) + (child & 1);
        return 8 + (child >> 1);
    }

    void write_product(std::ostream& out) {
        std::array<int, face_count> opportunity{};
        for (const auto& [a, b] : seam_) {
            if (-tree_[root(a)] >= gate_mass_ && -tree_[root(b)] >= gate_mass_) {
                ++opportunity[face(a, b)];
            }
        }
        out << opportunity[0];
        for (int f = 1; f < face_count; ++f) out << ',' << opportunity[f];
        out << '\n';
    }

    template<std::size_t N>
    static void keep(std::array<Component, N>& ranked, Component part) {
        auto precedes = [](Component a, Component b) {
            return a.mass > b.mass || (a.mass == b.mass && a.root < b.root);
        };
        for (auto& entry : ranked) {
            if (precedes(part, entry)) std::swap(part, entry);
        }
    }

    void write(std::ostream& out, const std::array<Component, rank_count>& ranked,
               std::int64_t variance_sample, ProspectiveContact prospective) {
        const auto winner = ranked.front();
        std::array<Component, 2> largest{};
        int winner_part_count = 0, winner_part_mass = 0, winner_octants = 0;
        for (const auto part : parts_) {
            if (root(part.root) != winner.root) continue;
            ++winner_part_count;
            winner_part_mass += part.mass;
            winner_octants |= 1 << part.octant;
            keep(largest, part);
        }
        if (winner_part_count == 0) {
            winner_part_count = 1;
            winner_part_mass = winner.mass;
            winner_octants = 1 << winner.octant;
            largest[0] = winner;
        }
        if (winner_part_mass != winner.mass)
            throw std::runtime_error("winning child components do not sum to parent mass");

        int open_bonds = 0;
        int eligible_in_winner = 0, open_in_winner = 0, largest_touch = 0, largest_open = 0;
        int strongest_open_contact = 0;
        for (std::size_t j = 0; j < seam_.size(); ++j) {
            const auto [a, b] = seam_parts_[j];
            const auto left = parts_[a], right = parts_[b];
            const int minimum = std::min(left.mass, right.mass);
            const bool open = seam_open_[j];
            if (open) strongest_open_contact = std::max(strongest_open_contact, minimum);
            if (minimum >= gate_mass_) {
                open_bonds += open;
                if (root(left.root) == winner.root && root(right.root) == winner.root) {
                    ++eligible_in_winner;
                    open_in_winner += open;
                }
            }
            if ((left.root == largest[0].root && right.root == largest[1].root) ||
                (left.root == largest[1].root && right.root == largest[0].root)) {
                ++largest_touch;
                largest_open += open;
            }
        }

        out << variance_sample << ',' << largest[0].mass << ',' << largest[1].mass
            << ',' << largest[0].octant << ',' << largest[1].octant
            << ',' << winner_part_count << ',' << winner_octants
            << ',' << prospective.eligible_bonds << ',' << prospective.equal_bonds << ',' << open_bonds
            << ',' << eligible_in_winner << ',' << open_in_winner
            << ',' << largest_touch << ',' << largest_open
            << ',' << prospective.strongest << ',' << prospective.strongest_equal << ',' << strongest_open_contact;
        for (const auto part : ranked) out << ',' << part.mass;
        out << '\n';
    }
};

}  // namespace

#ifndef FK_PARENTAGE_LIBRARY
int main(int argc, char** argv) {
    try {
        if (argc != 7 && argc != 8)
            throw std::invalid_argument("expected side seed burn kept gate-mass csv [product]");
        const bool product = argc == 8 && std::string(argv[7]) == "product";
        if (argc == 8 && !product) throw std::invalid_argument("invalid sample mode");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]), kept = std::stoi(argv[4]), gate_mass = std::stoi(argv[5]);
        if (side < 2 || side > 128 || side % 2 || burn < 0 || kept <= 0 || gate_mass <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream out(argv[6]);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        if (product) {
            out << "face0";
            for (int i = 1; i < face_count; ++i) out << ",face" << i;
        } else {
            out << "variance_sample,child1,child2,octant1,octant2,parts,octant_mask,"
                << "eligible_bonds,equal_bonds,open_bonds,eligible_in_winner,open_in_winner,"
                << "largest_touch,largest_open,strongest_contact,strongest_equal_contact,strongest_open_contact";
            for (int i = 1; i <= rank_count; ++i) out << ",a" << i;
        }
        out << '\n';
        const auto start = std::chrono::steady_clock::now();
        Chain chain(side, seed, gate_mass, !product);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep(&out);
            if ((i + 1) % 128 == 0) out.flush();
        }
        out.close();
        const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
        std::cout << side << ' ' << seed << ' ' << kept << ' ' << elapsed.count() << " s\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
#endif

#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <iterator>
#include <memory>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array corners{0, 3, 5, 6};
struct WindowEntry {
    int site;
    double weight;
};

class Geometry {
public:
    Geometry(int side, bool periodic) : side(side), volume(side * side * side) {
        const auto site = [side](int x, int y, int z) { return (x * side + y) * side + z; };
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    if (periodic || x + 1 < side) edges.push_back({i, site((x + 1) % side, y, z)});
                    if (periodic || y + 1 < side) edges.push_back({i, site(x, (y + 1) % side, z)});
                    if (periodic || z + 1 < side) edges.push_back({i, site(x, y, (z + 1) % side)});
                    const std::array xyz{x, y, z};
                    for (int mark = 0; mark < 4; ++mark) {
                        const int corner = corners[mark];
                        double weight = 1;
                        for (int axis = 0; axis < 3; ++axis) {
                            const int center = side / 4 + side / 2 * ((corner >> (2 - axis)) & 1);
                            int distance = std::abs(xyz[axis] - center);
                            if (periodic) distance = std::min(distance, side - distance);
                            if (6 * distance >= side) {
                                weight = 0;
                                break;
                            }
                            const double r = 6.0 * distance / side;
                            weight *= std::exp(1 - 1 / (1 - r * r));
                        }
                        if (weight > 0) windows[mark].push_back({i, weight});
                    }
                }
            }
        }
        if (static_cast<int>(edges.size()) != 3 * side * side * (side - !periodic)) {
            throw std::logic_error("incorrect count of physical nearest-neighbor bonds");
        }
        for (auto& window : windows) {
            double total = 0;
            for (const auto [i, weight] : window) total += weight;
            for (auto& entry : window) entry.weight /= total;
        }
    }

    int side;
    int volume;
    std::vector<std::array<int, 2>> edges;
    std::array<std::vector<WindowEntry>, 4> windows;
};

class Clusters {
public:
    explicit Clusters(int volume) : parent_(volume) {}

    void reset() { std::fill(parent_.begin(), parent_.end(), -1); }

    bool root_vertex(int i) const { return parent_[i] < 0; }

    int root(int i) {
        while (parent_[i] >= 0) {
            if (parent_[parent_[i]] >= 0) parent_[i] = parent_[parent_[i]];
            i = parent_[i];
        }
        return i;
    }

    void join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return;
        if (parent_[i] > parent_[j]) std::swap(i, j);
        parent_[i] += parent_[j];
        parent_[j] = i;
    }

private:
    std::vector<int> parent_;
};

class NativeChain {
public:
    NativeChain(const Geometry& geometry, std::uint64_t seed)
        : spin(geometry.volume), g_(geometry), rng_(seed), clusters_(g_.volume), color_(g_.volume) {
        for (auto& site : spin) site = rng_() >> 63;
    }

    void sweep() {
        clusters_.reset();
        for (const auto [i, j] : g_.edges) {
            if (spin[i] == spin[j] && (rng_() >> 11) < cutoff_) clusters_.join(i, j);
        }
        for (int i = 0; i < g_.volume; ++i) {
            if (clusters_.root_vertex(i)) color_[i] = rng_() >> 63;
        }
        for (int i = 0; i < g_.volume; ++i) spin[i] = color_[clusters_.root(i)];
    }

    std::vector<std::uint8_t> spin;

private:
    const Geometry& g_;
    std::mt19937_64 rng_;
    Clusters clusters_;
    std::vector<std::uint8_t> color_;
    const std::uint64_t cutoff_ = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
};

using Colors = std::array<int, 4>;
using Mass = std::array<double, 4>;
using Word = std::uint64_t;

constexpr int id_bits = 15;
constexpr Word id_mask = (Word{1} << id_bits) - 1;

Word hash(Word x) {
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

Word pack(const Colors& roots) {
    Word key = 0;
    for (int color = 0; color < 4; ++color) key |= Word(roots[color]) << (id_bits * color);
    return key;
}

int root_at(Word key, int color) {
    return static_cast<int>((key >> (id_bits * color)) & id_mask);
}

Colors transform(const Colors& spin) {
    const auto [a, b, c, d] = spin;
    return {(a+b+c+d)/2, (a+b-c-d)/2, (a-b+c-d)/2, (-a+b+c-d)/2};
}

std::array<Colors, 24> permutations() {
    std::array<Colors, 24> value{};
    Colors order{0, 1, 2, 3};
    std::size_t i = 0;
    do {
        value[i++] = order;
    } while (std::next_permutation(order.begin(), order.end()));
    return value;
}

using Sparse = std::vector<int>;
using MaskBits = std::array<Word, 4>;
using RowAvailability = std::vector<std::pair<Word, unsigned>>;

enum Field {
    full_mass, supported_tuples, unique_rows, basis_rank, dependent_rows,
    any_face_pair, any_edge_pair, any_opposite_pair, two_face_only, two_nonface_only, two_both,
    minimum_start, connected_at_minimum_start = minimum_start + 8,
    axis_crossings_start = connected_at_minimum_start + 8,
    half_splits_start = axis_crossings_start + 4,
    width = half_splits_start + 35 * 3,
};
using Sample = std::array<double, width>;

template<typename First>
Sparse exclusive(First begin, First end, const Sparse& b) {
    Sparse result;
    result.reserve(std::distance(begin, end) + b.size());
    std::set_symmetric_difference(begin, end, b.begin(), b.end(), std::back_inserter(result));
    return result;
}

Sparse exclusive(const Sparse& a, const Sparse& b) {
    return exclusive(a.begin(), a.end(), b);
}

Word fingerprint(const Sparse& variables) {
    Word code = 0;
    for (const int var : variables) code ^= hash(static_cast<Word>(var) + 1);
    return code;
}

bool has(const MaskBits& masks, unsigned mask) {
    return (masks[mask / 64] >> (mask % 64)) & 1u;
}

void mark(MaskBits& masks, unsigned mask) {
    masks[mask / 64] |= Word{1} << (mask % 64);
}

class Octants {
public:
    Octants() {
        constexpr std::array<unsigned, 3> coordinate_halves{0x0f, 0x33, 0x55};
        for (unsigned mask = 1; mask < 256; ++mask) {
            for (unsigned s = 1; s < 256; ++s) {
                if ((s & mask) == mask) mark(upward[mask], s);
                if (s & mask) mark(intersecting[mask], s);
            }
            unsigned visited = mask & (0u - mask);
            unsigned pending = visited;
            while (pending) {
                const unsigned u = std::countr_zero(pending);
                pending &= pending - 1;
                for (const unsigned bit : {1u, 2u, 4u}) {
                    const unsigned next = 1u << (u ^ bit);
                    if (!(mask & next) || (visited & next)) continue;
                    visited |= next;
                    pending |= next;
                }
            }
            connected[mask] = visited == mask;
            if (std::popcount(mask) == 2) {
                const unsigned first = std::countr_zero(mask);
                const unsigned next = std::countr_zero(mask & (mask - 1));
                pair_distance[mask] = std::popcount(first ^ next);
            }
            if (std::popcount(mask) == 4 && (mask & 1)) halves.push_back(mask);
            order.push_back(mask);
        }
        if (halves.size() != 35) throw std::logic_error("incorrect number of complementary 4+4 splits");
        std::stable_sort(order.begin(), order.end(), [](unsigned a, unsigned b) {
            return std::popcount(a) < std::popcount(b);
        });
        for (std::size_t i = 0; i < halves.size(); ++i) {
            for (const unsigned mask : coordinate_halves) {
                if (halves[i] == mask) axial_splits.push_back(i);
            }
        }
    }

    std::array<MaskBits, 256> upward{};
    std::array<MaskBits, 256> intersecting{};
    std::array<bool, 256> connected{};
    std::array<int, 256> pair_distance{};
    std::vector<unsigned> halves;
    std::vector<unsigned> order;
    std::vector<std::size_t> axial_splits;
};

class DefectSpace {
public:
    void insert(Sparse row) {
        while (!row.empty()) {
            auto at = pivot_.find(row.front());
            if (at == pivot_.end()) {
                const int first = row.front();
                pivot_.emplace(first, std::move(row));
                return;
            }
            row = exclusive(row, at->second);
        }
    }

    bool contains(Sparse row) const {
        while (!row.empty()) {
            const auto at = pivot_.find(row.front());
            if (at == pivot_.end()) return false;
            row = exclusive(row, at->second);
        }
        return true;
    }

private:
    std::unordered_map<int, Sparse> pivot_;
};

struct Signature {
    Sparse residual;
    Sparse coefficient;
    Word hash;
};

class MergeCode {
public:
    MergeCode(int volume, const RowAvailability& rows)
        : volume_(volume), index_(4 * volume, -1) {
        std::vector<int> degree(index_.size());
        std::vector<int> globals;
        for (const auto [key, location] : rows) {
            for (int c = 0; c < 4; ++c) {
                const int global = c * volume_ + root_at(key, c);
                if (degree[global]++ == 0) globals.push_back(global);
            }
        }
        std::sort(globals.begin(), globals.end(), [&degree](int a, int b) {
            // Low-frequency variables make shorter elimination rows in these incidence matrices.
            if (degree[a] != degree[b]) return degree[a] < degree[b];
            return a < b;
        });
        for (std::size_t i = 0; i < globals.size(); ++i) index_[globals[i]] = static_cast<int>(i);
        pivot_.resize(globals.size());
        for (const auto [key, location] : rows) {
            Sparse vars;
            for (int c = 0; c < 4; ++c) vars.push_back(index_[c * volume_ + root_at(key, c)]);
            std::sort(vars.begin(), vars.end());
            insert(std::move(vars), location);
        }
        may_change_.resize(base_locations_.size());
        for (const auto& dependent : dependents_) {
            for (const int b : dependent.rows) may_change_[b] = true;
        }
    }

    bool occurs(int color, int root) const { return index_[color * volume_ + root] >= 0; }

    Signature signature(int color, int root) const {
        int var = index_[color * volume_ + root];
        if (var < 0) throw std::logic_error("signature requested outside the active row variables");
        Sparse residual;
        Sparse coeff;
        Sparse state{var};
        std::size_t cursor = 0;
        while (cursor < state.size()) {
            const auto& pivot = pivot_[state[cursor]];
            if (pivot.vars.empty()) {
                residual.push_back(state[cursor++]);
                continue;
            }
            coeff = exclusive(coeff, pivot.rows);
            state = exclusive(state.begin() + cursor, state.end(), pivot.vars);
            cursor = 0;
        }
        const Word code = fingerprint(residual);
        return {std::move(residual), std::move(coeff), code};
    }

    MaskBits witnesses(const Sparse& coeff, const Octants& octants) {
        // A basis coefficient outside every dependent row cannot be changed by any alternate representation.
        MaskBits necessary{};
        necessary.fill(~Word{0});
        for (const int b : coeff) {
            if (may_change_[b]) continue;
            for (int part = 0; part < 4; ++part) {
                necessary[part] &= octants.intersecting[base_locations_[b]][part];
            }
        }
        if (dependents_.empty()) return necessary;
        MaskBits accepted{};
        for (const unsigned mask : octants.order) {
            if (has(accepted, mask) || !has(necessary, mask)) continue;
            Sparse defect = restrict_to_unavailable(coeff, mask);
            if (defect.empty() || correction(mask).contains(std::move(defect))) {
                for (int i = 0; i < 4; ++i) accepted[i] |= octants.upward[mask][i];
            }
        }
        return accepted;
    }

    std::size_t rank() const { return base_locations_.size(); }
    std::size_t dependent_count() const { return dependents_.size(); }

private:
    struct Relation {
        Sparse vars;
        Sparse rows;
    };
    struct Dependent {
        unsigned locations;
        Sparse rows;
    };

    int volume_;
    std::vector<int> index_;
    std::vector<Relation> pivot_;
    std::vector<unsigned> base_locations_;
    std::vector<Dependent> dependents_;
    std::vector<bool> may_change_;
    std::array<std::unique_ptr<DefectSpace>, 256> mask_space_;

    void insert(Sparse vars, unsigned locations) {
        Sparse coeff;
        while (!vars.empty()) {
            const int lead = vars.front();
            auto& previous = pivot_[lead];
            if (previous.vars.empty()) {
                coeff.push_back(static_cast<int>(base_locations_.size()));
                base_locations_.push_back(locations);
                previous = {std::move(vars), std::move(coeff)};
                return;
            }
            coeff = exclusive(coeff, previous.rows);
            vars = exclusive(vars, previous.vars);
        }
        dependents_.push_back({locations, std::move(coeff)});
    }

    Sparse restrict_to_unavailable(const Sparse& rows, unsigned mask) const {
        Sparse result;
        result.reserve(rows.size());
        for (const int b : rows) {
            if (!(base_locations_[b] & mask)) result.push_back(b);
        }
        return result;
    }

    const DefectSpace& correction(unsigned mask) {
        // Project the available dependent rows onto the basis positions missing from this mask.
        if (!mask_space_[mask]) {
            auto space = std::make_unique<DefectSpace>();
            for (const auto& dependent : dependents_) {
                if (dependent.locations & mask) space->insert(restrict_to_unavailable(dependent.rows, mask));
            }
            mask_space_[mask] = std::move(space);
        }
        return *mask_space_[mask];
    }
};

class MergeExperiment {
public:
    MergeExperiment(const Geometry& geometry, Word seed)
        : g_(geometry), rng_(seed), colored_(g_.volume),
          fk_{Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume)} {
        for (auto& masses : masses_) masses.resize(g_.volume);
        for (int i = 1; i <= 4; ++i) {
            cutoff_[i] = static_cast<Word>(-std::expm1(-2 * beta * i) * 0x1p53);
        }
    }

    Sample measure(const std::array<NativeChain, 4>& chains) {
        load(chains);
        const auto rows = generators();
        MergeCode code(g_.volume, rows);
        Sample sample{};
        sample[unique_rows] = rows.size();
        sample[basis_rank] = code.rank();
        sample[dependent_rows] = code.dependent_count();
        evaluate(code, sample);
        return sample;
    }

private:
    struct RootSignature {
        int root;
        Signature signature;
    };
    struct PairSignature {
        const RootSignature* a;
        const RootSignature* b;
        Sparse residual;
    };

    const Geometry& g_;
    std::mt19937_64 rng_;
    std::vector<Colors> colored_;
    std::array<Clusters, 4> fk_;
    std::array<std::vector<Mass>, 4> masses_;
    std::array<std::vector<int>, 4> touched_;
    std::array<Word, 5> cutoff_{};
    const Octants octants_;
    const std::array<Colors, 24> permutations_ = permutations();

    void load(const std::array<NativeChain, 4>& chains) {
        for (int site = 0; site < g_.volume; ++site) {
            Colors spins{};
            for (int c = 0; c < 4; ++c) spins[c] = 2 * chains[c].spin[site] - 1;
            colored_[site] = transform(spins);
        }
        for (auto& clusters : fk_) clusters.reset();
        for (const auto [i, j] : g_.edges) {
            for (int color = 0; color < 4; ++color) {
                const int product = colored_[i][color] * colored_[j][color];
                if (product > 0 && (rng_() >> 11) < cutoff_[product]) fk_[color].join(i, j);
            }
        }
        for (int c = 0; c < 4; ++c) {
            for (const int root : touched_[c]) masses_[c][root].fill(0);
            touched_[c].clear();
            for (int w = 0; w < 4; ++w) {
                for (const auto [site, weight] : g_.windows[w]) {
                    const int value = colored_[site][c];
                    if (value == 0) continue;
                    const int root = fk_[c].root(site);
                    auto& m = masses_[c][root];
                    if (m[0] + m[1] + m[2] + m[3] == 0) touched_[c].push_back(root);
                    m[w] += weight * std::abs(value);
                }
            }
        }
    }

    RowAvailability generators() {
        std::unordered_map<Word, unsigned> row;
        const int half = g_.side / 2;
        for (int i = 0; i < g_.volume; ++i) {
            if (std::abs(colored_[i][0]) != 1) continue;
            Colors roots{};
            for (int c = 0; c < 4; ++c) roots[c] = fk_[c].root(i);
            const int x = i / (g_.side * g_.side);
            const int y = (i / g_.side) % g_.side;
            const int z = i % g_.side;
            const int octant = 4 * (x / half) + 2 * (y / half) + z / half;
            row[pack(roots)] |= 1u << octant;
        }
        RowAvailability ordered(row.begin(), row.end());
        std::sort(ordered.begin(), ordered.end());
        return ordered;
    }

    double weight(const Colors& roots) const {
        std::array<const Mass*, 4> m{};
        for (int c = 0; c < 4; ++c) m[c] = &masses_[c][roots[c]];
        if (g_.side > 8) return (*m[0])[0] * (*m[1])[1] * (*m[2])[2] * (*m[3])[3];
        double weighted = 0;
        for (const auto [a, b, c, d] : permutations_) {
            weighted += (*m[0])[a] * (*m[1])[b] * (*m[2])[c] * (*m[3])[d];
        }
        return weighted / 24;
    }

    void evaluate(MergeCode& code, Sample& sample) const {
        std::array<std::vector<RootSignature>, 4> supports;
        for (int c = 0; c < 4; ++c) {
            for (const int root : touched_[c]) {
                if (g_.side > 8 && masses_[c][root][c] == 0) continue;
                if (!code.occurs(c, root)) continue;
                supports[c].push_back({root, code.signature(c, root)});
            }
        }
        std::unordered_multimap<Word, PairSignature> left;
        left.reserve(supports[0].size() * supports[1].size());
        for (const auto& a : supports[0]) {
            for (const auto& b : supports[1]) {
                const Word hash = a.signature.hash ^ b.signature.hash;
                left.emplace(hash, PairSignature{&a, &b, exclusive(a.signature.residual, b.signature.residual)});
            }
        }
        for (const auto& c : supports[2]) {
            for (const auto& d : supports[3]) {
                const Word hash = c.signature.hash ^ d.signature.hash;
                const auto [begin, end] = left.equal_range(hash);
                if (begin == end) continue;
                const Sparse right = exclusive(c.signature.residual, d.signature.residual);
                for (auto current = begin; current != end; ++current) {
                    const auto& [a, b, residual] = current->second;
                    if (residual != right) continue;
                    const double mass = weight({a->root, b->root, c.root, d.root});
                    if (mass == 0) continue;
                    const auto first = exclusive(a->signature.coefficient, b->signature.coefficient);
                    const auto second = exclusive(c.signature.coefficient, d.signature.coefficient);
                    const auto good = code.witnesses(exclusive(first, second), octants_);
                    add(good, mass, sample);
                }
            }
        }
    }

    void add(const MaskBits& good, double mass, Sample& sample) const {
        sample[full_mass] += mass;
        ++sample[supported_tuples];
        int minimum = 9;
        bool min_connected = false;
        std::array<bool, 4> pair_kind{};
        for (const unsigned mask : octants_.order) {
            if (!has(good, mask)) continue;
            const int size = std::popcount(mask);
            minimum = std::min(minimum, size);
            if (size == minimum) min_connected = min_connected || octants_.connected[mask];
            if (size == 2) pair_kind[octants_.pair_distance[mask]] = true;
            if (size > 2 && size > minimum) break;
        }
        if (minimum == 9 || !has(good, 255)) throw std::logic_error("full query has no octant witness");
        sample[minimum_start + minimum - 1] += mass;
        if (min_connected) sample[connected_at_minimum_start + minimum - 1] += mass;
        sample[any_face_pair] += mass * pair_kind[1];
        sample[any_edge_pair] += mass * pair_kind[2];
        sample[any_opposite_pair] += mass * pair_kind[3];
        if (minimum == 2) {
            const bool face = pair_kind[1];
            const bool nonface = pair_kind[2] || pair_kind[3];
            if (face && nonface) sample[two_both] += mass;
            else if (face) sample[two_face_only] += mass;
            else sample[two_nonface_only] += mass;
        }
        int necessary_crossings = 0;
        for (std::size_t i = 0; i < octants_.halves.size(); ++i) {
            const unsigned a = octants_.halves[i];
            const bool left = has(good, a);
            const bool right = has(good, 255 ^ a);
            sample[half_splits_start + 3*i] += mass * left;
            sample[half_splits_start + 3*i + 1] += mass * right;
            sample[half_splits_start + 3*i + 2] += mass * (left && right);
            if (!left && !right &&
                std::find(octants_.axial_splits.begin(), octants_.axial_splits.end(), i) != octants_.axial_splits.end()) {
                ++necessary_crossings;
            }
        }
        sample[axis_crossings_start + necessary_crossings] += mass;
    }
};

void self_test() {
    constexpr int volume = 3;
    const RowAvailability rows{
        {pack({0, 0, 0, 0}), 1 | 32}, {pack({0, 1, 0, 1}), 2},
        {pack({1, 1, 1, 0}), 4}, {pack({1, 0, 1, 1}), 8},
        {pack({2, 2, 2, 2}), 16 | 128}, {pack({0, 0, 2, 2}), 64},
        {pack({2, 2, 0, 0}), 2 | 32},
    };
    const Octants octants;
    MergeCode code(volume, rows);
    if (code.dependent_count() < 2) throw std::logic_error("fixture lacks dependent rows");
    std::array<std::array<bool, 4096>, 256> expected{};
    for (unsigned octant = 1; octant < 256; ++octant) {
        for (unsigned row_mask = 0; row_mask < (1u << rows.size()); ++row_mask) {
            unsigned x = 0;
            bool available = true;
            for (std::size_t j = 0; j < rows.size(); ++j) {
                if (!(row_mask >> j & 1u)) continue;
                const auto [key, masks] = rows[j];
                if (!(octant & masks)) { available = false; break; }
                for (int c = 0; c < 4; ++c) x ^= 1u << (c * volume + root_at(key, c));
            }
            if (available) expected[octant][x] = true;
        }
    }
    for (int a = 0; a < volume; ++a) for (int b = 0; b < volume; ++b) {
        for (int c = 0; c < volume; ++c) for (int d = 0; d < volume; ++d) {
            const Colors roots{a, b, c, d};
            Sparse residue, coeff;
            unsigned x = 0;
            for (int color = 0; color < 4; ++color) {
                x |= 1u << (color * volume + roots[color]);
                const auto signature = code.signature(color, roots[color]);
                residue = exclusive(residue, signature.residual);
                coeff = exclusive(coeff, signature.coefficient);
            }
            const MaskBits found = residue.empty() ? code.witnesses(coeff, octants) : MaskBits{};
            for (unsigned mask = 1; mask < 256; ++mask) {
                if (has(found, mask) != expected[mask][x]) {
                    throw std::logic_error("octant witnesses disagree with brute row-span enumeration");
                }
            }
        }
    }
}

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        if (argc != 11) {
            throw std::invalid_argument("expected side torus|free 4-native-seeds color-FK-seed burn kept output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        std::array<Word, 5> seeds{};
        for (int i = 0; i < 5; ++i) seeds[i] = std::stoull(argv[3+i]);
        const int burn = std::stoi(argv[8]);
        const int kept = std::stoi(argv[9]);
        if ((side != 8 && side != 16 && side != 32) || (boundary != "torus" && boundary != "free") ||
            burn < 0 || kept < 1) throw std::invalid_argument("invalid run parameters");
        auto sorted = seeds;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::invalid_argument("all replica and transformed-FK seeds must differ");
        }
        const Geometry g(side, boundary == "torus");
        std::array<NativeChain, 4> chain{
            NativeChain(g, seeds[0]), NativeChain(g, seeds[1]),
            NativeChain(g, seeds[2]), NativeChain(g, seeds[3]),
        };
        MergeExperiment experiment(g, seeds[4]);
        for (int i = 0; i < burn; ++i) for (auto& replica : chain) replica.sweep();
        std::ofstream out(argv[10], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < kept; ++i) {
            for (auto& replica : chain) replica.sweep();
            const Sample result = experiment.measure(chain);
            out.write(reinterpret_cast<const char*>(result.data()), result.size() * sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

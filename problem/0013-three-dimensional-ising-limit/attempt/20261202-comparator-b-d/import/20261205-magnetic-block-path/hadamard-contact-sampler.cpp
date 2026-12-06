#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <unordered_map>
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
    Geometry(int side, bool periodic) : volume(side * side * side), neighbors(volume), probes(side / 4) {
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
        for (auto& list : neighbors) list.fill(-1);
        std::vector<int> degree(volume);
        for (const auto [a, b] : edges) {
            neighbors[a][degree[a]++] = b;
            neighbors[b][degree[b]++] = a;
        }
        for (int radius = 1; radius <= side / 4; ++radius) {
            for (const int corner : corners) {
                std::array<int, 3> source{};
                for (int axis = 0; axis < 3; ++axis) {
                    source[axis] = side / 4 + side / 2 * ((corner >> (2 - axis)) & 1);
                }
                for (int axis = 0; axis < 3; ++axis) {
                    auto target = source;
                    const int direction = ((corner >> (2 - axis)) & 1) ? -1 : 1;
                    target[axis] += direction * radius;
                    probes[radius - 1].push_back({
                        site(source[0], source[1], source[2]), site(target[0], target[1], target[2]),
                    });
                }
            }
        }
        for (auto& window : windows) {
            double total = 0;
            for (const auto [i, weight] : window) total += weight;
            for (auto& entry : window) entry.weight /= total;
        }
    }

    int volume;
    std::vector<std::array<int, 2>> edges;
    std::vector<std::array<int, 6>> neighbors;
    std::vector<std::vector<std::array<int, 2>>> probes;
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

    bool connected(int a, int b) { return clusters_.root(a) == clusters_.root(b); }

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
using Bits = std::vector<Word>;
constexpr int id_bits = 15;
constexpr Word id_mask = (Word{1} << id_bits) - 1;
constexpr Word absent = std::numeric_limits<Word>::max();

enum Measurement {
    single_fixed, single_average, triple_increment_fixed, triple_increment_average,
    full_fixed, full_average, corner_sites, unique_rows, repeated_rows, sites_in_repeated_rows,
    max_row_multiplicity, raw_undeduplicated_average, positive_rows_fixed, positive_rows_any,
    supported_triple_rows, spin_product_fixed, basis_rank, measurement_count
};
using Sample = std::array<double, measurement_count>;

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

class RowTable {
public:
    explicit RowTable(int volume)
        : slots_(std::bit_ceil(static_cast<unsigned>(8 * volume))), mask_(slots_.size() - 1) {
        rows.reserve(volume);
    }

    void clear() {
        ++epoch_;
        rows.clear();
    }

    bool insert(Word key, bool record_repeats) {
        std::size_t slot = hash(key) & mask_;
        while (slots_[slot].epoch == epoch_) {
            auto& existing = rows[slots_[slot].index];
            if (existing.key == key) {
                if (record_repeats) ++existing.count;
                return false;
            }
            slot = (slot + 1) & mask_;
        }
        if (rows.size() >= slots_.size() / 2) throw std::runtime_error("contact table overflow");
        slots_[slot] = {epoch_, rows.size()};
        rows.push_back({key, 1});
        return true;
    }

    struct Item {
        Word key;
        int count;
    };
    std::vector<Item> rows;

private:
    struct Slot {
        unsigned epoch = 0;
        std::size_t index = 0;
    };
    std::vector<Slot> slots_;
    std::size_t mask_;
    unsigned epoch_ = 0;
};

class Quotient {
public:
    explicit Quotient(int dimension)
        : dimension_(dimension), words_((dimension + 63) / 64), pivot_(dimension) {}

    void insert(const Colors& variables) {
        Bits row(words_);
        for (const int i : variables) row[i / 64] ^= Word{1} << (i % 64);
        for (int i = 0; i < dimension_; ++i) {
            if (!(row[i / 64] >> (i % 64) & 1u)) continue;
            if (pivot_[i].empty()) {
                pivot_[i] = std::move(row);
                ++rank;
                return;
            }
            toggle(row, i);
        }
    }

    Bits signature(int variable) const {
        Bits row(words_);
        row[variable / 64] = Word{1} << (variable % 64);
        for (int i = variable; i < dimension_; ++i) {
            if (!pivot_[i].empty() && (row[i / 64] >> (i % 64) & 1u)) toggle(row, i);
        }
        return row;
    }

    int rank = 0;

private:
    int dimension_;
    int words_;
    std::vector<Bits> pivot_;

    void toggle(Bits& row, int variable) const {
        for (int k = variable / 64; k < words_; ++k) row[k] ^= pivot_[variable][k];
    }
};

Word fingerprint(const Bits& bits) {
    Word value = 0;
    for (std::size_t k = 0; k < bits.size(); ++k) {
        Word word = bits[k];
        while (word) {
            const int bit = std::countr_zero(word);
            value ^= hash(64 * k + bit + 1);
            word &= word - 1;
        }
    }
    return value;
}

bool exact_match(const Bits& a, const Bits& b, const Bits& c, const Bits& d) {
    for (std::size_t i = 0; i < a.size(); ++i) {
        if ((a[i] ^ b[i]) != (c[i] ^ d[i])) return false;
    }
    return true;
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

class Contact {
public:
    Contact(const Geometry& geometry, Word seed)
        : g_(geometry), rng_(seed), site_color_(g_.volume), key_(g_.volume),
          fk_{Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume)},
          atlas_(g_.volume) {
        for (auto& group : masses_) group.resize(g_.volume);
        for (int i = 1; i <= 4; ++i) {
            cutoff_[i] = static_cast<Word>(-std::expm1(-2 * beta * i) * 0x1p53);
        }
    }

    Sample measure(const std::array<NativeChain, 4>& chain, bool full) {
        Sample totals{};
        for (int site = 0; site < g_.volume; ++site) {
            Colors spin{};
            for (int i = 0; i < 4; ++i) spin[i] = 2 * chain[i].spin[site] - 1;
            site_color_[site] = transform(spin);
        }
        for (auto& clusters : fk_) clusters.reset();
        for (const auto [i, j] : g_.edges) {
            for (int color = 0; color < 4; ++color) {
                const int product = site_color_[i][color] * site_color_[j][color];
                if (product > 0 && (rng_() >> 11) < cutoff_[product]) fk_[color].join(i, j);
            }
        }
        build_masses(totals);
        build_rows(totals);
        const std::size_t single_rows = atlas_.rows.size();
        add_local_triples(totals);
        if (full) {
            full_contact(single_rows, totals);
            if (totals[full_fixed] + 1e-13 < totals[single_fixed] + totals[triple_increment_fixed] ||
                totals[full_average] + 1e-13 < totals[single_average] + totals[triple_increment_average]) {
                throw std::logic_error("a certified row is absent from the full span");
            }
        }
        return totals;
    }

    void axial(std::array<NativeChain, 4>& chain, std::vector<double>& output) const {
        std::fill(output.begin(), output.end(), 0);
        for (std::size_t r = 0; r < g_.probes.size(); ++r) {
            for (const auto [i, j] : g_.probes[r]) {
                int connected = 0;
                for (auto& native : chain) connected += native.connected(i, j);
                const bool both = key_[i] != absent && key_[j] != absent;
                output[4*r] += both && key_[i] == key_[j];
                output[4*r+1] += both;
                output[4*r+2] += connected / 4.0;
                output[4*r+3] += connected * (connected - 1) / 24.0;
            }
            for (std::size_t i = 0; i < 4; ++i) output[4*r+i] /= g_.probes[r].size();
        }
    }

private:
    struct Support {
        int root;
        double mass;
    };
    struct PairSupport {
        int root_a;
        int root_b;
        double mass;
    };

    const Geometry& g_;
    std::mt19937_64 rng_;
    std::vector<Colors> site_color_;
    std::vector<Word> key_;
    std::array<Clusters, 4> fk_;
    std::array<std::vector<Mass>, 4> masses_;
    std::array<std::vector<int>, 4> touched_;
    std::array<std::array<std::vector<Support>, 4>, 4> supports_;
    RowTable atlas_;
    std::array<Word, 5> cutoff_{};
    const std::array<Colors, 24> permutations_ = permutations();

    void build_masses(Sample& totals) {
        double product = 1;
        for (int color = 0; color < 4; ++color) {
            for (const int root : touched_[color]) masses_[color][root].fill(0);
            touched_[color].clear();
            for (int window = 0; window < 4; ++window) {
                double mark = 0;
                auto& support = supports_[color][window];
                support.clear();
                for (const auto [site, weight] : g_.windows[window]) {
                    const int value = site_color_[site][color];
                    if (value == 0) continue;
                    const int root = fk_[color].root(site);
                    auto& m = masses_[color][root];
                    if (m[0] + m[1] + m[2] + m[3] == 0) touched_[color].push_back(root);
                    if (m[window] == 0) support.push_back({root, 0});
                    m[window] += std::abs(value) * weight;
                    mark += value * weight;
                }
                for (auto& entry : support) entry.mass = masses_[color][entry.root][window];
                if (color == window) product *= mark;
            }
        }
        totals[spin_product_fixed] = product;
    }

    std::array<double, 2> weight(Word key) const {
        std::array<const Mass*, 4> m{};
        for (int color = 0; color < 4; ++color) {
            m[color] = &masses_[color][root_at(key, color)];
            if ((*m[color])[0] + (*m[color])[1] + (*m[color])[2] + (*m[color])[3] == 0) {
                return {0, 0};
            }
        }
        const double fixed = (*m[0])[0] * (*m[1])[1] * (*m[2])[2] * (*m[3])[3];
        double sum = 0;
        for (const auto [a, b, c, d] : permutations_) sum += (*m[0])[a] * (*m[1])[b] * (*m[2])[c] * (*m[3])[d];
        return {fixed, sum / 24};
    }

    void build_rows(Sample& totals) {
        atlas_.clear();
        for (int site = 0; site < g_.volume; ++site) {
            if (!std::all_of(site_color_[site].begin(), site_color_[site].end(),
                             [](int value) { return std::abs(value) == 1; })) {
                key_[site] = absent;
                continue;
            }
            ++totals[corner_sites];
            Colors roots{};
            for (int color = 0; color < 4; ++color) roots[color] = fk_[color].root(site);
            const Word key = pack(roots);
            key_[site] = key;
            atlas_.insert(key, true);
        }
        totals[unique_rows] = atlas_.rows.size();
        for (const auto [key, count] : atlas_.rows) {
            const auto [fixed, average] = weight(key);
            totals[single_fixed] += fixed;
            totals[single_average] += average;
            totals[raw_undeduplicated_average] += count * average;
            totals[positive_rows_fixed] += fixed > 0;
            totals[positive_rows_any] += average > 0;
            totals[repeated_rows] += count > 1;
            if (count > 1) totals[sites_in_repeated_rows] += count;
            totals[max_row_multiplicity] = std::max(totals[max_row_multiplicity], static_cast<double>(count));
        }
    }

    static Word combine(Word a, Word b, Word c) {
        Colors result{};
        for (int color = 0; color < 4; ++color) {
            const int u = root_at(a, color);
            const int v = root_at(b, color);
            const int w = root_at(c, color);
            if (u != v && v != w && u != w) return absent;
            result[color] = u ^ v ^ w;
        }
        return pack(result);
    }

    void add_local_triples(Sample& totals) {
        for (int site = 0; site < g_.volume; ++site) {
            const Word a = key_[site];
            if (a == absent) continue;
            const auto& neighbors = g_.neighbors[site];
            for (int i = 0; i < 6; ++i) {
                if (neighbors[i] < 0) break;
                const Word b = key_[neighbors[i]];
                if (b == absent || b == a) continue;
                for (int j = 0; j < i; ++j) {
                    const Word c = key_[neighbors[j]];
                    if (c == absent || c == b || c == a) continue;
                    const Word candidate = combine(a, b, c);
                    if (candidate == absent) continue;
                    const auto [fixed, average] = weight(candidate);
                    if (average <= 0 || !atlas_.insert(candidate, false)) continue;
                    totals[triple_increment_fixed] += fixed;
                    totals[triple_increment_average] += average;
                    ++totals[supported_triple_rows];
                }
            }
        }
    }

    void full_contact(std::size_t single_rows, Sample& totals) const {
        Quotient quotient(4 * g_.volume);
        for (std::size_t i = 0; i < single_rows; ++i) {
            Colors variables{};
            for (int color = 0; color < 4; ++color) {
                variables[color] = color * g_.volume + root_at(atlas_.rows[i].key, color);
            }
            quotient.insert(variables);
        }
        totals[basis_rank] = quotient.rank;
        std::array<std::vector<Bits>, 4> signature;
        std::array<std::vector<Word>, 4> code;
        for (int color = 0; color < 4; ++color) {
            signature[color].resize(g_.volume);
            code[color].resize(g_.volume);
            for (const int root : touched_[color]) {
                signature[color][root] = quotient.signature(color * g_.volume + root);
                code[color][root] = fingerprint(signature[color][root]);
            }
        }
        for (const auto [a, b, c, d] : permutations_) {
            double total = 0;
            std::unordered_multimap<Word, PairSupport> pair;
            pair.reserve(supports_[0][a].size() * supports_[1][b].size());
            for (const auto [i, mi] : supports_[0][a]) {
                for (const auto [j, mj] : supports_[1][b]) {
                    pair.emplace(code[0][i] ^ code[1][j], PairSupport{i, j, mi * mj});
                }
            }
            for (const auto [k, mk] : supports_[2][c]) {
                for (const auto [l, ml] : supports_[3][d]) {
                    const auto [begin, end] = pair.equal_range(code[2][k] ^ code[3][l]);
                    for (auto tip = begin; tip != end; ++tip) {
                        const auto [i, j, mass] = tip->second;
                        if (exact_match(signature[0][i], signature[1][j], signature[2][k], signature[3][l])) {
                            total += mass * mk * ml;
                        }
                    }
                }
            }
            if (a == 0 && b == 1 && c == 2 && d == 3) totals[full_fixed] = total;
            totals[full_average] += total / 24;
        }
    }
};

void self_test() {
    for (unsigned mask = 0; mask < 16; ++mask) {
        Colors spin{};
        for (int s = 0; s < 4; ++s) spin[s] = (mask >> s & 1u) ? 1 : -1;
        const auto c = transform(spin);
        const int norm = c[0]*c[0] + c[1]*c[1] + c[2]*c[2] + c[3]*c[3];
        if (norm != 4 || (std::abs(c[0]) == 1 && c[0]*c[1]*c[2]*c[3] != 1)) {
            throw std::logic_error("invalid local Hadamard alphabet");
        }
    }
    constexpr std::array<Colors, 3> rows{{{0, 2, 4, 7}, {1, 2, 5, 7}, {0, 3, 5, 6}}};
    Quotient q(8);
    std::array<unsigned, 3> constraints{};
    for (int i = 0; i < 3; ++i) {
        q.insert(rows[i]);
        for (const int variable : rows[i]) constraints[i] ^= 1u << variable;
    }
    for (unsigned query = 0; query < 256; ++query) {
        Word reduce = 0;
        for (int i = 0; i < 8; ++i) {
            if (query >> i & 1u) reduce ^= q.signature(i)[0];
        }
        int satisfying = 0;
        int correlation = 0;
        for (unsigned signs = 0; signs < 256; ++signs) {
            if (std::any_of(constraints.begin(), constraints.end(),
                            [signs](unsigned row) { return std::popcount(signs & row) % 2 != 0; })) continue;
            ++satisfying;
            correlation += std::popcount(signs & query) % 2 == 0 ? 1 : -1;
        }
        if (correlation != (reduce == 0 ? satisfying : 0)) {
            throw std::logic_error("exact GF2 signatures disagree with exhaustive sign enumeration");
        }
    }
    RowTable table(16);
    table.clear();
    if (!table.insert(0, true) || table.insert(0, true) || table.rows[0].count != 2 ||
        !table.insert(pack({0, 1, 2, 3}), false)) {
        throw std::logic_error("row deduplication failed");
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
        if (argc != 12) {
            throw std::invalid_argument("expected side torus|free 4-native-seeds color-FK-seed burn kept full output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        std::array<Word, 5> seed{};
        for (int i = 0; i < 5; ++i) seed[i] = std::stoull(argv[3 + i]);
        const int burn = std::stoi(argv[8]);
        const int kept = std::stoi(argv[9]);
        const bool full = std::stoi(argv[10]) != 0;
        if ((side != 4 && side != 8 && side != 16 && side != 32) ||
            (boundary != "torus" && boundary != "free") || burn < 0 || kept < 1 ||
            (full && side > 8)) {
            throw std::invalid_argument("invalid run parameters");
        }
        auto unique = seed;
        std::sort(unique.begin(), unique.end());
        if (std::adjacent_find(unique.begin(), unique.end()) != unique.end()) {
            throw std::invalid_argument("native and transformed generators must have independent seeds");
        }
        Geometry g(side, boundary == "torus");
        std::array<NativeChain, 4> chain{
            NativeChain(g, seed[0]), NativeChain(g, seed[1]),
            NativeChain(g, seed[2]), NativeChain(g, seed[3]),
        };
        Contact contact(g, seed[4]);
        for (int i = 0; i < burn; ++i) {
            for (auto& replica : chain) replica.sweep();
        }
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        std::vector<double> axial(4 * g.probes.size());
        for (int i = 0; i < kept; ++i) {
            for (auto& replica : chain) replica.sweep();
            const Sample row = contact.measure(chain, full);
            contact.axial(chain, axial);
            out.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
            out.write(reinterpret_cast<const char*>(axial.data()), axial.size() * sizeof(double));
        }
        out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

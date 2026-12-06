#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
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
using Bits = std::vector<Word>;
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

using Bucket = std::vector<Word>;
using Increment = std::array<double, 3>;

class ScaleExperiment {
public:
    ScaleExperiment(const Geometry& geometry, Word seed)
        : g_(geometry), rng_(seed), transformed_(g_.volume),
          fk_{Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume), Clusters(g_.volume)},
          index_(4 * g_.volume, -1) {
        for (auto& colors : masses_) colors.resize(g_.volume);
        for (int i = 1; i <= 4; ++i) {
            cutoff_[i] = static_cast<Word>(-std::expm1(-2 * beta * i) * 0x1p53);
        }
    }

    std::vector<Increment> measure(const std::array<NativeChain, 4>& chains) {
        prepare(chains);
        int cell_count = g_.side / 2;
        std::vector<Bucket> buckets(cell_count * cell_count * cell_count);
        std::vector<Increment> scale(std::bit_width(static_cast<unsigned>(g_.side)));
        seen_.clear();
        for (int i = 0; i < g_.volume; ++i) {
            if (!std::all_of(transformed_[i].begin(), transformed_[i].end(),
                             [](int value) { return std::abs(value) == 1; })) continue;
            Colors root{};
            for (int color = 0; color < 4; ++color) root[color] = fk_[color].root(i);
            const Word key = pack(root);
            const int x = i / (g_.side * g_.side);
            const int y = (i / g_.side) % g_.side;
            const int z = i % g_.side;
            buckets[((x / 2) * cell_count + y / 2) * cell_count + z / 2].push_back(key);
            add(key, scale[0]);
        }
        for (std::size_t level = 1; level < scale.size(); ++level) {
            for (auto& bucket : buckets) {
                std::sort(bucket.begin(), bucket.end());
                bucket.erase(std::unique(bucket.begin(), bucket.end()), bucket.end());
                read_cell(bucket, scale[level]);
            }
            if (cell_count == 1) break;
            const int next_count = cell_count / 2;
            std::vector<Bucket> parents(next_count * next_count * next_count);
            for (int x = 0; x < cell_count; ++x) {
                for (int y = 0; y < cell_count; ++y) {
                    for (int z = 0; z < cell_count; ++z) {
                        auto& parent = parents[((x / 2) * next_count + y / 2) * next_count + z / 2];
                        const auto& child = buckets[(x * cell_count + y) * cell_count + z];
                        parent.insert(parent.end(), child.begin(), child.end());
                    }
                }
            }
            buckets = std::move(parents);
            cell_count = next_count;
        }
        return scale;
    }

private:
    struct Supported {
        int root;
        Word code;
        Bits bits;
    };
    const Geometry& g_;
    std::mt19937_64 rng_;
    std::vector<Colors> transformed_;
    std::array<Clusters, 4> fk_;
    std::array<std::vector<Mass>, 4> masses_;
    std::array<std::vector<int>, 4> touched_;
    std::vector<int> index_;
    std::unordered_set<Word> seen_;
    std::array<Word, 5> cutoff_{};
    const std::array<Colors, 24> permutations_ = permutations();

    void prepare(const std::array<NativeChain, 4>& chains) {
        for (int i = 0; i < g_.volume; ++i) {
            Colors spin{};
            for (int color = 0; color < 4; ++color) spin[color] = 2 * chains[color].spin[i] - 1;
            transformed_[i] = transform(spin);
        }
        for (auto& clusters : fk_) clusters.reset();
        for (const auto [i, j] : g_.edges) {
            for (int color = 0; color < 4; ++color) {
                const int product = transformed_[i][color] * transformed_[j][color];
                if (product > 0 && (rng_() >> 11) < cutoff_[product]) fk_[color].join(i, j);
            }
        }
        for (int color = 0; color < 4; ++color) {
            for (const int root : touched_[color]) masses_[color][root].fill(0);
            touched_[color].clear();
            for (int window = 0; window < 4; ++window) {
                for (const auto [site, weight] : g_.windows[window]) {
                    const int value = transformed_[site][color];
                    if (value == 0) continue;
                    const int root = fk_[color].root(site);
                    auto& m = masses_[color][root];
                    if (m[0] + m[1] + m[2] + m[3] == 0) touched_[color].push_back(root);
                    m[window] += std::abs(value) * weight;
                }
            }
        }
    }

    void add(Word key, Increment& increment) {
        if (seen_.contains(key)) return;
        std::array<const Mass*, 4> m{};
        for (int color = 0; color < 4; ++color) {
            m[color] = &masses_[color][root_at(key, color)];
            if ((*m[color])[0] + (*m[color])[1] + (*m[color])[2] + (*m[color])[3] == 0) return;
        }
        const double fixed = (*m[0])[0] * (*m[1])[1] * (*m[2])[2] * (*m[3])[3];
        double avg = 0;
        if (g_.side <= 8) {
            for (const auto [a, b, c, d] : permutations_) {
                avg += (*m[0])[a] * (*m[1])[b] * (*m[2])[c] * (*m[3])[d];
            }
            avg /= 24;
        }
        if (fixed <= 0 && avg <= 0) return;
        seen_.insert(key);
        increment[0] += fixed;
        increment[1] += avg;
        ++increment[2];
    }

    void read_cell(const Bucket& bucket, Increment& increment) {
        if (bucket.size() < 3) return; // Even numbers of rows cannot give one variable per color.
        std::vector<int> variables;
        std::vector<Colors> rows;
        for (const Word key : bucket) {
            Colors row{};
            for (int color = 0; color < 4; ++color) {
                const int global = color * g_.volume + root_at(key, color);
                if (index_[global] == -1) {
                    index_[global] = static_cast<int>(variables.size());
                    variables.push_back(global);
                }
                row[color] = index_[global];
            }
            rows.push_back(row);
        }
        std::array<std::vector<int>, 4> supported_root;
        for (const int global : variables) {
            const int color = global / g_.volume;
            const int root = global % g_.volume;
            const auto& m = masses_[color][root];
            const bool contributes = g_.side <= 8 ? (m[0] + m[1] + m[2] + m[3] > 0) : m[color] > 0;
            if (contributes) supported_root[color].push_back(root);
        }
        if (std::all_of(supported_root.begin(), supported_root.end(),
                        [](const auto& roots) { return !roots.empty(); })) {
            Quotient quotient(static_cast<int>(variables.size()));
            for (const auto& row : rows) quotient.insert(row);
            std::array<std::vector<Supported>, 4> candidate;
            for (int color = 0; color < 4; ++color) {
                for (const int root : supported_root[color]) {
                    Bits bits = quotient.signature(index_[color * g_.volume + root]);
                    const Word code = fingerprint(bits);
                    candidate[color].push_back({root, code, std::move(bits)});
                }
            }
            match_cells(candidate, increment);
        }
        for (const int global : variables) index_[global] = -1;
    }

    void match_cells(const std::array<std::vector<Supported>, 4>& candidate, Increment& increment) {
        std::unordered_multimap<Word, std::array<const Supported*, 2>> pair;
        pair.reserve(candidate[0].size() * candidate[1].size());
        for (const auto& a : candidate[0]) {
            for (const auto& b : candidate[1]) {
                pair.emplace(a.code ^ b.code, std::array<const Supported*, 2>{&a, &b});
            }
        }
        for (const auto& c : candidate[2]) {
            for (const auto& d : candidate[3]) {
                const auto [first, last] = pair.equal_range(c.code ^ d.code);
                for (auto it = first; it != last; ++it) {
                    const auto [a, b] = it->second;
                    if (exact_match(a->bits, b->bits, c.bits, d.bits)) {
                        add(pack({a->root, b->root, c.root, d.root}), increment);
                    }
                }
            }
        }
    }
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc != 11) {
            throw std::invalid_argument("expected side torus|free 4-native-seeds color-FK-seed burn kept output");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        std::array<Word, 5> seed{};
        for (int i = 0; i < 5; ++i) seed[i] = std::stoull(argv[3 + i]);
        const int burn = std::stoi(argv[8]);
        const int kept = std::stoi(argv[9]);
        if ((side != 8 && side != 16) || (boundary != "torus" && boundary != "free") || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid run parameters");
        }
        auto unique = seed;
        std::sort(unique.begin(), unique.end());
        if (std::adjacent_find(unique.begin(), unique.end()) != unique.end()) {
            throw std::invalid_argument("native and transformed generators must have independent seeds");
        }
        Geometry g(side, boundary == "torus");
        std::array<NativeChain, 4> chain{
            NativeChain(g, seed[0]), NativeChain(g, seed[1]), NativeChain(g, seed[2]), NativeChain(g, seed[3]),
        };
        ScaleExperiment experiment(g, seed[4]);
        for (int i = 0; i < burn; ++i) {
            for (auto& replica : chain) replica.sweep();
        }
        std::ofstream out(argv[10], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < kept; ++i) {
            for (auto& replica : chain) replica.sweep();
            const auto scale = experiment.measure(chain);
            for (const auto& row : scale) {
                out.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
            }
        }
        out.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

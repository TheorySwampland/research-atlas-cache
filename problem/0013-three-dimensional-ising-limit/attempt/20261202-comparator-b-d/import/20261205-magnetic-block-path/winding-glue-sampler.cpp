#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <iterator>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array corners{0, 3, 5, 6};
struct Edge { int a; int b; unsigned seam; };

struct WindowEntry {
    int site;
    double weight;
};

class Geometry {
public:
    explicit Geometry(int side) : side(side), volume(side * side * side) {
        const auto site = [side](int x, int y, int z) { return (x * side + y) * side + z; };
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    edges.push_back({i, site((x + 1) % side, y, z), x + 1 == side ? 1u : 0u});
                    edges.push_back({i, site(x, (y + 1) % side, z), y + 1 == side ? 2u : 0u});
                    edges.push_back({i, site(x, y, (z + 1) % side), z + 1 == side ? 4u : 0u});
                    const std::array xyz{x, y, z};
                    for (int mark = 0; mark < 4; ++mark) {
                        const int corner = corners[mark];
                        double weight = 1;
                        for (int axis = 0; axis < 3; ++axis) {
                            const int center = side / 4 + side / 2 * ((corner >> (2 - axis)) & 1);
                            int distance = std::abs(xyz[axis] - center);
                            distance = std::min(distance, side - distance);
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
        if (static_cast<int>(edges.size()) != 3 * volume) {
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
    std::vector<Edge> edges;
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
        for (const auto& edge : g_.edges) {
            if (spin[edge.a] == spin[edge.b] && (rng_() >> 11) < cutoff_) {
                clusters_.join(edge.a, edge.b);
            }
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
using ChargeMass = std::array<double, 8>;

enum Metric {
    sector_start = 0,
    full_mass = sector_start + 8,
    rank_frequency = full_mass + 1,
    rank_source = rank_frequency + 4,
    twist_partition = rank_source + 4,
    partition_average = twist_partition + 8,
    cycles_only_rank,
    source_tuples,
    record_size
};
using Sample = std::array<double, record_size>;

class ChargeSpace {
public:
    void insert(unsigned charge) {
        for (int i = 2; i >= 0; --i) {
            if (!(charge >> i & 1u)) continue;
            if (pivot_[i] == 0) {
                pivot_[i] = charge;
                ++rank_;
                return;
            }
            charge ^= pivot_[i];
        }
    }

    unsigned remainder(unsigned charge) const {
        for (int i = 2; i >= 0; --i) {
            if (charge >> i & 1u) charge ^= pivot_[i];
        }
        return charge;
    }

    int rank() const { return rank_; }

    bool admits_twist(unsigned t) const {
        return std::all_of(pivot_.begin(), pivot_.end(), [t](unsigned row) {
            return (std::popcount(row & t) & 1) == 0;
        });
    }

    std::vector<unsigned> members() const {
        std::vector<unsigned> out;
        for (unsigned value = 0; value < 8; ++value) {
            if (remainder(value) == 0) out.push_back(value);
        }
        return out;
    }

private:
    std::array<unsigned, 3> pivot_{};
    int rank_ = 0;
};

struct Root {
    int index;
    unsigned phase;
};

class ChargedClusters {
public:
    explicit ChargedClusters(int volume) : parent_(volume), phase_(volume) {}

    void reset() {
        std::fill(parent_.begin(), parent_.end(), -1);
        std::fill(phase_.begin(), phase_.end(), 0);
    }

    Root root(int vertex) {
        if (parent_[vertex] < 0) return {vertex, 0};
        const auto [index, phase] = root(parent_[vertex]);
        parent_[vertex] = index;
        phase_[vertex] ^= phase;
        return {index, phase_[vertex]};
    }

    void join(int a, int b, unsigned crossing, ChargeSpace& charges) {
        auto u = root(a);
        auto v = root(b);
        const unsigned relation = u.phase ^ v.phase ^ crossing;
        if (u.index == v.index) {
            charges.insert(relation);
            return;
        }
        if (parent_[u.index] > parent_[v.index]) std::swap(u, v);
        parent_[u.index] += parent_[v.index];
        parent_[v.index] = u.index;
        phase_[v.index] = relation;
    }

private:
    std::vector<int> parent_;
    std::vector<unsigned> phase_;
};

template<typename First>
Sparse exclusive(First begin, First end, const Sparse& b) {
    Sparse out;
    out.reserve(std::distance(begin, end) + b.size());
    std::set_symmetric_difference(begin, end, b.begin(), b.end(), std::back_inserter(out));
    return out;
}

Sparse exclusive(const Sparse& a, const Sparse& b) {
    return exclusive(a.begin(), a.end(), b);
}

Word fingerprint(const Sparse& variables) {
    Word code = 0;
    for (const int var : variables) code ^= hash(static_cast<Word>(var) + 1);
    return code;
}

struct Signature {
    Sparse residual;
    unsigned charge;
    Word fingerprint;
};

class ChargedCode {
public:
    using Rows = std::vector<std::pair<Word, unsigned>>;

    ChargedCode(int volume, const Rows& rows, ChargeSpace& charges) : volume_(volume), index_(4*volume, -1) {
        std::vector<int> degree(index_.size());
        std::vector<int> globals;
        for (const auto [key, phase] : rows) {
            for (int c = 0; c < 4; ++c) {
                const int global = c * volume + root_at(key, c);
                if (degree[global]++ == 0) globals.push_back(global);
            }
        }
        std::sort(globals.begin(), globals.end(), [&degree](int a, int b) {
            if (degree[a] != degree[b]) return degree[a] < degree[b];
            return a < b;
        });
        for (std::size_t i = 0; i < globals.size(); ++i) index_[globals[i]] = static_cast<int>(i);
        pivot_.resize(globals.size());
        for (const auto [key, phase] : rows) {
            Sparse variables;
            for (int c = 0; c < 4; ++c) variables.push_back(index_[c*volume + root_at(key, c)]);
            std::sort(variables.begin(), variables.end());
            insert(std::move(variables), phase, charges);
        }
    }

    bool occurs(int c, int root) const { return index_[c*volume_ + root] >= 0; }

    Signature signature(int c, int root) const {
        const int var = index_[c*volume_ + root];
        if (var < 0) throw std::logic_error("signature requested for a variable absent from corner rows");
        Sparse residual;
        Sparse state{var};
        unsigned charge = 0;
        std::size_t cursor = 0;
        while (cursor < state.size()) {
            const auto& pivot = pivot_[state[cursor]];
            if (pivot.vars.empty()) {
                residual.push_back(state[cursor++]);
                continue;
            }
            charge ^= pivot.charge;
            state = exclusive(state.begin() + cursor, state.end(), pivot.vars);
            cursor = 0;
        }
        const Word code = fingerprint(residual);
        return {std::move(residual), charge, code};
    }

private:
    struct Relation {
        Sparse vars;
        unsigned charge = 0;
    };
    int volume_;
    std::vector<int> index_;
    std::vector<Relation> pivot_;

    void insert(Sparse vars, unsigned charge, ChargeSpace& charges) {
        while (!vars.empty()) {
            const int lead = vars.front();
            auto& pivot = pivot_[lead];
            if (pivot.vars.empty()) {
                pivot = {std::move(vars), charge};
                return;
            }
            charge ^= pivot.charge;
            vars = exclusive(vars, pivot.vars);
        }
        // A dependent condensed sign equation can still constrain the twist.
        charges.insert(charge);
    }
};

ChargeMass convolve(const ChargeMass& a, const ChargeMass& b) {
    ChargeMass x{};
    for (unsigned i = 0; i < 8; ++i) {
        if (a[i] == 0) continue;
        for (unsigned j = 0; j < 8; ++j) {
            if (b[j] == 0) continue;
            x[i ^ j] += a[i] * b[j];
        }
    }
    return x;
}

class WindingExperiment {
public:
    WindingExperiment(const Geometry& geometry, Word seed)
        : g_(geometry), rng_(seed), colored_(g_.volume),
          fk_{ChargedClusters(g_.volume), ChargedClusters(g_.volume),
              ChargedClusters(g_.volume), ChargedClusters(g_.volume)} {
        for (auto& sc : masses_) sc.resize(g_.volume);
        for (int a = 1; a <= 4; ++a) cutoff_[a] = static_cast<Word>(-std::expm1(-2 * beta * a) * 0x1p53);
    }

    Sample measure(const std::array<NativeChain, 4>& chains) {
        ChargeSpace charges;
        bonds(chains, charges);
        const int raw_rank = charges.rank();
        auto rows = corner_rows(charges);
        const ChargedCode code(g_.volume, rows, charges);
        const auto winding = charges.members();
        const double relative_mass = 1.0 / winding.size();
        build_masses(charges);
        Sample x{};
        x[rank_frequency + charges.rank()] = 1;
        x[partition_average] = relative_mass;
        x[cycles_only_rank] = raw_rank;
        for (unsigned t = 0; t < 8; ++t) x[twist_partition + t] = charges.admits_twist(t);
        evaluate(code, charges, winding, relative_mass, x);
        x[rank_source + charges.rank()] = x[full_mass];
        const double sum = std::accumulate(x.begin() + sector_start, x.begin() + full_mass, 0.0);
        const double twist = std::accumulate(x.begin() + twist_partition, x.begin() + partition_average, 0.0);
        if (std::abs(sum - x[full_mass]) > 1e-12 * (1 + x[full_mass]) ||
            twist != 8 * relative_mass) throw std::logic_error("per-sample sector normalization mismatch");
        return x;
    }

private:
    struct Profile {
        std::array<double, 4> total{};
        std::array<ChargeMass, 4> phases{};
    };
    struct RootSignature {
        int root;
        Signature sig;
    };
    struct PairSignature {
        const RootSignature* a;
        const RootSignature* b;
        Sparse residual;
    };

    const Geometry& g_;
    std::mt19937_64 rng_;
    std::vector<Colors> colored_;
    std::array<ChargedClusters, 4> fk_;
    std::array<std::vector<Profile>, 4> masses_;
    std::array<std::vector<int>, 4> touched_;
    std::array<Word, 5> cutoff_{};
    const std::array<Colors, 24> permutations_ = permutations();

    void bonds(const std::array<NativeChain, 4>& chains, ChargeSpace& charges) {
        for (int i = 0; i < g_.volume; ++i) {
            Colors spin{};
            for (int c = 0; c < 4; ++c) spin[c] = 2 * chains[c].spin[i] - 1;
            colored_[i] = transform(spin);
        }
        for (auto& f : fk_) f.reset();
        for (const auto [i, j, seam] : g_.edges) {
            for (int c = 0; c < 4; ++c) {
                const int product = colored_[i][c] * colored_[j][c];
                if (product > 0 && (rng_() >> 11) < cutoff_[product]) fk_[c].join(i, j, seam, charges);
            }
        }
    }

    ChargedCode::Rows corner_rows(ChargeSpace& charges) {
        std::unordered_map<Word, unsigned> unique;
        for (int i = 0; i < g_.volume; ++i) {
            if (std::abs(colored_[i][0]) != 1) continue;
            Colors root{};
            unsigned phase = 0;
            for (int c = 0; c < 4; ++c) {
                const auto signed_root = fk_[c].root(i);
                root[c] = signed_root.index;
                phase ^= signed_root.phase;
            }
            auto [at, inserted] = unique.try_emplace(pack(root), phase);
            if (!inserted) charges.insert(at->second ^ phase);
        }
        ChargedCode::Rows ordered(unique.begin(), unique.end());
        std::sort(ordered.begin(), ordered.end());
        return ordered;
    }

    void build_masses(const ChargeSpace& charges) {
        for (int c = 0; c < 4; ++c) {
            for (const int root : touched_[c]) masses_[c][root] = {};
            touched_[c].clear();
            for (int w = 0; w < 4; ++w) {
                for (const auto [i, weight] : g_.windows[w]) {
                    if (colored_[i][c] == 0) continue;
                    const auto [root, phase] = fk_[c].root(i);
                    auto& profile = masses_[c][root];
                    const auto& total = profile.total;
                    if (total[0] + total[1] + total[2] + total[3] == 0) touched_[c].push_back(root);
                    const double amplitude_mass = weight * std::abs(colored_[i][c]);
                    profile.total[w] += amplitude_mass;
                    profile.phases[w][charges.remainder(phase)] += amplitude_mass;
                }
            }
        }
    }

    void evaluate(const ChargedCode& code, const ChargeSpace& charges, const std::vector<unsigned>& winding,
                  double relative_mass, Sample& totals) const {
        std::array<std::vector<RootSignature>, 4> supported;
        for (int c = 0; c < 4; ++c) {
            for (const int root : touched_[c]) {
                if (g_.side > 8 && masses_[c][root].total[c] == 0) continue;
                if (code.occurs(c, root)) supported[c].push_back({root, code.signature(c, root)});
            }
        }
        std::unordered_multimap<Word, PairSignature> pair;
        pair.reserve(supported[0].size() * supported[1].size());
        for (const auto& a : supported[0]) {
            for (const auto& b : supported[1]) {
                pair.emplace(a.sig.fingerprint ^ b.sig.fingerprint,
                             PairSignature{&a, &b, exclusive(a.sig.residual, b.sig.residual)});
            }
        }
        for (const auto& c : supported[2]) {
            for (const auto& d : supported[3]) {
                const auto [begin, end] = pair.equal_range(c.sig.fingerprint ^ d.sig.fingerprint);
                if (begin == end) continue;
                const auto residual = exclusive(c.sig.residual, d.sig.residual);
                for (auto candidate = begin; candidate != end; ++candidate) {
                    const auto& [a, b, left] = candidate->second;
                    if (left != residual) continue;
                    const unsigned offset = charges.remainder(a->sig.charge ^ b->sig.charge ^
                                                              c.sig.charge ^ d.sig.charge);
                    const std::array profiles{&masses_[0][a->root], &masses_[1][b->root],
                                              &masses_[2][c.root], &masses_[3][d.root]};
                    const double before = totals[full_mass];
                    if (g_.side > 8) {
                        add(profiles, {0, 1, 2, 3}, relative_mass, 1, offset, winding, totals);
                    } else {
                        for (const auto& permutation : permutations_) {
                            add(profiles, permutation, relative_mass, 1.0 / 24, offset, winding, totals);
                        }
                    }
                    totals[source_tuples] += totals[full_mass] > before;
                }
            }
        }
    }

    static void add(const std::array<const Profile*, 4>& profiles, const Colors& windows, double relative_mass,
                    double average, unsigned offset, const std::vector<unsigned>& winding, Sample& totals) {
        double mass = average;
        for (int c = 0; c < 4; ++c) mass *= profiles[c]->total[windows[c]];
        if (mass <= 0) return;
        totals[full_mass] += mass;
        if (winding.size() == 8) {
            for (unsigned h = 0; h < 8; ++h) totals[h] += mass * relative_mass;
            return;
        }
        const auto x = convolve(profiles[0]->phases[windows[0]], profiles[1]->phases[windows[1]]);
        const auto y = convolve(profiles[2]->phases[windows[2]], profiles[3]->phases[windows[3]]);
        const auto carry = convolve(x, y);
        for (unsigned quotient = 0; quotient < 8; ++quotient) {
            const double weighted = carry[quotient] * average * relative_mass;
            if (weighted == 0) continue;
            for (const unsigned loop : winding) totals[quotient ^ loop ^ offset] += weighted;
        }
    }
};

class DenseCheck {
public:
    bool insert(unsigned value) {
        for (int i = 31; i >= 0; --i) {
            if (!(value >> i & 1u)) continue;
            if (!pivot_[i]) {
                pivot_[i] = value;
                ++rank;
                return true;
            }
            value ^= pivot_[i];
        }
        return false;
    }

    bool contains(unsigned value) const {
        for (int i = 31; i >= 0; --i) {
            if (value >> i & 1u) value ^= pivot_[i];
        }
        return value == 0;
    }

    int rank = 0;

private:
    std::array<unsigned, 32> pivot_{};
};

void self_test() {
    constexpr int site_count = 3;
    constexpr int n = 4 * site_count;
    std::mt19937_64 rng(20261205);
    int rank_coverage = 0;
    for (int graph = 0; graph < 60; ++graph) {
        std::array<ChargedClusters, 4> ds{
            ChargedClusters(site_count), ChargedClusters(site_count),
            ChargedClusters(site_count), ChargedClusters(site_count)
        };
        for (auto& color : ds) color.reset();
        ChargeSpace charges;
        DenseCheck plain;
        DenseCheck augmented;
        for (int c = 0; c < 4; ++c) {
            for (int i = 0; i < 3; ++i) {
                const int j = (i + 1) % 3;
                if (rng() % 2 == 0) continue;
                const unsigned phase = rng() % 8;
                const unsigned row = (1u << (c*3 + i)) | (1u << (c*3 + j));
                plain.insert(row);
                augmented.insert(row | (phase << n));
                ds[c].join(i, j, phase, charges);
            }
        }
        ChargedCode::Rows corners;
        for (int i = 0; i < 3; ++i) {
            if (rng() % 2 == 0) continue;
            unsigned row = 0;
            unsigned phase = 0;
            Colors roots{};
            for (int c = 0; c < 4; ++c) {
                row |= 1u << (c*3 + i);
                const auto x = ds[c].root(i);
                roots[c] = x.index;
                phase ^= x.phase;
            }
            plain.insert(row);
            augmented.insert(row);
            corners.push_back({pack(roots), phase});
        }
        const ChargedCode code(site_count, corners, charges);
        if (augmented.rank - plain.rank != charges.rank()) {
            throw std::logic_error("charged contraction loses a winding rank");
        }
        rank_coverage |= 1 << charges.rank();
        for (int a = 0; a < 3; ++a) for (int b = 0; b < 3; ++b) {
            for (int c = 0; c < 3; ++c) for (int d = 0; d < 3; ++d) {
                const Colors sites{a, b, c, d};
                Sparse residual;
                unsigned h = 0;
                unsigned v = 0;
                bool possible = true;
                for (int color = 0; color < 4; ++color) {
                    v |= 1u << (color*3 + sites[color]);
                    const auto [root, phase] = ds[color].root(sites[color]);
                    if (!code.occurs(color, root)) { possible = false; continue; }
                    const auto signature = code.signature(color, root);
                    residual = exclusive(residual, signature.residual);
                    h ^= phase ^ signature.charge;
                }
                for (unsigned t = 0; t < 8; ++t) {
                    const bool in_coset = possible && residual.empty() && charges.remainder(t ^ h) == 0;
                    if (in_coset != augmented.contains(v | (t << n))) {
                        throw std::logic_error("charged source coset differs from full vertex elimination");
                    }
                }
            }
        }
    }
    if (rank_coverage != 15) throw std::logic_error("fixture does not cover all charge ranks");
}

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        if (argc != 10) throw std::invalid_argument("expected side 4-native-seeds color-FK-seed burn kept output");
        const int side = std::stoi(argv[1]);
        std::array<Word, 5> seed{};
        for (int i = 0; i < 5; ++i) seed[i] = std::stoull(argv[2 + i]);
        const int burn = std::stoi(argv[7]);
        const int kept = std::stoi(argv[8]);
        if ((side != 8 && side != 16 && side != 32) || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid winding simulation parameters");
        }
        auto sorted = seed;
        std::sort(sorted.begin(), sorted.end());
        if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end()) {
            throw std::invalid_argument("all replicas and transformed bonds must have independent seeds");
        }
        const Geometry geometry(side);
        std::array<NativeChain, 4> chain{
            NativeChain(geometry, seed[0]), NativeChain(geometry, seed[1]),
            NativeChain(geometry, seed[2]), NativeChain(geometry, seed[3]),
        };
        WindingExperiment sample(geometry, seed[4]);
        for (int i = 0; i < burn; ++i) for (auto& replica : chain) replica.sweep();
        std::ofstream out(argv[9], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < kept; ++i) {
            for (auto& replica : chain) replica.sweep();
            const Sample row = sample.measure(chain);
            out.write(reinterpret_cast<const char*>(row.data()), row.size() * sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

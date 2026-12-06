#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <random>
#include <stdexcept>
#include <string_view>
#include <unordered_map>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
constexpr std::array marked{0, 3, 5, 6};
constexpr int cftp_cap = 32;
using Word = std::uint64_t;
using Spin = std::array<int, 4>;
using Sparse = std::vector<int>;
using Sample = std::array<double, 28>;

struct Entry { int site; double weight; };
struct Edge { int a; int b; };

double uniform(std::mt19937_64& rng) { return static_cast<double>(rng() >> 11)*0x1p-53; }

class Dsu {
public:
    explicit Dsu(int size) : parent(size, -1) {}
    int root(int x) {
        while (parent[x] >= 0) {
            if (parent[parent[x]] >= 0) parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
    bool root_vertex(int x) const { return parent[x] < 0; }
    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent[a] > parent[b]) std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }
private:
    std::vector<int> parent;
};

struct Geometry {
    int side, volume;
    std::vector<Edge> edges;
    std::array<std::vector<Entry>, 4> windows;

    Geometry(int l, bool periodic) : side(l), volume(l*l*l) {
        for (int i = 0; i < volume; ++i) {
            auto xyz = coordinate(i);
            for (int axis = 0; axis < 3; ++axis) {
                auto near = xyz;
                if (++near[axis] == side && !periodic) continue;
                near[axis] %= side;
                edges.push_back({i, (near[0]*side+near[1])*side+near[2]});
            }
            for (int mark = 0; mark < 4; ++mark) {
                double weight = 1;
                for (int axis = 0; axis < 3; ++axis) {
                    const int center = side/4 + (side/2)*((marked[mark] >> (2-axis)) & 1);
                    int distance = std::abs(xyz[axis]-center);
                    if (periodic) distance = std::min(distance, side-distance);
                    if (6*distance >= side) { weight = 0; break; }
                    const double r = 6.*distance/side;
                    weight *= std::exp(1-1/(1-r*r));
                }
                if (weight > 0) windows[mark].push_back({i, weight});
            }
        }
        for (auto& window : windows) {
            double total = 0;
            for (auto entry : window) total += entry.weight;
            for (auto& entry : window) entry.weight /= total;
        }
    }

    std::array<int, 3> coordinate(int i) const { return {i/(side*side), (i/side)%side, i%side}; }
};

class Chain {
public:
    std::vector<int> spin;
    Chain(const Geometry& geometry, Word seed) : spin(geometry.volume), g(geometry), rng(seed), sign(g.volume) {
        for (auto& s : spin) s = (rng() >> 63) ? 1 : -1;
    }
    void sweep() {
        Dsu clusters(g.volume);
        for (auto edge : g.edges) {
            if (spin[edge.a] == spin[edge.b] && uniform(rng) < probability) clusters.join(edge.a, edge.b);
        }
        for (int i = 0; i < g.volume; ++i) if (clusters.root_vertex(i)) sign[i] = (rng() >> 63) ? 1 : -1;
        for (int i = 0; i < g.volume; ++i) spin[i] = sign[clusters.root(i)];
    }
private:
    const Geometry& g;
    std::mt19937_64 rng;
    std::vector<int> sign;
    const double probability = -std::expm1(-2*beta);
};

Spin transform(const Spin& x) {
    const auto [a,b,c,d] = x;
    return {(a+b+c+d)/2, (a+b-c-d)/2, (a-b+c-d)/2, (-a+b+c-d)/2};
}

struct ColoredEdge {
    int a, b, color;
    double lo, hi;
    bool compatible;
};

template<unsigned words> using Row = std::array<Word, words>;

template<unsigned words> unsigned leading(const Row<words>& row) {
    for (unsigned i = 0; i < words; ++i) {
        if (row[i]) return 64*i + std::countr_zero(row[i]);
    }
    return words*64;
}

template<unsigned words> class Rank {
public:
    void clear() { ++epoch; }
    bool insert(Row<words> row) {
        for (unsigned lead = leading<words>(row); lead < words*64; lead = leading<words>(row)) {
            if (stamp[lead] != epoch) {
                stamp[lead] = epoch;
                pivots[lead] = row;
                return true;
            }
            for (unsigned i = lead/64; i < words; ++i) row[i] ^= pivots[lead][i];
        }
        return false;
    }
private:
    unsigned epoch = 1;
    std::array<unsigned, 64*words> stamp{};
    std::array<Row<words>, 64*words> pivots;
};

// Quotient by the local product row at a corner: its fourth sign is the
// sum of the first three. Axis sites have just the one nonzero color.
template<unsigned words> void add_endpoint(Row<words>& row, int index, int color, bool corner) {
    if (corner && color == 3) {
        for (int c = 0; c < 3; ++c) row[(4*index+c)/64] ^= Word{1} << ((4*index+c)%64);
    } else {
        row[(4*index+color)/64] ^= Word{1} << ((4*index+color)%64);
    }
}

struct GroupCheck { int groups = 0; int failures = 0; int past = 0; };

class PastUniforms {
public:
    PastUniforms(std::vector<double> last, std::mt19937_64& rng) : rng(rng) {
        sweeps.push_back(std::move(last));
    }
    void require(int horizon) {
        const auto edges = sweeps.front().size();
        while (static_cast<int>(sweeps.size()) < horizon) {
            sweeps.emplace_back(edges);
            for (double& u : sweeps.back()) u = uniform(rng);
        }
    }
    const std::vector<double>& operator[](int t) const { return sweeps[t]; }
private:
    std::vector<std::vector<double>> sweeps;
    std::mt19937_64& rng;
};

template<unsigned words> struct LocalEdge { int index; Row<words> relation; };

template<unsigned words> void cftp_group(const std::vector<LocalEdge<words>>& local,
                                        const std::vector<ColoredEdge>& edges,
                                        PastUniforms& past,
                                        std::vector<std::uint8_t>& output, GroupCheck& check) {
    if (local.empty()) return;
    ++check.groups;
    std::vector<std::uint8_t> low, high;
    Rank<words> rank;
    const auto sweep = [&](std::vector<std::uint8_t>& chain, const std::vector<double>& uniforms) {
        for (std::size_t i = 0; i < local.size(); ++i) {
            const auto [lo, hi] = std::array{edges[local[i].index].lo, edges[local[i].index].hi};
            const double u = uniforms[local[i].index];
            if (u < lo) chain[i] = 1;
            else if (u >= hi) chain[i] = 0;
            else {
                rank.clear();
                for (std::size_t k = 0; k < chain.size(); ++k) {
                    if (k != i && chain[k]) rank.insert(local[k].relation);
                }
                chain[i] = !rank.insert(local[i].relation);
            }
        }
    };
    bool coalesced = false;
    int horizon = 1;
    for (;;) {
        past.require(horizon);
        low.assign(local.size(), 0);
        high.assign(local.size(), 1);
        for (int t = horizon-1; t >= 0; --t) {
            sweep(low, past[t]);
            sweep(high, past[t]);
        }
        for (std::size_t i = 0; i < low.size(); ++i) {
            if (low[i] > high[i]) throw std::runtime_error("conditional bond heat bath failed monotonicity");
        }
        coalesced = low == high;
        if (coalesced || horizon >= cftp_cap) break;
        horizon *= 2;
    }
    check.past = std::max(check.past, horizon);
    check.failures += !coalesced;
    for (std::size_t i = 0; i < low.size(); ++i) {
        if (output[local[i].index] > low[i]) throw std::runtime_error("cut law fell below spanning independent lower coupling");
        output[local[i].index] = low[i];
    }
}

template<unsigned words> std::vector<std::uint8_t> cut_sample(
    const Geometry& g, const std::vector<Spin>& amplitudes, const std::vector<ColoredEdge>& edges,
    PastUniforms& past, const std::vector<std::uint8_t>& independent, int width, GroupCheck& check) {
    const int tiles = g.side/width;
    std::vector<std::vector<LocalEdge<words>>> groups(tiles*tiles*tiles);
    const auto locate = [width, tiles, &g](int i) {
        const auto [x,y,z] = g.coordinate(i);
        const int group = ((x/width)*tiles+y/width)*tiles+z/width;
        const int local = ((x%width)*width+y%width)*width+z%width;
        return std::array{group, local};
    };
    for (std::size_t i = 0; i < edges.size(); ++i) {
        const auto& edge = edges[i];
        const auto [box_a, a] = locate(edge.a);
        const auto [box_b, b] = locate(edge.b);
        if (box_a != box_b) continue;
        Row<words> row{};
        add_endpoint<words>(row, a, edge.color, amplitudes[edge.a][0] == 1);
        add_endpoint<words>(row, b, edge.color, amplitudes[edge.b][0] == 1);
        groups[box_a].push_back({static_cast<int>(i), row});
    }
    auto output = independent;
    for (const auto& group : groups) cftp_group<words>(group, edges, past, output, check);
    return output;
}

int tile(const Geometry& g, int site, int width) {
    const auto [x,y,z] = g.coordinate(site);
    const int tiles = g.side/width;
    return ((x/width)*tiles+y/width)*tiles+z/width;
}

template<class Select> void add_ranked_interfaces(const Geometry& g, const std::vector<Spin>& amplitude,
                                                 const std::vector<ColoredEdge>& edges, PastUniforms& past,
                                                 Select select, std::vector<std::uint8_t>& output, GroupCheck& check) {
    // Interface-only spatial components contain at most one step along each
    // coordinate at width >= 2. The width-one subcut stays inside a side-two cube.
    Dsu components(g.volume);
    std::vector<int> selected;
    for (std::size_t i = 0; i < edges.size(); ++i) {
        if (!select(edges[i])) continue;
        selected.push_back(static_cast<int>(i));
        components.join(edges[i].a, edges[i].b);
    }
    std::vector<std::vector<LocalEdge<1>>> groups(g.volume);
    std::vector<int> index(g.volume, -1), next(g.volume, 0);
    for (int i : selected) {
        const auto& edge = edges[i];
        const int group = components.root(edge.a);
        for (int endpoint : {edge.a, edge.b}) {
            if (index[endpoint] < 0) index[endpoint] = next[group]++;
        }
        if (next[group] > 8) throw std::runtime_error("interface component exceeds its eight-site geometry bound");
        Row<1> row{};
        add_endpoint<1>(row, index[edge.a], edge.color, amplitude[edge.a][0] == 1);
        add_endpoint<1>(row, index[edge.b], edge.color, amplitude[edge.b][0] == 1);
        groups[group].push_back({i, row});
    }
    for (const auto& group : groups) cftp_group<1>(group, edges, past, output, check);
}

Sparse difference(const Sparse& a, const Sparse& b) {
    Sparse out;
    out.reserve(a.size()+b.size());
    std::set_symmetric_difference(a.begin(), a.end(), b.begin(), b.end(), std::back_inserter(out));
    return out;
}

Word hash_var(Word x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30))*0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27))*0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

class Relations {
public:
    explicit Relations(int size) : pivot(size), touched(size, false) {}
    void add(Sparse row) {
        for (int k : row) touched[k] = true;
        while (!row.empty()) {
            auto& previous = pivot[row.front()];
            if (previous.empty()) { previous = std::move(row); return; }
            row = difference(row, previous);
        }
    }
    bool active(int k) const { return touched[k]; }
    Sparse signature(int k) const {
        Sparse form{k}, residual;
        while (!form.empty()) {
            if (pivot[form.front()].empty()) {
                residual.push_back(form.front());
                form.erase(form.begin());
            } else form = difference(form, pivot[form.front()]);
        }
        return residual;
    }
private:
    std::vector<Sparse> pivot;
    std::vector<bool> touched;
};

struct Source {
    std::array<double, 4> mass{};
    Sparse signature;
    Word hash = 0;
};

double contact(const Geometry& g, const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
               const std::vector<std::uint8_t>& open) {
    const int volume = g.volume;
    Dsu cluster(4*volume);
    for (std::size_t i = 0; i < edges.size(); ++i) {
        if (open[i]) cluster.join(edges[i].a + edges[i].color*volume, edges[i].b + edges[i].color*volume);
    }
    Relations relations(4*volume);
    for (int v = 0; v < volume; ++v) {
        if (r[v][0] == 1) {
            relations.add({cluster.root(v), cluster.root(volume+v), cluster.root(2*volume+v),
                           cluster.root(3*volume+v)});
        }
    }
    std::array<std::vector<Source>, 4> sources;
    std::vector<int> root_index(4*volume, -1);
    for (int c = 0; c < 4; ++c) {
        for (int i = 0; i < 4; ++i) {
            for (auto entry : g.windows[i]) {
                if (!r[entry.site][c]) continue;
                const int root = cluster.root(c*volume+entry.site);
                if (!relations.active(root)) continue;
                if (root_index[root] < 0) {
                    root_index[root] = sources[c].size();
                    Source row;
                    row.signature = relations.signature(root);
                    for (int k : row.signature) row.hash ^= hash_var(k);
                    sources[c].push_back(std::move(row));
                }
                sources[c][root_index[root]].mass[i] += entry.weight*r[entry.site][c];
            }
        }
        if (sources[c].empty()) return 0.;
    }
    struct Pair { const Source* a; const Source* b; Sparse signature; };
    std::unordered_multimap<Word, Pair> left;
    left.reserve(sources[0].size()*sources[1].size());
    for (const auto& a : sources[0]) {
        for (const auto& b : sources[1]) left.emplace(a.hash^b.hash, Pair{&a, &b, difference(a.signature,b.signature)});
    }
    double sum = 0.;
    for (const auto& c : sources[2]) {
        for (const auto& d : sources[3]) {
            const auto [start, end] = left.equal_range(c.hash^d.hash);
            if (start == end) continue;
            const auto target = difference(c.signature, d.signature);
            for (auto it = start; it != end; ++it) {
                const auto& [a, b, signature] = it->second;
                if (signature != target) continue;
                std::array<int, 4> order{0,1,2,3};
                do {
                    sum += a->mass[order[0]]*b->mass[order[1]]*c.mass[order[2]]*d.mass[order[3]];
                } while (std::next_permutation(order.begin(), order.end()));
            }
        }
    }
    return sum/24.;
}

class Trial {
public:
    Trial(const Geometry& geometry, Word seed) : g(geometry), rng(seed), amplitude(g.volume), color(g.volume) {}

    Sample measure(const std::array<Chain, 4>& chains) {
        std::vector<ColoredEdge> edges;
        for (int i = 0; i < g.volume; ++i) {
            color[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(color[i][c]);
        }
        for (auto [a,b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int mult = amplitude[a][c]*amplitude[b][c];
                if (mult == 0) continue;
                edges.push_back({a,b,c,std::tanh(beta*mult),-std::expm1(-2*beta*mult),color[a][c]*color[b][c] > 0});
            }
        }
        std::vector<double> last(edges.size());
        std::vector<std::uint8_t> independent(edges.size()), original(edges.size()), es_upper(edges.size());
        for (std::size_t i = 0; i < edges.size(); ++i) {
            last[i] = uniform(rng);
            independent[i] = last[i] < edges[i].lo;
            es_upper[i] = uniform(rng) < edges[i].hi;
            original[i] = edges[i].compatible && es_upper[i];
        }
        GroupCheck top_check, deep_check;
        PastUniforms past(std::move(last), rng);
        const auto top = g.side == 4 ? cut_sample<1>(g, amplitude, edges, past, independent, 2, top_check)
                                     : cut_sample<4>(g, amplitude, edges, past, independent, 4, top_check);
        const auto deep = g.side == 4 ? independent : cut_sample<1>(g, amplitude, edges, past, independent, 2, deep_check);
        for (std::size_t i = 0; i < edges.size(); ++i) {
            if (deep[i] > top[i]) throw std::runtime_error("nested cuts failed the common monotone coupling");
        }
        const auto top_cross = [&g=g](const ColoredEdge& e) {
            return tile(g, e.a, g.side/2) != tile(g, e.b, g.side/2);
        };
        auto full_one = top;
        auto full_two = deep;
        GroupCheck top_interface, deep_interface;
        add_ranked_interfaces(g, amplitude, edges, past, top_cross, full_one, top_interface);
        for (std::size_t i = 0; i < edges.size(); ++i) if (top_cross(edges[i])) full_two[i] = full_one[i];
        const auto inner_cross = [&g=g, &top_cross](const ColoredEdge& e) {
            return !top_cross(e) && tile(g, e.a, g.side/4) != tile(g, e.b, g.side/4);
        };
        add_ranked_interfaces(g, amplitude, edges, past, inner_cross, full_two, deep_interface);
        for (std::size_t i = 0; i < edges.size(); ++i) {
            if (full_two[i] > full_one[i]) throw std::runtime_error("ranked interface failed nested monotonicity");
            if (g.side == 4 && full_two[i] != full_one[i]) throw std::runtime_error("width-one inner cut must leave the side-two law intact");
        }
        const double base = contact(g, amplitude, edges, independent);
        const double one = contact(g, amplitude, edges, top);
        const double two = g.side == 4 ? base : contact(g, amplitude, edges, deep);
        const double ranked_one = contact(g, amplitude, edges, full_one);
        const double ranked_two = g.side == 4 ? ranked_one : contact(g, amplitude, edges, full_two);
        const double native = contact(g, amplitude, edges, original);
        const double upper = contact(g, amplitude, edges, es_upper);
        if (one+1e-14 < two || two+1e-14 < base || upper+1e-14 < native || ranked_one+1e-14 < ranked_two
                || ranked_one+1e-14 < one || ranked_two+1e-14 < two) {
            throw std::runtime_error("four-window witness failed monotonicity in the common geometry");
        }
        const auto count = [](const auto& flags) { return std::count(flags.begin(), flags.end(), 1); };
        const double raw = direct();
        return {native, one, two, base, upper, raw,
                double(count(original)), double(count(top)), double(count(deep)), double(count(independent)),
                double(count(es_upper)), double(edges.size()),
                double(top_check.groups), double(top_check.failures), double(top_check.past),
                double(deep_check.groups), double(deep_check.failures), double(deep_check.past),
                ranked_one, ranked_two, double(count(full_one)), double(count(full_two)),
                double(top_interface.groups), double(top_interface.failures), double(top_interface.past),
                double(deep_interface.groups), double(deep_interface.failures), double(deep_interface.past)};
    }

private:
    const Geometry& g;
    std::mt19937_64 rng;
    std::vector<Spin> amplitude, color;

    double direct() const {
        double value = 1.;
        for (int k = 0; k < 4; ++k) {
            double item = 0;
            for (auto entry : g.windows[k]) item += entry.weight*color[entry.site][k];
            value *= item;
        }
        return value;
    }
};

void self_test() {
    std::array<Row<1>, 4> relation{};
    for (int c = 0; c < 4; ++c) {
        add_endpoint<1>(relation[c], 0, c, true);
        add_endpoint<1>(relation[c], 1, c, true);
    }
    for (int e = 0; e < 4; ++e) {
        Rank<1> rank;
        for (int k = 0; k < 4; ++k) if (k != e && !rank.insert(relation[k])) throw std::runtime_error("two-corner toy has a rank loss before the fourth edge");
        if (rank.insert(relation[e])) throw std::runtime_error("two-corner toy needs a dependent fourth edge");
    }
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") { self_test(); return 0; }
        if (argc != 11) throw std::invalid_argument("expected side boundary four seeds bond seed burn kept output");
        const int side = std::stoi(argv[1]);
        const std::string_view boundary(argv[2]);
        if ((side != 4 && side != 8) || (boundary != "free" && boundary != "torus")) throw std::invalid_argument("invalid box");
        const Geometry g(side, boundary == "torus");
        std::array<Chain, 4> chains{Chain(g, std::stoull(argv[3])), Chain(g, std::stoull(argv[4])),
                                   Chain(g, std::stoull(argv[5])), Chain(g, std::stoull(argv[6]))};
        Trial trial(g, std::stoull(argv[7]));
        const int burn = std::stoi(argv[8]), kept = std::stoi(argv[9]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid chain length");
        std::ofstream output(argv[10], std::ios::binary);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write rank glue rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

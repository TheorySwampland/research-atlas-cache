// Simultaneous physical four-window feasibility for the two color charges.
#include "rank-wire-joint-path.inc"
#include "rank-wire-joint-quotient.inc"

#include <chrono>

namespace wire_joint {

constexpr int members = 16, columns = 14, fields = 45;
constexpr std::array u{0, 0, 2, 2}, v{0, 1, 2, 3};
using Data = std::array<double, fields>;
using Reading = std::array<double, 6>;
using Clock = std::chrono::steady_clock;

struct Atom {
    std::array<int, 2> labels;
    double mass;
};
using Windows = std::array<std::vector<Atom>, 4>;

class Labels {
public:
    Labels(int size, const std::vector<wire_scale::RowSupport>& rows)
        : size(size), quotient(size, rows), saved(size, -1) {
        signatures.emplace_back();
        hashes.push_back(0);
        by_hash.emplace(0, 0);
    }

    int label(int root) {
        if (saved[root] >= 0) return saved[root];
        Sparse s = quotient.active(root) ? quotient.signature(root) : Sparse{size+root};
        return saved[root] = intern(std::move(s));
    }

    int sum(int a, int b) {
        if (a == b) return 0;
        if (a > b) std::swap(a, b);
        const Word key = (static_cast<Word>(a) << 32) | static_cast<Word>(b);
        if (const auto it = sums.find(key); it != sums.end()) return it->second;
        const int id = intern(difference(signatures[a], signatures[b]));
        sums.emplace(key, id);
        return id;
    }

    Word fingerprint(int id) const { return hashes[id]; }

    bool same_sum(int a, int b, int c, int d) const {
        if (a == b || c == d) return a == b && c == d;
        if ((a == c && b == d) || (a == d && b == c)) return true;
        return difference(signatures[a], signatures[b]) == difference(signatures[c], signatures[d]);
    }

private:
    int size;
    wire_scale::ScaleQuotient quotient;
    std::vector<int> saved;
    std::vector<Sparse> signatures;
    std::vector<Word> hashes;
    std::unordered_multimap<Word, int> by_hash;
    std::unordered_map<Word, int> sums;

    int intern(Sparse s) {
        Word key = 0;
        for (const int k : s) key ^= hash_var(k);
        const auto [first, last] = by_hash.equal_range(key);
        for (auto it = first; it != last; ++it) {
            if (signatures[it->second] == s) return it->second;
        }
        const int id = static_cast<int>(signatures.size());
        signatures.push_back(std::move(s));
        hashes.push_back(key);
        by_hash.emplace(key, id);
        return id;
    }
};

enum class Charge { pair, four, joint };

void group(std::vector<Atom>& window, Charge charge) {
    for (auto& atom : window) {
        if (charge == Charge::pair) atom.labels[1] = 0;
        if (charge == Charge::four) atom.labels[0] = 0;
    }
    std::sort(window.begin(), window.end(), [](const auto& a, const auto& b) { return a.labels < b.labels; });
    std::size_t n = 0;
    for (const auto atom : window) {
        if (n && window[n-1].labels == atom.labels) window[n-1].mass += atom.mass;
        else window[n++] = atom;
    }
    window.resize(n);
}

struct KeyHash {
    std::size_t operator()(const std::array<Word, 2>& key) const {
        return hash_var(key[0]) ^ std::rotl(hash_var(key[1]), 27);
    }
};

double mass(Windows windows, const Labels& labels, Charge charge, bool aligned = false) {
    for (auto& w : windows) {
        if (w.empty()) return 0;
        group(w, charge);
    }
    // Select the pair partition with the least exact search work.
    std::array<int, 4> order = aligned ? std::array{0, 2, 1, 3} : std::array{0, 1, 2, 3};
    const auto cost = [&](std::array<int, 4> p) {
        return windows[p[0]].size()*windows[p[1]].size() + windows[p[2]].size()*windows[p[3]].size();
    };
    if (!aligned) {
        for (const auto p : {std::array{0, 2, 1, 3}, std::array{0, 3, 1, 2}}) {
            if (cost(p) < cost(order)) order = p;
        }
        if (windows[order[0]].size()*windows[order[1]].size() > windows[order[2]].size()*windows[order[3]].size()) {
            std::swap(order[0], order[2]);
            std::swap(order[1], order[3]);
        }
    }
    const auto& a = windows[order[0]];
    const auto& b = windows[order[1]];
    auto& c = windows[order[2]];
    auto& d = windows[order[3]];
    const auto key = [&](const Atom& one, const Atom& two) {
        return std::array{labels.fingerprint(one.labels[0]) ^ labels.fingerprint(two.labels[0]),
                          labels.fingerprint(one.labels[1]) ^ labels.fingerprint(two.labels[1])};
    };
    std::unordered_multimap<std::array<Word, 2>, std::pair<int, int>, KeyHash> pairs;
    pairs.reserve(a.size()*b.size());
    for (int i = 0; i < static_cast<int>(a.size()); ++i) for (int j = 0; j < static_cast<int>(b.size()); ++j) {
        pairs.emplace(key(a[i], b[j]), std::pair{i, j});
    }
    double out = 0;
    const auto match = [&](const Atom& x, const Atom& y) {
        const auto [lo, hi] = pairs.equal_range(key(x, y));
        for (auto it = lo; it != hi; ++it) {
            const auto& p = a[it->second.first];
            const auto& q = b[it->second.second];
            if (!labels.same_sum(p.labels[0], q.labels[0], x.labels[0], y.labels[0])) continue;
            if (!labels.same_sum(p.labels[1], q.labels[1], x.labels[1], y.labels[1])) continue;
            out += p.mass*q.mass*x.mass*y.mass;
        }
    };
    if (aligned) {
        const auto less = [](const Atom& x, const Atom& y) { return x.labels[1] < y.labels[1]; };
        std::sort(c.begin(), c.end(), less);
        std::sort(d.begin(), d.end(), less);
        std::size_t i = 0, j = 0;
        while (i < c.size() && j < d.size()) {
            const int x = c[i].labels[1], y = d[j].labels[1];
            if (x < y) ++i;
            else if (x > y) ++j;
            else {
                std::size_t end_i = i+1, end_j = j+1;
                while (end_i < c.size() && c[end_i].labels[1] == x) ++end_i;
                while (end_j < d.size() && d[end_j].labels[1] == y) ++end_j;
                for (std::size_t p = i; p < end_i; ++p) for (std::size_t q = j; q < end_j; ++q) match(c[p], d[q]);
                i = end_i;
                j = end_j;
            }
        }
    } else {
        for (const auto& x : c) for (const auto& y : d) match(x, y);
    }
    return out;
}

double brute(const Windows& w, const Labels& labels, Charge kind) {
    double out = 0;
    for (const auto& a : w[0]) for (const auto& b : w[1]) for (const auto& c : w[2]) for (const auto& d : w[3]) {
        if (kind != Charge::four && !labels.same_sum(a.labels[0], b.labels[0], c.labels[0], d.labels[0])) continue;
        if (kind != Charge::pair && !labels.same_sum(a.labels[1], b.labels[1], c.labels[1], d.labels[1])) continue;
        out += a.mass*b.mass*c.mass*d.mass;
    }
    return out;
}

class Readout {
public:
    explicit Readout(const Geometry& g, int orbit_count) : g(g), orbit_count(orbit_count) {
        for (int m = 0; m < orbit_count; ++m) for (int j = 0; j < 4; ++j) {
            for (const auto& e : g.windows[j]) {
                auto p = g.coordinate(e.site);
                if (m & 8) p[0] = (p[0]+g.side/2)%g.side;
                for (int axis = 0; axis < 3; ++axis) if (m & (1 << axis)) {
                    const int half = g.side/2;
                    p[axis] = (p[axis]/half)*half+half-1-p[axis]%half;
                }
                windows[m][j].push_back({(p[0]*g.side+p[1])*g.side+p[2], e.weight});
            }
        }
    }

    std::pair<Reading, Reading> read(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
                                    const std::vector<int>& open, const std::vector<int>& corners,
                                    bool unrestricted, bool verify = false) const {
        const int n = g.volume;
        Dsu cluster(4*n);
        for (const int id : open) {
            const auto& e = edges[id];
            cluster.join(e.color*n+e.a, e.color*n+e.b);
        }
        std::vector<wire_scale::RowSupport> rows;
        rows.reserve(corners.size());
        for (const int z : corners) {
            rows.push_back({cluster.root(z), cluster.root(n+z), cluster.root(2*n+z), cluster.root(3*n+z)});
        }
        Labels label(4*n, rows);
        Reading average{}, identity{};
        for (int m = 0; m < orbit_count; ++m) {
            Windows corner, aligned, all_u, all_v;
            std::array<double, 4> weights{};
            for (int j = 0; j < 4; ++j) {
                for (const auto& e : windows[m][j]) {
                    const bool at_corner = r[e.site][0] == 1;
                    if (!(at_corner || unrestricted)) continue;
                    const int a = r[e.site][u[j]] ? label.label(cluster.root(u[j]*n+e.site)) : 0;
                    const int b = r[e.site][v[j]] ? label.label(cluster.root(v[j]*n+e.site)) : 0;
                    if (at_corner) {
                        weights[j] += e.weight;
                        corner[j].push_back({{a, b}, e.weight});
                        // On a true corner the sum of all four color
                        // labels is zero, so j=1 and j=3 use the same
                        // color composite for v+u. Its other legs vanish.
                        aligned[j].push_back({{a, label.sum(a, b)}, e.weight});
                    }
                    if (unrestricted && r[e.site][u[j]]) all_u[j].push_back({{a, 0}, e.weight*r[e.site][u[j]]});
                    if (unrestricted && r[e.site][v[j]]) all_v[j].push_back({{0, b}, e.weight*r[e.site][v[j]]});
                }
            }
            Reading result{mass(corner, label, Charge::pair), mass(corner, label, Charge::four),
                           mass(std::move(aligned), label, Charge::joint, true), 0, 0,
                           weights[0]*weights[1]*weights[2]*weights[3]};
            if (unrestricted) {
                result[3] = mass(std::move(all_u), label, Charge::pair);
                result[4] = mass(std::move(all_v), label, Charge::four);
            }
            if (result[2] > std::min(result[0], result[1])+1e-12 || result[0] > result[5]+1e-12 ||
                result[1] > result[5]+1e-12 || (unrestricted && (result[0] > result[3]+1e-12 || result[1] > result[4]+1e-12))) {
                throw std::logic_error("joint or corner restriction lost its subset enclosure");
            }
            if (verify && (std::abs(result[0]-brute(corner, label, Charge::pair)) > 1e-12 ||
                           std::abs(result[1]-brute(corner, label, Charge::four)) > 1e-12 ||
                           std::abs(result[2]-brute(corner, label, Charge::joint)) > 1e-12)) {
                throw std::logic_error("paired endpoint search disagrees with exact enumeration");
            }
            if (m == 0) identity = result;
            for (int i = 0; i < static_cast<int>(result.size()); ++i) average[i] += result[i]/orbit_count;
        }
        return {average, identity};
    }

private:
    const Geometry& g;
    int orbit_count;
    std::array<std::array<std::vector<Entry>, 4>, members> windows;
};

class Trial {
public:
    Trial(const Geometry& g, Word seed, Word native_seed, int n, int members)
        : g(g), reader(g, members), rng(seed), native_rng(native_seed), n(n),
          edges(4*g.edges.size()), r(g.volume), signs(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners, eligible;
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(signs[i][c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < 4; ++c) {
                const int u = signs[a][c]*signs[b][c];
                if (!u) continue;
                const int id = 4*i+c;
                const double j = beta*std::abs(u);
                edges[id] = {a, b, c, std::tanh(j), -std::expm1(-2*j), u > 0};
                eligible.push_back(id);
            }
        }
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto observe = [&](int model, const std::vector<int>& open) {
            const auto begin = Clock::now();
            const auto [a,b] = reader.read(r, edges, open, corners, model == 0);
            const int i = columns*model;
            for (int k = 0; k < 3; ++k) {
                out[i+k] += a[k]/n;
                out[i+3+k] += a[k]*a[k]/n;
                out[i+6+k] += b[k]/n;
            }
            out[i+9] += (a[2] > 0)/double(n);
            out[i+10] += a[3]/n;
            out[i+11] += a[4]/n;
            out[i+12] += std::chrono::duration<double>(Clock::now()-begin).count()/n;
            out[i+13] += a[5]/n;
        };
        for (int p = 0; p < n; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath full(g, edges, initial.fk), root(g, edges, initial.fk);
            for (int b = 4; b <= g.side; b *= 2) for (int c = 0; c < 4; ++c) {
                const auto wire = full.wires(c, b, corners);
                if (b == g.side) {
                    const auto control = root.wires(c, b, corners);
                    const Word seed = rng();
                    std::mt19937_64 actual(seed), only(seed);
                    full.update(c, sampler.draw_wired(c, wire.representative, actual));
                    root.update(c, sampler.draw_wired(c, control.representative, only));
                } else {
                    full.update(c, sampler.draw_wired(c, wire.representative, rng));
                }
            }
            observe(1, full.physical_edges());
            observe(2, root.physical_edges());
            std::vector<int> native;
            for (const int id : eligible) {
                if (edges[id].compatible && uniform(native_rng) < edges[id].hi) native.push_back(id);
            }
            observe(0, native);
        }
        for (const auto& chain : chains) for (const auto& window : g.windows) {
            double m = 0;
            for (const auto& entry : window) m += entry.weight*chain.spin[entry.site];
            out[42] += m*m/16;
        }
        out[43] = sampler.past;
        out[44] = corners.size();
        return out;
    }

private:
    const Geometry& g;
    Readout reader;
    std::mt19937_64 rng, native_rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r, signs;
};

void self_test_joint() {
    Geometry g(8, true);
    for (auto& w : g.windows) w.resize(2);
    std::vector<Spin> r(g.volume, {1,1,1,1});
    std::vector<int> corners, open;
    std::vector<ColoredEdge> edges;
    for (int i = 0; i < g.volume; ++i) corners.push_back(i);
    for (const auto [a,b] : g.edges) for (int c = 0; c < 4; ++c) edges.push_back({a,b,c,0,0,false});
    const Readout reader(g, members);
    std::mt19937_64 rng(47734);
    for (const double p : {0.2, 0.31, 0.5, 1.0}) {
        open.clear();
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) if (uniform(rng) < p) open.push_back(i);
        reader.read(r, edges, open, corners, true, true);
    }
    const auto [x,identity] = reader.read(r, edges, open, corners, true, true);
    if (std::abs(x[0]-x[1]) > 1e-13 || std::abs(x[0]-x[2]) > 1e-13 || !(identity[2] > 0)) {
        throw std::logic_error("all-open graph should admit both charges at every corner endpoint");
    }
}

} // namespace wire_joint

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            color_wire::wire_self_test();
            wire_joint::self_test_joint();
            return 0;
        }
        if (argc != 13) throw std::invalid_argument("expected side, six seeds, burn, length, batch, orbit size, output");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16 && side != 32) throw std::invalid_argument("unsupported side length");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), n = std::stoi(argv[10]), orbit = std::stoi(argv[11]);
        if (burn < 0 || length < 1 || n < 1 || orbit < 1 || orbit > wire_joint::members) {
            throw std::invalid_argument("invalid sampling budget");
        }
        wire_joint::Trial trial(g, seeds[4], seeds[5], n, orbit);
        std::ofstream out(argv[12], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
            out.flush();
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

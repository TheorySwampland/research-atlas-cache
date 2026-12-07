// Graphwise endpoint-cell overlap on the already sampled aligned cohort.
#include "rank-wire-pool-joint.inc"

#include <map>
#include <unordered_set>

namespace wire_pool {

constexpr int levels = 6, col = 53, fields = 3*col;
using Data = std::array<double, fields>;
using wire_joint::Labels;
using Clock = std::chrono::steady_clock;

struct Atom {
    int site, u, v;
    double mass;
};
using Endpoints = std::array<std::vector<Atom>, 4>;

struct Reading {
    double u = 0, v = 0;
    std::array<double, levels> full{}, anchored{};
};

using Active = std::array<double, 4>;

struct Views {
    Reading corner, identity;
    Active active{}, active_identity{};
};

struct LabelPair {
    Word hash;
    int a, b;
    double weight;
};

std::vector<LabelPair> active_pairs(std::vector<wire_joint::Atom> a, std::vector<wire_joint::Atom> b,
                                   const Labels& labels) {
    wire_joint::group(a, wire_joint::Charge::pair);
    wire_joint::group(b, wire_joint::Charge::pair);
    std::vector<LabelPair> out;
    out.reserve(a.size()*b.size());
    for (const auto& x : a) for (const auto& y : b) {
        const int p = x.labels[0], q = y.labels[0];
        out.push_back({labels.fingerprint(p)^labels.fingerprint(q), p, q, x.mass*y.mass});
    }
    std::sort(out.begin(), out.end(), [](const auto& x, const auto& y) { return x.hash < y.hash; });
    return out;
}

Active charge_overlap(std::array<std::vector<wire_joint::Atom>, 4> w, const Labels& labels) {
    const auto p = active_pairs(std::move(w[0]), std::move(w[2]), labels);
    const auto q = active_pairs(std::move(w[1]), std::move(w[3]), labels);
    struct Profile { int a, b; double p = 0, q = 0; };
    Active out{};
    std::size_t i = 0, j = 0;
    std::vector<Profile> exact;
    while (i < p.size() || j < q.size()) {
        Word key = i < p.size() ? p[i].hash : q[j].hash;
        if (j < q.size()) key = std::min(key, q[j].hash);
        std::size_t end_i = i, end_j = j;
        while (end_i < p.size() && p[end_i].hash == key) ++end_i;
        while (end_j < q.size() && q[end_j].hash == key) ++end_j;
        if (end_i-i+end_j-j == 1) {
            const double weight = end_i > i ? p[i].weight : q[j].weight;
            out[end_i > i ? 0 : 1] += weight*weight;
        } else {
            exact.clear();
            const auto add = [&](const LabelPair& pair, bool right) {
                const auto hit = std::find_if(exact.begin(), exact.end(), [&](const Profile& save) {
                    return labels.same_sum(pair.a, pair.b, save.a, save.b);
                });
                if (hit == exact.end()) {
                    exact.push_back({pair.a, pair.b, right ? 0 : pair.weight, right ? pair.weight : 0});
                } else if (right) {
                    hit->q += pair.weight;
                } else {
                    hit->p += pair.weight;
                }
            };
            for (std::size_t k = i; k < end_i; ++k) add(p[k], false);
            for (std::size_t k = j; k < end_j; ++k) add(q[k], true);
            for (const auto& x : exact) {
                const double common = std::min(x.p, x.q);
                out[0] += x.p*x.p;
                out[1] += x.q*x.q;
                out[2] += x.p*x.q;
                out[3] += common*common;
            }
        }
        i = end_i;
        j = end_j;
    }
    if (out[3] > out[2]+1e-12 || out[2]*out[2] > out[3]*(out[0]+out[1]-out[3])+1e-12) {
        throw std::logic_error("all-active overlap violates its exact enclosure");
    }
    return out;
}

struct CellAtom {
    int label, cell;
    double weight;
};
struct CellList {
    std::vector<CellAtom> atoms;
    int cells = 0;
};

CellList compress(const Geometry& g, const std::vector<Atom>& atoms, bool use_v, int width) {
    std::unordered_map<int, int> cells;
    CellList out;
    out.atoms.reserve(atoms.size());
    for (const auto& a : atoms) {
        const int physical_cell = tile(g, a.site, width);
        const auto [cell, inserted] = cells.try_emplace(physical_cell, static_cast<int>(cells.size()));
        out.atoms.push_back({use_v ? a.v : a.u, cell->second, a.mass});
    }
    out.cells = static_cast<int>(cells.size());
    std::sort(out.atoms.begin(), out.atoms.end(), [](const auto& a, const auto& b) {
        return std::pair{a.label, a.cell} < std::pair{b.label, b.cell};
    });
    std::size_t n = 0;
    for (const auto a : out.atoms) {
        if (n && out.atoms[n-1].label == a.label && out.atoms[n-1].cell == a.cell) {
            out.atoms[n-1].weight += a.weight;
        } else {
            out.atoms[n++] = a;
        }
    }
    out.atoms.resize(n);
    return out;
}

struct LeftIndex {
    std::unordered_map<int, int> slot;
    std::unordered_set<Word> filter;
    std::vector<double> weight;

    LeftIndex(const CellList& a, const CellList& b, Labels& labels) {
        for (const auto& p : a.atoms) for (const auto& q : b.atoms) {
            const int target = labels.sum(p.label, q.label);
            const auto [it, inserted] = slot.try_emplace(target, static_cast<int>(weight.size()));
            if (inserted) {
                weight.push_back(0);
                filter.insert(labels.fingerprint(target));
            }
            weight[it->second] += p.weight*q.weight;
        }
    }

    int find(int a, int b, Labels& labels) const {
        const Word hash = labels.fingerprint(a) ^ labels.fingerprint(b);
        if (!filter.contains(hash)) return -1;
        const auto it = slot.find(labels.sum(a, b));
        return it == slot.end() ? -1 : it->second;
    }
};

struct Piece {
    int slot, cell;
    double weight;
};
using Pieces = std::vector<Piece>;

Pieces pair_pieces(const CellList& a, const CellList& b, const LeftIndex& index, Labels& labels, bool left) {
    Pieces out;
    for (const auto& p : a.atoms) for (const auto& q : b.atoms) {
        const int slot = left ? index.slot.at(labels.sum(p.label, q.label)) : index.find(p.label, q.label, labels);
        if (slot >= 0) out.push_back({slot, p.cell*b.cells+q.cell, p.weight*q.weight});
    }
    std::sort(out.begin(), out.end(), [](const auto& a, const auto& b) {
        return std::pair{a.slot, a.cell} < std::pair{b.slot, b.cell};
    });
    std::size_t n = 0;
    for (const auto entry : out) {
        if (n && out[n-1].slot == entry.slot && out[n-1].cell == entry.cell) out[n-1].weight += entry.weight;
        else out[n++] = entry;
    }
    out.resize(n);
    return out;
}

struct RightPiece {
    int slot, cell;
    double u, v;
};
using RightPieces = std::vector<RightPiece>;

RightPieces merge_pieces(const Pieces& a, const Pieces& b) {
    RightPieces out;
    out.reserve(a.size()+b.size());
    const auto key = [](const Piece& p) { return std::pair{p.slot, p.cell}; };
    std::size_t i = 0, j = 0;
    while (i < a.size() || j < b.size()) {
        if (j == b.size() || (i < a.size() && key(a[i]) < key(b[j]))) {
            out.push_back({a[i].slot, a[i].cell, a[i].weight, 0});
            ++i;
        } else if (i == a.size() || key(b[j]) < key(a[i])) {
            out.push_back({b[j].slot, b[j].cell, 0, b[j].weight});
            ++j;
        } else {
            out.push_back({a[i].slot, a[i].cell, a[i].weight, b[j].weight});
            ++i;
            ++j;
        }
    }
    return out;
}

std::pair<double, double> cell_overlap(const Geometry& g, const Endpoints& w, const LeftIndex& index,
                                      Labels& labels, int width) {
    const auto a = compress(g, w[0], false, width), c = compress(g, w[2], false, width);
    const auto b = compress(g, w[1], false, width), d = compress(g, w[3], false, width);
    const auto bv = compress(g, w[1], true, width), dv = compress(g, w[3], true, width);
    const auto left = pair_pieces(a, c, index, labels, true);
    const auto right = merge_pieces(pair_pieces(b, d, index, labels, false),
                                     pair_pieces(bv, dv, index, labels, false));
    const int shape = b.cells*d.cells;
    std::unordered_map<Word, std::array<double, 2>> cells;
    double anchored = 0;
    for (const auto& entry : right) {
        anchored += index.weight[entry.slot]*std::min(entry.u, entry.v);
    }
    // Join both cell-pair distributions on t. Keep only complete cell
    // tuples with positive v mass, then add their u mass in a second pass.
    for (int phase = 0; phase < 2; ++phase) {
        std::size_t i = 0, j = 0;
        while (i < left.size() && j < right.size()) {
            const int l = left[i].slot, r = right[j].slot;
            if (l < r) ++i;
            else if (r < l) ++j;
            else {
                std::size_t p = i+1, q = j+1;
                while (p < left.size() && left[p].slot == l) ++p;
                while (q < right.size() && right[q].slot == r) ++q;
                for (std::size_t y = j; y < q; ++y) {
                    const double w = phase == 0 ? right[y].v : right[y].u;
                    if (w == 0) continue;
                    for (std::size_t x = i; x < p; ++x) {
                        const Word key = static_cast<Word>(left[x].cell)*shape+right[y].cell;
                        if (phase == 0) cells[key][1] += left[x].weight*w;
                        else if (const auto it = cells.find(key); it != cells.end()) {
                            it->second[0] += left[x].weight*w;
                        }
                    }
                }
                i = p;
                j = q;
            }
        }
    }
    double full = 0;
    for (const auto& [key, pair] : cells) full += std::min(pair[0], pair[1]);
    return {full, anchored};
}

Reading measure_member(const Geometry& g, const Endpoints& w, Labels& labels) {
    Reading out;
    for (const auto& window : w) if (window.empty()) return out;
    const auto a = compress(g, w[0], false, g.side), c = compress(g, w[2], false, g.side);
    const auto b = compress(g, w[1], false, g.side), d = compress(g, w[3], false, g.side);
    const auto bv = compress(g, w[1], true, g.side), dv = compress(g, w[3], true, g.side);
    const LeftIndex index(a, c, labels);
    const auto right = merge_pieces(pair_pieces(b, d, index, labels, false),
                                     pair_pieces(bv, dv, index, labels, false));
    double anchored = 0;
    for (const auto& entry : right) {
        const double weight = index.weight[entry.slot];
        out.u += weight*entry.u;
        out.v += weight*entry.v;
        anchored += weight*std::min(entry.u, entry.v);
    }
    wire_joint::Windows aligned;
    for (int j = 0; j < 4; ++j) for (const auto& atom : w[j]) {
        aligned[j].push_back({{atom.u, labels.sum(atom.u, atom.v)}, atom.mass});
    }
    out.full[0] = out.anchored[0] = wire_joint::mass(std::move(aligned), labels, wire_joint::Charge::joint, true);
    const int whole = std::countr_zero(unsigned(g.side/2));
    for (int level = 1; level < whole; ++level) {
        if (g.side == 32) continue;
        const auto [full, anchor] = cell_overlap(g, w, index, labels, 1 << level);
        out.full[level] = full;
        out.anchored[level] = anchor;
    }
    for (int level = whole; level <= whole+1; ++level) {
        out.full[level] = std::min(out.u, out.v);
        out.anchored[level] = anchored;
    }
    int previous = 0;
    for (int level = 1; level <= whole+1; ++level) {
        if (g.side == 32 && level < whole) continue;
        if (out.full[level]+1e-12 < out.full[previous] ||
            out.anchored[level]+1e-12 < out.anchored[previous] ||
            out.anchored[level] > out.full[level]+1e-12) {
            throw std::logic_error("dyadic pooling violated monotonicity or anchoring enclosure");
        }
        previous = level;
    }
    return out;
}

std::pair<double, double> brute(const Geometry& g, const Endpoints& w, const Labels& labels, int width) {
    std::map<std::array<int, 4>, std::array<double, 2>> complete, anchored;
    for (const auto& a : w[0]) for (const auto& b : w[1]) for (const auto& c : w[2]) for (const auto& d : w[3]) {
        const bool u = labels.same_sum(a.u, c.u, b.u, d.u);
        const bool v = labels.same_sum(a.v, c.v, b.v, d.v);
        if (!(u || v)) continue;
        const double weight = a.mass*b.mass*c.mass*d.mass;
        const int y = tile(g, b.site, width), z = tile(g, d.site, width);
        auto& p = complete[{tile(g, a.site, width), y, tile(g, c.site, width), z}];
        auto& q = anchored[{a.site, y, c.site, z}];
        p[0] += u*weight;
        p[1] += v*weight;
        q[0] += u*weight;
        q[1] += v*weight;
    }
    double p = 0, q = 0;
    for (const auto& [key, w] : complete) p += std::min(w[0], w[1]);
    for (const auto& [key, w] : anchored) q += std::min(w[0], w[1]);
    return {p, q};
}

class Readout {
public:
    Readout(const Geometry& g, int orbit) : g(g), orbit(orbit) {
        for (int m = 0; m < orbit; ++m) for (int j = 0; j < 4; ++j) {
            for (const auto& e : g.windows[j]) {
                auto p = g.coordinate(e.site);
                if (m & 8) p[0] = (p[0]+g.side/2)%g.side;
                for (int a = 0; a < 3; ++a) if (m & (1 << a)) {
                    const int half = g.side/2;
                    p[a] = (p[a]/half)*half+half-1-p[a]%half;
                }
                windows[m][j].push_back({(p[0]*g.side+p[1])*g.side+p[2], e.weight});
            }
            const int first = tile(g, windows[m][j].front().site, g.side/2);
            for (const auto& entry : windows[m][j]) {
                if (tile(g, entry.site, g.side/2) != first) throw std::logic_error("window spans two half-width cells");
            }
        }
    }

    Views read(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
               const std::vector<int>& open, const std::vector<int>& corners, bool check = false) const {
        const int n = g.volume;
        Dsu cluster(4*n);
        for (const int id : open) {
            const auto& edge = edges[id];
            cluster.join(edge.color*n+edge.a, edge.color*n+edge.b);
        }
        std::vector<wire_scale::RowSupport> rows;
        for (const int z : corners) {
            rows.push_back({cluster.root(z), cluster.root(n+z), cluster.root(2*n+z), cluster.root(3*n+z)});
        }
        Labels labels(4*n, rows);
        Views out;
        const int active_members = g.side == 32 ? 4 : orbit;
        for (int m = 0; m < orbit; ++m) {
            Endpoints w;
            std::array<std::vector<wire_joint::Atom>, 4> active;
            const bool measure_active = g.side != 32 || m == 0 || m == 5 || m == 10 || m == 15;
            for (int j = 0; j < 4; ++j) for (const auto& e : windows[m][j]) {
                const bool corner = r[e.site][0] == 1;
                const int amplitude = r[e.site][wire_joint::v[j]];
                if (!(corner || (measure_active && amplitude))) continue;
                const int v = labels.label(cluster.root(wire_joint::v[j]*n+e.site));
                if (corner) {
                    const int u = labels.label(cluster.root(wire_joint::u[j]*n+e.site));
                    w[j].push_back({e.site, u, v, e.weight});
                }
                if (measure_active && amplitude) active[j].push_back({{v, 0}, e.weight*amplitude});
            }
            const auto x = measure_member(g, w, labels);
            if (measure_active) {
                const auto p = charge_overlap(std::move(active), labels);
                if (m == 0) out.active_identity = p;
                for (int j = 0; j < 4; ++j) out.active[j] += p[j]/active_members;
            }
            if (m == 0) out.identity = x;
            if (check) for (int b = 1, k = 0; b <= g.side; b *= 2, ++k) {
                const auto [p,q] = brute(g, w, labels, b);
                if (std::abs(p-x.full[k]) > 1e-12 || std::abs(q-x.anchored[k]) > 1e-12) {
                    throw std::logic_error("cell convolution disagrees with explicit endpoint enumeration");
                }
            }
            out.corner.u += x.u/orbit;
            out.corner.v += x.v/orbit;
            for (int k = 0; k < levels; ++k) {
                out.corner.full[k] += x.full[k]/orbit;
                out.corner.anchored[k] += x.anchored[k]/orbit;
            }
        }
        return out;
    }

private:
    const Geometry& g;
    int orbit;
    std::array<std::array<std::vector<Entry>, 4>, wire_joint::members> windows;
};

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word native_seed, int n, int orbit)
        : g(g), reader(g, orbit), rng(path_seed), native_rng(native_seed), n(n),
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
                edges[id] = {a,b,c,std::tanh(j),-std::expm1(-2*j),u > 0};
                eligible.push_back(id);
            }
        }
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto observe = [&](int model, const std::vector<int>& open) {
            const auto start = Clock::now();
            const auto [x,id,active,active_id] = reader.read(r, edges, open, corners);
            const int i = col*model;
            out[i] += x.u/n;
            out[i+1] += x.v/n;
            out[i+2] += x.full[0]/n;
            out[i+3] += id.u/n;
            out[i+4] += id.v/n;
            out[i+5] += id.full[0]/n;
            for (int k = 0; k < levels; ++k) {
                const int j = i+6+6*k;
                out[j] += x.full[k]/n;
                out[j+1] += x.anchored[k]/n;
                out[j+2] += x.full[k]*x.full[k]/n;
                out[j+3] += x.anchored[k]*x.anchored[k]/n;
                out[j+4] += id.full[k]/n;
                out[j+5] += id.anchored[k]/n;
            }
            out[i+42] += std::chrono::duration<double>(Clock::now()-start).count()/n;
            for (int j = 0; j < 4; ++j) {
                out[i+43+j] += active[j]/n;
                out[i+49+j] += active_id[j]/n;
            }
            out[i+47] += active[2]*active[2]/n;
            out[i+48] += active[3]*active[3]/n;
        };
        // Keep the exact draw order and number of draws from rank-wire-joint.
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

void pool_check() {
    Geometry g(8, true);
    for (auto& w : g.windows) w.resize(4);
    std::vector<Spin> r(g.volume, {1,1,1,1});
    std::vector<int> corners, open;
    std::vector<ColoredEdge> edges;
    for (int z = 0; z < g.volume; ++z) corners.push_back(z);
    for (const auto [a,b] : g.edges) for (int c = 0; c < 4; ++c) edges.push_back({a,b,c,0,0,false});
    const Readout reader(g, 8);
    std::mt19937_64 rng(77491);
    for (const double p : {0.2,0.33,0.5,1.0}) {
        open.clear();
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) if (uniform(rng) < p) open.push_back(i);
        reader.read(r, edges, open, corners, true);
    }
}

} // namespace wire_pool

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            wire_pool::pool_check();
            return 0;
        }
        if (argc != 13) throw std::invalid_argument("expected side, six seeds, burn, length, batch, orbit and output");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16 && side != 32) throw std::invalid_argument("unsupported lattice width");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), n = std::stoi(argv[10]), orbit = std::stoi(argv[11]);
        if (burn < 0 || length < 1 || n < 1 || orbit < 1 || orbit > wire_joint::members) {
            throw std::invalid_argument("invalid replay length");
        }
        wire_pool::Replay replay(g, seeds[4], seeds[5], n, orbit);
        std::ofstream out(argv[12], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = replay.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
            out.flush();
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Matched last-color Gibbs scans with four-corner parallel identifications.
#include "rank-bond-pair-pool.inc"

#include <queue>

namespace bond_pair {

constexpr int last_color = 3, block_columns = 8, fields = 36;
using Data = std::array<double, fields>;
using Clock = std::chrono::steady_clock;
using BondPair = std::array<int, 2>;
using Triple = std::array<int, 3>;
using Delta = std::array<std::array<int, 2>, 3>;

struct Candidate {
    Delta delta;
    std::array<Triple, 2> ends;
    int physical;
};

struct Choices {
    std::vector<BondPair> pairs;
    int corner_bonds = 0, nonzero = 0, groups = 0, different_groups = 0, available = 0;
};

Choices choose(const Geometry& g, const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
               const std::vector<int>& reached, int cap) {
    std::array<Dsu, 3> other{Dsu(g.volume), Dsu(g.volume), Dsu(g.volume)};
    for (const int id : reached) {
        const auto& edge = edges[id];
        if (edge.color != last_color) other[edge.color].join(edge.a, edge.b);
    }
    std::vector<Triple> triple(g.volume);
    for (int site = 0; site < g.volume; ++site) if (r[site][0] == 1) {
        for (int c = 0; c < 3; ++c) triple[site][c] = other[c].root(site);
    }
    Choices out;
    std::vector<Candidate> list;
    for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
        const auto [a,b] = g.edges[i];
        if (r[a][0] != 1 || r[b][0] != 1) continue;
        ++out.corner_bonds;
        auto x = triple[a], y = triple[b];
        if (x == y) continue;
        if (y < x) std::swap(x, y);
        Delta delta{};
        for (int c = 0; c < 3; ++c) {
            if (x[c] == y[c]) delta[c] = {-1, -1};
            else delta[c] = {std::min(x[c], y[c]), std::max(x[c], y[c])};
        }
        list.push_back({delta, {x, y}, i});
    }
    out.nonzero = static_cast<int>(list.size());
    std::sort(list.begin(), list.end(), [](const auto& a, const auto& b) {
        if (a.delta != b.delta) return a.delta < b.delta;
        if (a.ends != b.ends) return a.ends < b.ends;
        return a.physical < b.physical;
    });
    for (int begin = 0; begin < static_cast<int>(list.size());) {
        int end = begin+1;
        while (end < static_cast<int>(list.size()) && list[end].delta == list[begin].delta) ++end;
        ++out.groups;
        std::priority_queue<std::pair<int, int>> available;
        for (int first = begin; first < end;) {
            int last = first+1;
            while (last < end && list[last].ends == list[first].ends) ++last;
            available.emplace(last-first, first);
            first = last;
        }
        if (available.size() > 1) ++out.different_groups;
        while (available.size() > 1) {
            auto a = available.top();
            available.pop();
            auto b = available.top();
            available.pop();
            int x = list[a.second+--a.first].physical, y = list[b.second+--b.first].physical;
            if (x > y) std::swap(x, y);
            out.pairs.push_back({x, y});
            if (a.first) available.push(a);
            if (b.first) available.push(b);
        }
        begin = end;
    }
    out.available = static_cast<int>(out.pairs.size());
    const auto key = [](const BondPair& p) {
        return hash_var((static_cast<Word>(p[0]) << 32) | static_cast<Word>(p[1]));
    };
    std::sort(out.pairs.begin(), out.pairs.end(), [&](const auto& a, const auto& b) {
        return key(a) == key(b) ? a < b : key(a) < key(b);
    });
    if (out.available > cap) out.pairs.resize(cap);
    return out;
}

struct Ordinary {
    bool e_loop, f_loop, parallel;
};

std::array<double, 4> weights(double e, double f, Ordinary ordinary, bool impose) {
    if (impose) {
        const bool loops = ordinary.e_loop || ordinary.f_loop;
        ordinary = {loops, loops, !loops};
    }
    const int rank = 2-int(ordinary.e_loop)-int(ordinary.f_loop)-int(ordinary.parallel);
    return {1, e/(ordinary.e_loop ? 1 : 2), f/(ordinary.f_loop ? 1 : 2), e*f/(1 << rank)};
}

std::array<bool, 2> sample(const std::array<double, 4>& w, double u, double v) {
    const double e_closed = w[0]+w[2], e_open = w[1]+w[3];
    const bool e = u*(e_closed+e_open) < e_open;
    const bool f = e ? v*e_open < w[3] : v*e_closed < w[2];
    return {e, f};
}

struct After {
    std::vector<int> ordinary, enhanced;
    int different_pairs = 0, added_edges = 0, added_loops = 0, ordinary_parallel = 0;
};

class PairScan {
public:
    PairScan(const Geometry& g, const std::vector<Spin>& r, const std::vector<int>& representative,
             const std::vector<int>& initial)
        : g(g), quotient(g.edges.size()), ordinary(g.edges.size()), enhanced(g.edges.size()), fugacity(g.edges.size()) {
        const auto rep = [&](int v) { return representative.empty() ? v : representative[v]; };
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            const int amplitude = r[a][last_color]*r[b][last_color];
            if (!amplitude) continue;
            quotient[i] = {rep(a), rep(b)};
            fugacity[i] = std::expm1(2*beta*amplitude);
            physical.push_back(i);
        }
        for (const int id : initial) {
            if (id%4 == last_color) ordinary[id/4] = enhanced[id/4] = true;
            else frozen.push_back(id);
        }
    }

    After run(const std::vector<BondPair>& pairs, std::mt19937_64& rng) {
        After out;
        for (const auto& pair : pairs) {
            const auto low = ranks(ordinary, pair), high = ranks(enhanced, pair);
            out.added_loops += high.e_loop != high.f_loop;
            out.ordinary_parallel += low.parallel;
            const double a = uniform(rng), b = uniform(rng);
            const int e = pair[0], f = pair[1];
            const auto [x,y] = sample(weights(fugacity[e], fugacity[f], low, false), a, b);
            const auto [p,q] = sample(weights(fugacity[e], fugacity[f], high, true), a, b);
            if (x > p || y > q) throw std::logic_error("coupled pair update lost native ordering");
            ordinary[e] = x;
            ordinary[f] = y;
            enhanced[e] = p;
            enhanced[f] = q;
            out.different_pairs += x != p || y != q;
            out.added_edges += int(p)-int(x)+int(q)-int(y);
        }
        out.ordinary = frozen;
        out.enhanced = frozen;
        for (const int p : physical) {
            if (ordinary[p]) out.ordinary.push_back(4*p+last_color);
            if (enhanced[p]) out.enhanced.push_back(4*p+last_color);
        }
        return out;
    }

private:
    const Geometry& g;
    std::vector<Edge> quotient;
    std::vector<std::uint8_t> ordinary, enhanced;
    std::vector<double> fugacity;
    std::vector<int> physical, frozen;

    Ordinary ranks(const std::vector<std::uint8_t>& state, const BondPair& pair) const {
        Dsu dsu(g.volume);
        for (const int i : physical) {
            if (i == pair[0] || i == pair[1] || !state[i]) continue;
            dsu.join(quotient[i].a, quotient[i].b);
        }
        const auto& e = quotient[pair[0]];
        const auto& f = quotient[pair[1]];
        const int a = dsu.root(e.a), b = dsu.root(e.b), c = dsu.root(f.a), d = dsu.root(f.b);
        const bool same = (a == c && b == d) || (a == d && b == c);
        return {a == b, c == d, a != b && c != d && same};
    }
};

class ActiveReadout {
public:
    explicit ActiveReadout(const Geometry& g) : g(g) {
        for (int m = 0; m < wire_joint::members; ++m) for (int j = 0; j < 4; ++j) {
            for (const auto& e : g.windows[j]) {
                auto p = g.coordinate(e.site);
                if (m & 8) p[0] = (p[0]+g.side/2)%g.side;
                for (int a = 0; a < 3; ++a) if (m & (1 << a)) {
                    const int half = g.side/2;
                    p[a] = (p[a]/half)*half+half-1-p[a]%half;
                }
                windows[m][j].push_back({(p[0]*g.side+p[1])*g.side+p[2], e.weight});
            }
        }
    }

    std::array<double, 4> read(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
                               const std::vector<int>& open, const std::vector<int>& corners) const {
        const int n = g.volume;
        Dsu clusters(4*n);
        for (const int id : open) {
            const auto& edge = edges[id];
            clusters.join(edge.color*n+edge.a, edge.color*n+edge.b);
        }
        std::vector<wire_scale::RowSupport> rows;
        rows.reserve(corners.size());
        for (const int z : corners) {
            rows.push_back({clusters.root(z), clusters.root(n+z), clusters.root(2*n+z), clusters.root(3*n+z)});
        }
        wire_joint::Labels labels(4*n, rows);
        std::array<double, 4> out{};
        for (int m = 0; m < wire_joint::members; ++m) {
            std::array<std::vector<wire_joint::Atom>, 4> active;
            for (int j = 0; j < 4; ++j) for (const auto& e : windows[m][j]) {
                const int amplitude = r[e.site][j];
                if (!amplitude) continue;
                const int v = labels.label(clusters.root(j*n+e.site));
                active[j].push_back({{v, 0}, e.weight*amplitude});
            }
            const auto overlap = wire_pool::charge_overlap(std::move(active), labels);
            out[0] += overlap[2]/wire_joint::members;
            out[1] += overlap[3]/wire_joint::members;
            if (m == 0) {
                out[2] = overlap[2];
                out[3] = overlap[3];
            }
        }
        return out;
    }

private:
    const Geometry& g;
    std::array<std::array<std::vector<Entry>, 4>, wire_joint::members> windows;
};

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word native_seed, int n, int cap)
        : g(g), reader(g), rng(path_seed), intervention(hash_var(path_seed ^ std::rotl(native_seed, 19))),
          n(n), cap(cap), edges(4*g.edges.size()), r(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto spins = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(spins[c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < 4; ++c) {
                const int amplitude = r[a][c]*r[b][c];
                if (amplitude) edges[4*i+c] = {a,b,c,0,0,false};
            }
        }
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto observe = [&](int model, const std::array<double, 4>& x) {
            const int i = block_columns*model;
            for (int j = 0; j < 4; ++j) {
                out[i+j] += x[j]/n;
                out[i+4+j] += x[j]*x[j]/n;
            }
        };
        for (int p = 0; p < n; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath full(g, edges, initial.fk);
            std::vector<int> last_wire;
            for (int b = 4; b <= g.side; b *= 2) for (int c = 0; c < 4; ++c) {
                const auto wire = full.wires(c, b, corners);
                if (b == g.side) {
                    // The saved replay used independent per-color final
                    // tapes shared with its root-only control. Reuse this
                    // same final tape; the control never advanced rng.
                    const Word seed = rng();
                    std::mt19937_64 actual(seed);
                    full.update(c, sampler.draw_wired(c, wire.representative, actual));
                    if (c == last_color) last_wire = wire.representative;
                } else {
                    full.update(c, sampler.draw_wired(c, wire.representative, rng));
                }
            }
            const auto reached = full.physical_edges();
            const auto before = reader.read(r, edges, reached, corners);
            observe(0, before);
            const auto start = Clock::now();
            const auto choice = choose(g, r, edges, reached, cap);
            PairScan scan(g, r, last_wire, reached);
            const auto result = scan.run(choice.pairs, intervention);
            out[34] += std::chrono::duration<double>(Clock::now()-start).count()/n;
            const auto ordinary = result.different_pairs == 0 && choice.pairs.empty()
                ? before : reader.read(r, edges, result.ordinary, corners);
            const auto enhanced = result.different_pairs == 0
                ? ordinary : reader.read(r, edges, result.enhanced, corners);
            for (int j = 0; j < 4; ++j) {
                if (ordinary[j] > enhanced[j]+1e-12) throw std::logic_error("source mass did not follow coupled order");
            }
            observe(1, ordinary);
            observe(2, enhanced);
            out[24] += double(choice.corner_bonds)/n;
            out[25] += double(choice.nonzero)/n;
            out[26] += double(choice.groups)/n;
            out[27] += double(choice.different_groups)/n;
            out[28] += double(choice.available)/n;
            out[29] += double(choice.pairs.size())/n;
            out[30] += double(result.different_pairs)/n;
            out[31] += double(result.added_edges)/n;
            out[32] += double(result.added_loops)/n;
            out[33] += double(result.ordinary_parallel)/n;
        }
        out[35] = sampler.past;
        return out;
    }

private:
    const Geometry& g;
    ActiveReadout reader;
    std::mt19937_64 rng, intervention;
    int n, cap;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;
};

void check_pairs() {
    const auto ordinary = weights(2, 3, {false, false, false}, false);
    const auto tied = weights(2, 3, {false, false, false}, true);
    const auto loops = weights(2, 3, {true, false, false}, true);
    if (ordinary != std::array<double,4>{1,1,1.5,1.5} ||
        tied != std::array<double,4>{1,1,1.5,3} ||
        loops != std::array<double,4>{1,2,3,6}) throw std::logic_error("pair weights failed exact rank check");
    for (const auto topology : {Ordinary{false,false,false}, Ordinary{false,false,true},
                                Ordinary{true,false,false}, Ordinary{false,true,false}, Ordinary{true,true,false}}) {
        for (int i = 0; i < 128; ++i) for (int j = 0; j < 128; ++j) {
            const double a = (i+0.5)/128, b = (j+0.5)/128;
            const auto low = sample(weights(2, 3, topology, false), a, b);
            const auto high = sample(weights(2, 3, topology, true), a, b);
            if (low[0] > high[0] || low[1] > high[1]) throw std::logic_error("pair coin coupling failed");
        }
    }
}

} // namespace bond_pair

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            bond_pair::check_pairs();
            return 0;
        }
        if (argc != 13) throw std::invalid_argument("expected L, six seeds, burn, length, batch, pair cap, output");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16) throw std::invalid_argument("unsupported size");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), n = std::stoi(argv[10]), cap = std::stoi(argv[11]);
        if (burn < 0 || length < 1 || n < 1 || cap < 1) throw std::invalid_argument("invalid sampling budget");
        bond_pair::Replay replay(g, seeds[4], seeds[5], n, cap);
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

// Exact width-32 continuation of the successive monochrome wire scans.
#include "rank-wire-scale-path.inc"

#include <chrono>

namespace wire_scale {

using Clock = std::chrono::steady_clock;
constexpr int states = 7, columns = 17, fields = states*columns+5;
using Data = std::array<double, fields>;
using RowSupport = std::array<int, 4>;

double seconds(Clock::time_point start) {
    return std::chrono::duration<double>(Clock::now()-start).count();
}

class ScaleQuotient {
public:
    ScaleQuotient(int size, const std::vector<RowSupport>& rows) : index(size, -1) {
        std::vector<int> degree(size), ordered;
        for (const auto& row : rows) for (const int root : row) {
            if (++degree[root] == 1) ordered.push_back(root);
        }
        std::sort(ordered.begin(), ordered.end(), [&](int a, int b) {
            return degree[a] == degree[b] ? a < b : degree[a] < degree[b];
        });
        pivot.resize(ordered.size());
        fingerprints.resize(ordered.size());
        for (int i = 0; i < static_cast<int>(ordered.size()); ++i) index[ordered[i]] = i;
        for (const auto& row : rows) {
            Sparse v;
            for (const int root : row) v.push_back(index[root]);
            std::sort(v.begin(), v.end());
            while (!v.empty()) {
                auto& previous = pivot[v.front()];
                if (previous.empty()) {
                    previous = std::move(v);
                    break;
                }
                v = difference(v, previous);
            }
        }
        for (int i = static_cast<int>(ordered.size())-1; i >= 0; --i) {
            Word key = 0;
            if (pivot[i].empty()) key = hash_var(i);
            else for (std::size_t j = 1; j < pivot[i].size(); ++j) key ^= fingerprints[pivot[i][j]];
            fingerprints[i] = key;
        }
    }

    bool active(int root) const { return index[root] >= 0; }

    Word fingerprint(int root) const { return fingerprints[index[root]]; }

    Sparse signature(int root) const {
        if (!active(root)) throw std::logic_error("unmarked root has no reduced coordinate");
        Sparse row{index[root]}, remainder;
        while (!row.empty()) {
            const auto& p = pivot[row.front()];
            if (p.empty()) {
                remainder.push_back(row.front());
                row.erase(row.begin());
            } else {
                row = difference(row, p);
            }
        }
        return remainder;
    }

private:
    std::vector<int> index;
    std::vector<Sparse> pivot;
    std::vector<Word> fingerprints;
};

// A source-free degree-one root cannot occur in any representation of
// an endpoint vector supported on protected roots. Strip its unique row,
// and iterate. Retain the exact physical bond graph throughout.
void peel(std::vector<RowSupport>& rows, const std::vector<bool>& protect) {
    const int size = static_cast<int>(protect.size());
    const int n = static_cast<int>(rows.size());
    std::vector<int> degree(size), head(size, -1), next(4*n), pending;
    std::vector<bool> live(n, true);
    for (int i = 0; i < n; ++i) for (int c = 0; c < 4; ++c) {
        const int root = rows[i][c];
        next[4*i+c] = head[root];
        head[root] = 4*i+c;
        ++degree[root];
    }
    for (int x = 0; x < size; ++x) if (!protect[x] && degree[x] == 1) pending.push_back(x);
    while (!pending.empty()) {
        const int x = pending.back();
        pending.pop_back();
        if (degree[x] != 1) continue;
        int j = head[x];
        while (j >= 0 && !live[j/4]) j = next[j];
        if (j < 0) throw std::logic_error("peeled corner quotient lost its live row");
        live[j/4] = false;
        for (const int y : rows[j/4]) if (--degree[y] == 1 && !protect[y]) pending.push_back(y);
    }
    int end = 0;
    for (int i = 0; i < n; ++i) if (live[i]) rows[end++] = rows[i];
    rows.resize(end);
}

} // namespace wire_scale

#include "rank-wire-scale-source.inc"

namespace wire_scale {

class Axial {
public:
    explicit Axial(const Geometry& g) : volume(g.volume), target(g.volume) {
        for (int x = 0; x < volume; ++x) {
            for (int h = 0; h < 2; ++h) for (int a = 0; a < 3; ++a) {
                auto y = g.coordinate(x);
                y[a] = (y[a]+(h+1)*g.side/8)%g.side;
                target[x][h][a] = (y[0]*g.side+y[1])*g.side+y[2];
            }
        }
    }

    std::array<double, 4> read(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
                               const std::vector<int>& open, const std::vector<int>& corners) const {
        Dsu cluster(4*volume);
        for (const int id : open) {
            const auto& e = edges[id];
            cluster.join(e.color*volume+e.a, e.color*volume+e.b);
        }
        std::vector<RowSupport> rows;
        rows.reserve(corners.size());
        for (const int z : corners) {
            rows.push_back({cluster.root(z), cluster.root(volume+z),
                            cluster.root(2*volume+z), cluster.root(3*volume+z)});
        }
        const ScaleQuotient quotient(4*volume, rows);
        std::vector<Sparse> saved(4*volume);
        std::vector<bool> ready(4*volume);
        // A hash mismatch rules out equality. Every hash match is verified
        // by exact canonical quotient signatures.
        const auto equal = [&](int a, int b) {
            if (!quotient.active(a) || !quotient.active(b) ||
                quotient.fingerprint(a) != quotient.fingerprint(b)) return false;
            for (const int x : {a, b}) {
                if (ready[x]) continue;
                saved[x] = quotient.signature(x);
                ready[x] = true;
            }
            return saved[a] == saved[b];
        };
        std::array<double, 4> q{};
        for (int c = 0; c < 4; ++c) for (int x = 0; x < volume; ++x) {
            if (!r[x][c]) continue;
            const int a = cluster.root(c*volume+x);
            for (int h = 0; h < 2; ++h) for (const int y : target[x][h]) {
                const int weight = r[x][c]*r[y][c];
                if (!weight) continue;
                const int b = cluster.root(c*volume+y);
                const bool direct = a == b;
                if (direct) q[h] += weight;
                if (direct || equal(a, b)) q[2+h] += weight;
            }
        }
        for (auto& x : q) x /= 12*volume;
        return q;
    }

    std::array<double, 2> native(const std::array<Chain, 4>& chains) const {
        std::array<double, 2> q{};
        for (const auto& chain : chains) for (int x = 0; x < volume; ++x) {
            for (int h = 0; h < 2; ++h) for (const int y : target[x][h]) {
                q[h] += chain.spin[x]*chain.spin[y];
            }
        }
        for (auto& x : q) x /= 12*volume;
        return q;
    }

private:
    int volume;
    std::vector<std::array<std::array<int, 3>, 2>> target;
};

class Trial {
public:
    Trial(const Geometry& g, Word path_seed, Word native_seed, int n)
        : g(g), source(g), axial(g), rng(path_seed), native_rng(native_seed), n(n),
          edges(4*g.edges.size()), signs(g.volume), r(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        const auto build = Clock::now();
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
                const double weight = beta*std::abs(u);
                edges[id] = {a, b, c, std::tanh(weight), -std::expm1(-2*weight), u > 0};
                eligible.push_back(id);
            }
        }
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto read = [&](int state, const std::vector<int>& open) {
            const int offset = columns*state;
            const auto x_start = Clock::now();
            const auto x = source.sum(r, edges, open, corners);
            out[offset+15] += seconds(x_start)/n;
            double mean = 0;
            for (const double m : x) mean += m/x.size();
            out[offset] += mean/n;
            out[offset+1] += mean*mean/n;
            out[offset+2] += (mean > 0)/double(n);
            out[offset+3] += x[0]/n;
            out[offset+4] += x[0]*x[0]/n;
            const auto q_start = Clock::now();
            const auto q = axial.read(r, edges, open, corners);
            out[offset+16] += seconds(q_start)/n;
            for (int j = 0; j < 4; ++j) out[offset+5+j] += q[j]/n;
            out[offset+13] += double(open.size())/n;
        };
        out[123] = eligible.size();
        out[0+14] += seconds(build);
        for (int k = 0; k < n; ++k) {
            auto start = Clock::now();
            const auto initial = sampler.draw_edges(rng);
            out[0+14] += seconds(start)/n;
            color_wire::PhysicalPath path(g, edges, initial.fk), root(g, edges, initial.fk);
            read(0, initial.fk);
            for (int stage = 1, b = 4; b <= g.side; b *= 2, ++stage) {
                for (int c = 0; c < 4; ++c) {
                    start = Clock::now();
                    const auto wire = path.wires(c, b, corners);
                    record_wire(out, stage, wire);
                    if (b == g.side) {
                        const Word seed = rng();
                        std::mt19937_64 main_rng(seed), control_rng(seed);
                        path.update(c, sampler.draw_wired(c, wire.representative, main_rng));
                        out[columns*stage+14] += seconds(start)/n;
                        start = Clock::now();
                        const auto root_wire = root.wires(c, b, corners);
                        record_wire(out, 5, root_wire);
                        root.update(c, sampler.draw_wired(c, root_wire.representative, control_rng));
                        out[5*columns+14] += seconds(start)/n;
                    } else {
                        path.update(c, sampler.draw_wired(c, wire.representative, rng));
                        out[columns*stage+14] += seconds(start)/n;
                    }
                }
                read(stage, path.physical_edges());
            }
            read(5, root.physical_edges());
            start = Clock::now();
            std::vector<int> native;
            for (const int id : eligible) {
                const auto& e = edges[id];
                if (e.compatible && uniform(native_rng) < e.hi) native.push_back(id);
            }
            out[6*columns+14] += seconds(start)/n;
            read(6, native);
        }
        const auto q = axial.native(chains);
        out[119] = q[0];
        out[120] = q[1];
        for (const auto& chain : chains) {
            for (const auto& window : g.windows) {
                double m = 0;
                for (const auto& entry : window) m += entry.weight*chain.spin[entry.site];
                out[121] += m*m/16;
            }
        }
        out[122] = sampler.past;
        return out;
    }

private:
    const Geometry& g;
    scale_readout::SourceReadout source;
    Axial axial;
    std::mt19937_64 rng, native_rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> signs, r;

    void record_wire(Data& out, int stage, const color_wire::Wiring& wire) {
        const int offset = columns*stage;
        out[offset+9] += double(wire.pairs)/n;
        out[offset+10] += double(wire.distant)/n;
        out[offset+11] += double(wire.cross_child)/n;
        out[offset+12] += double(wire.groups)/n;
    }
};

void reader_self_test() {
    const Geometry g(8, true);
    std::vector<Spin> r(g.volume, {1, 1, 1, 1});
    std::vector<int> corners;
    std::vector<ColoredEdge> edges;
    for (int v = 0; v < g.volume; ++v) corners.push_back(v);
    for (const auto [a,b] : g.edges) for (int c = 0; c < 4; ++c) edges.push_back({a,b,c,0,0,false});
    scale_readout::SourceReadout next(g);
    magnetic_extension::SourceReadout old(g);
    const Axial axial(g);
    const color_wire::AxialPairs previous(g);
    std::mt19937_64 rng(41233);
    int nonzero = 0;
    for (int sample = 0; sample < 8; ++sample) {
        std::vector<int> open;
        const double threshold = 0.16+0.04*sample;
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) if (uniform(rng) < threshold) open.push_back(i);
        const auto a = next.sum(r, edges, open, corners), b = old.sum(r, edges, open, corners);
        for (int m = 0; m < magnetic_extension::members; ++m) {
            if (std::abs(a[m]-b[m]) > 1e-12) throw std::logic_error("optimized four-window read changed source span");
            nonzero += a[m] > 0;
        }
        if (axial.read(r, edges, open, corners) != previous.read(r, edges, open, corners)) {
            throw std::logic_error("fingerprinted axial read changed exact quotient result");
        }
    }
    if (!nonzero) throw std::logic_error("source optimization test lacked a positive witness");
}

} // namespace wire_scale

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            color_wire::wire_self_test();
            wire_scale::reader_self_test();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six seeds, burn, length, batch and output");
        const Geometry g(32, true);
        std::array<Word, 6> seeds{};
        for (int j = 0; j < 6; ++j) seeds[j] = std::stoull(argv[1+j]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid sampling budget");
        wire_scale::Trial trial(g, seeds[4], seeds[5], n);
        std::ofstream out(argv[10], std::ios::binary);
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

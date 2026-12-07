// A physical-bond color sweep with dyadic triple-component wires.
#include "rank-color-wire-sampler.inc"

namespace magnetic_probe {
struct WindowEntry {
    int member;
    int window;
    double weight;
};
}

#include "rank-magnetic-extension-source.inc"

#include <optional>

namespace color_wire {

constexpr int stage_fields = 10, baseline_fields = 48, fields = 79;
using Data = std::array<double, fields>;
using Mass = magnetic_extension::Mass;

struct Wiring {
    std::vector<int> representative;
    int pairs = 0, distant = 0, cross_child = 0, groups = 0;
};

class PhysicalPath {
public:
    PhysicalPath(const Geometry& g, const std::vector<ColoredEdge>& edges, const std::vector<int>& initial)
        : g(g), edges(edges), components{Dsu(g.volume), Dsu(g.volume), Dsu(g.volume), Dsu(g.volume)} {
        for (const int id : initial) {
            const auto& e = edges[id];
            bonds[e.color].push_back(id);
            components[e.color].join(e.a, e.b);
        }
    }

    Wiring wires(int color, int width, const std::vector<int>& corners) {
        using Key = std::array<int, 5>;
        std::vector<Key> keys;
        keys.reserve(corners.size());
        for (const int z : corners) {
            Key row{};
            row[0] = tile(g, z, width);
            int i = 1;
            for (int c = 0; c < 4; ++c) {
                if (c != color) row[i++] = components[c].root(z);
            }
            row[4] = z;
            keys.push_back(row);
        }
        std::sort(keys.begin(), keys.end());
        Wiring out;
        int first = 0;
        for (int j = 1; j < static_cast<int>(keys.size()); ++j) {
            if (!std::equal(keys[j].begin(), keys[j].begin()+4, keys[first].begin())) {
                first = j;
                continue;
            }
            if (out.representative.empty()) {
                out.representative.resize(g.volume);
                for (int z = 0; z < g.volume; ++z) out.representative[z] = z;
            }
            const int a = keys[first][4], b = keys[j][4];
            out.representative[b] = a;
            ++out.pairs;
            out.groups += j == first+1;
            out.cross_child += tile(g, a, width/2) != tile(g, b, width/2);
            const auto p = g.coordinate(a), q = g.coordinate(b);
            int distance = 0;
            for (int axis = 0; axis < 3; ++axis) {
                const int delta = std::abs(p[axis]-q[axis]);
                distance += std::min(delta, g.side-delta);
            }
            out.distant += distance > 1;
        }
        return out;
    }

    void update(int color, std::vector<int> open) {
        components[color] = Dsu(g.volume);
        for (const int id : open) {
            const auto& e = edges[id];
            if (e.color != color) throw std::logic_error("physical bond changed color on quotient");
            components[color].join(e.a, e.b);
        }
        bonds[color] = std::move(open);
    }

    std::vector<int> physical_edges() const {
        std::vector<int> result;
        std::size_t size = 0;
        for (const auto& row : bonds) size += row.size();
        result.reserve(size);
        for (const auto& row : bonds) result.insert(result.end(), row.begin(), row.end());
        return result;
    }

private:
    const Geometry& g;
    const std::vector<ColoredEdge>& edges;
    std::array<Dsu, 4> components;
    std::array<std::vector<int>, 4> bonds;
};

void source_moments(Data& out, int offset, const Mass& x, int n) {
    double m = 0;
    for (const auto v : x) m += v/x.size();
    out[offset] += m/n;
    out[offset+1] += m*m/n;
    out[offset+2] += (m > 0)/double(n);
    out[offset+3] += x[0]/n;
    out[offset+4] += x[0]*x[0]/n;
}

class AxialPairs {
public:
    explicit AxialPairs(const Geometry& g) : volume(g.volume), target(g.volume) {
        for (int x = 0; x < volume; ++x) {
            for (int j = 0; j < 2; ++j) {
                for (int a = 0; a < 3; ++a) {
                    auto y = g.coordinate(x);
                    y[a] = (y[a]+(g.side/8)*(j+1))%g.side;
                    target[x][j][a] = (y[0]*g.side+y[1])*g.side+y[2];
                }
            }
        }
    }

    std::array<double, 4> read(const std::vector<Spin>& r, const std::vector<ColoredEdge>& all,
                               const std::vector<int>& open, const std::vector<int>& corners) const {
        Dsu components(4*volume);
        for (const int id : open) {
            const auto& e = all[id];
            components.join(e.a+e.color*volume, e.b+e.color*volume);
        }
        Relations relations(4*volume);
        for (const int z : corners) {
            relations.add({components.root(z), components.root(volume+z),
                           components.root(2*volume+z), components.root(3*volume+z)});
        }
        std::vector<Sparse> signature(4*volume);
        std::vector<bool> ready(4*volume);
        const auto equal = [&](int x, int y) {
            if (!relations.active(x) || !relations.active(y)) return false;
            for (const int root : {x, y}) {
                if (ready[root]) continue;
                signature[root] = relations.signature(root);
                ready[root] = true;
            }
            return signature[x] == signature[y];
        };
        std::array<double, 4> q{};
        for (int c = 0; c < 4; ++c) {
            const int shift = c*volume;
            for (int x = 0; x < volume; ++x) {
                if (!r[x][c]) continue;
                const int a = components.root(shift+x);
                for (int j = 0; j < 2; ++j) {
                    for (const int y : target[x][j]) {
                        const int weight = r[x][c]*r[y][c];
                        if (!weight) continue;
                        const int b = components.root(shift+y);
                        const bool monochrome = a == b;
                        if (monochrome) q[j] += weight;
                        if (monochrome || equal(a, b)) q[2+j] += weight;
                    }
                }
            }
        }
        for (auto& v : q) v /= 12*volume;
        return q;
    }

    std::array<double, 2> spin(const std::array<Chain, 4>& chains) const {
        std::array<double, 2> q{};
        for (const auto& chain : chains) {
            for (int x = 0; x < volume; ++x) {
                for (int j = 0; j < 2; ++j) {
                    for (const int y : target[x][j]) q[j] += chain.spin[x]*chain.spin[y];
                }
            }
        }
        for (auto& v : q) v /= 12*volume;
        return q;
    }

private:
    int volume;
    std::vector<std::array<std::array<int, 3>, 2>> target;
};

class Trial {
public:
    Trial(const Geometry& g, Word proposal_seed, Word native_seed, int n, bool comparisons)
        : g(g), source(g), rng(proposal_seed), native_rng(native_seed), n(n), comparisons(comparisons),
          edges(4*g.edges.size()), r(g.volume), signs(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(signs[i][c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        std::vector<int> eligible;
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
        std::optional<AxialPairs> axial;
        if (comparisons) axial.emplace(g);
        const auto observe = [&](const std::vector<int>& open, int offset, int state) {
            const auto x = source.sum(r, edges, open, corners);
            source_moments(out, offset, x, n);
            if (axial) {
                const auto pair = axial->read(r, edges, open, corners);
                for (int i = 0; i < 4; ++i) out[53+4*state+i] += pair[i]/n;
            }
            if (checked != 0) return;
            std::vector<std::uint8_t> exact(edges.size());
            for (const int id : open) exact[id] = 1;
            if (std::abs(x[0]-contact(g, r, edges, exact)) > 1e-12) {
                throw std::logic_error("wired optimized and direct source read disagree");
            }
        };
        for (int j = 0; j < n; ++j) {
            const auto initial = sampler.draw_edges(rng);
            PhysicalPath path(g, edges, initial.fk);
            std::optional<PhysicalPath> root_only;
            if (comparisons) root_only.emplace(g, edges, initial.fk);
            observe(initial.fk, 0, 0);
            out[9] += double(initial.fk.size())/n;
            for (int stage = 1, b = 4; b <= g.side; b *= 2, ++stage) {
                const int offset = stage_fields*stage;
                for (int c = 0; c < 4; ++c) {
                    const auto wire = path.wires(c, b, corners);
                    out[offset+5] += double(wire.pairs)/n;
                    out[offset+6] += double(wire.distant)/n;
                    out[offset+7] += double(wire.cross_child)/n;
                    out[offset+8] += double(wire.groups)/n;
                    if (root_only && b == g.side) {
                        const auto root_wire = root_only->wires(c, b, corners);
                        const Word seed = rng();
                        std::mt19937_64 actual_rng(seed), root_rng(seed);
                        path.update(c, sampler.draw_wired(c, wire.representative, actual_rng));
                        root_only->update(c, sampler.draw_wired(c, root_wire.representative, root_rng));
                    } else {
                        path.update(c, sampler.draw_wired(c, wire.representative, rng));
                    }
                }
                const auto open = path.physical_edges();
                observe(open, offset, stage);
                out[offset+9] += double(open.size())/n;
            }
            if (root_only) observe(root_only->physical_edges(), 48, 5);
            std::vector<int> native;
            for (const int id : eligible) {
                const auto& e = edges[id];
                if (e.compatible && uniform(native_rng) < e.hi) native.push_back(id);
            }
            observe(native, 40, 4);
            out[45] += double(native.size())/n;
            ++checked;
        }
        out[46] = sampler.past;
        out[47] = eligible.size();
        if (axial) {
            const auto q = axial->spin(chains);
            out[77] = q[0];
            out[78] = q[1];
        }
        return out;
    }

private:
    const Geometry& g;
    magnetic_extension::SourceReadout source;
    std::mt19937_64 rng, native_rng;
    int n, checked = 0;
    bool comparisons;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r, signs;
};

void wire_self_test() {
    const Geometry g(4, false);
    std::vector<Spin> r(g.volume);
    r[0][0] = r[1][0] = r[2][0] = 1;
    corner_source::ColorSampler sampler(g, r);
    std::vector<int> representative(g.volume);
    for (int i = 0; i < g.volume; ++i) representative[i] = i;
    representative[2] = 0;
    std::mt19937_64 rng(913774);
    int full = 0;
    for (int i = 0; i < 12000; ++i) full += sampler.draw_wired(0, representative, rng).size() == 2;
    const double p = std::tanh(beta);
    if (std::abs(full/12000.0-2*p*p/(1+p*p)) > 0.017) {
        throw std::logic_error("wired FK toy disagrees with exact parallel-edge probability");
    }
    representative[1] = 0;
    int loops = 0;
    for (int i = 0; i < 12000; ++i) loops += sampler.draw_wired(0, representative, rng).size() == 2;
    const double q = -std::expm1(-2*beta);
    if (std::abs(loops/12000.0-q*q) > 0.017) {
        throw std::logic_error("quotient FK toy disagrees with exact loop probability");
    }
    std::vector<ColoredEdge> edges;
    for (int c = 0; c < 4; ++c) edges.push_back({0, 1, c, 0, 0, false});
    PhysicalPath path(g, edges, {1, 2, 3});
    const auto before = path.wires(0, 4, {0, 1});
    path.update(1, {});
    const auto after = path.wires(0, 4, {0, 1});
    if (before.pairs != 1 || before.representative[1] != 0 || after.pairs != 0) {
        throw std::logic_error("wire choice did not follow updated physical graph");
    }
}

} // namespace color_wire

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            corner_source::color_self_test();
            color_wire::wire_self_test();
            return 0;
        }
        if (argc != 12 && argc != 13) throw std::invalid_argument("expected L, six seeds, burn, length, batch, output and optional comparison flag");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16) throw std::invalid_argument("unsupported size");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), n = std::stoi(argv[10]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid sampling budget");
        const bool comparisons = argc == 13 && std::string_view(argv[12]) == "--comparisons";
        if (argc == 13 && !comparisons) throw std::invalid_argument("expected --comparisons as last argument");
        color_wire::Trial trial(g, seeds[4], seeds[5], n, comparisons);
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            const int width = comparisons ? color_wire::fields : color_wire::baseline_fields;
            out.write(reinterpret_cast<const char*>(row.data()), width*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

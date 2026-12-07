// Hard neutral port glues at the root of the exact width-four child law.
#include "rank-port-glue-native.inc"

namespace port_glue {

constexpr int stages = 3, stage_fields = 6, fields = 36;
using Sample = std::array<double, fields>;
using Vector = Row<4>;
using Port = std::vector<std::pair<int, Vector>>;

bool zero(const Vector& row) { return leading<4>(row) == 256; }

void add(Vector& a, const Vector& b) {
    for (int i = 0; i < 4; ++i) a[i] ^= b[i];
}

class Basis {
public:
    Vector residual(Vector row) const {
        Vector out{};
        for (unsigned i = leading<4>(row); i < 256; i = leading<4>(row)) {
            if (stamp[i] != epoch) {
                const unsigned word = i/64;
                const Word lead = Word{1} << (i%64);
                row[word] ^= lead;
                out[word] ^= lead;
            } else {
                add(row, pivots[i]);
            }
        }
        return out;
    }

    void clear() { ++epoch; }

    void insert(Vector row) {
        for (unsigned i = leading<4>(row); i < 256; i = leading<4>(row)) {
            if (stamp[i] != epoch) {
                stamp[i] = epoch;
                pivots[i] = row;
                return;
            }
            add(row, pivots[i]);
        }
    }

private:
    unsigned epoch = 1;
    std::array<unsigned, 256> stamp{};
    std::array<Vector, 256> pivots{};
};

struct EdgePort {
    int group;
    Vector row;
};

std::vector<EdgePort> port_rows(const Geometry& g, const std::vector<Spin>& amplitude,
                                const std::vector<ColoredEdge>& edges) {
    Dsu seam(g.volume);
    for (const auto& edge : edges) {
        if (tile(g, edge.a, 4) != tile(g, edge.b, 4)) seam.join(edge.a, edge.b);
    }
    std::vector<int> seam_group(g.volume, -1), slot(g.volume, -1);
    int groups = 8;
    std::vector<int> size(8);
    std::vector<EdgePort> out;
    out.reserve(edges.size());
    for (const auto& edge : edges) {
        int group = tile(g, edge.a, 4);
        int a, b;
        if (group == tile(g, edge.b, 4)) {
            const auto local = [&](int v) {
                const auto [x, y, z] = g.coordinate(v);
                return 16*(x%4)+4*(y%4)+z%4;
            };
            a = local(edge.a);
            b = local(edge.b);
        } else {
            const int root = seam.root(edge.a);
            if (seam_group[root] < 0) {
                seam_group[root] = groups++;
                size.push_back(0);
            }
            group = seam_group[root];
            for (const int v : {edge.a, edge.b}) if (slot[v] < 0) slot[v] = size[group]++;
            if (size[group] > 8) throw std::logic_error("oversized seam block");
            a = slot[edge.a];
            b = slot[edge.b];
        }
        Vector row{};
        add_endpoint<4>(row, a, edge.color, amplitude[edge.a][0] == 1);
        add_endpoint<4>(row, b, edge.color, amplitude[edge.b][0] == 1);
        out.push_back({group, row});
    }
    return out;
}

Port assemble(const std::array<int, 4>& bonds, const std::vector<EdgePort>& rows) {
    Port out;
    for (const int id : bonds) {
        const auto& [group, row] = rows[id];
        const auto it = std::lower_bound(out.begin(), out.end(), group,
                                         [](const auto& a, int b) { return a.first < b; });
        if (it != out.end() && it->first == group) add(it->second, row);
        else out.insert(it, {group, row});
    }
    std::erase_if(out, [](const auto& p) { return zero(p.second); });
    return out;
}

struct Gate {
    Port port;
    std::array<int, 4> bonds{};
    int origin = -1, color = -1, distance = -1, corners = -1;
    double floor = 0, score = 0;
};

class Plaquettes {
public:
    explicit Plaquettes(const Geometry& g) : g(g), near(g.volume), distance(g.volume) {
        for (int i = 0; i < g.volume; ++i) {
            const auto p = g.coordinate(i);
            for (int j = 0; j < 3; ++j) {
                auto q = p;
                q[j] = (q[j]+1)%g.side;
                near[i][j] = (q[0]*g.side+q[1])*g.side+q[2];
            }
            int closest = 3*g.side;
            for (const auto& window : g.windows) {
                for (const auto& entry : window) {
                    const auto q = g.coordinate(entry.site);
                    int d = 0;
                    for (int j = 0; j < 3; ++j) {
                        const int delta = std::abs(p[j]-q[j]);
                        d += std::min(delta, g.side-delta);
                    }
                    closest = std::min(closest, d);
                }
            }
            distance[i] = closest;
        }
    }

    std::array<Gate, 2> choose(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
                                const std::vector<EdgePort>& rows) const {
        std::vector<std::array<int, 4>> id(3*g.volume, {-1, -1, -1, -1});
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const auto& e = edges[i];
            for (int a = 0; a < 3; ++a) if (near[e.a][a] == e.b) id[3*e.a+a][e.color] = i;
        }
        std::vector<Gate> candidates;
        for (int x = 0; x < g.volume; ++x) {
            for (int a = 0; a < 3; ++a) {
                for (int b = a+1; b < 3; ++b) {
                    const int y = near[x][a], z = near[x][b], w = near[y][b];
                    const int child = tile(g, x, 4);
                    // Exactly one of the two directions crosses a child seam.
                    if ((tile(g, y, 4) == child) == (tile(g, z, 4) == child)) continue;
                    const int d = std::min({distance[x], distance[y], distance[z], distance[w]});
                    const int corners = int(r[x][0] == 1)+int(r[y][0] == 1)+int(r[z][0] == 1)+int(r[w][0] == 1);
                    // Attach neutral gates to the corner network supporting the four-color source.
                    if (corners < 2) continue;
                    for (int c = 0; c < 4; ++c) {
                        const std::array bonds{id[3*x+a][c], id[3*x+b][c], id[3*y+b][c], id[3*z+a][c]};
                        if (std::find(bonds.begin(), bonds.end(), -1) != bonds.end()) continue;
                        double floor = 1;
                        for (const int bond : bonds) floor *= edges[bond].lo;
                        auto port = assemble(bonds, rows);
                        if (port.empty()) continue;
                        const double score = std::sqrt(floor)*(1+0.15*corners)/std::pow(d+1.0, 2);
                        candidates.push_back({std::move(port), bonds, 3*x+a+3*g.volume*b, c, d, corners, floor, score});
                    }
                }
            }
        }
        std::array<Gate, 2> selected;
        if (candidates.empty()) return selected;
        selected[0] = *std::max_element(candidates.begin(), candidates.end(),
                                        [](const Gate& a, const Gate& b) { return a.score < b.score; });
        double best = -1;
        for (const auto& candidate : candidates) {
            if (candidate.port == selected[0].port) continue;
            bool shared = false;
            for (const int bond : candidate.bonds) {
                if (std::find(selected[0].bonds.begin(), selected[0].bonds.end(), bond) != selected[0].bonds.end()) {
                    shared = true;
                }
            }
            const double score = candidate.score*(shared ? 2 : 1);
            if (score <= best) continue;
            best = score;
            selected[1] = candidate;
        }
        return selected;
    }

private:
    const Geometry& g;
    std::vector<std::array<int, 3>> near;
    std::vector<int> distance;
};

struct Trigger {
    bool first, second_before, second_after;
};

class Charges {
public:
    Charges(const std::vector<EdgePort>& rows, const std::array<Gate, 2>& selected)
        : rows(rows), selected(selected) {
        for (const auto& row : rows) group_count = std::max(group_count, row.group+1);
        used.assign(group_count, -1);
        for (const auto& gate : selected) {
            for (const auto& [group, row] : gate.port) {
                if (used[group] >= 0) continue;
                used[group] = static_cast<int>(basis.size());
                basis.emplace_back();
            }
        }
    }

    Trigger read(const std::vector<int>& open) {
        for (auto& group : basis) group.clear();
        for (const int id : open) {
            const auto& [group, row] = rows[id];
            if (used[group] >= 0) basis[used[group]].insert(row);
        }
        const auto a = residual(selected[0].port);
        const auto b = residual(selected[1].port);
        const bool i1 = !selected[0].port.empty() && a.empty();
        const bool i2 = !selected[1].port.empty() && b.empty();
        const bool alias = !selected[1].port.empty() && a == b;
        return {i1, i2, i2 || alias};
    }

private:
    const std::vector<EdgePort>& rows;
    const std::array<Gate, 2>& selected;
    int group_count = 0;
    std::vector<int> used;
    std::vector<Basis> basis;

    Port residual(const Port& port) const {
        Port out;
        for (const auto& [group, row] : port) {
            const auto rest = basis[used[group]].residual(row);
            if (!zero(rest)) out.push_back({group, rest});
        }
        return out;
    }
};

struct Batch {
    double x = 0, x2 = 0, bit = 0, xbit = 0, positive = 0;
    int count = 0;

    void add(double value, bool indicator) {
        ++count;
        x += value;
        x2 += value*value;
        bit += indicator;
        xbit += indicator*value;
        positive += value > 0;
    }

    void write(Sample& s, int stage) const {
        const int offset = stage_fields*stage;
        s[offset] = x/count;
        s[offset+1] = x2/count;
        s[offset+2] = bit/count;
        s[offset+3] = xbit/count;
        s[offset+4] = (x*bit-xbit)/(count*(count-1));
        s[offset+5] = positive/count;
    }
};

class Trial {
public:
    Trial(const Geometry& g, Word proposal_seed, Word coin_seed, int n)
        : g(g), plaquettes(g), proposal(proposal_seed), coin(coin_seed), n(n) {}

    Sample measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto p = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(p[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g, amplitude);
        const auto rows = port_rows(g, amplitude, edges);
        const auto gates = plaquettes.choose(amplitude, edges, rows);
        Charges charges(rows, gates);
        active_kernel::NativeEight tree(g, amplitude, edges, corners);
        std::array<Batch, stages> batch;
        Sample out{};
        for (int trials = 1; trials <= 1024*n; ++trials) {
            const auto draw = tree.propose(proposal);
            const auto trigger = charges.read(draw.edges);
            const bool accept1 = gates[0].port.empty() || trigger.first || (coin() & 1);
            const bool accept2 = accept1 && (gates[1].port.empty() || trigger.second_after || (coin() & 1));
            const bool take0 = batch[0].count < n;
            const bool take1 = batch[1].count < n && accept1;
            const bool take2 = batch[2].count < n && accept2;
            if (!(take0 || take1 || take2)) continue;
            std::vector<std::uint8_t> open(edges.size());
            for (const int id : draw.edges) open[id] = 1;
            const auto all_sides = [&](const Gate& gate) {
                return !gate.port.empty() && std::all_of(gate.bonds.begin(), gate.bonds.end(),
                                                         [&](int e) { return open[e]; });
            };
            if ((!trigger.first && all_sides(gates[0])) || (!trigger.second_before && all_sides(gates[1]))) {
                throw std::logic_error("open plaquette did not span its neutral port charge");
            }
            const double x = contact(g, amplitude, edges, open);
            if (take0) batch[0].add(x, trigger.first);
            if (take1) {
                batch[1].add(x, trigger.second_after);
                out[18] += (trigger.second_after && !trigger.second_before)/double(n);
                out[19] += trigger.second_before/double(n);
            }
            if (take2) batch[2].add(x, false);
            if (batch[2].count < n) continue;
            if (batch[0].count != n || batch[1].count != n) throw std::logic_error("incomplete prerejection batch");
            for (int j = 0; j < stages; ++j) batch[j].write(out, j);
            out[20] = trials;
            out[21] = tree.past();
            for (int j = 0; j < 2; ++j) {
                const int k = 22+7*j;
                const auto& gate = gates[j];
                out[k] = !gate.port.empty();
                out[k+1] = gate.floor;
                out[k+2] = gate.distance;
                out[k+3] = gate.corners;
                out[k+4] = gate.origin;
                out[k+5] = gate.color;
                out[k+6] = gate.port.size();
            }
            return out;
        }
        throw std::logic_error("nested hard-glue rejection exceeded its attempt bound");
    }

private:
    const Geometry& g;
    Plaquettes plaquettes;
    std::mt19937_64 proposal, coin;
    int n;
};

void charge_self_test() {
    // One open row joins coordinate 0 to 1. Two distinct charges reduce
    // to the same nonzero vector. The second activates only modulo the first.
    Vector e0{}, e1{}, pair{};
    e0[0] = 1;
    e1[0] = 2;
    pair[0] = 3;
    const std::vector<EdgePort> rows{{0, pair}};
    std::array<Gate, 2> gates;
    gates[0].port.emplace_back(0, e0);
    gates[1].port.emplace_back(0, e1);
    Charges charges(rows, gates);
    const auto before = charges.read({});
    const auto after = charges.read({0});
    if (before.first || before.second_before || before.second_after ||
        after.first || after.second_before || !after.second_after) {
        throw std::logic_error("quotient test failed to isolate a genuine alias");
    }
}

} // namespace port_glue

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            core_experiment::full_core_self_test();
            port_glue::charge_self_test();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six seeds, burn, length, batch size, output");
        const Geometry g(8, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+1]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 2) throw std::invalid_argument("invalid chain or batch length");
        port_glue::Trial trial(g, seeds[4], seeds[5], n);
        std::ofstream out(argv[10], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

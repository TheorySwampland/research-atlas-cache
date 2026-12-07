// Three signed selectors paid at widths four, eight, and sixteen.
#include <numeric>

#include "rank-magnetic-probe-orbit.inc"
#include "rank-magnetic-probe-core.inc"

namespace magnetic_three {

constexpr int leaves = 8, all = (1 << leaves)-1, columns = 14;
using Record = std::array<double, columns>;
using Distribution = std::array<double, leaves>;
using Bit = std::array<bool, leaves>;

class Crossings {
public:
    explicit Crossings(const Geometry& g) : g(g), core(g.volume), face(g.volume) {
        for (int site = 0; site < g.volume; ++site) {
            core[site] = tile(g, site, 4);
            const auto xyz = g.coordinate(site);
            for (int axis = 0; axis < 3; ++axis) {
                if (xyz[axis]%4 == 0) face[site] |= 1u << (2*axis);
                if (xyz[axis]%4 == 3) face[site] |= 2u << (2*axis);
            }
        }
    }

    int count(const std::vector<ColoredEdge>& edges, const std::vector<int>& open) const {
        Dsu clusters(4*g.volume);
        for (const int i : open) {
            const auto& e = edges[i];
            if (core[e.a] == core[e.b]) clusters.join(e.color*g.volume+e.a, e.color*g.volume+e.b);
        }
        std::vector<unsigned> touching(4*g.volume);
        std::array<bool, 64*4*3> complete{};
        for (int c = 0; c < 4; ++c) {
            for (int site = 0; site < g.volume; ++site) {
                if (!face[site]) continue;
                touching[clusters.root(c*g.volume+site)] |= face[site];
            }
        }
        for (int c = 0; c < 4; ++c) {
            for (int v = 0; v < g.volume; ++v) {
                const unsigned hit = touching[c*g.volume+v];
                if (!hit) continue;
                for (int axis = 0; axis < 3; ++axis) {
                    if (((hit >> (2*axis)) & 3u) == 3u) complete[12*core[v]+3*c+axis] = true;
                }
            }
        }
        return std::count(complete.begin(), complete.end(), true);
    }

private:
    const Geometry& g;
    std::vector<int> core;
    std::vector<unsigned> face;
};

double weighted(const Distribution& dist, const Distribution& readout) {
    return std::inner_product(dist.begin(), dist.end(), readout.begin(), 0.0);
}

double probability(const Distribution& dist, const Bit& bit) {
    return std::inner_product(dist.begin(), dist.end(), bit.begin(), 0.0);
}

Distribution merge(const Distribution& first, const Distribution& second, const Bit& report) {
    const double p = probability(first, report), q = probability(second, report);
    Distribution out{};
    for (int i = 0; i < leaves; ++i) {
        out[i] = first[i]*(0.5 + (int(report[i])-q)/4) + second[i]*(0.5 + (int(report[i])-p)/4);
    }
    return out;
}

void add(Distribution& a, const Distribution& b, double weight) {
    for (int i = 0; i < leaves; ++i) a[i] += weight*b[i];
}

struct Tournament {
    std::array<Distribution, 4> endpoint{};

    explicit Tournament(const std::array<Bit, 3>& report) {
        endpoint[0].fill(1.0/leaves);
        std::array<Distribution, all+1> winner{};
        for (int mask = 1; mask <= all; ++mask) {
            const int n = std::popcount(unsigned(mask));
            if (n == 1) {
                winner[mask][std::countr_zero(unsigned(mask))] = 1;
            } else if (n == 2) {
                const int low = mask & -mask;
                winner[mask] = merge(winner[low], winner[mask^low], report[0]);
                add(endpoint[1], winner[mask], 1.0/28);
            }
        }
        for (int mask = 1; mask <= all; ++mask) {
            if (std::popcount(unsigned(mask)) != 4) continue;
            for (int sub = (mask-1)&mask; sub; sub = (sub-1)&mask) {
                const int other = mask^sub;
                if (sub < other && std::popcount(unsigned(sub)) == 2) {
                    add(winner[mask], merge(winner[sub], winner[other], report[1]), 1.0/3);
                }
            }
            add(endpoint[2], winner[mask], 1.0/70);
            if (mask < (all^mask)) {
                // The other quartet might not be ready until its own loop iteration.
                continue;
            }
            add(endpoint[3], merge(winner[mask], winner[all^mask], report[2]), 1.0/35);
        }
        for (const auto& d : endpoint) {
            const double total = std::accumulate(d.begin(), d.end(), 0.0);
            if (std::abs(total-1) > 1e-12) throw std::logic_error("conditional tournament lost probability");
        }
    }
};

class Trial {
public:
    Trial(const Geometry& g, Word seed, int phase, std::array<int, 3> cut)
        : g(g), orbit(g), crossing(g), rng(seed), phase(phase), cut(cut) {}

    Record measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto colors = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(colors[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g, amplitude);
        core_experiment::CoreTree tree(g, amplitude, edges);
        std::array<int, core_experiment::parent_count+1> caps{};
        int tries = 0;
        const auto original = [&]() {
            ++tries;
            auto draw = tree.propose(core_experiment::parent_count, caps, rng);
            const int span = crossing.count(edges, draw.edges);
            const std::array<int, 3> reports{span, draw.duplicates[3], draw.duplicates[4]};
            return Proposal{std::move(draw), reports};
        };
        const auto baseline = [&]() {
            for (int n = 0; n < 1024; ++n) {
                auto draw = original();
                if (draw.report[0] < cut[0] || (rng() & 1) == 0) return draw;
            }
            throw std::runtime_error("width-four penalty rejection exceeded bound");
        };
        const auto choose = [&](Proposal a, Proposal b, int stage) {
            const double u = uniform(rng);
            const double w = 0.5 + (int(a.report[stage] >= cut[stage])-int(b.report[stage] >= cut[stage]))/4.0;
            return u < w ? std::move(a) : std::move(b);
        };
        Record row{};
        if (phase == 0) {
            row[13] = original().report[0];
        } else if (phase == 1) {
            auto a = baseline(), b = baseline();
            row[13] = choose(std::move(a), std::move(b), 0).report[1];
        } else if (phase == 2) {
            auto a = baseline(), b = baseline(), c = baseline(), d = baseline();
            auto first = choose(std::move(a), std::move(b), 0);
            auto second = choose(std::move(c), std::move(d), 0);
            row[13] = choose(std::move(first), std::move(second), 1).report[2];
        } else {
            std::array<Bit, 3> bills{};
            Distribution mass{};
            for (int i = 0; i < leaves; ++i) {
                const auto draw = baseline();
                const auto x = orbit.read(amplitude, edges, draw.graph.edges, corners);
                mass[i] = std::accumulate(x.begin(), x.end(), 0.0)/x.size();
                for (int stage = 0; stage < 3; ++stage) bills[stage][i] = draw.report[stage] >= cut[stage];
                row[4] += mass[i]*mass[i]/leaves;
                row[5] += (mass[i] > 0)/double(leaves);
                row[6] += x[0]/leaves;
                row[7] += x[0]*x[0]/leaves;
                if (!checked) {
                    std::vector<std::uint8_t> open(edges.size());
                    for (const int id : draw.graph.edges) {
                        if (open[id]) throw std::logic_error("physical edge emitted twice");
                        open[id] = 1;
                    }
                    if (std::abs(x[0]-contact(g, amplitude, edges, open)) > 1e-12) {
                        throw std::logic_error("orbit readout differs from direct exact source sum");
                    }
                    checked = true;
                }
            }
            const Tournament tournament(bills);
            for (int stage = 0; stage < 4; ++stage) row[stage] = weighted(tournament.endpoint[stage], mass);
            for (int stage = 0; stage < 3; ++stage) row[8+stage] = probability(tournament.endpoint[stage], bills[stage]);
        }
        row[11] = tries;
        core_experiment::Sample stats{};
        tree.stats(stats);
        row[12] = std::max(stats[core_experiment::width_four_max_past], stats[core_experiment::interface_max_past]);
        return row;
    }

private:
    struct Proposal { Draw graph; std::array<int, 3> report; };
    const Geometry& g;
    magnetic_probe::WindowOrbit orbit;
    Crossings crossing;
    std::mt19937_64 rng;
    int phase;
    std::array<int, 3> cut;
    bool checked = false;
};

void self_test() {
    const Geometry g(16, true);
    Crossings crossing(g);
    const std::vector<ColoredEdge> edges{{0,256,0,0,0,false},{256,512,0,0,0,false},{512,768,0,0,0,false},
                                         {768,1024,0,0,0,false},{256,512,1,0,0,false}};
    if (crossing.count(edges, {0,1,2,3,4}) != 1 || crossing.count(edges, {0,1,3,4}) != 0) {
        throw std::logic_error("local opposite-face crossing check failed");
    }
    std::array<Bit, 3> bit{};
    for (auto& a : bit) for (int i = leaves/2; i < leaves; ++i) a[i] = true;
    Distribution x{};
    for (int i = leaves/2; i < leaves; ++i) x[i] = 1;
    const Tournament t(bit);
    const std::array<double, 2> expected{0.5, 9./14};
    for (int s = 0; s < static_cast<int>(expected.size()); ++s) {
        if (std::abs(weighted(t.endpoint[s], x)-expected[s]) > 1e-12) {
            throw std::logic_error("first-stage U-statistic exact check failed");
        }
    }
    for (int s = 1; s <= 3; ++s) {
        if (!(weighted(t.endpoint[s], x) > weighted(t.endpoint[s-1], x))) {
            throw std::logic_error("each repeated upward comparator must improve the toy source");
        }
    }
}

} // namespace magnetic_three

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            core_experiment::full_core_self_test();
            magnetic_three::self_test();
            return 0;
        }
        if (argc != 13) throw std::invalid_argument("expected phase, five seeds, three cuts, burn, kept, output");
        const int phase = std::stoi(argv[1]);
        if (phase < 0 || phase > 3) throw std::invalid_argument("invalid sampling phase");
        const Geometry g(16, true);
        std::array<Word, 5> seeds{};
        for (int i = 0; i < 5; ++i) seeds[i] = std::stoull(argv[2+i]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const std::array<int, 3> cut{std::stoi(argv[7]), std::stoi(argv[8]), std::stoi(argv[9])};
        const int burn = std::stoi(argv[10]), kept = std::stoi(argv[11]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid chain length");
        magnetic_three::Trial trial(g, seeds[4], phase, cut);
        std::ofstream out(argv[12], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

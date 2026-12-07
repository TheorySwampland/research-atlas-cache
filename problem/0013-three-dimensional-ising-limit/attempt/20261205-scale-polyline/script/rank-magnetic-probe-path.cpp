// Two successive finite signed rank laws on a common r-only proposal family.
#include "rank-magnetic-probe-orbit.inc"
#include "rank-magnetic-probe-core.inc"

namespace magnetic_path {

constexpr int columns = 21;
using Sample = std::array<double, columns>;
using Quartet = std::array<Draw, 4>;

double select_first(bool first, bool second, int sign) {
    return 0.5 + sign*(int(first) - int(second))/4.0;
}

double mean_mass(const magnetic_probe::Masses& mass) {
    double out = 0;
    for (const double w : mass) out += w/mass.size();
    return out;
}

int chosen_cut(std::vector<int> values) {
    std::sort(values.begin(), values.end());
    return std::max(1, values[values.size()/2]);
}

struct PathReadout {
    double first = 0, second_minus = 0, second_plus = 0;
    double first_bit = 0, second_bit = 0, root_switch = 0, root_d = 0;
};

PathReadout tournament(const std::array<double, 4>& x, const std::array<int, 4>& first,
                       const std::array<int, 4>& root, int cut_child, int cut_root, int sign) {
    PathReadout out;
    // Three equally weighted partitions of the same iid quartet into two pairs.
    constexpr std::array<std::array<int, 4>, 3> pairings{{{0, 1, 2, 3}, {0, 2, 1, 3}, {0, 3, 1, 2}}};
    for (const auto& pair : pairings) {
        const double p = select_first(first[pair[0]] >= cut_child, first[pair[1]] >= cut_child, sign);
        const double q = select_first(first[pair[2]] >= cut_child, first[pair[3]] >= cut_child, sign);
        const std::array<double, 2> left{p, 1-p}, right{q, 1-q};
        for (int j = 0; j < 2; ++j) {
            for (int k = 0; k < 2; ++k) {
                const int a = pair[j], b = pair[2+k];
                const double weight = left[j]*right[k]/3;
                const bool ia = root[a] >= cut_root, ib = root[b] >= cut_root;
                const double minus = select_first(ia, ib, -1);
                const double plus = select_first(ia, ib, 1);
                out.first += weight*(x[a]+x[b])/2;
                out.second_minus += weight*(minus*x[a] + (1-minus)*x[b]);
                out.second_plus += weight*(plus*x[a] + (1-plus)*x[b]);
                out.first_bit += weight*(int(first[a] >= cut_child)+int(first[b] >= cut_child))/2;
                out.second_bit += weight*(int(ia)+int(ib))/2;
                out.root_switch += weight*(ia != ib);
                out.root_d += weight*(root[a]+root[b])/2;
            }
        }
    }
    return out;
}

class Trial {
public:
    Trial(const Geometry& g, Word calibration_seed, Word production_seed, bool native_core)
        : g(g), orbit(g), calibration(calibration_seed), production(production_seed), native_core(native_core) {}

    Sample measure(const std::array<Chain, 4>& chains) {
        std::vector<Spin> amplitude(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto color = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(color[c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g, amplitude);
        if (native_core) {
            core_experiment::CoreTree tree(g, amplitude, edges);
            std::array<int, core_experiment::parent_count+1> caps{};
            auto proposal = [&](std::mt19937_64& rng) {
                return tree.propose(core_experiment::parent_count, caps, rng);
            };
            auto out = compare(amplitude, corners, edges, proposal, 4);
            core_experiment::Sample diagnostics{};
            tree.stats(diagnostics);
            out[20] = std::max(diagnostics[core_experiment::width_four_max_past],
                               diagnostics[core_experiment::interface_max_past]);
            return out;
        }
        RankTree tree(g, amplitude, edges);
        const int depth = std::countr_zero(unsigned(g.side));
        std::array<int, max_depth+1> threshold{}, ranks{};
        const auto caps = tree.freeze_median(calibration, threshold, ranks, depth-2);
        Work work;
        auto proposal = [&](std::mt19937_64& rng) {
            return tree.propose_root(caps, rng, work);
        };
        auto out = compare(amplitude, corners, edges, proposal, depth);
        out[20] = tree.max_horizon;
        return out;
    }

private:
    const Geometry& g;
    magnetic_probe::WindowOrbit orbit;
    std::mt19937_64 calibration, production;
    bool native_core;
    int checked = 0;

    template<class Proposal> Sample compare(const std::vector<Spin>& amplitude, const std::vector<int>& corners,
                                            const std::vector<ColoredEdge>& edges, Proposal&& proposal, int depth) {
        const int probes = g.side == 8 ? 5 : 3;
        std::vector<int> first_probe;
        for (int i = 0; i < probes; ++i) first_probe.push_back(proposal(calibration).duplicates[depth-1]);
        const int first_cut = chosen_cut(first_probe);
        std::array<std::vector<int>, 2> next_probe;
        for (int i = 0; i < probes; ++i) {
            const auto a = proposal(calibration), b = proposal(calibration);
            const bool ia = a.duplicates[depth-1] >= first_cut, ib = b.duplicates[depth-1] >= first_cut;
            const double u = uniform(calibration);
            for (int sign = -1; sign <= 1; sign += 2) {
                const auto& chosen = u < select_first(ia, ib, sign) ? a : b;
                next_probe[(sign+1)/2].push_back(chosen.duplicates[depth]);
            }
        }
        const std::array<int, 2> next_cut{chosen_cut(next_probe[0]), chosen_cut(next_probe[1])};

        std::array<double, 4> x{};
        std::array<int, 4> first{}, root{};
        Sample out{};
        for (int i = 0; i < 4; ++i) {
            const auto draw = proposal(production);
            const auto mass = orbit.read(amplitude, edges, draw.edges, corners);
            x[i] = mean_mass(mass);
            first[i] = draw.duplicates[depth-1];
            root[i] = draw.duplicates[depth];
            out[0] += x[i]/4;
            out[7] += x[i]*x[i]/4;
            out[8] += (x[i] > 0)/4.0;
            out[9] += mass[0]/4;
            out[10] += mass[0]*mass[0]/4;
            if (checked < 4) {
                std::vector<std::uint8_t> open(edges.size());
                for (const int id : draw.edges) {
                    if (open[id]) throw std::logic_error("proposal emitted one physical edge twice");
                    open[id] = 1;
                }
                if (std::abs(mass[0]-contact(g, amplitude, edges, open)) > 1e-12) {
                    throw std::logic_error("orbit mass differs from direct exact source sum");
                }
                ++checked;
            }
        }
        for (int s = 0; s < 2; ++s) {
            const auto r = tournament(x, first, root, first_cut, next_cut[s], 2*s-1);
            out[1+s] = r.first;
            out[3+2*s] = r.second_minus;
            out[4+2*s] = r.second_plus;
            out[14+s] = r.first_bit;
            out[16+s] = r.second_bit;
            out[18+s] = r.root_switch;
            if (std::abs((r.second_minus+r.second_plus)/2-r.first) > 1e-12) {
                throw std::logic_error("opposite terminal signs fail to average to the realized first law");
            }
        }
        if (std::abs((out[1]+out[2])/2-out[0]) > 1e-12) {
            throw std::logic_error("opposite first signs fail to average to the unchanged input law");
        }
        out[11] = first_cut;
        out[12] = next_cut[0];
        out[13] = next_cut[1];
        return out;
    }
};

void tournament_self_test() {
    const std::array<double, 4> x{1, 3, 5, 9};
    const std::array<int, 4> first{0, 1, 0, 1}, root{1, 0, 0, 1};
    const auto minus = tournament(x, first, root, 1, 1, -1);
    const auto plus = tournament(x, first, root, 1, 1, 1);
    if (std::abs(minus.first - 4) > 1e-12 || std::abs(plus.first - 5) > 1e-12 ||
        std::abs((plus.second_minus+plus.second_plus)/2 - plus.first) > 1e-12 ||
        std::abs((minus.second_minus+minus.second_plus)/2 - minus.first) > 1e-12) {
        throw std::logic_error("tournament four-proposal exact arithmetic check failed");
    }
}

} // namespace magnetic_path

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            sparse_self_test();
            core_experiment::full_core_self_test();
            magnetic_path::tournament_self_test();
            return 0;
        }
        if (argc != 12) throw std::invalid_argument("expected L, mode, six seeds, burn, kept, output");
        const int side = std::stoi(argv[1]);
        const std::string_view mode(argv[2]);
        if ((side != 8 && side != 16) || (mode != "capped" && (mode != "full4" || side != 16))) {
            throw std::invalid_argument("unsupported size or inner law");
        }
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[3+i]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[9]), kept = std::stoi(argv[10]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid chain length");
        magnetic_path::Trial trial(g, seeds[4], seeds[5], mode == "full4");
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

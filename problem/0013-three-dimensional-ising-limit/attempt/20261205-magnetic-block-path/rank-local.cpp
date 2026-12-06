// Quotient the root overlap by all available cross-group unit plaquettes.
#define RANK_CAP_LIBRARY
#include "rank-cap.cpp"
#undef RANK_CAP_LIBRARY

namespace {

constexpr int local_probes = 5;
using LocalSample = std::array<double, 29>;

template<unsigned words> class FixedQuotient {
public:
    void reset() {
        stamp.fill(0);
        epoch = 1;
    }
    void begin_draw() { ++epoch; }

    bool insert(Row<words> row) {
        unsigned start = 0;
        for (;;) {
            while (start < words && row[start] == 0) ++start;
            if (start == words) return false;
            const unsigned lead = 64*start + std::countr_zero(row[start]);
            if (stamp[lead] != 1 && stamp[lead] != epoch) {
                stamp[lead] = epoch;
                pivots[lead] = row;
                return true;
            }
            for (unsigned i = start; i < words; ++i) row[i] ^= pivots[lead][i];
        }
    }

private:
    unsigned epoch = 1;
    std::array<unsigned, 64*words> stamp{};
    std::array<Row<words>, 64*words> pivots;
};

template<unsigned words> class LocalRank {
public:
    explicit LocalRank(const Geometry& g) : g(g), width(g.side/2) {}

    void install(const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges) {
        quotient.reset();
        eligible = 0;
        local_rank = 0;
        rows.resize(edges.size());
        for (unsigned i = 0; i < edges.size(); ++i) {
            const auto& e = edges[i];
            rows[i] = lifted(e.a, e.b, e.color, amplitude);
        }
        for (int a = 0; a < g.volume; ++a) {
            for (int x = 0; x < 3; ++x) {
                for (int y = x+1; y < 3; ++y) {
                    const int b = neighbor(a, x), c = neighbor(a, y), d = neighbor(b, y);
                    const int first = tile(g, a, width);
                    if (tile(g, b, width) == first && tile(g, c, width) == first && tile(g, d, width) == first) continue;
                    for (int color = 0; color < 4; ++color) {
                        if (!(amplitude[a][color] && amplitude[b][color] && amplitude[c][color] && amplitude[d][color])) continue;
                        ++eligible;
                        auto tuple = lifted(a, b, color, amplitude);
                        for (const auto& [v, w] : {Edge{b, d}, Edge{d, c}, Edge{c, a}}) {
                            const auto row = lifted(v, w, color, amplitude);
                            for (unsigned i = 0; i < words; ++i) tuple[i] ^= row[i];
                        }
                        for (unsigned i = 0; i < words/2; ++i) {
                            if (tuple[i] != tuple[i+words/2]) throw std::runtime_error("plaquette has nonzero shared-site sum");
                        }
                        local_rank += quotient.insert(tuple);
                    }
                }
            }
        }
    }

    int remainder(const Draw& p, int depth) {
        quotient.begin_draw();
        int rank_after_quotient = 0;
        for (int edge : p.edges) rank_after_quotient += quotient.insert(rows[edge]);
        const int value = rank_after_quotient-p.rank;
        if (value < 0 || value > p.duplicates[depth]) {
            throw std::runtime_error("remaining overlap outside [0,D]");
        }
        return value;
    }

    int eligible = 0, local_rank = 0;

private:
    const Geometry& g;
    int width;
    FixedQuotient<words> quotient;
    std::vector<Row<words>> rows;

    int neighbor(int site, int axis) const {
        auto xyz = g.coordinate(site);
        xyz[axis] = (xyz[axis]+1)%g.side;
        return (xyz[0]*g.side+xyz[1])*g.side+xyz[2];
    }

    Row<words> lifted(int a, int b, int color, const std::vector<Spin>& amplitude) const {
        // Internal child site coordinates are naturally separated by their
        // distinct vertices. The root crossing group has its own copy.
        const int offset = tile(g, a, width) != tile(g, b, width) ? g.volume : 0;
        Row<words> row{};
        add_endpoint<words>(row, offset+a, color, amplitude[a][0] == 1);
        add_endpoint<words>(row, offset+b, color, amplitude[b][0] == 1);
        return row;
    }
};

void small_local_test() {
    const Geometry g(4, true);
    const std::vector<Spin> amplitude(g.volume, Spin{2, 0, 0, 0});
    LocalRank<8> rank(g);
    const auto index = [](int x, int y, int z) { return 16*x+4*y+z; };
    const auto check = [&](const std::vector<int>& path, int expected, bool cut) {
        std::vector<ColoredEdge> edges;
        Draw p;
        for (unsigned i = 0; i < path.size()-unsigned(cut); ++i) {
            edges.push_back({path[i], path[(i+1)%path.size()], 0, 0, 0, false});
            p.edges.push_back(i);
        }
        rank.install(amplitude, edges);
        p.rank = path.size()-1;
        p.duplicates[2] = !cut;
        if (rank.local_rank <= 0 || rank.remainder(p, 2) != expected) std::abort();
    };
    const std::vector<int> square{index(1,0,0), index(2,0,0), index(2,1,0), index(1,1,0)};
    const std::vector<int> winding{index(0,0,0), index(1,0,0), index(2,0,0), index(3,0,0)};
    check(square, 0, true);
    check(square, 0, false);
    check(winding, 1, false);
}

class LocalTrial {
public:
    LocalTrial(const Geometry& g, const std::array<Word, 3>& seeds)
        : g(g), depth(g.side == 4 ? 2 : 3), train(seeds[0]), production(seeds[1]), native(seeds[2]) {
        if (depth == 2) rank4 = std::make_unique<LocalRank<8>>(g);
        else rank8 = std::make_unique<LocalRank<64>>(g);
    }

    LocalSample measure(const std::array<Chain, 4>& chains) {
        std::vector<ColoredEdge> edges;
        std::vector<Spin> sign(g.volume), amplitude(g.volume);
        for (int i = 0; i < g.volume; ++i) {
            sign[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(sign[i][c]);
        }
        for (auto [a,b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int mult = amplitude[a][c]*amplitude[b][c];
                if (mult > 0) edges.push_back({a, b, c, std::tanh(beta*mult), -std::expm1(-2*beta*mult),
                                               sign[a][c]*sign[b][c] > 0});
            }
        }
        RankTree tree(g, amplitude, edges);
        LocalSample result{};
        if (depth == 2) sample(tree, *rank4, edges, amplitude, result);
        else sample(tree, *rank8, edges, amplitude, result);
        return result;
    }

private:
    const Geometry& g;
    int depth;
    std::mt19937_64 train, production, native;
    std::unique_ptr<LocalRank<8>> rank4;
    std::unique_ptr<LocalRank<64>> rank8;

    template<unsigned words> void sample(RankTree& tree, LocalRank<words>& rank, const std::vector<ColoredEdge>& edges,
                                         const std::vector<Spin>& amplitude, LocalSample& result) {
        rank.install(amplitude, edges);
        result[5] = rank.local_rank;
        result[6] = rank.eligible;
        const auto down = tree.fixed(1);
        Work training_work;
        std::array<int, local_probes> calibration{};
        for (int k = 0; k < local_probes; ++k) {
            const auto p = tree.propose_root(down, train, training_work);
            calibration[k] = rank.remainder(p, depth);
            result[23+k] = calibration[k];
            result[28] += p.duplicates[depth];
        }
        std::sort(calibration.begin(), calibration.end());
        const int threshold = std::max(1, calibration[local_probes/2]);
        result[7] = threshold;

        const auto witness = [&](const Draw& draw) {
            std::vector<std::uint8_t> open(edges.size());
            for (const int edge : draw.edges) {
                if (open[edge]) throw std::runtime_error("root contains a duplicate original edge");
                open[edge] = 1;
            }
            return contact(g, amplitude, edges, open);
        };
        std::vector<std::uint8_t> original(edges.size());
        for (unsigned k = 0; k < edges.size(); ++k) original[k] = edges[k].compatible && uniform(native) < edges[k].hi;
        result[0] = contact(g, amplitude, edges, original);
        Work production_work;
        int accepted = 0;
        for (int attempt = 1; attempt <= 1024 && (attempt <= 2 || accepted < 3); ++attempt) {
            const auto p = tree.propose_root(down, production, production_work);
            const int full = p.duplicates[depth], rem = rank.remainder(p, depth);
            const bool half = (production() & 1) == 0;
            const std::array<bool, 3> take{{full > 0 || half, rem > 0 || half, rem >= threshold || half}};
            double value = -1;
            if (attempt <= 2) {
                result[6+2*attempt] = full;
                result[7+2*attempt] = rem;
            }
            if (attempt == 1) {
                value = witness(p);
                result[1] = value;
            }
            for (int j = 0; j < 3; ++j) {
                if (!take[j] || result[12+j] != 0) continue;
                if (value < 0) value = witness(p);
                result[2+j] = value;
                result[12+j] = attempt;
                result[15+2*j] = full;
                result[16+2*j] = rem;
                ++accepted;
            }
        }
        if (accepted != 3) throw std::runtime_error("root rejection did not finish");
        result[21] = tree.max_horizon;
        result[22] = tree.exact_interface_draws;
    }
};

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            small_local_test();
            return 0;
        }
        if (argc != 12) throw std::invalid_argument("expected side four spin seeds three sampler seeds burn kept output");
        const int side = std::stoi(argv[1]);
        if (side != 4 && side != 8) throw std::invalid_argument("invalid periodic box");
        const Geometry g(side, true);
        std::array<Chain, 4> chains{Chain(g, std::stoull(argv[2])), Chain(g, std::stoull(argv[3])),
                                   Chain(g, std::stoull(argv[4])), Chain(g, std::stoull(argv[5]))};
        std::array<Word, 3> seeds{};
        for (int i = 0; i < 3; ++i) seeds[i] = std::stoull(argv[6+i]);
        LocalTrial trial(g, seeds);
        const int burn = std::stoi(argv[9]), kept = std::stoi(argv[10]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid replica length");
        std::ofstream output(argv[11], std::ios::binary);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write local quotient rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

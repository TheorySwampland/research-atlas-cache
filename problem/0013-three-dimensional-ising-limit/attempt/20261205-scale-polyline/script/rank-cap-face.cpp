// Compare root compensation rules on the same fully carried child model.
#define RANK_CAP_LIBRARY
#include "rank-cap.cpp"
#undef RANK_CAP_LIBRARY

namespace {

struct Face {
    int child;
    int axis;
    int color;
};

// The high local face is one lattice step closer to each marked window
// center than the low face. Colors name free corner coordinates.
constexpr std::array<Face, 4> faces{{{0, 0, 0}, {3, 1, 1}, {5, 2, 2}, {6, 0, 0}}};
constexpr int training_draws = 4;
using FaceSample = std::array<double, 35>;

template<unsigned words> class LabelledRank {
public:
    void clear() {
        ++epoch;
        active = 0;
        dimension = 0;
    }

    void insert(Row<words> row, unsigned label) {
        for (unsigned lead = leading<words>(row); lead < words*64; lead = leading<words>(row)) {
            if (stamp[lead] != epoch) {
                stamp[lead] = epoch;
                rows[lead] = row;
                labels[lead] = label;
                ++dimension;
                return;
            }
            for (unsigned i = lead/64; i < words; ++i) row[i] ^= rows[lead][i];
            label ^= labels[lead];
        }
        // A reduced-to-zero original row is a kernel generator. Each
        // candidate restores one bit iff any generator has that bit set.
        active |= label;
    }

    unsigned bits() const { return active; }
    int rank() const { return dimension; }

private:
    unsigned epoch = 0, active = 0;
    int dimension = 0;
    std::array<unsigned, 64*words> stamp{}, labels{};
    std::array<Row<words>, 64*words> rows;
};

template<unsigned words> class FaceRank {
public:
    FaceRank(const Geometry& g, const std::vector<Spin>& amplitude, const std::vector<ColoredEdge>& edges)
        : data(edges.size()), rank(std::make_unique<LabelledRank<words>>()) {
        const int width = g.side/2;
        for (std::size_t k = 0; k < edges.size(); ++k) {
            const auto& edge = edges[k];
            auto& row = data[k];
            add_endpoint<words>(row.constraint, edge.a, edge.color, amplitude[edge.a][0] == 1);
            add_endpoint<words>(row.constraint, edge.b, edge.color, amplitude[edge.b][0] == 1);
            const int child = tile(g, edge.a, width);
            if (child != tile(g, edge.b, width)) continue;
            for (std::size_t j = 0; j < faces.size(); ++j) {
                const auto [selected, axis, color] = faces[j];
                if (child != selected) continue;
                bool label = false;
                for (const int site : {edge.a, edge.b}) {
                    const int coordinate = g.coordinate(site)[axis];
                    const int bit = 4*site+color;
                    if (coordinate%width == width-1 && ((row.constraint[bit/64] >> (bit%64)) & 1)) {
                        label = !label;
                    }
                }
                row.label |= unsigned(label) << j;
            }
        }
    }

    unsigned image_bits(const Draw& proposal, int depth) {
        rank->clear();
        for (int edge : proposal.edges) rank->insert(data[edge].constraint, data[edge].label);
        if (rank->rank() != proposal.rank || (rank->bits() && proposal.duplicates[depth] == 0)) {
            throw std::runtime_error("augmented elimination disagreed with unlabelled glue rank");
        }
        return rank->bits();
    }

private:
    struct LabelledRow {
        Row<words> constraint{};
        unsigned label = 0;
    };
    std::vector<LabelledRow> data;
    std::unique_ptr<LabelledRank<words>> rank;
};

void test_face_rank() {
    // Cross-check bundled elimination against four single-column extended
    // matrices. Labels are linear within each of the three mock groups.
    std::mt19937_64 rng(0x8ef71ad);
    for (int test = 0; test < 1024; ++test) {
        std::array<unsigned, 4> functionals{};
        std::array<Rank<1>, 4> singly;
        std::array<int, 4> augmented{};
        for (auto& f : functionals) f = rng() & 0xff;
        LabelledRank<1> bundled;
        bundled.clear();
        for (int i = 0, n = rng()%25; i < n; ++i) {
            const Word row = rng() & 0xff;
            const unsigned group = rng()%3;
            unsigned labels = 0;
            for (unsigned j = 0; j < 4; ++j) {
                const Word bit = group == j%3 && (std::popcount(row & functionals[j]) % 2);
                augmented[j] += singly[j].insert({row | (bit << 8)});
                labels |= bit << j;
            }
            bundled.insert({row}, labels);
        }
        for (unsigned j = 0; j < 4; ++j) {
            if (augmented[j] - bundled.rank() != static_cast<int>((bundled.bits() >> j) & 1)) {
                throw std::runtime_error("individual augmented rank test failed");
            }
        }
    }
}

class FaceTrial {
public:
    FaceTrial(const Geometry& g, const std::array<Word, 5>& seeds)
        : g(g), depth(g.side == 4 ? 2 : 3), calibrate(seeds[0]), tie(seeds[1]),
          production(seeds[2]), zero(seeds[3]), native(seeds[4]) {}

    FaceSample measure(const std::array<Chain, 4>& chains) {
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
        FaceSample result{};
        if (depth == 2) sample<4>(tree, edges, amplitude, result);
        else sample<32>(tree, edges, amplitude, result);
        return result;
    }

private:
    const Geometry& g;
    int depth;
    std::mt19937_64 calibrate, tie, production, zero, native;

    template<unsigned words> void sample(RankTree& tree, const std::vector<ColoredEdge>& edges,
                                          const std::vector<Spin>& amplitude, FaceSample& result) {
        FaceRank<words> rank(g, amplitude, edges);
        const auto down = tree.fixed(1);
        Work training_work;
        std::array<int, faces.size()> count{}, scores{};
        for (int k = 0; k < training_draws; ++k) {
            const auto p = tree.propose_root(down, calibrate, training_work);
            const auto bits = rank.image_bits(p, depth);
            for (unsigned j = 0; j < count.size(); ++j) count[j] += (bits >> j) & 1;
            result[30] += p.duplicates[depth] > 0;
        }
        for (unsigned j = 0; j < count.size(); ++j) {
            scores[j] = count[j]*(training_draws-count[j]);
            result[8+j] = count[j];
        }
        std::array<unsigned, faces.size()> choices{};
        unsigned n = 0;
        for (unsigned j = 0; j < count.size(); ++j) {
            if (scores[j] == *std::max_element(scores.begin(), scores.end())) choices[n++] = j;
        }
        const unsigned chosen = choices[std::uniform_int_distribution<unsigned>(0, n-1)(tie)];
        result[7] = chosen;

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
        result[23] = edges.size();
        result[24] = std::count(original.begin(), original.end(), 1);
        Work zero_work, production_work;
        const auto all_zero = tree.draw_root(tree.fixed(0), zero, zero_work);
        result[1] = witness(all_zero);
        result[25] = all_zero.edges.size();

        // Sharing the independent proposal queue and its unbiased rejection
        // coin gives every model its exact marginal and pairs differences.
        int accepted = 0;
        for (int attempt = 1; attempt <= 1024 && (attempt <= 2 || accepted < 3); ++attempt) {
            const auto p = tree.propose_root(down, production, production_work);
            const auto bits = rank.image_bits(p, depth);
            const auto fixed_bit = bits & 1;
            const auto feedback_bit = (bits >> chosen) & 1;
            const bool half = (production() & 1) == 0;
            const std::array<bool, 3> take{{p.duplicates[depth] > 0 || half, fixed_bit || half, feedback_bit || half}};
            double value = -1;
            if (attempt == 1) {
                value = witness(p);
                result[2] = value;
                result[26] = p.edges.size();
                result[6] = p.duplicates[depth];
                for (unsigned j = 0; j < faces.size(); ++j) result[12+j] = (bits >> j) & 1;
            }
            if (attempt == 2) {
                for (unsigned j = 0; j < faces.size(); ++j) result[31+j] = (bits >> j) & 1;
            }
            for (int j = 0; j < 3; ++j) {
                if (!take[j] || result[16+j] != 0) continue;
                if (value < 0) value = witness(p);
                result[3+j] = value;
                result[16+j] = attempt;
                result[27+j] = p.edges.size();
                if (j > 0) result[18+j] = j == 1 ? fixed_bit : feedback_bit;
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
            test_face_rank();
            return 0;
        }
        if (argc != 14) throw std::invalid_argument("expected side four spin seeds five sampler seeds burn kept output");
        const int side = std::stoi(argv[1]);
        if (side != 4 && side != 8) throw std::invalid_argument("invalid periodic box");
        const Geometry g(side, true);
        std::array<Chain, 4> chains{Chain(g, std::stoull(argv[2])), Chain(g, std::stoull(argv[3])),
                                   Chain(g, std::stoull(argv[4])), Chain(g, std::stoull(argv[5]))};
        std::array<Word, 5> seeds{};
        for (int i = 0; i < 5; ++i) seeds[i] = std::stoull(argv[6+i]);
        FaceTrial trial(g, seeds);
        const int burn = std::stoi(argv[11]), kept = std::stoi(argv[12]);
        if (burn < 0 || kept < 1) throw std::invalid_argument("invalid replica length");
        std::ofstream output(argv[13], std::ios::binary);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write rank face rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

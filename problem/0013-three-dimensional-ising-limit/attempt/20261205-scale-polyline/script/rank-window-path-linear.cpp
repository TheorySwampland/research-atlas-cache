// Two exact successive linear tilts using the same projected neutral reports.
#include "rank-window-path-linear-env.inc"

namespace linear_path {
using window_path::Environment;
using window_path::Trial;

constexpr int fields = 19;
using Row = std::array<double, fields>;

std::array<double,2> choice(const Trial& a, const Trial& b, int stage, int threshold) {
    const double signed_difference = int(a.rank[stage] >= threshold)-int(b.rank[stage] >= threshold);
    const double choose_a = 0.5+0.25*signed_difference;
    return {choose_a, 1-choose_a};
}

void score_pair(const Trial& a, const Trial& b, int stage, int threshold, double weight, Row& row) {
    const double ia = a.rank[stage] >= threshold, ib = b.rank[stage] >= threshold;
    const int at = 7+6*stage;
    row[at] += weight*(ia+ib)/2;
    row[at+1] += weight*(a.witness*ia+b.witness*ib)/2;
    row[at+2] += weight*(a.witness*ib+b.witness*ia)/2;
    row[at+3] += weight*(a.witness+b.witness)/2;
    row[at+4] += weight*(a.witness-b.witness)*(ia-ib)/4;
    row[at+5] += weight*(ia != ib);
}

class Runner {
public:
    Runner(const Geometry& g, const std::array<Word,7>& seed, bool window_marks)
        : g(g), threshold_rng(seed[4]), production_rng(seed[5]), select_rng(seed[6]), window_marks(window_marks) {}

    Row run(const std::array<Chain,4>& chains) {
        Environment env(g, chains, window_marks, false);
        std::array<int,2> threshold{};
        std::array<std::array<int,window_path::probes>,2> pilot{};
        for (int k = 0; k < window_path::probes; ++k) {
            const auto draw = env.proposal(threshold_rng);
            for (int j = 0; j < 2; ++j) pilot[j][k] = draw.rank[j];
        }
        for (int j = 0; j < 2; ++j) {
            std::sort(pilot[j].begin(), pilot[j].end());
            threshold[j] = std::max(1, pilot[j][window_path::probes/2]);
        }
        Row row{};
        std::array<Trial,4> leaf{};
        for (int i = 0; i < 4; ++i) {
            for (int tries = 1;; ++tries) {
                if (tries > 2048) throw std::runtime_error("linear path base rejection exceeded 2048 attempts");
                auto draw = env.proposal(production_rng);
                const bool first_native = row[6] == 0;
                ++row[6];
                if (first_native) row[0] = env.witness();
                const int deficit = int(draw.rank[0] >= threshold[0])+int(draw.rank[1] >= threshold[1]);
                if (uniform(production_rng) >= std::ldexp(1.0,-deficit)) continue;
                draw.witness = env.witness();
                leaf[i] = draw;
                break;
            }
        }
        const double half = 0.5;
        score_pair(leaf[0], leaf[1], 0, threshold[0], half, row);
        score_pair(leaf[2], leaf[3], 0, threshold[0], half, row);
        const auto left = choice(leaf[0], leaf[1], 0, threshold[0]);
        const auto right = choice(leaf[2], leaf[3], 0, threshold[0]);
        for (int a = 0; a < 2; ++a) {
            for (int b = 0; b < 2; ++b) {
                const double weight = left[a]*right[b];
                score_pair(leaf[a], leaf[2+b], 1, threshold[1], weight, row);
            }
        }
        row[1] = row[10];              // Initial mean over four proposals.
        row[2] = row[16];              // Integrate both lower-level selection coins.
        row[3] = row[2]+row[17];      // Integrate the root selection coin too.
        const auto& a = leaf[uniform(select_rng) < left[0] ? 0 : 1];
        const auto& b = leaf[uniform(select_rng) < right[0] ? 2 : 3];
        row[4] = (a.witness+b.witness)*half;
        const auto root = choice(a, b, 1, threshold[1]);
        row[5] = uniform(select_rng) < root[0] ? a.witness : b.witness;
        if (std::abs(row[2]-row[1]-row[11]) > 1e-12)
            throw std::logic_error("linear path has lost the inherited witness");
        return row;
    }

private:
    const Geometry& g;
    std::mt19937_64 threshold_rng, production_rng, select_rng;
    bool window_marks;
};
} // namespace linear_path

int main(int argc, char** argv) {
    try {
        if (argc != 13) throw std::invalid_argument("expected side mode burn kept output and seven seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        const std::string_view mode(argv[2]);
        if ((side != 8 && side != 16 && side != 32) || (mode != "window" && mode != "unmarked") || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid run parameters");
        std::array<Word,7> seed{};
        for (int i = 0; i < 7; ++i) seed[i] = std::stoull(argv[6+i]);
        const Geometry g(side,true);
        std::array<Chain,4> chains{Chain(g,seed[0]), Chain(g,seed[1]), Chain(g,seed[2]), Chain(g,seed[3])};
        linear_path::Runner runner(g,seed,mode == "window");
        std::ofstream output(argv[5], std::ios::binary);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const auto row = runner.run(chains);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

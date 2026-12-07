#include <iomanip>
#include <limits>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-lookback.hpp"

int main(int argc, char** argv) {
    try {
        if (argc != 8) throw std::invalid_argument("expected side seed auxiliary-seed burn kept stats replay");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]), auxiliary_seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
        if (side < 32 || side > 128 || (side & (side - 1)) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream stats(argv[6]), replay(argv[7]);
        stats.exceptions(std::ios::failbit | std::ios::badbit);
        replay.exceptions(std::ios::failbit | std::ios::badbit);
        stats << std::setprecision(std::numeric_limits<double>::max_digits10);
        Chain chain(side, seed, true, true);
        LookbackProbe probe(side, auxiliary_seed, stats, replay);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) chain.observe_lookback(probe);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

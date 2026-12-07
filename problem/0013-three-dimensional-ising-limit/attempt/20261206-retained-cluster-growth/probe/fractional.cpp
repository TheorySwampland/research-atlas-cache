#include <iomanip>
#include <limits>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-fractional.hpp"

int main(int argc, char** argv) {
    try {
        if (argc != 7) throw std::invalid_argument("expected side seed burn kept stats replay");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        if (side < 32 || side > 256 || (side & (side - 1)) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream stats(argv[5]), replay(argv[6]);
        stats.exceptions(std::ios::failbit | std::ios::badbit);
        replay.exceptions(std::ios::failbit | std::ios::badbit);
        stats << std::setprecision(std::numeric_limits<double>::max_digits10);
        Chain chain(side, seed, true, true);
        FractionalProbe probe(side, stats, replay);
        for (int i = 1; i <= burn; ++i) {
            chain.sweep();
            if (side == 256 && (i % 96 == 0 || i == burn))
                std::cerr << "L=256 seed " + std::to_string(seed) + " burn " + std::to_string(i) + "\n";
        }
        for (int i = 1; i <= kept; ++i) {
            chain.observe_layers(probe);
            if (side == 256 && (i % 8 == 0 || i == kept))
                std::cerr << "L=256 seed " + std::to_string(seed) + " sample " + std::to_string(i) + "\n";
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

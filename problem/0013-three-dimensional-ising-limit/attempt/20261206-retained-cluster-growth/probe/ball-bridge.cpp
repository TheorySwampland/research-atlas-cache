#include <iomanip>
#include <limits>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-ball-bridge.hpp"

int main(int argc, char** argv) {
    try {
        if (argc != 6) throw std::invalid_argument("expected side seed burn kept output");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        if (side < 32 || side > 256 || (side & (side - 1)) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream out(argv[5]);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        out << std::setprecision(std::numeric_limits<double>::max_digits10);
        Chain chain(side, seed, true, true);
        BridgeProbe probe(side, out);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) chain.observe_ball_bridge(probe);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

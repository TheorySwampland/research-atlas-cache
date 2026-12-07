#include <bit>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-rank-path.hpp"

int main(int argc, char** argv) {
    try {
        if (argc != 7) throw std::invalid_argument("expected side seed burn kept layer-csv root-graph-csv");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        const auto seed = std::stoull(argv[2]);
        if (side < 32 || side > 256 || (side & (side - 1)) || burn < 0 || kept < 1)
            throw std::invalid_argument("invalid replay parameters");
        std::ofstream layer(argv[5]), graph(argv[6]);
        layer.exceptions(std::ios::failbit | std::ios::badbit);
        graph.exceptions(std::ios::failbit | std::ios::badbit);
        Chain chain(side, seed, true, true);
        RankObserver observer(side, layer, graph);
        for (int i = 0; i < burn; ++i) {
            chain.sweep();
            if (side >= 128 && (i + 1) % 128 == 0)
                std::cerr << "L=" << side << " seed " << seed << " burn " << i + 1 << '/' << burn << '\n';
        }
        for (int i = 0; i < kept; ++i) chain.observe_ranks(observer);
        layer.close();
        graph.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

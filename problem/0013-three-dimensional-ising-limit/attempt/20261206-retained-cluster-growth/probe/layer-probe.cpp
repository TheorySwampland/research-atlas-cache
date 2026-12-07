#include <bit>
#include <iomanip>
#include <limits>
#include <numeric>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-fk-parent-prune.hpp"

int main(int argc, char** argv) {
    try {
        const bool audit_omissions = argc == 8 && std::string(argv[7]) == "--omissions";
        if (argc != 7 && !audit_omissions)
            throw std::invalid_argument("expected side seed burn kept output shadow-seed [--omissions]");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]);
        const int kept = std::stoi(argv[4]);
        const auto shadow_seed = std::stoull(argv[6]);
        if (side < 16 || side > 256 || (side & (side - 1)) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream out(argv[5]);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        out << std::setprecision(std::numeric_limits<double>::max_digits10);
        Chain chain(side, seed, true, true);
        LayerObserver observer(side, shadow_seed, out, audit_omissions);
        observer.write_header();
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) chain.observe_layers(observer);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

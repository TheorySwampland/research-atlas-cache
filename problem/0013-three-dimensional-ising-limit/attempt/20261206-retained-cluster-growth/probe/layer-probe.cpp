#include <bit>
#include <iomanip>
#include <limits>
#include <numeric>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-fk-parent-prune.hpp"

int main(int argc, char** argv) {
    try {
        const bool audit_omissions = argc == 8 && std::string(argv[7]) == "--omissions";
        const bool audit_paths = argc == 8 && std::string(argv[7]) == "--heavy-paths";
        const bool audit_heavy_only = argc == 8 && std::string(argv[7]) == "--heavy-only";
        const bool root_validation = argc == 8 && std::string(argv[7]) == "--validate-256";
        if (argc != 7 && !audit_omissions && !audit_paths && !audit_heavy_only && !root_validation)
            throw std::invalid_argument("expected side seed burn kept output shadow-seed [--omissions|--heavy-paths|--heavy-only|--validate-256]");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]);
        const int kept = std::stoi(argv[4]);
        const auto shadow_seed = std::stoull(argv[6]);
        if (side < 16 || side > 256 || (side & (side - 1)) || burn < 0 || kept <= 0
            || (root_validation && side != 256))
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream out(argv[5]);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        out << std::setprecision(std::numeric_limits<double>::max_digits10);
        Chain chain(side, seed, true, true);
        LayerObserver observer(side, shadow_seed, out, audit_omissions, audit_paths, audit_heavy_only, root_validation);
        observer.write_header();
        auto progress = [seed](const char* stage, int done, int total) {
            std::cerr << ("L=256 seed " + std::to_string(seed) + " " + stage + " "
                          + std::to_string(done) + "/" + std::to_string(total) + "\n");
        };
        for (int i = 1; i <= burn; ++i) {
            chain.sweep();
            if (root_validation && (i % 96 == 0 || i == burn)) progress("burn", i, burn);
        }
        for (int i = 1; i <= kept; ++i) {
            chain.observe_layers(observer);
            if (root_validation && (i % 16 == 0 || i == kept)) progress("sample", i, kept);
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

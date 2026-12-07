#include <map>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-two-port.hpp"

int main(int argc, char** argv) {
    try {
        if (argc != 9)
            throw std::invalid_argument("expected side chain seed shadow-seed burn kept records audit");
        const int side = std::stoi(argv[1]), replica = std::stoi(argv[2]);
        const auto seed = std::stoull(argv[3]), shadow_seed = std::stoull(argv[4]);
        const int burn = std::stoi(argv[5]), kept = std::stoi(argv[6]);
        if ((side != 64 && side != 128) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream records(argv[7]), audit(argv[8]);
        records.exceptions(std::ios::failbit | std::ios::badbit);
        audit.exceptions(std::ios::failbit | std::ios::badbit);
        Chain chain(side, seed, true, true);
        TwoPortProbe observer(side, replica, shadow_seed, records, audit);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) chain.observe_two_port(observer);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

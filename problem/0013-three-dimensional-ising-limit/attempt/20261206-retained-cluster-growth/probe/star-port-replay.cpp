#include <map>
#include <sstream>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-star-port.hpp"

int main(int argc, char** argv) {
    try {
#ifdef FK_STAR_PORT_MIXED
        if (argc < 9 || argc > 10)
            throw std::invalid_argument("expected side chain seed burn kept records audit shadow-seed [base-records]");
#else
        if (argc != 8)
            throw std::invalid_argument("expected side chain seed burn kept records audit");
#endif
        const int side = std::stoi(argv[1]), replica = std::stoi(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
        if (side < 32 || side > 256 || (side & (side - 1)) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        std::ofstream records(argv[6]), audit(argv[7]);
        records.exceptions(std::ios::failbit | std::ios::badbit);
        audit.exceptions(std::ios::failbit | std::ios::badbit);
        Chain chain(side, seed, true, true);
        StarPortProbe observer(side, replica, records, audit);
#ifdef FK_STAR_PORT_MIXED
        observer.set_shadow_seed(std::stoull(argv[8]));
        std::ofstream base;
        if (argc == 10) {
            base.exceptions(std::ios::failbit | std::ios::badbit);
            base.open(argv[9]);
            observer.set_base_output(base);
        }
#endif
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) chain.observe_star_port(observer);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

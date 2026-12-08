#define FK_PARENT_PRUNE_LIBRARY
#include "seed-bridge-native.hpp"

#include <filesystem>

int main(int argc, char **argv) {
    try {
        if (argc != 6)
            throw std::invalid_argument("expected L seed burn frames spin-path");
        const int side = std::stoi(argv[1]);
        const std::uint64_t seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]);
        const int frames = std::stoi(argv[4]);
        if (side < 64 || side > 256 || (side & (side - 1)) != 0 || burn < 0 || frames < 1)
            throw std::invalid_argument("unsupported native replay parameters");
        Chain chain(side, seed, true, true);
        for (int sample = 0; sample < burn; ++sample)
            chain.sweep();

        int root_open = 0;
        chain.bridge_open = [&](int, int, bool outer) { root_open += outer; };
        chain.bridge_finish = [&](Forest &forest) {
            std::cout << root_open;
            forest.write(std::cout);
            std::cout << '\n';
        };

        const std::filesystem::path destination = argv[5];
        auto pending = destination;
        pending += ".pending";
        std::ofstream spins(pending, std::ios::binary);
        spins.exceptions(std::ios::failbit | std::ios::badbit);
        for (int sample = 0; sample < frames; ++sample) {
            root_open = 0;
            chain.sweep();
            const auto &state = chain.overlap_spins();
            spins.write(reinterpret_cast<const char *>(state.data()), state.size());
        }
        spins.close();
        std::filesystem::rename(pending, destination);
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

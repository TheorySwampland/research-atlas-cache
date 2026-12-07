#include "seed-bridge-observer.hpp"

int main(int argc, char **argv) {
    if (argc != 5)
        return 1;
    const int L = std::stoi(argv[1]), burn = std::stoi(argv[3]), frames = std::stoi(argv[4]);
    Chain chain(L, std::stoull(argv[2]), true, true);
    for (int i = 0; i < burn; ++i)
        chain.sweep();
    BridgeRecord record(L);
    int frame = 0;
    chain.bridge_freeze = [&](Forest &f) { record.freeze(f); };
    chain.bridge_open = [&](int a, int b, bool outer) { record.add(a, b, outer); };
    chain.bridge_finish = [&](Forest &f) { record.finish(f, frame); };
    for (; frame < frames; ++frame)
        chain.sweep();
}

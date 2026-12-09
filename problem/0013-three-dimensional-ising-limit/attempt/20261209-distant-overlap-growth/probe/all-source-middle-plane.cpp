// The Python driver adds a read-only root accessor to a temporary copy of
// bulk-overlap.cpp. Sample::take itself is unchanged.
#include "middle-native.hpp"
#include <sstream>

namespace middle_plane {

void export_labels(int L, int frames, double beta, const char *spin_path,
                   const char *old_label_path, const char *output_path) {
    const int saved = width_max(L), p = 3 * (L / 4) / 2, low = (L - p) / 2;
    const std::size_t label_bytes = 2 * std::size_t(saved) * saved * saved * sizeof(std::uint32_t);
    std::ifstream spins(spin_path, std::ios::binary), old(old_label_path, std::ios::binary);
    std::ofstream out(output_path, std::ios::binary);
    for (auto *stream : {&spins, &old})
        stream->exceptions(std::ios::failbit | std::ios::badbit);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    Sample state(L, beta);
    std::vector<char> archived(label_bytes);
    std::vector<std::uint32_t> plane(p * p);
    for (int f = 0; f < frames; ++f) {
        std::uint64_t seed;
        if (!(std::cin >> seed))
            throw std::logic_error("missing archived full-host FK seed");
        // Use exactly the original draw_center + draw_complement order.
        // Compare BOTH saved arrays, including their exact representative IDs.
        std::ostringstream regenerated(std::ios::out | std::ios::binary);
        state.take(spins, regenerated, seed);
        const auto bytes = regenerated.str();
        old.read(archived.data(), archived.size());
        if (bytes.size() != archived.size() ||
            !std::equal(bytes.begin(), bytes.end(), archived.begin()))
            throw std::logic_error("regenerated cropped/full labels differ byte-for-byte");
        for (int d = 0; d < 3; ++d) {
            for (int u = 0; u < p; ++u)
                for (int v = 0; v < p; ++v) {
                    int xyz[3]{};
                    xyz[d] = L / 2 - 1;
                    xyz[(d + 1) % 3] = low + u;
                    xyz[(d + 2) % 3] = low + v;
                    plane[u * p + v] = state.root_at(xyz[0], xyz[1], xyz[2]);
                }
            out.write(reinterpret_cast<const char *>(plane.data()),
                      plane.size() * sizeof(plane.front()));
        }
    }
}

} // namespace middle_plane

int main(int argc, char **argv) {
    try {
        if (argc != 7)
            throw std::invalid_argument(
                "expected L frames beta spin-file old-label-file output-plane-file");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 16 || L > 256 || L % 16 || frames < 1)
            throw std::invalid_argument("invalid full-host middle plane geometry");
        middle_plane::export_labels(L, frames, std::stod(argv[3]), argv[4], argv[5], argv[6]);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

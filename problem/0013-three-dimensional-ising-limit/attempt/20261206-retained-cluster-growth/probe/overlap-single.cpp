#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
struct Cluster {
    std::uint32_t label, mass;
    double h, moment;
};

struct Window {
    std::uint64_t square = 0, within = 0;
    std::uint32_t clusters = 0, mass = 0, largest = 0, top4_mass = 0;
    std::array<double, 3> h{}, moment{};

    void write(std::ostream &out, int sample, int w, const char *scope) const {
        out << sample << ',' << w << ',' << scope << ',' << clusters << ',' << mass << ','
            << largest << ',' << top4_mass << ',' << square << ',' << within;
        for (double value : h)
            out << ',' << value / mass;
        for (double value : moment)
            out << ',' << value / mass;
        out << '\n';
    }
};

Window observe(const std::vector<std::uint32_t> &labels, int side, int w, std::vector<std::uint32_t> &keys,
               const std::vector<double> &discounts, const std::vector<double> &powers) {
    const int low = (side - w) / 2, high = low + w, mid = side / 2;
    keys.clear();
    for (int x = low; x < high; ++x)
        for (int y = low; y < high; ++y)
            for (int z = low; z < high; ++z) {
                const int child = 4 * (x >= mid) + 2 * (y >= mid) + (z >= mid);
                keys.push_back((labels[(x * side + y) * side + z] << 3) | child);
            }
    std::sort(keys.begin(), keys.end());

    Window counts;
    std::array<Cluster, 4> ranked{};
    std::array<int, 8> child_totals{};
    for (auto first = keys.cbegin(); first != keys.cend();) {
        const std::uint32_t label = *first >> 3;
        std::uint32_t mass = 0;
        std::uint64_t within = 0;
        do {
            const auto key = *first;
            auto last = first + 1;
            while (last != keys.cend() && *last == key)
                ++last;
            const std::uint64_t child_mass = last - first;
            within += child_mass * child_mass;
            mass += child_mass;
            child_totals[key & 7] += child_mass;
            first = last;
        } while (first != keys.cend() && (*first >> 3) == label);
        const std::uint64_t square = std::uint64_t(mass) * mass;
        const Cluster cluster{label, mass, (square - within) * discounts[mass], powers[mass]};
        counts.mass += mass;
        ++counts.clusters;
        counts.square += square;
        counts.within += within;
        counts.h[0] += cluster.h;
        counts.moment[0] += cluster.moment;
        auto insertion = std::find_if(ranked.begin(), ranked.end(), [&](const Cluster &old) {
            return cluster.mass > old.mass || (cluster.mass == old.mass && cluster.label < old.label);
        });
        if (insertion != ranked.end()) {
            std::move_backward(insertion, ranked.end() - 1, ranked.end());
            *insertion = cluster;
        }
    }

    counts.largest = ranked[0].mass;
    counts.h[1] = ranked[0].h;
    counts.moment[1] = ranked[0].moment;
    for (const auto &cluster : ranked) {
        counts.top4_mass += cluster.mass;
        counts.h[2] += cluster.h;
        counts.moment[2] += cluster.moment;
    }
    if (counts.mass != std::uint32_t(w * w * w)
        || std::any_of(child_totals.begin(), child_totals.end(), [&](int n) { return n != w * w * w / 8; }))
        throw std::logic_error("single FK partition failed mass conservation");
    return counts;
}

void verify_nesting(const std::vector<std::uint32_t> &cropped, const std::vector<std::uint32_t> &full,
                    int L) {
    std::unordered_map<std::uint32_t, std::uint32_t> parents;
    parents.reserve(cropped.size());
    const auto volume = std::uint32_t(L * L * L);
    for (std::size_t i = 0; i < cropped.size(); ++i)
        if (cropped[i] >= volume || full[i] >= volume
            || parents.try_emplace(cropped[i], full[i]).first->second != full[i])
            throw std::logic_error("label outside original volume or cropped cluster split by complement");
}

void process(int L, int frames, const char *source) {
    const int side = std::min(64, L / 2), volume = side * side * side;
    std::ifstream labels(source, std::ios::binary);
    labels.exceptions(std::ios::failbit | std::ios::badbit);
    const std::array scope{"cropped", "full"};
    std::array<std::vector<std::uint32_t>, 2> partition;
    for (auto &part : partition)
        part.resize(volume);
    std::vector<std::uint32_t> keys;
    keys.reserve(volume);
    std::vector<double> discounts(volume + 1), powers(volume + 1);
    for (int n = 1; n <= volume; ++n) {
        discounts[n] = std::pow(n, -.125);
        powers[n] = std::pow(n, 1.75);
    }
    std::cout << std::setprecision(17)
              << "sample,w,scope,clusters,mass,largest,top4_mass,square,within"
                 ",h_all,h_top1,h_top4,moment_all,moment_top1,moment_top4\n";
    for (int i = 0; i < frames; ++i) {
        for (auto &part : partition)
            labels.read(reinterpret_cast<char *>(part.data()), part.size() * sizeof(part.front()));
        verify_nesting(partition[0], partition[1], L);
        for (int w = 8; w <= side; w *= 2)
            for (int j = 0; j < 2; ++j)
                observe(partition[j], side, w, keys, discounts, powers).write(std::cout, i, w, scope[j]);
    }
}
}  // namespace

int main(int argc, char **argv) {
    try {
        if (argc != 4)
            throw std::invalid_argument("expected L frames labels");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if ((L != 64 && L != 128 && L != 256) || frames < 1)
            throw std::invalid_argument("unsupported frozen FK layout");
        process(L, frames, argv[3]);
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

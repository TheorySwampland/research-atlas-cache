#define FK_PARENT_PRUNE_LIBRARY
#include "seed-bridge-native.hpp"

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
constexpr int axes = 3;

std::vector<int> middle_sites(int L) {
    const int area = L*L, s = L/4;
    const std::array stride{area, L, 1};
    std::vector<int> sites(2*axes*area);
    for (int axis = 0; axis < axes; ++axis)
        for (int wing = 0; wing < 2; ++wing)
            for (int i = 0; i < L; ++i)
                for (int j = 0; j < L; ++j)
                    sites[(2*axis + wing)*area + i*L + j] = stride[axis]*(2*s - 1 + wing)
                        + stride[(axis + 1)%3]*i + stride[(axis + 2)%3]*j;
    return sites;
}

void capture(int L, std::uint64_t seed, int burn, int frames, const char *path) {
    Chain chain(L, seed, true, true);
    for (int j = 0; j < burn; ++j)
        chain.sweep();
    const auto sites = middle_sites(L);
    std::vector<std::uint32_t> labels(sites.size());
    std::ofstream disk(path, std::ios::binary);
    disk.exceptions(std::ios::failbit | std::ios::badbit);
    int root_open = 0;
    const auto record = [&](Forest &forest) {
        for (std::size_t k = 0; k < sites.size(); ++k)
            labels[k] = forest.root(sites[k]);
        disk.write(reinterpret_cast<const char*>(labels.data()), labels.size()*sizeof(labels.front()));
    };
    chain.bridge_freeze = [&](Forest &forest) {
        root_open = 0;
        record(forest);
    };
    chain.bridge_open = [&](int, int, bool outer) { root_open += outer; };
    chain.bridge_finish = [&](Forest &forest) {
        record(forest);
        std::cout << root_open;
        forest.write(std::cout);
        std::cout << '\n';
    };
    for (int j = 0; j < frames; ++j)
        chain.sweep();
}

std::uint64_t pair_key(std::uint32_t a, std::uint32_t b) {
    return (std::uint64_t(a) << 32) | b;
}

struct Position {
    std::uint64_t parent, leaf;
    int i, j;
    bool orientation;
};

struct Shell {
    std::uint64_t parallel = 0, crossed = 0, leaf = 0, leaf_2to4 = 0, leaf_5to16 = 0, leaf_over16 = 0;

    void add(bool straight, bool same_leaf, int contacts) {
        parallel += 2*straight;
        crossed += 2*!straight;
        if (same_leaf) {
            leaf += 2;
            leaf_2to4 += 2*(2 <= contacts && contacts <= 4);
            leaf_5to16 += 2*(5 <= contacts && contacts <= 16);
            leaf_over16 += 2*(contacts > 16);
        }
    }

    void write(std::ostream &out) const {
        out << ',' << parallel + crossed << ',' << parallel << ',' << crossed
            << ',' << leaf << ',' << leaf_2to4 << ',' << leaf_5to16 << ',' << leaf_over16 << '\n';
    }
};

std::size_t measure_face(const std::uint32_t *frozen, const std::uint32_t *final, int L, int axis,
                         int row0, int col0, int side, const std::vector<std::vector<int>> &shells_by_distance,
                         std::vector<Shell> &counts) {
    const int area = L*L, base = 2*axis*area;
    std::unordered_map<std::uint64_t, int> multiplicity;
    multiplicity.reserve(side*side);
    std::vector<Position> retained;
    retained.reserve(side*side);
    for (int i = row0; i < row0 + side; ++i)
        for (int j = col0; j < col0 + side; ++j) {
            const int low = base + i*L + j, high = low + area;
            const auto a = final[low], b = final[high];
            if (a == b)
                continue;
            const auto leaf = pair_key(frozen[low], frozen[high]);
            ++multiplicity[leaf];
            retained.push_back({pair_key(std::min(a,b), std::max(a,b)), leaf, i, j, a < b});
        }
    std::sort(retained.begin(), retained.end(), [](const Position &a, const Position &b) {
        if (a.parent != b.parent)
            return a.parent < b.parent;
        if (a.i != b.i)
            return a.i < b.i;
        return a.j < b.j;
    });
    const int cutoff = static_cast<int>(shells_by_distance.size());
    for (auto x = retained.begin(); x != retained.end(); ++x)
        for (auto y = x + 1; y != retained.end() && y->parent == x->parent && y->i - x->i < cutoff; ++y) {
            const int distance = std::max(y->i - x->i, std::abs(y->j - x->j));
            if (distance >= cutoff || shells_by_distance[distance].empty())
                continue;
            const bool straight = x->orientation == y->orientation, same = x->leaf == y->leaf;
            const int contacts = same ? multiplicity.at(x->leaf) : 0;
            if (same && (!straight || contacts < 2))
                throw std::logic_error("relative parent orientation changed within a leaf pair");
            for (int band : shells_by_distance[distance])
                counts[band].add(straight, same, contacts);
        }
    return retained.size();
}

void analyze(int L, int frames, const char *trace, const char *target, const std::vector<int> &radii) {
    const int area = L*L, ell = L/4, length = 2*axes*area;
    std::vector<std::vector<int>> shells_by_distance(2*radii.back());
    for (std::size_t k = 0; k < radii.size(); ++k) {
        const int r = radii[k];
        if (r < 1 || 2*r > ell)
            throw std::invalid_argument("shell does not fit each interior leaf face");
        for (int d = r; d < 2*r; ++d)
            shells_by_distance[d].push_back(static_cast<int>(k));
    }
    std::ifstream in(trace, std::ios::binary);
    std::ofstream out(target);
    in.exceptions(std::ios::failbit | std::ios::badbit);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,scope,r,distinct_sites,all,parallel,crossed,same_leaf,leaf_2to4,leaf_5to16,leaf_over16\n";
    std::vector<std::uint32_t> frozen(length), final(length);
    for (int sample = 0; sample < frames; ++sample) {
        in.read(reinterpret_cast<char*>(frozen.data()), frozen.size()*sizeof(frozen.front()));
        in.read(reinterpret_cast<char*>(final.data()), final.size()*sizeof(final.front()));
        std::vector<Shell> inner(radii.size()), full(radii.size());
        std::size_t inner_distinct = 0, full_distinct = 0;
        for (int axis = 0; axis < axes; ++axis) {
            for (int u = 1; u <= 2; ++u)
                for (int v = 1; v <= 2; ++v)
                    inner_distinct += measure_face(frozen.data(), final.data(), L, axis, u*ell, v*ell, ell,
                                                   shells_by_distance, inner);
            full_distinct += measure_face(frozen.data(), final.data(), L, axis, 0, 0, L, shells_by_distance, full);
        }
        for (std::size_t j = 0; j < radii.size(); ++j) {
            out << sample << ",inner," << radii[j] << ',' << inner_distinct;
            inner[j].write(out);
            out << sample << ",full," << radii[j] << ',' << full_distinct;
            full[j].write(out);
        }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc == 7 && std::string(argv[1]) == "capture") {
            const int L = std::stoi(argv[2]), burn = std::stoi(argv[4]), frames = std::stoi(argv[5]);
            if (L < 8 || L > 256 || L%4 || burn < 0 || frames < 1)
                throw std::invalid_argument("unsupported replay geometry");
            capture(L, std::stoull(argv[3]), burn, frames, argv[6]);
        } else if (argc >= 7 && std::string(argv[1]) == "analyze") {
            const int L = std::stoi(argv[2]), frames = std::stoi(argv[3]);
            std::vector<int> radii;
            for (int j = 6; j < argc; ++j)
                radii.push_back(std::stoi(argv[j]));
            if (L < 8 || L > 256 || L%4 || frames < 1 || !std::is_sorted(radii.begin(), radii.end())
                || std::adjacent_find(radii.begin(), radii.end()) != radii.end() || radii.front() < 1 || 2*radii.back() > L/4)
                throw std::invalid_argument("invalid analysis geometry or radii");
            analyze(L, frames, argv[4], argv[5], radii);
        } else
            throw std::invalid_argument("expected capture or analyze mode");
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

#pragma once
#include <algorithm>
#include <array>
#include <cmath>

#ifdef ROOM_SUPPLY_RANKED
#include "rank-map.hpp"
#include <stdexcept>
#endif

inline std::array<int,3> room_coordinates(int length, int site) {
    return {site / (length * length), (site / length) % length, site % length};
}

inline bool room_on_wall(int length, const std::array<int,3>& point) {
    for (int coordinate : point) {
        if (coordinate == 0 || coordinate == length - 1 ||
            coordinate == length / 2 - 1 || coordinate == length / 2) return true;
    }
    return false;
}

// Global row-major labels, including for the positive-boundary one-octant calculation.
// On each face classify contacts by transverse distance to the projected window center.
inline int room_contact_group(int length, int a, int b) {
    const auto pa = room_coordinates(length, a);
    const auto pb = room_coordinates(length, b);
    const bool wa = room_on_wall(length, pa), wb = room_on_wall(length, pb);
    if (wa == wb) return -1;
    const auto& p = wa ? pb : pa;
#ifdef ROOM_SUPPLY_RANKED
    const auto& wall = wa ? pa : pb;
    const int width = length / 2 - 2;
    int face = -1;
    std::array<int, 2> transverse{};
    int count = 0;
    for (int k = 0; k < 3; ++k) {
        const int folded = std::min(wall[k], length - 1 - wall[k]);
        if (p[k] == wall[k] && count < 2 && folded >= 1 && folded <= width) {
            transverse[count++] = folded - 1;
        } else if (p[k] != wall[k] && face < 0 && (folded == 0 || folded == width + 1)) {
            face = (folded != 0);
        } else {
            throw std::runtime_error("invalid ranked interface bond");
        }
    }
    if (count != 2 || face < 0) throw std::runtime_error("invalid ranked interface geometry");
    std::sort(transverse.begin(), transverse.end());
    const int index = (face * width + transverse[0]) * width + transverse[1];
    const int group = room_supply_rank_class(length, index);
    if (group < 0 || group > 2) throw std::runtime_error("missing ranked interface class");
    return group;
#else
    const int radius = length / 6;
    const int origin = (length - 5 * radius / 2) / 2;
    const int twice_center = 2 * origin + radius - 1;
    int twice_distance = 0;
    for (int k = 0; k < 3; ++k) {
        if (pa[k] == pb[k]) {
            const int folded = std::min(p[k], length - 1 - p[k]);
            twice_distance = std::max(twice_distance, std::abs(2 * folded - twice_center));
        }
    }
    if (twice_distance <= radius / 2) return 0;
    if (twice_distance <= radius) return 1;
    return 2;
#endif
}

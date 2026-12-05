#pragma once

#include <algorithm>
#include <array>
#include <cstdlib>
#include <stdexcept>
#include <vector>

// Include after fk.hpp. Grid stores positive axis edges with row-major site labels.
struct SignedBonds {
#ifdef SIGNED_CORRIDOR
    static constexpr int parallel_edges_per_cell = 4;
    static constexpr int cells_per_octant_at_scale(int level) { return 1 << level; }
#else
    static constexpr int parallel_edges_per_cell = 1;
    static constexpr int cells_per_octant_at_scale(int) { return 1; }
#endif

    std::vector<signed char> edge_class;
    int length;
    int scale_count;

    explicit SignedBonds(const Grid& grid, int scales = 3)
        : edge_class(3 * grid.volume, -1), length(grid.length), scale_count(scales) {
        if ((length % 2) != 0 || scales < 1 || scales > 3) {
            throw std::invalid_argument("expected an even box and one to three dyadic radii");
        }
        const std::array<int, 3> stride{length * length, length, 1};
        for (int level = 0; level < scales; ++level) {
            const int first = 1 << level;
            const int end = first + cells_per_octant_at_scale(level);
            if (end > length / 2) throw std::invalid_argument("marked bonds leave the lattice");
            for (int k = first; k < end; ++k) {
                for (int mask = 0; mask < 8; ++mask) {
                    std::array<int, 3> step{}, point{};
                    int high_coordinates = 0;
                    for (int axis = 0; axis < 3; ++axis) {
                        const bool high = (mask >> (2 - axis)) & 1;
                        high_coordinates += high;
                        step[axis] = high ? stride[axis] : -stride[axis];
                        point[axis] = high ? length / 2 + k - 1 : length / 2 - k;
                    }
                    // Tetrahedron {0,3,5,6} has even parity of its three high coordinates.
                    const auto group = static_cast<signed char>(2 * level + high_coordinates % 2);
                    const int origin = grid.site(point[0], point[1], point[2]);
                    for (int axis = 0; axis < 3; ++axis) {
                        const int transverse = (axis + 1) % 3;
                        const int remaining = (axis + 2) % 3;
                        for (int corner = 0; corner < parallel_edges_per_cell; ++corner) {
                            const int u = origin + (corner & 1) * step[transverse]
                                + (corner >> 1) * step[remaining];
                            const int v = u + step[axis];
                            auto& cell = edge_class[3 * std::min(u, v) + axis];
                            if (cell >= 0) throw std::logic_error("duplicate physical bond");
                            cell = group;
                        }
                    }
                }
            }
        }
    }

    int expected_group_size(int group) const {
        const int level = group / 2;
        if (group < 0 || level >= scale_count) return 0;
        return 4 * 3 * parallel_edges_per_cell * cells_per_octant_at_scale(level);
    }

    int group(Edge e) const {
        const int difference = std::abs(e.b - e.a);
        const int axis = difference == length * length ? 0 : difference == length ? 1 : 2;
        return edge_class[3 * std::min(e.a, e.b) + axis];
    }
};

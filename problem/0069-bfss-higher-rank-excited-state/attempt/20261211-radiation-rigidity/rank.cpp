// Exact row reduction over F_13. Compile without -DNDEBUG.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using Byte = std::uint8_t;

inline void subtract_row(Byte* __restrict row, const Byte* __restrict pivot,
                         int size, unsigned factor) {
    // For 0 <= x <= 156, floor(79*x/1024) equals floor(x/13).
    for (int j = 0; j < size; ++j) {
        std::uint16_t x = row[j] + factor * pivot[j];
        row[j] = x - 13 * ((79 * x) >> 10);
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    for (int part = 0; part < 4; ++part) {
        int index, rows, cols;
        if (!(std::cin >> index >> rows >> cols) || part != index ||
            cols < 0 || cols > 13132 || rows < cols || rows > 100000) return 2;
        std::vector<std::vector<Byte>> a(rows, std::vector<Byte>(cols));
        for (auto& row : a) {
            int size;
            if (!(std::cin >> size) || size < 0 || size > cols) return 2;
            for (int j = 0; j < size; ++j) {
                int k, v;
                if (!(std::cin >> k >> v) || k < 0 || k >= cols ||
                    v <= 0 || v >= 13 || row[k]) return 2;
                row[k] = v;
            }
        }
        int rank = 0;
        for (int k = 0; k < cols; ++k) {
            int r = rank;
            while (r < rows && !a[r][k]) ++r;
            if (r == rows) continue;
            a[rank].swap(a[r]);
            const Byte* pivot = a[rank].data();
            unsigned neg_inv = 1;
            while ((neg_inv * pivot[k]) % 13 != 12) ++neg_inv;
            assert(neg_inv < 13);
            for (int i = rank + 1; i < rows; ++i) {
                Byte* row = a[i].data();
                if (!row[k]) continue;
                unsigned factor = (row[k] * neg_inv) % 13;
                subtract_row(row + k, pivot + k, cols - k, factor);
                assert(!row[k]);
            }
            ++rank;
        }
        if (rank != cols) return 1;
        std::cout << "part " << part << " " << rows << " x " << cols << " rank " << rank
                  << " nullity " << cols - rank << std::endl;
    }
    std::cin >> std::ws;
    if (!std::cin.eof()) return 2;
    return 0;
}

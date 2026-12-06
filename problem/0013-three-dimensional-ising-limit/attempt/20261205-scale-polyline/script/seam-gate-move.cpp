// Native moment blocks indexed by two bond signs or eight local spin signs.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {
constexpr double beta = 0.221654626;
using Point = std::array<int, 3>;
using Windows = std::array<double, 4>;
using Block = std::array<std::array<double, 5>, 4>;
using BundleBlock = std::array<std::array<double, 4>, 128>;
constexpr std::array corners{0, 3, 5, 6};
constexpr std::array signs{1, -1};

struct Move {
    std::array<int, 8> site;
    int f, g;
};

struct WindowMoments {
    double y2 = 0., y4 = 0.;
    std::array<Windows, 4> pair{};
};

class Chain {
    std::mt19937_64 rng;
    std::vector<int> parent;
    std::vector<unsigned char> spin, color;
    std::vector<std::array<int, 2>> edges;
    std::array<std::vector<std::pair<int, double>>, 4> windows;
    std::vector<Windows> mass;
    std::vector<int> marked;
    std::vector<Move> moves;
    static inline const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);

    int root(int i) {
        while (parent[i] >= 0) {
            if (parent[parent[i]] >= 0) parent[i] = parent[parent[i]];
            i = parent[i];
        }
        return i;
    }

    void join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return;
        if (parent[i] > parent[j]) std::swap(i, j);
        parent[i] += parent[j];
        parent[j] = i;
    }

    static double bump(int difference, int side) {
        if (6 * std::abs(difference) >= side) return 0.;
        const double t = 6. * difference / side;
        return std::exp(1. - 1. / (1. - t * t));
    }

    WindowMoments mark_windows() {
        marked.clear();
        for (int k = 0; k < 4; ++k) for (const auto [site, w] : windows[k]) {
            const int r = root(site);
            if (mass[r] == Windows{}) marked.push_back(r);
            mass[r][k] += w;
        }
        WindowMoments out;
        for (const int r : marked) {
            const double m = std::accumulate(mass[r].begin(), mass[r].end(), 0.);
            out.y2 += m * m;
            out.y4 += m * m * m * m;
            for (int i = 0; i < 4; ++i) for (int j = i + 1; j < 4; ++j) {
                out.pair[i][j] += mass[r][i] * mass[r][j];
            }
        }
        return out;
    }

public:
    Chain(int side, std::uint64_t seed)
        : rng(seed), parent(side * side * side), spin(parent.size()), color(parent.size()), mass(parent.size()) {
        auto site = [side](Point p) {
            for (int& coordinate : p) coordinate = (coordinate + side) % side;
            return (p[0] * side + p[1]) * side + p[2];
        };
        auto center = [side](int c) {
            return Point{side / 4 + (side / 2) * (c >> 2),
                         side / 4 + (side / 2) * ((c >> 1) & 1),
                         side / 4 + (side / 2) * (c & 1)};
        };
        Windows totals{};
        for (int i = 0; i < static_cast<int>(parent.size()); ++i) {
            const Point point{i / (side * side), (i / side) % side, i % side};
            for (int axis = 0; axis < 3; ++axis) {
                Point neighbor = point;
                ++neighbor[axis];
                edges.push_back({i, site(neighbor)});
            }
            for (int k = 0; k < 4; ++k) {
                const Point c = center(corners[k]);
                const double w = bump(point[0] - c[0], side) * bump(point[1] - c[1], side)
                               * bump(point[2] - c[2], side);
                if (w == 0.) continue;
                windows[k].emplace_back(i, w);
                totals[k] += w;
            }
        }
        for (int k = 0; k < 4; ++k) {
            for (auto& [i, w] : windows[k]) w /= totals[k];
        }
        // Average over the tetrahedron's torus symmetries, transporting F and G.
        const Point z{side / 2 - 1, side / 4, side / 4}, x{z[0], z[1] + 1, z[2]};
        const Point u{z[0] + 1, z[1], z[2]}, v{u[0], x[1], z[2]};
        Point permutation{0, 1, 2};
        do {
            for (const int translate : corners) for (int reflect = 0; reflect < 8; ++reflect) {
                const Point base = center(translate);
                auto map = [&](Point p) {
                    Point transformed{};
                    for (int axis = 0; axis < 3; ++axis) {
                        const int sign = signs[(reflect >> axis) & 1];
                        transformed[axis] = base[axis] + sign * (p[permutation[axis]] - side / 4);
                    }
                    return site(transformed);
                };
                auto label = [&](int k) {
                    for (int j = 0; j < 4; ++j) {
                        if (map(center(corners[k])) == site(center(corners[j]))) return j;
                    }
                    throw std::runtime_error("window was not transported");
                };
                Move move{{map(z), map(x), map(u), map(v)}, label(0), label(2)};
                std::array first{z, x, u, v};
                for (int i = 0; i < 4; ++i) {
                    ++first[i][2];
                    move.site[i + 4] = map(first[i]);
                }
                moves.push_back(move);
            }
        } while (std::next_permutation(permutation.begin(), permutation.end()));
        for (auto& s : spin) s = rng() >> 63;
    }

    void sweep() {
        std::fill(parent.begin(), parent.end(), -1);
        for (const auto [i, j] : edges) {
            if (spin[i] == spin[j] && (rng() >> 11) < cutoff) join(i, j);
        }
        for (int i = 0; i < static_cast<int>(parent.size()); ++i) {
            if (parent[i] < 0) color[i] = rng() >> 63;
        }
        for (int i = 0; i < static_cast<int>(parent.size()); ++i) spin[i] = color[root(i)];
    }

    void measure(Block& block) {
        const auto [y2, y4, pair] = mark_windows();
        for (const auto& [site, f, g] : moves) {
            std::array<int, 4> cluster{root(site[0]), root(site[1]), root(site[2]), root(site[3])};
            std::array<int, 4> distinct{};
            std::array<int, 4> index{};
            int n = 0;
            for (int i = 0; i < 4; ++i) {
                index[i] = static_cast<int>(std::find(distinct.begin(), distinct.begin() + n, cluster[i])
                                          - distinct.begin());
                if (index[i] == n) distinct[n++] = cluster[i];
            }
            std::array<double, 4> ym{}, fm{}, gm{};
            double r2 = y2, r4 = y4, rfg = pair[std::min(f, g)][std::max(f, g)];
            for (int i = 0; i < n; ++i) {
                const auto& m = mass[distinct[i]];
                ym[i] = std::accumulate(m.begin(), m.end(), 0.);
                fm[i] = m[f];
                gm[i] = m[g];
                r2 -= ym[i] * ym[i];
                r4 -= ym[i] * ym[i] * ym[i] * ym[i];
                rfg -= fm[i] * gm[i];
            }
            // Fix the first cluster sign by spin-flip symmetry and sum all other signs.
            const int states = 1 << (n - 1);
            const double w = 1. / (states * moves.size());
            const double fourth = 3 * r2 * r2 - 2 * r4;
            for (int state = 0; state < states; ++state) {
                double y = ym[0], ff = fm[0], gg = gm[0];
                for (int i = 1; i < n; ++i) {
                    const int sign = signs[(state >> (i - 1)) & 1];
                    y += sign * ym[i];
                    ff += sign * fm[i];
                    gg += sign * gm[i];
                }
                const int bits = state << 1;
                const int a = (bits >> index[1]) & 1, b = (bits >> index[2]) & 1;
                const int d = a ^ ((bits >> index[3]) & 1);
                auto& row = block[2 * a + b];
                row[0] += w;
                row[1] += w * (y * y + r2);
                row[2] += w * (y * y * (y * y + 6 * r2) + fourth);
                row[3] += w * (ff * gg + rfg);
                row[4] += w * signs[d];  // untouched x-v gate spin correlation
            }
        }
        for (const int r : marked) mass[r].fill(0.);
    }

    void measure(BundleBlock& block) {
        const auto [y2, y4, pair] = mark_windows();
        for (const auto& [site, f, g] : moves) {
            // A mask records all sites in a cluster, with site 0 fixed positive.
            std::array<int, 8> distinct{}, mask{};
            int n = 0;
            for (int i = 0; i < 8; ++i) {
                const int r = root(site[i]);
                const int k = static_cast<int>(std::find(distinct.begin(), distinct.begin() + n, r)
                                             - distinct.begin());
                if (k == n) distinct[n++] = r;
                if (i > 0) mask[k] |= 1 << (i - 1);
            }
            std::array<double, 8> ym{}, fm{}, gm{};
            double r2 = y2, r4 = y4, rfg = pair[std::min(f, g)][std::max(f, g)];
            double y = 0., ff = 0., gg = 0.;
            for (int k = 0; k < n; ++k) {
                const auto& m = mass[distinct[k]];
                ym[k] = std::accumulate(m.begin(), m.end(), 0.);
                fm[k] = m[f];
                gm[k] = m[g];
                r2 -= ym[k] * ym[k];
                r4 -= ym[k] * ym[k] * ym[k] * ym[k];
                rfg -= fm[k] * gm[k];
                y += ym[k];
                ff += fm[k];
                gg += gm[k];
            }
            const double fourth = 3 * r2 * r2 - 2 * r4;
            const int states = 1 << (n - 1);
            const double w = 1. / (states * moves.size());
            int pattern = 0;
            for (unsigned draw = 0; draw < static_cast<unsigned>(states); ++draw) {
                // Gray-code order changes the sign of one cluster between assignments.
                if (draw > 0) {
                    const int flip = 1 + std::countr_zero(draw);
                    pattern ^= mask[flip];
                    const double delta = pattern & mask[flip] ? -2. : 2.;
                    y += delta * ym[flip];
                    ff += delta * fm[flip];
                    gg += delta * gm[flip];
                }
                auto& row = block[pattern];
                row[0] += w;
                row[1] += w * (y * y + r2);
                row[2] += w * (ff * gg + rfg);
                row[3] += w * (y * y * (y * y + 6 * r2) + fourth);
            }
        }
        for (const int r : marked) mass[r].fill(0.);
    }
};

template<class Record>
void record(Chain& chain, int blocks, int sweeps) {
    for (int k = 0; k < blocks; ++k) {
        Record block{};
        for (int i = 0; i < sweeps; ++i) {
            chain.sweep();
            chain.measure(block);
        }
        bool first = true;
        for (const auto& row : block) for (const double value : row) {
            if (!first) std::cout << '\t';
            std::cout << value / sweeps;
            first = false;
        }
        std::cout << '\n' << std::flush;
    }
}
}

int main(int argc, char** argv) {
    const bool bundle = argc == 6 && std::string_view(argv[5]) == "--bundle";
    if (argc != 5 && !bundle) {
        std::cerr << "usage: seam-gate-move L blocks sweeps-per-block seed [--bundle]\n";
        return 1;
    }
    const int side = std::stoi(argv[1]), blocks = std::stoi(argv[2]), sweeps = std::stoi(argv[3]);
    if (side < 8 || side % 4 || blocks <= 0 || sweeps <= 0) {
        std::cerr << "require L divisible by 4, L >= 8 and positive block counts\n";
        return 1;
    }
    const auto seed = std::stoull(argv[4]);
    Chain chain(side, seed);
    for (int i = 0; i < 500; ++i) chain.sweep();
    std::cout << std::setprecision(15) << "# L=" << side << " beta=" << beta
              << " block_sweeps=" << sweeps << " burn=500 seed=" << seed << "\n";
    if (bundle) record<BundleBlock>(chain, blocks, sweeps);
    else record<Block>(chain, blocks, sweeps);
}

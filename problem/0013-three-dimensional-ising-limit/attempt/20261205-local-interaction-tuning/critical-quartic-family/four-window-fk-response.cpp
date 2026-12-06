// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
#define FOUR_WINDOW_MC_NO_MAIN
#include "four-window-mc.cpp"

namespace {

enum Metric { V, C, W, V0, C01, MetricCount };
using WindowStats = std::array<double, MetricCount>;
enum Score { Et1, Et2, Qt, ScoreCount };
constexpr std::array metric_names{"V", "C", "W", "V0", "C01"};
constexpr std::array score_names{"Et1", "Et2", "Qt"};

// Place the extreme corner first in each tetrahedron.
constexpr std::array response_corners{tetrahedra[0], std::array{7, 1, 2, 4}};
constexpr std::array<unsigned char, 8> tetrahedron_support{1, 2, 2, 1, 2, 1, 1, 2};

struct PairSlots {
    int i, j, k, l;
};
constexpr std::array<PairSlots, 6> pair_slots{{
    {0, 1, 2, 3}, {0, 2, 1, 3}, {0, 3, 1, 2},
    {1, 2, 0, 3}, {1, 3, 0, 2}, {2, 3, 0, 1},
}};

struct Response {
    WindowStats mean{};
    std::array<std::int64_t, ScoreCount> score{};
    std::array<WindowStats, ScoreCount> joint{};
};

void normalize(WindowStats& stats) {
    stats[V] /= 8;
    stats[C] /= 12;
    stats[W] /= 2;
    stats[V0] /= 2;
    stats[C01] /= 6;
}

using Star = std::array<int, 4>;

std::vector<Star> tiled_stars(const Grid& grid) {
    std::vector<Star> stars;
    stars.reserve(grid.volume / 4);
    for (int x = 0; x + 1 < grid.length; x += 2) {
        for (int y = 0; y + 1 < grid.length; y += 2) {
            for (int z = 0; z + 1 < grid.length; z += 2) {
                stars.push_back({grid.site(x, y, z), grid.site(x + 1, y, z),
                                 grid.site(x, y + 1, z), grid.site(x, y, z + 1)});
                stars.push_back({grid.site(x + 1, y + 1, z + 1), grid.site(x, y + 1, z + 1),
                                 grid.site(x + 1, y, z + 1), grid.site(x + 1, y + 1, z)});
            }
        }
    }
    return stars;
}

struct ClusterResponse {
    std::vector<WindowValue> mass;
    std::vector<unsigned char> support;
    std::vector<int> touched;
    std::array<std::array<double, pair_slots.size()>, response_corners.size()> covariance{};

    explicit ClusterResponse(int volume) : mass(volume), support(volume) {}

    WindowStats marginal() {
        WindowStats mean{};
        for (std::size_t t = 0; t < response_corners.size(); ++t) {
            const auto& c = response_corners[t];
            auto& pair = covariance[t];
            pair = {};
            double common = 0;
            for (int root : touched) {
                const auto& m = mass[root];
                const double extreme_square = m[c[0]] * m[c[0]];
                mean[V0] += extreme_square;
                mean[V] += extreme_square + m[c[1]] * m[c[1]] + m[c[2]] * m[c[2]] + m[c[3]] * m[c[3]];
                for (std::size_t p = 0; p < pair_slots.size(); ++p) {
                    const auto [i, j, k, l] = pair_slots[p];
                    pair[p] += m[c[i]] * m[c[j]];
                }
                common += m[c[0]] * m[c[1]] * m[c[2]] * m[c[3]];
            }
            mean[C01] += pair[0] + pair[1] + pair[2];
            mean[C] += std::accumulate(pair.begin(), pair.end(), 0.0);
            mean[W] += pair[0] * pair[5] + pair[1] * pair[4] + pair[2] * pair[3] - 2 * common;
        }
        return mean;
    }

    void pair_term(Response& response, Score score, int a, int b) const {
        if (a == b) {
            ++response.score[score];
            return;
        }
        const unsigned char shared = support[a] & support[b];
        if (!shared) return;
        auto& joint = response.joint[score];
        const auto& u = mass[a];
        const auto& v = mass[b];
        for (std::size_t t = 0; t < response_corners.size(); ++t) {
            if ((shared & (1u << t)) == 0) continue;
            const auto& c = response_corners[t];
            const double extreme_square = 2 * u[c[0]] * v[c[0]];
            joint[V0] += extreme_square;
            joint[V] += extreme_square + 2 * (u[c[1]] * v[c[1]] +
                                               u[c[2]] * v[c[2]] + u[c[3]] * v[c[3]]);
            for (std::size_t p = 0; p < pair_slots.size(); ++p) {
                const auto [i, j, k, l] = pair_slots[p];
                const double odd = u[c[i]] * v[c[j]] + v[c[i]] * u[c[j]];
                joint[C] += odd;
                if (i == 0) joint[C01] += odd;
                // If the matching cluster is a or b, three slot choices give the same coloring term.
                const double repeated = u[c[k]] * u[c[l]] + v[c[k]] * v[c[l]];
                joint[W] += odd * (covariance[t][pair_slots.size() - 1 - p] - (2.0 / 3) * repeated);
            }
        }
    }

    void quartet_term(Response& response, int a, int b, int c, int d) const {
        if (a == b) return pair_term(response, Qt, c, d);
        if (a == c) return pair_term(response, Qt, b, d);
        if (a == d) return pair_term(response, Qt, b, c);
        if (b == c) return pair_term(response, Qt, a, d);
        if (b == d) return pair_term(response, Qt, a, c);
        if (c == d) return pair_term(response, Qt, a, b);
        const unsigned char shared = support[a] & support[b] & support[c] & support[d];
        if (!shared) return;
        const auto& u = mass[a];
        const auto& v = mass[b];
        const auto& w = mass[c];
        const auto& x = mass[d];
        for (std::size_t t = 0; t < response_corners.size(); ++t) {
            if ((shared & (1u << t)) == 0) continue;
            const auto& at = response_corners[t];
            for (const auto [i, j, k, l] : pair_slots) {
                const double uv = u[at[i]] * v[at[j]] + v[at[i]] * u[at[j]];
                const double wx = w[at[k]] * x[at[l]] + x[at[k]] * w[at[l]];
                response.joint[Qt][W] += uv * wx;
            }
        }
    }

    Response measure(const Geometry& geometry, const std::vector<double>& weight,
                     const std::vector<Star>& stars, const std::vector<int>& cluster) {
        for (int corner = 0; corner < 8; ++corner) {
            for (std::size_t i = 0; i < weight.size(); ++i) {
                const int root = cluster[geometry[corner][i]];
                if (support[root] == 0) touched.push_back(root);
                support[root] |= tetrahedron_support[corner];
                mass[root][corner] += weight[i];
            }
        }

        Response response;
        response.mean = marginal();
        for (const auto [center, leaf1, leaf2, leaf3] : stars) {
            const int a = cluster[center], b = cluster[leaf1], c = cluster[leaf2], d = cluster[leaf3];
            pair_term(response, Et1, a, b);
            pair_term(response, Et1, a, c);
            pair_term(response, Et1, a, d);
            pair_term(response, Et2, b, c);
            pair_term(response, Et2, b, d);
            pair_term(response, Et2, c, d);
            quartet_term(response, a, b, c, d);
        }

        for (int score = 0; score < ScoreCount; ++score) {
            for (int metric = 0; metric < MetricCount; ++metric) {
                response.joint[score][metric] += response.score[score] * response.mean[metric];
            }
            normalize(response.joint[score]);
        }
        normalize(response.mean);

        for (int root : touched) {
            mass[root] = {};
            support[root] = 0;
        }
        touched.clear();
        return response;
    }
};

void sample_response(int length, int side, double beta, int burn, int samples, std::uint64_t seed) {
    const Grid grid(length, false);
    Chain chain(grid, beta, seed);
    const int offset = (length - 5 * side / 2) / 2;
    const auto geometry = make_geometry(grid, side, {offset, offset, offset});
    const auto weight = window_weight(side);
    const auto stars = tiled_stars(grid);
    ClusterResponse estimator(grid.volume);

    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "Vfk,Cfk,Wfk,V0fk,C01fk,Et1fk,Et2fk,Qtfk";
    for (const auto score : score_names) {
        for (const auto metric : metric_names) std::cout << ',' << score << metric << "fk";
    }
    std::cout << ",Et1,Et2,Qt\n" << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        chain.sweep();
        const Response response = estimator.measure(geometry, weight, stars, chain.cluster);
        const Energy energy = measure_energy<false>(grid, chain.spin);
        std::cout << response.mean[0];
        for (int j = 1; j < MetricCount; ++j) std::cout << ',' << response.mean[j];
        for (const auto score : response.score) std::cout << ',' << score;
        for (const auto& joint : response.joint) {
            for (const double value : joint) std::cout << ',' << value;
        }
        std::cout << ',' << energy.tiled_nearest << ',' << energy.tiled_diagonal
                  << ',' << energy.tiled_star << '\n';
    }
}

} // namespace

#ifndef FOUR_WINDOW_RESPONSE_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 8 || std::string_view(argv[3]) != "f") {
            throw std::runtime_error("usage: four-window-fk-response L R f beta burn samples seed");
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        if (side < 4 || side % 4 != 0 || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be a multiple of four, and L a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        std::size_t parsed;
        const double beta = std::stod(argv[4], &parsed);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        if (std::string_view(argv[4]).size() != parsed || !std::isfinite(beta) || beta < 0 ||
            burn < 0 || samples <= 0) {
            throw std::runtime_error("expected finite beta >= 0, burn >= 0, and samples > 0");
        }
        sample_response(length, side, beta, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

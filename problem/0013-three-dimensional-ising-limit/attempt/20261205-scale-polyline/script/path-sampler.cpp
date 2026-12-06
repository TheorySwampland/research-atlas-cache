#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

namespace {

struct Edge {
    int a;
    int b;
};

struct Potential {
    double d;
    double a;
    double u;
};

struct Level {
    int block_volume;
    int block_count;
    std::vector<int> block;
    std::vector<int> parent;
    std::vector<Edge> edges;
};

class Geometry {
public:
    explicit Geometry(int side) : side(side), volume(side * side * side) {
        if (side < 4 || (side & (side - 1)) != 0) {
            throw std::runtime_error("side must be a power of two, at least four");
        }
        for (int width = 1; width <= side; width *= 2) {
            const int n = side / width;
            levels.push_back({width * width * width, n * n * n, {}, {}, {}});
            levels.back().block.resize(volume);
            for (int x = 0; x < side; ++x) {
                for (int y = 0; y < side; ++y) {
                    for (int z = 0; z < side; ++z) {
                        levels.back().block[site(x, y, z)] =
                            ((x / width) * n + y / width) * n + z / width;
                    }
                }
            }
        }

        for (int j = 0; j < depth(); ++j) {
            levels[j].parent.resize(levels[j].block_count);
            for (int i = 0; i < volume; ++i) {
                levels[j].parent[levels[j].block[i]] = levels[j + 1].block[i];
            }
        }

        constexpr std::array corners{0, 3, 5, 6};
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    for (const int neighbor : {site((x + 1) % side, y, z),
                                               site(x, (y + 1) % side, z),
                                               site(x, y, (z + 1) % side)}) {
                        int j = 1;
                        while (levels[j].block[i] != levels[j].block[neighbor]) ++j;
                        levels[j].edges.push_back({i, neighbor});
                    }
                    for (int k = 0; k < 4; ++k) {
                        const int corner = corners[k];
                        const double weight = axis_weight(x, corner >> 2)
                            * axis_weight(y, (corner >> 1) & 1) * axis_weight(z, corner & 1);
                        if (weight > 0) windows[k].push_back({i, weight});
                    }
                }
            }
        }
        for (auto& window : windows) {
            double total = 0;
            for (const auto& entry : window) total += entry.weight;
            for (auto& entry : window) entry.weight /= total;
        }
        for (int j = 1; j <= depth(); ++j) {
            const int expected = (j == depth() ? 6 : 3) * (volume >> j);
            if (static_cast<int>(levels[j].edges.size()) != expected) {
                throw std::runtime_error("incorrect first-common-parent edge count");
            }
        }
    }

    int depth() const { return static_cast<int>(levels.size()) - 1; }
    int side;
    int volume;
    std::vector<Level> levels;
    struct Entry {
        int site;
        double weight;
    };
    std::array<std::vector<Entry>, 4> windows;

private:
    int site(int x, int y, int z) const { return (x * side + y) * side + z; }

    double axis_weight(int x, int bit) const {
        const int center = side / 4 + bit * side / 2;
        const int direct = std::abs(x - center);
        const int distance = std::min(direct, side - direct);
        if (6 * distance >= side) return 0;
        const double p = 6.0 * distance / side;
        return std::exp(1 - 1 / (1 - p * p));
    }
};

class Chain {
public:
    Chain(const Geometry& geometry, double beta, int stage, double t,
          const std::vector<Potential>& potentials, std::uint64_t seed, bool aligned)
        : g(geometry), beta(beta), stage(stage), rng(seed),
          spin(g.volume), cluster(g.volume), cluster_head(g.volume),
          next(g.volume), root_of(g.volume), fields(stage + 1),
          residual_cutoff(g.depth() + 1), color(g.volume) {
        if (!(beta >= 0) || !(t >= 0 && t <= 1) || stage < 1 || stage > g.depth()) {
            throw std::runtime_error("invalid sampler parameters");
        }
        for (int j = 1; j <= g.depth(); ++j) {
            const double coupling = j > stage ? beta : (j == stage ? (1 - t) * beta : 0);
            residual_cutoff[j] = static_cast<std::uint64_t>(-std::expm1(-2 * coupling) * 0x1p53);
        }
        for (int j = 1; j <= stage; ++j) {
            const auto [d, a, u] = potentials.at(j - 1);
            if (!(d > 0) || !(u >= 0) || !std::isfinite(a)) {
                throw std::runtime_error("invalid potential parameters");
            }
            auto& f = fields[j];
            const auto& level = g.levels[j];
            f.sum.resize(level.block_count);
            f.touched.resize(level.block_count);
            f.hits.resize(level.block_count);
            f.forbidden.resize(level.block_count);
            f.weight.resize(2 * level.block_volume + 1);
            f.potential.resize(f.weight.size());
            for (int s = -level.block_volume; s <= level.block_volume; ++s) {
                const double x = s / d;
                const double x2 = x * x;
                f.potential[s + level.block_volume] = x2 * (a - u * x2);
                f.weight[s + level.block_volume] =
                    (j == stage ? t : 1) * f.potential[s + level.block_volume];
            }
        }
        active = stage - (t == 0);
        for (int& s : spin) s = aligned || (rng() >> 63) ? 1 : -1;
        observed_sums.resize(g.depth() + 1);
        for (int j = 0; j <= g.depth(); ++j) observed_sums[j].resize(g.levels[j].block_count);
    }

    void sweep() {
        std::fill(cluster.begin(), cluster.end(), -1);
        for (int j = 1; j <= active; ++j) {
            std::fill(fields[j].forbidden.begin(), fields[j].forbidden.end(), false);
        }
        for (int j = stage; j <= g.depth(); ++j) {
            if (residual_cutoff[j] == 0) continue;
            for (const auto [a, b] : g.levels[j].edges) {
                if (spin[a] != spin[b] || (rng() >> 11) >= residual_cutoff[j]) continue;
                join(a, b);
                for (int k = 1; k <= std::min(active, j - 1); ++k) {
                    const auto& block = g.levels[k].block;
                    fields[k].forbidden[block[a]] = true;
                    fields[k].forbidden[block[b]] = true;
                }
            }
        }

        if (active == 0) {
            for (int i = 0; i < g.volume; ++i) {
                if (cluster[i] < 0) color[i] = (rng() >> 63) ? 1 : -1;
            }
            for (int i = 0; i < g.volume; ++i) spin[i] = color[root(i)];
            return;
        }

        std::fill(cluster_head.begin(), cluster_head.end(), -1);
        for (int j = 1; j <= active; ++j) {
            std::fill(fields[j].touched.begin(), fields[j].touched.end(), -1);
            std::fill(fields[j].sum.begin(), fields[j].sum.end(), 0);
        }
        for (int i = 0; i < g.volume; ++i) {
            const int r = root(i);
            root_of[i] = r;
            next[i] = cluster_head[r];
            cluster_head[r] = i;
            for (int j = 1; j <= active; ++j) {
                fields[j].sum[g.levels[j].block[i]] += spin[i];
            }
        }
        for (int r = 0; r < g.volume; ++r) {
            if (cluster_head[r] >= 0) sample_cluster_sign(r);
        }
        for (int i = 0; i < g.volume; ++i) spin[i] = color[root_of[i]];

        // A whole-block reflection is admissible iff it cuts no occupied bond.
        // Child-to-parent order allows descendant sums to be discarded after use.
        for (int j = 1; j <= active; ++j) {
            auto& f = fields[j];
            f.flips.assign(f.sum.size(), false);
            for (int b = 0; b < g.levels[j].block_count; ++b) {
                if (f.forbidden[b]) continue;
                const int delta_s = -2 * f.sum[b];
                int ancestor = b;
                double delta = 0;
                for (int k = j + 1; k <= active; ++k) {
                    ancestor = g.levels[k - 1].parent[ancestor];
                    delta += weight_change(k, ancestor, delta_s);
                }
                if (!flip_coin(delta)) continue;
                f.flips[b] = true;
                ancestor = b;
                for (int k = j + 1; k <= active; ++k) {
                    ancestor = g.levels[k - 1].parent[ancestor];
                    fields[k].sum[ancestor] += delta_s;
                }
            }
        }
        for (int j = active - 1; j >= 1; --j) {
            auto& flip = fields[j].flips;
            const auto& parent_flip = fields[j + 1].flips;
            const auto& parent = g.levels[j].parent;
            for (int b = 0; b < g.levels[j].block_count; ++b) {
                flip[b] = flip[b] != parent_flip[parent[b]];
            }
        }
        for (int i = 0; i < g.volume; ++i) {
            if (fields[1].flips[g.levels[1].block[i]]) spin[i] = -spin[i];
        }
    }

    void add_observation(std::vector<double>& totals, bool training, bool derivative) {
        const int depth = g.depth();
        observed_sums[0] = spin;
        for (int j = 1; j <= (training ? stage : depth); ++j) {
            auto& sum = observed_sums[j];
            std::fill(sum.begin(), sum.end(), 0);
            for (int b = 0; b < g.levels[j - 1].block_count; ++b) {
                sum[g.levels[j - 1].parent[b]] += observed_sums[j - 1][b];
            }
            double m2 = 0;
            for (const double s : sum) m2 += s * s;
            if (!training || j == stage) totals[j - 1] += m2 / sum.size();
        }
        if (training) return;

        std::array<double, 4> marks{};
        for (int k = 0; k < 4; ++k) {
            for (const auto [i, w] : g.windows[k]) marks[k] += w * spin[i];
        }
        double c = 0;
        double v = 0;
        double f = 1;
        for (int k = 0; k < 4; ++k) {
            for (int h = 0; h < k; ++h) c += marks[h] * marks[k] / 6;
            v += marks[k] * marks[k] / 4;
            f *= marks[k];
        }
        double o = 0;
        if (derivative) {
            int e = 0;
            for (const auto [a, b] : g.levels[stage].edges) e += spin[a] * spin[b];
            o = -beta * e;
            const auto& level = g.levels[stage];
            for (const int s : observed_sums[stage]) {
                o += fields[stage].potential[s + level.block_volume];
            }
        }
        totals[depth] += c;
        totals[depth + 1] += f;
        totals[depth + 2] += v;
        totals[depth + 3] += o;
        totals[depth + 4] += c * o;
        totals[depth + 5] += f * o;
    }

private:
    struct Field {
        std::vector<int> sum;
        std::vector<int> touched;
        std::vector<int> hits;
        std::vector<bool> forbidden;
        std::vector<bool> flips;
        std::vector<int> used;
        std::vector<double> weight;
        std::vector<double> potential;
    };

    const Geometry& g;
    double beta;
    int stage;
    std::mt19937_64 rng;
    int active;
    std::vector<int> spin;
    std::vector<int> cluster;
    std::vector<int> cluster_head;
    std::vector<int> next;
    std::vector<int> root_of;
    std::vector<Field> fields;
    std::vector<std::uint64_t> residual_cutoff;
    std::vector<int> color;
    std::vector<std::vector<int>> observed_sums;

    int root(int i) {
        while (cluster[i] >= 0) {
            if (cluster[cluster[i]] >= 0) cluster[i] = cluster[cluster[i]];
            i = cluster[i];
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (cluster[a] > cluster[b]) std::swap(a, b);
        cluster[a] += cluster[b];
        cluster[b] = a;
    }

    double weight_change(int j, int b, int change) const {
        const auto& f = fields[j];
        const int index = f.sum[b] + g.levels[j].block_volume;
        return f.weight[index + change] - f.weight[index];
    }

    bool flip_coin(double delta) {
        const double p = delta >= 0 ? 1 / (1 + std::exp(-delta))
                                    : std::exp(delta) / (1 + std::exp(delta));
        return static_cast<double>(rng() >> 11) * 0x1p-53 < p;
    }

    void sample_cluster_sign(int r) {
        const int head = cluster_head[r];
        const int sign = spin[head];
        color[r] = sign;
        double delta = 0;
        for (int j = 1; j <= active; ++j) {
            auto& f = fields[j];
            f.used.clear();
            const auto& block = g.levels[j].block;
            for (int i = head; i >= 0; i = next[i]) {
                const int b = block[i];
                if (f.touched[b] != r) {
                    f.touched[b] = r;
                    f.hits[b] = 0;
                    f.used.push_back(b);
                }
                ++f.hits[b];
            }
            for (const int b : f.used) delta += weight_change(j, b, -2 * sign * f.hits[b]);
        }
        if (!flip_coin(delta)) return;
        color[r] = -sign;
        for (int j = 1; j <= active; ++j) {
            auto& f = fields[j];
            for (const int b : f.used) f.sum[b] -= 2 * sign * f.hits[b];
        }
    }
};

} // namespace

int main() {
    try {
        int side, stage, burn, batch_size, batches, aligned, mode;
        double beta, t;
        std::uint64_t seed;
        if (!(std::cin >> side >> beta >> stage >> t >> seed >> burn >> batch_size
                       >> batches >> aligned >> mode) ||
            stage < 1 || burn < 0 || batch_size < 1 || batches < 1 || mode < 0 || mode > 2) {
            throw std::runtime_error("expected geometry, action, seed and sample configuration");
        }
        std::vector<Potential> potentials(stage);
        for (auto& p : potentials) {
            if (!(std::cin >> p.d >> p.a >> p.u)) throw std::runtime_error("missing potential");
        }
        const Geometry geometry(side);
        Chain chain(geometry, beta, stage, t, potentials, seed, aligned != 0);
        for (int i = 0; i < burn; ++i) chain.sweep();
        std::cout << std::setprecision(17);
        for (int b = 0; b < batches; ++b) {
            std::vector<double> totals(geometry.depth() + 6);
            for (int i = 0; i < batch_size; ++i) {
                chain.sweep();
                chain.add_observation(totals, mode == 0, mode == 2);
            }
            for (std::size_t i = 0; i < totals.size(); ++i) {
                if (i > 0) std::cout << ' ';
                std::cout << totals[i] / batch_size;
            }
            std::cout << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

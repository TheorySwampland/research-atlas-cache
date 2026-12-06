#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

// Adapted from path-sampler.cpp, retaining its residual-bond and radial Gibbs updates.
namespace {

using Shape = std::array<double, 256>;
using Contrast = std::array<int, 3>;
constexpr int layer_two_volume = 64;
constexpr int layer_two_totals = layer_two_volume + 1;
using SecondShape = std::array<std::array<double, 2>, layer_two_totals>;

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
    explicit Geometry(int side) : side(side), volume(side * side * side), first_bit(volume) {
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
        const int half = side / 2;
        for (int x = 0; x < half; ++x) {
            for (int y = 0; y < half; ++y) {
                for (int z = 0; z < half; ++z) {
                    child_contrast.push_back({1 - 2 * (x & 1), 1 - 2 * (y & 1), 1 - 2 * (z & 1)});
                }
            }
        }

        constexpr std::array corners{0, 3, 5, 6};
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    const int first_offset = 4 * (x & 1) + 2 * (y & 1) + (z & 1);
                    first_bit[i] = 1u << first_offset;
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
    std::vector<unsigned int> first_bit;
    std::vector<Contrast> child_contrast;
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
          const std::vector<Potential>& potentials, const Shape& shape,
          const SecondShape& second_shape,
          std::uint64_t seed, bool aligned)
        : g(geometry), beta(beta), stage(stage), rng(seed),
          spin(g.volume), cluster(g.volume), cluster_head(g.volume),
          next(g.volume), root_of(g.volume), fields(stage + 1),
          residual_cutoff(g.depth() + 1), color(g.volume), shape(shape),
          first_masks(g.levels[1].block_count), flipped_bits(g.levels[1].block_count),
          second_shape(second_shape), second_contrast(g.levels[2].block_count),
          contrast_change(g.levels[2].block_count) {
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
        const double shape_coefficient = stage == 1 ? t : 1;
        for (std::size_t mask = 0; mask < shape.size(); ++mask) {
            if (!std::isfinite(shape[mask]) || shape[mask] != shape[mask ^ 255]) {
                throw std::runtime_error("shape must be finite and invariant under spin flip");
            }
            shape_weight[mask] = shape_coefficient * shape[mask];
        }
        const bool has_second_shape = std::any_of(second_shape.begin(), second_shape.end(),
            [](const auto& row) { return row[0] != 0 || row[1] != 0; });
        if (has_second_shape) {
            for (int index = 0; index < layer_two_totals; ++index) {
                const auto& row = second_shape[index];
                if (!std::isfinite(row[0]) || !std::isfinite(row[1]) ||
                    row != second_shape[layer_two_totals - 1 - index]) {
                    throw std::runtime_error("second shape must be finite and invariant under spin flip");
                }
            }
            second_coefficient = stage < 2 ? 0 : (stage == 2 ? t : 1);
        }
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
        refresh_first_masks();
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
        if (second_coefficient != 0) rebuild_contrast(fields[1].sum);
        for (int r = 0; r < g.volume; ++r) {
            if (cluster_head[r] >= 0) sample_cluster_sign(r);
        }
        for (int i = 0; i < g.volume; ++i) spin[i] = color[root_of[i]];

        // A whole-block reflection is admissible iff it cuts no occupied bond.
        // Child-to-parent order allows descendant sums to be discarded after use.
        // Every first block is flipped in full or remains fixed, so its shape weight cancels.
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
                const bool changes_second_shape = j == 1 && second_coefficient != 0;
                if (changes_second_shape) {
                    const int parent = g.levels[1].parent[b];
                    contrast_change[parent] = {};
                    add_contrast(contrast_change[parent], g.child_contrast[b], delta_s);
                    delta += second_change(parent, delta_s);
                }
                if (!flip_coin(delta)) continue;
                f.flips[b] = true;
                if (changes_second_shape) {
                    const int parent = g.levels[1].parent[b];
                    add_contrast(second_contrast[parent], contrast_change[parent], 1);
                }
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
            if (stage == 1) {
                // At t=0 this was an ordinary SW sweep. Rebuild masks in either case.
                refresh_first_masks();
                for (const unsigned int mask : first_masks) o += shape[mask];
            }
            if (stage == 2) {
                rebuild_contrast(observed_sums[1]);
                for (int b = 0; b < g.levels[2].block_count; ++b) {
                    o += second_potential(observed_sums[2][b], second_contrast[b]);
                }
            }
        }
        totals[depth] += c;
        totals[depth + 1] += f;
        totals[depth + 2] += v;
        totals[depth + 3] += o;
        totals[depth + 4] += c * o;
        totals[depth + 5] += f * o;
    }

    void add_layer_two_training(std::vector<double>& totals) {
        auto& first_sums = observed_sums[1];
        auto& second_sums = observed_sums[2];
        std::fill(first_sums.begin(), first_sums.end(), 0);
        std::fill(second_sums.begin(), second_sums.end(), 0);
        for (int i = 0; i < g.volume; ++i) first_sums[g.levels[1].block[i]] += spin[i];
        for (int b = 0; b < g.levels[1].block_count; ++b) {
            second_sums[g.levels[1].parent[b]] += first_sums[b];
        }
        rebuild_contrast(first_sums);
        for (int b = 0; b < g.levels[2].block_count; ++b) {
            const int index = (second_sums[b] + layer_two_volume) / 2;
            totals[2 * index] += 1;
            totals[2 * index + 1] += normalized_dipole(second_contrast[b]);
        }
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
    Shape shape;
    Shape shape_weight{};
    std::vector<unsigned int> first_masks;
    std::vector<unsigned int> flipped_bits;
    SecondShape second_shape;
    double second_coefficient = 0;
    std::vector<Contrast> second_contrast;
    std::vector<Contrast> contrast_change;

    static void add_contrast(Contrast& target, const Contrast& sign, int sum) {
        for (int axis = 0; axis < 3; ++axis) target[axis] += sign[axis] * sum;
    }

    static double normalized_dipole(const Contrast& contrast) {
        int square = 0;
        for (const int component : contrast) square += component * component;
        return square / 512.0;
    }

    void rebuild_contrast(const std::vector<int>& first_sums) {
        std::fill(second_contrast.begin(), second_contrast.end(), Contrast{});
        for (int b = 0; b < g.levels[1].block_count; ++b) {
            add_contrast(second_contrast[g.levels[1].parent[b]], g.child_contrast[b], first_sums[b]);
        }
    }

    double second_potential(int sum, const Contrast& contrast) const {
        const auto [gamma, log_normalizer] = second_shape[(sum + layer_two_volume) / 2];
        return gamma * normalized_dipole(contrast) - log_normalizer;
    }

    double second_change(int parent, int delta_sum) const {
        const int sum = fields[2].sum[parent];
        const Contrast& contrast = second_contrast[parent];
        Contrast changed = contrast;
        add_contrast(changed, contrast_change[parent], 1);
        return second_coefficient *
            (second_potential(sum + delta_sum, changed) - second_potential(sum, contrast));
    }

    void refresh_first_masks() {
        std::fill(first_masks.begin(), first_masks.end(), 0);
        const auto& block = g.levels[1].block;
        for (int i = 0; i < g.volume; ++i) {
            if (spin[i] > 0) first_masks[block[i]] |= g.first_bit[i];
        }
    }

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
                    if (j == 1) flipped_bits[b] = 0;
                }
                ++f.hits[b];
                if (j == 1) flipped_bits[b] |= g.first_bit[i];
            }
            for (const int b : f.used) delta += weight_change(j, b, -2 * sign * f.hits[b]);
        }
        for (const int b : fields[1].used) {
            const unsigned int mask = first_masks[b];
            delta += shape_weight[mask ^ flipped_bits[b]] - shape_weight[mask];
        }
        if (second_coefficient != 0) {
            const auto& second = fields[2];
            for (const int b : second.used) contrast_change[b] = {};
            for (const int b : fields[1].used) {
                const int delta_s = -2 * sign * fields[1].hits[b];
                add_contrast(contrast_change[g.levels[1].parent[b]], g.child_contrast[b], delta_s);
            }
            for (const int b : second.used) delta += second_change(b, -2 * sign * second.hits[b]);
        }
        if (!flip_coin(delta)) return;
        color[r] = -sign;
        for (const int b : fields[1].used) first_masks[b] ^= flipped_bits[b];
        if (second_coefficient != 0) {
            for (const int b : fields[2].used) add_contrast(second_contrast[b], contrast_change[b], 1);
        }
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
            stage < 1 || burn < 0 || batch_size < 1 || batches < 1 || mode < 0 || mode > 3) {
            throw std::runtime_error("expected geometry, action, seed and sample configuration");
        }
        std::vector<Potential> potentials(stage);
        for (auto& p : potentials) {
            if (!(std::cin >> p.d >> p.a >> p.u)) throw std::runtime_error("missing potential");
        }
        Shape shape{};
        for (double& value : shape) {
            if (!(std::cin >> value)) throw std::runtime_error("missing first-cell shape table");
        }
        SecondShape second_shape{};
        if (std::cin >> second_shape.front()[0]) {
            if (!(std::cin >> second_shape.front()[1])) throw std::runtime_error("missing second-cell normalization");
            for (std::size_t i = 1; i < second_shape.size(); ++i) {
                if (!(std::cin >> second_shape[i][0] >> second_shape[i][1])) {
                    throw std::runtime_error("missing second-cell shape table");
                }
            }
        }
        const Geometry geometry(side);
        Chain chain(geometry, beta, stage, t, potentials, shape, second_shape, seed, aligned != 0);
        for (int i = 0; i < burn; ++i) chain.sweep();
        std::cout << std::setprecision(17);
        for (int b = 0; b < batches; ++b) {
            std::vector<double> totals(mode == 3 ? 2 * layer_two_totals : geometry.depth() + 6);
            for (int i = 0; i < batch_size; ++i) {
                chain.sweep();
                if (mode == 3) {
                    chain.add_layer_two_training(totals);
                } else {
                    chain.add_observation(totals, mode == 0, mode == 2);
                }
            }
            for (std::size_t i = 0; i < totals.size(); ++i) {
                if (i > 0) std::cout << ' ';
                std::cout << (mode == 3 ? totals[i] : totals[i] / batch_size);
            }
            std::cout << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

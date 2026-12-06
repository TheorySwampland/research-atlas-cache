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
          const std::vector<Potential>& potentials, std::uint64_t seed, bool aligned,
          double b, double native_variance, bool slabs_enabled)
        : g(geometry), beta(beta), stage(stage), b_over_variance(b / native_variance),
          inverse_variance(1 / native_variance), rng(seed),
          spin(g.volume), cluster(g.volume), cluster_head(g.volume),
          next(g.volume), root_of(g.volume), fields(stage + 1),
          residual_cutoff(g.depth() + 1), color(g.volume), neighboring(g.volume),
          observed_sum(g.levels.at(stage).block_count) {
        if (!(beta >= 0) || !(t >= 0 && t <= 1) || stage < 1 || stage > g.depth()
            || !std::isfinite(b) || !(native_variance > 0)) {
            throw std::runtime_error("invalid sampler parameters");
        }
        std::vector<double> coupling_by_level(g.depth() + 1);
        for (int j = 1; j <= g.depth(); ++j) {
            const double coupling = j > stage ? beta : (j == stage ? (1 - t) * beta : 0);
            coupling_by_level[j] = coupling;
            residual_cutoff[j] = static_cast<std::uint64_t>(-std::expm1(-2 * coupling) * 0x1p53);
            if (coupling == 0) continue;
            for (const auto [a, b] : g.levels[j].edges) {
                neighboring[a].emplace_back(b, coupling);
                neighboring[b].emplace_back(a, coupling);
            }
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
        if (slabs_enabled && b_over_variance < 0) build_slabs(coupling_by_level);
        for (int& s : spin) s = aligned || (rng() >> 63) ? 1 : -1;
    }

    void sweep() {
        if (b_over_variance < 0) exchange_spins();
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

        if (active == 0 && b_over_variance == 0) {
            for (int i = 0; i < g.volume; ++i) {
                if (cluster[i] < 0) color[i] = (rng() >> 63) ? 1 : -1;
            }
            for (int i = 0; i < g.volume; ++i) spin[i] = color[root(i)];
            return;
        }

        std::fill(cluster_head.begin(), cluster_head.end(), -1);
        global_sum = 0;
        for (int j = 1; j <= active; ++j) {
            std::fill(fields[j].touched.begin(), fields[j].touched.end(), -1);
            std::fill(fields[j].sum.begin(), fields[j].sum.end(), 0);
        }
        for (int i = 0; i < g.volume; ++i) {
            const int r = root(i);
            root_of[i] = r;
            next[i] = cluster_head[r];
            cluster_head[r] = i;
            global_sum += spin[i];
            for (int j = 1; j <= active; ++j) {
                fields[j].sum[g.levels[j].block[i]] += spin[i];
            }
        }
        for (int r = 0; r < g.volume; ++r) {
            if (cluster_head[r] >= 0) sample_cluster_sign(r);
        }
        for (int i = 0; i < g.volume; ++i) spin[i] = color[root_of[i]];
        if (active == 0) return;

        // A whole-block reflection is admissible iff it cuts no occupied bond.
        // Child-to-parent order allows descendant sums to be discarded after use.
        for (int j = 1; j <= active; ++j) {
            auto& f = fields[j];
            f.flips.assign(f.sum.size(), false);
            for (int b = 0; b < g.levels[j].block_count; ++b) {
                if (f.forbidden[b]) continue;
                const int delta_s = -2 * f.sum[b];
                int ancestor = b;
                double delta = global_change(delta_s);
                for (int k = j + 1; k <= active; ++k) {
                    ancestor = g.levels[k - 1].parent[ancestor];
                    delta += weight_change(k, ancestor, delta_s);
                }
                if (!flip_coin(delta)) continue;
                f.flips[b] = true;
                global_sum += delta_s;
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

    void add_observation(std::vector<double>& totals, bool training) {
        const auto& level = g.levels[stage];
        std::fill(observed_sum.begin(), observed_sum.end(), 0);
        int sum = 0;
        for (int i = 0; i < g.volume; ++i) {
            observed_sum[level.block[i]] += spin[i];
            sum += spin[i];
        }
        const double z = inverse_variance * sum * sum;
        int e = 0;
        for (const auto [a, b] : level.edges) e += spin[a] * spin[b];
        double o = -beta * e;
        for (const int s : observed_sum) o += fields[stage].potential[s + level.block_volume];
        totals[0] += z;
        totals[1] += z * z;
        totals[2] += o;
        totals[3] += z * o;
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
        totals[4] += c;
        totals[5] += f;
        totals[6] += v;
        totals[7] += c * o;
        totals[8] += f * o;
        totals[9] += c * z;
        totals[10] += f * z;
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

    struct Slab {
        int level;
        std::vector<int> sites;
        struct Boundary {
            int a;
            int b;
            double coupling;
        };
        std::vector<Boundary> boundary;
    };

    const Geometry& g;
    double beta;
    int stage;
    double b_over_variance;
    double inverse_variance;
    std::mt19937_64 rng;
    int active;
    int global_sum;
    std::vector<int> spin;
    std::vector<int> cluster;
    std::vector<int> cluster_head;
    std::vector<int> next;
    std::vector<int> root_of;
    std::vector<Field> fields;
    std::vector<std::uint64_t> residual_cutoff;
    std::vector<int> color;
    std::vector<std::vector<std::pair<int, double>>> neighboring;
    std::vector<int> observed_sum;
    std::vector<Slab> slabs;
    std::vector<std::vector<int>> slab_magnetization;

    double global_change(int change) const {
        return (b_over_variance * change) * (2 * global_sum + change);
    }

    void build_slabs(const std::vector<double>& coupling) {
        slab_magnetization.resize(active + 1);
        for (int j = 1; j <= active; ++j) {
            slab_magnetization[j].resize(g.levels[j].block_count);
        }
        for (int stride : {1, g.side, g.side * g.side}) {
            for (int k = 0; k <= std::min(active, g.depth() - 1); ++k) {
                const int width = 1 << k;
                for (int start = 0; start < g.side; start += width) {
                    Slab slab{k, {}, {}};
                    const auto contains = [&](int i) {
                        const int coordinate = (i / stride) % g.side;
                        return coordinate >= start && coordinate < start + width;
                    };
                    for (int i = 0; i < g.volume; ++i) {
                        if (contains(i)) slab.sites.push_back(i);
                    }
                    for (int j = stage; j <= g.depth(); ++j) {
                        if (coupling[j] == 0) continue;
                        for (const auto [a, b] : g.levels[j].edges) {
                            if (contains(a) != contains(b)) slab.boundary.push_back({a, b, coupling[j]});
                        }
                    }
                    slabs.push_back(std::move(slab));
                }
            }
        }
    }

    void reflect_slab() {
        const Slab& slab = slabs[std::uniform_int_distribution<std::size_t>(0, slabs.size()-1)(rng)];
        double delta = 0;
        int sum = 0;
        for (const auto [a, b, coupling] : slab.boundary) delta -= 2*coupling*spin[a]*spin[b];
        for (const int s : spin) sum += s;
        global_sum = sum;
        int altered = 0;
        for (const int i : slab.sites) altered += spin[i];
        delta += global_change(-2 * altered);
        for (int j = slab.level + 1; j <= active; ++j) {
            auto& sums = slab_magnetization[j];
            std::fill(sums.begin(), sums.end(), 0);
            const auto& block = g.levels[j].block;
            for (const int i : slab.sites) sums[block[i]] += spin[i];
            for (int b = 0; b < g.levels[j].block_count; ++b) {
                if (sums[b] != 0) delta += weight_change(j, b, -2 * sums[b]);
            }
        }
        if (!flip_coin(delta)) return;
        for (const int i : slab.sites) {
            for (int j = 1; j <= active; ++j) fields[j].sum[g.levels[j].block[i]] -= 2 * spin[i];
            spin[i] = -spin[i];
        }
    }

    void exchange_spins() {
        for (int j = 1; j <= active; ++j) {
            auto& sums = fields[j].sum;
            std::fill(sums.begin(), sums.end(), 0);
            for (int i = 0; i < g.volume; ++i) sums[g.levels[j].block[i]] += spin[i];
        }
        if (!slabs.empty()) reflect_slab();
        // A uniformly chosen swap of two opposite spins preserves global S.
        for (int trial = 0; trial < g.volume / 2; ++trial) {
            const int a = rng() & (g.volume - 1);
            const int b = rng() & (g.volume - 1);
            const int s = spin[a];
            if (s == spin[b]) continue;
            double change = 0;
            for (const auto [neighbor, coupling] : neighboring[a]) {
                if (neighbor != b) change -= 2 * s * coupling * spin[neighbor];
            }
            for (const auto [neighbor, coupling] : neighboring[b]) {
                if (neighbor != a) change += 2 * s * coupling * spin[neighbor];
            }
            for (int j = 1; j <= active; ++j) {
                const auto& block = g.levels[j].block;
                if (block[a] == block[b]) continue;
                change += weight_change(j, block[a], -2 * s);
                change += weight_change(j, block[b], 2 * s);
            }
            if (!flip_coin(change)) continue;
            std::swap(spin[a], spin[b]);
            for (int j = 1; j <= active; ++j) {
                const auto& block = g.levels[j].block;
                fields[j].sum[block[a]] -= 2 * s;
                fields[j].sum[block[b]] += 2 * s;
            }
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
        const int change = 2 * sign * cluster[r];
        double delta = global_change(change);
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
        global_sum += change;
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
        double beta, t, global_b, native_variance;
        std::uint64_t seed;
        if (!(std::cin >> side >> beta >> stage >> t >> global_b >> native_variance >> seed >> burn >> batch_size
                       >> batches >> aligned >> mode) ||
            stage < 1 || burn < 0 || batch_size < 1 || batches < 1 || mode < 0 || mode > 1) {
            throw std::runtime_error("expected geometry, action, seed and sample configuration");
        }
        std::vector<Potential> potentials(stage);
        for (auto& p : potentials) {
            if (!(std::cin >> p.d >> p.a >> p.u)) throw std::runtime_error("missing potential");
        }
        int slabs_enabled = 0;
        std::cin >> slabs_enabled;
        const Geometry geometry(side);
        Chain chain(geometry, beta, stage, t, potentials, seed, aligned != 0,
                    global_b, native_variance, slabs_enabled != 0);
        for (int i = 0; i < burn; ++i) chain.sweep();
        std::cout << std::setprecision(17);
        for (int b = 0; b < batches; ++b) {
            std::vector<double> totals(11);
            for (int i = 0; i < batch_size; ++i) {
                chain.sweep();
                chain.add_observation(totals, mode == 0);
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

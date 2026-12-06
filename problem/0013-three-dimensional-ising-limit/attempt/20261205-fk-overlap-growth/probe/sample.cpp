#include <algorithm>
#include <atomic>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <numbers>
#include <random>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>
#include <utility>
#include <vector>

namespace {

constexpr double beta = 0.221654626;

struct Edge {
    int a;
    int b;
};

struct Level {
    std::size_t seam_size;
    std::vector<Edge> edges;
};

std::vector<Level> make_levels(int side) {
    const auto site = [side](int x, int y, int z) {
        return (x * side + y) * side + z;
    };
    std::vector<Level> levels;
    for (int width = 2; width <= side; width *= 2) {
        Level level{3 * std::size_t(width) * width, {}};
        const auto blocks_per_axis = std::size_t(side / width);
        level.edges.reserve(level.seam_size * blocks_per_axis
                            * blocks_per_axis * blocks_per_axis);
        const int m = width / 2 - 1;
        for (int x = 0; x < side; x += width) {
            for (int y = 0; y < side; y += width) {
                for (int z = 0; z < side; z += width) {
                    for (int i = 0; i < width; ++i) {
                        for (int j = 0; j < width; ++j) {
                            level.edges.push_back({site(x + m, y + i, z + j),
                                                   site(x + m + 1, y + i, z + j)});
                            level.edges.push_back({site(x + i, y + m, z + j),
                                                   site(x + i, y + m + 1, z + j)});
                            level.edges.push_back({site(x + i, y + j, z + m),
                                                   site(x + i, y + j, z + m + 1)});
                        }
                    }
                }
            }
        }
        levels.push_back(std::move(level));
    }
    return levels;
}

class Partition {
public:
    explicit Partition(int n) : parent_(n, -1) {}

    void reset() {
        std::fill(parent_.begin(), parent_.end(), -1);
    }

    int root(int v) {
        while (parent_[v] >= 0) {
            const int next = parent_[v];
            if (parent_[next] >= 0) {
                parent_[v] = parent_[next];
            }
            v = parent_[v];
        }
        return v;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) {
            return;
        }
        if (parent_[a] > parent_[b]) {
            std::swap(a, b);
        }
        parent_[a] += parent_[b];
        parent_[b] = a;
    }

private:
    std::vector<int> parent_;
};

std::uint64_t pack(int a, int b) {
    return (std::uint64_t(a) << 32) | std::uint32_t(b);
}

struct Witness {
    std::uint64_t bundle;
    double uniform;
};

std::vector<double> edge_thresholds(std::size_t max_bundle_size) {
    std::vector<double> thresholds(max_bundle_size + 1);
    thresholds[1] = std::tanh(beta);
    for (std::size_t k = 2; k <= max_bundle_size; ++k) {
        // 1 - tanh(x) = exp(-x) / cosh(x), evaluated without cancellation.
        const double x = double(k) * beta;
        const double log_cosh = x + std::log1p(std::exp(-2 * x)) - std::numbers::ln2;
        thresholds[k] = -std::expm1(-beta - log_cosh / double(k));
    }
    return thresholds;
}

void join_open_bundles(Partition& grouped, std::vector<Witness>& witnesses,
                       const std::vector<double>& thresholds) {
    std::sort(witnesses.begin(), witnesses.end(), [](const Witness& a, const Witness& b) {
        return a.bundle < b.bundle;
    });
    for (std::size_t first = 0; first < witnesses.size();) {
        const auto bundle = witnesses[first].bundle;
        double minimum = witnesses[first].uniform;
        std::size_t end = first + 1;
        while (end < witnesses.size() && witnesses[end].bundle == bundle) {
            minimum = std::min(minimum, witnesses[end].uniform);
            ++end;
        }
        if (minimum < thresholds[end - first]) {
            grouped.join(int(bundle >> 32), int(std::uint32_t(bundle)));
        }
        first = end;
    }
}

class Replica {
public:
    Replica(int sites, std::size_t max_seam_size)
        : grouped(sites), iid(sites) {
        witnesses_.reserve(max_seam_size);
        iid_open_.reserve(max_seam_size);
    }

    void reset(std::uint64_t seed) {
        grouped.reset();
        iid.reset();
        random_.seed(seed);
    }

    void advance(const Level& level, const std::vector<double>& thresholds) {
        for (std::size_t start = 0; start < level.edges.size(); start += level.seam_size) {
            witnesses_.clear();
            iid_open_.clear();
            for (std::size_t i = start; i < start + level.seam_size; ++i) {
                const auto edge = level.edges[i];
                const double uniform = double(random_() >> 11) * 0x1.0p-53;
                const auto a = grouped.root(edge.a);
                const auto b = grouped.root(edge.b);
                witnesses_.push_back({pack(std::min(a, b), std::max(a, b)), uniform});

                // A frozen iid bundle is open exactly when any witness is open.
                if (uniform < thresholds[1]) {
                    iid_open_.push_back({iid.root(edge.a), iid.root(edge.b)});
                }
            }
            join_open_bundles(grouped, witnesses_, thresholds);
            for (const auto& pair : iid_open_) {
                iid.join(pair.a, pair.b);
            }
        }
    }

    Partition grouped;
    Partition iid;

private:
    std::mt19937_64 random_;
    std::vector<Witness> witnesses_;
    std::vector<Edge> iid_open_;
};

std::uint64_t mix(std::uint64_t x) {
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

class Overlap {
public:
    explicit Overlap(int n)
        : sites_(n), keys_(std::bit_ceil(2 * std::size_t(n))), counts_(keys_.size()) {}

    std::uint64_t count(Partition& a, Partition& b) {
        std::fill(keys_.begin(), keys_.end(), 0);
        std::uint64_t total = 0;
        const auto mask = keys_.size() - 1;
        for (int site = 0; site < sites_; ++site) {
            const auto key = pack(a.root(site), b.root(site)) + 1;
            auto slot = mix(key) & mask;
            while (keys_[slot] && keys_[slot] != key) {
                slot = (slot + 1) & mask;
            }
            if (!keys_[slot]) {
                keys_[slot] = key;
                counts_[slot] = 0;
            }
            total += 2 * std::uint64_t(counts_[slot]++) + 1;
        }
        return total;
    }

private:
    int sites_;
    std::vector<std::uint64_t> keys_;
    std::vector<int> counts_;
};

void require(bool condition, const char* message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}

double exact_overlap(int n, const std::vector<Edge>& edges, double p) {
    std::vector<double> connected(std::size_t(n) * n);
    for (unsigned mask = 0; mask < (1U << edges.size()); ++mask) {
        Partition partition(n);
        double weight = 1;
        for (std::size_t i = 0; i < edges.size(); ++i) {
            if (mask & (1U << i)) {
                partition.join(edges[i].a, edges[i].b);
                weight *= p;
            } else {
                weight *= 1 - p;
            }
        }
        for (int a = 0; a < n; ++a) {
            for (int b = 0; b < n; ++b) {
                if (partition.root(a) == partition.root(b)) {
                    connected[a * n + b] += weight;
                }
            }
        }
    }
    double total = 0;
    for (const double cell : connected) {
        total += cell * cell;
    }
    return total / n;
}

void check() {
    const auto thresholds = edge_thresholds(3 * 64 * 64);
    const double p = thresholds[1];
    require(std::is_sorted(thresholds.begin(), thresholds.end()), "threshold order");
    require(std::abs(1 - std::pow(1 - thresholds[2], 2) - std::tanh(2 * beta)) < 1e-15,
            "parallel bundle probability");

    Partition a(4), b(4);
    a.join(0, 1);
    a.join(0, 2);
    b.join(0, 1);
    b.join(2, 3);
    Overlap overlap(4);
    std::uint64_t direct = 0;
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            direct += (a.root(i) == a.root(j) && b.root(i) == b.root(j));
        }
    }
    require(overlap.count(a, b) == direct && direct == 6, "overlap identity");

    Partition bundle(4);
    bundle.join(0, 1);
    bundle.join(2, 3);
    const auto pair = pack(bundle.root(0), bundle.root(2));
    std::vector<Witness> parallel{{pair, (p + thresholds[2]) / 2}, {pair, 0.9}};
    join_open_bundles(bundle, parallel, thresholds);
    require(bundle.root(0) == bundle.root(3), "open parallel pair");
    require(parallel[0].uniform > p && parallel[1].uniform > p, "closed iid pair");

    Partition frozen(3);
    const double above_p = (p + thresholds[2]) / 2;
    std::vector<Witness> triangle{{pack(0, 1), 0.0},
                                  {pack(0, 2), above_p}, {pack(1, 2), above_p}};
    join_open_bundles(frozen, triangle, thresholds);
    require(frozen.root(0) == frozen.root(1) && frozen.root(0) != frozen.root(2),
            "bundles must retain frozen endpoints");

    for (const int side : {2, 4, 8}) {
        auto levels = make_levels(side);
        std::vector<std::uint64_t> edges;
        int width = 2;
        for (const auto& level : levels) {
            for (const auto [i, j] : level.edges) {
                const int a[3]{i / (side * side), (i / side) % side, i % side};
                const int b[3]{j / (side * side), (j / side) % side, j % side};
                int distance = 0;
                bool same_child = true;
                for (int axis = 0; axis < 3; ++axis) {
                    require(a[axis] / width == b[axis] / width, "different parents");
                    same_child &= a[axis] / (width / 2) == b[axis] / (width / 2);
                    distance += std::abs(a[axis] - b[axis]);
                }
                require(distance == 1 && !same_child, "cross-child nearest-neighbor seam");
                edges.push_back(pack(i, j));
            }
            width *= 2;
        }
        std::sort(edges.begin(), edges.end());
        require(edges.size() == std::size_t(3 * side * side * (side - 1)), "edge count");
        require(std::adjacent_find(edges.begin(), edges.end()) == edges.end(), "duplicate edge");
    }

    const double forest = exact_overlap(4, {{0, 1}, {1, 2}, {2, 3}}, p);
    const double p_squared = p * p;
    const double forest_formula = 1 + (3 * p_squared + 2 * p_squared * p_squared
                                      + p_squared * p_squared * p_squared) / 2;
    require(std::abs(forest - forest_formula) < 1e-14, "forest enumeration");
    const double cube = exact_overlap(8, make_levels(2).front().edges, p);
    std::cout << std::setprecision(16)
              << "p=" << p << " edge_threshold_2=" << thresholds[2]
              << " forest_u=" << forest << " cube_u1=" << cube << '\n';
}

struct Scores {
    std::uint64_t grouped;
    std::uint64_t iid;
};

void sample(int side, std::size_t count, std::uint64_t seed, int workers) {
    const auto levels = make_levels(side);
    const auto max_seam_size = levels.back().seam_size;
    const auto thresholds = edge_thresholds(max_seam_size);
    const int sites = side * side * side;
    std::vector<Scores> output(count * levels.size());
    std::atomic<std::size_t> next{0};
    std::vector<std::jthread> threads;
    for (int w = 0; w < workers; ++w) {
        threads.emplace_back([&] {
            Replica first(sites, max_seam_size), second(sites, max_seam_size);
            Overlap overlap(sites);
            for (;;) {
                const auto i = next.fetch_add(1, std::memory_order_relaxed);
                if (i >= count) {
                    break;
                }
                first.reset(mix(seed + 2 * i));
                second.reset(mix(seed + 2 * i + 1));
                for (std::size_t j = 0; j < levels.size(); ++j) {
                    first.advance(levels[j], thresholds);
                    second.advance(levels[j], thresholds);
                    const auto grouped = overlap.count(first.grouped, second.grouped);
                    const auto iid = overlap.count(first.iid, second.iid);
                    require(grouped >= iid && (j != 0 || grouped == iid), "coupling order");
                    output[i * levels.size() + j] = {grouped, iid};
                }
            }
        });
    }
    threads.clear();

    std::cout << "L,seed,sample,level,T_grouped,T_iid\n";
    for (std::size_t i = 0; i < count; ++i) {
        for (std::size_t j = 0; j < levels.size(); ++j) {
            const auto [grouped, iid] = output[i * levels.size() + j];
            std::cout << side << ',' << seed << ',' << i << ',' << j + 1 << ','
                      << grouped << ',' << iid << '\n';
        }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--check") {
            check();
        } else if (argc == 5) {
            const int side = std::stoi(argv[1]);
            const auto count = std::stoull(argv[2]);
            const auto seed = std::stoull(argv[3]);
            const int workers = std::stoi(argv[4]);
            require(side >= 2 && side <= 512 && std::has_single_bit(unsigned(side)),
                    "L must be a power of two between 2 and 512");
            require(count > 1 && workers > 0, "require at least two samples and one worker");
            sample(side, count, seed, workers);
        } else {
            std::cerr << "usage: sample --check | <L> <samples> <seed> <workers>\n";
            return 1;
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

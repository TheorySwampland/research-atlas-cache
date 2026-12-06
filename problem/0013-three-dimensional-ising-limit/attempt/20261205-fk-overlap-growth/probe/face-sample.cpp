#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <span>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>
#include <vector>

namespace {

constexpr double beta = 0.221654626;
const double t = std::tanh(beta);
const double face_factor = t / ((1 + t) * (1 + t));
const double bond_p = -std::expm1(-2 * beta);
const auto bond_threshold = std::uint64_t(std::ldexp(bond_p, 64));

struct Edge {
    int a;
    int b;
};

class Partition {
public:
    explicit Partition(int n) : parent_(n, -1) {}

    void reset() {
        std::fill(parent_.begin(), parent_.end(), -1);
    }

    bool is_root(int i) const {
        return parent_[i] < 0;
    }

    int root(int i) {
        while (!is_root(i)) {
            const int next = parent_[i];
            if (!is_root(next)) {
                parent_[i] = parent_[next];
            }
            i = next;
        }
        return i;
    }

    void join(Edge e) {
        int a = root(e.a);
        int b = root(e.b);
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

struct Box {
    int sites;
    std::vector<Edge> internal;
    std::vector<Edge> seam;
    std::vector<int> window;
};

Box make_box(int side) {
    const int area = side * side;
    Box box{2 * side * area, {}, {}, {}};
    box.internal.reserve(6 * area * (side - 1));
    box.seam.reserve(area);
    const int window_width = side / 2;
    const int first = (side - window_width) / 2;
    for (int x = 0; x < 2 * side; ++x) {
        for (int y = 0; y < side; ++y) {
            for (int z = 0; z < side; ++z) {
                const int i = x * area + y * side + z;
                if (x == side - 1) {
                    if (y >= first && y < first + window_width &&
                        z >= first && z < first + window_width) {
                        box.window.push_back(int(box.seam.size()));
                    }
                    box.seam.push_back({i, i + area});
                } else if (x + 1 < 2 * side) {
                    box.internal.push_back({i, i + area});
                }
                if (y + 1 < side) {
                    box.internal.push_back({i, i + side});
                }
                if (z + 1 < side) {
                    box.internal.push_back({i, i + 1});
                }
            }
        }
    }
    return box;
}

struct Totals {
    std::uint64_t common = 0;
    std::uint64_t face = 0;

    Totals& operator+=(Totals value) {
        common += value.common;
        face += value.face;
        return *this;
    }
};

class Measure {
public:
    Measure(int sites, std::size_t window)
        : face_counts_(sites), face_roots_(window) {
        root_pairs_.reserve(window);
    }

    Totals observe(Partition& clusters, std::span<const Edge> seam,
                   std::span<const int> window, std::span<const std::uint8_t> open) {
        // The partition still contains only bonds within the two half boxes.
        root_pairs_.clear();
        for (const int i : window) {
            if (open[i]) {
                root_pairs_.push_back((std::uint64_t(clusters.root(seam[i].a)) << 32) |
                                      std::uint32_t(clusters.root(seam[i].b)));
            }
        }
        std::sort(root_pairs_.begin(), root_pairs_.end());
        std::uint64_t common = 0;
        for (std::size_t first = 0; first < root_pairs_.size();) {
            std::size_t end = first + 1;
            while (end < root_pairs_.size() && root_pairs_[first] == root_pairs_[end]) {
                ++end;
            }
            const auto n = std::uint64_t(end - first);
            common += n * (n - 1);
            first = end;
        }
        for (std::size_t i = 0; i < seam.size(); ++i) {
            if (open[i]) {
                clusters.join(seam[i]);
            }
        }

        // Count ordered pairs of endpoints in a full cluster, omitting pairs
        // whose endpoints represent the same central-window position.
        std::uint64_t face = 0;
        std::uint64_t same_position = 0;
        for (std::size_t j = 0; j < window.size(); ++j) {
            const Edge edge = seam[window[j]];
            const int a = clusters.root(edge.a);
            const int b = clusters.root(edge.b);
            face_roots_[j] = {a, b};
            face += 2 * std::uint64_t(face_counts_[a]++);
            face += 2 * std::uint64_t(face_counts_[b]++);
            same_position += (a == b);
        }
        for (const Edge pair : face_roots_) {
            face_counts_[pair.a] = 0;
            face_counts_[pair.b] = 0;
        }
        return {common, face - 2 * same_position};
    }

private:
    std::vector<int> face_counts_;
    std::vector<Edge> face_roots_;
    std::vector<std::uint64_t> root_pairs_;
};

class Chain {
public:
    Chain(const Box& box, std::uint64_t seed, bool cold)
        : box_(box), random_(seed), clusters_(box.sites),
          spins_(box.sites, 1), open_(box.seam.size()),
          measure_(box.sites, box.window.size()) {
        if (!cold) {
            for (auto& spin : spins_) {
                spin = random_() >> 63;
            }
        }
    }

    Totals sweep(bool observe) {
        clusters_.reset();
        for (const Edge edge : box_.internal) {
            if (opens(edge)) {
                clusters_.join(edge);
            }
        }
        for (std::size_t i = 0; i < box_.seam.size(); ++i) {
            open_[i] = opens(box_.seam[i]);
        }
        Totals totals;
        if (observe) {
            totals = measure_.observe(clusters_, box_.seam, box_.window, open_);
        } else {
            for (std::size_t i = 0; i < box_.seam.size(); ++i) {
                if (open_[i]) {
                    clusters_.join(box_.seam[i]);
                }
            }
        }
        for (int i = 0; i < box_.sites; ++i) {
            if (clusters_.is_root(i)) {
                spins_[i] = random_() >> 63;
            }
        }
        for (int i = 0; i < box_.sites; ++i) {
            spins_[i] = spins_[clusters_.root(i)];
        }
        return totals;
    }

private:
    bool opens(Edge edge) {
        return spins_[edge.a] == spins_[edge.b] && random_() < bond_threshold;
    }

    const Box& box_;
    std::mt19937_64 random_;
    Partition clusters_;
    std::vector<std::uint8_t> spins_;
    std::vector<std::uint8_t> open_;
    Measure measure_;
};

void require(bool condition, const char* message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}

void check() {
    const auto box = make_box(4);
    require(box.sites == 128 && box.internal.size() == 288 &&
            box.seam.size() == 16 && box.window == std::vector{5, 6, 9, 10},
            "box geometry");
    for (const Edge edge : box.internal) {
        require(edge.a / 64 == edge.b / 64, "seam edge in internal graph");
    }

    const std::array<Edge, 2> internal{{{0, 1}, {2, 3}}};
    const std::array<Edge, 2> seam{{{0, 2}, {1, 3}}};
    const std::array<int, 2> window{0, 1};
    Measure measure(4, 2);
    double mass = 0;
    double fc = 0;
    double fn = 0;
    for (unsigned mask = 0; mask < 16; ++mask) {
        Partition partition(4);
        for (unsigned i = 0; i < 2; ++i) {
            if (mask & (1U << i)) {
                partition.join(internal[i]);
            }
        }
        const std::array<std::uint8_t, 2> open{bool(mask & 4), bool(mask & 8)};
        const auto totals = measure.observe(partition, seam, window, open);
        require(totals.common == (mask == 15 ? 2 : 0), "exact four-cycle common pair");
        std::uint64_t direct = 0;
        for (const int left : {0, 2}) {
            for (const int right : {1, 3}) {
                direct += 2 * (partition.root(left) == partition.root(right));
            }
        }
        require(totals.face == direct, "off-diagonal ordered endpoint count");
        int components = 0;
        for (int i = 0; i < 4; ++i) {
            components += partition.is_root(i);
        }
        const int edges = std::popcount(mask);
        const double weight = std::ldexp(std::pow(bond_p, edges) *
                                         std::pow(1 - bond_p, 4 - edges), components);
        mass += weight;
        fc += weight * totals.common / 2;
        fn += weight * totals.face * face_factor / 2;
    }

    const double seam_k = std::atanh(std::sqrt(t));
    const std::array<Edge, 4> split{{{0, 4}, {4, 2}, {1, 5}, {5, 3}}};
    double z = 0;
    double midpoint_n = 0;
    for (unsigned mask = 0; mask < 64; ++mask) {
        const auto product = [mask](Edge e) {
            return ((mask >> e.a) ^ (mask >> e.b)) & 1 ? -1 : 1;
        };
        double exponent = 0;
        for (const Edge e : internal) {
            exponent += beta * product(e);
        }
        for (const Edge e : split) {
            exponent += seam_k * product(e);
        }
        const double weight = std::exp(exponent);
        z += weight;
        midpoint_n += weight * product({4, 5});
    }
    const double fk_c = fc / mass;
    const double fk_n = fn / mass;
    const double p4 = std::pow(bond_p, 4);
    const double exact_c = 2 * p4 / (std::pow(2 - bond_p, 4) + p4);
    require(std::abs(fk_c - exact_c) < 1e-14, "four-cycle FK normalization");
    require(std::abs(fk_n - midpoint_n / z) < 1e-14, "subdivided-seam identity");
    std::cout << std::setprecision(16) << "p=" << bond_p << " face_factor=" << face_factor
              << " cycle_EC=" << (1 + fk_c) << " cycle_EN=" << (1 + fk_n) << '\n';
}

void run_chains(int side, int burn, int draws, int batch,
                const std::vector<std::uint64_t>& seeds) {
    const auto box = make_box(side);
    std::vector<std::vector<Totals>> batches(seeds.size(), std::vector<Totals>(draws / batch));
    std::vector<std::jthread> workers;
    for (std::size_t j = 0; j < seeds.size(); ++j) {
        workers.emplace_back([&, j] {
            Chain chain(box, seeds[j], j % 2 == 0);
            for (int i = 0; i < burn; ++i) {
                chain.sweep(false);
            }
            for (auto& totals : batches[j]) {
                for (int i = 0; i < batch; ++i) {
                    totals += chain.sweep(true);
                }
            }
        });
    }
    workers.clear();
    std::cout << "L,burn,batch,seed,start,index,common_pairs,face_pairs\n";
    for (std::size_t j = 0; j < seeds.size(); ++j) {
        for (std::size_t i = 0; i < batches[j].size(); ++i) {
            const auto totals = batches[j][i];
            const auto start = j % 2 == 0 ? "cold" : "hot";
            std::cout << side << ',' << burn << ',' << batch << ',' << seeds[j] << ','
                      << start << ',' << i << ',' << totals.common << ',' << totals.face << '\n';
        }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--check") {
            check();
            return 0;
        }
        if (argc < 6) {
            std::cerr << "usage: face-sample --check | <L> <burn> <draws> <batch> <seed> [<seed> ...]\n";
            return 1;
        }
        const int side = std::stoi(argv[1]);
        const int burn = std::stoi(argv[2]);
        const int draws = std::stoi(argv[3]);
        const int batch = std::stoi(argv[4]);
        require(side >= 2 && side <= 256 && side % 2 == 0, "L must be an even integer from 2 to 256");
        require(burn >= 0 && draws > 0 && batch > 0 && draws % batch == 0,
                "require nonnegative burn and positive draws divisible by batch");
        std::vector<std::uint64_t> seeds;
        for (int i = 5; i < argc; ++i) {
            const auto seed = std::stoull(argv[i]);
            require(std::find(seeds.begin(), seeds.end(), seed) == seeds.end(), "seed must be unique");
            seeds.push_back(seed);
        }
        run_chains(side, burn, draws, batch, seeds);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr std::array levels{4, 8, 16, 32};

struct Arc {
    int to = -1;
    int edge = -1;
};

class Lattice {
public:
    Lattice(int side, bool periodic) : graph(side, periodic), arc(graph.n) {
        const std::array stride{side * side, side, 1};
        int edge = 0;
        for (int from = 0; from < graph.n; ++from) {
            for (int axis = 0; axis < 3; ++axis) {
                const int coordinate = from / stride[axis] % side;
                if (coordinate == side - 1 && !periodic) continue;
                const int to = from + (coordinate == side - 1 ? 1 - side : 1) * stride[axis];
                if (graph.edges.at(edge) != Edge{from, to}) {
                    throw std::runtime_error("lattice edge order mismatch");
                }
                arc[from][2 * axis] = {to, edge};
                arc[to][2 * axis + 1] = {from, edge};
                ++edge;
            }
        }
    }

    const Graph graph;
    std::vector<std::array<Arc, 6>> arc;
};

struct Reading {
    int hit = 0;
    int observed = 0;
    int parity_hit = 0;
    int parity_observed = 0;
    double stopped = 0;
    double one = 0;
    double several = 0;
    double large_parity_fraction = 0;
};

class Frontier {
public:
    Frontier(const Lattice& lattice, const std::vector<unsigned char>& odd,
             const std::vector<unsigned char>& noise, double p)
        : lattice(lattice), odd(odd), noise(noise), log_vacancy(std::log1p(-p)),
          inside(lattice.graph.n), rejected(lattice.graph.edges.size()),
          exterior_stamp(lattice.graph.n), exterior_component(lattice.graph.n),
          vacancy(lattice.graph.edges.size() + 1), attach(vacancy.size()) {
        for (int k = 0; k < static_cast<int>(vacancy.size()); ++k) {
            vacancy[k] = std::exp(k * log_vacancy);
            attach[k] = -std::expm1(k * log_vacancy);
        }
    }

    void start(int origin) {
        ++anchor_stamp;
        admitted.clear();
        cursor = direction = large_parity_mass = 0;
        admit(origin);
    }

    void grow(int target) {
        while (mass() < target && cursor < admitted.size()) {
            const Arc a = lattice.arc[admitted[cursor]][direction];
            if (++direction == 6) {
                direction = 0;
                ++cursor;
            }
            if (a.to < 0 || contains(a.to)) continue;
            if (noise[a.edge]) {
                admit(a.to);
            } else {
                rejected[a.edge] = anchor_stamp;
            }
        }
    }

    std::array<double, 3> continuation(int n) {
        const int gap = 2 * n - mass();
        if (gap <= 0) return {1, 0, 0};
        if (gap > levels.back()) throw std::logic_error("stop must reach n");
        reveal_exterior();

        // A qualifying exterior component takes priority. Everything left is a
        // truncated sum of independently attached smaller-component masses.
        int large_contacts = 0;
        std::array<double, levels.back() + 1> dp{};
        dp[0] = 1;
        for (const auto [size, k] : contact) {
            if (size >= gap) {
                large_contacts += k;
                continue;
            }
            for (int sum = gap - 1; sum >= 0; --sum) {
                const double moved = attach[k] * dp[sum];
                dp[sum] -= moved;
                dp[std::min(gap, sum + size)] += moved;
            }
        }
        return {0, attach[large_contacts], vacancy[large_contacts] * dp[gap]};
    }

    void store_full_component(std::vector<int>& full_mass, std::vector<int>& full_large_mass) const {
        for (int v : admitted) {
            full_mass[v] = mass();
            full_large_mass[v] = large_parity_mass;
        }
    }

    int mass() const { return static_cast<int>(admitted.size()); }
    bool contains(int site) const { return inside[site] == anchor_stamp; }

private:
    struct Contact {
        int size;
        int count = 0;
    };

    void admit(int seed) {
        // Append the entire odd-union component in a direction-ordered BFS
        // from the entry site before inspecting another external residual bond.
        const std::size_t start = admitted.size();
        admitted.push_back(seed);
        inside[seed] = anchor_stamp;
        for (std::size_t member = start; member < admitted.size(); ++member) {
            for (const Arc a : lattice.arc[admitted[member]]) {
                if (a.to < 0 || !odd[a.edge] || contains(a.to)) continue;
                inside[a.to] = anchor_stamp;
                admitted.push_back(a.to);
            }
        }
        const int size = static_cast<int>(admitted.size() - start);
        if (size >= 6) large_parity_mass += size;
    }

    void label_exterior(int seed) {
        exterior.clear();
        exterior.push_back(seed);
        exterior_stamp[seed] = exterior_round;
        exterior_component[seed] = static_cast<int>(contact.size());
        for (std::size_t i = 0; i < exterior.size(); ++i) {
            for (const Arc a : lattice.arc[exterior[i]]) {
                // S membership is checked before reading the residual bond.
                if (a.to < 0 || contains(a.to) || exterior_stamp[a.to] == exterior_round) continue;
                if (!odd[a.edge] && !noise[a.edge]) continue;
                exterior_stamp[a.to] = exterior_round;
                exterior_component[a.to] = static_cast<int>(contact.size());
                exterior.push_back(a.to);
            }
        }
        contact.push_back({static_cast<int>(exterior.size())});
    }

    void reveal_exterior() {
        ++exterior_round;
        contact.clear();
        for (int site : admitted) {
            for (const Arc a : lattice.arc[site]) {
                if (a.to < 0 || contains(a.to) || rejected[a.edge] == anchor_stamp) continue;
                if (exterior_stamp[a.to] != exterior_round) label_exterior(a.to);
                ++contact[exterior_component[a.to]].count;
            }
        }
    }

    const Lattice& lattice;
    const std::vector<unsigned char>& odd;
    const std::vector<unsigned char>& noise;
    const double log_vacancy;
    std::vector<std::uint32_t> inside;
    std::vector<std::uint32_t> rejected;
    std::vector<std::uint32_t> exterior_stamp;
    std::vector<int> exterior_component;
    std::vector<double> vacancy;
    std::vector<double> attach;
    std::vector<int> admitted;
    std::vector<int> exterior;
    std::vector<Contact> contact;
    std::size_t cursor = 0;
    int direction = 0;
    int large_parity_mass = 0;
    std::uint32_t anchor_stamp = 0;
    std::uint32_t exterior_round = 0;
};

class FrontierExperiment {
public:
    FrontierExperiment(int side, bool periodic, double beta, const std::array<std::uint64_t, 6>& seed)
        : lattice(side, periodic), a(lattice.graph, beta, seed[0]), b(lattice.graph, beta, seed[1]),
          cycle_a(seed[2]), cycle_b(seed[3]), sprinkle(seed[4]), anchors(seed[5]),
          parity_a(lattice.graph.n, lattice.graph.edges), parity_b(lattice.graph.n, lattice.graph.edges),
          odd(lattice.graph.edges.size()), noise(odd.size()),
          p(std::pow(std::tanh(beta), 2)), log_vacancy(std::log1p(-p)),
          frontier(lattice, odd, noise, p), periodic(periodic),
          full_mass(lattice.graph.n), full_large_mass(lattice.graph.n) {
        for (int x : {side / 2 - 1, side / 2}) {
            for (int y : {side / 2 - 1, side / 2}) {
                for (int z : {side / 2 - 1, side / 2}) center.push_back((x * side + y) * side + z);
            }
        }
    }

    void sweep() {
        a.sweep();
        b.sweep();
    }

    void read(int anchor_count, bool compare_parity) {
        sweep();
        parity_a.sample(a.tree, a.non_tree, 0, 0, cycle_a);
        parity_b.sample(b.tree, b.non_tree, 0, 0, cycle_b);
        std::fill(odd.begin(), odd.end(), 0);
        for (int edge : parity_a.odd) odd[edge] = 1;
        for (int edge : parity_b.odd) odd[edge] = 1;
        std::fill(noise.begin(), noise.end(), 0);
        if (p > 0) {
            const auto gap = [&]() {
                const double skips = std::log1p(-uniform(sprinkle)) / log_vacancy;
                return static_cast<std::size_t>(std::min(skips, static_cast<double>(noise.size())));
            };
            for (std::size_t e = gap(); e < noise.size(); e += gap() + 1) noise[e] = 1;
        }

        std::fill(full_mass.begin(), full_mass.end(), 0);
        std::array<Reading, levels.size()> totals{};
        std::uniform_int_distribution<int> vertex(0, lattice.graph.n - 1);
        for (int i = 0; i < anchor_count; ++i) {
            const int anchor = periodic ? vertex(anchors) : center[i];
            frontier.start(anchor);
            const int parity_mass = frontier.mass();
            if (compare_parity) {
                frontier.grow(levels.front());
            } else {
                for (std::size_t j = 0; j < levels.size(); ++j) {
                    const int n = levels[j];
                    frontier.grow(n);
                    if (frontier.mass() < n) break;
                    ++totals[j].hit;
                    const auto [stopped, one, several] = frontier.continuation(n);
                    totals[j].stopped += stopped;
                    totals[j].one += one;
                    totals[j].several += several;
                }
            }
            if (frontier.mass() < levels.front()) continue;
            // Only after all stopped probabilities are read, continue the
            // original exploration to exhaustion if this component is new.
            if (full_mass[anchor] == 0) {
                frontier.grow(lattice.graph.n);
                frontier.store_full_component(full_mass, full_large_mass);
            }
            const double fraction = static_cast<double>(full_large_mass[anchor]) / full_mass[anchor];
            for (std::size_t j = 0; j < levels.size() && full_mass[anchor] >= levels[j]; ++j) {
                totals[j].observed += full_mass[anchor] >= 2 * levels[j];
                totals[j].large_parity_fraction += fraction;
                if (compare_parity) {
                    ++totals[j].hit;
                    totals[j].parity_hit += parity_mass >= levels[j];
                    totals[j].parity_observed += parity_mass >= 2 * levels[j];
                }
            }
        }

        std::cout << anchor_count;
        for (const Reading& r : totals) {
            std::cout << ',' << r.hit << ',' << r.observed;
            if (compare_parity) {
                std::cout << ',' << r.parity_hit << ',' << r.parity_observed;
            } else {
                std::cout << ',' << r.stopped << ',' << r.one << ',' << r.several
                          << ',' << r.large_parity_fraction;
            }
        }
        std::cout << '\n';
    }

private:
    const Lattice lattice;
    FKChain a;
    FKChain b;
    Rng cycle_a;
    Rng cycle_b;
    Rng sprinkle;
    Rng anchors;
    Parity parity_a;
    Parity parity_b;
    std::vector<unsigned char> odd;
    std::vector<unsigned char> noise;
    double p;
    double log_vacancy;
    Frontier frontier;
    bool periodic;
    std::vector<int> center;
    std::vector<int> full_mass;
    std::vector<int> full_large_mass;
};

void audit() {
    const Lattice cube(2, false);
    const int n_edge = static_cast<int>(cube.graph.edges.size());
    constexpr double p = 0.3;
    std::vector<unsigned char> odd(n_edge), noise(n_edge);
    Frontier frontier(cube, odd, noise, p);
    double max_error = 0;
    int checked = 0;
    for (int fixture = 0; fixture < 3; ++fixture) {
        for (int e = 0; e < n_edge; ++e) {
            const auto [a, b] = cube.graph.edges[e];
            const bool face_x = a < 4 && b < 4;
            const bool face_y = !(a & 2) && !(b & 2);
            odd[e] = (fixture >= 1 && face_x) || (fixture == 2 && face_y);
        }
        for (int origin = 0; origin < cube.graph.n; ++origin) {
            for (int n : {2, 4}) {
                std::array<double, 3> predicted{}, observed{};
                for (unsigned mask = 0; mask < (1U << n_edge); ++mask) {
                    int num_open = 0;
                    for (int e = 0; e < n_edge; ++e) {
                        noise[e] = (mask >> e) & 1U;
                        num_open += noise[e];
                    }
                    const double weight = std::pow(p, num_open) * std::pow(1 - p, n_edge - num_open);
                    frontier.start(origin);
                    frontier.grow(n);
                    if (frontier.mass() < n) continue;
                    const auto probability = frontier.continuation(n);
                    for (int j = 0; j < 3; ++j) predicted[j] += weight * probability[j];
                    const int stop_mass = frontier.mass();
                    int total = stop_mass;
                    bool one = false;
                    if (stop_mass >= 2 * n) {
                        observed[0] += weight;
                    } else {
                        Components outside(cube.graph.n);
                        outside.reset();
                        for (int e = 0; e < n_edge; ++e) {
                            const auto [a, b] = cube.graph.edges[e];
                            if (!frontier.contains(a) && !frontier.contains(b) && (odd[e] || noise[e])) {
                                outside.join(a, b);
                            }
                        }
                        std::array<int, 8> size{};
                        std::array<bool, 8> enters{};
                        for (int v = 0; v < cube.graph.n; ++v) {
                            if (!frontier.contains(v)) ++size[outside.root(v)];
                        }
                        for (int e = 0; e < n_edge; ++e) {
                            const auto [a, b] = cube.graph.edges[e];
                            if (!(odd[e] || noise[e]) || (frontier.contains(a) == frontier.contains(b))) continue;
                            enters[outside.root(frontier.contains(a) ? b : a)] = true;
                        }
                        for (int r = 0; r < cube.graph.n; ++r) {
                            if (!enters[r]) continue;
                            total += size[r];
                            one |= stop_mass + size[r] >= 2 * n;
                        }
                        if (total >= 2 * n) observed[one ? 1 : 2] += weight;
                    }
                    frontier.grow(2 * n);
                    if ((frontier.mass() >= 2 * n) != (total >= 2 * n)) {
                        throw std::runtime_error("direct continuation disagrees with exhaustive exterior");
                    }
                }
                for (int j = 0; j < 3; ++j) {
                    max_error = std::max(max_error, std::abs(predicted[j] - observed[j]));
                }
                ++checked;
            }
        }
    }
    if (max_error > 1e-12) throw std::runtime_error("exhaustive cube continuation check failed");
    std::cout << checked << ',' << n_edge << ',' << std::setprecision(12) << max_error << '\n';
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--audit") {
            audit();
            return 0;
        }
        const bool compare_parity = argc == 15 && std::string_view(argv[14]) == "--parity-comparison";
        if (argc != 14 && !compare_parity) {
            throw std::invalid_argument(
                "expected side boundary beta fk1 fk2 cycle1 cycle2 sprinkle anchor_seed burn kept lag anchors [--parity-comparison]");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const bool periodic = boundary == "periodic";
        const double beta = std::stod(argv[3]);
        const int burn = std::stoi(argv[10]);
        const int kept = std::stoi(argv[11]);
        const int lag = std::stoi(argv[12]);
        const int anchors = std::stoi(argv[13]);
        if (side < 4 || side > 64 || side % 2 || (boundary != "free" && !periodic)
            || !std::isfinite(beta) || beta < 0 || beta > 5
            || burn < 0 || kept < 1 || kept > 1'000'000 || lag < 1
            || anchors < 1 || anchors > 256 || (!periodic && anchors != 8)) {
            throw std::invalid_argument("invalid sampling parameters");
        }
        std::array<std::uint64_t, 6> seed;
        for (int i = 0; i < static_cast<int>(seed.size()); ++i) seed[i] = std::stoull(argv[4 + i]);
        FrontierExperiment experiment(side, periodic, beta, seed);
        for (int i = 0; i < burn; ++i) experiment.sweep();
        std::cout << std::setprecision(15);
        for (int i = 0; i < kept; ++i) {
            for (int j = 1; j < lag; ++j) experiment.sweep();
            experiment.read(anchors, compare_parity);
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

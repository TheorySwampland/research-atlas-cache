#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>
#include <utility>
#include <vector>

namespace {

constexpr double beta = 0.221654626;

std::uint64_t threshold(double p) {
    // tanh rounds to one for sufficiently large face contacts.
    return p >= 1 ? UINT64_MAX : std::uint64_t(std::ldexp(p, 64));
}

const auto mother_open = threshold(-std::expm1(-2 * beta));
const double sech = 1 / std::cosh(beta);
const auto folded_even_open = threshold(1 - sech * sech);
const auto sprinkle = threshold(-std::expm1(-beta));
const auto odd_other_open = threshold(std::tanh(beta));
const double single_even_probability = std::exp(-beta) / (1 + std::cosh(beta));
const auto first_even_only = threshold(single_even_probability);
const auto second_even_only = threshold(2 * single_even_probability);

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

    bool join(Edge e) {
        int a = root(e.a);
        int b = root(e.b);
        if (a == b) {
            return false;
        }
        if (parent_[a] > parent_[b]) {
            std::swap(a, b);
        }
        parent_[a] += parent_[b];
        parent_[b] = a;
        return true;
    }

private:
    std::vector<int> parent_;
};

struct Geometry {
    int half_sites;
    std::vector<Edge> half;
    std::vector<int> face;
    std::vector<int> window;
    std::vector<Edge> physical;

    Geometry(int sites, std::vector<Edge> internal, std::vector<int> seam,
             std::vector<int> weighted_sites)
        : half_sites(sites), half(std::move(internal)), face(std::move(seam)),
          window(std::move(weighted_sites)) {
        physical.reserve(2 * half.size() + face.size());
        physical.insert(physical.end(), half.begin(), half.end());
        for (const Edge e : half) {
            physical.push_back({e.a + half_sites, e.b + half_sites});
        }
        for (const int i : face) {
            physical.push_back({i, i + half_sites});
        }
    }
};

Geometry make_box(int side) {
    const int area = side * side;
    std::vector<Edge> half;
    std::vector<int> face;
    std::vector<int> window;
    half.reserve(3 * area * (side - 1));
    face.reserve(area);
    for (int x = 0; x < side; ++x) {
        for (int y = 0; y < side; ++y) {
            for (int z = 0; z < side; ++z) {
                const int i = x * area + y * side + z;
                if (x + 1 < side) {
                    half.push_back({i, i + area});
                } else {
                    face.push_back(i);
                }
                if (y + 1 < side) {
                    half.push_back({i, i + side});
                }
                if (z + 1 < side) {
                    half.push_back({i, i + 1});
                }
                if (x >= side / 2 && x < 3 * side / 4 &&
                    y >= side / 4 && y < 3 * side / 4 &&
                    z >= side / 4 && z < 3 * side / 4) {
                    window.push_back(i);
                }
            }
        }
    }
    return Geometry(side * area, std::move(half), std::move(face), std::move(window));
}

class CycleSampler {
public:
    CycleSampler(int sites, std::size_t edges)
        : forest_(sites), head_(sites), parent_arc_(sites), parity_(sites), odd_(edges) {
        arcs_.reserve(2 * sites);
        order_.reserve(sites);
    }

    const std::vector<std::uint8_t>& draw(const std::vector<Edge>& edges,
                                         const std::vector<std::uint8_t>& support,
                                         std::mt19937_64& rng) {
        forest_.reset();
        std::fill(head_.begin(), head_.end(), -1);
        std::fill(parent_arc_.begin(), parent_arc_.end(), -2);
        std::fill(parity_.begin(), parity_.end(), 0);
        std::fill(odd_.begin(), odd_.end(), 0);
        arcs_.clear();
        order_.clear();
        for (std::size_t i = 0; i < edges.size(); ++i) {
            if (!support[i]) {
                continue;
            }
            const Edge e = edges[i];
            if (forest_.join(e)) {
                add_arc(e.a, e.b, int(i));
                add_arc(e.b, e.a, int(i));
            } else if (rng() >> 63) {
                odd_[i] = 1;
                parity_[e.a] ^= 1;
                parity_[e.b] ^= 1;
            }
        }
        for (int root = 0; root < int(head_.size()); ++root) {
            if (head_[root] < 0 || parent_arc_[root] != -2) {
                continue;
            }
            const auto begin = order_.size();
            parent_arc_[root] = -1;
            order_.push_back(root);
            for (std::size_t k = begin; k < order_.size(); ++k) {
                for (int arc = head_[order_[k]]; arc >= 0; arc = arcs_[arc].next) {
                    const int child = arcs_[arc].to;
                    if (parent_arc_[child] == -2) {
                        parent_arc_[child] = arc;
                        order_.push_back(child);
                    }
                }
            }
        }
        for (auto it = order_.rbegin(); it != order_.rend(); ++it) {
            const int arc = parent_arc_[*it];
            if (arc >= 0 && parity_[*it]) {
                odd_[arcs_[arc].edge] = 1;
                parity_[arcs_[arc ^ 1].to] ^= 1;
            }
        }
        return odd_;
    }

private:
    struct Arc {
        int to;
        int next;
        int edge;
    };

    void add_arc(int a, int b, int edge) {
        const int index = int(arcs_.size());
        arcs_.push_back({b, head_[a], edge});
        head_[a] = index;
    }

    Partition forest_;
    std::vector<int> head_;
    std::vector<int> parent_arc_;
    std::vector<std::uint8_t> parity_;
    std::vector<std::uint8_t> odd_;
    std::vector<Arc> arcs_;
    std::vector<int> order_;
};

struct Totals {
    enum Field {
        x1, x2, x1x2, two_v, cross, total_2, total_4, deleted, hit, mirror, hit_colors,
        free_v, endpoint, count
    };
    std::array<std::uint64_t, count> values{};

    std::uint64_t& operator[](Field field) {
        return values[field];
    }

    Totals& operator+=(const Totals& rhs) {
        for (std::size_t i = 0; i < count; ++i) {
            values[i] += rhs.values[i];
        }
        return *this;
    }
};

class DomainSampler {
public:
    explicit DomainSampler(const Geometry& geo)
        : geo_(geo), physics_(2 * geo.half_sites, geo.physical.size()),
          recolor_(geo.half_sites, geo.half.size()), folded_(geo.half_sites),
          color_a_(geo.half_sites), color_b_(geo.half_sites), contacts_(geo.half_sites),
          survive_(geo.half_sites), folded_open_(geo.half.size()), folded_odd_(geo.half.size()),
          in_domain_(geo.half.size()), color_support_(geo.half.size()), masses_(geo.half_sites) {
        ghost_.reserve(geo.face.size() + 1);
        for (std::size_t m = 0; m <= geo.face.size(); ++m) {
            ghost_.push_back(threshold(std::tanh(beta * double(m))));
        }
    }

    int draw_domain(const std::vector<std::uint8_t>& open, std::mt19937_64& rng) {
        const auto& odd = physics_.draw(geo_.physical, open, rng);
        folded_.reset();
        for (std::size_t i = 0; i < geo_.half.size(); ++i) {
            const auto a = odd[i];
            const auto b = odd[i + geo_.half.size()];
            folded_odd_[i] = a ^ b;
            folded_open_[i] = a || b || rng() < folded_even_open;
            if (folded_open_[i]) {
                folded_.join(geo_.half[i]);
            }
        }
        std::fill(contacts_.begin(), contacts_.end(), 0);
        for (const int u : geo_.face) {
            ++contacts_[folded_.root(u)];
        }
        for (int u = 0; u < geo_.half_sites; ++u) {
            if (folded_.is_root(u)) {
                const auto m = contacts_[u];
                survive_[u] = m == 0 || rng() >= ghost_[m];
            }
        }
        for (int u = 0; u < geo_.half_sites; ++u) {
            survive_[u] = survive_[folded_.root(u)];
        }
        for (std::size_t i = 0; i < geo_.half.size(); ++i) {
            const Edge e = geo_.half[i];
            in_domain_[i] = survive_[e.a] && survive_[e.b];
            color_support_[i] = in_domain_[i] && folded_open_[i];
        }
        int removed = 0;
        for (const int u : geo_.window) {
            removed += !survive_[u];
        }
        return removed;
    }

    std::pair<std::uint64_t, std::uint64_t> draw_colors(std::mt19937_64& rng) {
        const auto& odd = recolor_.draw(geo_.half, color_support_, rng);
        color_a_.reset();
        color_b_.reset();
        for (std::size_t i = 0; i < geo_.half.size(); ++i) {
            if (!in_domain_[i]) {
                continue;
            }
            bool a, b;
            if (!color_support_[i]) {
                a = rng() < sprinkle;
                b = rng() < sprinkle;
            } else if (folded_odd_[i]) {
                // The odd color is positive. Complete and sprinkle the even color.
                const bool other = rng() < odd_other_open;
                a = odd[i] || other;
                b = !odd[i] || other;
            } else if (odd[i]) {
                a = b = true;
            } else {
                const auto uniform = rng();
                a = uniform < first_even_only || uniform >= second_even_only;
                b = uniform >= first_even_only;
            }
            if (a) {
                color_a_.join(geo_.half[i]);
            }
            if (b) {
                color_b_.join(geo_.half[i]);
            }
        }
        return {second_moment(color_a_), second_moment(color_b_)};
    }

    const std::vector<std::uint8_t>& survivors() const {
        return survive_;
    }

private:
    std::uint64_t second_moment(Partition& colors) {
        std::uint64_t value = 0;
        for (const int u : geo_.window) {
            if (survive_[u]) {
                value += 2 * std::uint64_t(masses_[colors.root(u)]++) + 1;
            }
        }
        for (const int u : geo_.window) {
            if (survive_[u]) {
                masses_[colors.root(u)] = 0;
            }
        }
        return value;
    }

    const Geometry& geo_;
    CycleSampler physics_;
    CycleSampler recolor_;
    Partition folded_;
    Partition color_a_;
    Partition color_b_;
    std::vector<int> contacts_;
    std::vector<std::uint64_t> ghost_;
    std::vector<std::uint8_t> survive_;
    std::vector<std::uint8_t> folded_open_;
    std::vector<std::uint8_t> folded_odd_;
    std::vector<std::uint8_t> in_domain_;
    std::vector<std::uint8_t> color_support_;
    std::vector<int> masses_;
};

class SwendsenWang {
public:
    SwendsenWang(const std::vector<Edge>& edges, int sites, std::uint64_t seed, bool cold)
        : edges_(edges), rng_(seed), partition_(sites), open_(edges.size()), spins_(sites, 1) {
        if (!cold) {
            for (auto& spin : spins_) {
                spin = rng_() >> 63;
            }
        }
    }

    void sweep() {
        partition_.reset();
        for (std::size_t i = 0; i < edges_.size(); ++i) {
            const Edge e = edges_[i];
            open_[i] = spins_[e.a] == spins_[e.b] && rng_() < mother_open;
            if (open_[i]) {
                partition_.join(e);
            }
        }
        for (int i = 0; i < int(spins_.size()); ++i) {
            if (partition_.is_root(i)) {
                spins_[i] = rng_() >> 63;
            }
        }
        for (int i = 0; i < int(spins_.size()); ++i) {
            spins_[i] = spins_[partition_.root(i)];
        }
    }

    Partition& partition() {
        return partition_;
    }

    const std::vector<std::uint8_t>& bonds() const {
        return open_;
    }

private:
    const std::vector<Edge>& edges_;
    std::mt19937_64 rng_;
    Partition partition_;
    std::vector<std::uint8_t> open_;
    std::vector<std::uint8_t> spins_;
};

class Mother {
public:
    Mother(const Geometry& geo, std::uint64_t seed, bool cold)
        : geo_(geo), sw_(geo.physical, 2 * geo.half_sites, seed, cold),
          masses_(2 * geo.half_sites) {
        roots_.reserve(2 * geo.window.size());
    }

    void sweep() {
        sw_.sweep();
    }

    Totals measure() {
        Totals totals;
        roots_.clear();
        auto& partition = sw_.partition();
        for (const int u : geo_.window) {
            const int a = partition.root(u);
            const int b = partition.root(u + geo_.half_sites);
            add_mass(a, 0);
            add_mass(b, 1);
            totals[Totals::mirror] += (a == b);
        }
        std::uint64_t mass_fourth = 0;
        for (const int r : roots_) {
            const auto [a, b] = masses_[r];
            const auto size2 = (a + b) * (a + b);
            totals[Totals::two_v] += a * a + b * b;
            totals[Totals::cross] += a * b;
            totals[Totals::total_2] += size2;
            mass_fourth += size2 * size2;
            masses_[r] = {};
        }
        const auto y = totals[Totals::total_2];
        totals[Totals::total_4] = 3 * y * y - 2 * mass_fourth;
        return totals;
    }

    const std::vector<std::uint8_t>& bonds() const {
        return sw_.bonds();
    }

private:
    void add_mass(int root, int side) {
        auto& mass = masses_[root];
        if (mass[0] == 0 && mass[1] == 0) {
            roots_.push_back(root);
        }
        ++mass[side];
    }

    const Geometry& geo_;
    SwendsenWang sw_;
    std::vector<std::array<std::uint64_t, 2>> masses_;
    std::vector<int> roots_;
};

void require(bool condition, const char* message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}

class EndpointMeasure {
public:
    explicit EndpointMeasure(const Geometry& geo)
        : window_(geo.window), masses_(geo.half_sites) {
        roots_.reserve(window_.size());
    }

    std::pair<std::uint64_t, std::uint64_t> measure(
        Partition& partition, const std::vector<std::uint8_t>& survive) {
        roots_.clear();
        for (const int site : window_) {
            const int root = partition.root(site);
            auto& [mass, removed] = masses_[root];
            if (!mass) {
                roots_.push_back(root);
            }
            ++mass;
            removed += !survive[site];
        }
        std::uint64_t full = 0;
        std::uint64_t endpoint = 0;
        std::uint64_t kept = 0;
        for (const int root : roots_) {
            const auto [mass, removed] = masses_[root];
            full += mass * mass;
            endpoint += 2 * mass * removed - removed * removed;
            kept += (mass - removed) * (mass - removed);
            masses_[root] = {};
        }
        require(full == endpoint + kept, "endpoint moment conservation");
        return {full, endpoint};
    }

private:
    const std::vector<int>& window_;
    std::vector<std::array<std::uint64_t, 2>> masses_;
    std::vector<int> roots_;
};

std::vector<unsigned> tiny_components(int sites, const std::vector<Edge>& edges, unsigned open) {
    std::vector<unsigned> result;
    unsigned remaining = (1U << sites) - 1;
    while (remaining) {
        unsigned reached = 1U << std::countr_zero(remaining);
        unsigned previous = 0;
        while (previous != reached) {
            previous = reached;
            for (std::size_t i = 0; i < edges.size(); ++i) {
                const unsigned endpoints = (1U << edges[i].a) | (1U << edges[i].b);
                if ((open & (1U << i)) && (reached & endpoints)) {
                    reached |= endpoints;
                }
            }
        }
        result.push_back(reached);
        remaining &= ~reached;
    }
    return result;
}

std::array<double, 8> tiny_domains(const Geometry& geo) {
    std::array<double, 8> by_survivors{};
    double mass = 0;
    // Folded current categories are zero, positive even, and odd.
    const std::array category{1.0, std::cosh(2 * beta) - 1, std::sinh(2 * beta)};
    for (int states = 0; states < 27; ++states) {
        int rest = states;
        double weight = 1;
        unsigned open = 0;
        unsigned boundary = 0;
        for (std::size_t i = 0; i < geo.half.size(); ++i) {
            const int state = rest % 3;
            rest /= 3;
            weight *= category[state];
            if (state > 0) {
                open |= 1U << i;
            }
            if (state == 2) {
                boundary ^= (1U << geo.half[i].a) | (1U << geo.half[i].b);
            }
        }
        if (boundary) {
            continue;
        }
        const auto components = tiny_components(geo.half_sites, geo.half, open);
        for (unsigned flags = 0; flags < (1U << components.size()); ++flags) {
            double joint = weight;
            unsigned survivors = 0;
            for (std::size_t j = 0; j < components.size(); ++j) {
                const int contacts = std::popcount(components[j] & 3U);
                const double decay = std::exp(-2 * beta * contacts);
                if (flags & (1U << j)) {
                    joint *= 1 - decay;
                } else {
                    joint *= 2 * decay;
                    survivors |= components[j];
                }
            }
            by_survivors[survivors] += joint;
            mass += joint;
        }
    }
    for (auto& probability : by_survivors) {
        probability /= mass;
    }
    return by_survivors;
}

int spin_sum(unsigned spins, unsigned window) {
    return 2 * std::popcount(spins & window) - std::popcount(window);
}

int spin_product(unsigned spins, Edge e) {
    return ((spins >> e.a) ^ (spins >> e.b)) & 1U ? -1 : 1;
}

double tiny_second_moment(const Geometry& geo, unsigned sites, unsigned magnetized) {
    double z = 0;
    double sum2 = 0;
    for (unsigned spins = 0; spins < 8; ++spins) {
        double exponent = 0;
        for (const auto e : geo.half) {
            const unsigned endpoints = (1U << e.a) | (1U << e.b);
            if ((sites & endpoints) == endpoints) {
                exponent += beta * spin_product(spins, e);
            }
        }
        const double weight = std::exp(exponent);
        const int m = spin_sum(spins, magnetized);
        z += weight;
        sum2 += weight * m * m;
    }
    return sum2 / z;
}

std::vector<double> tiny_fk_weights(int sites, const std::vector<Edge>& graph) {
    const double p = -std::expm1(-2 * beta);
    std::vector<double> weights(1U << graph.size());
    for (unsigned mask = 0; mask < weights.size(); ++mask) {
        const int edges = std::popcount(mask);
        const int components = int(tiny_components(sites, graph, mask).size());
        weights[mask] = std::ldexp(std::pow(p, edges) *
                                   std::pow(1 - p, int(graph.size()) - edges), components);
    }
    return weights;
}

void check_endpoints(const Geometry& geo) {
    const auto weights = tiny_fk_weights(geo.half_sites, geo.half);
    EndpointMeasure measure(geo);
    const double full_exact = tiny_second_moment(geo, 7, 7);
    std::vector<std::uint8_t> keep(geo.half_sites);
    for (unsigned surviving = 0; surviving < 8; ++surviving) {
        for (int i = 0; i < geo.half_sites; ++i) {
            keep[i] = (surviving >> i) & 1U;
        }
        double z = 0;
        double free_mean = 0;
        double endpoint_mean = 0;
        for (unsigned mask = 0; mask < weights.size(); ++mask) {
            Partition partition(geo.half_sites);
            for (std::size_t i = 0; i < geo.half.size(); ++i) {
                if (mask & (1U << i)) {
                    partition.join(geo.half[i]);
                }
            }
            const auto [full, endpoint] = measure.measure(partition, keep);
            z += weights[mask];
            free_mean += weights[mask] * double(full);
            endpoint_mean += weights[mask] * double(endpoint);
        }
        const double endpoint_exact = full_exact - tiny_second_moment(geo, 7, surviving);
        require(std::abs(free_mean / z - full_exact) < 1e-12, "tiny free-box second moment");
        require(std::abs(endpoint_mean / z - endpoint_exact) < 1e-12, "tiny endpoint deletion");
    }
}

struct SmallMoments {
    double sum = 0;
    double squared = 0;

    void add(double value) {
        sum += value;
        squared += value * value;
    }

    void compare(int count, double exact, const char* message) const {
        const double mean = sum / count;
        const double error = std::sqrt(std::max(0.0, (squared / count - mean * mean) / count));
        require(std::abs(mean - exact) <= 7 * error + 1e-12, message);
    }
};

void check() {
    const auto box = make_box(8);
    require(box.half.size() == 1344 && box.physical.size() == 2752 &&
            box.window.size() == 32 && box.face.size() == 64, "free double-box geometry");
    const Geometry geo(3, {{0, 1}, {1, 2}, {2, 0}}, {0, 1}, {0, 1, 2});
    check_endpoints(geo);
    const auto probabilities = tiny_domains(geo);
    std::array<double, 8> variances{};
    double mean = 0;
    double domain_second = 0;
    for (unsigned u = 0; u < 8; ++u) {
        variances[u] = tiny_second_moment(geo, u, u);
        mean += probabilities[u] * variances[u];
        domain_second += probabilities[u] * variances[u] * variances[u];
    }
    double z = 0;
    double difference_second = 0;
    double sum_second = 0;
    double sum_fourth = 0;
    for (unsigned spins = 0; spins < 64; ++spins) {
        double exponent = 0;
        for (const Edge e : geo.physical) {
            exponent += beta * spin_product(spins, e);
        }
        const double w = std::exp(exponent);
        const int left = spin_sum(spins, 7);
        const int right = spin_sum(spins, 56);
        const int diff = left - right;
        const int m = left + right;
        z += w;
        difference_second += w * diff * diff;
        sum_second += w * m * m;
        sum_fourth += w * m * m * m * m;
    }
    require(std::abs(mean - difference_second / (2 * z)) < 1e-12, "exact E v = V - C");
    const double negative_fourth = 3 * std::pow(sum_second / z, 2) - sum_fourth / z;
    const double domain_variance = domain_second - mean * mean;
    require(domain_variance > 0 && 6 * domain_variance < negative_fourth,
            "exact positive domain share");

    // Independently enumerate the physical FK mass, then feed IID FK draws
    // to the production folding and recoloring code on the same tiny graph.
    const auto weights = tiny_fk_weights(2 * geo.half_sites, geo.physical);
    std::discrete_distribution<unsigned> sample_fk(weights.begin(), weights.end());
    std::mt19937_64 rng(72132131);
    std::vector<std::uint8_t> open(geo.physical.size());
    std::array<int, 8> count{};
    std::array<std::array<SmallMoments, 3>, 8> moments;
    DomainSampler domain(geo);
    constexpr int draws = 200000;
    for (int draw = 0; draw < draws; ++draw) {
        const unsigned mask = sample_fk(rng);
        for (std::size_t i = 0; i < open.size(); ++i) {
            open[i] = (mask >> i) & 1U;
        }
        domain.draw_domain(open, rng);
        unsigned u = 0;
        for (int i = 0; i < geo.half_sites; ++i) {
            u |= unsigned(domain.survivors()[i]) << i;
        }
        ++count[u];
        const auto [a, b] = domain.draw_colors(rng);
        moments[u][0].add(double(a));
        moments[u][1].add(double(b));
        moments[u][2].add(double(a * b));
    }
    for (unsigned u = 0; u < 8; ++u) {
        const double probability = probabilities[u];
        const double se = std::sqrt(probability * (1 - probability) / draws);
        require(std::abs(double(count[u]) / draws - probability) <= 7 * se,
                "sampled tiny domains versus exact folded weights");
        if (count[u]) {
            moments[u][0].compare(count[u], variances[u], "tiny conditional first color");
            moments[u][1].compare(count[u], variances[u], "tiny conditional second color");
            moments[u][2].compare(count[u], std::pow(variances[u], 2), "tiny conditional color product");
        }
    }
    std::cout << std::setprecision(14) << "tiny_EV=" << mean
              << " tiny_var=" << domain_variance << " tiny_negative_k4=" << negative_fourth
              << " tiny_share=" << 6 * domain_variance / negative_fourth
              << " checked_iid_mothers=" << draws << '\n';
}

void run_chains(int side, int burn, int draws, int batch, int repeats,
                const std::vector<std::uint64_t>& seeds) {
    const Geometry geo = make_box(side);
    std::vector<std::vector<Totals>> batches(seeds.size(), std::vector<Totals>(draws / batch));
    std::vector<std::jthread> workers;
    for (std::size_t j = 0; j < seeds.size(); ++j) {
        workers.emplace_back([&, j] {
            Mother mother(geo, seeds[j], j % 2 == 0);
            DomainSampler domain(geo);
            std::mt19937_64 rng(seeds[j] ^ 0xf1a9345ab952e341ULL);
            SwendsenWang free_box(geo.half, geo.half_sites,
                                  seeds[j] ^ 0x38e8b052f0ecd447ULL, j % 2 == 0);
            EndpointMeasure endpoints(geo);
            for (int i = 0; i < burn; ++i) {
                mother.sweep();
                free_box.sweep();
            }
            for (auto& batch_sum : batches[j]) {
                for (int i = 0; i < batch; ++i) {
                    mother.sweep();
                    Totals mother_sample = mother.measure();
                    const int removed = domain.draw_domain(mother.bonds(), rng);
                    mother_sample[Totals::deleted] = removed;
                    mother_sample[Totals::hit] = removed > 0;
                    for (int r = 0; r < repeats; ++r) {
                        const auto [a, b] = domain.draw_colors(rng);
                        mother_sample[Totals::x1] += a;
                        mother_sample[Totals::x2] += b;
                        mother_sample[Totals::x1x2] += a * b;
                        if (removed > 0) {
                            mother_sample[Totals::hit_colors] += a + b;
                        }
                    }
                    free_box.sweep();
                    const auto [full, lost] = endpoints.measure(free_box.partition(), domain.survivors());
                    require((lost > 0) == (removed > 0) && lost >= std::uint64_t(removed),
                            "endpoint loss includes every deleted diagonal");
                    mother_sample[Totals::free_v] = full;
                    mother_sample[Totals::endpoint] = lost;
                    batch_sum += mother_sample;
                }
            }
        });
    }
    workers.clear();
    std::cout << "L,window,burn,batch,repeats,seed,start,index,x1,x2,x1x2,two_v,cross,total_2,total_4,deleted,hit,mirror,hit_colors,free_v,endpoint\n";
    for (std::size_t j = 0; j < seeds.size(); ++j) {
        for (std::size_t i = 0; i < batches[j].size(); ++i) {
            std::cout << side << ',' << geo.window.size() << ',' << burn << ',' << batch << ','
                      << repeats << ',' << seeds[j] << ',' << (j % 2 == 0 ? "cold" : "hot") << ',' << i;
            for (const auto v : batches[j][i].values) {
                std::cout << ',' << v;
            }
            std::cout << '\n';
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
        if (argc < 7) {
            std::cerr << "usage: domain-sample --check | <L> <burn> <draws> <batch> <repeats> <seed> [<seed> ...]\n";
            return 1;
        }
        const int side = std::stoi(argv[1]);
        const int burn = std::stoi(argv[2]);
        const int draws = std::stoi(argv[3]);
        const int batch = std::stoi(argv[4]);
        const int repeats = std::stoi(argv[5]);
        require(side >= 8 && side <= 32 && side % 8 == 0, "L must be a multiple of 8 from 8 to 32");
        require(burn >= 0 && draws > 0 && batch > 0 && batch <= 1024 && draws % batch == 0,
                "require nonnegative burn, batch from 1 to 1024, and positive draws divisible by batch");
        require(repeats >= 1 && repeats <= 32, "repeats must be from 1 to 32");
        std::vector<std::uint64_t> seeds;
        for (int i = 6; i < argc; ++i) {
            const auto seed = std::stoull(argv[i]);
            require(std::find(seeds.begin(), seeds.end(), seed) == seeds.end(), "seed must be unique");
            seeds.push_back(seed);
        }
        run_chains(side, burn, draws, batch, repeats, seeds);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>

namespace {

constexpr int terminals = 8;
constexpr int sign_count = 1 << (terminals - 1);
using Mass = std::array<double, terminals>;
using Sign = std::array<int, terminals>;

struct Arm {
    int terminal = 0;
    double coupling = 0;
    double p = 0;
    double mark = 0;
};

struct Direct {
    int left = 0;
    Arm right;
};

struct Star {
    double mass = 0;
    std::vector<Arm> arms;
    std::array<double, sign_count> positive{};
};

struct Graph {
    Mass mass{};
    std::vector<Direct> direct;
    std::vector<Star> stars;

    void read(int direct_count, int star_count) {
        direct.resize(direct_count);
        stars.resize(star_count);
        for (auto& value : mass) std::cin >> value;
        for (auto& edge : direct) {
            std::cin >> edge.left;
            edge.right = read_arm();
        }
        for (auto& star : stars) {
            int degree = 0;
            std::cin >> star.mass >> degree;
            if (degree < 1 || degree > terminals) throw std::runtime_error("invalid terminal degree");
            star.arms.resize(degree);
            for (auto& arm : star.arms) arm = read_arm();
        }
        if (!std::cin) throw std::runtime_error("incomplete terminal graph");
    }

    static Arm read_arm() {
        Arm out;
        double log_odds = 0;
        std::cin >> out.terminal >> log_odds >> out.mark;
        if (out.terminal < 0 || out.terminal >= terminals || log_odds <= 0 || out.mark < 0)
            throw std::runtime_error("invalid marked edge");
        out.coupling = log_odds / 2;
        out.p = -std::expm1(-log_odds);
        return out;
    }
};

Sign signs(int mask) {
    Sign spin{};
    spin[0] = 1;
    for (int j = 1; j < terminals; ++j) spin[j] = mask & (1 << (j - 1)) ? 1 : -1;
    return spin;
}

double log_two_cosh(double x) {
    return std::abs(x) + std::log1p(std::exp(-2 * std::abs(x)));
}

struct TerminalLaw {
    std::array<double, sign_count> weight{};
    int anchor = 0;
    double anchored = 0;
};

TerminalLaw exact(Graph& graph) {
    Mass dressed = graph.mass;
    std::vector<double> star_mass;
    star_mass.reserve(graph.stars.size());
    for (const auto& edge : graph.direct) {
        const auto credit = edge.right.p * edge.right.mark / 2;
        dressed[edge.left] += credit;
        dressed[edge.right.terminal] += credit;
    }
    for (const auto& star : graph.stars) {
        double m = star.mass;
        for (const auto& arm : star.arms) {
            const auto credit = arm.p * arm.mark / 2;
            dressed[arm.terminal] += credit;
            m += credit;
        }
        star_mass.push_back(m);
    }

    TerminalLaw law;
    std::array<double, sign_count> response{};
    for (int mask = 0; mask < sign_count; ++mask) {
        const auto spin = signs(mask);
        double energy = 0;
        double moment = std::inner_product(dressed.begin(), dressed.end(), spin.begin(), 0.);
        for (const auto& edge : graph.direct)
            energy += edge.right.coupling * spin[edge.left] * spin[edge.right.terminal];
        for (std::size_t k = 0; k < graph.stars.size(); ++k) {
            auto& star = graph.stars[k];
            double field = 0;
            for (const auto& arm : star.arms) field += arm.coupling * spin[arm.terminal];
            energy += log_two_cosh(field);
            const double polar = std::tanh(field);
            moment += star_mass[k] * polar;
            // Evaluate the small branch without subtracting a saturated tanh.
            if (field >= 0) star.positive[mask] = 1 / (1 + std::exp(-2 * field));
            else {
                const auto favored = std::exp(2 * field);
                star.positive[mask] = favored / (1 + favored);
            }
        }
        law.weight[mask] = energy;
        response[mask] = moment;
    }

    const double shift = *std::max_element(law.weight.begin(), law.weight.end());
    double norm = 0;
    Mass anchored{};
    for (int mask = 0; mask < sign_count; ++mask) {
        const auto spin = signs(mask);
        auto& w = law.weight[mask];
        w = std::exp(w - shift);
        norm += w;
        for (int j = 0; j < terminals; ++j) anchored[j] += w * response[mask] * spin[j];
    }
    const auto largest = std::max_element(anchored.begin(), anchored.end());
    law.anchor = largest - anchored.begin();
    law.anchored = *largest / norm;
    return law;
}

struct Partition {
    std::array<int, terminals> parent{0, 1, 2, 3, 4, 5, 6, 7};
    int find(int i) {
        while (i != parent[i]) i = parent[i];
        return i;
    }
    void join(int a, int b) {
        a = find(a);
        b = find(b);
        parent[std::max(a, b)] = std::min(a, b);
    }
};

struct Excess {
    double mean = 0;
    double variance = 0;
};

Excess sample(const Graph& graph, const TerminalLaw& law, std::uint64_t seed, int draws) {
    std::mt19937_64 engine(seed);
    auto uniform = [&] { return static_cast<double>(engine() >> 11) * 0x1p-53; };
    std::discrete_distribution<int> spin_draw(law.weight.begin(), law.weight.end());
    double mean = 0, variation = 0;
    for (int draw = 1; draw <= draws; ++draw) {
        const int mask = spin_draw(engine);
        const auto spin = signs(mask);
        Partition part;
        Mass credit = graph.mass;
        for (const auto& edge : graph.direct) {
            if (spin[edge.left] != spin[edge.right.terminal] || uniform() >= edge.right.p) continue;
            part.join(edge.left, edge.right.terminal);
            credit[edge.left] += edge.right.mark;
        }
        for (const auto& star : graph.stars) {
            const int sign = uniform() < star.positive[mask] ? 1 : -1;
            int attached = -1;
            double charge = star.mass;
            for (const auto& arm : star.arms) {
                if (spin[arm.terminal] != sign || uniform() >= arm.p) continue;
                if (attached < 0) attached = arm.terminal;
                else part.join(attached, arm.terminal);
                charge += arm.mark;
            }
            if (attached >= 0) credit[attached] += charge;
        }
        Mass cluster{};
        for (int i = 0; i < terminals; ++i) cluster[part.find(i)] += credit[i];
        const double winner = *std::max_element(cluster.begin(), cluster.end());
        const double excess = winner - cluster[part.find(law.anchor)];
        const double delta = excess - mean;
        mean += delta / draw;
        variation += delta * (excess - mean);
    }
    return {mean, variation / (static_cast<double>(draws) * (draws - 1))};
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 2 || std::stoi(argv[1]) < 2) throw std::invalid_argument("expected iid draw count");
        const int draws = std::stoi(argv[1]);
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        std::uint64_t seed = 0;
        int direct = 0, stars = 0;
        while (std::cin >> seed >> direct >> stars) {
            if (direct < 0 || direct > 28 || stars < 0) throw std::runtime_error("invalid graph sizes");
            Graph graph;
            graph.read(direct, stars);
            const auto law = exact(graph);
            const auto excess = sample(graph, law, seed, draws);
            std::cout << law.anchored << ' ' << law.anchored + excess.mean << ' ' << excess.variance << '\n';
        }
        if (!std::cin.eof()) throw std::runtime_error("invalid graph header");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

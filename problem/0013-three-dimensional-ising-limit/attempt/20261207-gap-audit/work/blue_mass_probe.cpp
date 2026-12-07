// Use the CMR blue graph on two independent, zero-field physical spin replicas.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"

using Mass = std::array<double, 2>;

struct Observation {
    double total = 0, largest = 0, sum_squares = 0;
    Mass color{};
    std::array<double, 4> top{};

    void add(double weight, int overlap_color) {
        total += weight;
        sum_squares += weight * weight;
        largest = std::max(largest, weight);
        color[overlap_color] += weight;
        if (weight > top.back()) {
            for (auto &entry : top) {
                if (weight > entry) std::swap(weight, entry);
            }
        }
    }

    // Even the best split of the four largest terms can only be balanced by
    // the remaining total mass. This is an optional check on the one-cluster bound.
    double imbalance_lower_bound() const {
        double rest = total - top[0] - top[1] - top[2] - top[3];
        double best = largest;
        for (int mask = 0; mask < 8; ++mask) {
            double split = top[0];
            for (int i = 0; i < 3; ++i) {
                split += ((mask >> i) & 1 ? 1 : -1) * top[i + 1];
            }
            best = std::min(best, std::max(0., std::abs(split) - rest));
        }
        return best;
    }
};

struct BlueProbe {
    Components graph;
    std::vector<Mass> mass;
    std::vector<int> touched;
    Random rng;

    BlueProbe(int n, Bits seed) : graph(n), mass(n), rng{seed} {}

    std::array<Observation, 3> read(const Geometry &g, const Chain &a, const Chain &b,
                                    Bits threshold, double pilot) {
        graph.reset();
        for (auto edge : g.edges) {
            if (a.spin[edge.u] == a.spin[edge.v] && b.spin[edge.u] == b.spin[edge.v]
                && rng() < threshold) {
                graph.join(edge.u, edge.v);
            }
        }
        for (auto site : g.sites) {
            int root = graph.root(site.id);
            if (mass[root][0] + mass[root][1] == 0) touched.push_back(root);
            mass[root][site.window] += site.weight;
        }
        std::array<Observation, 3> observations{};
        for (int root : touched) {
            auto [x, y] = mass[root];
            int color = a.spin[root] != b.spin[root];
            observations[0].add(x*y/pilot, color);
            observations[1].add((x+y)*(x+y)/pilot, color);
            observations[2].add(x*x/pilot, color);
            mass[root] = {};
        }
        touched.clear();
        return observations;
    }
};

using Row = std::array<double, 15>;

void accumulate(Row &row, const Observation &obs, double cap, double imbalance) {
    const double s = obs.total, m = obs.largest, rest = s - m;
    const auto clip = [cap](double x) { return std::min(x, cap); };
    row[0] += clip(s)/2;
    row[1] += std::min(clip(s/2)*clip(s/2), clip(rest)*clip(s));
    row[2] += (clip(obs.color[0]) + clip(obs.color[1]))/2;
    row[3] += clip(obs.color[0])*clip(obs.color[1]);
    row[4] += (m >= cap || s >= 2*cap);
    row[5] += (rest >= cap && s >= 2*cap);
    row[6] += s;
    row[7] += m;
    double large = clip(std::max(s/2, m)), small = clip(std::min(s/2, rest));
    row[8] += (large + small)/2;
    row[9] += large*small;
    large = clip((s + imbalance)/2);
    small = clip((s - imbalance)/2);
    row[10] += (large + small)/2;
    row[11] += large*small;
    row[12] += s*s - obs.sum_squares;
    row[13] += s*s;
    row[14] += std::pow(std::max(2*m-s, 0.), 2);
}

int main(int argc, char **argv) {
    if (argc != 6 && argc != 7) return 1;
    int width = std::atoi(argv[1]), id = std::atoi(argv[2]);
    int burn = std::atoi(argv[3]), sweeps = std::atoi(argv[4]);
    double pilot = std::atof(argv[5]);
    if (width < 8 || width%8 || width > 128 || id < 0 || burn < 0 || sweeps < 1 || pilot <= 0) return 1;

    const int padding = argc == 7 ? std::atoi(argv[6]) : 1;
    if (padding < 1 || padding > 128 / width) return 1;
    const int host_width = width * padding;
    Geometry g(host_width);
    if (padding > 1) {
        Geometry original(width);
        g.sites = original.sites;
        const int shift = (host_width - width) / 2;
        for (auto &site : g.sites) {
            const int x = site.id % width + shift;
            const int y = site.id / width % width + shift;
            const int z = site.id / (width*width) + 2*shift;
            site.id = (z*host_width+y)*host_width+x;
        }
    }
    Random seeds{127492755538301ULL + Bits(width)*137981 + Bits(id)*4559099
                 + Bits(padding-1)*32003863};
    Chain first(g, g.edges, false, id%2, seeds());
    Chain second(g, g.edges, false, (id/2)%2, seeds());
    BlueProbe probe(g.volume, seeds());
    constexpr long double beta = .221654626L;
    const Bits physical = static_cast<Bits>(std::ldexp(-std::expm1(-2*beta), 64));
    const Bits blue = static_cast<Bits>(std::ldexp(-std::expm1(-4*beta), 64));
    const std::array<double, 12> caps{.03125,.0625,.125,.25,.375,.5,.625,.75,.875,1,2,4};
    std::array<std::array<Row, caps.size()>, 3> sums{};
    for (int step = -burn; step < sweeps; ++step) {
        first.sweep(physical);
        second.sweep(physical);
        if (step < 0) continue;
        auto observations = probe.read(g, first, second, blue, pilot);
        for (size_t k = 0; k < observations.size(); ++k) {
            const double imbalance = observations[k].imbalance_lower_bound();
            for (size_t j = 0; j < caps.size(); ++j) {
                accumulate(sums[k][j], observations[k], caps[j], imbalance);
            }
        }
    }
    std::cout << std::setprecision(14);
    for (size_t k = 0; k < sums.size(); ++k) {
        for (size_t j = 0; j < caps.size(); ++j) {
            std::cout << width << '\t' << id << '\t' << burn << '\t' << sweeps
                      << '\t' << pilot << '\t' << k << '\t' << caps[j];
            for (double value : sums[k][j]) std::cout << '\t' << value;
            std::cout << '\n';
        }
    }
}

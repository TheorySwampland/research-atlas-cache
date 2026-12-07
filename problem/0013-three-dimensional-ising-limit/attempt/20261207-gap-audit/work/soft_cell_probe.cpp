// Integrate cluster signs on the same free FK geometry as the hard-block study.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"

struct CellProbe {
    static constexpr int children = 4;
    static constexpr int configurations = 1 << children;
    using Mass = std::array<double, children + 1>;
    using Observation = std::array<double, 11>;
    std::vector<Mass> mass;
    std::vector<int> touched;

    explicit CellProbe(int volume) : mass(volume + 1) {}

    void read(const Geometry &geometry, Chain &chain) {
        for (const auto &site : geometry.sites) {
            int slot = 0;
            if (site.window) {
                const int w = geometry.width;
                const int x = site.id % w;
                const int y = (site.id / w) % w;
                slot = 1 + (2*x >= w) + 2*(2*y >= w);
            }
            const int root = chain.clusters.root(site.id);
            auto &weights = mass[root];
            if (std::all_of(weights.begin(), weights.end(), [](double m) { return m == 0; })) {
                touched.push_back(root);
            }
            weights[slot] += site.weight;
        }
    }

    void clear() {
        for (int root : touched) mass[root] = {};
        touched.clear();
    }

    Observation measure(double t) const {
        double left_log_z = 0, variance = 0, cross = 0, response = 0, saturation = 0;
        std::array<double, configurations> right_log_z{}, joint_log_z{};
        for (int root : touched) {
            const auto &weights = mass[root];
            const double x = weights[0];
            const double y = weights[1] + weights[2] + weights[3] + weights[4];
            const double magnetization = std::tanh(t*x);
            cross += x*y;
            variance += (x+y)*(x+y);
            left_log_z += std::log(std::cosh(t*x));
            response += y*magnetization;
            saturation += t*y*(t*x-magnetization);
            for (int signs = 0; signs < configurations; ++signs) {
                double signed_y = 0;
                for (int j = 0; j < children; ++j) {
                    signed_y += (signs & (1 << j)) ? -weights[j+1] : weights[j+1];
                }
                right_log_z[signs] += std::log(std::cosh(t*signed_y));
                joint_log_z[signs] += std::log(std::cosh(t*(x+signed_y)));
            }
        }
        double split_right = 0, split_joint = 0;
        for (int signs = 0; signs < configurations; ++signs) {
            split_right += std::exp(right_log_z[signs]) / configurations;
            split_joint += std::exp(joint_log_z[signs]) / configurations;
        }
        const double left = std::exp(left_log_z);
        return {variance, cross, left, std::exp(right_log_z.front()),
                std::exp(joint_log_z.front()), std::exp(joint_log_z.back()),
                split_right, split_joint, left*response, left*cross, left*saturation};
    }
};

#ifndef SOFT_CELL_PROBE_ONLY
int main(int argc, char **argv) {
    if (argc != 6) return 1;
    const int width = std::atoi(argv[1]), chain_id = std::atoi(argv[2]);
    const int burn = std::atoi(argv[3]), sweeps = std::atoi(argv[4]);
    const double pilot = std::atof(argv[5]);
    if (width%8 || width < 8 || width > 128 || chain_id < 0 || burn < 0 || sweeps < 1 || pilot <= 0) return 1;

    Geometry geometry(width);
    Random seeds{9471123891ULL + Bits(width)*10037 + Bits(chain_id)*1900157};
    Chain chain(geometry, geometry.edges, false, chain_id%2, seeds());
    CellProbe probe(geometry.volume);
    const Bits threshold = static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626L), 64));
    const std::array<double, 3> doses{1, 2, 3};
    std::array<CellProbe::Observation, doses.size()> sums{};
    for (int step = -burn; step < sweeps; ++step) {
        chain.sweep(threshold);
        if (step < 0) continue;
        probe.read(geometry, chain);
        for (size_t j = 0; j < doses.size(); ++j) {
            const auto observation = probe.measure(doses[j]/std::sqrt(pilot));
            for (size_t k = 0; k < observation.size(); ++k) sums[j][k] += observation[k];
        }
        probe.clear();
    }
    std::cout << std::setprecision(16);
    for (size_t j = 0; j < doses.size(); ++j) {
        std::cout << width << '\t' << chain_id << '\t' << burn << '\t' << sweeps
                  << '\t' << doses[j] << '\t' << pilot;
        for (double v : sums[j]) std::cout << '\t' << v;
        std::cout << '\n';
    }
}
#endif

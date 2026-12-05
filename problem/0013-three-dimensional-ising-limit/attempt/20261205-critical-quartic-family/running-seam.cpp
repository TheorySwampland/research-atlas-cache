// Build with clang++ -std=c++17 -O3 -DNDEBUG -I <directory-containing-fk.hpp>.
// CLI: L R beta strengths_csv burn samples seed, with strengths ordered from R=4 upward.
#define FOUR_WINDOW_MC_NO_MAIN
#include "four-window-mc.cpp"

namespace {

constexpr std::array seam_scales{4, 8, 16};
using OpenCounts = std::array<int, seam_scales.size()>;

std::vector<unsigned char> make_seam_levels(const Grid& grid, std::size_t levels) {
    std::vector<unsigned char> plane(grid.length);
    for (std::size_t level = 0; level < levels; ++level) {
        const int doubled_offset = seam_scales[level] / 2;
        // A bond between i and i+1 has twice the signed midpoint offset 2*i+2-L.
        plane[(grid.length - doubled_offset) / 2 - 1] = level + 1;
        plane[(grid.length + doubled_offset) / 2 - 1] = level + 1;
    }
    std::vector<unsigned char> assignment;
    assignment.reserve(grid.bonds.size());
    for (const auto [a, b] : grid.bonds) {
        const int stride = b - a;
        const int axis_coordinate = (a / stride) % grid.length;
        assignment.push_back(plane[axis_coordinate]);
    }
    return assignment;
}

struct SeamChain : Chain {
    const std::vector<unsigned char> seam_level;
    std::array<double, seam_scales.size() + 1> occupation_by_level{};

    SeamChain(const Grid& grid, double beta, const std::vector<double>& strengths, std::uint64_t seed)
        : Chain(grid, beta, seed), seam_level(make_seam_levels(grid, strengths.size())) {
        occupation_by_level[0] = occupation;
        for (std::size_t level = 0; level < strengths.size(); ++level) {
            occupation_by_level[level + 1] = -std::expm1(-2 * strengths[level]);
        }
    }

    OpenCounts sweep() {
        OpenCounts counts{};
        dsu.clear();
        for (std::size_t i = 0; i < grid.bonds.size(); ++i) {
            const auto [a, b] = grid.bonds[i];
            const unsigned level = seam_level[i];
            if (spin[a] == spin[b] && rng.unit() < occupation_by_level[level]) {
                if (level > 0) ++counts[level - 1];
                dsu.join(a, b);
            }
        }
        for (int u = 0; u < grid.volume; ++u) {
            if (dsu.p[u] < 0) color[u] = rng.bit();
        }
        for (int u = 0; u < grid.volume; ++u) {
            cluster[u] = dsu.root(u);
            spin[u] = color[cluster[u]];
        }
        return counts;
    }
};

void run_seam(int length, int side, double beta, const std::vector<double>& strengths, int burn,
              int samples, std::uint64_t seed) {
    const Grid grid(length, false);
    SeamChain chain(grid, beta, strengths, seed);
    const int offset = (length - 5 * side / 2) / 2;
    const std::vector<Geometry> placements{make_geometry(grid, side, {offset, offset, offset})};
    const auto weight = window_weight(side);
    ClusterMoments estimator(grid.volume);

    for (int i = 0; i < burn; ++i) chain.sweep();
    std::cout << "Vfk,Cfk,Wfk";
    for (std::size_t level = 0; level < strengths.size(); ++level) std::cout << ",N" << seam_scales[level];
    std::cout << '\n' << std::setprecision(17);
    for (int i = 0; i < samples; ++i) {
        const auto counts = chain.sweep();
        const auto moment = estimator.measure(placements, weight, chain.cluster);
        std::cout << moment.variance << ',' << moment.pair << ',' << moment.fourth;
        for (std::size_t level = 0; level < strengths.size(); ++level) std::cout << ',' << counts[level];
        std::cout << '\n';
    }
}

double nonnegative_coupling(std::string_view field) {
    std::size_t parsed;
    const double coupling = std::stod(std::string(field), &parsed);
    if (parsed != field.size() || !std::isfinite(coupling) || coupling < 0) {
        throw std::runtime_error("couplings must be finite and nonnegative");
    }
    return coupling;
}

std::vector<double> parse_strengths(std::string_view csv, std::size_t levels, double beta) {
    std::vector<double> strengths;
    while (true) {
        const auto comma = csv.find(',');
        const double strength = nonnegative_coupling(csv.substr(0, comma));
        if (strength > beta) throw std::runtime_error("each seam coupling must be at most beta");
        strengths.push_back(strength);
        if (comma == std::string_view::npos) break;
        csv.remove_prefix(comma + 1);
    }
    if (strengths.size() != levels) throw std::runtime_error("provide one seam coupling per level through R");
    return strengths;
}

} // namespace

#ifndef RUNNING_SEAM_NO_MAIN
int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    try {
        if (argc != 8) {
            throw std::runtime_error("usage: running-seam-mc L R beta strengths_csv burn samples seed");
        }
        const int length = parse_integer<int>(argv[1]);
        const int side = parse_integer<int>(argv[2]);
        const auto last = std::find(seam_scales.begin(), seam_scales.end(), side);
        if (last == seam_scales.end() || length <= 0 || length % side != 0 || length / side < 3) {
            throw std::runtime_error("R must be 4, 8, or 16, and L a multiple of R with L >= 3R");
        }
        if (std::int64_t(length) * length > std::numeric_limits<int>::max() / length) {
            throw std::runtime_error("L^3 exceeds the range of the lattice index");
        }
        const double beta = nonnegative_coupling(argv[3]);
        if (beta == 0) throw std::runtime_error("beta must be positive");
        const auto strengths = parse_strengths(argv[4], last - seam_scales.begin() + 1, beta);
        const int burn = parse_integer<int>(argv[5]);
        const int samples = parse_integer<int>(argv[6]);
        const auto seed = parse_integer<std::uint64_t>(argv[7]);
        if (burn < 0 || samples <= 0) throw std::runtime_error("expected burn >= 0 and samples > 0");
        run_seam(length, side, beta, strengths, burn, samples, seed);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

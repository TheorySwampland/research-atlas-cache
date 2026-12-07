// g++ -O3 -std=c++17 -pthread work/free_response.cpp -o /tmp/free_response
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <future>
#include <random>
#include <vector>

constexpr double coupling = 0.221654626;
constexpr int chain_count = 8;

struct ChainSample {
    std::vector<double> magnetization_squared;
    long long sites_flipped = 0;
};

using Estimate = std::array<double, 4>; // variance, fourth cumulant deficit, tilted variance, weight ESS / N

ChainSample simulate(int side, int chain, int budget) {
    const int volume = side * side * side;
    const int stride = side / 2;
    std::mt19937_64 random(20261207073821ULL + 10007ULL * side + chain);
    std::uniform_int_distribution<int> seed_site(0, volume - 1);
    const auto bond_cutoff = static_cast<std::uint64_t>(
        -std::expm1(-2 * coupling) * std::ldexp(1.0L, 64));
    auto index = [side](int x, int y, int z) { return (x * side + y) * side + z; };

    std::vector<double> weight(volume);
    constexpr std::array<std::array<int, 3>, 4> corners{
        {{0, 0, 0}, {0, 1, 1}, {1, 0, 1}, {1, 1, 0}}};
    for (const auto& corner : corners) {
        std::vector<double> window(volume);
        double total = 0;
        for (int x = 0; x < side; ++x) for (int y = 0; y < side; ++y) for (int z = 0; z < side; ++z) {
            const int position[] = {x, y, z};
            double value = 1;
            for (int axis = 0; axis < 3; ++axis) {
                const double u = 6 * ((position[axis] + 0.5) / side - (0.25 + 0.5 * corner[axis]));
                value *= std::abs(u) < 1 ? std::exp(1 - 1 / (1 - u * u)) : 0;
            }
            window[index(x, y, z)] = value;
            total += value;
        }
        for (int i = 0; i < volume; ++i) weight[i] += window[i] / total;
    }

    std::vector<std::array<int, 6>> neighbors(volume);
    std::vector<int> degree(volume), queue(volume), spin(volume);
    double magnetization = 0;
    for (int x = 0; x < side; ++x) for (int y = 0; y < side; ++y) for (int z = 0; z < side; ++z) {
        const int i = index(x, y, z);
        for (int step : {-1, 1}) {
            if (x + step >= 0 && x + step < side) neighbors[i][degree[i]++] = index(x + step, y, z);
            if (y + step >= 0 && y + step < side) neighbors[i][degree[i]++] = index(x, y + step, z);
            if (z + step >= 0 && z + step < side) neighbors[i][degree[i]++] = index(x, y, z + step);
        }
        spin[i] = chain % 2 == 0 ? 1 : ((random() & 1) ? 1 : -1);
        magnetization += weight[i] * spin[i];
    }

    // A fixed number of Wolff steps separates readings, regardless of cluster sizes.
    const int warmup = budget * 16 * side * side;
    const int keep = budget * 64 * side * side;
    ChainSample sample;
    sample.magnetization_squared.reserve(keep / stride);
    for (int update = 0; update < warmup + keep; ++update) {
        const int seed = seed_site(random), old_spin = spin[seed];
        queue[0] = seed;
        spin[seed] = -old_spin;
        int size = 1;
        double cluster_weight = 0;
        for (int cursor = 0; cursor < size; ++cursor) {
            const int i = queue[cursor];
            cluster_weight += weight[i];
            for (int k = 0; k < degree[i]; ++k) {
                const int j = neighbors[i][k];
                if (spin[j] == old_spin && random() < bond_cutoff) {
                    spin[j] = -old_spin;
                    queue[size++] = j;
                }
            }
        }
        magnetization -= 2 * old_spin * cluster_weight;
        if (update >= warmup) {
            sample.sites_flipped += size;
            if ((update - warmup + 1) % stride == 0)
                sample.magnetization_squared.push_back(magnetization * magnetization);
        }
    }
    double check = 0;
    for (int i = 0; i < volume; ++i) check += spin[i] * weight[i];
    if (std::abs(check - magnetization) > 1e-8) std::abort();
    return sample;
}

Estimate measure(const std::vector<ChainSample>& samples, int omitted) {
    int count = 0;
    double sum = 0, sum_squared = 0;
    for (int k = 0; k < chain_count; ++k) {
        if (k == omitted) continue;
        for (double q : samples[k].magnetization_squared) {
            ++count;
            sum += q;
            sum_squared += q * q;
        }
    }
    const double variance = sum / count;
    double weights = 0, weighted_sum = 0, weights_squared = 0;
    for (int k = 0; k < chain_count; ++k) {
        if (k == omitted) continue;
        for (double q : samples[k].magnetization_squared) {
            const double a = std::exp(q / (4 * variance));
            weights += a;
            weighted_sum += a * q;
            weights_squared += a * a;
        }
    }
    return {variance, 3 - sum_squared / (count * variance * variance),
            weighted_sum / (weights * variance), weights * weights / (weights_squared * count)};
}

int main(int argc, char** argv) {
    const int budget = argc > 1 ? std::atoi(argv[1]) : 1;
    if (budget < 1 || budget > 20) return 2;
    std::vector<int> sides;
    for (int i = 2; i < argc; ++i) sides.push_back(std::atoi(argv[i]));
    if (sides.empty()) sides = {12, 20, 32};
    std::puts("L\tN\tflips_per_site_per_chain\tVarS\tse_VarS\td0\tse_d0\tv_1/4\tse_v\tweight_ESS_fraction\tse_ESS");
    for (int side : sides) {
        if (side < 8 || side > 128 || side % 4) return 2;
        std::vector<std::future<ChainSample>> jobs;
        for (int k = 0; k < chain_count; ++k)
            jobs.push_back(std::async(std::launch::async, simulate, side, k, budget));
        std::vector<ChainSample> samples;
        for (auto& job : jobs) samples.push_back(job.get());

        const Estimate full = measure(samples, -1);
        Estimate mean{}, squared_deviations{};
        std::array<Estimate, chain_count> jackknife;
        for (int k = 0; k < chain_count; ++k) {
            jackknife[k] = measure(samples, k);
            for (int j = 0; j < 4; ++j) mean[j] += jackknife[k][j] / chain_count;
        }
        for (const auto& estimate : jackknife)
            for (int j = 0; j < 4; ++j)
                squared_deviations[j] += (estimate[j] - mean[j]) * (estimate[j] - mean[j]);
        long long flips = 0;
        for (const auto& sample : samples) flips += sample.sites_flipped;
        std::printf("%d\t%zu\t%.2f", side, chain_count * samples[0].magnetization_squared.size(),
                    double(flips) / (chain_count * side * side * side));
        for (int j = 0; j < 4; ++j)
            std::printf("\t%.7f\t%.7f", full[j], std::sqrt(squared_deviations[j] * (chain_count - 1) / chain_count));
        std::puts("");
        std::fflush(stdout);
    }
}

#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

namespace {

constexpr int half_size = 4;
constexpr int dipole_bins = 1025;
constexpr int sum_bins = 65;
constexpr double empty = -std::numeric_limits<double>::infinity();

struct Half {
    int sum = 0;
    std::array<int, 3> dipole{};
    double log_mass = 0;
    double mass = 0;
};

void enumerate(int corner, int end, const Half& state,
               const std::array<double, 9>& child_log_probability,
               std::vector<Half>& destination) {
    if (corner == end) {
        Half complete = state;
        complete.mass = std::exp(complete.log_mass);
        destination.push_back(complete);
        return;
    }
    for (int index = 0; index < 9; ++index) {
        const int s = 2 * index - 8;
        Half next = state;
        next.sum += s;
        for (int axis = 0; axis < 3; ++axis) {
            next.dipole[axis] += (1 - 2 * ((corner >> (2 - axis)) & 1)) * s;
        }
        next.log_mass += child_log_probability[index];
        enumerate(corner + 1, end, next, child_log_probability, destination);
    }
}

double logadd(double left, double right) {
    if (left == empty) return right;
    const auto [low, high] = std::minmax(left, right);
    return high + std::log1p(std::exp(low - high));
}

template<bool logarithmic>
std::vector<double> histogram(const std::vector<Half>& first, const std::vector<Half>& second) {
    std::vector<double> bins(sum_bins * dipole_bins, logarithmic ? empty : 0);
    for (const Half& left : first) {
        for (const Half& right : second) {
            const int sx = left.dipole[0] + right.dipole[0];
            const int sy = left.dipole[1] + right.dipole[1];
            const int sz = left.dipole[2] + right.dipole[2];
            const int dipole_bin = (sx * sx + sy * sy + sz * sz) / 4;
            const int sum_bin = (left.sum + right.sum + 64) / 2;
            double& bin = bins[sum_bin * dipole_bins + dipole_bin];
            if constexpr (logarithmic) {
                bin = logadd(bin, left.log_mass + right.log_mass);
            } else {
                bin += left.mass * right.mass;
            }
        }
    }
    if constexpr (!logarithmic) {
        for (double& bin : bins) bin = bin > 0 ? std::log(bin) : empty;
    }
    return bins;
}

} // namespace

int main() {
    try {
        std::array<double, 9> log_probability{};
        for (double& log_mass : log_probability) {
            if (!(std::cin >> log_mass) || !std::isfinite(log_mass) || log_mass > 0) {
                throw std::runtime_error("expected nine finite log probabilities");
            }
        }
        std::vector<Half> first;
        std::vector<Half> second;
        enumerate(0, half_size, {}, log_probability, first);
        enumerate(half_size, 2 * half_size, {}, log_probability, second);
        // Use direct positive sums in the well-scaled range and retain every
        // nonzero coefficient in log form when products could underflow.
        const bool logarithmic = 8 * *std::min_element(log_probability.begin(), log_probability.end()) < -660;
        const auto bins = logarithmic ? histogram<true>(first, second) : histogram<false>(first, second);
        std::cout << std::setprecision(17);
        for (int s = 0; s < sum_bins; ++s) {
            for (int d = 0; d < dipole_bins; ++d) {
                const double log_mass = bins[s * dipole_bins + d];
                if (log_mass != empty) std::cout << 2 * s - 64 << ' ' << 4 * d << ' ' << log_mass << '\n';
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

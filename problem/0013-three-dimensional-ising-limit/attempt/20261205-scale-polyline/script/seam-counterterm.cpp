// Reuse the ancestral tables and conditional split method. The reference
// executable's entry point is unused here; its implicit return is main-only.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main centered_seam_baseline_main
#include "centered-seam.cpp"
#undef main
#pragma GCC diagnostic pop

namespace {

constexpr std::array<double, 3> temperatures{0.25, 0.5, 1.0};
constexpr std::array<int, 4> even_corners{0, 3, 5, 6};
constexpr std::array<int, 4> odd_corners{1, 2, 4, 7};

struct Polynomial {
    std::vector<double> mass;
    double log_scale = 0;

    double log_coefficient(int positive) const {
        if (!(mass[positive] > 0)) throw std::runtime_error("nonpositive fixed-sum coefficient");
        return log_scale + std::log(mass[positive]);
    }
};

std::vector<double> convolve(const std::vector<double>& first, const std::vector<double>& second) {
    std::vector<double> result(first.size() + second.size() - 1);
    for (std::size_t i = 0; i < first.size(); ++i) {
        const double scale = first[i];
        for (std::size_t j = 0; j < second.size(); ++j) result[i+j] += scale * second[j];
    }
    return result;
}

class Partition {
public:
    Partition(std::ifstream& input, int last) : radial(last + 1), baseline(last + 1) {
        for (int j = 1; j <= last; ++j) {
            double d, a, u;
            if (!(input >> d >> a >> u) || !(d > 0)) throw std::runtime_error("invalid radial parameters");
            const int volume = 1 << (3*j);
            radial[j].mass.resize(volume + 1);
            for (int k = 0; k <= volume; ++k) {
                const double m = (2*k - volume) / d;
                radial[j].mass[k] = m*m * (a - u*m*m);
            }
            radial[j].log_scale = *std::max_element(radial[j].mass.begin(), radial[j].mass.end());
            for (double& value : radial[j].mass) value = std::exp(value - radial[j].log_scale);
        }
        std::vector<double> field(1 << (3*last));
        for (int j = 1; j <= last; ++j) baseline[j] = polynomial(j, field.data(), 0, false);
    }

    Polynomial polynomial(int j, const double* field, double t, bool reuse = true) const {
        const int volume = 1 << (3*j);
        if (reuse && std::none_of(field, field + volume, [](double h) { return h != 0; })) return baseline[j];
        Polynomial value{{1.}, 0.};
        if (j == 1) {
            value.mass.resize(9);
            for (int n = 0; n < 8; ++n) {
                const double positive = std::exp(t * field[n]) / 2;
                const double negative = std::exp(-t * field[n]) / 2;
                for (int k = n + 1; k > 0; --k) {
                    value.mass[k] = value.mass[k] * negative + value.mass[k-1] * positive;
                }
                value.mass[0] *= negative;
            }
        } else {
            for (int child = 0; child < 8; ++child) {
                const auto sub = polynomial(j - 1, field + child * (volume / 8), t, reuse);
                value.mass = convolve(value.mass, sub.mass);
                value.log_scale += sub.log_scale;
            }
        }
        double total = 0;
        for (int k = 0; k <= volume; ++k) {
            value.mass[k] *= radial[j].mass[k];
            total += value.mass[k];
        }
        if (!(total > 0) || !std::isfinite(total)) throw std::runtime_error("invalid polynomial normalization");
        for (double& coefficient : value.mass) coefficient /= total;
        value.log_scale += radial[j].log_scale + std::log(total);
        return value;
    }

    double baseline_log(int j, int positive) const { return baseline[j].log_coefficient(positive); }

    double verify_bottom() const {
        constexpr std::array<double, 8> field{0.2, -0.1, 0.0, 0.8, 0.3, -0.4, 0.1, -0.9};
        double max_error = 0;
        for (double t : temperatures) {
            const auto result = polynomial(1, field.data(), t);
            std::array<double, 9> exact{};
            for (unsigned mask = 0; mask < 256; ++mask) {
                double exponent = 0;
                for (int i = 0; i < 8; ++i) exponent += t * field[i] * (((mask >> i) & 1) ? 1 : -1);
                const int positive = std::popcount(mask);
                exact[positive] += std::exp(exponent) / 256;
            }
            for (int k = 0; k < 9; ++k) {
                const double truth = std::log(exact[k] * radial[1].mass[k]) + radial[1].log_scale;
                max_error = std::max(max_error, std::abs(truth - result.log_coefficient(k)));
            }
        }
        if (max_error > 2e-13) throw std::runtime_error("bottom polynomial failed direct enumeration");
        return max_error;
    }

private:
    std::vector<Polynomial> radial, baseline;
};

class IntegratedSampler {
public:
    IntegratedSampler(const Model& model, const Partition& partition, std::uint64_t seed)
        : model(model), partition(partition), rng(seed), side(model.side), depth(model.depth),
          octant_volume(1 << (3*(depth-1))), spins(8*octant_volume), field(8*octant_volume),
          aggregates(octant_volume) {
        for (unsigned mask = 0; mask < 256; ++mask) masks[std::popcount(mask)].push_back(mask);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    const int corner = i / octant_volume;
                    for (int k = 0; k < 4; ++k) {
                        const int target = even_corners[k];
                        const double weight = axis(x, target >> 2) * axis(y, (target >> 1) & 1) * axis(z, target & 1);
                        if (weight == 0) continue;
                        if (corner != target) throw std::runtime_error("window left its even octant");
                        windows[k].push_back({i, weight});
                    }
                    for (const int other : {site((x+1)%side, y, z), site(x, (y+1)%side, z), site(x, y, (z+1)%side)}) {
                        const int other_corner = other / octant_volume;
                        if (corner == other_corner) continue;
                        const bool odd = (std::popcount(static_cast<unsigned>(corner)) % 2) != 0;
                        if ((std::popcount(static_cast<unsigned>(other_corner)) % 2) == odd) {
                            throw std::runtime_error("invalid seam parity");
                        }
                        edges.push_back(odd ? Edge{other, i} : Edge{i, other});
                    }
                }
            }
        }
        if (edges.size() != static_cast<std::size_t>(6*side*side)) throw std::runtime_error("wrong seam count");
        for (auto& window : windows) {
            double sum = 0;
            for (const auto point : window) sum += point.weight;
            for (auto& point : window) point.weight /= sum;
        }
    }

    std::array<double, 10> draw(bool check) {
        const int root_count = model.root.sample(rng);
        std::array<int, 8> count{};
        model.partition(depth, 2, root_count, count.data(), rng);
        std::array<double, 8> means{};
        for (int k = 0; k < 8; ++k) means[k] = (2. * count[k] - octant_volume) / octant_volume;
        for (const int k : even_corners) descend(depth-1, count[k], spins.data() + k*octant_volume);
        std::array<double, 4> marks{};
        double c = 0, f = 1;
        for (int k = 0; k < 4; ++k) {
            for (const auto point : windows[k]) marks[k] += point.weight * spins[point.site];
            for (int h = 0; h < k; ++h) c += marks[h] * marks[k] / 6;
            f *= marks[k];
        }
        std::fill(field.begin(), field.end(), 0.);
        for (const auto edge : edges) {
            field[edge.odd] += model.beta * (spins[edge.even] - means[edge.even / octant_volume]);
        }
        double variance = 0;
        std::array<double, 3> log_values{};
        double zero_log = 0, plus_log = 0, minus_log = 0;
        constexpr double step = 1e-3;
        for (const int k : odd_corners) {
            const auto [odd_variance, field_sum] = conditional_variance(k, count[k], means[k]);
            variance += odd_variance;
            const double* h = field.data() + k*octant_volume;
            const double base = partition.baseline_log(depth-1, count[k]);
            const auto free_energy = [&](double t) {
                const auto poly = partition.polynomial(depth-1, h, t);
                return poly.log_coefficient(count[k]) - base - t*means[k]*field_sum;
            };
            for (int i = 0; i < 3; ++i) log_values[i] += free_energy(temperatures[i]);
            if (check) {
                zero_log += free_energy(0);
                plus_log += free_energy(step);
                minus_log += free_energy(-step);
            }
        }
        if (variance < -1e-8 || *std::min_element(log_values.begin(), log_values.end()) < -1e-8) {
            throw std::runtime_error("negative variance or Jensen free energy");
        }
        const double second_error = check ? (plus_log + minus_log - 2*zero_log) / (step*step) - variance : 0;
        if (check && (std::abs(zero_log) > 1e-10 || std::abs(second_error) > 1e-3 * std::max(1., variance))) {
            throw std::runtime_error("fixed-sum free energy failed the zero-field or curvature check");
        }
        const double root_mean = (2. * root_count - 8*octant_volume) / (8*octant_volume);
        return {c, f, variance, log_values[0], log_values[1], log_values[2], root_mean*root_mean,
                zero_log, second_error, check ? partition.verify_bottom() : 0};
    }

private:
    const Model& model;
    const Partition& partition;
    std::mt19937_64 rng;
    int side, depth, octant_volume;
    std::vector<int> spins;
    std::vector<double> field, aggregates;
    std::vector<Edge> edges;
    std::array<std::vector<WindowEntry>, 4> windows;
    std::array<std::vector<unsigned>, 9> masks;

    int site(int x, int y, int z) const {
        int index = 0;
        for (int bit = depth-1; bit >= 0; --bit) {
            index = 8*index + 4*((x >> bit) & 1) + 2*((y >> bit) & 1) + ((z >> bit) & 1);
        }
        return index;
    }

    double axis(int coordinate, int offset) const {
        const int center = side/4 + offset*side/2;
        const int direct = std::abs(coordinate-center);
        const int distance = std::min(direct, side-direct);
        if (6*distance >= side) return 0;
        const double p = 6.*distance/side;
        return std::exp(1 - 1/(1-p*p));
    }

    void descend(int j, int count, int* destination) {
        if (j == 1) {
            const auto& choices = masks[count];
            std::uniform_int_distribution<std::size_t> uniform(0, choices.size()-1);
            const unsigned mask = choices[uniform(rng)];
            for (int i = 0; i < 8; ++i) destination[i] = ((mask >> i) & 1) ? 1 : -1;
            return;
        }
        std::array<int, 8> counts{};
        model.partition(j, 2, count, counts.data(), rng);
        const int volume = 1 << (3*(j-1));
        for (int i = 0; i < 8; ++i) descend(j-1, counts[i], destination + i*volume);
    }

    std::array<double, 2> conditional_variance(int corner, int count, double mean) {
        const double* h = field.data() + corner*octant_volume;
        std::copy(h, h+octant_volume, aggregates.begin());
        double prev = 0;
        for (const double value : aggregates) prev += value*value;
        double variance = prev*(1-mean*mean);
        int length = octant_volume;
        for (int j = 1; j < depth; ++j) {
            double squares = 0;
            for (int i = 0; i < length / 8; ++i) {
                double sum = 0;
                for (int child = 0; child < 8; ++child) sum += aggregates[8*i+child];
                aggregates[i] = sum;
                squares += sum*sum;
            }
            const double correlation = model.fixed_child_correlations[count*depth + j];
            variance += (squares-prev)*(correlation-mean*mean);
            prev = squares;
            length /= 8;
        }
        return {variance, aggregates[0]};
    }
};

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 6) throw std::runtime_error("expected table, radial levels, seed, draws, and output");
        std::ifstream cdf(argv[1], std::ios::binary);
        std::ifstream potentials(argv[2]);
        const Model model(cdf);
        const Partition partition(potentials, model.depth-1);
        IntegratedSampler sampler(model, partition, std::stoull(argv[3]));
        std::ofstream output(argv[5], std::ios::binary);
        const int draws = std::stoi(argv[4]);
        for (int i = 0; i < draws; ++i) {
            const auto row = sampler.draw(i == 0);
            output.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
        if (!output) throw std::runtime_error("could not write sample rows");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {

class FreeOctant {
public:
    FreeOctant(int side, double beta, std::uint64_t seed, const std::vector<double>& couplings)
        : n_(side*side*side), cutoff_(static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53)),
          rng_(seed), spin_(n_), color_(n_), parent_(n_), mass_(n_), counts_(n_+1), masses_(n_+1),
          rates_(couplings.size(), std::vector<std::pair<double, double>>(n_+1)) {
        const auto site = [side](int x, int y, int z) { return (x*side+y)*side+z; };
        const auto bump = [side](int coordinate) {
            const int d = std::abs(coordinate-side/2);
            if (3*d >= side) return 0.;
            const double r = 3.*d/side;
            return std::exp(1 - 1/(1-r*r));
        };
        double total = 0;
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x,y,z);
                    if (x+1 < side) edges_.emplace_back(i,site(x+1,y,z));
                    if (y+1 < side) edges_.emplace_back(i,site(x,y+1,z));
                    if (z+1 < side) edges_.emplace_back(i,site(x,y,z+1));
                    const double w = bump(x)*bump(y)*bump(z);
                    if (w > 0) {
                        mark_.emplace_back(i,w);
                        total += w;
                    }
                }
            }
        }
        if (edges_.size() != static_cast<std::size_t>(3*side*side*(side-1))) {
            throw std::runtime_error("incorrect free octant edge count");
        }
        for (auto& entry : mark_) entry.second /= total;
        for (std::size_t i = 0; i < rates_.size(); ++i) {
            for (int s = 1; s <= n_; ++s) {
                const double x = s*couplings[i];
                const double u = std::sinh(x/2);
                rates_[i][s] = {std::log1p(2*u*u), std::tanh(x)};
            }
        }
        for (auto& s : spin_) s = rng_() >> 63;
    }

    void sweep() {
        std::fill(parent_.begin(),parent_.end(),-1);
        for (const auto [a,b] : edges_) {
            if (spin_[a] == spin_[b] && (rng_() >> 11) < cutoff_) join(a,b);
        }
        for (int i = 0; i < n_; ++i) {
            if (parent_[i] < 0) color_[i] = rng_() >> 63;
        }
        for (int i = 0; i < n_; ++i) spin_[i] = color_[root(i)];
    }

    void accumulate(std::vector<double>& rows) {
        std::fill(mass_.begin(),mass_.end(),0.);
        sizes_.clear();
        for (const auto [i,w] : mark_) mass_[root(i)] += w;
        for (int i = 0; i < n_; ++i) {
            if (parent_[i] >= 0) continue;
            const int s = -parent_[i];
            if (counts_[s] == 0) sizes_.push_back(s);
            ++counts_[s];
            masses_[s] += mass_[i];
            rows[0] += s*mass_[i];
            rows[1] += static_cast<double>(s)*s;
            rows[2] += mass_[i]*mass_[i];
        }
        for (std::size_t i = 0; i < rates_.size(); ++i) {
            double log_normalizer = 0;
            double plus_field_mean = 0;
            for (const int s : sizes_) {
                const auto [log_cosh,tanh] = rates_[i][s];
                log_normalizer += counts_[s]*log_cosh;
                plus_field_mean += masses_[s]*tanh;
            }
            const double z = std::exp(log_normalizer);
            rows[3+2*i] += z;
            rows[4+2*i] += z*plus_field_mean;
        }
        for (const int s : sizes_) {
            counts_[s] = 0;
            masses_[s] = 0;
        }
    }

private:
    int n_;
    std::uint64_t cutoff_;
    std::mt19937_64 rng_;
    std::vector<unsigned char> spin_;
    std::vector<unsigned char> color_;
    std::vector<int> parent_;
    std::vector<double> mass_;
    std::vector<int> counts_;
    std::vector<double> masses_;
    std::vector<int> sizes_;
    std::vector<std::pair<int,int>> edges_;
    std::vector<std::pair<int,double>> mark_;
    std::vector<std::vector<std::pair<double,double>>> rates_;

    int root(int i) {
        while (parent_[i] >= 0) {
            if (parent_[parent_[i]] >= 0) parent_[i] = parent_[parent_[i]];
            i = parent_[i];
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (parent_[a] > parent_[b]) std::swap(a,b);
        parent_[a] += parent_[b];
        parent_[b] = a;
    }
};

} // namespace

int main(int argc, char** argv) {
    try {
        constexpr int bins = 16;
        if (argc < 7) {
            throw std::invalid_argument("expected side beta seed burn kept and nonnegative physical fields");
        }
        const int side = std::stoi(argv[1]);
        const double beta = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]);
        const int kept = std::stoi(argv[5]);
        if (side < 4 || side > 64 || side%2 || !(beta >= 0) || !std::isfinite(beta)
            || burn < 0 || kept < bins || kept % bins) {
            throw std::invalid_argument("invalid side, coupling or sampling length");
        }
        std::vector<double> fields;
        for (int i = 6; i < argc; ++i) {
            const double field = std::stod(argv[i]);
            if (!(field >= 0) || !std::isfinite(field)) throw std::invalid_argument("invalid field");
            fields.push_back(field);
        }
        FreeOctant chain(side,beta,seed,fields);
        for (int i = 0; i < burn; ++i) chain.sweep();
        std::cout << std::setprecision(17);
        for (int b = 0; b < bins; ++b) {
            std::vector<double> stats(3+2*fields.size());
            for (int i = 0; i < kept/bins; ++i) {
                chain.sweep();
                chain.accumulate(stats);
            }
            for (std::size_t j = 0; j < stats.size(); ++j) {
                if (j) std::cout << ' ';
                std::cout << stats[j]/(kept/bins);
            }
            std::cout << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

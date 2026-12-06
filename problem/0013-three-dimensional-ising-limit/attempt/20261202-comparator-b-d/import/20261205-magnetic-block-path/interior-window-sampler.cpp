#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

namespace {

constexpr std::array marked_corners{0, 3, 5, 6};
constexpr std::array pairs{
    std::pair{0, 0}, std::pair{1, 1}, std::pair{2, 2}, std::pair{3, 3},
    std::pair{0, 1}, std::pair{0, 2}, std::pair{0, 3},
    std::pair{1, 2}, std::pair{1, 3}, std::pair{2, 3}
};
using Marks = std::array<double, 4>;
using Moments = std::array<double, 13>;
using WeightedSite = std::pair<int, double>;

struct TimeSlice {
    Moments values{};
    Marks signed_windows{};

    void add(const Marks& mass, int sign) {
        for (std::size_t p = 0; p < pairs.size(); ++p) {
            const auto [a, b] = pairs[p];
            values[p] += mass[a]*mass[b];
        }
        values[12] += mass[0]*mass[1]*mass[2]*mass[3];
        for (int k = 0; k < 4; ++k) signed_windows[k] += sign*mass[k];
    }

    Moments finish() {
        values[10] = values[4]*values[9] + values[5]*values[8] + values[6]*values[7] - 2*values[12];
        values[11] = signed_windows[0]*signed_windows[1]*signed_windows[2]*signed_windows[3];
        return values;
    }
};

class Windows {
public:
    Windows(int host, int scale) {
        std::vector<std::pair<int, double>> axis;
        double sum = 0;
        for (int d = -scale/6; d <= scale/6; ++d) {
            if (6*std::abs(d) >= scale) continue;
            const double r = 6.*d/scale;
            const double w = std::exp(1-1/(1-r*r));
            axis.emplace_back(d,w);
            sum += w;
        }
        for (auto& entry : axis) entry.second /= sum;
        const int origin = host/2-scale/4;
        for (int k = 0; k < 4; ++k) {
            const int c = marked_corners[k];
            const int cx = origin+scale/2*(c>>2);
            const int cy = origin+scale/2*((c>>1)&1);
            const int cz = origin+scale/2*(c&1);
            for (const auto [dx, wx] : axis) {
                for (const auto [dy, wy] : axis) {
                    for (const auto [dz, wz] : axis) {
                        const int x = cx+dx, y = cy+dy, z = cz+dz;
                        if (std::min({x,y,z}) < 0 || std::max({x,y,z}) >= host) {
                            throw std::runtime_error("fixed window left the host volume");
                        }
                        sites[k].emplace_back((x*host+y)*host+z, wx*wy*wz);
                    }
                }
            }
        }
    }

    std::array<std::vector<WeightedSite>,4> sites;
};

class Chain {
public:
    Chain(int side, bool periodic, double beta, std::uint64_t seed)
        : n_(side*side*side), cutoff_(static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53)),
          rng_(seed), spin_(n_), color_(n_), parent_(n_), mass_(n_) {
        const auto site = [side](int x,int y,int z) {return (x*side+y)*side+z;};
        const int count = 3*side*side*(periodic ? side : side-1);
        edges_.reserve(count);
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int a = site(x,y,z);
                    if (periodic || x+1 < side) edges_.emplace_back(a,site((x+1)%side,y,z));
                    if (periodic || y+1 < side) edges_.emplace_back(a,site(x,(y+1)%side,z));
                    if (periodic || z+1 < side) edges_.emplace_back(a,site(x,y,(z+1)%side));
                }
            }
        }
        if (edges_.size() != static_cast<std::size_t>(count)) {
            throw std::runtime_error("incorrect host edge count");
        }
        for (auto& s : spin_) s = rng_()>>63;
    }

    void sweep() {
        std::fill(parent_.begin(),parent_.end(),-1);
        for (const auto [a,b] : edges_) {
            if (spin_[a] == spin_[b] && (rng_()>>11) < cutoff_) join(a,b);
        }
        for (int i = 0; i < n_; ++i) {
            if (parent_[i] < 0) color_[i] = rng_()>>63;
        }
        for (int i = 0; i < n_; ++i) spin_[i] = color_[root(i)];
    }

    Moments measure(const Windows& window) {
        touched_.clear();
        for (int k = 0; k < 4; ++k) {
            for (const auto [site,w] : window.sites[k]) {
                const int r = root(site);
                auto& mass = mass_[r];
                if (mass[0] == 0 && mass[1] == 0 && mass[2] == 0 && mass[3] == 0) touched_.push_back(r);
                mass[k] += w;
            }
        }
        TimeSlice input;
        for (const int r : touched_) {
            input.add(mass_[r], 2*color_[r]-1);
            mass_[r].fill(0);
        }
        return input.finish();
    }

private:
    int n_;
    std::uint64_t cutoff_;
    std::mt19937_64 rng_;
    std::vector<unsigned char> spin_;
    std::vector<unsigned char> color_;
    std::vector<int> parent_;
    std::vector<Marks> mass_;
    std::vector<std::pair<int,int>> edges_;
    std::vector<int> touched_;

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

void self_test() {
    constexpr std::array<Marks,3> masses{{{.4,.2,.1,.7},{.6,.1,.8,.2},{0.,.7,.1,.1}}};
    TimeSlice exact;
    for (const auto& m : masses) exact.add(m,1);
    const auto columns = exact.finish();
    double four = 0;
    for (unsigned int b = 0; b < (1u<<masses.size()); ++b) {
        TimeSlice signed_draw;
        for (std::size_t j = 0; j < masses.size(); ++j) {
            signed_draw.add(masses[j], b & (1u<<j) ? 1 : -1);
        }
        four += signed_draw.finish()[11]/(1u<<masses.size());
    }
    if (std::abs(four-columns[10]) > 1e-14) throw std::runtime_error("FK signed enumeration mismatch");
    for (bool periodic : {false,true}) {
        Chain chain(16,periodic,0,198177);
        const Windows window(16,8);
        double v=0;
        for (const auto& e : window.sites.front()) v += e.second*e.second;
        for (int k=0; k<8; ++k) {
            chain.sweep();
            const auto m=chain.measure(window);
            for (int j=0; j<4; ++j) {
                if (std::abs(m[j]-v)>1e-14) throw std::runtime_error("independent window variance mismatch");
            }
            for (int j=4; j<=10; ++j) {
                if (m[j]!=0) throw std::runtime_error("independent disjoint windows must factor");
            }
        }
    }
}

} // namespace

#ifndef INTERIOR_WINDOW_SAMPLER_LIBRARY
int main(int argc, char** argv) {
    try {
        constexpr int bins=16;
        if (argc==2 && std::string_view(argv[1])=="--self-test") {
            self_test();
            return 0;
        }
        if (argc<8) throw std::runtime_error("expected host boundary beta seed burn kept window_scales");
        const int host=std::stoi(argv[1]);
        const std::string_view boundary=argv[2];
        const double beta=std::stod(argv[3]);
        const auto seed=std::stoull(argv[4]);
        const int burn=std::stoi(argv[5]),kept=std::stoi(argv[6]);
        if (host<8 || host>64 || host%4 || !(beta>=0) || !std::isfinite(beta)
            || (boundary!="free" && boundary!="periodic") || burn<0 || kept<bins || kept%bins) {
            throw std::runtime_error("invalid host settings");
        }
        std::vector<Windows> windows;
        for (int i=7; i<argc; ++i) {
            const int scale=std::stoi(argv[i]);
            if (scale<8 || scale%4 || scale>host) throw std::runtime_error("invalid window scale");
            windows.emplace_back(host,scale);
        }
        Chain chain(host,boundary=="periodic",beta,seed);
        for (int j=0; j<burn; ++j) chain.sweep();
        std::cout << std::setprecision(17);
        for (int b=0; b<bins; ++b) {
            std::vector<Moments> sum(windows.size());
            for (int sweep=0; sweep<kept/bins; ++sweep) {
                chain.sweep();
                for (std::size_t i=0; i<windows.size(); ++i) {
                    const auto m=chain.measure(windows[i]);
                    for (std::size_t j=0; j<m.size(); ++j) sum[i][j] += m[j];
                }
            }
            bool first=true;
            for (const auto& line : sum) {
                for (const double v : line) {
                    if (!first) std::cout << ' ';
                    std::cout << v/(kept/bins);
                    first=false;
                }
            }
            std::cout << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

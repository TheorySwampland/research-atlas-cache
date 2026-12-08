#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int chains = 4;
using Labels = std::vector<std::uint32_t>;

struct Site {
    int index, code;
};

struct Window {
    int width;
    std::vector<Site> sites;
    std::vector<double> empty, occupied;

    Window(int center_side, int w) : width(w), empty(w*w*w + 1), occupied(empty.size()) {
        const int low = (center_side - w)/2, mid = center_side/2;
        const auto quarter = [w](int position) {
            if (position < w/4) return 1;
            if (position >= 3*w/4) return 2;
            return 0;
        };
        const double t = 1. / (w*w);
        for (std::size_t n = 0; n < empty.size(); ++n) {
            empty[n] = std::exp(-t*n);
            occupied[n] = -std::expm1(-t*n);
        }
        sites.reserve(w*w*w);
        for (int x = low; x < low+w; ++x)
            for (int y = low; y < low+w; ++y)
                for (int z = low; z < low+w; ++z) {
                    const int child = 4*(x >= mid) + 2*(y >= mid) + (z >= mid);
                    const int quarters = quarter(x-low) | (quarter(y-low) << 2) | (quarter(z-low) << 4);
                    sites.push_back({(x*center_side + y)*center_side + z, (child << 6) | quarters});
                }
    }
};

struct HitSum {
    double expected = 0., log_none = 0.;

    void add(double mean, double hit, double miss) {
        expected += mean;
        log_none += hit <= .5 ? std::log1p(-hit) : std::log(miss);
    }

    double probability() const { return -std::expm1(log_none); }
};

struct Counts {
    std::uint64_t square = 0, within = 0, cross = 0, cube = 0;
    std::array<std::uint64_t, 4> top{};
    HitSum all;
    std::array<HitSum, 3> far;

    void add(const Window &w, std::uint64_t mass, const std::array<int,8> &children,
             const std::array<int,3> &low, const std::array<int,3> &high) {
        const auto n2 = mass*mass;
        if (n2 > top.back()) {
            top.back() = n2;
            std::sort(top.begin(), top.end(), std::greater<std::uint64_t>());
        }
        square += n2;
        cube += n2*mass;
        std::uint64_t sum_child_square = 0;
        int nonempty = 0;
        for (std::uint64_t n : children) {
            sum_child_square += n*n;
            nonempty += n != 0;
        }
        within += sum_child_square;
        cross += n2 - sum_child_square;
        if (nonempty < 2)
            return;

        // States for zero, one, and at least two marked children, with an
        // independent positive sum for the expected repeats.
        double p0 = 1., p1 = 0., p2 = 0., seen = 0., repeats = 0.;
        for (int n : children) {
            const double q = w.occupied[n], e = w.empty[n];
            repeats += seen*q;
            p2 += p1*q;
            p1 = p1*e + p0*q;
            p0 *= e;
            seen = seen*e + q;
        }
        all.add(repeats, p2, p0+p1);
        for (int axis = 0; axis < 3; ++axis) {
            const double ql = w.occupied[low[axis]], qh = w.occupied[high[axis]];
            const double hit = ql*qh;
            far[axis].add(hit, hit, w.empty[low[axis]] + ql*w.empty[high[axis]]);
        }
    }

    double far_expected() const {
        return (far[0].expected + far[1].expected + far[2].expected)/3;
    }

    double far_probability() const {
        return (far[0].probability() + far[1].probability() + far[2].probability())/3;
    }

    void write(std::ostream &out) const {
        out << ',' << square << ',' << within << ',' << cross << ',' << top[0] << ','
            << top[0]+top[1]+top[2]+top[3] << ',' << cube << ',' << double(square)*double(square)
            << ',' << all.expected << ',' << all.probability()
            << ',' << far_expected() << ',' << far_probability() << '\n';
    }
};

Counts measure(const Labels &a, const Labels &b, const Window &w, std::vector<std::uint64_t> &keys) {
    keys.clear();
    for (const auto &site : w.sites)
        keys.push_back((std::uint64_t(a[site.index]) << 33) | (std::uint64_t(b[site.index]) << 9) | site.code);
    std::sort(keys.begin(), keys.end());
    Counts counts;
    std::uint64_t total_mass = 0;
    for (auto it = keys.cbegin(); it != keys.cend();) {
        const auto label = *it >> 9;
        std::array<int,8> children{};
        std::array<int,3> low{}, high{};
        std::uint64_t mass = 0;
        do {
            const auto key = *it;
            const auto first = it;
            do {
                ++it;
            } while (it != keys.cend() && *it == key);
            const int n = it - first;
            children[(key >> 6) & 7] += n;
            for (int axis = 0; axis < 3; ++axis) {
                const int quarter = (key >> (2*axis)) & 3;
                low[axis] += n*(quarter == 1);
                high[axis] += n*(quarter == 2);
            }
            mass += n;
        } while (it != keys.cend() && (*it >> 9) == label);
        total_mass += mass;
        counts.add(w, mass, children, low, high);
    }
    if (total_mass != w.sites.size() || counts.square != counts.within + counts.cross
        || counts.within < total_mass || counts.all.probability() > counts.all.expected + 1e-12
        || counts.far_probability() > counts.all.probability() + 1e-12
        || counts.far_probability() > counts.far_expected() + 1e-12
        || counts.far_expected() > counts.all.expected + 1e-12)
        throw std::logic_error("overlap histogram or marked event inclusion failed");
    return counts;
}

void analyze(int L, int frames, const char *destination, char **paths) {
    const int side = std::min(64, L/2), sites = side*side*side;
    std::array<std::ifstream, chains> streams;
    std::array<std::array<Labels,2>, chains> labels;
    for (int c = 0; c < chains; ++c) {
        streams[c].open(paths[c], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
        for (auto &a : labels[c])
            a.resize(sites);
    }
    std::ofstream out(destination);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17) << "sample,left,right,w,scope,square,within,cross,top1_square,top4_square"
           ",cube,square_squared,ed_all,p_all,ed_far,p_far\n";
    std::vector<Window> windows;
    for (int w = 8; w <= side; w *= 2)
        windows.emplace_back(side, w);
    std::vector<std::uint64_t> keys;
    keys.reserve(sites);
    for (int i = 0; i < frames; ++i) {
        for (int c = 0; c < chains; ++c)
            for (auto &a : labels[c]) {
                streams[c].read(reinterpret_cast<char*>(a.data()), a.size()*sizeof(a.front()));
                if (std::any_of(a.begin(), a.end(), [L](auto x) { return x >= std::uint64_t(L)*L*L; }))
                    throw std::logic_error("parent label is outside the original volume");
            }
        for (const auto &w : windows)
            for (int a = 0; a < chains; ++a)
                for (int b = a + 1; b < chains; ++b) {
                    const auto cropped = measure(labels[a][0], labels[b][0], w, keys);
                    const auto full = measure(labels[a][1], labels[b][1], w, keys);
                    if (full.square < cropped.square || full.cross < cropped.cross || full.cube < cropped.cube
                        || full.top.front() < cropped.top.front()
                        || full.all.probability() + 1e-12 < cropped.all.probability()
                        || full.far_probability() + 1e-12 < cropped.far_probability())
                        throw std::logic_error("completing the FK graph lost a connection or marked event");
                    for (const bool complete : {false, true}) {
                        out << i << ',' << a << ',' << b << ',' << w.width << ',' << (complete ? "full" : "cropped");
                        (complete ? full : cropped).write(out);
                    }
                }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 8)
            throw std::invalid_argument("expected L, frame count, output, and four ES label files");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 16 || L > 256 || L%4 || frames < 1)
            throw std::invalid_argument("invalid parent dimensions or frame count");
        analyze(L, frames, argv[3], argv+4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

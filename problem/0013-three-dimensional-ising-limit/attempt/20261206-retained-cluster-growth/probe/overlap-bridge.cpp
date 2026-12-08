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
#include <unordered_map>
#include <vector>

namespace {
constexpr int chains = 4, scopes = 2;
constexpr std::array<const char *, 4> cut_names{"w", "w5_4", "w3_2", "w7_4"};
using Labels = std::vector<std::uint32_t>;

std::uint64_t int_power(int x, int power) {
    std::uint64_t result = 1;
    while (power-- > 0)
        result *= x;
    return result;
}

int mass_cut(int w, int numerator, int denominator) {
    const auto target = int_power(w, numerator);
    int m = w;
    while (int_power(m + 1, denominator) <= target)
        ++m;
    return m;
}

struct Site {
    int index, code;
};

struct Window {
    std::vector<Site> sites;
    std::array<int, 4> cuts;

    Window(int center_side, int w)
        : cuts{w, mass_cut(w, 5, 4), mass_cut(w, 3, 2), mass_cut(w, 7, 4)} {
        const int low = (center_side - w)/2, mid = center_side/2;
        auto quarter = [w](int coord) {
            if (coord < w/4) return 1;
            if (coord >= 3*w/4) return 2;
            return 0;
        };
        sites.reserve(w*w*w);
        for (int x = low; x < low+w; ++x)
            for (int y = low; y < low+w; ++y)
                for (int z = low; z < low+w; ++z) {
                    const int child = 4*(x >= mid) + 2*(y >= mid) + (z >= mid);
                    const int sub = quarter(x-low) | (quarter(y-low) << 2) | (quarter(z-low) << 4);
                    sites.push_back({(x*center_side + y)*center_side + z, (child << 6) | sub});
                }
    }
};

struct Rank {
    std::array<std::uint32_t, 4> leading{};

    bool top_four(std::uint32_t id) const {
        return std::find(leading.begin(), leading.end(), id) != leading.end();
    }
};

Rank rank_window(const Window &window, const Labels &labels) {
    std::unordered_map<std::uint32_t, int> hist;
    hist.reserve(window.sites.size());
    for (auto site : window.sites)
        ++hist[labels[site.index]];
    std::vector<std::pair<std::uint32_t, int>> values(hist.begin(), hist.end());
    const auto n = std::min<std::size_t>(4, values.size());
    std::partial_sort(values.begin(), values.begin() + n, values.end(), [](const auto &a, const auto &b) {
        return a.second == b.second ? a.first < b.first : a.second > b.second;
    });
    Rank result;
    result.leading.fill(UINT32_MAX);
    for (std::size_t i = 0; i < n; ++i)
        result.leading[i] = values[i].first;
    return result;
}

struct Stratum {
    std::uint64_t cross = 0;
    double gain = 0., bridge = 0.;

    void add(std::uint64_t c, double g, double b) {
        cross += c;
        gain += g;
        bridge += b;
    }
};

struct Counts {
    std::uint64_t square = 0, far3 = 0, far_m3 = 0, far_le_w3 = 0, far_le_w3_2_3 = 0;
    double far_discount3 = 0., rank_one = 0., rank_four = 0.;
    Stratum all;
    std::array<Stratum, cut_names.size()> cut;
    std::array<double, 4> top{};

    void add_ranks(double gain, std::uint64_t id, const Rank &left, const Rank &right) {
        const auto a = std::uint32_t(id >> 24), b = std::uint32_t(id & 0xffffff);
        if (a == left.leading.front() && b == right.leading.front())
            rank_one += gain;
        if (left.top_four(a) && right.top_four(b))
            rank_four += gain;
        if (gain > top.back()) {
            top.back() = gain;
            std::sort(top.begin(), top.end(), std::greater<double>());
        }
    }

    void write(std::ostream &out) const {
        out << ',' << square << ',' << all.cross << ',' << all.gain << ',' << all.bridge
            << ',' << top[0] << ',' << top[0]+top[1]+top[2]+top[3] << ',' << rank_one << ',' << rank_four
            << ',' << far3 << ',' << far_discount3 << ',' << far_m3 << ',' << far_le_w3 << ',' << far_le_w3_2_3;
        for (const auto &part : cut)
            out << ',' << part.cross << ',' << part.gain << ',' << part.bridge;
        out << '\n';
    }
};

struct Powers {
    std::vector<double> fractional, discount;

    explicit Powers(int sites) : fractional(sites + 1), discount(sites + 1) {
        for (int n = 1; n <= sites; ++n) {
            const double fourth = std::sqrt(std::sqrt(double(n)));
            discount[n] = 1 / fourth;
            fractional[n] = double(n)*n / fourth;
        }
    }
};

Counts measure(const Labels &a, const Labels &b, const Window &w, const Rank &left, const Rank &right,
               const Powers &weights, std::vector<std::uint64_t> &keys) {
    keys.clear();
    for (const auto &site : w.sites)
        keys.push_back((std::uint64_t(a[site.index]) << 33) | (std::uint64_t(b[site.index]) << 9) | site.code);
    std::sort(keys.begin(), keys.end());
    Counts result;
    std::uint64_t mass = 0;
    for (auto it = keys.cbegin(); it != keys.cend();) {
        const auto id = *it >> 9;
        std::array<std::uint64_t, 8> children{};
        std::array<std::uint64_t, 3> low{}, high{};
        std::uint64_t m = 0;
        do {
            const auto key = *it;
            const auto first = it;
            do {
                ++it;
            } while (it != keys.cend() && *it == key);
            const std::uint64_t run = it - first;
            m += run;
            children[(key >> 6) & 7] += run;
            for (int axis = 0; axis < 3; ++axis) {
                const int quarter = (key >> (2*axis)) & 3;
                low[axis] += run*(quarter == 1);
                high[axis] += run*(quarter == 2);
            }
        } while (it != keys.cend() && (*it >> 9) == id);
        result.square += m*m;
        mass += m;
        std::uint64_t within = 0;
        double fractional_within = 0.;
        for (auto child : children) {
            within += child*child;
            fractional_within += weights.fractional[child];
        }
        const auto cross = m*m - within;
        const std::uint64_t far = 2*(low[0]*high[0] + low[1]*high[1] + low[2]*high[2]);
        if (far > 3*cross)
            throw std::logic_error("opposite quarters exceed the cross-child pairs");
        if (cross == 0)
            continue;
        const double gain = weights.fractional[m] - fractional_within, bridge = cross * weights.discount[m];
        if (!(gain > 0 && bridge > 0))
            throw std::logic_error("split cluster pair carries no bridge or fractional gain");
        result.all.add(cross, gain, bridge);
        result.add_ranks(gain, id, left, right);
        result.far3 += far;
        result.far_m3 += far*m;
        result.far_discount3 += far*weights.discount[m];
        if (m <= std::uint64_t(w.cuts[0]))
            result.far_le_w3 += far;
        if (m <= std::uint64_t(w.cuts[2]))
            result.far_le_w3_2_3 += far;
        for (std::size_t k = 0; k < w.cuts.size(); ++k)
            if (m <= std::uint64_t(w.cuts[k]))
                result.cut[k].add(cross,gain,bridge);
    }
    if (mass != w.sites.size())
        throw std::logic_error("window mass changed in the joint histogram");
    return result;
}

void analyze(int L, int frames, const char *output, char **paths) {
    const int side = std::min(64, L/2), sites = side*side*side;
    std::array<std::ifstream, chains> streams;
    std::array<std::array<Labels, scopes>, chains> labels;
    for (int i = 0; i < chains; ++i) {
        streams[i].open(paths[i], std::ios::binary);
        streams[i].exceptions(std::ios::failbit | std::ios::badbit);
        for (auto &v : labels[i])
            v.resize(sites);
    }
    std::ofstream out(output);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17) << "sample,left,right,w,scope,square,cross,gain,bridge,gain_top1,gain_top4,"
           "gain_both1,gain_both4,far3,far_discount3,far_m3,far_le_w3,far_le_w3_2_3";
    for (const auto *cut : cut_names)
        out << ",cross_le_" << cut << ",gain_le_" << cut << ",bridge_le_" << cut;
    out << '\n';
    std::vector<Window> windows;
    for (int w = 8; w <= side; w *= 2)
        windows.emplace_back(side,w);
    std::vector<std::uint64_t> keys;
    keys.reserve(sites);
    const Powers weights(sites);
    for (int i = 0; i < frames; ++i) {
        for (int c = 0; c < chains; ++c)
            for (auto &v : labels[c]) {
                streams[c].read(reinterpret_cast<char*>(v.data()), v.size()*sizeof(v.front()));
                if (std::any_of(v.begin(), v.end(), [L](auto x) { return x >= std::uint64_t(L)*L*L; }))
                    throw std::logic_error("parent label exceeds the volume");
            }
        for (int scope = 0; scope < scopes; ++scope)
            for (const auto &window : windows) {
                std::array<Rank, chains> rank;
                for (int c = 0; c < chains; ++c)
                    rank[c] = rank_window(window, labels[c][scope]);
                for (int a = 0; a < chains; ++a)
                    for (int b = a+1; b < chains; ++b) {
                        const auto x = measure(labels[a][scope], labels[b][scope], window, rank[a], rank[b], weights, keys);
                        out << i << ',' << a << ',' << b << ',' << window.cuts[0] << ','
                            << (scope == 0 ? "cropped" : "full");
                        x.write(out);
                    }
            }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 8)
            throw std::invalid_argument("expected L, frames, output and four ES label paths");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 16 || L > 256 || L%4 || frames < 1)
            throw std::invalid_argument("invalid parent dimensions or frame count");
        analyze(L, frames, argv[3], argv + 4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

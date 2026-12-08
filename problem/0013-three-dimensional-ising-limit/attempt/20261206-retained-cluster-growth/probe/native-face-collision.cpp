#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
constexpr int slots = 12, chains = 4, levels = 7;
using Powers = std::array<double, 4>;

int large_cut(int s) {
    const std::int64_t side = s, target = side * side * side * side * side;
    int a = s;
    while (std::int64_t(a) * a * a * a < target)
        ++a;
    return a;
}

struct Face {
    std::vector<int> labels, mass, low, high;

    Face() = default;
    Face(const std::uint32_t *input, int side) : labels(side * side) {
        const int area = side * side, quarter = side / 4;
        std::unordered_map<std::uint32_t, int> index;
        index.reserve(area);
        for (int i = 0; i < area; ++i) {
            const auto [it, added] = index.try_emplace(input[i], static_cast<int>(mass.size()));
            if (added) {
                mass.push_back(0);
                low.push_back(0);
                high.push_back(0);
            }
            labels[i] = it->second;
            ++mass[it->second];
            low[it->second] += i / side < quarter;
            high[it->second] += i / side >= side - quarter;
        }
    }
};

struct Moments {
    double p = 0., y = 0.;
    std::array<double, 3> f{}, r{};
    std::array<double, levels> dyadic_f{}, dyadic_r{};

    void add(int a, int b, int n, int depth) {
        const double weighted_touch = double(a) * n, weighted_repeat = weighted_touch * n;
        const double root_b = std::sqrt(b);
        y += double(a) * b;
        f[0] += weighted_touch;
        f[1] += weighted_touch * root_b;
        f[2] += weighted_touch * b;
        r[0] += weighted_repeat / b;
        r[1] += weighted_repeat;
        r[2] += weighted_repeat * b;
        for (int j = 0; j <= depth; ++j) {
            dyadic_f[j] += weighted_touch;
            dyadic_r[j] += weighted_repeat;
        }
    }

    void audit(double expected_f0) const {
        if (f[0] != expected_f0 || dyadic_f[0] != f[0] || dyadic_r[0] != r[1])
            throw std::logic_error("first moment disagrees with the source trace");
        for (int j = 0; j < 3; ++j)
            if (f[j] * f[j] > y * r[j] * (1 + 1e-12))
                throw std::logic_error("face overlap violates Cauchy--Schwarz");
    }

    void write(std::ostream &out, double norm) const {
        out << ',' << norm * p << ',' << norm * y;
        for (int j = 0; j < 3; ++j)
            out << ',' << norm * f[j] << ',' << norm * r[j];
        for (int j = 0; j < levels; ++j)
            out << ',' << norm * dyadic_f[j] << ',' << norm * dyadic_r[j];
    }
};

struct Trial {
    std::array<Moments, 3> moments;
    std::array<double, 3> expected_f0{};
    Powers fractional_a{}, fractional_y{}, fractional_far{};
    std::uint64_t chi = 0, marked_one = 0;

    void add(const Face &left, const Face &right, const std::array<int, 3> &cuts,
             int depth, const std::vector<Powers> &powers, std::vector<std::uint64_t> &keys) {
        for (int a : left.mass) {
            chi += std::uint64_t(a) * a;
            for (int h = 0; h < 3; ++h)
                if (a >= cuts[h]) {
                    moments[h].p += a;
                    expected_f0[h] += double(a) * a;
                }
        }
        for (std::size_t i = 0; i < keys.size(); ++i) {
            const int a = left.labels[i], b = right.labels[i];
            marked_one += std::uint64_t(left.mass[a]) * right.mass[b];
            keys[i] = (std::uint64_t(a) << 32) | std::uint32_t(b);
        }
        std::sort(keys.begin(), keys.end());
        std::vector<int> captured(left.mass.size()), far(left.mass.size());
        for (auto it = keys.begin(); it != keys.end();) {
            const auto key = *it;
            const auto first = it;
            do {
                ++it;
            } while (it != keys.end() && *it == key);
            const int source = key >> 32, a = left.mass[source];
            const auto target = std::uint32_t(key);
            const int b = right.mass[target], n = static_cast<int>(it - first);
            if (n > std::min(a, b))
                throw std::logic_error("overlap exceeds its source or target cluster");
            captured[source] += b;
            far[source] += right.high[target];
            const int last = std::min(depth, static_cast<int>(std::bit_width(static_cast<unsigned>(b))) - 1);
            for (int h = 0; h < 3; ++h)
                if (a >= cuts[h])
                    moments[h].add(a, b, n, last);
        }
        for (std::size_t i = 0; i < left.mass.size(); ++i) {
            const int a = left.mass[i], y = captured[i];
            if (y < a || y > static_cast<int>(keys.size()) || far[i] > std::min(y, static_cast<int>(keys.size()) / 4))
                throw std::logic_error("unconditional captured trace exceeds physical support");
            for (int j = 0; j < 4; ++j) {
                fractional_a[j] += a * powers[a][j];
                fractional_y[j] += a * powers[y][j];
                fractional_far[j] += left.low[i] * powers[far[i]][j];
            }
        }
    }
};

void analyze(int L, int frames, const char *dest, char **paths) {
    const int s = L / 4, area = s * s, frame_size = 2 * slots * area;
    const int depth = static_cast<int>(std::bit_width(static_cast<unsigned>(s))) - 1;
    const std::array cuts{1, s, large_cut(s)};
    const double norm = 1. / (slots * area);
    std::vector<Powers> powers(area + 1);
    for (int a = 1; a <= area; ++a)
        powers[a] = {1., std::sqrt(a), std::pow(a, 7. / 12), double(a)};
    std::array<std::ifstream, chains> input;
    std::array<std::vector<std::uint32_t>, chains> records;
    for (int c = 0; c < chains; ++c) {
        records[c].resize(frame_size);
        input[c].open(paths[c], std::ios::binary);
        input[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(dest);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17) << "L,s,sample,left,right,H,cut,chi,marked_one,P,Y,F0,R0,Fhalf,Rhalf,F1,R1";
    for (int j = 0; j < levels; ++j)
        out << ",Fd" << j << ",Rd" << j;
    out << ",Aun0,Yun0,Aunhalf,Yunhalf,Aun7_12,Yun7_12,Aun1,Yun1,farP,farYhalf,farY7_12,farY1";
    out << '\n';
    std::vector<std::uint64_t> keys(area);
    for (int sample = 0; sample < frames; ++sample) {
        std::array<std::array<Trial, chains>, chains> trials{};
        for (int c = 0; c < chains; ++c)
            input[c].read(reinterpret_cast<char*>(records[c].data()), frame_size * sizeof(std::uint32_t));
        for (int slot = 0; slot < slots; ++slot) {
            std::array<Face, chains> left, right;
            for (int c = 0; c < chains; ++c) {
                left[c] = Face(records[c].data() + 2 * slot * area, s);
                right[c] = Face(records[c].data() + (2 * slot + 1) * area, s);
            }
            for (int l = 0; l < chains; ++l)
                for (int r = 0; r < chains; ++r)
                    trials[l][r].add(left[l], right[r], cuts, depth, powers, keys);
        }
        for (int l = 0; l < chains; ++l)
            for (int r = 0; r < chains; ++r)
                for (int h = 0; h < 3; ++h) {
                    const auto &v = trials[l][r];
                    v.moments[h].audit(v.expected_f0[h]);
                    out << L << ',' << s << ',' << sample << ',' << l << ',' << r << ',' << h << ',' << cuts[h]
                        << ',' << norm * v.chi << ',' << norm * v.marked_one;
                    v.moments[h].write(out, norm);
                    if (v.fractional_a[0] != slots * area || v.fractional_y[0] != slots * area ||
                        v.fractional_a[3] != static_cast<double>(v.chi) ||
                        v.moments[0].p != v.fractional_a[0] || v.moments[0].y != v.fractional_y[3] ||
                        v.moments[0].f[0] != v.fractional_a[3])
                        throw std::logic_error("unconditional root weighting did not preserve its mass");
                    for (int j = 0; j < 4; ++j)
                        out << ',' << norm * v.fractional_a[j] << ',' << norm * v.fractional_y[j];
                    for (double value : v.fractional_far)
                        out << ',' << 4 * norm * value;
                    out << '\n';
                }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 8)
            throw std::invalid_argument("expected L, frame count, output, and four label files");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 16 || L > 256 || L % 16 || frames < 1)
            throw std::invalid_argument("unsupported snapshot width or frame count");
        analyze(L, frames, argv[3], argv + 4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

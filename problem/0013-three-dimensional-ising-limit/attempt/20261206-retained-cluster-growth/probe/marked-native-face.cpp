#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <vector>

namespace {
constexpr int slots = 12, chains = 4, orders = 6;

struct Trace {
    std::vector<int> label;
    std::vector<int> mass;
    std::uint64_t chi_numerator = 0;

    Trace() = default;

    Trace(const std::uint32_t *labels, int area) : label(area) {
        std::unordered_map<std::uint32_t, int> dense;
        dense.reserve(area);
        for (int i = 0; i < area; ++i) {
            const auto [it, inserted] = dense.try_emplace(labels[i], static_cast<int>(mass.size()));
            if (inserted)
                mass.push_back(0);
            label[i] = it->second;
            ++mass[label[i]];
        }
        for (int a : mass)
            chi_numerator += std::uint64_t(a) * a;
    }
};

struct Tilt {
    std::vector<std::array<double, orders>> weight;
    std::array<double, orders> z{}, log_z{};

    Tilt() = default;

    explicit Tilt(const Trace &source) : weight(source.mass.size()) {
        for (std::size_t i = 0; i < source.mass.size(); ++i) {
            const int a = source.mass[i];
            const double log_a = std::log(a);
            double power = a;
            for (int j = 0; j < orders; ++j) {
                const double size_weight = a * power;
                weight[i][j] = size_weight;
                z[j] += size_weight;
                log_z[j] += size_weight * log_a;
                power *= power;
            }
        }
        if (z[0] != static_cast<double>(source.chi_numerator))
            throw std::logic_error("first source tilt disagrees with the face susceptibility");
    }
};

struct Measure {
    std::array<double, orders> z{}, log_z{}, marked{};
    std::uint64_t right_chi = 0;

    void add(const Trace &left, const Trace &right, const Tilt &source, std::vector<std::uint64_t> &keys) {
        std::uint64_t direct_first = 0;
        std::array<double, orders> contribution{};
        for (std::size_t i = 0; i < keys.size(); ++i) {
            const int a = left.label[i], b = right.label[i];
            keys[i] = (std::uint64_t(a) << 32) | std::uint32_t(b);
            direct_first += std::uint64_t(left.mass[a]) * right.mass[b];
        }
        std::sort(keys.begin(), keys.end());
        for (auto it = keys.begin(); it != keys.end();) {
            const auto key = *it;
            const int a = static_cast<int>(key >> 32), b = static_cast<std::uint32_t>(key);
            const auto first = it;
            do {
                ++it;
            } while (it != keys.end() && *it == key);
            const int overlap = static_cast<int>(it - first);
            const int source_size = left.mass[a], target_size = right.mass[b];
            if (overlap > std::min(source_size, target_size))
                throw std::logic_error("label overlap exceeds a trace");
            double hit = overlap / static_cast<double>(source_size);
            for (int j = 0; j < orders; ++j) {
                contribution[j] += source.weight[a][j] * (target_size * hit);
                // k doubles at each step, hence the probability of two independent chances.
                const double next = hit * (2 - hit);
                if (next + 1e-14 < hit || next > 1 + 1e-14)
                    throw std::logic_error("hit probability lost monotonicity");
                hit = next;
            }
        }
        if (std::abs(contribution[0] - direct_first) > 1e-12 * direct_first)
            throw std::logic_error("first marked response disagrees with the coordinate formula");
        for (int j = 0; j < orders; ++j) {
            if (contribution[j] < source.z[j] * (1 - 1e-12) ||
                contribution[j] > source.z[j] * keys.size() * (1 + 1e-12))
                throw std::logic_error("conditional capture exceeds physical mass bounds");
            z[j] += source.z[j];
            log_z[j] += source.log_z[j];
            marked[j] += contribution[j];
        }
        right_chi += right.chi_numerator;
    }
};

void analyze(int L, int frames, const char *dest, char **paths) {
    const int s = L / 4, area = s * s, frame_size = 2 * slots * area;
    const double normalize = 1. / (slots * area);
    std::array<std::ifstream, chains> input;
    std::array<std::vector<std::uint32_t>, chains> records;
    for (int c = 0; c < chains; ++c) {
        records[c].resize(frame_size);
        input[c].open(paths[c], std::ios::binary);
        input[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(dest);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17) << "L,s,sample,left,right,k,Z,log_numerator,N,right_chi\n";
    std::vector<std::uint64_t> keys(area);
    for (int sample = 0; sample < frames; ++sample) {
        std::array<std::array<Measure, chains>, chains> measures{};
        for (int c = 0; c < chains; ++c)
            input[c].read(reinterpret_cast<char*>(records[c].data()), frame_size * sizeof(std::uint32_t));
        for (int slot = 0; slot < slots; ++slot) {
            std::array<Trace, chains> left, right;
            std::array<Tilt, chains> source;
            for (int c = 0; c < chains; ++c) {
                left[c] = Trace(records[c].data() + 2 * slot * area, area);
                right[c] = Trace(records[c].data() + (2 * slot + 1) * area, area);
                source[c] = Tilt(left[c]);
            }
            for (int l = 0; l < chains; ++l)
                for (int r = 0; r < chains; ++r)
                    measures[l][r].add(left[l], right[r], source[l], keys);
        }
        for (int l = 0; l < chains; ++l)
            for (int r = 0; r < chains; ++r) {
                const auto &v = measures[l][r];
                for (int j = 0; j < orders; ++j)
                    out << L << ',' << s << ',' << sample << ',' << l << ',' << r << ',' << (1 << j)
                        << ',' << normalize * v.z[j] << ',' << normalize * v.log_z[j]
                        << ',' << normalize * v.marked[j] << ',' << normalize * v.right_chi << '\n';
            }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 8)
            throw std::invalid_argument("expected L, frame count, output, and four label files");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 4 || L > 256 || L % 4 || frames < 1)
            throw std::invalid_argument("unsupported snapshot width or frame count");
        analyze(L, frames, argv[3], argv + 4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

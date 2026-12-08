#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
constexpr int slots = 12, chains = 4;
constexpr std::array caps{0, 1, 2, 4, 8};
constexpr int shells = 6;

struct Point {
    int index, i, j;

    int distance(const Point &other) const {
        return std::max(std::abs(i - other.i), std::abs(j - other.j));
    }
};

struct Face {
    std::vector<int> label;
    std::vector<std::vector<Point>> members;

    Face(const std::uint32_t *input, int side) : label(side * side) {
        const int area = side * side;
        std::unordered_map<std::uint32_t, int> compact;
        compact.reserve(area);
        for (int k = 0; k < area; ++k) {
            const auto [it, appended] = compact.try_emplace(input[k], static_cast<int>(members.size()));
            if (appended)
                members.emplace_back();
            label[k] = it->second;
            members[it->second].push_back({k, k / side, k % side});
        }
    }
};

struct Contact {
    std::uint64_t key;
    Point point;
};

struct Geometry {
    std::uint64_t exclusive = 0;
    std::array<std::uint64_t, caps.size()> compact{};
    std::uint64_t large_diameter = 0, few = 0, sixteen = 0, large_few = 0;
    std::uint64_t single_far = 0, single_left = 0, single_right = 0, single_arms = 0, single_both = 0;
    std::uint64_t single_opposite_first = 0, single_opposite_either = 0, single_both_opposite = 0, d2_far = 0;
    std::uint64_t far_four = 0, far_sixteen = 0, far_all = 0;
    std::uint64_t scale_one = 0, scale_four = 0, scale_sixteen = 0, scale_all = 0;
    const int scale_radius;
    std::array<std::uint64_t, shells> single_shell{}, single_short_arm{};
    std::vector<std::uint64_t> overlap;

    explicit Geometry(int side) : scale_radius(static_cast<int>(std::lround(std::sqrt(side)))),
                                   overlap(side * side + 1) {}

    void add(const std::uint32_t *low, const std::uint32_t *high, int side, std::vector<Contact> &contacts) {
        const Face left(low, side), right(high, side);
        for (int k = 0; k < side * side; ++k)
            contacts[k] = {(std::uint64_t(left.label[k]) << 32) | std::uint32_t(right.label[k]),
                           {k, k / side, k % side}};
        std::sort(contacts.begin(), contacts.end(), [](const Contact &a, const Contact &b) { return a.key < b.key; });
        for (auto it = contacts.begin(); it != contacts.end();) {
            const auto key = it->key;
            const Point x = it->point;
            int ilo = x.i, ihi = x.i, jlo = x.j, jhi = x.j;
            const auto start = it;
            do {
                const auto &p = it->point;
                ilo = std::min(ilo, p.i);
                ihi = std::max(ihi, p.i);
                jlo = std::min(jlo, p.j);
                jhi = std::max(jhi, p.j);
                ++it;
            } while (it != contacts.end() && it->key == key);
            const auto A = static_cast<int>(key >> 32), B = static_cast<int>(std::uint32_t(key));
            const int n = static_cast<int>(it - start), diameter = std::max(ihi - ilo, jhi - jlo);
            const auto &a = left.members[A], &b = right.members[B];
            if (n > static_cast<int>(std::min(a.size(), b.size())))
                throw std::logic_error("contact count exceeds a face trace");
            const std::uint64_t weight = (a.size() - n) * (b.size() - n);
            exclusive += weight;
            overlap[n] += weight;
            for (std::size_t r = 0; r < caps.size(); ++r)
                if (diameter <= caps[r])
                    compact[r] += weight;
            if (8 * diameter > side)
                large_diameter += weight;
            if (n <= 4) {
                few += weight;
                if (8 * diameter > side)
                    large_few += weight;
            }
            if (n <= 16)
                sixteen += weight;
            if (weight) {
                const auto count = count_pairs(left, right, A, B, a, b, x, n, side);
                far_all += count;
                if (diameter <= 2)
                    d2_far += count;
                if (n <= 4)
                    far_four += count;
                if (n <= 16)
                    far_sixteen += count;
                if (n == 1)
                    single_far += count;
            }
        }
    }

    std::uint64_t count_pairs(const Face &left, const Face &right, int A, int B, const std::vector<Point> &a,
                              const std::vector<Point> &b, const Point &x, int n, int side) {
        std::uint64_t far_count = 0;
        for (const auto &u : a) {
            if (right.label[u.index] == B)
                continue;
            const int left_arm = u.distance(x);
            const bool long_left = 8 * left_arm >= side;
            for (const auto &v : b) {
                if (left.label[v.index] == A)
                    continue;
                const int distance = u.distance(v);
                const bool far = 4 * distance >= side;
                far_count += far;
                if (scale_radius <= distance && distance < 2 * scale_radius) {
                    ++scale_all;
                    scale_four += n <= 4;
                    scale_sixteen += n <= 16;
                    scale_one += n == 1;
                }
                if (n == 1) {
                    const int right_arm = v.distance(x);
                    const bool long_right = 8 * right_arm >= side;
                    const bool arms = long_left && long_right;
                    const bool opposite_first = (u.i - x.i) * (v.i - x.i) < 0;
                    const bool opposite_second = (u.j - x.j) * (v.j - x.j) < 0;
                    ++single_shell[std::bit_width(static_cast<unsigned>(distance)) - 1];
                    ++single_short_arm[std::bit_width(static_cast<unsigned>(std::min(left_arm, right_arm))) - 1];
                    single_left += long_left;
                    single_right += long_right;
                    single_arms += arms;
                    single_both += far && arms;
                    single_opposite_first += opposite_first;
                    single_opposite_either += opposite_first || opposite_second;
                    single_both_opposite += far && arms && (opposite_first || opposite_second);
                }
            }
        }
        return far_count;
    }

    void write(std::ostream &out) const {
        out << ',' << exclusive;
        for (auto count : compact)
            out << ',' << count;
        out << ',' << large_diameter << ',' << few << ',' << sixteen << ',' << large_few
            << ',' << single_far << ',' << single_left << ',' << single_right << ',' << single_arms
            << ',' << single_both << ',' << single_opposite_first << ',' << single_opposite_either
            << ',' << single_both_opposite << ',' << d2_far << ',' << far_four << ',' << far_sixteen
            << ',' << far_all << ',' << scale_one << ',' << scale_four << ',' << scale_sixteen << ',' << scale_all;
        for (auto count : single_shell)
            out << ',' << count;
        for (auto count : single_short_arm)
            out << ',' << count;
        out << ',';
        bool first = true;
        for (std::size_t n = 1; n < overlap.size(); ++n)
            if (overlap[n]) {
                if (!first)
                    out << ';';
                out << n << ':' << overlap[n];
                first = false;
            }
        out << '\n';
    }
};

void analyze(int L, int frames, const char *target, char **paths) {
    const int ell = L / 4, area = ell * ell, length = 2 * slots * area;
    std::array<std::ifstream, chains> streams;
    for (int c = 0; c < chains; ++c) {
        streams[c].open(paths[c], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(target);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "L,sample,chain,exclusive";
    for (int r : caps)
        out << ",diam_le" << r;
    out << ",diam_large,n_le4,n_le16,diam_large_n_le4,single_far,single_left,single_right,single_arms,single_both"
           ",single_opposite_first,single_opposite_either,single_both_opposite,d2_far,far_n_le4,far_n_le16,far_all"
           ",scale_one,scale_four,scale_sixteen,scale_all";
    for (int j = 0; j < shells; ++j)
        out << ",shell" << j;
    for (int j = 0; j < shells; ++j)
        out << ",arm_shell" << j;
    out << ",overlap_hist\n";
    std::vector<std::uint32_t> records(length);
    std::vector<Contact> contacts(area);
    for (int i = 0; i < frames; ++i)
        for (int c = 0; c < chains; ++c) {
            streams[c].read(reinterpret_cast<char*>(records.data()), length * sizeof(std::uint32_t));
            Geometry geometry(ell);
            for (int slot = 0; slot < slots; ++slot)
                geometry.add(records.data() + 2 * slot * area, records.data() + (2 * slot + 1) * area, ell, contacts);
            out << L << ',' << i << ',' << c;
            geometry.write(out);
        }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 8)
            throw std::invalid_argument("expected L, frame count, output, and four label streams");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 8 || L > 256 || L % 4 || frames < 1)
            throw std::invalid_argument("unsupported snapshot width or frame count");
        analyze(L, frames, argv[3], argv + 4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

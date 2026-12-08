#include <algorithm>
#include <array>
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
constexpr std::array<const char *, 7> sectors{"mid", "diam_le2", "diam_le4", "diam_le8", "diam_gt4",
                                              "diam_ge_half", "diam_gt4_ge_half"};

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
        std::unordered_map<std::uint32_t, int> compact;
        compact.reserve(label.size());
        for (int k = 0; k < side * side; ++k) {
            const auto [it, inserted] = compact.try_emplace(input[k], static_cast<int>(members.size()));
            if (inserted)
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

struct Box {
    int top, left, end_i, end_j;

    bool contains(const Point &p) const {
        return top <= p.i && p.i < end_i && left <= p.j && p.j < end_j;
    }
};

struct Endpoint {
    Point point;
    int arm;
};

struct Cover {
    bool four = false, two = false;
};

Cover cover_at_diameter(const Contact *overlap, int n, int diameter) {
    std::array<std::uint32_t, 16> within_two{}, within_four{};
    const std::uint32_t all = (std::uint32_t{1} << n) - 1;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            const int distance = overlap[i].point.distance(overlap[j].point);
            const auto bit = std::uint32_t{1} << j;
            if (distance <= 4)
                within_four[i] |= bit;
            if (distance <= 2)
                within_two[i] |= bit;
        }
    Cover cover;
    for (int i = 0; i < n; ++i)
        for (int j = i + 1; j < n; ++j)
            if (overlap[i].point.distance(overlap[j].point) == diameter) {
                if ((within_two[i] | within_two[j]) == all)
                    return {true, true};
                cover.four |= (within_four[i] | within_four[j]) == all;
            }
    return cover;
}

struct Subcount {
    std::uint64_t pairs = 0, arms = 0, block = 0, block_arms = 0;

    void add(bool long_arms, bool same_block) {
        ++pairs;
        arms += long_arms;
        block += same_block;
        block_arms += long_arms && same_block;
    }
};

struct Shell {
    std::uint64_t all = 0, single = 0, small = 0, large = 0;
    std::uint64_t two_long = 0, mid_cover4 = 0, mid_cover2 = 0;
    std::array<Subcount, sectors.size()> middle;

    void write(std::ostream &out) const {
        out << ',' << all << ',' << single << ',' << small << ',' << large;
        for (const auto &s : middle)
            out << ',' << s.pairs << ',' << s.arms << ',' << s.block << ',' << s.block_arms;
        out << ',' << two_long << ',' << mid_cover4 << ',' << mid_cover2 << '\n';
    }
};

std::vector<Endpoint> endpoints(const std::vector<Point> &members, const std::vector<int> &other_label,
                                int other, const std::vector<Contact> &overlap, std::size_t first,
                                std::size_t last, bool measure_arm, int side) {
    std::vector<Endpoint> result;
    result.reserve(members.size() - (last - first));
    for (const auto &p : members) {
        if (other_label[p.index] == other)
            continue;
        int arm = side;
        if (measure_arm)
            for (auto i = first; i < last; ++i)
                arm = std::min(arm, p.distance(overlap[i].point));
        result.push_back({p, arm});
    }
    return result;
}

void read_face(const std::uint32_t *low, const std::uint32_t *high, int side, const std::vector<int> &radii,
               const std::vector<std::vector<int>> &shells_by_distance, std::vector<Shell> &counts,
               std::vector<Contact> &contacts) {
    const Face left(low, side), right(high, side);
    for (int k = 0; k < side * side; ++k)
        contacts[k] = {(std::uint64_t(left.label[k]) << 32) | std::uint32_t(right.label[k]), {k, k / side, k % side}};
    std::sort(contacts.begin(), contacts.end(), [](const auto &a, const auto &b) { return a.key < b.key; });
    std::vector<Box> block(radii.size());
    for (std::size_t first = 0; first < contacts.size();) {
        const auto key = contacts[first].key;
        int ilo = side, ihi = -1, jlo = side, jhi = -1;
        std::size_t last = first;
        do {
            const auto &p = contacts[last++].point;
            ilo = std::min(ilo, p.i);
            ihi = std::max(ihi, p.i);
            jlo = std::min(jlo, p.j);
            jhi = std::max(jhi, p.j);
        } while (last < contacts.size() && contacts[last].key == key);
        const int a = key >> 32, b = std::uint32_t(key), n = static_cast<int>(last - first);
        const auto &A = left.members[a], &B = right.members[b];
        const std::size_t overlap_start = first;
        first = last;
        if (n == static_cast<int>(std::min(A.size(), B.size())))
            continue;
        const bool middle = 5 <= n && n <= 16;
        const int diameter = std::max(ihi - ilo, jhi - jlo);
        const Cover cover = middle ? cover_at_diameter(contacts.data() + overlap_start, n, diameter) : Cover{};
        if (middle)
            for (std::size_t j = 0; j < radii.size(); ++j) {
                const int width = 2 * radii[j], top = ilo / width * width, left = jlo / width * width;
                const int end_i = top + width, end_j = left + width;
                if (ihi < end_i && jhi < end_j && end_i <= side && end_j <= side)
                    block[j] = {top, left, end_i, end_j};
                else
                    block[j] = {0, 0, 0, 0};
            }
        const auto U = endpoints(A, right.label, b, contacts, overlap_start, last, middle, side);
        const auto V = endpoints(B, left.label, a, contacts, overlap_start, last, middle, side);
        for (const auto &u : U)
            for (const auto &v : V)
                for (int j : shells_by_distance[u.point.distance(v.point)]) {
                    auto &s = counts[j];
                    ++s.all;
                    s.single += n == 1;
                    s.small += n <= 4;
                    s.large += n > 16;
                    const int r = radii[j];
                    const bool half = 2 * diameter >= r;
                    s.two_long += n == 2 && half;
                    if (middle) {
                        s.mid_cover4 += half && cover.four;
                        s.mid_cover2 += half && cover.two;
                        const bool arms = 4 * std::min(u.arm, v.arm) >= r;
                        const bool same_block = block[j].contains(u.point) && block[j].contains(v.point);
                        const std::array qualifies{true, diameter <= 2, diameter <= 4, diameter <= 8,
                                                    diameter > 4, half, diameter > 4 && half};
                        for (std::size_t k = 0; k < sectors.size(); ++k)
                            if (qualifies[k])
                                s.middle[k].add(arms, same_block);
                    }
                }
    }
}

void analyze(int L, int frames, const char *target, char **paths, const std::vector<int> &radii) {
    const int ell = L / 4, area = ell * ell, length = 2 * slots * area;
    std::vector<std::vector<int>> shells_by_distance(ell);
    for (std::size_t j = 0; j < radii.size(); ++j) {
        const int r = radii[j];
        if (r < 1 || r >= ell || 2 * r > ell)
            throw std::invalid_argument("shell requires a complete fixed block of side 2r");
        for (int distance = r; distance < std::min(2 * r, ell); ++distance)
            shells_by_distance[distance].push_back(static_cast<int>(j));
    }
    std::array<std::ifstream, chains> streams;
    for (int c = 0; c < chains; ++c) {
        streams[c].open(paths[c], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(target);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "L,sample,chain,r,all,single,small,large";
    for (const auto *s : sectors)
        out << ',' << s << ',' << s << "_arms," << s << "_block," << s << "_block_arms";
    out << ",two_long,mid_cover4,mid_cover2\n";
    std::vector<std::uint32_t> records(length);
    std::vector<Contact> contacts(area);
    for (int i = 0; i < frames; ++i)
        for (int c = 0; c < chains; ++c) {
            streams[c].read(reinterpret_cast<char*>(records.data()), length * sizeof(std::uint32_t));
            std::vector<Shell> counts(radii.size());
            for (int slot = 0; slot < slots; ++slot)
                read_face(records.data() + 2 * slot * area, records.data() + (2 * slot + 1) * area, ell,
                          radii, shells_by_distance, counts, contacts);
            for (std::size_t j = 0; j < radii.size(); ++j) {
                out << L << ',' << i << ',' << c << ',' << radii[j];
                counts[j].write(out);
            }
        }
}
}

int main(int argc, char **argv) {
    try {
        if (argc < 9)
            throw std::invalid_argument("expected L, frame count, output, four label paths and radii");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        if (L < 8 || L > 256 || L % 4 || frames < 1)
            throw std::invalid_argument("unsupported snapshot width or frame count");
        std::vector<int> radii;
        for (int j = 8; j < argc; ++j)
            radii.push_back(std::stoi(argv[j]));
        if (!std::is_sorted(radii.begin(), radii.end()) || std::adjacent_find(radii.begin(), radii.end()) != radii.end())
            throw std::invalid_argument("radii must be strictly increasing");
        analyze(L, frames, argv[3], argv + 4, radii);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

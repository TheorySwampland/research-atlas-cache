// Reuse the original audited replay; all boxes are shifted inside one host.
#define OVERLAP_COLLAR_NO_MAIN
#include "../../20261206-retained-cluster-growth/probe/overlap-collar.cpp"

namespace switching {
using Point = collar::Point;
using Joint = std::uint64_t;
constexpr int levels = 3;
constexpr int cell_count = 1 + 8 + 64;

Point coordinates(int p, int width) {
    return {p / (width * width), (p / width) % width, p % width};
}

struct Cell {
    collar::Box core, P;
    int depth;
    std::array<collar::Box, 8> child{}, halo{};
    std::array<std::vector<int>, 8> sites{};
    std::array<int, 8> descendants{};

    Cell(collar::Box box, int d) : core(box), P(box), depth(d) {
        descendants.fill(-1);
        const int w = core.side, s = w / 2;
        P.side = 3 * w / 2;
        for (int &x : P.low)
            x -= w / 4;
        for (int i = 0; i < 8; ++i) {
            child[i] = core;
            child[i].side = s;
            for (int a = 0; a < 3; ++a)
                child[i].low[a] += s * ((i >> (2 - a)) & 1);
            halo[i] = child[i];
            halo[i].side = w;
            for (int &x : halo[i].low)
                x -= s / 2;
            for (int p = 0; p < s * s * s; ++p) {
                auto q = coordinates(p, s);
                for (int a = 0; a < 3; ++a)
                    q[a] += child[i].low[a] - core.low[a];
                sites[i].push_back(index(q[0], q[1], q[2], w));
            }
        }
    }
};

std::vector<Cell> hierarchy(int L) {
    std::vector<Cell> cells;
    cells.reserve(cell_count);
    cells.emplace_back(collar::centered(L / 4, L / 2), 0);
    for (std::size_t q = 0; q < cells.size(); ++q) {
        if (cells[q].depth + 1 == levels)
            continue;
        for (int i = 0; i < 8; ++i) {
            cells[q].descendants[i] = cells.size();
            cells.emplace_back(cells[q].child[i], cells[q].depth + 1);
        }
    }
    if (cells.size() != cell_count)
        throw std::logic_error("wrong nested hierarchy");
    return cells;
}

struct Partition {
    Labels parent;
    std::array<Labels, 7> children;

    Partition(const collar::Replay &r, const Cell &q) {
        parent = r.restricted(q.P, q.core);
        // Child 7 is on the right for every axis.
        for (int i = 0; i < 7; ++i)
            children[i] = r.restricted(q.halo[i], q.child[i]);
    }
};

Joint joint(const Labels &a, const Labels &b, int p) { return pair_label(a[p], b[p]); }

struct Seed {
    Mass x = 0, v = 0, paid = 0, lost = 0;
    int rep = INT32_MAX;
    int kept = 0;
    Joint label = 0;
    Mass Z() const { return x * v; }
};

using Seeds = std::array<Seed, 3>;

Seeds select(const Cell &q, const Partition &a, const Partition &b) {
    const int w = q.core.side;
    Seeds best{};
    for (int i = 0; i < 7; ++i) {
        // Rank each child's clipped source classes, then compare the four
        // left reports. The label has meaning only within this child report.
        std::unordered_map<Joint, Seeds> groups;
        for (std::size_t p = 0; p < q.sites[i].size(); ++p) {
            const int physical = q.sites[i][p];
            const auto c = coordinates(physical, w);
            bool in_source = false;
            for (int d = 0; d < 3; ++d)
                in_source |= c[d] < w / 4;
            if (!in_source)
                continue;
            auto &entry = groups[joint(a.children[i], b.children[i], p)];
            for (int d = 0; d < 3; ++d)
                if (c[d] < w / 4) {
                    ++entry[d].x;
                    entry[d].rep = std::min(entry[d].rep, physical);
                }
        }
        for (const auto &[id, seeds] : groups)
            for (int d = 0; d < 3; ++d) {
                const auto &s = seeds[d];
                if (s.x > best[d].x || (s.x == best[d].x && s.rep < best[d].rep))
                    best[d] = s;
            }
    }
    for (int d = 0; d < 3; ++d) {
        if (!best[d].x || coordinates(best[d].rep, w)[d] >= w / 4)
            throw std::logic_error("missing or misplaced frozen source");
        // Keep the completed label even if its V count turns out to be zero.
        best[d].label = joint(a.parent, b.parent, best[d].rep);
    }
    for (int p = 0; p < w * w * w; ++p) {
        const auto c = coordinates(p, w);
        const Joint id = joint(a.parent, b.parent, p);
        for (int d = 0; d < 3; ++d)
            if (c[d] >= 3 * w / 4 && id == best[d].label)
                ++best[d].v;
    }
    return best;
}

int to_parent(const Cell &q, const Cell &child, int p) {
    auto c = coordinates(p, child.core.side);
    for (int d = 0; d < 3; ++d) {
        c[d] += child.core.low[d] - q.core.low[d];
        if (!(0 <= c[d] && c[d] < q.core.side))
            throw std::logic_error("child representative not inside parent core");
    }
    return index(c[0], c[1], c[2], q.core.side);
}

void measure(std::ostream &out, int f, int a_id, int b_id, const std::vector<Cell> &cells,
             const std::vector<Partition> &a, const std::vector<Partition> &b) {
    std::vector<Seeds> seeds;
    seeds.reserve(cells.size());
    for (std::size_t i = 0; i < cells.size(); ++i)
        seeds.push_back(select(cells[i], a[i], b[i]));

    for (int i = static_cast<int>(cells.size()) - 1; i >= 0; --i) {
        const auto &q = cells[i];
        for (int d = 0; d < 3; ++d) {
            auto &s = seeds[i][d];
            s.paid = s.Z();
            for (int c : q.descendants) {
                if (c < 0)
                    continue;
                const auto &ch = seeds[c][d];
                const int p = to_parent(q, cells[c], ch.rep);
                // Pair labels match iff both actual single-copy labels agree.
                if (joint(a[i].parent, b[i].parent, p) == s.label) {
                    s.paid += ch.paid;
                    ++s.kept;
                } else {
                    s.lost += ch.paid;
                }
            }
        }
    }
    for (int d = 0; d < 3; ++d) {
        std::array<Mass, levels> z{}, lost{}, paid{}, kept{};
        for (std::size_t i = 0; i < cells.size(); ++i) {
            const auto &s = seeds[i][d];
            const int dep = cells[i].depth;
            z[dep] += s.Z();
            lost[dep] += s.lost;
            paid[dep] += s.paid;
            kept[dep] += s.kept;
        }
        const auto sum = [](const auto &v) { return std::accumulate(v.begin(), v.end(), Mass{0}); };
        const auto &root = seeds[0][d];
        if (sum(z) != root.paid + sum(lost) || paid[0] != z[0] + paid[1] - lost[0] ||
            paid[1] != z[1] + paid[2] - lost[1] || paid[2] != z[2] || lost[2] || kept[2])
            throw std::logic_error("nested credits do not telescope");
        out << f << ',' << a_id << ',' << b_id << ',' << cells[0].core.side << ',' << d << ','
            << root.x << ',' << root.rep << ',' << root.v << ',' << sum(z) << ',' << sum(lost)
            << ',' << root.paid << ',' << root.Z() << ',' << root.paid - root.Z();
        for (int i = 0; i < levels; ++i)
            out << ',' << z[i] << ',' << lost[i] << ',' << paid[i] << ',' << kept[i];
        out << '\n';
    }
}

void analyze(int L, int frames, double beta, const char *path, char **paths) {
    const auto cells = hierarchy(L);
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    for (int c = 0; c < chains; ++c)
        replicas.emplace_back(L, paths[2 * c], paths[2 * c + 1]);
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    std::ofstream out(path);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,left,right,w,axis,x,rep,v,sumZ,sumLost,paid_root,Zroot,inherited";
    for (int i = 0; i < levels; ++i)
        out << ",z" << i << ",lost" << i << ",paid" << i << ",kept" << i;
    out << '\n';
    for (int f = 0; f < frames; ++f) {
        for (auto &r : replicas) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing archived FK seed");
            r.take(seed, cutoff);
        }
        std::array<std::vector<Partition>, chains> parts;
        for (int c = 0; c < chains; ++c) {
            parts[c].reserve(cells.size());
            for (const auto &q : cells)
                parts[c].emplace_back(replicas[c], q);
        }
        for (int a = 0; a < chains; ++a)
            for (int b = a + 1; b < chains; ++b)
                measure(out, f, a, b, cells, parts[a], parts[b]);
    }
}
} // namespace switching

int main(int argc, char **argv) {
    try {
        if (argc != 13)
            throw std::invalid_argument(
                "expected L, frames, beta, output and four spin/label pairs");
        const int L = std::stoi(argv[1]);
        if (L < 64 || L > 256 || L % 64)
            throw std::invalid_argument("three nest levels require L divisible by 64");
        switching::analyze(L, std::stoi(argv[2]), std::stod(argv[3]), argv[4], argv + 5);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

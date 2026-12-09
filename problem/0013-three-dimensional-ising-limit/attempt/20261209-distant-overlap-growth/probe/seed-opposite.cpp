// Read the original frozen FK masks using the independently checked collar replay.
#define OVERLAP_COLLAR_NO_MAIN
#include "../../20261206-retained-cluster-growth/probe/overlap-collar.cpp"

namespace distant {

using Joint = std::uint64_t;
struct Ends {
    std::array<Mass, 3> u{}, v{};
    Mass mass = 0;
    void add(int p, int w) {
        const int coordinate[]{p / (w * w), (p / w) % w, p % w};
        for (int d = 0; d < 3; ++d) {
            u[d] += coordinate[d] < w / 4;
            v[d] += coordinate[d] >= 3 * w / 4;
        }
        ++mass;
    }
};

using Hist = std::unordered_map<Joint, Ends>;
using Boundary = std::array<std::unordered_map<std::uint32_t, Mass>, 8>;
constexpr std::array<Mass, 4> thresholds{1, 2, 8, 32};

// Count physical edges leaving D_i, including closed edges; corners
// contribute three, and edges of a face contribute two if on two faces.
Boundary boundaries(const collar::Replay &r, const collar::Geometry &g,
                    const collar::Partitions &part) {
    Boundary result;
    const int w = g.w.w, s = w / 2;
    for (int i = 0; i < 8; ++i) {
        const auto box = g.halo[i];
        const auto labels = r.restricted(box, box);
        const auto &child = part.child[1][i];
        for (int x = 0; x < s; ++x)
            for (int y = 0; y < s; ++y)
                for (int z = 0; z < s; ++z)
                    if (labels[index(x + s / 2, y + s / 2, z + s / 2, w)] !=
                        child[index(x, y, z, s)])
                        throw std::logic_error("full halo roots differ from source roots");
        for (int p = 0; p < static_cast<int>(labels.size()); ++p) {
            const int x = p / (w * w), y = p / w % w, z = p % w;
            const Mass n =
                (x == 0) + (x == w - 1) + (y == 0) + (y == w - 1) + (z == 0) + (z == w - 1);
            if (n)
                result[i][labels[p]] += n;
        }
        Mass n = 0;
        for (const auto &[id, d] : result[i])
            n += d;
        if (n != 6 * Mass(w) * w)
            throw std::logic_error("incorrect halo boundary edge count");
    }
    return result;
}

Mass degree(const std::unordered_map<std::uint32_t, Mass> &map, std::uint32_t label) {
    auto it = map.find(label);
    return it == map.end() ? 0 : it->second;
}
Joint joint(const Labels &a, const Labels &b, int p) { return pair_label(a[p], b[p]); }

int coordinate_at(int p, int w, int axis) {
    return axis == 0 ? p / (w * w) : axis == 1 ? (p / w) % w : p % w;
}

struct Anchor {
    Mass x = 0;
    int rep = INT32_MAX;
};

// Each U_i is inside one left child; the choice sees only that child report.
std::unordered_map<Joint, Anchor> source_classes(const collar::Geometry &g,
                                                 const collar::Partitions &a,
                                                 const collar::Partitions &b, int axis, int i) {
    std::unordered_map<Joint, Anchor> histogram;
    const auto &sites = g.child_sites[i];
    for (int p = 0; p < static_cast<int>(sites.size()); ++p) {
        const int physical = sites[p];
        if (coordinate_at(physical, g.w.w, axis) >= g.w.w / 4)
            continue;
        auto &entry = histogram[joint(a.child[1][i], b.child[1][i], p)];
        ++entry.x;
        entry.rep = std::min(entry.rep, physical);
    }
    return histogram;
}

Anchor anchor(const std::unordered_map<Joint, Anchor> &histogram) {
    Anchor best;
    for (const auto &[id, entry] : histogram)
        if (entry.x > best.x || (entry.x == best.x && entry.rep < best.rep))
            best = entry;
    if (!best.x)
        throw std::logic_error("empty source window");
    return best;
}

void evaluate(std::ostream &out, int frame, int a_id, int b_id, const collar::Geometry &g,
              const collar::Partitions &a, const collar::Partitions &b, const Labels &afull,
              const Labels &bfull, const Boundary &abound, const Boundary &bbound) {
    const int w = g.w.w;
    const int V = w * w * w;
    Hist hist, full, parent;
    for (int p = 0; p < V; ++p) {
        hist[joint(a.parent[0], b.parent[0], p)].add(p, w);
        parent[joint(a.parent[1], b.parent[1], p)].add(p, w);
        full[joint(afull, bfull, p)].add(p, w);
    }
    Mass H = 0, S = 0, K2 = 0;
    for (const auto &[id, h] : hist) {
        H += h.mass * h.mass;
        K2 = std::max(K2, h.mass * h.mass);
    }
    for (const auto &[id, h] : full)
        S += h.mass * h.mass;
    for (int d = 0; d < 3; ++d) {
        std::array<Anchor, 4> seeds{};
        std::array<Joint, 4> destination{};
        std::array<int, 4> child{};
        std::unordered_map<Joint, Mass> seeded;
        int j = 0, fixed = 0;
        std::array<Mass, 4> gate{}, gate_full{}, count{};
        Anchor gate_best;
        Mass count_all = 0, gate_best_y = 0;
        constexpr Joint label_mask = (Joint{1} << packing_bits) - 1;
        for (int i = 0; i < 8; ++i) {
            if ((i >> (2 - d)) & 1)
                continue;
            const auto classes = source_classes(g, a, b, d, i);
            const auto seed = anchor(classes);
            for (const auto &[label, entry] : classes) {
                const auto min_degree = std::min(degree(abound[i], label >> packing_bits),
                                                 degree(bbound[i], label & label_mask));
                const auto &h = hist.at(joint(a.parent[0], b.parent[0], entry.rep));
                const auto &f = full.at(joint(afull, bfull, entry.rep));
                ++count_all;
                for (int t = 0; t < 4; ++t)
                    if (min_degree >= thresholds[t]) {
                        ++count[t];
                        gate[t] += entry.x * h.v[d];
                        gate_full[t] += entry.x * f.v[d];
                    }
                if (min_degree >= 8 && (entry.x > gate_best.x ||
                                        (entry.x == gate_best.x && entry.rep < gate_best.rep))) {
                    gate_best = entry;
                    gate_best_y = h.v[d];
                }
            }
            const auto id = joint(a.parent[0], b.parent[0], seed.rep);
            child[j] = i;
            seeds[j] = seed;
            destination[j] = id;
            seeded[id] += seed.x;
            if (seed.x > seeds[fixed].x ||
                (seed.x == seeds[fixed].x && seed.rep < seeds[fixed].rep))
                fixed = j;
            ++j;
        }
        Mass T = 0, Tparent = 0, T0 = 0, Tseed = 0, Tmax = 0, Tpicked = 0, Tsum = 0, Toracle = 0,
             nonseedmax = 0;
        for (const auto &[id, h] : hist) {
            const Mass weight = h.u[d] * h.v[d];
            T += weight;
            Tmax = std::max(Tmax, weight);
            if (!seeded.contains(id))
                nonseedmax = std::max(nonseedmax, weight);
        }
        for (const auto &[id, h] : parent)
            Tparent += h.u[d] * h.v[d];
        for (const auto &[id, h] : full)
            T0 += h.u[d] * h.v[d];
        for (const auto &[id, x] : seeded) {
            const auto &h = hist.at(id);
            if (x > h.u[d])
                throw std::logic_error("inherited seed exceeds completed source mass");
            const Mass weight = h.u[d] * h.v[d];
            Tseed += weight;
            Tpicked = std::max(Tpicked, weight);
            Tsum += x * h.v[d];
        }
        Mass per_seed_sum = 0;
        for (int i = 0; i < 4; ++i) {
            const Mass value = seeds[i].x * hist.at(destination[i]).v[d];
            Toracle = std::max(Toracle, value);
            per_seed_sum += value;
        }
        const auto &f = hist.at(destination[fixed]);
        const Mass Tfixed = seeds[fixed].x * f.v[d];
        const Mass Tfixed_complete = f.u[d] * f.v[d];
        if (!(Tfixed <= Toracle && Toracle <= Tsum && Tsum <= Tseed && Tseed <= T &&
              Tfixed <= Tfixed_complete && Tfixed_complete <= Tpicked && Tpicked <= Tmax &&
              Tmax <= T && T <= Tparent && Tparent <= T0 && H <= S && Tsum == per_seed_sum))
            throw std::logic_error("far-window budget does not refine");
        if (gate[0] != T || gate_full[0] != T0 || gate_best.x * gate_best_y > gate[2] ||
            count_all > Mass(V / 4) || (gate_best.x == 0) != (count[2] == 0))
            throw std::logic_error("source gate d>=1 fails exact far identity");
        for (int t = 0; t < 4; ++t) {
            if (gate[t] > gate_full[t] || count[t] > count_all ||
                (t && (gate[t] > gate[t - 1] || gate_full[t] > gate_full[t - 1] ||
                       count[t] > count[t - 1])))
                throw std::logic_error("boundary gates do not refine");
        }
        out << frame << ',' << a_id << ',' << b_id << ',' << w << ',' << d << ',' << S << ',' << H
            << ',' << K2 << ',' << T0 << ',' << Tparent << ',' << T << ',' << Tmax << ',' << Tseed
            << ',' << Tpicked << ',' << Tsum << ',' << Toracle << ',' << Tfixed << ','
            << Tfixed_complete << ',' << nonseedmax << ',' << fixed;
        for (int i = 0; i < 4; ++i) {
            const auto &h = hist.at(destination[i]);
            out << ',' << child[i] << ',' << seeds[i].x << ',' << seeds[i].rep << ',' << h.u[d]
                << ',' << h.v[d];
        }
        out << ',' << count_all;
        for (int t = 0; t < 4; ++t)
            out << ',' << gate[t] << ',' << gate_full[t] << ',' << count[t];
        out << ',' << gate_best.x * gate_best_y << ',' << gate_best.x << ',' << gate_best_y << ','
            << (gate_best.x ? gate_best.rep : -1) << '\n';
    }
}

int main(int L, int frames, double beta, const char *path, char **paths) {
    const int w = L / 4;
    const collar::Geometry geometry(w, L / 2);
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    const int saved = std::min(64, L / 2);
    const int label_volume = saved * saved * saved;
    std::array<std::ifstream, chains> streams;
    std::array<Labels, chains> full;
    for (int c = 0; c < chains; ++c) {
        replicas.emplace_back(L, paths[2 * c], paths[2 * c + 1]);
        streams[c].open(paths[2 * c + 1], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(path);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,left,right,w,axis,S,H,K2,T0,Tparent,T,Tmax,Tseed,Tpicked,Tsum,Toracle,Tfixed,"
           "Tfixed_complete,nonseedmax,fixed";
    for (int i = 0; i < 4; ++i)
        for (auto k : {"child", "x", "rep", "U", "V"})
            out << ',' << k << i;
    out << ",Nall";
    for (auto t : thresholds)
        out << ",G" << t << ",Gfull" << t << ",N" << t;
    out << ",Gfix8,xfix8,Vfix8,repfix8" << '\n';
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    const Window saved_window(w, saved);
    for (int frame = 0; frame < frames; ++frame) {
        for (int c = 0; c < chains; ++c) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing original FK seed");
            replicas[c].take(seed, cutoff);
            streams[c].seekg(label_volume * sizeof(std::uint32_t), std::ios::cur);
            Labels all(label_volume);
            streams[c].read(reinterpret_cast<char *>(all.data()),
                            label_volume * sizeof(std::uint32_t));
            full[c].clear();
            for (int site : saved_window.saved_id)
                full[c].push_back(all[site]);
        }
        std::vector<collar::Partitions> parts;
        parts.reserve(chains);
        for (const auto &r : replicas)
            parts.emplace_back(r, geometry);
        std::array<Boundary, chains> degrees;
        for (int c = 0; c < chains; ++c)
            degrees[c] = boundaries(replicas[c], geometry, parts[c]);
        for (int a = 0; a < chains; ++a)
            for (int b = a + 1; b < chains; ++b)
                evaluate(out, frame, a, b, geometry, parts[a], parts[b], full[a], full[b],
                         degrees[a], degrees[b]);
    }
    return 0;
}
} // namespace distant

int main(int argc, char **argv) {
    try {
        if (argc != 13)
            throw std::invalid_argument(
                "expected L, frames, beta, output and four spin/label pairs");
        return distant::main(std::stoi(argv[1]), std::stoi(argv[2]), std::stod(argv[3]), argv[4],
                             argv + 5);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// The driver adds a const mask accessor to a temporary copy of the audited reader.
#define OVERLAP_COLLAR_NO_MAIN
#include "passive-collar.hpp"

namespace middle {
using Joint = std::uint64_t;
constexpr Joint label_mask = (Joint{1} << packing_bits) - 1;

struct Edge {
    int a = -1, b = -1;
    int u = 0, v = 0;
};

struct AddressSet {
    int count = 0, umin = INT32_MAX, umax = -1, vmin = INT32_MAX, vmax = -1;
    void add(int u, int v) {
        ++count;
        umin = std::min(umin, u);
        umax = std::max(umax, u);
        vmin = std::min(vmin, v);
        vmax = std::max(vmax, v);
    }
    bool separated(int delta) const { return std::max(umax - umin, vmax - vmin) >= delta; }
};

int coord(int p, int w, int axis) {
    return axis == 0 ? p / (w * w) : axis == 1 ? p / w % w : p % w;
}

struct Section {
    static constexpr std::uint32_t unknown_label = UINT32_MAX;
    int nodes = 0;
    // Components not incident to an OPEN middle-plane edge have no ability to reach
    // the other half. They are coded -1 and omitted from distant-pair histograms.
    std::vector<int> core, complete;
    std::vector<std::unordered_map<int, AddressSet>> direct;
    std::vector<std::vector<int>> reach3;
    int plane_width = 0;
    std::vector<int> plane_complete, local;
    std::vector<std::uint32_t> host_label, host_plane, exact_plane;
    std::vector<Edge> open_edges;
    std::vector<std::vector<int>> component_nodes, component_edges;

    Section(const collar::Replay &replay, int L, int axis, const Labels &saved_full,
            const Labels &core_full, const Labels &exported_plane)
        : core(L / 4 * (L / 4) * (L / 4), -1) {
        const int C = L / 2, w = L / 4, p = 3 * w / 2, lo = (C - p) / 2;
        const int cut = p / 2, steps[]{p * p, p, 1};
        Forest half(p * p * p);
        std::vector<Edge> raw;
        const auto &mask = replay.open_mask();
        for (int x = 0; x < p; ++x)
            for (int y = 0; y < p; ++y)
                for (int z = 0; z < p; ++z) {
                    const int q[]{x, y, z};
                    const int i = index(x, y, z, p);
                    const auto bits = mask[index(x + lo, y + lo, z + lo, C)];
                    for (int d = 0; d < 3; ++d) {
                        if (q[d] + 1 >= p || !(bits & (1 << d)))
                            continue;
                        if (d == axis && q[d] == cut - 1)
                            raw.push_back({i, i + steps[d], q[(d + 1) % 3], q[(d + 2) % 3]});
                        else
                            half.join(i, i + steps[d]);
                    }
                }
        std::unordered_map<int, int> compact;
        std::vector<int> left;
        const auto get = [&](int q, bool is_left) {
            const auto [it, fresh] = compact.try_emplace(half.root(q), compact.size());
            if (fresh)
                left.push_back(is_left);
            else if (left[it->second] != is_left)
                throw std::logic_error("half root straddles the cut");
            return it->second;
        };
        for (auto &e : raw) {
            e.a = get(e.a, true);
            e.b = get(e.b, false);
        }
        nodes = compact.size();
        direct.resize(nodes);
        reach3.resize(nodes);
        std::vector<std::vector<int>> neighbors(nodes);
        Forest whole(nodes);
        for (const auto &e : raw) {
            auto &entry = direct[e.a][e.b];
            if (!entry.count) {
                neighbors[e.a].push_back(e.b);
                neighbors[e.b].push_back(e.a);
                whole.join(e.a, e.b);
            }
            entry.add(e.u, e.v);
        }
        complete.resize(nodes);
        for (int i = 0; i < nodes; ++i)
            complete[i] = whole.root(i);
        open_edges = std::move(raw);
        plane_width = p;
        plane_complete.assign(p * p, -1);
        host_label.assign(nodes, unknown_label);
        component_nodes.resize(nodes);
        component_edges.resize(nodes);
        local.resize(nodes);
        for (int i = 0; i < nodes; ++i) {
            auto &members = component_nodes[complete[i]];
            local[i] = members.size();
            members.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(open_edges.size()); ++i)
            component_edges[complete[open_edges[i].a]].push_back(i);
        // Read ALL left-plane sites, not only the actual open seam endpoints.
        // A left half component not incident to any open seam cannot belong
        // to a completed P-cluster that reaches the right half.
        for (int u = 0; u < p; ++u)
            for (int v = 0; v < p; ++v) {
                int q[3]{};
                q[axis] = cut - 1;
                q[(axis + 1) % 3] = u;
                q[(axis + 2) % 3] = v;
                const auto it = compact.find(half.root(index(q[0], q[1], q[2], p)));
                if (it != compact.end())
                    plane_complete[u * p + v] = complete[it->second];
            }
        // Read the stored native full-H labels on Pi: the left endpoints of
        // the seam bonds IN P. At the largest width the outer part of this
        // finite square is not present in the saved cube.
        const int saved = std::min(64, C), offset = (saved - p) / 2;
        if (saved_full.size() != static_cast<std::size_t>(saved * saved * saved))
            throw std::logic_error("incorrect saved full-H volume");
        host_plane.assign(p * p, unknown_label);
        for (int u = 0; u < p; ++u)
            for (int v = 0; v < p; ++v) {
                int q[3]{};
                q[axis] = cut - 1 + offset;
                q[(axis + 1) % 3] = u + offset;
                q[(axis + 2) % 3] = v + offset;
                if (std::all_of(q, q + 3, [saved](int t) { return 0 <= t && t < saved; }))
                    host_plane[u * p + v] = saved_full[index(q[0], q[1], q[2], saved)];
            }
        exact_plane = exported_plane.empty() ? host_plane : exported_plane;
        if (exact_plane.size() != host_plane.size())
            throw std::logic_error("incorrect exact H plane area");
        for (std::size_t i = 0; i < host_plane.size(); ++i)
            if (exact_plane[i] >= static_cast<std::uint32_t>(L * L * L) ||
                (host_plane[i] != unknown_label && exact_plane[i] != host_plane[i]))
                throw std::logic_error("exact H plane label missing or differs from saved H label");
        std::vector<bool> active(nodes, false);
        for (int x = 0; x < w; ++x)
            for (int y = 0; y < w; ++y)
                for (int z = 0; z < w; ++z) {
                    const int i = index(x, y, z, w);
                    const int root = half.root(index(x + w / 4, y + w / 4, z + w / 4, p));
                    const auto it = compact.find(root);
                    if (it == compact.end())
                        continue;
                    core[i] = it->second;
                    auto &h = host_label[complete[it->second]];
                    if (h == unknown_label)
                        h = core_full[i];
                    else if (h != core_full[i])
                        throw std::logic_error("completed P label does not refine full H");
                    active[it->second] = active[it->second] || coord(i, w, axis) < w / 4;
                }
        for (int u = 0; u < p; ++u)
            for (int v = 0; v < p; ++v) {
                const int root = plane_complete[u * p + v];
                const auto h = host_plane[u * p + v];
                if (root >= 0 && h != unknown_label && host_label[root] != unknown_label &&
                    h != host_label[root])
                    throw std::logic_error("known P footprint left plane disagrees with H");
                if (root >= 0 && host_label[root] != unknown_label &&
                    exact_plane[u * p + v] != host_label[root])
                    throw std::logic_error("exact P footprint left plane disagrees with H");
            }
        // A path from the left to the right has an odd number of seam traversals.
        // Deduplicate each BFS layer so repeated use of the same half component
        // cannot make multiplicities or repeated addresses into extra endpoint pairs.
        std::vector<int> stamp(nodes, -1);
        for (int i = 0; i < nodes; ++i) {
            if (!active[i])
                continue;
            if (!left[i])
                throw std::logic_error("source on right side");
            auto &dest = reach3[i];
            dest = neighbors[i];
            stamp[i] = i;
            for (const int v : dest)
                stamp[v] = i;
            const std::size_t first = dest.size();
            for (std::size_t j = 0; j < first; ++j) {
                const int v = dest[j];
                for (const int z : neighbors[v])
                    if (stamp[z] != i) {
                        stamp[z] = i;
                        for (const int t : neighbors[z])
                            if (stamp[t] != i) {
                                stamp[t] = i;
                                dest.push_back(t);
                            }
                    }
            }
            std::sort(dest.begin(), dest.end());
        }
    }

    const AddressSet *addresses(int a, int b) const {
        const auto it = direct[a].find(b);
        return it == direct[a].end() ? nullptr : &it->second;
    }

    bool reachable3(int a, int b) const {
        return std::binary_search(reach3[a].begin(), reach3[a].end(), b);
    }

    // Restrict this completed component to seam edges whose physical left
    // endpoints have transverse L-infinity distance > d (d=0,1,2) from
    // the WHOLE opposite completed P-cluster's left-plane footprint.
    // For full-H footprints, the known part plus P is a lower footprint
    // (upper count); adding EVERY unsaved plane site gives an upper
    // footprint (lower count). Small widths have no missing sites.
    // Return twelve quotient partitions (P, H upper count, H lower count,
    // exact H; for each, d=0,1,2), indexed by local half-node identifiers.
    std::array<std::vector<int>, 12> avoid(int id, const Section &other, int opposite) const {
        const int n = component_nodes[id].size(), p = plane_width;
        if (p != other.plane_width)
            throw std::logic_error("mismatched physical planes");
        const auto other_host = other.host_label[opposite];
        if (other_host == unknown_label)
            throw std::logic_error("active P component has no full-H label");
        constexpr int margin = 2;
        std::vector<Forest> forests(12, Forest(n));
        for (const int i : component_edges[id]) {
            const auto &e = open_edges[i];
            std::array<int, 4> distance{3, 3, 3, 3};
            for (int u = std::max(0, e.u - margin); u <= std::min(p - 1, e.u + margin); ++u)
                for (int v = std::max(0, e.v - margin); v <= std::min(p - 1, e.v + margin); ++v) {
                    const bool in_parent = other.plane_complete[u * p + v] == opposite;
                    const auto h = other.host_plane[u * p + v];
                    const int dist = std::max(std::abs(u - e.u), std::abs(v - e.v));
                    if (in_parent)
                        distance[0] = std::min(distance[0], dist);
                    if (in_parent || h == other_host)
                        distance[1] = std::min(distance[1], dist);
                    if (in_parent || h == other_host || h == unknown_label)
                        distance[2] = std::min(distance[2], dist);
                    if (other.exact_plane[u * p + v] == other_host)
                        distance[3] = std::min(distance[3], dist);
                }
            for (int s = 0; s < 4; ++s)
                for (int d = 0; d < distance[s]; ++d)
                    forests[s * 3 + d].join(local[e.a], local[e.b]);
        }
        std::array<std::vector<int>, 12> result;
        for (int j = 0; j < 12; ++j) {
            result[j].resize(n);
            for (int i = 0; i < n; ++i)
                result[j][i] = forests[j].root(i);
        }
        return result;
    }
};

struct Ends {
    Mass u = 0, v = 0;
};
struct JointClass {
    int a, b;
    Mass n;
};
using Hist = std::unordered_map<Joint, Mass>;

Mass square(const Labels &a, const Labels &b) {
    Hist h;
    for (std::size_t p = 0; p < a.size(); ++p)
        ++h[pair_label(a[p], b[p])];
    Mass S = 0;
    for (const auto &[id, n] : h)
        S += n * n;
    return S;
}

std::vector<JointClass> classes(const Hist &h) {
    std::vector<JointClass> v;
    v.reserve(h.size());
    for (const auto &[id, n] : h)
        v.push_back({static_cast<int>(id >> packing_bits), static_cast<int>(id & label_mask), n});
    return v;
}

std::array<Mass, 12> avoidance(const std::vector<JointClass> &U, const std::vector<JointClass> &V,
                               const Section &a, const Section &b) {
    struct Group {
        std::vector<JointClass> u, v;
    };
    std::unordered_map<Joint, Group> groups;
    for (const auto &x : U)
        groups[pair_label(a.complete[x.a], b.complete[x.b])].u.push_back(x);
    for (const auto &y : V) {
        const auto it = groups.find(pair_label(a.complete[y.a], b.complete[y.b]));
        if (it != groups.end())
            it->second.v.push_back(y);
    }
    std::array<Mass, 12> result{};
    for (const auto &[id, group] : groups) {
        if (group.v.empty())
            continue;
        const int A = id >> packing_bits, B = id & label_mask;
        const auto pa = a.avoid(A, b, B), pb = b.avoid(B, a, A);
        for (int d = 0; d < 12; ++d) {
            std::unordered_map<Joint, Ends> h;
            for (const auto &x : group.u)
                h[pair_label(pa[d][a.local[x.a]], pb[d][b.local[x.b]])].u += x.n;
            for (const auto &y : group.v)
                h[pair_label(pa[d][a.local[y.a]], pb[d][b.local[y.b]])].v += y.n;
            for (const auto &[key, ends] : h)
                result[d] += ends.u * ends.v;
        }
    }
    return result;
}

void measure(std::ostream &out, int f, int i, int j, int w, int axis, Mass S, const Section &a,
             const Section &b) {
    Hist lh, rh;
    std::unordered_map<Joint, Ends> complete;
    for (int p = 0; p < w * w * w; ++p) {
        const int t = coord(p, w, axis), l = a.core[p], r = b.core[p];
        if ((t >= w / 4 && t < 3 * w / 4) || l < 0 || r < 0)
            continue;
        const Joint halfid = pair_label(l, r), Pid = pair_label(a.complete[l], b.complete[r]);
        if (t < w / 4) {
            ++lh[halfid];
            ++complete[Pid].u;
        } else {
            ++rh[halfid];
            ++complete[Pid].v;
        }
    }
    Mass T_P = 0;
    for (const auto &[id, ends] : complete)
        T_P += ends.u * ends.v;
    const auto U = classes(lh), V = classes(rh);
    const auto avoid = avoidance(U, V, a, b);
    std::vector<std::vector<int>> va(a.nodes), vb(b.nodes);
    for (int k = 0; k < static_cast<int>(V.size()); ++k) {
        va[V[k].a].push_back(k);
        vb[V[k].b].push_back(k);
    }
    Mass T1 = 0, T3 = 0, M1 = 0, multi_one = 0, multi_both = 0, sep_one = 0, sep_both = 0;
    for (const auto &x : U) {
        const auto &ra = a.reach3[x.a];
        const auto &rb = b.reach3[x.b];
        std::size_t na = 0, nb = 0;
        for (const int q : ra)
            na += va[q].size();
        for (const int q : rb)
            nb += vb[q].size();
        if (!na || !nb)
            continue;
        const auto add = [&](const JointClass &y) {
            const Mass weight = x.n * y.n;
            T3 += weight;
            const auto *aa = a.addresses(x.a, y.a), *bb = b.addresses(x.b, y.b);
            if (!aa || !bb)
                return;
            T1 += weight;
            M1 += weight * aa->count * bb->count;
            const bool m1 = aa->count >= 2, m2 = bb->count >= 2;
            multi_one += weight * (m1 || m2);
            multi_both += weight * (m1 && m2);
            const bool s1 = aa->separated(w / 4), s2 = bb->separated(w / 4);
            sep_one += weight * (s1 || s2);
            sep_both += weight * (s1 && s2);
        };
        // The joint right histogram is indexed in both copies. Iterate the
        // smaller nonempty candidate list, query the other copy by binary search.
        if (na <= nb) {
            for (const int q : ra)
                for (const int k : va[q])
                    if (b.reachable3(x.b, V[k].b))
                        add(V[k]);
        } else {
            for (const int q : rb)
                for (const int k : vb[q])
                    if (a.reachable3(x.a, V[k].a))
                        add(V[k]);
        }
    }
    if (!(sep_both <= multi_both && sep_one <= multi_one && sep_both <= sep_one &&
          multi_both <= multi_one && multi_one <= T1 && T1 <= M1 && T1 <= T3 && T3 <= T_P &&
          T_P <= S && avoid[2] <= avoid[1] && avoid[1] <= avoid[0] && avoid[0] <= T_P))
        throw std::logic_error("direct/cut/whole histogram does not refine");
    for (int d = 0; d < 3; ++d)
        if (!(avoid[d + 6] <= avoid[d + 9] && avoid[d + 9] <= avoid[d + 3] &&
              avoid[d + 3] <= avoid[d]) ||
            (w <= 32 && avoid[d + 6] != avoid[d + 3]) ||
            (d && (avoid[d + 3] > avoid[d + 2] || avoid[d + 6] > avoid[d + 5] ||
                   avoid[d + 9] > avoid[d + 8])))
            throw std::logic_error("full-H footprint bounds do not nest");
    out << f << ',' << i << ',' << j << ',' << w << ',' << axis << ',' << S << ',' << T_P << ','
        << T1 << ',' << T3 << ',' << M1 << ',' << multi_one << ',' << multi_both << ',' << sep_one
        << ',' << sep_both;
    for (const auto x : avoid)
        out << ',' << x;
    out << '\n';
}

void analyze(int L, int frames, double beta, const char *path, char **paths, char **planes) {
    const int w = L / 4, saved = std::min(64, L / 2), saved_size = saved * saved * saved;
    const int p = 3 * w / 2;
    const Window saved_window(w, saved);
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    std::array<std::ifstream, chains> streams;
    std::array<std::ifstream, chains> plane_streams;
    std::array<Labels, chains> full, saved_full;
    std::array<std::array<Labels, 3>, chains> exported_planes;
    for (int c = 0; c < chains; ++c) {
        replicas.emplace_back(L, paths[2 * c], paths[2 * c + 1]);
        streams[c].open(paths[2 * c + 1], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
        if (planes) {
            plane_streams[c].open(planes[c], std::ios::binary);
            plane_streams[c].exceptions(std::ios::failbit | std::ios::badbit);
        }
    }
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    std::ofstream out(path);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,left,right,w,axis,S,T_P,T1,T3,M1,multi_one,multi_both,sep_one,sep_both,"
           "avoidP0,avoidP1,avoidP2,avoidHhi0,avoidHhi1,avoidHhi2,avoidHlo0,avoidHlo1,avoidHlo2,"
           "avoidH0,avoidH1,avoidH2\n";
    for (int f = 0; f < frames; ++f) {
        for (int c = 0; c < chains; ++c) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing archived FK seed");
            replicas[c].take(seed, cutoff);
            streams[c].seekg(saved_size * sizeof(std::uint32_t), std::ios::cur);
            auto &all = saved_full[c];
            all.resize(saved_size);
            streams[c].read(reinterpret_cast<char *>(all.data()),
                            saved_size * sizeof(std::uint32_t));
            full[c].clear();
            for (int site : saved_window.saved_id)
                full[c].push_back(all[site]);
            if (planes)
                for (auto &plane : exported_planes[c]) {
                    plane.resize(p * p);
                    plane_streams[c].read(reinterpret_cast<char *>(plane.data()),
                                          plane.size() * sizeof(plane.front()));
                }
        }
        std::array<std::array<Mass, chains>, chains> S{};
        for (int a = 0; a < chains; ++a)
            for (int b = a + 1; b < chains; ++b)
                S[a][b] = square(full[a], full[b]);
        for (int d = 0; d < 3; ++d) {
            std::vector<Section> sections;
            sections.reserve(chains);
            for (int c = 0; c < chains; ++c)
                sections.emplace_back(replicas[c], L, d, saved_full[c], full[c],
                                      exported_planes[c][d]);
            for (int a = 0; a < chains; ++a)
                for (int b = a + 1; b < chains; ++b)
                    measure(out, f, a, b, w, d, S[a][b], sections[a], sections[b]);
        }
    }
}
} // namespace middle

int main(int argc, char **argv) {
    try {
        if (argc != 13 && argc != 17)
            throw std::invalid_argument("expected L, frames, beta, output, four spin/label pairs "
                                        "and optional four exact planes");
        const int L = std::stoi(argv[1]);
        if (L < 16 || L > 256 || L % 16)
            throw std::invalid_argument("requires window multiple of four");
        if (L == 256 && argc != 17)
            throw std::invalid_argument("largest width requires exact full-H plane files");
        middle::analyze(L, std::stoi(argv[2]), std::stod(argv[3]), argv[4], argv + 5,
                        argc == 17 ? argv + 13 : nullptr);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

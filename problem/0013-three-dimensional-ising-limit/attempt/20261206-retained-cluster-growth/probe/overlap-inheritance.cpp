#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
using Mass = std::uint64_t;
using Labels = std::vector<std::uint32_t>;
constexpr int chains = 4;
constexpr std::array<int, 3> ranks{1, 4, 16};
constexpr std::array<const char*, 3> scopes{"inner", "cropped", "full"};
constexpr std::array<const char*, 8> stats_names{
    "max_square", "square", "within", "t3", "y_square", "y_diag", "y_children", "t3_retained"
};
constexpr int packing_bits = 24;  // A retained native label is a site of L <= 256.

int index(int x, int y, int z, int width) { return (x*width+y)*width+z; }
std::uint64_t pair_label(std::uint32_t a, std::uint32_t b) {
    return (std::uint64_t(a) << packing_bits) | b;
}

class Forest {
public:
    explicit Forest(int n) : parent(n, -1) {}

    int root(int x) {
        while (parent[x] >= 0) {
            const int p = parent[x];
            if (parent[p] >= 0)
                parent[x] = parent[p];
            x = p;
        }
        return x;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b)
            return;
        if (parent[a] > parent[b])
            std::swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }

private:
    std::vector<int> parent;
};

struct Replica {
    Replica(int side, int saved_width, const char *spin_path, const char *label_path)
        : spins(spin_path, std::ios::binary), labels(label_path, std::ios::binary),
          open(saved_width*saved_width*saved_width), cropped(open.size()), full(open.size()),
          L(side), width(saved_width), native(side*side*side) {
        spins.exceptions(std::ios::badbit | std::ios::failbit);
        labels.exceptions(std::ios::badbit | std::ios::failbit);
    }

    void read(std::uint64_t seed, std::uint64_t cutoff) {
        spins.read(reinterpret_cast<char*>(native.data()), native.size());
        for (auto *part : {&cropped, &full})
            labels.read(reinterpret_cast<char*>(part->data()), part->size()*sizeof(part->front()));
        const int C = L/2, start = L/4, offset = (C-width)/2, end = offset+width;
        const int cube_edges[]{C*C, C, 1}, original_edges[]{L*L, L, 1};
        std::mt19937_64 generator(seed);
        Forest replay(C*C*C);
        for (int x = 0; x < C; ++x)
            for (int y = 0; y < C; ++y)
                for (int z = 0; z < C; ++z) {
                    const int local = index(x,y,z,C), site = index(start+x,start+y,start+z,L);
                    const std::array<int,3> p{x,y,z};
                    unsigned char opened = 0;
                    if (native[site] > 1)
                        throw std::logic_error("non-binary archived native spin");
                    // bulk-overlap.cpp draw_center: x/y/z in this order, only
                    // consuming a PRNG word for an equal-spin candidate edge.
                    for (int axis = 0; axis < 3; ++axis)
                        if (p[axis]+1 < C && native[site] == native[site+original_edges[axis]]
                            && (generator() >> 11) < cutoff) {
                            replay.join(local, local+cube_edges[axis]);
                            opened |= 1 << axis;
                        }
                    if (std::all_of(p.begin(), p.end(), [offset,end](int i) { return offset <= i && i < end; }))
                        open[index(x-offset,y-offset,z-offset,width)] = opened;
                }
        for (int x = 0; x < width; ++x)
            for (int y = 0; y < width; ++y)
                for (int z = 0; z < width; ++z) {
                    const int j = index(x,y,z,width);
                    const int root = replay.root(index(x+offset,y+offset,z+offset,C));
                    const unsigned original_root = index(start+root/(C*C), start+(root/C)%C, start+root%C, L);
                    if (cropped[j] != original_root || full[j] >= native.size())
                        throw std::logic_error("replayed cropped representative or retained full label mismatch");
                }
    }

    std::ifstream spins, labels;
    std::vector<std::uint8_t> open;
    Labels cropped, full;

private:
    int L, width;
    std::vector<std::uint8_t> native;
};

struct Edge {
    int a, b, direction;
};

struct Window {
    int w;
    std::vector<int> saved_id, child;
    std::vector<Edge> internal, seams;

    Window(int width, int saved_width) : w(width), saved_id(w*w*w), child(saved_id.size()) {
        const int offset = (saved_width-w)/2;
        const int directions[]{w*w,w,1};
        for (int x = 0; x < w; ++x)
            for (int y = 0; y < w; ++y)
                for (int z = 0; z < w; ++z) {
                    const int site = index(x,y,z,w);
                    saved_id[site] = index(offset+x,offset+y,offset+z,saved_width);
                    child[site] = 4*(x >= w/2)+2*(y >= w/2)+(z >= w/2);
                    const int p[]{x,y,z};
                    for (int axis = 0; axis < 3; ++axis)
                        if (p[axis]+1 < w) {
                            auto &edges = p[axis]+1 == w/2 ? seams : internal;
                            edges.push_back({site,site+directions[axis],1 << axis});
                        }
                }
    }
};

class Partition {
public:
    Labels child, inner, cropped, full;

    Partition(const Window &w, const Replica &replica)
        : child(w.saved_id.size()), inner(child.size()), cropped(child.size()), full(child.size()) {
        Forest forest(child.size());
        const auto apply = [&](const auto &edges) {
            for (const auto &e : edges)
                if (replica.open[w.saved_id[e.a]] & e.direction)
                    forest.join(e.a,e.b);
        };
        apply(w.internal);
        for (std::size_t i = 0; i < child.size(); ++i)
            child[i] = forest.root(i);
        apply(w.seams);
        Labels seen_crop(child.size(), UINT32_MAX);
        std::unordered_map<std::uint32_t, std::uint32_t> seen_full;
        seen_full.reserve(child.size()/2);
        for (std::size_t i = 0; i < child.size(); ++i) {
            const int j = w.saved_id[i];
            inner[i] = forest.root(i);
            cropped[i] = replica.cropped[j];
            full[i] = replica.full[j];
            auto &expected = seen_crop[inner[i]];
            if (expected == UINT32_MAX)
                expected = cropped[i];
            if (expected != cropped[i] || seen_full.try_emplace(cropped[i], full[i]).first->second != full[i])
                throw std::logic_error("the within-W or crop partition does not refine its parent");
        }
    }
};

struct Candidate {
    int representative = 0;
    Mass mass = 0;
};

using Leaders = std::array<std::array<Candidate, ranks.back()>,8>;

Leaders rank_children(const Window &w, const Partition &a, const Partition &b,
                      std::vector<std::uint64_t> &keys) {
    constexpr int child_bits = 18;  // Local child labels and sites fit in 64^3.
    constexpr unsigned mask = (1u << child_bits)-1;
    keys.clear();
    for (std::size_t site = 0; site < w.saved_id.size(); ++site)
        keys.push_back((std::uint64_t(a.child[site]) << (2*child_bits))
                       | (std::uint64_t(b.child[site]) << child_bits) | site);
    std::sort(keys.begin(), keys.end());
    Leaders leaders{};
    for (auto it = keys.cbegin(); it != keys.cend();) {
        const auto begin = it;
        const auto cell = *it >> child_bits;
        const int first_site = *it & mask;
        do {
            ++it;
        } while (it != keys.cend() && (*it >> child_bits) == cell);
        auto &ranked = leaders[w.child[first_site]];
        const auto mass = static_cast<Mass>(it-begin);
        const Candidate entry{first_site,mass};
        const auto before = [](const Candidate &a, const Candidate &b) {
            return a.mass > b.mass || (a.mass == b.mass && a.representative < b.representative);
        };
        auto position = std::lower_bound(ranked.begin(), ranked.end(), entry, before);
        if (position != ranked.end()) {
            std::move_backward(position, ranked.end()-1, ranked.end());
            *position = entry;
        }
    }
    return leaders;
}

Mass triple(const std::array<Mass,8> &child) {
    Mass first = 0, second = 0, third = 0;
    for (Mass n : child) {
        third += second*n;
        second += first*n;
        first += n;
    }
    return 6*third;
}

struct Picked {
    Mass square = 0, diag = 0, children = 0, t3 = 0;

    void write(std::ostream &out) const { out << ',' << square << ',' << diag << ',' << children << ',' << t3; }
};

Picked measure_picked(const Leaders &leaders, const Labels &a, const Labels &b, int k) {
    struct Retained {
        std::array<Mass,8> child{};
        Mass diag = 0;
        int first = INT32_MAX;
    };
    std::map<std::uint64_t, Retained> picked;
    for (int child = 0; child < 8; ++child)
        for (int i = 0; i < k; ++i) {
            const auto &cell = leaders[child][i];
            if (!cell.mass)
                break;
            auto &parent = picked[pair_label(a[cell.representative], b[cell.representative])];
            parent.child[child] += cell.mass;
            parent.diag += cell.mass*cell.mass;
            parent.first = std::min(parent.first,cell.representative);
        }
    Picked result;
    int winning_first = INT32_MAX;
    for (const auto &[key, parent] : picked) {
        const auto n = std::accumulate(parent.child.begin(), parent.child.end(), Mass{0});
        if (n*n > result.square || (n*n == result.square && parent.first < winning_first)) {
            winning_first = parent.first;
            result.square = n*n;
            result.diag = parent.diag;
            result.children = std::count_if(parent.child.begin(), parent.child.end(), [](Mass v) { return v > 0; });
        }
        result.t3 += triple(parent.child);
    }
    return result;
}

struct Histogram {
    Mass max_square = 0, square = 0, within = 0, t3 = 0;
    std::array<Mass,8> anchor_mass{};
    Mass oracle1_square = 0, oracle4_square = 0;

    void write(std::ostream &out) const {
        out << ',' << max_square << ',' << square << ',' << within << ',' << t3;
        for (Mass n : anchor_mass)
            out << ',' << n;
        out << ',' << oracle1_square << ',' << oracle4_square;
    }
};

Histogram measure_parent(const Window &w, const Labels &a, const Labels &b, const Leaders &leaders,
                         std::vector<std::uint64_t> &keys) {
    // The 32 marked labels are determined entirely by the child ranking.
    // The rank-zero labels are retained separately even when some coincide.
    constexpr int oracle_rank = 4;
    std::vector<std::pair<std::uint64_t,int>> anchors;
    anchors.reserve(8*oracle_rank);
    for (int child = 0; child < 8; ++child)
        for (int rank = 0; rank < oracle_rank; ++rank) {
            const auto &cell = leaders[child][rank];
            if (cell.mass)
                anchors.emplace_back(pair_label(a[cell.representative], b[cell.representative]),
                                     oracle_rank*child+rank);
        }
    std::sort(anchors.begin(), anchors.end());
    auto anchor = anchors.begin();
    keys.clear();
    for (std::size_t i = 0; i < w.saved_id.size(); ++i)
        keys.push_back((pair_label(a[i], b[i]) << 3) | w.child[i]);
    std::sort(keys.begin(), keys.end());
    Histogram stats;
    for (auto it = keys.cbegin(); it != keys.cend();) {
        const auto label = *it >> 3;
        std::array<Mass,8> child{};
        Mass total = 0;
        do {
            const auto key = *it;
            const auto first = it;
            do {
                ++it;
            } while (it != keys.cend() && *it == key);
            const Mass n = it-first;
            child[key & 7] = n;
            total += n;
            stats.within += n*n;
        } while (it != keys.cend() && (*it >> 3) == label);
        stats.max_square = std::max(stats.max_square,total*total);
        stats.square += total*total;
        stats.t3 += triple(child);
        for (; anchor != anchors.end() && anchor->first == label; ++anchor) {
            stats.oracle4_square = std::max(stats.oracle4_square,total*total);
            if (anchor->second % oracle_rank == 0) {
                stats.oracle1_square = std::max(stats.oracle1_square,total*total);
                stats.anchor_mass[anchor->second/oracle_rank] = total;
            }
        }
    }
    if (anchor != anchors.end() || std::any_of(stats.anchor_mass.begin(), stats.anchor_mass.end(),
                                               [](Mass n) { return n == 0; }))
        throw std::logic_error("a child anchor is absent from its completed parent histogram");
    return stats;
}

void measure_pair(std::ostream &out, const Window &w, const Partition &a, const Partition &b,
                  std::vector<std::uint64_t> &keys) {
    const auto leaders = rank_children(w,a,b,keys);
    Mass baseline = 0;
    for (const auto &top : leaders) {
        out << ',' << top.front().mass;
        baseline += top.front().mass*top.front().mass;
    }
    out << ',' << baseline;
    const std::array parents{std::pair{&a.inner,&b.inner}, std::pair{&a.cropped,&b.cropped},
                             std::pair{&a.full,&b.full}};
    std::array<Picked,ranks.size()> previous{};
    Histogram previous_hist;
    for (const auto &[left,right] : parents) {
        const auto hist = measure_parent(w,*left,*right,leaders,keys);
        if (hist.square < hist.within || hist.within < baseline || hist.square < previous_hist.square
            || hist.within < previous_hist.within || hist.max_square < previous_hist.max_square || hist.t3 < previous_hist.t3)
            throw std::logic_error("parent histogram did not preserve refinement or mass");
        hist.write(out);
        Picked lower_rank;
        for (std::size_t r = 0; r < ranks.size(); ++r) {
            const auto chosen = measure_picked(leaders,*left,*right,ranks[r]);
            if (chosen.square > hist.max_square || chosen.t3 > hist.t3 || chosen.square < chosen.diag
                || chosen.square < previous[r].square || chosen.square < lower_rank.square
                || chosen.t3 < previous[r].t3 || chosen.t3 < lower_rank.t3)
                throw std::logic_error("ranked inheritance violates nested scope or rank");
            chosen.write(out);
            previous[r] = lower_rank = chosen;
        }
        previous_hist = hist;
    }
    out << '\n';
}

void analyze(int L, int frames, double beta, const char *destination, char **paths) {
    const int saved_width = std::min(64,L/2);
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53);
    std::vector<Replica> replicas;
    replicas.reserve(chains);
    for (int i = 0; i < chains; ++i)
        replicas.emplace_back(L,saved_width,paths[2*i],paths[2*i+1]);
    std::vector<Window> windows;
    for (int width = 8; width <= saved_width; width *= 2)
        windows.emplace_back(width,saved_width);
    std::vector<std::uint64_t> keys;
    keys.reserve(saved_width*saved_width*saved_width);
    std::ofstream out(destination);
    out.exceptions(std::ios::badbit | std::ios::failbit);
    out << "sample,left,right,w";
    for (int i = 0; i < 8; ++i)
        out << ",child" << i << "_max";
    out << ",baseline";
    for (const char *scope : scopes) {
        for (int i = 0; i < 4; ++i)
            out << ',' << scope << '_' << stats_names[i];
        for (int child = 0; child < 8; ++child)
            out << ',' << scope << "_anchor" << child << "_mass";
        out << ',' << scope << "_oracle1_square," << scope << "_oracle4_square";
        for (int k : ranks)
            for (int i = 4; i < 8; ++i)
                out << ',' << scope << '_' << stats_names[i] << k;
    }
    out << '\n';
    for (int frame = 0; frame < frames; ++frame) {
        for (auto &replica : replicas) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::runtime_error("missing archived ES seed");
            replica.read(seed,cutoff);
        }
        for (const auto &w : windows) {
            std::vector<Partition> partitions;
            partitions.reserve(chains);
            for (const auto &r : replicas)
                partitions.emplace_back(w,r);
            for (int a = 0; a < chains; ++a)
                for (int b = a+1; b < chains; ++b) {
                    out << frame << ',' << a << ',' << b << ',' << w.w;
                    measure_pair(out,w,partitions[a],partitions[b],keys);
                }
        }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 13)
            throw std::invalid_argument("expected L, frames, beta, output, and four spin/label file pairs");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        const double beta = std::stod(argv[3]);
        if (L < 16 || L > 256 || L%4 || frames < 1 || !(beta > 0))
            throw std::invalid_argument("invalid original ES dimensions or beta");
        analyze(L,frames,beta,argv[4],argv+5);
        return 0;
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Usage: contact_current_probe W k wing chain warmup batches sweeps draws [screen [root_limit root_tsv]]
// wing=0: positive caps k steps apart. wing>0: free exterior layers beyond each
// tip plane. wing=-1: select a uniform pair of cuts in the common free column.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <memory>
#include <random>
#include <utility>
#include <vector>

using std::vector;
using Bits = std::uint64_t;
using Edge = std::pair<int, int>;

struct Components {
    vector<int> parent;
    explicit Components(int count) : parent(count, -1) {}
    void reset() { std::fill(parent.begin(), parent.end(), -1); }

    int root(int vertex) {
        while (parent[vertex] >= 0) {
            int above = parent[vertex];
            if (parent[above] >= 0) parent[vertex] = parent[above];
            vertex = parent[vertex];
        }
        return vertex;
    }

    bool join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return false;
        if (parent[i] > parent[j]) std::swap(i, j);
        parent[i] += parent[j];
        parent[j] = i;
        return true;
    }
};

struct Sample {
    int width, layers, area, volume, ghost, size, left, right;
    vector<Edge> edges;
    vector<unsigned char> spin, color, open, tree, odd, parity;
    vector<int> first, next, original_edge, parent, parent_edge, order;
    Components fk;
    std::mt19937_64 random;
    Bits bond_threshold, even_threshold;

    Sample(int w, int spacing, int wing, bool pinned, double beta, Bits seed, bool cold)
        : width(w), layers(spacing - 1 + 2 * wing), area(w*w), volume(area*layers),
          ghost(pinned ? volume : -1), size(volume + pinned), left(wing*area),
          right((wing+spacing-2)*area), spin(size), color(size), parity(size),
          first(size), parent(size), parent_edge(size), fk(size), random(seed),
          bond_threshold(std::ldexp(-std::expm1(-2*beta), 64)),
          even_threshold(std::ldexp(std::tanh(beta/2), 64)) {
        for (int z = 0; z < layers; ++z)
            for (int y = 0; y < w; ++y)
                for (int x = 0; x < w; ++x) {
                    int i = z*area + y*w + x;
                    if (x + 1 < w) edges.emplace_back(i, i+1);
                    if (y + 1 < w) edges.emplace_back(i, i+w);
                    if (z + 1 < layers) edges.emplace_back(i, i+area);
                }
        if (pinned) {
            for (int i = 0; i < area; ++i) {
                edges.emplace_back(i, ghost);
                edges.emplace_back(volume-area+i, ghost);
            }
        }
        open.resize(edges.size());
        tree.resize(edges.size());
        odd.resize(edges.size());
        for (int i = 0; i < volume; ++i) spin[i] = cold ? 1 : random() >> 63;
        if (pinned) spin[ghost] = 1;
    }

    void sweep() {
        fk.reset();
        for (size_t e = 0; e < edges.size(); ++e) {
            auto [i, j] = edges[e];
            open[e] = spin[i] == spin[j] && random() < bond_threshold;
            tree[e] = open[e] && fk.join(i, j);
        }
        int wired = ghost < 0 ? -1 : fk.root(ghost);
        for (int i = 0; i < size; ++i)
            if (fk.parent[i] < 0) color[i] = i == wired ? 1 : random() >> 63;
        for (int i = 0; i < volume; ++i) spin[i] = color[fk.root(i)];
    }

    // Uniform even subgraph of the FK bonds, with prescribed odd sites x,y.
    // On the tree edges the source constraint determines the parity uniquely.
    void add_current(Components& combined, int x = -1, int y = -1,
                     vector<unsigned char>* occupied = nullptr) {
        std::fill(first.begin(), first.end(), -1);
        std::fill(parity.begin(), parity.end(), 0);
        std::fill(odd.begin(), odd.end(), 0);
        next.clear();
        original_edge.clear();
        order.clear();
        if (x >= 0) {
            parity[x] ^= 1;
            parity[y] ^= 1;
        }
        for (int e = 0; e < static_cast<int>(edges.size()); ++e) {
            if (!open[e]) continue;
            auto [i, j] = edges[e];
            if (tree[e]) {
                for (int v : {i, j}) {
                    next.push_back(first[v]);
                    original_edge.push_back(e);
                    first[v] = static_cast<int>(next.size()) - 1;
                }
            } else if (random() >> 63) {
                odd[e] = 1;
                parity[i] ^= 1;
                parity[j] ^= 1;
            }
        }
        std::fill(parent.begin(), parent.end(), -2);
        for (int i = 0; i < size; ++i) {
            if (parent[i] != -2) continue;
            size_t begin = order.size();
            parent[i] = -1;
            order.push_back(i);
            for (size_t k = begin; k < order.size(); ++k) {
                int v = order[k];
                for (int arc = first[v]; arc >= 0; arc = next[arc]) {
                    int e = original_edge[arc];
                    auto [a, b] = edges[e];
                    int u = a == v ? b : a;
                    if (parent[u] != -2) continue;
                    parent[u] = v;
                    parent_edge[u] = e;
                    order.push_back(u);
                }
            }
        }
        for (auto it = order.rbegin(); it != order.rend(); ++it) {
            int v = *it;
            if (parent[v] >= 0) {
                odd[parent_edge[v]] = parity[v];
                parity[parent[v]] ^= parity[v];
            } else if (parity[v]) {
                std::abort();  // Inconsistent sources in an FK component.
            }
        }
        if (occupied) occupied->resize(edges.size());
        for (size_t e = 0; e < edges.size(); ++e) {
            bool present = open[e] && (odd[e] || random() < even_threshold);
            if (present) combined.join(edges[e].first, edges[e].second);
            if (occupied) (*occupied)[e] = present;
        }
    }

    // A successful source must admit an FK path inward from each tip, staying
    // strictly between the two marked planes except at its endpoints.
    vector<Edge> candidates(Components& core) const {
        core.reset();
        vector<int> near_left(area, -1), near_right(area, -1);
        for (size_t e = 0; e < edges.size(); ++e) {
            if (!open[e]) continue;
            auto [i, j] = edges[e];
            if (j >= volume) continue;
            if (i >= left+area && j < right) core.join(i, j);
            if (i >= left && i < left+area && j == i+area) near_left[i-left] = j;
            if (j >= right && j < right+area && j == i+area) near_right[j-right] = i;
        }
        vector<Edge> pairs;
        for (int i = 0; i < area; ++i) {
            if (near_left[i] < 0) continue;
            for (int j = 0; j < area; ++j)
                if (near_right[j] >= 0 && core.root(near_left[i]) == core.root(near_right[j]))
                    pairs.emplace_back(left+i, right+j);
        }
        return pairs;
    }

    bool has_unique_tips(Components& combined, int x, int y) const {
        int component = combined.root(x);
        if (combined.root(y) != component) std::abort();
        if (ghost >= 0 && combined.root(ghost) == component) return false;
        if (left > 0 && combined.root(x-area) == component) return false;
        if (right+area < volume && combined.root(y+area) == component) return false;
        for (int i = 0; i < area; ++i) {
            if (left+i != x && combined.root(left+i) == component) return false;
            if (right+i != y && combined.root(right+i) == component) return false;
        }
        return true;
    }
};

// Physical FK bonds on the entire free host, with two internal planes fixed +.
struct WallSample {
    Sample box;
    int left, right;
    Components original, cut;
    vector<unsigned char> touches, seen_before, seen_after;

    WallSample(int width, int layers, int p, int q, double beta, Bits seed, bool cold)
        : box(width, layers-1, 1, false, beta, seed, cold), left(p*box.area), right(q*box.area),
          original(box.size), cut(box.size), touches(box.size), seen_before(box.size),
          seen_after(box.size) {
        for (int i = 0; i < box.area; ++i) box.spin[left+i] = box.spin[right+i] = 1;
    }

    void sweep() {
        original.reset();
        for (size_t e = 0; e < box.edges.size(); ++e) {
            auto [i, j] = box.edges[e];
            box.open[e] = box.spin[i] == box.spin[j] && box.random() < box.bond_threshold;
            if (box.open[e]) original.join(i, j);
        }
        std::fill(touches.begin(), touches.end(), 0);
        for (int i = 0; i < box.area; ++i) {
            touches[original.root(left+i)] = 1;
            touches[original.root(right+i)] = 1;
        }
        for (int i = 0; i < box.size; ++i)
            if (original.parent[i] < 0) box.color[i] = touches[i] ? 1 : box.random() >> 63;
        for (int i = 0; i < box.volume; ++i) box.spin[i] = box.color[original.root(i)];
    }

    int splits(const vector<unsigned char>& erase) {
        cut.reset();
        for (size_t e = 0; e < box.edges.size(); ++e) {
            auto [i, j] = box.edges[e];
            if (box.open[e] && !erase[i] && !erase[j]) cut.join(i, j);
        }
        std::fill(seen_before.begin(), seen_before.end(), 0);
        std::fill(seen_after.begin(), seen_after.end(), 0);
        int before = 0, after = 0;
        for (int base : {left, right}) {
            for (int i = base; i < base+box.area; ++i) {
                if (erase[i]) std::abort();
                int a = original.root(i), b = cut.root(i);
                if (!seen_before[a]) { seen_before[a] = 1; ++before; }
                if (!seen_after[b]) { seen_after[b] = 1; ++after; }
            }
        }
        if (after < before) std::abort();
        return after-before;
    }
};

#ifndef CONTACT_CURRENT_NO_MAIN
int main(int argc, char** argv) {
    if (argc != 9 && argc != 10 && argc != 12) return 1;
    int w = std::atoi(argv[1]), k = std::atoi(argv[2]), wing = std::atoi(argv[3]);
    int chain = std::atoi(argv[4]), warm = std::atoi(argv[5]), batches = std::atoi(argv[6]);
    int steps = std::atoi(argv[7]), reps = std::atoi(argv[8]);
    bool screen = argc >= 10 && std::atoi(argv[9]) == 1;
    int root_limit = argc == 12 ? std::atoi(argv[10]) : 0;
    if (root_limit < 0) return 1;
    int dumped = 0;
    std::ofstream root_file;
    if (root_limit) {
        root_file.open(argv[11]);
        if (!root_file) return 1;
        root_file << "W\tk\twing\tchain\tseed\twarmup\tbatch\tstep\tdraw\t"
                     "candidates\tdraws\tx\ty\tvertices\n";
    }
    if (w < 2 || w > 64 || k < 4 || k > 512 || wing < -1 || wing > 128 ||
        (wing == -1 && k != 4*w+2) || (screen && wing == 0) || chain < 0 ||
        warm < 0 || batches < 1 || steps < 1 || reps < 1 || reps > 128) return 1;

    constexpr double beta = .221654626;
    Bits seed = 0x2ce1497UL + Bits(w)*65017 + Bits(k)*43017 + Bits(wing)*51137 + Bits(chain)*7919;
    std::mt19937_64 setup(seed), wall_setup(seed ^ 0x8934cf12db7194ULL);
    int exterior = wing < 0 ? 1 : wing;
    Sample red(w, k, exterior, wing == 0, beta, setup(), chain%2 == 0);
    Sample blue(w, k, exterior, wing == 0, beta, setup(), chain%2 == 0);
    Components core(red.size), combined(red.size);
    using WallPair = std::pair<std::unique_ptr<WallSample>, std::unique_ptr<WallSample>>;
    std::map<Edge, WallPair> walls;
    vector<unsigned char> erase(red.volume);
    for (int j = 0; j < warm; ++j) { red.sweep(); blue.sweep(); }

    for (int batch = 0; batch < batches; ++batch) {
        long long active = 0, candidates = 0, flows = 0, accepted = 0;
        double mass = 0, one = 0, two = 0, split = 0, zero = 0;
        for (int step = 0; step < steps; ++step) {
            red.sweep();
            blue.sweep();
            if (wing < 0) {
                red.left = (w-std::uniform_int_distribution<int>(0, w-1)(setup))*red.area;
                red.right = (3*w+2+std::uniform_int_distribution<int>(0, w-1)(setup))*red.area;
            }
            auto pairs = red.candidates(core);
            if (pairs.empty()) continue;
            ++active;
            candidates += pairs.size();
            int draws = std::min<int>(reps, pairs.size());
            for (int j = 0; j < draws; ++j) {
                size_t pick = std::uniform_int_distribution<size_t>(j, pairs.size()-1)(setup);
                std::swap(pairs[j], pairs[pick]);
                auto [x, y] = pairs[j];
                combined.reset();
                red.add_current(combined, x, y);
                blue.add_current(combined);
                ++flows;
                if (!red.has_unique_tips(combined, x, y)) continue;
                ++accepted;
                double weight = double(pairs.size())/draws;
                mass += weight;
                if (dumped < root_limit) {
                    int component = combined.root(x);
                    root_file << w << '\t' << k << '\t' << wing << '\t' << chain << '\t'
                              << seed << '\t' << warm << '\t' << batch << '\t' << step << '\t'
                              << j << '\t' << pairs.size() << '\t' << draws << '\t' << x
                              << '\t' << y << '\t';
                    bool first_vertex = true;
                    for (int v = 0; v < red.volume; ++v) {
                        if (combined.root(v) != component) continue;
                        if (!first_vertex) root_file << ',';
                        root_file << v;
                        first_vertex = false;
                    }
                    root_file << '\n';
                    ++dumped;
                }
                if (!screen) continue;

                Edge cuts{red.left/red.area-1, red.right/red.area+1};
                auto& pair = walls[cuts];
                if (!pair.first) {
                    for (auto sampler : {&pair.first, &pair.second})
                        *sampler = std::make_unique<WallSample>(w, red.layers, cuts.first, cuts.second,
                                                               beta, wall_setup(), chain%2 == 0);
                    for (int i = 0; i < 128; ++i) { pair.first->sweep(); pair.second->sweep(); }
                }
                int component = combined.root(x);
                for (int i = 0; i < red.volume; ++i) erase[i] = combined.root(i) == component;
                for (int i = 0; i < 4; ++i) { pair.first->sweep(); pair.second->sweep(); }
                int a = pair.first->splits(erase), b = pair.second->splits(erase);
                one += weight*(std::exp2(-a)+std::exp2(-b))/2;
                two += weight*std::exp2(-a-b);
                split += weight*(a+b)/2;
                zero += weight*((a == 0)+(b == 0))/2;
            }
        }
        std::cout << std::setprecision(16) << w << '\t' << k << '\t' << wing << '\t' << chain
                  << '\t' << batch << '\t' << steps << '\t' << reps << '\t' << active << '\t'
                  << candidates << '\t' << flows << '\t' << accepted << '\t' << mass;
        if (screen) std::cout << '\t' << one << '\t' << two << '\t' << split << '\t' << zero;
        std::cout << '\n';
    }
}
#endif

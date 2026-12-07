// Gibbs sampler for two physical currents with window-weighted straight or crossed sources.
#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

#include <sys/resource.h>

namespace {

constexpr double beta = .221654626;

struct Layout {
    const Graph& graph;
    int side, half;
    std::vector<int> mirror, folded;
    std::vector<unsigned char> seam;
    std::array<std::vector<int>, 2> windows;
    std::array<std::uint64_t, 2> open_even, support_open_even;

    Layout(const Graph& g, int length, double strength)
        : graph(g), side(length), half(g.n / 2), mirror(g.n), folded(g.n), seam(g.edges.size()) {
        const int plane = side * side;
        const auto band = [this](int i, int lo, int hi) {
            const int center = 4 * (2 * i + 1);
            return lo * side <= center && center < hi * side;
        };
        // Identical uniform-weight windows to seam-hole-source-cut.cpp.
        for (int v = 0; v < g.n; ++v) {
            const int x = v / plane, y = v / side % side, z = v % side;
            mirror[v] = (side - 1 - x) * plane + v % plane;
            folded[v] = std::min(v, mirror[v]);
            if (!band(x, 1, 3) || !band(z, 3, 5)) continue;
            if (band(y, 1, 3)) windows[0].push_back(v);
            if (band(y, 5, 7)) windows[1].push_back(v);
        }
        if (windows[0].empty() || windows[0].size() != windows[1].size()) {
            throw std::logic_error("invalid parent window size");
        }
        for (std::size_t e = 0; e < g.edges.size(); ++e) {
            const auto [a, b] = g.edges[e];
            seam[e] = (a < half) != (b < half);
        }
        for (int k = 0; k < 2; ++k) {
            const double coupling = k ? strength : beta;
            open_even[k] = static_cast<std::uint64_t>(std::tanh(coupling) * 0x1p53);
            support_open_even[k] = static_cast<std::uint64_t>(std::tanh(coupling / 2) * 0x1p53);
        }
    }
};

int ticket(int count, Rng& rng) {
    if (count <= 0) throw std::logic_error("incumbent source pair became infeasible");
    return std::uniform_int_distribution<int>(0, count - 1)(rng);
}

class LeafParity {
public:
    explicit LeafParity(const Graph& g)
        : graph(g), degree(g.n), with_edge(g.n), need(g.n) {
        leaves.reserve(g.n);
        odd.reserve(g.n / 4);
    }

    void prepare() {
        std::fill(degree.begin(), degree.end(), 0);
        std::fill(with_edge.begin(), with_edge.end(), 0);
    }

    void add_tree_edge(int edge) {
        const auto [a, b] = graph.edges[edge];
        ++degree[a];
        ++degree[b];
        with_edge[a] ^= edge;
        with_edge[b] ^= edge;
    }

    void sample(const std::vector<int>& chord, int first, int second, Rng& rng) {
        odd.clear();
        leaves.clear();
        std::fill(need.begin(), need.end(), 0);
        need[first] ^= 1;
        need[second] ^= 1;
        for (int e : chord) {
            if (!(rng() >> 63)) continue;
            const auto [a, b] = graph.edges[e];
            need[a] ^= 1;
            need[b] ^= 1;
            odd.push_back(e);
        }
        for (int v = 0; v < graph.n; ++v) {
            if (degree[v] == 1) leaves.push_back(v);
            if (degree[v] == 0 && need[v]) throw std::logic_error("odd isolated vertex");
        }
        // XOR of the incident edge indices identifies the sole surviving edge of a leaf.
        for (std::size_t k = 0; k < leaves.size(); ++k) {
            const int v = leaves[k];
            if (!degree[v]) {
                if (need[v]) throw std::logic_error("odd forest component");
                continue;
            }
            const int e = with_edge[v];
            const auto [a, b] = graph.edges[e];
            const int neighbor = a ^ b ^ v;
            if (need[v]) {
                odd.push_back(e);
                need[neighbor] ^= 1;
            }
            degree[v] = 0;
            with_edge[neighbor] ^= e;
            if (--degree[neighbor] == 1) leaves.push_back(neighbor);
        }
    }

    std::vector<int> odd;

private:
    const Graph& graph;
    std::vector<unsigned char> degree;
    std::vector<int> with_edge;
    std::vector<unsigned char> need;
    std::vector<int> leaves;
};

class Current {
public:
    explicit Current(const Layout& l)
        : positive(l.graph.n), layout(l), fk(l.graph.n), parity(l.graph), odd(l.seam.size()) {
        tree.reserve(l.graph.n);
        chord.reserve(l.graph.n / 2);
    }

    void initialize(int first, int second, bool dense, Rng& rng) {
        parity.prepare();
        tree.clear();
        chord.clear();
        if (dense) {
            fk.reset();
            for (int e = 0; e < static_cast<int>(odd.size()); ++e) add_open(e);
        } else {
            const std::array step{layout.side * layout.side, layout.side, 1};
            int v = first;
            while (v != second) {
                std::array<int, 3> direction{};
                int count = 0;
                for (int s : step) {
                    const int a = v / s % layout.side, b = second / s % layout.side;
                    if (a != b) direction[count++] = a < b ? s : -s;
                }
                const int w = v + direction[ticket(count, rng)];
                const auto edge = std::minmax(v, w);
                auto found = std::lower_bound(layout.graph.edges.begin(), layout.graph.edges.end(), edge.first,
                    [](const Edge& a, int vertex) { return a.first < vertex; });
                while (found != layout.graph.edges.end() && found->first == edge.first
                       && found->second != edge.second) ++found;
                if (found == layout.graph.edges.end() || *found != Edge{edge.first, edge.second}) {
                    throw std::logic_error("initialization could not find a free-box edge");
                }
                const int e = static_cast<int>(found - layout.graph.edges.begin());
                tree.push_back(e);
                parity.add_tree_edge(e);
                v = w;
            }
        }
        resample_parity(first, second, rng);
    }

    void open(Rng& rng) {
        fk.reset();
        parity.prepare();
        tree.clear();
        chord.clear();
        for (int e = 0; e < static_cast<int>(odd.size()); ++e) {
            if (odd[e] || (rng() >> 11) < layout.open_even[layout.seam[e]]) add_open(e);
        }
    }

    int root(int v) { return fk.root(v); }

    void resample_parity(int first, int second, Rng& rng) {
        parity.sample(chord, first, second, rng);
        std::fill(odd.begin(), odd.end(), 0);
        odd_seam = 0;
        for (int e : parity.odd) {
            odd[e] = 1;
            odd_seam += layout.seam[e];
        }
        if (odd_seam % 2 != 1) throw std::logic_error("opposite-half sources need odd seam parity");
    }

    int odd_count() const { return static_cast<int>(parity.odd.size()); }
    bool is_odd(int edge) const { return odd[edge]; }

    void draw_support(Rng& rng) {
        positive.reset();
        support.clear();
        for (const auto* open : {&tree, &chord}) {
            for (int e : *open) {
                if (odd[e] || (rng() >> 11) < layout.support_open_even[layout.seam[e]]) {
                    const auto [a, b] = layout.graph.edges[e];
                    positive.join(a, b);
                    support.push_back(e);
                }
            }
        }
    }

    Components positive;
    int odd_seam = 0;
    std::vector<int> support;

private:
    const Layout& layout;
    Components fk;
    LeafParity parity;
    std::vector<unsigned char> odd;
    std::vector<int> tree, chord;

    void add_open(int edge) {
        const auto [a, b] = layout.graph.edges[edge];
        if (fk.join(a, b)) {
            tree.push_back(edge);
            parity.add_tree_edge(edge);
        } else {
            chord.push_back(edge);
        }
    }
};

class SourceChain {
public:
    SourceChain(const Layout& l, bool cross, bool dense, bool deep_ports, std::uint64_t seed)
        : layout(l), crossed(cross), read_deep(deep_ports && cross), rng(seed), measure_rng(rng()), first(l),
          second(l), interior(l.graph.n), merged(l.graph.n), odd_merged(l.graph.n),
          deep_interior(read_deep ? l.graph.n : 0), first_projection(l.half) {
        i = draw_window(0);
        j = draw_window(1);
        first.initialize(i, layout.mirror[crossed ? j : i], dense, rng);
        second.initialize(j, layout.mirror[crossed ? i : j], dense, rng);
    }

    void sweep() {
        first.open(rng);
        second.open(rng);
        if (crossed) choose_crossed();
        else {
            i = choose_mirror(first, 0);
            j = choose_mirror(second, 1);
        }
        first.resample_parity(i, layout.mirror[crossed ? j : i], rng);
        second.resample_parity(j, layout.mirror[crossed ? i : j], rng);
    }

    template<class Read>
    void observe(Read read) {
        first.draw_support(measure_rng);
        second.draw_support(measure_rng);
        read(first, second, i, j);
    }

    void measure(int sweep) {
        observe([this, sweep](Current&, Current&, int, int) { report_support(sweep); });
    }

private:
    void report_support(int sweep) {
        const int first_root = first.positive.root(i), second_root = second.positive.root(j);
        if (first.positive.root(layout.mirror[crossed ? j : i]) != first_root
            || second.positive.root(layout.mirror[crossed ? i : j]) != second_root) {
            throw std::logic_error("source support lost its paired endpoint");
        }

        bool direct = false, projected = false;
        int first_size = 0, second_size = 0;
        std::fill(first_projection.begin(), first_projection.end(), 0);
        for (int v = 0; v < layout.graph.n; ++v) {
            if (first.positive.root(v) != first_root) continue;
            ++first_size;
            first_projection[layout.folded[v]] = 1;
        }
        for (int v = 0; v < layout.graph.n; ++v) {
            if (second.positive.root(v) != second_root) continue;
            ++second_size;
            direct |= first.positive.root(v) == first_root;
            projected |= first_projection[layout.folded[v]];
        }

        interior.reset();
        seam_open.clear();
        for (const auto* current : {&first, &second}) {
            for (int e : current->support) {
                const auto [a, b] = layout.graph.edges[e];
                if (layout.seam[e]) seam_open.push_back(e);
                else interior.join(a, b);
            }
        }
        const bool left = interior.root(i) == interior.root(j);
        const bool right = interior.root(layout.mirror[i]) == interior.root(layout.mirror[j]);
        merged = interior;
        odd_merged = interior;
        for (int e : seam_open) {
            const auto [a, b] = layout.graph.edges[e];
            merged.join(a, b);
            if (first.is_odd(e) || second.is_odd(e)) odd_merged.join(a, b);
        }
        const bool full = merged.root(i) == merged.root(j);
        const bool half = left || right;
        const bool retained = odd_merged.root(i) == odd_merged.root(j);
        if ((direct && (!projected || !full)) || (crossed && !projected)
            || (half && !retained) || (retained && !full)) {
            throw std::logic_error("source connectivity containment failed");
        }
        std::cout << sweep << '\t' << direct << '\t' << projected << '\t' << full
                  << '\t' << left << '\t' << right << '\t' << half << '\t' << (left && right)
                  << '\t' << (full && !half) << '\t' << (full && !direct)
                  << '\t' << retained << '\t' << (first.odd_seam == 1 && second.odd_seam == 1)
                  << '\t' << first.odd_seam << '\t' << second.odd_seam
                  << '\t' << first_size << '\t' << second_size << '\t' << first.odd_count() << '\t' << second.odd_count()
                  << '\t' << i << '\t' << j;
        if (read_deep) {
            const auto own_first = deep_counts(first, i, layout.mirror[j], false);
            const auto own_second = deep_counts(second, j, layout.mirror[i], false);
            const auto joint_first = deep_counts(first, i, layout.mirror[j], true);
            const auto joint_second = deep_counts(second, j, layout.mirror[i], true);
            for (const auto& count : {own_first, own_second, joint_first, joint_second}) {
                std::cout << '\t' << count[0] << '\t' << count[1];
            }
        }
        std::cout << '\n';
    }

    const Layout& layout;
    bool crossed, read_deep;
    Rng rng, measure_rng;
    Current first, second;
    Components interior, merged, odd_merged, deep_interior;
    int i, j;
    std::vector<unsigned char> first_projection;
    std::vector<int> eligible, seam_open;
    std::vector<std::pair<std::uint64_t, int>> by_j;
    struct Range { int i, begin, count; };
    std::vector<Range> ranges;

    std::array<int, 2> deep_counts(Current& current, int left, int right, bool union_of_roots) {
        if (!union_of_roots) {
            deep_interior.reset();
            for (int e : current.support) {
                const auto [a, b] = layout.graph.edges[e];
                if (!layout.seam[e]) deep_interior.join(a, b);
            }
        }
        auto& components = union_of_roots ? interior : deep_interior;
        const int l = components.root(left), r = components.root(right);
        const int other_l = union_of_roots ? components.root(layout.mirror[right]) : l;
        const int other_r = union_of_roots ? components.root(layout.mirror[left]) : r;
        std::array<int, 2> count{};
        for (int e : current.support) {
            if (!layout.seam[e] || !current.is_odd(e)) continue;
            const auto [a, b] = layout.graph.edges[e];
            const int left_root = components.root(a), right_root = components.root(b);
            count[0] += left_root == l || left_root == other_l;
            count[1] += right_root == r || right_root == other_r;
        }
        if (!(count[0] % 2 && count[1] % 2)) {
            throw std::logic_error("retained deep-source blocks lost their odd boundary");
        }
        return count;
    }

    int draw_window(int window) {
        const auto& sites = layout.windows[window];
        return sites[ticket(static_cast<int>(sites.size()), rng)];
    }

    int choose_mirror(Current& current, int window) {
        eligible.clear();
        for (int v : layout.windows[window]) {
            if (current.root(v) == current.root(layout.mirror[v])) eligible.push_back(v);
        }
        return eligible[ticket(static_cast<int>(eligible.size()), rng)];
    }

    static std::uint64_t signature(int first_root, int second_root) {
        return (static_cast<std::uint64_t>(first_root) << 32) | static_cast<std::uint64_t>(second_root);
    }

    // Equal signatures encode i ~ j* in the first graph and j ~ i* in the second.
    void choose_crossed() {
        by_j.clear();
        ranges.clear();
        for (int v : layout.windows[1]) {
            by_j.emplace_back(signature(first.root(layout.mirror[v]), second.root(v)), v);
        }
        std::sort(by_j.begin(), by_j.end());

        int count = 0;
        for (int v : layout.windows[0]) {
            const auto mark = signature(first.root(v), second.root(layout.mirror[v]));
            const auto lo = std::lower_bound(by_j.begin(), by_j.end(), std::pair{mark, 0});
            const auto hi = std::upper_bound(by_j.begin(), by_j.end(), std::pair{mark, layout.graph.n});
            if (lo == hi) continue;
            const int length = static_cast<int>(hi - lo);
            ranges.push_back({v, static_cast<int>(lo - by_j.begin()), length});
            count += length;
        }
        int selected = ticket(count, rng);
        for (const auto& range : ranges) {
            if (selected < range.count) {
                i = range.i;
                j = by_j[range.begin + selected].second;
                return;
            }
            selected -= range.count;
        }
        throw std::logic_error("cross-source choice missed its eligible range");
    }
};

}  // namespace

#ifndef SEAM_PORT_SOURCE_CHAIN_LIBRARY
int main(int argc, char** argv) {
    try {
        const bool deep_ports = argc == 10 && std::string_view(argv[9]) == "--deep-ports";
        if (argc != 9 && !deep_ports) {
            throw std::invalid_argument("expected L strength straight|cross seed path|dense burn draws thin [--deep-ports]");
        }
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[6]), draws = std::stoi(argv[7]), thin = std::stoi(argv[8]);
        const double strength = std::stod(argv[2]);
        const auto seed = std::stoull(argv[4]);
        const std::string_view mode = argv[3], start = argv[5];
        if (side < 8 || side > 64 || side % 4 || !(strength > 0 && strength <= beta)
            || (mode != "straight" && mode != "cross") || (start != "path" && start != "dense")
            || burn < 0 || draws <= 0 || thin <= 0 || draws > (std::numeric_limits<int>::max() - burn) / thin) {
            throw std::invalid_argument("invalid source-chain parameters");
        }
        const Graph graph(side, false);
        const Layout layout(graph, side, strength);
        SourceChain chain(layout, mode == "cross", start == "dense", deep_ports, seed);
        for (int n = 0; n < burn; ++n) chain.sweep();
        std::cout << "sweep\tdirect\tprojected\tfull\tleft\tright\thalf\tboth\tseam_needed\tunion_extra"
                     "\todd_retained\tsingle_odd\todd_seam_i\todd_seam_j\tsize_i\tsize_j\todd_i\todd_j\ti\tj";
        if (deep_ports && mode == "cross") {
            std::cout << "\town_i_left\town_i_right\town_j_left\town_j_right"
                         "\tjoint_i_left\tjoint_i_right\tjoint_j_left\tjoint_j_right";
        }
        std::cout << '\n';
        for (int n = 0; n < draws; ++n) {
            for (int t = 0; t < thin; ++t) chain.sweep();
            chain.measure(burn + (n + 1) * thin);
        }
        rusage usage{};
        if (getrusage(RUSAGE_SELF, &usage) == 0) {
#ifdef __APPLE__
            std::cerr << "peak_rss_bytes " << usage.ru_maxrss << '\n';
#else
            std::cerr << "peak_rss_bytes " << 1024LL * usage.ru_maxrss << '\n';
#endif
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
#endif

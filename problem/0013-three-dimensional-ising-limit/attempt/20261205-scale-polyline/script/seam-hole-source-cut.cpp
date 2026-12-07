// Compare physical and folded single-current holes on an independent parent FK graph.
#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr double beta = .221654626;
constexpr int controls = 3;
constexpr std::array labels{"physical", "mirror_union", "folded_root"};

struct Layout {
    const Graph& graph;
    int half;
    std::vector<int> mirror, folded;
    std::vector<double> coupling;
    std::array<std::vector<int>, 2> windows;

    Layout(const Graph& g, int side, double strength)
        : graph(g), half(g.n / 2), mirror(g.n), folded(g.n), coupling(g.edges.size()) {
        const int plane = side * side;
        const auto band = [side](int i, int lo, int hi) {
            const int center = 4 * (2 * i + 1);
            return lo * side <= center && center < hi * side;
        };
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
        for (std::size_t e = 0; e < graph.edges.size(); ++e) {
            const auto [a, b] = graph.edges[e];
            coupling[e] = (a < half) == (b < half) ? beta : strength;
        }
    }
};

class ParentFK {
public:
    ParentFK(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), cutoff(l.coupling.size()), component(l.graph.n),
          spin(l.graph.n), color(l.graph.n) {
        for (std::size_t e = 0; e < cutoff.size(); ++e) {
            cutoff[e] = static_cast<std::uint64_t>(-std::expm1(-2 * layout.coupling[e]) * 0x1p53);
        }
        for (auto& s : spin) s = rng() >> 63;
    }

    void sweep() {
        component.reset();
        tree.clear();
        extra.clear();
        for (int e = 0; e < static_cast<int>(layout.graph.edges.size()); ++e) {
            const auto [a, b] = layout.graph.edges[e];
            if (spin[a] == spin[b] && (rng() >> 11) < cutoff[e]) {
                (component.join(a, b) ? tree : extra).push_back(e);
            }
        }
        for (int v = 0; v < layout.graph.n; ++v) {
            if (component.is_root(v)) color[v] = rng() >> 63;
        }
        for (int v = 0; v < layout.graph.n; ++v) spin[v] = color[component.root(v)];
    }

    void mirrored(int window, std::vector<int>& marks) {
        marks.clear();
        for (int v : layout.windows[window]) {
            if (component.root(v) == component.root(layout.mirror[v])) marks.push_back(v);
        }
    }

    std::vector<int> tree, extra;

private:
    const Layout& layout;
    Rng rng;
    std::vector<std::uint64_t> cutoff;
    Components component;
    std::vector<unsigned char> spin, color;
};

class SourceSupport {
public:
    explicit SourceSupport(const Layout& l)
        : layout(l), parity(l.graph.n, l.graph.edges), physical(l.graph.n), folded(l.half),
          odd(l.coupling.size()), even_open(l.coupling.size()) {
        for (auto& mask : masks) mask.resize(l.graph.n);
        for (std::size_t e = 0; e < even_open.size(); ++e) even_open[e] = std::tanh(l.coupling[e] / 2);
    }

    void draw(const ParentFK& parent, int source, Rng& rng) {
        const int reflected = layout.mirror[source];
        parity.sample(parent.tree, parent.extra, source, reflected, rng);
        physical.reset();
        folded.reset();
        positive.clear();
        odd_ports.clear();
        std::fill(odd.begin(), odd.end(), 0);
        for (int e : parity.odd) {
            odd[e] = 1;
            add(e);
            const auto [a, b] = layout.graph.edges[e];
            if (layout.folded[a] == layout.folded[b]) odd_ports.push_back(layout.folded[a]);
        }
        // Parity and FK are both retained. An even FK-open edge is occupied
        // with probability tanh(J/2); a closed edge has zero current.
        for (const auto* opened : {&parent.tree, &parent.extra}) {
            for (int e : *opened) {
                if (!odd[e] && uniform(rng) < even_open[e]) add(e);
            }
        }
        const int root = physical.root(source), folded_root = folded.root(layout.folded[source]);
        if (physical.root(reflected) != root) throw std::logic_error("source current missed its mirror");
        for (int v = 0; v < layout.graph.n; ++v) masks[0][v] = physical.root(v) == root;
        for (int v = 0; v < layout.graph.n; ++v) {
            masks[1][v] = masks[0][v] || masks[0][layout.mirror[v]];
            masks[2][v] = folded.root(layout.folded[v]) == folded_root;
            if (masks[1][v] && !masks[2][v]) throw std::logic_error("folded root lost a physical source site");
        }
    }

    std::array<std::vector<unsigned char>, controls> masks;
    std::vector<int> positive, odd_ports;

private:
    const Layout& layout;
    Parity parity;
    Components physical, folded;
    std::vector<unsigned char> odd;
    std::vector<double> even_open;

    void add(int edge) {
        positive.push_back(edge);
        const auto [a, b] = layout.graph.edges[edge];
        physical.join(a, b);
        folded.join(layout.folded[a], layout.folded[b]);
    }
};

struct Totals {
    int positive_pairs = 0;
    std::int64_t first = 0, first_square = 0, second = 0, second_square = 0;
    std::int64_t pair = 0, pair_square = 0;
    std::array<std::int64_t, controls> cut{}, endpoints{}, both_endpoints{}, size{};
    std::int64_t physical_hit = 0, projection_hit = 0, folded_hit = 0, four_connected = 0;
    std::int64_t root_removed = 0, root_portless = 0;
    double average_root_removed = 0., average_root_portless = 0.;
};

class Trial {
public:
    Trial(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), first(l, rng()), second(l, rng()), support(l),
          pruned{Components(l.graph.n), Components(l.graph.n), Components(l.graph.n)},
          second_rng(seed ^ 0x1ae69c7bd35f4261ULL), other_support(l), joined(l.graph.n),
          folded_remainder(l.half), reaches_port(l.half) {}

    void sweep() {
        first.sweep();
        second.sweep();
    }

    void measure(Totals& totals, bool kernel) {
        first.mirrored(0, first_marks);
        second.mirrored(1, second_marks);
        const auto a = static_cast<std::int64_t>(first_marks.size());
        const auto b = static_cast<std::int64_t>(second_marks.size());
        const auto weight = a * b;
        totals.first += a;
        totals.first_square += a * a;
        totals.second += b;
        totals.second_square += b * b;
        totals.pair += weight;
        totals.pair_square += weight * weight;
        if (!weight) return;
        ++totals.positive_pairs;
        std::uniform_int_distribution<std::size_t> choose(0, first_marks.size() - 1);
        const int i = first_marks[choose(rng)];
        support.draw(first, i, rng);
        if (kernel) {
            std::uniform_int_distribution<std::size_t> choose_second(0, second_marks.size() - 1);
            const int j = second_marks[choose_second(second_rng)];
            other_support.draw(second, j, second_rng);
            measure_kernel(i, j, weight, totals);
        }

        for (auto& components : pruned) components.reset();
        for (const auto* opened : {&second.tree, &second.extra}) {
            for (int e : *opened) {
                const auto [u, v] = layout.graph.edges[e];
                for (int k = 0; k < controls; ++k) {
                    const auto& mask = support.masks[k];
                    if (!mask[u] && !mask[v]) pruned[k].join(u, v);
                }
            }
        }
        for (int k = 0; k < controls; ++k) {
            const auto& mask = support.masks[k];
            totals.size[k] += weight * std::count(mask.begin(), mask.end(), 1);
            for (int j : second_marks) {
                const int reflected = layout.mirror[j];
                if (mask[j] || mask[reflected]) {
                    totals.endpoints[k] += a;
                    if (mask[j] && mask[reflected]) totals.both_endpoints[k] += a;
                } else if (pruned[k].root(j) != pruned[k].root(reflected)) {
                    totals.cut[k] += a;
                }
            }
        }
    }

private:
    const Layout& layout;
    Rng rng;
    ParentFK first, second;
    SourceSupport support;
    std::array<Components, controls> pruned;
    std::vector<int> first_marks, second_marks;
    Rng second_rng;
    SourceSupport other_support;
    Components joined, folded_remainder;
    std::vector<unsigned char> reaches_port;

    void measure_kernel(int i, int j, std::int64_t weight, Totals& totals) {
        bool physical_hit = false, projection_hit = false, folded_hit = false;
        for (int v = 0; v < layout.graph.n; ++v) {
            physical_hit |= support.masks[0][v] && other_support.masks[0][v];
            projection_hit |= support.masks[1][v] && other_support.masks[1][v];
            folded_hit |= support.masks[2][v] && other_support.masks[2][v];
        }
        joined.reset();
        for (const auto* occupied : {&support.positive, &other_support.positive}) {
            for (int e : *occupied) {
                const auto [a, b] = layout.graph.edges[e];
                joined.join(a, b);
            }
        }
        const bool four_connected = joined.root(i) == joined.root(j);
        if ((physical_hit && (!projection_hit || !four_connected)) || (projection_hit && !folded_hit)) {
            throw std::logic_error("source overlap containment failed");
        }
        totals.physical_hit += weight * physical_hit;
        totals.projection_hit += weight * projection_hit;
        totals.folded_hit += weight * folded_hit;
        totals.four_connected += weight * four_connected;
        measure_ports(i, projection_hit, weight, totals);
    }

    void measure_ports(int i, bool projection_hit, std::int64_t weight, Totals& totals) {
        const auto& removed = other_support.masks[1];
        folded_remainder.reset();
        for (int e : support.positive) {
            const auto [a, b] = layout.graph.edges[e];
            if (!removed[a] && !removed[b]) folded_remainder.join(layout.folded[a], layout.folded[b]);
        }
        std::fill(reaches_port.begin(), reaches_port.end(), 0);
        for (int port : support.odd_ports) {
            if (!removed[port]) reaches_port[folded_remainder.root(port)] = 1;
        }
        const bool root_removed = removed[i];
        const bool root_portless = !root_removed && !reaches_port[folded_remainder.root(i)];
        if ((root_removed || root_portless) && !projection_hit) {
            throw std::logic_error("odd-port witness failed to force projection overlap");
        }
        totals.root_removed += weight * root_removed;
        totals.root_portless += weight * root_portless;

        int count = 0, removed_count = 0, portless_count = 0;
        for (int v : layout.windows[0]) {
            if (!support.masks[2][v]) continue;
            ++count;
            if (removed[v]) ++removed_count;
            else if (!reaches_port[folded_remainder.root(v)]) ++portless_count;
        }
        if (!count) throw std::logic_error("folded source component missed its own window");
        totals.average_root_removed += static_cast<double>(weight) * removed_count / count;
        totals.average_root_portless += static_cast<double>(weight) * portless_count / count;
    }
};

}  // namespace

int main(int argc, char** argv) {
    const bool kernel = argc == 8 && std::string_view(argv[7]) == "--kernel";
    if (argc != 7 && !kernel) throw std::invalid_argument("expected L seed burn parent-pairs thinning seam-strength [--kernel]");
    const int side = std::stoi(argv[1]), burn = std::stoi(argv[3]), draws = std::stoi(argv[4]), thin = std::stoi(argv[5]);
    const auto seed = std::stoull(argv[2]);
    const double strength = std::stod(argv[6]);
    if (side < 8 || side % 4 || burn < 0 || draws <= 0 || thin <= 0 || !(strength >= 0 && strength <= beta)) {
        throw std::invalid_argument("invalid parent-pair parameters");
    }
    const Graph graph(side, false);
    const Layout layout(graph, side, strength);
    Trial trial(layout, seed);
    for (int i = 0; i < burn; ++i) trial.sweep();
    Totals totals;
    for (int i = 0; i < draws; ++i) {
        for (int j = 0; j < thin; ++j) trial.sweep();
        trial.measure(totals, kernel);
    }
    std::cout << "side\tseed\twindow_size\tdraws\tpositive_pairs\tfirst\tfirst_square\tsecond\tsecond_square\tpair\tpair_square";
    for (const auto& label : labels) {
        std::cout << '\t' << label << "_cut\t" << label << "_endpoints\t" << label << "_both\t" << label << "_size";
    }
    if (kernel) {
        std::cout << "\tphysical_hit\tprojection_hit\tfolded_hit\tfour_connected\troot_removed\troot_portless"
                  << "\taverage_root_removed\taverage_root_portless";
    }
    std::cout << '\n' << side << '\t' << seed << '\t' << layout.windows[0].size() << '\t' << draws << '\t'
              << totals.positive_pairs << '\t' << totals.first << '\t' << totals.first_square << '\t' << totals.second
              << '\t' << totals.second_square << '\t' << totals.pair << '\t' << totals.pair_square;
    for (int k = 0; k < controls; ++k) {
        std::cout << '\t' << totals.cut[k] << '\t' << totals.endpoints[k] << '\t' << totals.both_endpoints[k]
                  << '\t' << totals.size[k];
    }
    if (kernel) {
        std::cout << '\t' << totals.physical_hit << '\t' << totals.projection_hit << '\t' << totals.folded_hit
                  << '\t' << totals.four_connected << '\t' << totals.root_removed << '\t' << totals.root_portless
                  << '\t' << std::setprecision(17) << totals.average_root_removed << '\t' << totals.average_root_portless;
    }
    std::cout << '\n';
}

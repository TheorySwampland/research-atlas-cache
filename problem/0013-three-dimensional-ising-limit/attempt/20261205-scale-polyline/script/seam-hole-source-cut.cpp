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
    int half, plane;
    std::vector<int> mirror, folded;
    std::vector<double> coupling;
    std::array<std::vector<int>, 2> windows;

    Layout(const Graph& g, int side, double strength)
        : graph(g), half(g.n / 2), plane(side * side), mirror(g.n), folded(g.n), coupling(g.edges.size()) {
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
          spin(l.graph.n), color(l.graph.n), window_mass(l.graph.n) {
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

    int root(int v) { return component.root(v); }

    double window_variance() {
        std::fill(window_mass.begin(), window_mass.end(), 0);
        double variance = 0.;
        for (const auto& window : layout.windows) {
            for (int v : window) {
                variance += window_mass[root(v)]++ + .5;
                variance += window_mass[root(layout.mirror[v])]++ + .5;
            }
        }
        return variance;
    }

    std::vector<int> tree, extra;

private:
    const Layout& layout;
    Rng rng;
    std::vector<std::uint64_t> cutoff;
    Components component;
    std::vector<unsigned char> spin, color;
    std::vector<int> window_mass;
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
        draw(parent, source, layout.mirror[source], rng);
    }

    void draw(const ParentFK& parent, int source, int destination, Rng& rng) {
        draw(parent.tree, parent.extra, source, destination, rng);
    }

    void draw(const std::vector<int>& tree, const std::vector<int>& extra, int source, int destination, Rng& rng) {
        parity.sample(tree, extra, source, destination, rng);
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
        for (const auto* opened : {&tree, &extra}) {
            for (int e : *opened) {
                if (!odd[e] && uniform(rng) < even_open[e]) add(e);
            }
        }
        const int root = physical.root(source), folded_root = folded.root(layout.folded[source]);
        if (physical.root(destination) != root) throw std::logic_error("source current missed its other endpoint");
        for (int v = 0; v < layout.graph.n; ++v) masks[0][v] = physical.root(v) == root;
        for (int v = 0; v < layout.graph.n; ++v) {
            masks[1][v] = masks[0][v] || masks[0][layout.mirror[v]];
            masks[2][v] = folded.root(layout.folded[v]) == folded_root;
            if (masks[1][v] && !masks[2][v]) throw std::logic_error("folded root lost a physical source site");
        }
    }

    std::array<std::vector<unsigned char>, controls> masks;
    std::vector<int> positive, odd_ports;

    std::array<int, 2> deep_odd_ports(int left, int right, Components& half_support) const {
        half_support.reset();
        for (int e : positive) {
            const auto [a, b] = layout.graph.edges[e];
            if (layout.folded[a] != layout.folded[b]) half_support.join(a, b);
        }
        const int left_root = half_support.root(left), right_root = half_support.root(right);
        std::array<int, 2> counts{};
        for (int v : odd_ports) {
            counts[0] += half_support.root(v) == left_root;
            counts[1] += half_support.root(layout.mirror[v]) == right_root;
        }
        if (!(counts[0] % 2 && counts[1] % 2)) throw std::logic_error("deep source block lost its odd boundary");
        return counts;
    }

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

enum PortField {
    left_connected, right_connected, both_connected, half_connected, join_once, join_multiple,
    odd_retained, odd_retained_join, single_odd_sector, single_odd_connected, single_odd_join,
    odd_retained_single, direct_half, direct_join_once, direct_join_multiple, even_port_present, port_fields
};

constexpr std::array<const char*, port_fields> port_names{
    "left_connected", "right_connected", "both_connected", "half_connected", "join_once", "join_multiple",
    "odd_retained", "odd_retained_join", "single_odd_sector", "single_odd_connected", "single_odd_join",
    "odd_retained_single", "direct_half", "direct_join_once", "direct_join_multiple", "even_port_present"
};

struct PortCounts {
    std::array<std::int64_t, port_fields> weighted{};
    std::array<int, port_fields> observed{};

    void add(PortField field, bool event, std::int64_t weight) {
        if (!event) return;
        weighted[field] += weight;
        ++observed[field];
    }
};

class PortJoin {
public:
    explicit PortJoin(const Layout& l)
        : layout(l), interior(l.graph.n), merged(l.graph.n), odd_only(l.graph.n), active(l.half),
          odd(l.half), side_parity(l.graph.n), merged_parity(l.graph.n), touches(l.graph.n) {}

    void measure(const SourceSupport& first, const SourceSupport& second, int i, int j,
                 bool physical_hit, bool four_connected, std::int64_t weight, PortCounts& totals,
                 bool crossed = false) {
        interior.reset();
        std::fill(active.begin(), active.end(), 0);
        std::fill(odd.begin(), odd.end(), 0);
        for (const auto* support : {&first, &second}) {
            if (support->odd_ports.size() % 2 != 1) throw std::logic_error("odd seam cardinality must be odd");
            for (int e : support->positive) {
                const auto [a, b] = layout.graph.edges[e];
                if (layout.folded[a] == layout.folded[b]) active[layout.folded[a]] = 1;
                else interior.join(a, b);
            }
        }
        for (int v : first.odd_ports) odd[v] |= 1;
        for (int v : second.odd_ports) odd[v] |= 2;

        merged = interior;
        odd_only = interior;
        bool even_only_port = false;
        const int begin = layout.half - layout.plane;
        for (int v = begin; v < layout.half; ++v) {
            if (!active[v]) continue;
            merged.join(v, layout.mirror[v]);
            if (odd[v]) odd_only.join(v, layout.mirror[v]);
            else even_only_port = true;
        }

        const int left_i = interior.root(i), left_j = interior.root(j);
        const int right_i = interior.root(layout.mirror[i]), right_j = interior.root(layout.mirror[j]);
        const bool left = left_i == left_j, right = right_i == right_j;
        if (four_connected != (merged.root(i) == merged.root(j))) {
            throw std::logic_error("physical union and port merge disagree");
        }
        check_parities(left, right, four_connected);

        const bool half = left || right;
        const bool seam = four_connected && !half;
        const bool once = !half && connects_both_odd_blocks(left_i, left_j, right_i, right_j);
        const bool multiple = seam && !once;
        const bool odd_connected = odd_only.root(i) == odd_only.root(j);
        const bool single = first.odd_ports.size() == 1 && second.odd_ports.size() == 1;
        const int other_i = layout.mirror[crossed ? j : i], other_j = layout.mirror[crossed ? i : j];
        if ((once && !seam) || (odd_connected && !four_connected) || (half && !odd_connected)
            || odd_only.root(i) != odd_only.root(other_i) || odd_only.root(j) != odd_only.root(other_j)) {
            throw std::logic_error("invalid port-join classification");
        }
        totals.add(left_connected, left, weight);
        totals.add(right_connected, right, weight);
        totals.add(both_connected, left && right, weight);
        totals.add(half_connected, half, weight);
        totals.add(join_once, once, weight);
        totals.add(join_multiple, multiple, weight);
        totals.add(odd_retained, odd_connected, weight);
        totals.add(odd_retained_join, odd_connected && seam, weight);
        totals.add(single_odd_sector, single, weight);
        totals.add(single_odd_connected, single && four_connected, weight);
        totals.add(single_odd_join, single && seam, weight);
        totals.add(odd_retained_single, single && odd_connected, weight);
        totals.add(direct_half, physical_hit && half, weight);
        totals.add(direct_join_once, physical_hit && once, weight);
        totals.add(direct_join_multiple, physical_hit && multiple, weight);
        totals.add(even_port_present, even_only_port, weight);
    }

private:
    const Layout& layout;
    Components interior, merged, odd_only;
    std::vector<unsigned char> active, odd, side_parity, merged_parity, touches;

    void check_parities(bool left, bool right, bool four_connected) {
        std::fill(side_parity.begin(), side_parity.end(), 0);
        std::fill(merged_parity.begin(), merged_parity.end(), 0);
        for (int v = layout.half - layout.plane; v < layout.half; ++v) {
            if (odd[v] != 1 && odd[v] != 2) continue;
            side_parity[interior.root(v)] ^= 1;
            side_parity[interior.root(layout.mirror[v])] ^= 1;
            merged_parity[merged.root(v)] ^= 1;
        }
        const auto middle = side_parity.begin() + layout.half;
        if (std::count(side_parity.begin(), middle, 1) != (left ? 0 : 2)
            || std::count(middle, side_parity.end(), 1) != (right ? 0 : 2)
            || std::count(merged_parity.begin(), merged_parity.end(), 1) != (four_connected ? 0 : 2)) {
            throw std::logic_error("odd blocks and source connectivity disagree");
        }
    }

    bool connects_both_odd_blocks(int left_i, int left_j, int right_i, int right_j) {
        std::fill(touches.begin(), touches.end(), 0);
        for (int v = layout.half - layout.plane; v < layout.half; ++v) {
            if (!active[v]) continue;
            const int left = interior.root(v), right = interior.root(layout.mirror[v]);
            if (right == right_i) touches[left] |= 1;
            if (right == right_j) touches[left] |= 2;
            if (left == left_i) touches[right] |= 1;
            if (left == left_j) touches[right] |= 2;
            if (touches[left] == 3 || touches[right] == 3) return true;
        }
        return false;
    }
};

class CrossPairs {
public:
    struct Choice { int i = -1, j = -1, weight = 0; };

    explicit CrossPairs(const Layout& l) : layout(l) {}

    Choice choose(ParentFK& first, ParentFK& second, Rng& rng) {
        by_j.clear();
        ranges.clear();
        for (int j : layout.windows[1]) by_j.emplace_back(key(first.root(layout.mirror[j]), second.root(j)), j);
        std::sort(by_j.begin(), by_j.end());

        int weight = 0;
        for (int i : layout.windows[0]) {
            const auto mark = key(first.root(i), second.root(layout.mirror[i]));
            const auto lo = std::lower_bound(by_j.begin(), by_j.end(), std::pair{mark, 0});
            const auto hi = std::upper_bound(by_j.begin(), by_j.end(), std::pair{mark, layout.graph.n});
            const int count = static_cast<int>(hi - lo);
            if (!count) continue;
            ranges.push_back({i, static_cast<int>(lo - by_j.begin()), count});
            weight += count;
        }
        if (!weight) return {};
        std::uniform_int_distribution<int> ticket(0, weight - 1);
        int selected = ticket(rng);
        for (const auto& range : ranges) {
            if (selected < range.count) return {range.i, by_j[range.begin + selected].second, weight};
            selected -= range.count;
        }
        throw std::logic_error("cross-pair choice missed its counted eligibility");
    }

private:
    struct Range { int i, begin, count; };
    const Layout& layout;
    std::vector<std::pair<std::uint64_t, int>> by_j;
    std::vector<Range> ranges;

    static std::uint64_t key(int first, int second) {
        return (static_cast<std::uint64_t>(first) << 32) | static_cast<std::uint64_t>(second);
    }
};

struct CrossTotals {
    std::int64_t weight = 0, weight_square = 0, physical_hit = 0, four_connected = 0;
    int positive_pairs = 0;
    PortCounts ports;
    std::array<std::int64_t, 4> deep_port_sum{}, deep_one{};
    std::int64_t deep_one_left = 0, deep_one_right = 0, deep_one_both = 0, deep_one_both_connected = 0;
};

struct Totals {
    int positive_pairs = 0;
    std::int64_t first = 0, first_square = 0, second = 0, second_square = 0;
    std::int64_t pair = 0, pair_square = 0;
    std::array<std::int64_t, controls> cut{}, endpoints{}, both_endpoints{}, size{};
    std::int64_t physical_hit = 0, projection_hit = 0, folded_hit = 0, four_connected = 0;
    std::int64_t root_removed = 0, root_portless = 0;
    double average_root_removed = 0., average_root_portless = 0.;
    PortCounts ports;
    CrossTotals crossed;
    double parent_window_variance = 0.;
};

class Trial {
public:
    Trial(const Layout& l, std::uint64_t seed)
        : layout(l), rng(seed), first(l, rng()), second(l, rng()), support(l),
          pruned{Components(l.graph.n), Components(l.graph.n), Components(l.graph.n)},
          second_rng(seed ^ 0x1ae69c7bd35f4261ULL), other_support(l), joined(l.graph.n),
          folded_remainder(l.half), reaches_port(l.half), port_join(l), cross_pairs(l),
          cross_pick(seed ^ 0x74294a1cb6c08601ULL), cross_first(seed ^ 0xf06b1e750ac471b3ULL),
          cross_second(seed ^ 0x42c1808b1ed7ac25ULL), half_support(l.graph.n) {}

    void sweep() {
        first.sweep();
        second.sweep();
    }

    void measure(Totals& totals, bool kernel, bool classify_ports, bool crossed, bool contrast) {
        if (contrast) totals.parent_window_variance += first.window_variance();
        if (crossed) measure_crossed(totals.crossed);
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
            measure_kernel(i, j, weight, totals, classify_ports);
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
    PortJoin port_join;
    CrossPairs cross_pairs;
    Rng cross_pick, cross_first, cross_second;
    Components half_support;

    bool joined_sources(int i, int j) {
        joined.reset();
        for (const auto* occupied : {&support.positive, &other_support.positive}) {
            for (int e : *occupied) {
                const auto [a, b] = layout.graph.edges[e];
                joined.join(a, b);
            }
        }
        return joined.root(i) == joined.root(j);
    }

    void measure_crossed(CrossTotals& totals) {
        const auto choice = cross_pairs.choose(first, second, cross_pick);
        const std::int64_t weight = choice.weight;
        totals.weight += weight;
        totals.weight_square += weight * weight;
        if (!weight) return;
        ++totals.positive_pairs;
        const int i = choice.i, j = choice.j;
        support.draw(first, i, layout.mirror[j], cross_first);
        other_support.draw(second, j, layout.mirror[i], cross_second);
        bool direct = false;
        for (int v = 0; v < layout.graph.n; ++v) {
            if (support.masks[0][v] && other_support.masks[0][v]) {
                direct = true;
                break;
            }
        }
        const bool connected = joined_sources(i, j);
        if (direct && !connected) throw std::logic_error("intersecting cross sources were disconnected");
        totals.physical_hit += weight * direct;
        totals.four_connected += weight * connected;
        port_join.measure(support, other_support, i, j, direct, connected, weight, totals.ports, true);

        const auto a = support.deep_odd_ports(i, layout.mirror[j], half_support);
        const auto b = other_support.deep_odd_ports(j, layout.mirror[i], half_support);
        const std::array<int, 4> deep{a[0], a[1], b[0], b[1]};
        for (std::size_t k = 0; k < deep.size(); ++k) {
            totals.deep_port_sum[k] += weight * deep[k];
            totals.deep_one[k] += weight * (deep[k] == 1);
        }
        const bool one_left = a[0] == 1 && b[0] == 1, one_right = a[1] == 1 && b[1] == 1;
        totals.deep_one_left += weight * one_left;
        totals.deep_one_right += weight * one_right;
        totals.deep_one_both += weight * (one_left && one_right);
        totals.deep_one_both_connected += weight * (one_left && one_right && connected);
    }

    void measure_kernel(int i, int j, std::int64_t weight, Totals& totals, bool classify_ports) {
        bool physical_hit = false, projection_hit = false, folded_hit = false;
        for (int v = 0; v < layout.graph.n; ++v) {
            physical_hit |= support.masks[0][v] && other_support.masks[0][v];
            projection_hit |= support.masks[1][v] && other_support.masks[1][v];
            folded_hit |= support.masks[2][v] && other_support.masks[2][v];
        }
        const bool four_connected = joined_sources(i, j);
        if ((physical_hit && (!projection_hit || !four_connected)) || (projection_hit && !folded_hit)) {
            throw std::logic_error("source overlap containment failed");
        }
        totals.physical_hit += weight * physical_hit;
        totals.projection_hit += weight * projection_hit;
        totals.folded_hit += weight * folded_hit;
        totals.four_connected += weight * four_connected;
        measure_ports(i, projection_hit, weight, totals);
        if (classify_ports) port_join.measure(support, other_support, i, j, physical_hit, four_connected, weight, totals.ports);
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

#ifndef SEAM_HOLE_SOURCE_CUT_NO_MAIN
int main(int argc, char** argv) {
    const bool classify_ports = argc == 8 && std::string_view(argv[7]) == "--port-join";
    const bool crossed = argc == 8 && std::string_view(argv[7]) == "--cross-pair";
    const bool contrast = argc == 8 && std::string_view(argv[7]) == "--strength-contrast";
    const bool kernel = contrast || crossed || classify_ports || (argc == 8 && std::string_view(argv[7]) == "--kernel");
    if (argc != 7 && !kernel) throw std::invalid_argument("expected L seed burn parent-pairs thinning seam-strength [mode]");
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
        trial.measure(totals, kernel, classify_ports, crossed, contrast);
    }
    std::cout << "side\tseed\twindow_size\tdraws\tpositive_pairs\tfirst\tfirst_square\tsecond\tsecond_square\tpair\tpair_square";
    for (const auto& label : labels) {
        std::cout << '\t' << label << "_cut\t" << label << "_endpoints\t" << label << "_both\t" << label << "_size";
    }
    if (kernel) {
        std::cout << "\tphysical_hit\tprojection_hit\tfolded_hit\tfour_connected\troot_removed\troot_portless"
                  << "\taverage_root_removed\taverage_root_portless";
    }
    if (classify_ports) {
        for (const auto* name : port_names) std::cout << "\tport_" << name << "\tobserved_port_" << name;
    }
    if (crossed) {
        std::cout << "\tcross_weight\tcross_weight_square\tcross_positive_pairs\tcross_physical_hit\tcross_four_connected"
                  << "\tcross_deep_one_left\tcross_deep_one_right\tcross_deep_one_both\tcross_deep_one_both_connected";
        for (const auto* label : {"first_left", "first_right", "second_left", "second_right"}) {
            std::cout << "\tcross_deep_odd_sum_" << label << "\tcross_deep_one_" << label;
        }
        for (const auto* name : port_names) std::cout << "\tcross_port_" << name << "\tobserved_cross_port_" << name;
    }
    if (contrast) std::cout << "\tparent_window_variance";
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
    if (classify_ports) {
        for (int p = 0; p < port_fields; ++p) {
            std::cout << '\t' << totals.ports.weighted[p] << '\t' << totals.ports.observed[p];
        }
    }
    if (crossed) {
        const auto& c = totals.crossed;
        std::cout << '\t' << c.weight << '\t' << c.weight_square << '\t' << c.positive_pairs << '\t' << c.physical_hit
                  << '\t' << c.four_connected << '\t' << c.deep_one_left << '\t' << c.deep_one_right
                  << '\t' << c.deep_one_both << '\t' << c.deep_one_both_connected;
        for (std::size_t k = 0; k < c.deep_port_sum.size(); ++k) {
            std::cout << '\t' << c.deep_port_sum[k] << '\t' << c.deep_one[k];
        }
        for (int p = 0; p < port_fields; ++p) {
            std::cout << '\t' << c.ports.weighted[p] << '\t' << c.ports.observed[p];
        }
    }
    if (contrast) std::cout << '\t' << std::setprecision(17) << totals.parent_window_variance;
    std::cout << '\n';
}
#endif

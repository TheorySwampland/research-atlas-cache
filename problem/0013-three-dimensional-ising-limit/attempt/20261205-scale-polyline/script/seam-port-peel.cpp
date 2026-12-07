#define SEAM_PORT_SOURCE_CHAIN_LIBRARY
#include "seam-port-source-chain.cpp"

#include <numeric>
#include <optional>

namespace {

using Terminals = std::array<std::array<int, 2>, 2>;
constexpr int layers = 3;

struct SiteDomain {
    std::vector<int> vertices;
    std::array<std::vector<int>, 2> support;
    std::array<int, 3> lower{}, upper{};
    Terminals terminal{};
    bool hit = false;

    int holes() const {
        const int volume = (upper[0] - lower[0]) * (upper[1] - lower[1]) * (upper[2] - lower[2]);
        return volume - static_cast<int>(vertices.size());
    }
};

struct Cut {
    int axis, boundary;
};

struct Layer {
    int entered = 0, split = 0, split_holey = 0, no_plane = 0;
    int live = 0, live0 = 0, live1 = 0, live2 = 0, multiport = 0;
    int raw_hits = 0, raw_both = 0, multiport_hits = 0;
    int hit = 0, any = 0, both = 0, parent_any = 0, cumulative = 0;
    int hole_hit = 0, hole_any = 0, hole_parent_any = 0;
    int proper_hit = 0, proper_any = 0, proper_both = 0, proper_hole_hit = 0, proper_hole_any = 0;
    int proper_hole_parent_any = 0, proper_hole_both = 0;
    int deleted_components = 0, deleted_vertices = 0, holes_in_live = 0;
    int live_holey = 0, inherited_hole_live = 0;
    int same_color = 0, same_color_unresolved = 0, same_color_raw_hit = 0;
    int shared_labels = 0, shared_terminal_port = 0, shared_port_port = 0;
    int frontier = 0, unresolved = 0, cumulative_unresolved = 0;

    static void header(int depth) {
        constexpr std::string_view fields[] = {
            "entered", "split", "split_holey", "no_plane", "live", "live0", "live1", "live2", "multiport",
            "raw_hits", "raw_both", "multiport_hits", "hit", "any", "both", "parent_any", "cumulative",
            "hole_hit", "hole_any", "hole_parent_any", "proper_hit", "proper_any", "proper_both", "proper_hole_hit",
            "proper_hole_any", "proper_hole_parent_any", "proper_hole_both", "deleted_components", "deleted_vertices",
            "holes_in_live", "live_holey",
            "inherited_hole_live", "same_color", "same_color_unresolved", "same_color_raw_hit", "shared_labels",
            "shared_terminal_port", "shared_port_port", "frontier", "unresolved", "cumulative_unresolved",
        };
        for (auto field : fields) std::cout << '\t' << depth << '_' << field;
    }

    void write() const {
        for (int value : {entered, split, split_holey, no_plane, live, live0, live1, live2, multiport,
                          raw_hits, raw_both, multiport_hits, hit, any, both, parent_any, cumulative,
                          hole_hit, hole_any, hole_parent_any, proper_hit, proper_any, proper_both, proper_hole_hit,
                          proper_hole_any, proper_hole_parent_any, proper_hole_both, deleted_components, deleted_vertices,
                          holes_in_live, live_holey,
                          inherited_hole_live, same_color, same_color_unresolved, same_color_raw_hit, shared_labels,
                          shared_terminal_port, shared_port_port, frontier, unresolved, cumulative_unresolved}) {
            std::cout << '\t' << value;
        }
    }
};

class Peel {
public:
    explicit Peel(const Layout& layout)
        : layout(layout), components(layout.graph.n), parity(layout.graph.n), removed(layout.graph.n),
          removed_parity(layout.graph.n), coord(layout.graph.n) {
        for (int v = 0; v < layout.graph.n; ++v) {
            coord[v] = {v / layout.side / layout.side, v / layout.side % layout.side, v % layout.side};
        }
    }

    void observe(int sweep, const Current& red, const Current& blue, int i, int j) {
        const std::array<const Current*, 2> current{&red, &blue};
        SiteDomain root;
        root.upper.fill(layout.side);
        root.vertices.resize(layout.graph.n);
        std::iota(root.vertices.begin(), root.vertices.end(), 0);
        root.support = {red.support, blue.support};
        root.terminal = {{{i, layout.mirror[j]}, {j, layout.mirror[i]}}};
        verify_parity(root, current);
        components.reset();
        for (const auto& support : root.support) {
            for (int edge : support) {
                const auto [a, b] = layout.graph.edges[edge];
                components.join(a, b);
            }
        }
        root.hit = components.root(i) == components.root(j);
        const bool full = root.hit;
        std::vector<SiteDomain> frontier;
        frontier.push_back(std::move(root));
        bool cumulative = false;
        int held_out = 0;
        std::array<Layer, layers> statistics;
        for (int depth = 0; depth < layers; ++depth) {
            auto& now = statistics[depth];
            now.entered = static_cast<int>(frontier.size());
            std::vector<SiteDomain> next;
            for (const auto& parent : frontier) {
                const auto cut = depth == 0 ? std::optional(Cut{0, layout.side / 2}) : choose_cut(parent.terminal);
                if (!cut) {
                    ++now.no_plane;
                    continue;
                }
                split(parent, *cut, current, now, next);
            }
            now.any = now.hit > 0;
            now.hole_any = now.hole_hit > 0;
            now.proper_any = now.proper_hit > 0;
            now.proper_hole_any = now.proper_hole_hit > 0;
            if (depth > 0 && now.any && !statistics[depth - 1].any) {
                throw std::logic_error("a subtree certificate must propagate to the prior frontier");
            }
            cumulative |= now.any;
            now.cumulative = cumulative;
            now.frontier = static_cast<int>(next.size());
            now.unresolved = now.no_plane + now.multiport + now.same_color_unresolved;
            held_out += now.unresolved;
            now.cumulative_unresolved = held_out;
            if ((now.any && !full) || now.entered != now.split + now.no_plane
                || 2 * now.split != now.live + now.multiport
                || now.live != now.frontier + now.same_color_unresolved + now.shared_labels
                || now.hit > now.live || now.hole_hit > now.hit) {
                throw std::logic_error("peel frontier accounting or ancestry certificate failed");
            }
            frontier = std::move(next);
        }
        std::cout << sweep << '\t' << full;
        for (const auto& layer : statistics) layer.write();
        std::cout << '\n';
    }

private:
    const Layout& layout;
    Components components;
    std::vector<unsigned char> parity, removed, removed_parity;
    std::vector<std::array<int, 3>> coord;

    std::optional<Cut> choose_cut(const Terminals& terminal) const {
        int best = 0;
        std::optional<Cut> cut;
        for (int axis = 0; axis < 3; ++axis) {
            const auto [r_min, r_max] = std::minmax(coord[terminal[0][0]][axis], coord[terminal[0][1]][axis]);
            const auto [b_min, b_max] = std::minmax(coord[terminal[1][0]][axis], coord[terminal[1][1]][axis]);
            const int start = std::max(r_min, b_min) + 1, end = std::min(r_max, b_max);
            const int count = end - start + 1;
            if (count > best) {
                best = count;
                cut = Cut{axis, (start + end) / 2};
            }
        }
        return cut;
    }

    bool shore(Cut cut, int id) const { return coord[id][cut.axis] >= cut.boundary; }

    void verify_parity(const SiteDomain& domain, const std::array<const Current*, 2>& current) {
        for (int v : domain.vertices) parity[v] = 0;
        for (int color = 0; color < 2; ++color) {
            const int mask = 1 << color;
            for (int terminal : domain.terminal[color]) parity[terminal] ^= mask;
            for (int edge : domain.support[color]) {
                if (!current[color]->is_odd(edge)) continue;
                const auto [a, b] = layout.graph.edges[edge];
                parity[a] ^= mask;
                parity[b] ^= mask;
            }
        }
        for (int v : domain.vertices) {
            if (parity[v]) throw std::logic_error("retained source parity disagrees with marked symmetric difference");
        }
    }

    void split(const SiteDomain& parent, Cut cut, const std::array<const Current*, 2>& current,
               Layer& counts, std::vector<SiteDomain>& next) {
        ++counts.split;
        const bool inherited_holes = parent.holes() > 0;
        counts.split_holey += inherited_holes;
        std::array<SiteDomain, 2> daughter;
        std::array<std::array<std::vector<int>, 2>, 2> ports;
        components.reset();
        for (int side = 0; side < 2; ++side) {
            auto& child = daughter[side];
            child.lower = parent.lower;
            child.upper = parent.upper;
            (side ? child.lower : child.upper)[cut.axis] = cut.boundary;
            for (int color = 0; color < 2; ++color) {
                const auto [a, b] = parent.terminal[color];
                if (shore(cut, a) == shore(cut, b)) throw std::logic_error("cut does not separate both source pairs");
                child.terminal[color][0] = shore(cut, a) == side ? a : b;
            }
        }
        for (int color = 0; color < 2; ++color) {
            for (int edge : parent.support[color]) {
                const auto [a, b] = layout.graph.edges[edge];
                const bool a_side = shore(cut, a), b_side = shore(cut, b);
                if (a_side == b_side) {
                    daughter[a_side].support[color].push_back(edge);
                    components.join(a, b);
                } else if (current[color]->is_odd(edge)) {
                    ports[a_side][color].push_back(a);
                    ports[b_side][color].push_back(b);
                }
            }
        }
        for (int v : parent.vertices) {
            removed[v] = 0;
            removed_parity[v] = 0;
        }
        std::array<bool, 2> live{}, raw_hit{};
        for (int side = 0; side < 2; ++side) {
            auto& child = daughter[side];
            const int r = components.root(child.terminal[0][0]);
            const int b = components.root(child.terminal[1][0]);
            child.hit = raw_hit[side] = r == b;
            if (child.hit && !parent.hit) throw std::logic_error("daughter connectivity is missing in its parent");
            std::array<int, 2> count{};
            for (int color = 0; color < 2; ++color) {
                for (int v : ports[side][color]) {
                    const int key = components.root(v);
                    if (key == r || key == b) {
                        ++count[color];
                        child.terminal[color][1] = v;
                    } else {
                        counts.deleted_components += !removed[key];
                        removed[key] = 1;
                        removed_parity[key] ^= 1 << color;
                    }
                }
            }
            if (!(count[0] % 2 && count[1] % 2)) throw std::logic_error("odd terminal component boundary expected");
            live[side] = count[0] == 1 && count[1] == 1;
        }
        std::array<int, 2> newly_deleted{};
        for (int v : parent.vertices) {
            if (removed_parity[v]) throw std::logic_error("deleted component carries a colored parity source");
            const bool side = shore(cut, v);
            if (removed[components.root(v)]) ++newly_deleted[side];
            else daughter[side].vertices.push_back(v);
        }
        counts.deleted_vertices += newly_deleted[0] + newly_deleted[1];
        const int live_count = live[0] + live[1];
        counts.live += live_count;
        counts.live0 += live_count == 0;
        counts.live1 += live_count == 1;
        counts.live2 += live_count == 2;
        counts.multiport += 2 - live_count;
        counts.raw_hits += raw_hit[0] + raw_hit[1];
        counts.raw_both += raw_hit[0] && raw_hit[1];
        int hits = 0, proper_hits = 0, hole_hits = 0, proper_hole_hits = 0;
        for (int side = 0; side < 2; ++side) {
            if (!live[side]) {
                counts.multiport_hits += raw_hit[side];
                continue;
            }
            auto& child = daughter[side];
            for (auto& support : child.support) {
                const auto delete_edge = [&](int edge) {
                    const auto [a, b] = layout.graph.edges[edge];
                    const bool delete_a = removed[components.root(a)], delete_b = removed[components.root(b)];
                    if (delete_a != delete_b) throw std::logic_error("occupied edge crosses a deleted component");
                    return delete_a;
                };
                support.erase(std::remove_if(support.begin(), support.end(), delete_edge), support.end());
            }
            const int child_holes = child.holes();
            const bool inherited_here = child_holes > newly_deleted[side];
            counts.holes_in_live += child_holes;
            counts.live_holey += child_holes > 0;
            counts.inherited_hole_live += inherited_here;
            verify_parity(child, current);
            const auto [r, z] = child.terminal[0];
            const auto [b, w] = child.terminal[1];
            const bool same_color = r == z || b == w;
            const bool terminal_port = r == w || z == b;
            const bool shared = r == b || terminal_port || z == w;
            counts.same_color += same_color;
            const bool hit = child.hit && (shared || !same_color);
            const bool proper = hit && !shared;
            hits += hit;
            proper_hits += proper;
            hole_hits += inherited_here && hit;
            proper_hole_hits += inherited_here && proper;
            if (shared) {
                if (!child.hit) throw std::logic_error("paired labels failed to connect via actual support");
                ++counts.shared_labels;
                counts.shared_terminal_port += terminal_port;
                counts.shared_port_port += z == w;
            } else if (same_color) {
                ++counts.same_color_unresolved;
                counts.same_color_raw_hit += child.hit;
            } else {
                next.push_back(std::move(child));
            }
        }
        counts.hit += hits;
        counts.both += hits == 2;
        counts.parent_any += hits > 0;
        counts.hole_parent_any += hole_hits > 0;
        counts.hole_hit += hole_hits;
        counts.proper_hit += proper_hits;
        counts.proper_both += proper_hits == 2;
        counts.proper_hole_hit += proper_hole_hits;
        counts.proper_hole_parent_any += proper_hole_hits > 0;
        counts.proper_hole_both += proper_hole_hits == 2;
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 8) throw std::invalid_argument("expected L strength seed path|dense burn draws thin");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[5]), draws = std::stoi(argv[6]), thin = std::stoi(argv[7]);
        const double strength = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const std::string_view start = argv[4];
        if (side < 8 || side > 64 || side % 4 || !(strength > 0 && strength <= beta)
            || (start != "path" && start != "dense") || burn < 0 || draws < 1 || thin < 1
            || draws > (std::numeric_limits<int>::max() - burn) / thin) {
            throw std::invalid_argument("invalid peel parameters");
        }
        const Graph graph(side, false);
        const Layout layout(graph, side, strength);
        SourceChain chain(layout, true, start == "dense", false, seed);
        Peel peel(layout);
        for (int n = 0; n < burn; ++n) chain.sweep();
        std::cout << "sweep\tfull";
        for (int depth = 1; depth <= layers; ++depth) Layer::header(depth);
        std::cout << '\n';
        for (int n = 0; n < draws; ++n) {
            for (int t = 0; t < thin; ++t) chain.sweep();
            chain.observe([&](const Current& red, const Current& blue, int i, int j) {
                peel.observe(burn + (n + 1) * thin, red, blue, i, j);
            });
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Built by current-color-bridge-probe.py against a temporary observed sampler.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main current_geometry_original_cli
#include "current-geometry-color-observed.cpp"
#undef main
#pragma GCC diagnostic pop

namespace {

struct RouteOptions {
    int red_end = -1;
    int blue_end = -1;
    int red_neighbors = 0;
    int blue_neighbors = 0;
};

bool can_choose_two_disjoint(const std::vector<RouteOptions>& options) {
    for (size_t i = 0; i < options.size(); ++i) {
        const auto& a = options[i];
        for (size_t j = 0; j < i; ++j) {
            const auto& b = options[j];
            const bool distinct_red = a.red_neighbors > 1 || b.red_neighbors > 1 || a.red_end != b.red_end;
            const bool distinct_blue = a.blue_neighbors > 1 || b.blue_neighbors > 1 || a.blue_end != b.blue_end;
            if (distinct_red && distinct_blue) return true;
        }
    }
    return false;
}

struct Probe {
    const Graph& graph;
    Rng color_rng;
    const double only_color;
    Components red;
    Components blue;
    std::vector<unsigned char> membership;
    std::vector<RouteOptions> options;
    int positive = 0;
    int connected = 0;
    double total_weight = 0;
    double connected_weight = 0;
    double direct_weight = 0;
    double common_weight = 0;
    double disjoint_common_weight = 0;
    double unconnected_common_weight = 0;
    double disjoint_centers = 0;
    double unconnected_centers = 0;
    double disjoint_two_centers = 0;
    double unconnected_two_centers = 0;
    double disjoint_two_vertex_routes = 0;
    double unconnected_two_vertex_routes = 0;

    Probe(const Graph& graph, double beta, std::uint64_t seed)
        : graph(graph), color_rng(seed), only_color(mark_probability(beta)),
          red(graph.n), blue(graph.n), membership(graph.n) {}

    static double mark_probability(double beta) {
        const double no_even = 1 / std::cosh(beta);
        return no_even / (1 + no_even);
    }

    void begin(const std::vector<int>& red_odd, const std::vector<int>& blue_odd) {
        red.reset();
        blue.reset();
        for (const int edge : red_odd) red.join(graph.edges[edge].first, graph.edges[edge].second);
        for (const int edge : blue_odd) blue.join(graph.edges[edge].first, graph.edges[edge].second);
    }

    void mark(std::size_t edge) {
        const auto [x, y] = graph.edges[edge];
        const double u = uniform(color_rng);
        // Given a mark in the union of two independent q-Bernoulli sprays,
        // either exclusive color has probability (1-q)/(2-q).
        if (u < only_color || u >= 2 * only_color) red.join(x, y);
        if (u >= only_color) blue.join(x, y);
    }

    void finish(int red_source, int blue_source, double weight, bool full_meet) {
        ++positive;
        total_weight += weight;
        connected += full_meet;
        if (full_meet) connected_weight += weight;

        const int red_root = red.root(red_source);
        const int blue_root = blue.root(blue_source);
        bool direct = false;
        for (int v = 0; v < graph.n; ++v) {
            const bool in_red = red.root(v) == red_root;
            const bool in_blue = blue.root(v) == blue_root;
            membership[v] = in_red + 2 * in_blue;
            direct |= in_red && in_blue;
        }
        if (direct) {
            if (!full_meet) throw std::runtime_error("colored intersection missed by the full union");
            direct_weight += weight;
        }

        options.clear();
        for (int v = 0; v < graph.n; ++v) {
            if (membership[v] != 0) continue;
            RouteOptions route;
            for (int k = 0; k < graph.degree[v]; ++k) {
                const int neighbor = graph.neighbor[v][k];
                if (membership[neighbor] & 1) {
                    route.red_end = neighbor;
                    ++route.red_neighbors;
                }
                if (membership[neighbor] & 2) {
                    route.blue_end = neighbor;
                    ++route.blue_neighbors;
                }
            }
            if (route.red_neighbors && route.blue_neighbors) options.push_back(route);
        }
        if (options.empty()) return;
        common_weight += weight;
        if (direct) return;

        // With disjoint endpoints sets, routes through distinct exterior
        // centers are edge-disjoint, even when some endpoints can coincide.
        disjoint_common_weight += weight;
        disjoint_centers += weight * options.size();
        if (!full_meet) {
            unconnected_common_weight += weight;
            unconnected_centers += weight * options.size();
        }
        if (options.size() < 2) return;
        disjoint_two_centers += weight;
        if (!full_meet) unconnected_two_centers += weight;
        if (can_choose_two_disjoint(options)) {
            disjoint_two_vertex_routes += weight;
            if (!full_meet) unconnected_two_vertex_routes += weight;
        }
    }

    void report() const {
        std::cout << "positive " << positive << '\n'
                  << "connected " << connected << '\n'
                  << "total_weight " << total_weight << '\n'
                  << "connected_weight " << connected_weight << '\n'
                  << "direct_weight " << direct_weight << '\n'
                  << "common_weight " << common_weight << '\n'
                  << "disjoint_common_weight " << disjoint_common_weight << '\n'
                  << "unconnected_common_weight " << unconnected_common_weight << '\n'
                  << "disjoint_centers " << disjoint_centers << '\n'
                  << "unconnected_centers " << unconnected_centers << '\n'
                  << "disjoint_two_centers " << disjoint_two_centers << '\n'
                  << "unconnected_two_centers " << unconnected_two_centers << '\n'
                  << "disjoint_two_vertex_routes " << disjoint_two_vertex_routes << '\n'
                  << "unconnected_two_vertex_routes " << unconnected_two_vertex_routes << '\n';
    }
};

void begin_report(void* context, const std::vector<int>& first, const std::vector<int>& second) {
    static_cast<Probe*>(context)->begin(first, second);
}

void mark_edge(void* context, std::size_t edge) {
    static_cast<Probe*>(context)->mark(edge);
}

void finish_report(void* context, int first, int second, double weight, bool meet) {
    static_cast<Probe*>(context)->finish(first, second, weight, meet);
}

void probe_self_test() {
    self_test();
    const Graph graph(8, false);
    const auto site = [](int x, int y, int z) { return (x * 8 + y) * 8 + z; };
    Probe probe(graph, 0.22, 8765);
    const double q = 1 - 1 / std::cosh(0.22);
    const double union_probability = std::pow(std::tanh(0.22), 2);
    if (std::abs(union_probability * (1 - probe.only_color) - q) > 1e-14
        || std::abs(union_probability * (1 - 2 * probe.only_color) - q * q) > 1e-14) {
        throw std::runtime_error("colored mark probability failed");
    }
    probe.begin({}, {});
    const int a = site(1, 1, 1);
    const int b = site(3, 1, 1);
    probe.red.join(a, site(1, 2, 1));
    probe.blue.join(b, site(3, 2, 1));
    probe.finish(a, b, 1, false);
    if (probe.direct_weight != 0 || probe.unconnected_common_weight != 1 || probe.unconnected_centers != 2
        || probe.unconnected_two_vertex_routes != 1 || can_choose_two_disjoint({{a, b, 1, 1}, {a, b + 1, 1, 1}})) {
        throw std::runtime_error("two-route geometry fixture failed");
    }
    probe.red.join(a, b);
    probe.finish(a, b, 1, true);
    if (probe.direct_weight != 1 || probe.connected_weight != 1) {
        throw std::runtime_error("colored intersection fixture failed");
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            probe_self_test();
            return 0;
        }
        if (argc != 10) throw std::runtime_error("expected side boundary beta seeds[3] burn kept color_seed");
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const double beta = std::stod(argv[3]);
        const int warm = std::stoi(argv[7]);
        const int kept = std::stoi(argv[8]);
        constexpr int bins = 16;
        if (side < 8 || side > 32 || boundary != "free" || warm < 0 || kept < bins || kept % bins) {
            throw std::runtime_error("invalid sampling settings");
        }
        const Graph graph(side, false);
        Experiment experiment(graph, beta, std::stoull(argv[4]), std::stoull(argv[5]), std::stoull(argv[6]));
        Probe probe(graph, beta, std::stoull(argv[9]));
        const ColorObservation observe{&probe, begin_report, mark_edge, finish_report};
        for (int i = 0; i < warm; ++i) experiment.burn();
        std::cout << std::setprecision(17);
        for (int b = 0; b < bins; ++b) {
            Sample sum{};
            for (int i = 0; i < kept / bins; ++i) {
                const auto draw = experiment.read(nullptr, b * (kept / bins) + i, 0, &observe);
                for (int j = 0; j < columns; ++j) sum[j] += draw[j];
            }
            std::cout << "original";
            for (double value : sum) std::cout << ' ' << value / (kept / bins);
            std::cout << '\n';
        }
        probe.report();
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

#define main current_geometry_main
#include "current-geometry-sampler.cpp"
#undef main

namespace {

constexpr std::array thresholds{
    1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768
};
using Tail = std::array<int, thresholds.size()>;

class VacuumExperiment {
public:
    VacuumExperiment(const Graph& graph, int side, bool periodic, double beta,
                     const std::array<std::uint64_t, 5>& seeds)
        : g(graph), side(side), periodic(periodic), a(g, beta, seeds[0]), b(g, beta, seeds[1]),
          cycle_a(seeds[2]), cycle_b(seeds[3]), sprinkle(seeds[4]),
          log_vacancy(-2 * std::log(std::cosh(beta))),
          pa(g.n, g.edges), pb(g.n, g.edges), united(g.n), fk_a(g.n), fk_b(g.n),
          label(g.n), mass(g.n), histogram(g.n + 1), distance(g.n), touched(g.n) {
        origin = vertex(side / 2, side / 2, side / 2);
        for (int dx = -1; dx <= 0; ++dx) {
            for (int dy = -1; dy <= 0; ++dy) {
                for (int dz = -1; dz <= 0; ++dz) {
                    center.push_back(vertex(side / 2 + dx, side / 2 + dy, side / 2 + dz));
                }
            }
        }
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int r = std::max({offset(x), offset(y), offset(z)});
                    distance[vertex(x, y, z)] = r;
                    if (r <= 2) window.push_back(vertex(x, y, z));
                }
            }
        }
    }

    void sweep() {
        a.sweep();
        b.sweep();
    }

    void read(std::ostream& out, bool audit, bool measure_parity) {
        sweep();
        // Equal endpoints cancel, leaving the source set empty.
        pa.sample(a.tree, a.non_tree, origin, origin, cycle_a);
        pb.sample(b.tree, b.non_tree, origin, origin, cycle_b);
        united.reset();
        for (const int edge : pa.odd) join(united, edge);
        const Tail odd_a = measure_parity ? partial_tail(pa.odd, {}) : Tail{};
        for (const int edge : pb.odd) join(united, edge);
        const Tail odd_union = measure_parity ? partial_tail(pa.odd, pb.odd) : Tail{};
        if (log_vacancy < 0) {
            const auto gap = [&]() {
                const double value = std::log1p(-uniform(sprinkle)) / log_vacancy;
                return static_cast<std::size_t>(std::min(value, static_cast<double>(g.edges.size())));
            };
            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) join(united, e);
        }

        std::fill(mass.begin(), mass.end(), 0);
        int largest = 1;
        for (int i = 0; i < g.n; ++i) {
            label[i] = united.root(i);
            largest = std::max(largest, ++mass[label[i]]);
        }
        const int origin_mass = mass[label[origin]];
        int origin_radius = 0;
        for (int i = 0; i < g.n; ++i) {
            if (label[i] == label[origin]) origin_radius = std::max(origin_radius, distance[i]);
        }

        Tail tail{};
        Tail from_largest{};
        if (periodic) {
            std::fill_n(histogram.begin(), largest + 1, 0);
            for (int count : mass) {
                if (count > 0) histogram[count] += count;
            }
            int total = 0;
            int k = largest;
            for (int j = static_cast<int>(thresholds.size()) - 1; j >= 0; --j) {
                for (; k >= thresholds[j]; --k) total += histogram[k];
                tail[j] = total;
                if (thresholds[j] <= largest) from_largest[j] = histogram[largest];
            }
        } else {
            for (const int i : center) {
                const int count = mass[label[i]];
                for (std::size_t j = 0; j < thresholds.size() && thresholds[j] <= count; ++j) {
                    ++tail[j];
                    from_largest[j] += count == largest;
                }
            }
        }
        // Switching audit. Conditional FK connection indicators for the two
        // independent copies have mean G(x,y)^2 when multiplied.
        int current_window = -1;
        int fk_window = -1;
        int fk_mass = -1;
        if (audit) {
            fk_a.reset();
            fk_b.reset();
            for (const int e : a.tree) join(fk_a, e);
            for (const int e : b.tree) join(fk_b, e);
            const int ra = fk_a.root(origin);
            const int rb = fk_b.root(origin);
            current_window = 0;
            fk_window = 0;
            for (const int i : window) {
                current_window += label[i] == label[origin];
                fk_window += fk_a.root(i) == ra && fk_b.root(i) == rb;
            }
            fk_mass = 0;
            for (int i = 0; i < g.n; ++i) fk_mass += fk_a.root(i) == ra && fk_b.root(i) == rb;
        }
        out << origin_mass << ',' << origin_radius << ',' << largest << ','
            << current_window << ',' << fk_window << ',' << fk_mass;
        for (const int count : tail) out << ',' << count;
        for (const int count : from_largest) out << ',' << count;
        if (measure_parity) {
            for (const int count : odd_a) out << ',' << count;
            for (const int count : odd_union) out << ',' << count;
        }
        out << '\n';
    }

private:
    Tail partial_tail(const std::vector<int>& first, const std::vector<int>& second) {
        std::fill(mass.begin(), mass.end(), 0);
        std::fill(touched.begin(), touched.end(), false);
        const auto mark = [&](int i) {
            if (!touched[i]) {
                touched[i] = true;
                ++mass[united.root(i)];
            }
        };
        for (const auto* edges : {&first, &second}) {
            for (int e : *edges) {
                const auto [u, v] = g.edges[e];
                mark(u);
                mark(v);
            }
        }
        Tail tail{};
        for (int anchor : center) {
            const int count = std::max(1, mass[united.root(anchor)]);
            for (std::size_t j = 0; j < thresholds.size() && thresholds[j] <= count; ++j) {
                ++tail[j];
            }
        }
        return tail;
    }

    int vertex(int x, int y, int z) const { return (x * side + y) * side + z; }

    int offset(int x) const {
        const int d = std::abs(x - side / 2);
        return periodic ? std::min(d, side - d) : d;
    }

    void join(Components& component, int e) {
        const auto [u, v] = g.edges[e];
        component.join(u, v);
    }

    const Graph& g;
    int side;
    bool periodic;
    int origin;
    FKChain a;
    FKChain b;
    Rng cycle_a;
    Rng cycle_b;
    Rng sprinkle;
    double log_vacancy;
    Parity pa;
    Parity pb;
    Components united;
    Components fk_a;
    Components fk_b;
    std::vector<int> label;
    std::vector<int> mass;
    std::vector<int> histogram;
    std::vector<int> distance;
    std::vector<unsigned char> touched;
    std::vector<int> center;
    std::vector<int> window;
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 13 && argc != 14) {
            throw std::invalid_argument(
                "expected side boundary beta fk1 fk2 cycle1 cycle2 sprinkle burn kept lag audit_every [parity]");
        }
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const bool periodic = boundary == "periodic";
        const double beta = std::stod(argv[3]);
        const int burn = std::stoi(argv[9]);
        const int kept = std::stoi(argv[10]);
        const int lag = std::stoi(argv[11]);
        const int audit_every = std::stoi(argv[12]);
        const bool measure_parity = argc == 14 && std::string_view(argv[13]) == "parity";
        if (side < 2 || side > 256 || side % 2 || (periodic && side < 4)
            || (boundary != "free" && !periodic) || !std::isfinite(beta) || beta < 0 || beta > 5
            || (argc == 14 && (!measure_parity || periodic))
            || burn < 0 || kept < 1 || lag < 1 || audit_every < 1) {
            throw std::invalid_argument("invalid sampling parameters");
        }
        std::array<std::uint64_t, 5> seeds;
        for (int i = 0; i < static_cast<int>(seeds.size()); ++i) seeds[i] = std::stoull(argv[4 + i]);
        const Graph graph(side, periodic);
        VacuumExperiment experiment(graph, side, periodic, beta, seeds);
        for (int i = 0; i < burn; ++i) experiment.sweep();
        for (int i = 0; i < kept; ++i) {
            for (int j = 1; j < lag; ++j) experiment.sweep();
            experiment.read(std::cout, i % audit_every == 0, measure_parity);
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

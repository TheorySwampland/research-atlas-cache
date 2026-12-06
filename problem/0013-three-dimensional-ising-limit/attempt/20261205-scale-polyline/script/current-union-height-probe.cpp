// Built by current-union-height-probe.py against a temporary observed sampler.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main current_geometry_original_cli
#include "current-geometry-observed.cpp"
#undef main
#pragma GCC diagnostic pop
#include <bit>

namespace {

using HeightMask = std::uint64_t;

HeightMask residues(HeightMask sites, int m) {
    HeightMask result = 0;
    while (sites != 0) {
        result |= HeightMask{1} << (std::countr_zero(sites) % m);
        sites &= sites - 1;
    }
    return result;
}

int column_gap(HeightMask a, HeightMask b, int side) {
    int gap = side;
    int last_a = -side;
    int last_b = -side;
    HeightMask occupied = a | b;
    while (occupied != 0) {
        const int x = std::countr_zero(occupied);
        const HeightMask bit = HeightMask{1} << x;
        if (a & bit) {
            gap = std::min(gap, x - last_b);
            last_a = x;
        } else {
            gap = std::min(gap, x - last_a);
            last_b = x;
        }
        occupied &= occupied - 1;
    }
    return gap;
}

struct Modulus {
    int m;
    double direct_hit = 0;
    double folded_connected = 0;
    double shared_residue_columns = 0;
};

struct Probe {
    int side;
    int area;
    int positive = 0;
    int connected = 0;
    double total_weight = 0;
    double connected_weight = 0;
    double shared_weight = 0;
    double shared_columns = 0;
    double column_gap_sum = 0;
    double minimum_gap = 0;
    double adjacent_columns = 0;
    double adjacent_weight = 0;
    std::vector<double> gap_distribution;
    std::vector<Modulus> moduli;
    std::vector<int> root;
    std::vector<HeightMask> first;
    std::vector<HeightMask> second;
    Components folded;

    Probe(int side, const std::vector<int>& m)
        : side(side), area(side * side), gap_distribution(side),
          root(side * area), first(area), second(area), folded(side * area) {
        for (int modulus : m) moduli.push_back({modulus});
    }

    void measure(Components& united, int a, int b, double weight) {
        ++positive;
        total_weight += weight;
        const int source_a = united.root(a);
        const int source_b = united.root(b);
        if (source_a == source_b) {
            ++connected;
            connected_weight += weight;
            return;
        }

        std::fill(first.begin(), first.end(), 0);
        std::fill(second.begin(), second.end(), 0);
        for (int x = 0; x < side; ++x) {
            for (int yz = 0; yz < area; ++yz) {
                const int r = united.root(x * area + yz);
                root[x * area + yz] = r;
                if (r == source_a) first[yz] |= HeightMask{1} << x;
                if (r == source_b) second[yz] |= HeightMask{1} << x;
            }
        }

        int common = 0;
        int adjacent = 0;
        int nearest = side;
        int distance_total = 0;
        std::vector<int> qualifying(moduli.size());
        for (int yz = 0; yz < area; ++yz) {
            if (!first[yz] || !second[yz]) continue;
            ++common;
            // The closest two sites in a shared column lie on opposite axial boundaries.
            const int gap = column_gap(first[yz], second[yz], side);
            if (gap <= 0 || gap >= side) throw std::runtime_error("invalid gap between disjoint components");
            nearest = std::min(nearest, gap);
            distance_total += gap;
            adjacent += gap == 1;
            for (size_t j = 0; j < moduli.size(); ++j) {
                const int m = moduli[j].m;
                qualifying[j] += bool(residues(first[yz], m) & residues(second[yz], m));
            }
        }
        if (common > 0) {
            shared_weight += weight;
            shared_columns += weight * common;
            column_gap_sum += weight * distance_total;
            minimum_gap += weight * nearest;
            gap_distribution[nearest] += weight;
        }
        if (adjacent > 0) {
            adjacent_columns += weight * adjacent;
            adjacent_weight += weight;
        }

        for (size_t j = 0; j < moduli.size(); ++j) {
            auto& mod = moduli[j];
            if (qualifying[j] > 0) mod.direct_hit += weight;
            mod.shared_residue_columns += weight * qualifying[j];

            // Identify all preimage vertices of the same (x mod m, y, z).
            // This can connect the sources through additional original components.
            folded.reset();
            for (int x = mod.m; x < side; ++x) {
                const int representative = (x % mod.m) * area;
                for (int yz = 0; yz < area; ++yz) {
                    folded.join(root[representative + yz], root[x * area + yz]);
                }
            }
            const bool joined = folded.root(source_a) == folded.root(source_b);
            if (qualifying[j] > 0 && !joined) throw std::runtime_error("direct hit lost in full quotient");
            if (joined) mod.folded_connected += weight;
        }
    }

    void report() const {
        std::cout << "positive " << positive << '\n'
                  << "connected " << connected << '\n'
                  << "total_weight " << total_weight << '\n'
                  << "connected_weight " << connected_weight << '\n'
                  << "shared_weight " << shared_weight << '\n'
                  << "shared_columns " << shared_columns << '\n'
                  << "column_gap_sum " << column_gap_sum << '\n'
                  << "minimum_gap " << minimum_gap << '\n'
                  << "adjacent_columns " << adjacent_columns << '\n'
                  << "adjacent_weight " << adjacent_weight << '\n';
        for (int d = 1; d < side; ++d) {
            std::cout << "minimum_gap_" << d << ' ' << gap_distribution[d] << '\n';
        }
        for (const Modulus& mod : moduli) {
            std::cout << "mod_" << mod.m << "_direct " << mod.direct_hit << '\n'
                      << "mod_" << mod.m << "_folded " << mod.folded_connected << '\n'
                      << "mod_" << mod.m << "_columns " << mod.shared_residue_columns << '\n';
        }
    }
};

void read_union(void* context, Components& united, int first, int second, double weight) {
    static_cast<Probe*>(context)->measure(united, first, second, weight);
}

void probe_self_test() {
    self_test();
    constexpr int area = 36;
    Components comp(6 * area);
    comp.reset();
    Probe direct(6, {2, 3});
    direct.measure(comp, 0, 2 * area, 1);
    if (direct.shared_columns != 1 || direct.minimum_gap != 2 || direct.moduli[0].direct_hit != 1
        || direct.moduli[0].folded_connected != 1 || direct.moduli[1].folded_connected != 0) {
        throw std::runtime_error("direct column fixture failed");
    }
    comp.join(2 * area, 2 * area + 1);
    Probe indirect(6, {2, 3});
    indirect.measure(comp, 0, 1, 1);
    if (indirect.shared_columns != 0 || indirect.moduli[0].direct_hit != 0
        || indirect.moduli[0].folded_connected != 1 || indirect.moduli[1].folded_connected != 0) {
        throw std::runtime_error("intermediate component fixture failed");
    }
    comp.join(0, 1);
    indirect.measure(comp, 0, 1, 1);
    if (indirect.connected != 1 || indirect.connected_weight != 1) {
        throw std::runtime_error("original connection fixture failed");
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            probe_self_test();
            return 0;
        }
        if (argc < 9) throw std::runtime_error("expected side boundary beta seeds[3] burn kept modulus...");
        const int side = std::stoi(argv[1]);
        const std::string_view boundary = argv[2];
        const double beta = std::stod(argv[3]);
        const int warm = std::stoi(argv[7]);
        const int kept = std::stoi(argv[8]);
        constexpr int bins = 16;
        if (side < 8 || side > 32 || (boundary != "free" && boundary != "periodic")
            || warm < 0 || kept < bins || kept % bins) {
            throw std::runtime_error("invalid sampling settings");
        }
        std::vector<int> m;
        for (int i = 9; i < argc; ++i) {
            const int val = std::stoi(argv[i]);
            if (val <= 0 || val > side) throw std::runtime_error("invalid modulus");
            m.push_back(val);
        }
        if (m.empty()) throw std::runtime_error("supply at least one modulus");
        const Graph graph(side, boundary == "periodic");
        Experiment experiment(graph, beta, std::stoull(argv[4]), std::stoull(argv[5]), std::stoull(argv[6]));
        Probe probe(side, m);
        for (int i = 0; i < warm; ++i) experiment.burn();
        std::cout << std::setprecision(17);
        for (int b = 0; b < bins; ++b) {
            Sample sum{};
            for (int i = 0; i < kept / bins; ++i) {
                const auto draw = experiment.read(nullptr, b * (kept / bins) + i, 0, read_union, &probe);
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

// Read both conditional charge certificates on the same archived A root rest.
#include "rank-scale-tube-adaptive-tubes.inc"

namespace tube_spectrum {

using span_path::WeightedCharges;
constexpr int fields = 17;
using Data = std::array<double, fields>;

Data enclosure(const WeightedCharges& old, const WeightedCharges& tube, double rest) {
    double a = 0, t = 0, tube_gain = 0, old_gain = 0;
    int tube_wins = 0, old_wins = 0, both = 0;
    for (const auto& [charge, term] : old) {
        a += term;
        const auto match = tube.find(charge);
        const double other = match == tube.end() ? 0.0 : match->second;
        const double extra = charge.empty() ? 0 : std::max(term-other, 0.0);
        old_gain += extra;
        old_wins += extra > 0;
        both += !charge.empty() && other > 0;
    }
    for (const auto& [charge, term] : tube) {
        t += term;
        const auto match = old.find(charge);
        const double other = match == old.end() ? 0.0 : match->second;
        const double extra = charge.empty() ? 0 : std::max(term-other, 0.0);
        tube_gain += extra;
        tube_wins += extra > 0;
    }
    const double uplift = std::min(tube_gain, old_gain);
    const double union_floor = a+tube_gain;
    if (std::abs((a+tube_gain)-(t+old_gain)) > 1e-12) {
        throw std::logic_error("per-charge certificates lost their common zero-charge contribution");
    }
    return {a,t,std::max(a,t),union_floor,uplift,tube_gain,old_gain,rest,
            union_floor*union_floor,uplift*uplift,tube_gain*tube_gain,
            double(old_wins),double(tube_wins),double(both),
            double(old_wins > 0 && tube_wins > 0),double(tube_gain > 0),0};
}

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word native_seed, int paths)
        : g(g), rng(path_seed), old_rng(hash_var(path_seed ^ std::rotl(native_seed, 23))),
          tube_rng(hash_var(native_seed ^ std::rotl(path_seed, 41))), paths(paths),
          edges(4*g.edges.size()), r(g.volume) {}

    Data measure(const std::array<Chain,4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto s = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int k = 0; k < 4; ++k) r[i][k] = std::abs(s[k]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int k = 0; k < 4; ++k) if (r[a][k]*r[b][k]) edges[4*i+k] = {a,b,k,0,0,false};
        }
        const span_path::Reserve old(g, r, edges);
        const scale_tube::Reserve tubes(g, r, edges);
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        for (int p = 0; p < paths; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath c(g, edges, initial.fk), a(g, edges, initial.fk);
            for (int b = 4; b <= g.side; b *= 2) {
                for (int k = 0; k < 4; ++k) {
                    const auto a_wires = a.wires(k,b,corners);
                    if (b == g.side) {
                        std::mt19937_64 a_tape(rng());
                        a.update(k, sampler.draw_wired(k, a_wires.representative, a_tape));
                    } else {
                        const auto c_wires = c.wires(k,b,corners);
                        auto a_tape = rng;
                        c.update(k, sampler.draw_wired(k, c_wires.representative, rng));
                        a.update(k, sampler.draw_wired(k, a_wires.representative, a_tape));
                    }
                }
                const auto before = a.physical_edges();
                const span_path::Tape old_tape(old_rng, old.size());
                if (b < g.side) {
                    a.update(3, old.split(before, corners, old_tape).last);
                    if (b == 8) {
                        // Advance the archived tape; the A prefix has no tube draw.
                        const scale_tube::Tape skipped(tube_rng, tubes.tubes_at(b), tubes.size());
                    }
                    continue;
                }
                const scale_tube::Tape tube_tape(tube_rng, tubes.tubes_at(b), tubes.size());
                WeightedCharges old_terms, tube_terms;
                const auto old_floor = old.split(before, corners, old_tape, false, &old_terms);
                const auto tube_floor = tubes.resample(before, corners, b, tube_tape, false, &tube_terms).choice;
                const auto row = enclosure(old_terms, tube_terms, old_floor.rest);
                const double err = std::max({std::abs(old_floor.rest-tube_floor.rest),
                    std::abs(old_floor.analytic-row[0]), std::abs(tube_floor.floor0+tube_floor.score-row[1])});
                if (err > 1e-12) throw std::logic_error("per-charge responses failed to reproduce the old floors");
                for (int j = 0; j < fields-1; ++j) out[j] += row[j]/paths;
                out.back() = std::max(out.back(), err);
            }
        }
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng, old_rng, tube_rng;
    int paths;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;
};

void check() {
    const auto row = enclosure(
        {{{},0.1},{{1,2},0.3},{{3},0.2}},
        {{{},0.1},{{1,2},0.4},{{4},0.19}}, 0.1);
    const std::array expected{0.6,0.69,0.69,0.89,0.20,0.29,0.20};
    for (int i = 0; i < static_cast<int>(expected.size()); ++i) {
        if (std::abs(row[i]-expected[i]) > 1e-13) {
            throw std::logic_error("aligned per-charge enclosure failed its exact check");
        }
    }
}

} // namespace tube_spectrum

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            tube_spectrum::check();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six saved seeds, burn, length, batch, output");
        const Geometry g(16,true);
        std::array<Word,6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[1+i]);
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), paths = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || paths < 1) throw std::invalid_argument("invalid replay length");
        tube_spectrum::Replay replay(g,seeds[4],seeds[5],paths);
        std::ofstream out(argv[10],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = replay.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
            out.flush();
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

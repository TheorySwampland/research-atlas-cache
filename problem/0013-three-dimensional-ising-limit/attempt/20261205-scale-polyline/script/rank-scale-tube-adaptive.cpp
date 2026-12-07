// Choose a conditional physical reserve law only after comparing both floors.
#include "rank-scale-tube-adaptive-tubes.inc"

namespace tube_adaptive {

constexpr int cols = 18, tail = 3*cols, fields = tail+15;
using Data = std::array<double, fields>;
using scale_tube::Quotient;
using scale_tube::Spectrum;

struct Candidates {
    double old, tube, rest;

    bool select_tube() const { return tube > old; }
    double maximum() const { return std::max(old, tube); }
};

struct Sample {
    std::vector<int> last;
    double floor = 0;
    int added = 0, dropped = 0;
};

Candidates compare(const span_path::Reserve& old, const scale_tube::Reserve& tube,
                   const std::vector<int>& arrived, const std::vector<int>& corners, int b,
                   const span_path::Tape& old_tape, const scale_tube::Tape& tube_tape) {
    const auto a = old.split(arrived, corners, old_tape, false);
    const auto t = tube.resample(arrived, corners, b, tube_tape, false);
    if (std::abs(a.rest-t.choice.rest) > 1e-12) throw std::logic_error("candidate floors used different rest graphs");
    return {a.analytic, t.choice.floor0+t.choice.score, a.rest};
}

Sample draw_old(const span_path::Reserve& old, const std::vector<int>& arrived, const std::vector<int>& corners,
                const span_path::Tape& tape, double expected) {
    auto x = old.split(arrived, corners, tape);
    if (std::abs(x.analytic-expected) > 1e-12) throw std::logic_error("old floor changed between selection and draw");
    return {std::move(x.last), x.analytic, x.added, x.dropped};
}

Sample draw_tube(const scale_tube::Reserve& tube, const std::vector<int>& arrived, const std::vector<int>& corners,
                 int b, const scale_tube::Tape& tape, double expected) {
    auto x = tube.resample(arrived, corners, b, tape);
    const double floor = x.choice.floor0+x.choice.score;
    if (std::abs(floor-expected) > 1e-12) throw std::logic_error("tube floor changed between selection and draw");
    return {std::move(x.last), floor, x.additions, x.drops};
}

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word native_seed, int n)
        : g(g), rng(path_seed), old_rng(hash_var(path_seed ^ std::rotl(native_seed, 23))),
          tube_rng(hash_var(native_seed ^ std::rotl(path_seed, 41))), n(n),
          edges(4*g.edges.size()), r(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto s = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int j = 0; j < 4; ++j) r[i][j] = std::abs(s[j]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int j = 0; j < 4; ++j) if (r[a][j]*r[b][j]) edges[4*i+j] = {a,b,j,0,0,false};
        }
        const span_path::Reserve old(g, r, edges);
        const scale_tube::Reserve tube(g, r, edges);
        corner_source::ColorSampler sampler(g, r);
        const auto value = [&](const std::vector<int>& open) {
            Quotient q(g, edges, open, corners);
            Spectrum spectrum(g, r, q);
            return spectrum.mass(0);
        };
        Data out{};
        for (int path = 0; path < n; ++path) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath c(g, edges, initial.fk), a(g, edges, initial.fk);
            std::optional<color_wire::PhysicalPath> d;
            for (int b = 4, i = 0; b <= g.side; b *= 2, i += cols) {
                for (int k = 0; k < 4; ++k) {
                    const auto c_wires = c.wires(k, b, corners);
                    const auto a_wires = a.wires(k, b, corners);
                    if (b == g.side) {
                        const Word seed = rng();
                        std::mt19937_64 c_tape(seed), a_tape(seed), d_tape(seed);
                        c.update(k, sampler.draw_wired(k, c_wires.representative, c_tape));
                        a.update(k, sampler.draw_wired(k, a_wires.representative, a_tape));
                        const auto d_wires = d->wires(k, b, corners);
                        d->update(k, sampler.draw_wired(k, d_wires.representative, d_tape));
                    } else {
                        auto a_tape = rng;
                        c.update(k, sampler.draw_wired(k, c_wires.representative, rng));
                        a.update(k, sampler.draw_wired(k, a_wires.representative, a_tape));
                    }
                }
                const auto plain = c.physical_edges(), a_before = a.physical_edges();
                const double cx = value(plain);
                const double a_pre = plain == a_before ? cx : value(a_before);
                const span_path::Tape old_tape(old_rng, old.size());
                if (b == 4) {
                    const auto split = old.split(a_before, corners, old_tape);
                    a.update(3, split.last);
                    const auto resulting = a.physical_edges();
                    d.emplace(g, edges, resulting);
                    const double x = value(resulting);
                    const Candidates same{split.analytic, split.analytic, split.rest};
                    const Sample equal{{}, split.analytic, split.added, split.dropped};
                    record(out, i, cx, a_pre, a_pre, x, x, split.analytic, same, equal, 0, 0);
                    continue;
                }
                const auto d_before = b == 8 ? a_before : d->physical_edges();
                const bool same_pre = a_before == d_before;
                const double d_pre = same_pre ? a_pre : value(d_before);
                const scale_tube::Tape tube_tape(tube_rng, tube.tubes_at(b), tube.size());
                const auto a_choice = compare(old, tube, a_before, corners, b, old_tape, tube_tape);
                const auto d_choice = same_pre ? a_choice
                    : compare(old, tube, d_before, corners, b, old_tape, tube_tape);
                const bool choose_d_tube = d_choice.select_tube();
                // Both choices precede any current-width reserve draw.
                auto a_split = draw_old(old, a_before, corners, old_tape, a_choice.old);
                const double a_floor = a_split.floor;
                a.update(3, a_split.last);
                const auto a_after = a.physical_edges();
                const double ax = value(a_after);
                if (b == 8) d.emplace(g, edges, d_before);
                std::optional<Sample> tube_a;
                if (b == g.side || (same_pre && choose_d_tube)) {
                    tube_a = draw_tube(tube, a_before, corners, b, tube_tape, a_choice.tube);
                }
                Sample chosen;
                if (same_pre) {
                    chosen = choose_d_tube ? *tube_a : a_split;
                } else if (choose_d_tube) {
                    chosen = draw_tube(tube, d_before, corners, b, tube_tape, d_choice.tube);
                } else {
                    chosen = draw_old(old, d_before, corners, old_tape, d_choice.old);
                }
                d->update(3, chosen.last);
                const auto d_after = d->physical_edges();
                const double dx = d_after == a_after ? ax : value(d_after);
                record(out, i, cx, a_pre, d_pre, ax, dx, a_floor, d_choice, chosen,
                       span_path::difference_size(a_before, d_before, edges.size()),
                       span_path::difference_size(a_after, d_after, edges.size()));
                if (b != g.side) continue;
                color_wire::PhysicalPath t(g, edges, a_before);
                t.update(3, tube_a->last);
                const auto t_after = t.physical_edges();
                const double tx = t_after == d_after ? dx : value(t_after);
                const double maximum = a_choice.maximum();
                const double gain = maximum-a_choice.old;
                const double net = maximum-a_pre;
                const std::array values{
                    tx, tube_a->floor, tx*tx, maximum, maximum*maximum, gain, gain*gain,
                    double(a_choice.select_tube()), double(a_choice.tube == a_choice.old),
                    a_choice.rest, double(span_path::difference_size(d_after,t_after,edges.size())),
                    ax*ax, a_floor*a_floor, a_choice.select_tube() ? maximum : 0, net*net,
                };
                for (int j = 0; j < static_cast<int>(values.size()); ++j) out[tail+j] += values[j]/n;
            }
        }
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng, old_rng, tube_rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;

    void record(Data& out, int i, double cx, double ap, double dp, double ax, double dx, double af,
                const Candidates& d, const Sample& sample, int pre_diff, int post_diff) const {
        const std::array data{
            cx, ax, dx, af, sample.floor, ap, dp, d.old, d.tube, double(d.select_tube()),
            double(d.tube == d.old), double(pre_diff), double(post_diff), double(sample.added),
            double(sample.dropped), d.rest, dx*dx, sample.floor*sample.floor,
        };
        for (int j = 0; j < cols; ++j) out[i+j] += data[j]/n;
    }
};

} // namespace tube_adaptive

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            span_path::check_sampler();
            scale_tube::exact_checks();
            if (tube_adaptive::Candidates{1,1,0}.select_tube()) return 1;
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six saved seeds, burn, length, batch, output");
        const Geometry g(16, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[1+i]);
        std::array<Chain, 4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid replay length");
        tube_adaptive::Replay replay(g, seeds[4], seeds[5], n);
        std::ofstream out(argv[10], std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = replay.measure(chains);
            out.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
            out.flush();
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

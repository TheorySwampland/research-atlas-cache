// Realize split-coset reserve graphs and pass them into the next scale.
#include "rank-span-path-window.inc"

namespace span_path {

constexpr int cols = 18, tail = 3*cols, fields = tail+12;
using Data = std::array<double, fields>;
using window_span::Clock;
using window_span::Coset;
using window_span::Direction;
using window_span::OnSpan;
using window_span::Program;
using window_span::Quotient;
using window_span::Spectrum;
using window_span::character;
using wire_joint::Labels;

struct Tape {
    double common;
    std::vector<double> coset, edge;

    Tape(std::mt19937_64& rng, std::size_t count) : common(uniform(rng)), coset(count), edge(count) {
        for (auto& u : coset) u = uniform(rng);
        for (auto& u : edge) u = uniform(rng);
    }
};

struct Location {
    int representative, offset;
};

class SplitLaw {
public:
    SplitLaw(const std::map<int, Direction>& groups, Labels& labels, const Program& program)
        : labels(labels), n(1 << program.dimension),
          space{0, program.generator[0], program.generator[1], labels.sum(program.generator[0], program.generator[1])} {
        OnSpan inside{};
        for (const auto& [h, d] : groups) {
            std::array<int, 4> translated{};
            for (int u = 0; u < n; ++u) translated[u] = labels.sum(h, space[u]);
            const auto first = std::min_element(translated.begin(), translated.begin()+n);
            const int u = static_cast<int>(first-translated.begin());
            location.emplace(h, Location{*first, u});
            if (*first == 0) inside[u] += d.strength;
            else outside[*first].coupling[u] += d.strength;
        }
        common = window_span::common_probabilities(inside, outside, n);
    }

    double lower(Spectrum& spectrum) const {
        double mass = 0;
        for (int u = 0; u < n; ++u) {
            double mean = 0;
            for (int s = 0; s < n; ++s) mean += common[s]*character(s, u);
            if (mean < -1e-12) throw std::logic_error("negative shared-sign source coefficient");
            if (mean > 0) mass += mean*spectrum.mass(space[u]);
        }
        for (const auto& [representative, coset] : outside) {
            for (int u = 0; u < n; ++u) {
                double mean = 0;
                for (int s = 0; s < n; ++s) mean += common[s]*character(s,u)*coset.field[s];
                if (mean < -1e-12) throw std::logic_error("negative coset source coefficient");
                if (mean > 0) mass += mean*spectrum.mass(labels.sum(representative,space[u]));
            }
        }
        return mass;
    }

    std::vector<bool> compatible(const std::vector<int>& direction, const Tape& tape) const {
        int state = 0;
        double coin = tape.common;
        while (state+1 < n && coin >= common[state]) coin -= common[state++];
        std::vector<bool> compatible;
        compatible.reserve(direction.size());
        std::unordered_map<int, int> signs;
        for (std::size_t i = 0; i < direction.size(); ++i) {
            if (direction[i] == 0) {
                compatible.push_back(true);
                continue;
            }
            const auto at = location.at(direction[i]);
            int sign = character(state, at.offset);
            if (at.representative) {
                // The first physical bond in the coset supplies its own
                // independent sign coin. Reserve order is fixed by edge ID.
                auto [it, inserted] = signs.try_emplace(at.representative, 1);
                if (inserted) {
                    const double mean = outside.at(at.representative).field[state];
                    it->second = tape.coset[i] < (1+mean)/2 ? 1 : -1;
                }
                sign *= it->second;
            }
            compatible.push_back(sign > 0);
        }
        return compatible;
    }

private:
    Labels& labels;
    int n;
    std::array<int, 4> space;
    std::map<int, Coset> outside;
    std::map<int, Location> location;
    OnSpan common{};
};

struct SplitResult {
    double analytic = 0, rest = 0;
    std::vector<int> last;
    int added = 0, dropped = 0, dimension = 0;
};

class Reserve {
public:
    Reserve(const Geometry& g, const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges)
        : g(g), r(r), edges(edges), reserved(edges.size()) {
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            const int amplitude = r[a][3]*r[b][3];
            if (!amplitude || i%3 != 0 || g.coordinate(a)[0]%4 != 0) continue;
            const int id = 4*i+3;
            physical.push_back(id);
            probability.push_back(-std::expm1(-2*beta*amplitude));
            strength.push_back(beta*amplitude);
            reserved[id] = true;
        }
    }

    std::size_t size() const { return physical.size(); }

    SplitResult split(const std::vector<int>& arrived, const std::vector<int>& corners, const Tape& tape) const {
        std::vector<int> rest;
        for (const int id : arrived) if (!reserved[id]) rest.push_back(id);
        Quotient quotient(g, edges, rest, corners);
        Spectrum spectrum(g, r, quotient);
        SplitResult out;
        out.rest = spectrum.mass(0);
        std::vector<int> direction;
        direction.reserve(physical.size());
        std::map<int, Direction> groups;
        for (std::size_t k = 0; k < physical.size(); ++k) {
            const auto& e = edges[physical[k]];
            const int h = quotient.charge(e.a, 3, e.b);
            direction.push_back(h);
            if (!h) continue;
            const auto [it, inserted] = groups.try_emplace(h, Direction{h});
            ++it->second.bonds;
            it->second.strength += strength[k];
        }
        const auto choice = window_span::choose(groups, quotient.labels, spectrum);
        const SplitLaw law0(groups, quotient.labels, {});
        const SplitLaw law1(groups, quotient.labels, choice.one);
        const SplitLaw law2(groups, quotient.labels, choice.two);
        const std::array value{law0.lower(spectrum), law1.lower(spectrum),
                               choice.two.dimension == 2 ? law2.lower(spectrum) : law1.lower(spectrum)};
        const int selected = static_cast<int>(std::max_element(value.begin(), value.end())-value.begin());
        out.analytic = value[selected];
        out.dimension = selected == 0 ? 0 : (selected == 1 ? choice.one.dimension : choice.two.dimension);
        const auto& law = selected == 0 ? law0 : (selected == 1 ? law1 : law2);
        const auto legal = law.compatible(direction, tape);
        // Previous reserve bits are inspected only after the law is
        // chosen and its independent sign and bond coins are fixed.
        std::vector<bool> was(reserved.size());
        for (const int id : arrived) if (reserved[id]) was[id] = true;
        for (const int id : rest) if (id%4 == 3) out.last.push_back(id);
        for (std::size_t k = 0; k < physical.size(); ++k) {
            const int id = physical[k];
            const bool open = legal[k] && tape.edge[k] < probability[k];
            out.added += open && !was[id];
            out.dropped += !open && was[id];
            if (open) out.last.push_back(id);
        }
        std::sort(out.last.begin(), out.last.end());
        return out;
    }

private:
    const Geometry& g;
    const std::vector<Spin>& r;
    const std::vector<ColoredEdge>& edges;
    std::vector<int> physical;
    std::vector<double> strength, probability;
    std::vector<bool> reserved;
};

int difference_size(const std::vector<int>& a, const std::vector<int>& b, int size) {
    std::vector<bool> seen(size);
    for (const int id : a) seen[id] = true;
    int count = static_cast<int>(a.size());
    for (const int id : b) count += seen[id] ? -1 : 1;
    return count;
}

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word reserve_seed, int n)
        : g(g), rng(path_seed), split_rng(hash_var(path_seed ^ std::rotl(reserve_seed, 23))),
          n(n), edges(4*g.edges.size()), r(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto s = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(s[c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < 4; ++c) {
                if (r[a][c]*r[b][c]) edges[4*i+c] = {a,b,c,0,0,false};
            }
        }
        const Reserve reserve(g, r, edges);
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto value = [&](const std::vector<int>& open) {
            Quotient quotient(g, edges, open, corners);
            Spectrum spectrum(g, r, quotient);
            return spectrum.mass(0);
        };
        for (int p = 0; p < n; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath a(g, edges, initial.fk), c(g, edges, initial.fk);
            for (int b = 4, i = 0; b <= g.side; b *= 2, i += cols) {
                for (int k = 0; k < 4; ++k) {
                    const auto c_wire = c.wires(k, b, corners);
                    const auto a_wire = a.wires(k, b, corners);
                    if (b == g.side) {
                        const Word seed = rng();
                        std::mt19937_64 c_rng(seed), a_rng(seed);
                        c.update(k, sampler.draw_wired(k, c_wire.representative, c_rng));
                        a.update(k, sampler.draw_wired(k, a_wire.representative, a_rng));
                    } else {
                        auto a_rng = rng;
                        c.update(k, sampler.draw_wired(k, c_wire.representative, rng));
                        a.update(k, sampler.draw_wired(k, a_wire.representative, a_rng));
                    }
                }
                const auto plain = c.physical_edges(), before = a.physical_edges();
                if (b == 4 && plain != before) throw std::logic_error("branches diverged before the first split");
                const double plain_x = value(plain);
                const double before_x = plain == before ? plain_x : value(before);
                const Tape tape(split_rng, reserve.size());
                const auto split = reserve.split(before, corners, tape);
                a.update(3, split.last);
                const auto realized = a.physical_edges();
                const double realized_x = value(realized);
                const std::array values{plain_x, before_x, split.analytic, realized_x};
                for (int j = 0; j < 4; ++j) {
                    out[i+j] += values[j]/n;
                    out[i+4+j] += values[j]*values[j]/n;
                }
                out[i+8] += double(split.added)/n;
                out[i+9] += double(split.dropped)/n;
                out[i+10] += double(difference_size(plain, before, edges.size()))/n;
                out[i+11] += double(difference_size(plain, realized, edges.size()))/n;
                out[i+12] += double(reserve.size())/n;
                out[i+13] += double(split.dimension)/n;
                out[i+14] += split.rest/n;
                out[i+15] += (split.dimension == 1)/double(n);
                out[i+16] += (split.dimension == 2)/double(n);
                out[i+17] += ((split.added+split.dropped) > 0)/double(n);
                if (b != g.side) continue;
                color_wire::PhysicalPath terminal(g, edges, plain);
                const auto only = reserve.split(plain, corners, tape);
                terminal.update(3, only.last);
                const auto only_graph = terminal.physical_edges();
                const double only_x = value(only_graph);
                out[tail] += only.analytic/n;
                out[tail+1] += only_x/n;
                out[tail+2] += only.analytic*only.analytic/n;
                out[tail+3] += only_x*only_x/n;
                out[tail+4] += double(only.added)/n;
                out[tail+5] += double(only.dropped)/n;
                out[tail+6] += only.rest/n;
                out[tail+7] += double(only.dimension)/n;
                out[tail+8] += double(difference_size(realized, only_graph, edges.size()))/n;
                out[tail+9] += (only.added+only.dropped > 0)/double(n);
            }
        }
        out[tail+10] = sampler.past;
        out[tail+11] = corners.size();
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng, split_rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;
};

void check_sampler() {
    Geometry g(4, true);
    const std::vector<wire_scale::RowSupport> empty;
    Labels labels(16, empty);
    const int a = labels.label(2), r = labels.label(8), ar = labels.sum(a,r);
    std::map<int, Direction> groups{{a,{a,1,0.35}}, {r,{r,1,0.51}}, {ar,{ar,1,0.27}}};
    Program program;
    program.dimension = 1;
    program.generator[0] = a;
    const SplitLaw law(groups, labels, program);
    std::mt19937_64 rng(4164297);
    int counts = 0;
    const std::vector<int> direction{0,a,r,ar};
    for (int i = 0; i < 16000; ++i) {
        const Tape tape(rng, direction.size());
        const auto bits = law.compatible(direction, tape);
        if (!bits[0] || bits[3] != (bits[1] == bits[2])) throw std::logic_error("split sign compatibility failed a shared-spin relation");
        counts += bits[3];
    }
    double exact = 0, normalizer = 0;
    for (const int x : {-1,1}) for (const int y : {-1,1}) {
        const double w = std::exp(0.35*x+0.51*y+0.27*x*y);
        normalizer += w;
        exact += (x*y == 1)*w;
    }
    if (std::abs(counts/16000.0-exact/normalizer) > 0.018) {
        throw std::logic_error("realized split sign frequency disagrees with exact Ising pair");
    }
}

} // namespace span_path

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            window_span::check_formula();
            span_path::check_sampler();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six seeds, burn, length, batch, output");
        const Geometry g(16, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+1]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid tape length");
        span_path::Replay replay(g, seeds[4], seeds[5], n);
        std::ofstream out(argv[10], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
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

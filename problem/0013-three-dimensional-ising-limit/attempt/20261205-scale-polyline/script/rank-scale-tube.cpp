// Exact physical tube parity updates on the saved two-sign L16 paths.
#include "rank-scale-tube-path.inc"

namespace scale_tube {

constexpr int colors = 4, last_color = 3, stage_cols = 12, tube_cols = 16;
constexpr int tube_base = 3*stage_cols, tail = tube_base+3*tube_cols, fields = tail+6;
using Data = std::array<double, fields>;
using Clock = std::chrono::steady_clock;
using wire_joint::Labels;
using window_span::Quotient;
using window_span::Spectrum;

struct ReserveEdge {
    int physical, x, y, z;
    double coupling, theta;
};

struct Tape {
    std::vector<double> parity, subset, odd, extra;

    Tape(std::mt19937_64& rng, int tubes, std::size_t edges)
        : parity(tubes), subset(tubes), odd(edges), extra(edges) {
        for (auto& u : parity) u = uniform(rng);
        for (auto& u : subset) u = uniform(rng);
        for (auto& u : odd) u = uniform(rng);
        for (auto& u : extra) u = uniform(rng);
    }
};

struct Group {
    int charge;
    double coupling = 0;
    std::vector<std::size_t> physical;
};

struct Term {
    int charge;
    unsigned mask;
    double weight;
};

struct Tube {
    std::vector<Group> groups;
    std::unordered_map<int, std::size_t> slot;
    std::vector<std::size_t> loops;
    std::vector<Term> terms;
    std::map<int, double> partition;

    void append(std::size_t i, int charge, double coupling) {
        if (!charge) {
            loops.push_back(i);
            return;
        }
        const auto [where, inserted] = slot.try_emplace(charge, groups.size());
        if (inserted) groups.push_back({charge, 0, {}});
        auto& group = groups[where->second];
        group.coupling += coupling;
        group.physical.push_back(i);
    }

    void build(Labels& labels) {
        if (groups.size() > 16) throw std::logic_error("fixed tube contains more than sixteen reserve groups");
        terms.reserve(std::size_t{1} << groups.size());
        terms.push_back({0, 0, 1});
        for (unsigned i = 0; i < groups.size(); ++i) {
            const auto& group = groups[i];
            const double theta = std::tanh(group.coupling);
            const std::size_t n = terms.size();
            for (std::size_t j = 0; j < n; ++j) {
                const auto entry = terms[j];
                terms.push_back({labels.sum(entry.charge, group.charge), entry.mask | (1u << i),
                                 entry.weight*theta});
            }
        }
        for (const auto& term : terms) partition[term.charge] += term.weight;
    }

    double ratio(int charge) const {
        const auto hit = partition.find(charge);
        if (hit == partition.end()) return 0;
        const double t = hit->second/partition.at(0);
        if (t > 1+1e-12) throw std::logic_error("tube character moment exceeded one");
        return std::min(t, std::nextafter(1.0, 0.0));
    }

    unsigned sample_subset(int charge, double uniform) const {
        const auto entry = partition.find(charge);
        if (entry == partition.end()) throw std::logic_error("sampled infeasible tube source");
        double u = uniform*entry->second;
        unsigned last = 0;
        for (const auto& term : terms) {
            if (term.charge != charge) continue;
            last = term.mask;
            if (u < term.weight) return term.mask;
            u -= term.weight;
        }
        return last;
    }
};

using Parities = std::vector<std::array<double, 2>>;

Parities suffix_parity(const std::vector<double>& theta) {
    Parities suffix(theta.size()+1);
    suffix.back() = {1, 0};
    for (int i = static_cast<int>(theta.size())-1; i >= 0; --i) {
        suffix[i] = {suffix[i+1][0]+theta[i]*suffix[i+1][1],
                     suffix[i+1][1]+theta[i]*suffix[i+1][0]};
    }
    return suffix;
}

bool sample_bit(double theta, const std::array<double, 2>& suffix, int needed, double u) {
    const double closed = suffix[needed], open = theta*suffix[needed^1];
    if (closed+open <= 0) throw std::logic_error("parity update has no compatible continuation");
    return u*(closed+open) < open;
}

std::vector<bool> sample_tube_bits(const std::vector<double>& ratios, const std::vector<double>& coins) {
    const auto suffix = suffix_parity(ratios);
    std::vector<bool> out(ratios.size());
    int needed = 0;
    for (std::size_t i = 0; i < ratios.size(); ++i) {
        out[i] = sample_bit(ratios[i], suffix[i+1], needed, coins[i]);
        needed ^= out[i];
    }
    if (needed) throw std::logic_error("shared tube parity is not even");
    return out;
}

struct Reach {
    double log_failure = 0, total_atanh = 0;
    int tubes = 0;
};

struct Choice {
    int selected = 0, supporting = 0, eligible = 0;
    double rest = 0, floor0 = 0, score = 0;
};

Choice choose(const std::vector<Tube>& tubes, Spectrum& spectrum, bool share) {
    Choice out;
    out.rest = out.floor0 = spectrum.mass(0);
    std::map<int, Reach> reachable;
    for (const auto& tube : tubes) for (const auto& [charge, weight] : tube.partition) {
        if (!charge) continue;
        const double t = tube.ratio(charge);
        auto& x = reachable[charge];
        x.log_failure += std::log1p(-t);
        if (share) x.total_atanh += std::atanh(t);
        ++x.tubes;
    }
    for (const auto& [charge, x] : reachable) {
        const double mass = spectrum.mass(charge);
        if (!mass) continue;
        const double alone = -std::expm1(x.log_failure);
        out.floor0 += mass*alone;
        if (!share || x.tubes < 2) continue;
        ++out.eligible;
        const double extra = mass*(std::tanh(x.total_atanh)-alone);
        if (extra > out.score) {
            out.score = extra;
            out.selected = charge;
            out.supporting = x.tubes;
        }
    }
    return out;
}

struct Result {
    Choice choice;
    std::vector<int> last;
    int odd_tubes = 0, nonempty_tubes = 0, active_edges = 0;
    int max_tube_edges = 0, max_groups = 0, max_terms = 0, terms = 0, additions = 0, drops = 0;
    double seconds = 0;
};

class Reserve {
public:
    Reserve(const Geometry& g, const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges)
        : g(g), r(r), edges(edges), reserved(edges.size()) {
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            const int amplitude = r[a][last_color]*r[b][last_color];
            if (!amplitude || i%3 != 0) continue;
            const auto p = g.coordinate(a);
            if (p[0]%4 != 0) continue;
            const int id = colors*i+last_color;
            const double j = beta*amplitude;
            physical.push_back({id, p[0], p[1], p[2], j, std::tanh(j)});
            reserved[id] = true;
        }
    }

    std::size_t size() const { return physical.size(); }

    int tubes_at(int width) const { return (g.side/width)*(g.side/2)*(g.side/2); }

    Result resample(const std::vector<int>& arrived, const std::vector<int>& corners,
                    int width, const Tape& tape) const {
        const auto start = Clock::now();
        std::vector<int> rest;
        rest.reserve(arrived.size());
        for (const int id : arrived) if (!reserved[id]) rest.push_back(id);
        Quotient quotient(g, edges, rest, corners);
        Spectrum spectrum(g, r, quotient);
        const int n = tubes_at(width);
        std::vector<Tube> tube(n);
        std::vector<int> sizes(n);
        for (std::size_t i = 0; i < physical.size(); ++i) {
            const auto& e = physical[i];
            const auto& bond = edges[e.physical];
            const int h = quotient.charge(bond.a, last_color, bond.b);
            const int k = (e.x/width*(g.side/2)+e.y/2)*(g.side/2)+e.z/2;
            tube[k].append(i, h, e.coupling);
            ++sizes[k];
        }
        Result out;
        out.active_edges = static_cast<int>(physical.size());
        for (int i = 0; i < n; ++i) {
            tube[i].build(quotient.labels);
            out.max_tube_edges = std::max(out.max_tube_edges, sizes[i]);
            out.max_groups = std::max(out.max_groups, static_cast<int>(tube[i].groups.size()));
            out.max_terms = std::max(out.max_terms, static_cast<int>(tube[i].terms.size()));
            out.terms += static_cast<int>(tube[i].terms.size());
            out.nonempty_tubes += sizes[i] > 0;
        }
        out.choice = choose(tube, spectrum, width == g.side);
        std::vector<bool> parity(n);
        if (out.choice.selected) {
            std::vector<double> ratios;
            for (const auto& x : tube) ratios.push_back(x.ratio(out.choice.selected));
            parity = sample_tube_bits(ratios, tape.parity);
        }
        std::vector<bool> open(physical.size());
        for (int i = 0; i < n; ++i) {
            out.odd_tubes += parity[i];
            const int source = parity[i] ? out.choice.selected : 0;
            const unsigned group_mask = tube[i].sample_subset(source, tape.subset[i]);
            for (const std::size_t j : tube[i].loops) {
                const double theta = physical[j].theta;
                open[j] = tape.extra[j] < 2*theta/(1+theta);
            }
            for (unsigned j = 0; j < tube[i].groups.size(); ++j) {
                const auto& group = tube[i].groups[j];
                std::vector<double> theta;
                theta.reserve(group.physical.size());
                for (const std::size_t x : group.physical) theta.push_back(physical[x].theta);
                const auto suffix = suffix_parity(theta);
                int needed = (group_mask >> j) & 1u;
                for (std::size_t k = 0; k < group.physical.size(); ++k) {
                    const std::size_t x = group.physical[k];
                    const bool selected = sample_bit(theta[k], suffix[k+1], needed, tape.odd[x]);
                    needed ^= selected;
                    open[x] = selected || tape.extra[x] < theta[k];
                }
                if (needed) throw std::logic_error("expanded physical group had the wrong parity");
            }
        }
        // Open membership in the incoming reserve is available only to
        // these bookkeeping counters after all new bits are decided.
        std::vector<bool> was(reserved.size());
        for (const int id : arrived) if (reserved[id]) was[id] = true;
        for (const int id : rest) if (id%colors == last_color) out.last.push_back(id);
        for (std::size_t k = 0; k < physical.size(); ++k) {
            const int id = physical[k].physical;
            if (open[k]) out.last.push_back(id);
            out.additions += open[k] && !was[id];
            out.drops += !open[k] && was[id];
        }
        std::sort(out.last.begin(), out.last.end());
        out.seconds = std::chrono::duration<double>(Clock::now()-start).count();
        return out;
    }

private:
    const Geometry& g;
    const std::vector<Spin>& r;
    const std::vector<ColoredEdge>& edges;
    std::vector<ReserveEdge> physical;
    std::vector<bool> reserved;
};

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, Word native_seed, int n)
        : g(g), rng(path_seed), old_split(hash_var(path_seed ^ std::rotl(native_seed, 23))),
          tube_rng(hash_var(native_seed ^ std::rotl(path_seed, 41))), n(n),
          edges(colors*g.edges.size()), r(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto s = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < colors; ++c) r[i][c] = std::abs(s[c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < colors; ++c) if (r[a][c]*r[b][c]) edges[colors*i+c] = {a,b,c,0,0,false};
        }
        const span_path::Reserve old_reserve(g, r, edges);
        const Reserve tubes(g, r, edges);
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        const auto value = [&](const std::vector<int>& open) {
            Quotient quotient(g, edges, open, corners);
            Spectrum spectrum(g, r, quotient);
            return spectrum.mass(0);
        };
        for (int p = 0; p < n; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath c(g, edges, initial.fk), a(g, edges, initial.fk);
            std::optional<color_wire::PhysicalPath> h;
            for (int b = 4, i = 0; b <= g.side; b *= 2, i += stage_cols) {
                for (int k = 0; k < colors; ++k) {
                    const auto c_wire = c.wires(k, b, corners);
                    const auto a_wire = a.wires(k, b, corners);
                    if (b == g.side) {
                        const Word seed = rng();
                        std::mt19937_64 c_rng(seed), a_rng(seed), h_rng(seed);
                        const auto h_wire = h->wires(k, b, corners);
                        c.update(k, sampler.draw_wired(k, c_wire.representative, c_rng));
                        a.update(k, sampler.draw_wired(k, a_wire.representative, a_rng));
                        h->update(k, sampler.draw_wired(k, h_wire.representative, h_rng));
                    } else {
                        auto a_rng = rng;
                        c.update(k, sampler.draw_wired(k, c_wire.representative, rng));
                        a.update(k, sampler.draw_wired(k, a_wire.representative, a_rng));
                    }
                }
                const auto plain = c.physical_edges(), a_before = a.physical_edges();
                const double cx = value(plain), ap = plain == a_before ? cx : value(a_before);
                const span_path::Tape old_tape(old_split, old_reserve.size());
                const auto old = old_reserve.split(a_before, corners, old_tape);
                a.update(last_color, old.last);
                const auto a_after = a.physical_edges();
                const double ax = value(a_after);
                if (b == 4) {
                    h.emplace(g, edges, a_after);
                    record_stage(out, i, cx, ax, ax, old.analytic, old.analytic, ap, ap, 0, 0);
                    continue;
                }
                const auto h_before = b == 8 ? a_before : h->physical_edges();
                const double hp = h_before == a_before ? ap : value(h_before);
                const Tape tube_tape(tube_rng, tubes.tubes_at(b), tubes.size());
                const auto next = tubes.resample(h_before, corners, b, tube_tape);
                if (b == 8) h.emplace(g, edges, a_before);
                h->update(last_color, next.last);
                const auto h_after = h->physical_edges();
                const double hx = value(h_after);
                record_stage(out, i, cx, ax, hx, old.analytic, next.choice.floor0+next.choice.score, ap, hp,
                             span_path::difference_size(a_before, h_before, static_cast<int>(edges.size())),
                             span_path::difference_size(a_after, h_after, static_cast<int>(edges.size())));
                record_tube(out, b == 8 ? 0 : 1, next);
                if (b != g.side) continue;
                const auto terminal = tubes.resample(a_before, corners, b, tube_tape);
                color_wire::PhysicalPath t(g, edges, a_before);
                t.update(last_color, terminal.last);
                const auto t_after = t.physical_edges();
                const double tx = value(t_after);
                record_tube(out, 2, terminal);
                out[tail] += tx/n;
                out[tail+1] += (terminal.choice.floor0+terminal.choice.score)/n;
                out[tail+2] += tx*tx/n;
                out[tail+3] += double(span_path::difference_size(h_after, t_after, static_cast<int>(edges.size())))/n;
                out[tail+4] += double(span_path::difference_size(t_after, a_after, static_cast<int>(edges.size())))/n;
            }
        }
        out[tail+5] = sampler.past;
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng, old_split, tube_rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;

    void record_stage(Data& out, int i, double cx, double ax, double hx, double a_floor, double h_floor,
                      double ap, double hp, int pre_difference, int post_difference) const {
        const std::array r{cx,ax,hx,a_floor,h_floor,cx*cx,ax*ax,hx*hx,ap,hp,
                           double(pre_difference),double(post_difference)};
        for (int j = 0; j < stage_cols; ++j) out[i+j] += r[j]/n;
    }

    void record_tube(Data& out, int row, const Result& x) const {
        const int i = tube_base+tube_cols*row;
        const auto& c = x.choice;
        const std::array r{c.rest,c.floor0,c.score,double(c.selected != 0),double(c.supporting),double(c.eligible),
                           double(x.odd_tubes),double(x.nonempty_tubes),double(x.active_edges),
                           double(x.max_tube_edges),double(x.max_groups),double(x.terms),double(x.max_terms),
                           double(x.additions),double(x.drops),x.seconds};
        for (int j = 0; j < tube_cols; ++j) out[i+j] += r[j]/n;
    }
};

void exact_checks() {
    const double j1 = 0.37, j2 = 0.61, a = std::tanh(j1), b = std::tanh(j2);
    const auto tail = suffix_parity({a,b});
    const auto parallel = (a+b)/(1+a*b);
    if (std::abs(tail.front()[1]/tail.front()[0]-parallel) > 1e-13) {
        throw std::logic_error("high-temperature parity does not aggregate parallel bonds");
    }
    const double w1 = std::expm1(2*j1), w2 = std::expm1(2*j2);
    const std::array expected{1.0,w1/2,w2/2,w1*w2/2};
    const std::array actual{(1-a)*(1-b), a*(1-b), (1-a)*b, 2*a*b};
    for (int i = 0; i < 4; ++i) {
        if (std::abs(actual[i]/actual[0]-expected[i]) > 1e-13) {
            throw std::logic_error("parity-positive plus tanh fill disagrees with physical FK weights");
        }
    }
    std::mt19937_64 rng(2711921);
    int odd_pair = 0;
    for (int k = 0; k < 24000; ++k) {
        const auto p = sample_tube_bits({a,b}, {uniform(rng),uniform(rng)});
        if (p[0] != p[1]) throw std::logic_error("shared two-tube toy parity failed");
        odd_pair += p[0];
    }
    if (std::abs(odd_pair/24000.0-a*b/(1+a*b)) > 0.012) {
        throw std::logic_error("shared two-tube parity frequency disagrees with exact law");
    }
}

} // namespace scale_tube

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            span_path::check_sampler();
            scale_tube::exact_checks();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six saved seeds, burn, length, batch, output");
        const Geometry g(16, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+1]);
        std::array<Chain, 4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid tape length");
        scale_tube::Replay replay(g, seeds[4], seeds[5], n);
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

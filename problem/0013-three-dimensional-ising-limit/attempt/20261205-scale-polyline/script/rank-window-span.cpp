// Exact source response of one or two physical reserve directions.
#include "rank-window-span-pool.inc"

#include <map>
#include <set>

namespace window_span {

constexpr int color = 3, fields = 43;
using Data = std::array<double, fields>;
using Labels = wire_joint::Labels;
using Clock = std::chrono::steady_clock;

struct ChargeMass {
    int id;
    double mass;
};
using Distribution = std::vector<ChargeMass>;

class Quotient {
public:
    Quotient(const Geometry& g, const std::vector<ColoredEdge>& edges,
             const std::vector<int>& open, const std::vector<int>& corners)
        : g(g), clusters(4*g.volume), labels(4*g.volume, make_rows(g, edges, open, corners, clusters)) {}

    int charge(int a, int b, int c) {
        return labels.sum(at(a, b), at(c, b));
    }

    int at(int site, int color_id) {
        return labels.label(clusters.root(site+color_id*g.volume));
    }

private:
    const Geometry& g;
    Dsu clusters;

public:
    Labels labels;

private:
    static std::vector<wire_scale::RowSupport> make_rows(const Geometry& g,
        const std::vector<ColoredEdge>& edges, const std::vector<int>& open,
        const std::vector<int>& corners, Dsu& clusters) {
        const int n = g.volume;
        for (const int id : open) {
            const auto& e = edges[id];
            clusters.join(e.color*n+e.a, e.color*n+e.b);
        }
        std::vector<wire_scale::RowSupport> rows;
        rows.reserve(corners.size());
        for (const int z : corners) {
            rows.push_back({clusters.root(z), clusters.root(n+z), clusters.root(2*n+z), clusters.root(3*n+z)});
        }
        return rows;
    }
};

Distribution atoms(const Geometry& g, const std::vector<Spin>& r, Quotient& quotient, int window) {
    std::map<int, double> grouped;
    for (const auto& e : g.windows[window]) {
        const int amplitude = r[e.site][window];
        if (!amplitude) continue;
        grouped[quotient.at(e.site, window)] += e.weight*amplitude;
    }
    Distribution out;
    out.reserve(grouped.size());
    for (const auto& [id, mass] : grouped) out.push_back({id, mass});
    return out;
}

Distribution charges(const Distribution& a, const Distribution& b, Labels& labels) {
    std::unordered_map<int, double> grouped;
    for (const auto& x : a) for (const auto& y : b) {
        grouped[labels.sum(x.id, y.id)] += x.mass*y.mass;
    }
    Distribution out;
    out.reserve(grouped.size());
    for (const auto& [id, mass] : grouped) out.push_back({id, mass});
    std::sort(out.begin(), out.end(), [](const auto& a, const auto& b) {
        return a.mass == b.mass ? a.id < b.id : a.mass > b.mass;
    });
    return out;
}

class Spectrum {
public:
    Spectrum(const Geometry& g, const std::vector<Spin>& r, Quotient& quotient)
        : labels(quotient.labels),
          left(charges(atoms(g, r, quotient, 0), atoms(g, r, quotient, 2), labels)),
          right(charges(atoms(g, r, quotient, 1), atoms(g, r, quotient, 3), labels)) {
        index_right = left.size() <= right.size();
        const auto& indexed = index_right ? right : left;
        lookup.reserve(indexed.size());
        for (const auto& x : indexed) lookup.emplace(labels.fingerprint(x.id), x);
    }

    double mass(int delta) {
        if (const auto it = saved.find(delta); it != saved.end()) return it->second;
        const auto& iterated = index_right ? left : right;
        const Word shift = labels.fingerprint(delta);
        double out = 0;
        for (const auto& x : iterated) {
            const auto [first, last] = lookup.equal_range(labels.fingerprint(x.id)^shift);
            for (auto it = first; it != last; ++it) {
                if (labels.same_sum(x.id, delta, it->second.id, 0)) out += x.mass*it->second.mass;
            }
        }
        return saved.emplace(delta, out).first->second;
    }

    const Distribution& p() const { return left; }
    const Distribution& q() const { return right; }

private:
    Labels& labels;
    Distribution left, right;
    bool index_right;
    std::unordered_multimap<Word, ChargeMass> lookup;
    std::unordered_map<int, double> saved;
};

struct Direction {
    int id;
    int bonds = 0;
    double strength = 0, theta = 0, response = 0;
};

struct Program {
    double gain = 0, direct = 0, indirect = 0, c_total = 0, c_indirect = 0;
    int dimension = 0, bonds = 0;
    bool physical_c = false;
    std::array<int, 2> generator{};
};

Program response(const std::array<double, 3>& theta, const std::array<double, 3>& h) {
    const double normalizer = 1+theta[0]*theta[1]*theta[2];
    Program out;
    for (int a = 0; a < 3; ++a) {
        const double direct = h[a]*theta[a]/normalizer;
        const double indirect = h[a]*theta[(a+1)%3]*theta[(a+2)%3]/normalizer;
        out.direct += direct;
        out.indirect += indirect;
        if (a == 2) {
            out.c_total = direct+indirect;
            out.c_indirect = indirect;
        }
    }
    out.gain = out.direct+out.indirect;
    return out;
}

using Pair = std::pair<int, int>;

Pair ordered(int a, int b) { return {std::min(a, b), std::max(a, b)}; }

struct Search {
    Program one, two;
    int directions = 0, supportive = 0, largest_group = 0, candidates = 0, spans = 0, missing_targets = 0;
};

Search choose(std::map<int, Direction>& groups, Labels& labels, Spectrum& spectrum) {
    Search out;
    std::vector<int> by_gain, by_strength;
    std::unordered_multimap<Word, int> index;
    for (auto& [id, d] : groups) {
        d.theta = std::tanh(d.strength);
        d.response = d.theta*spectrum.mass(id);
        out.supportive += d.response > 0;
        out.largest_group = std::max(out.largest_group, d.bonds);
        by_gain.push_back(id);
        by_strength.push_back(id);
        index.emplace(labels.fingerprint(id), id);
    }
    out.directions = static_cast<int>(groups.size());
    if (groups.empty()) return out;
    std::sort(by_gain.begin(), by_gain.end(), [&](int a, int b) {
        const auto& x = groups.at(a);
        const auto& y = groups.at(b);
        if (x.response != y.response) return x.response > y.response;
        if (x.strength != y.strength) return x.strength > y.strength;
        return a < b;
    });
    std::sort(by_strength.begin(), by_strength.end(), [&](int a, int b) {
        const auto& x = groups.at(a);
        const auto& y = groups.at(b);
        if (x.strength != y.strength) return x.strength > y.strength;
        return a < b;
    });
    const auto& first = groups.at(by_gain.front());
    out.one.gain = out.one.direct = first.response;
    out.one.dimension = 1;
    out.one.bonds = first.bonds;
    out.one.generator[0] = first.id;
    out.two = out.one;

    std::set<int> shortlist;
    for (const auto* sorted : {&by_gain, &by_strength}) {
        shortlist.insert(sorted->begin(), sorted->begin()+std::min<std::size_t>(12, sorted->size()));
    }
    std::set<Pair> pairs;
    for (auto a = shortlist.begin(); a != shortlist.end(); ++a) {
        for (auto b = std::next(a); b != shortlist.end(); ++b) pairs.emplace(*a, *b);
    }
    std::set<int> missing;
    const auto& p = spectrum.p();
    const auto& q = spectrum.q();
    for (std::size_t i = 0; i < std::min<std::size_t>(6, p.size()); ++i) {
        for (std::size_t j = 0; j < std::min<std::size_t>(6, q.size()); ++j) {
            const int d = labels.sum(p[i].id, q[j].id);
            if (d && !groups.contains(d)) missing.insert(d);
        }
    }
    for (const int missing_id : missing) {
        const double bonus = spectrum.mass(missing_id);
        std::vector<std::pair<double, Pair>> matches;
        for (const auto& [a, x] : groups) {
            const Word key = labels.fingerprint(a)^labels.fingerprint(missing_id);
            const auto [first, last] = index.equal_range(key);
            for (auto it = first; it != last; ++it) {
                const int b = it->second;
                if (a >= b || !labels.same_sum(a, b, missing_id, 0)) continue;
                const auto& y = groups.at(b);
                matches.push_back({x.response+y.response+x.theta*y.theta*bonus, ordered(a, b)});
            }
        }
        if (!matches.empty()) ++out.missing_targets;
        std::sort(matches.begin(), matches.end(), [](const auto& a, const auto& b) {
            return a.first == b.first ? a.second < b.second : a.first > b.first;
        });
        for (std::size_t i = 0; i < std::min<std::size_t>(3, matches.size()); ++i) pairs.insert(matches[i].second);
    }
    out.candidates = static_cast<int>(pairs.size());
    std::set<std::array<int, 3>> distinct;
    for (const auto& [a,b] : pairs) {
        const int c = labels.sum(a, b);
        std::array span{a, b, c};
        std::sort(span.begin(), span.end());
        if (!distinct.insert(span).second) continue;
        const auto& x = groups.at(a);
        const auto& y = groups.at(b);
        const auto third = groups.find(c);
        const bool present = third != groups.end();
        auto trial = response({x.theta, y.theta, present ? third->second.theta : 0},
                              {spectrum.mass(a), spectrum.mass(b), spectrum.mass(c)});
        trial.bonds = x.bonds+y.bonds+(present ? third->second.bonds : 0);
        trial.dimension = 2;
        trial.physical_c = present;
        trial.generator = {a, b};
        if (trial.gain > out.two.gain) out.two = trial;
    }
    out.spans = static_cast<int>(distinct.size());
    return out;
}

using OnSpan = std::array<double, 4>;

int character(unsigned state, unsigned charge) {
    return std::popcount(state & charge)%2 ? -1 : 1;
}

double log_cosh(double x) {
    const double a = std::abs(x);
    return a+std::log1p(std::exp(-2*a))-std::log(2.0);
}

struct Coset {
    OnSpan coupling{};
    OnSpan field{};
};

OnSpan common_probabilities(const OnSpan& on_span, std::map<int, Coset>& outside, int n) {
    OnSpan weight{};
    for (int s = 0; s < n; ++s) {
        double log = 0;
        for (int u = 0; u < n; ++u) log += on_span[u]*character(s, u);
        for (auto& [id, coset] : outside) {
            double k = 0;
            for (int u = 0; u < n; ++u) k += coset.coupling[u]*character(s, u);
            coset.field[s] = std::tanh(k);
            log += log_cosh(k);
        }
        weight[s] = log;
    }
    const double largest = *std::max_element(weight.begin(), weight.begin()+n);
    double total = 0;
    for (int s = 0; s < n; ++s) {
        weight[s] = std::exp(weight[s]-largest);
        total += weight[s];
    }
    for (int s = 0; s < n; ++s) weight[s] /= total;
    return weight;
}

struct Split {
    double mass = 0;
    int cosets = 0;
};

Split split_read(const std::map<int, Direction>& groups, Labels& labels, Spectrum& spectrum,
                 const Program& program) {
    const int n = 1 << program.dimension;
    const auto [a,b] = program.generator;
    const std::array space{0, a, b, labels.sum(a,b)};
    OnSpan on_span{};
    std::map<int, Coset> outside;
    for (const auto& [h, direction] : groups) {
        std::array<int, 4> shifted{};
        for (int u = 0; u < n; ++u) shifted[u] = labels.sum(h, space[u]);
        const auto first = std::min_element(shifted.begin(), shifted.begin()+n);
        const int position = static_cast<int>(first-shifted.begin());
        if (*first == 0) on_span[position] += direction.strength;
        else outside[*first].coupling[position] += direction.strength;
    }
    const auto w = common_probabilities(on_span, outside, n);
    Split out;
    out.cosets = static_cast<int>(outside.size());
    for (int u = 0; u < n; ++u) {
        double mean = 0;
        for (int s = 0; s < n; ++s) mean += w[s]*character(s,u);
        if (mean < -1e-12) throw std::logic_error("negative response in ferromagnetic shared span");
        if (mean > 0) out.mass += mean*spectrum.mass(space[u]);
    }
    for (const auto& [representative, coset] : outside) {
        for (int u = 0; u < n; ++u) {
            double mean = 0;
            for (int s = 0; s < n; ++s) mean += w[s]*character(s,u)*coset.field[s];
            if (mean < -1e-12) throw std::logic_error("negative response in ferromagnetic split coset");
            if (mean > 0) out.mass += mean*spectrum.mass(labels.sum(representative, space[u]));
        }
    }
    return out;
}

class Replay {
public:
    Replay(const Geometry& g, Word path_seed, int n)
        : g(g), rng(path_seed), n(n), edges(4*g.edges.size()), r(g.volume), reserved(edges.size()) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners, reserve;
        for (int i = 0; i < g.volume; ++i) {
            const auto spins = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(spins[c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        std::fill(reserved.begin(), reserved.end(), false);
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < 4; ++c) {
                const int amplitude = r[a][c]*r[b][c];
                if (!amplitude) continue;
                const int id = 4*i+c;
                edges[id] = {a,b,c,0,0,false};
                if (c == color && i%3 == 0 && g.coordinate(a)[0]%4 == 0) {
                    reserve.push_back(id);
                    reserved[id] = true;
                }
            }
        }
        corner_source::ColorSampler sampler(g, r);
        Data out{};
        for (int p = 0; p < n; ++p) {
            const auto initial = sampler.draw_edges(rng);
            color_wire::PhysicalPath full(g, edges, initial.fk);
            for (int b = 4; b <= g.side; b *= 2) for (int c = 0; c < 4; ++c) {
                const auto wire = full.wires(c, b, corners);
                if (b == g.side) {
                    const Word seed = rng();
                    std::mt19937_64 actual(seed);
                    full.update(c, sampler.draw_wired(c, wire.representative, actual));
                } else {
                    full.update(c, sampler.draw_wired(c, wire.representative, rng));
                }
            }
            const auto reached = full.physical_edges();
            std::vector<int> rest;
            for (const int id : reached) if (!reserved[id]) rest.push_back(id);
            const auto start = Clock::now();
            Quotient cut(g, edges, rest, corners);
            Spectrum spectrum(g, r, cut);
            const double xrest = spectrum.mass(0);
            std::map<int, Direction> groups;
            int zero = 0;
            for (const int id : reserve) {
                const auto& e = edges[id];
                const int h = cut.charge(e.a, color, e.b);
                if (h == 0) {
                    ++zero;
                    continue;
                }
                const auto [it, unused] = groups.try_emplace(h, Direction{h});
                ++it->second.bonds;
                it->second.strength += beta*r[e.a][color]*r[e.b][color];
            }
            const auto program = choose(groups, cut.labels, spectrum);
            const auto split0 = split_read(groups, cut.labels, spectrum, {});
            const auto split1 = split_read(groups, cut.labels, spectrum, program.one);
            const auto split2 = program.two.dimension == 2
                ? split_read(groups, cut.labels, spectrum, program.two) : split1;
            if (split1.mass+1e-12 < xrest+program.one.gain ||
                split2.mass+1e-12 < xrest+program.two.gain) {
                throw std::logic_error("split-coset report failed its truncated-program enclosure");
            }
            const std::array split{split0.mass, split1.mass, split2.mass};
            const auto best = std::max_element(split.begin(), split.end());
            for (int i = 0; i < 3; ++i) {
                out[29+i] += split[i]/n;
                out[33+i] += split[i]*split[i]/n;
            }
            out[32] += *best/n;
            out[36] += (*best)*(*best)/n;
            out[37+(best-split.begin())] += 1.0/n;
            out[40] += double(split0.cosets)/n;
            out[41] += double(split1.cosets)/n;
            out[42] += double(split2.cosets)/n;
            out[20] += std::chrono::duration<double>(Clock::now()-start).count()/n;
            // The uncut comparison and the saved open reserve count are
            // read after both programs have been selected from rest alone.
            Quotient uncut(g, edges, reached, corners);
            Spectrum base_spectrum(g, r, uncut);
            const double base = base_spectrum.mass(0);
            if (base+1e-12 < xrest) throw std::logic_error("removing reserve increased source mass");
            const std::array stage{base, xrest, xrest+program.one.gain, xrest+program.two.gain};
            for (int i = 0; i < 4; ++i) {
                out[i] += stage[i]/n;
                out[25+i] += stage[i]*stage[i]/n;
            }
            out[4] += program.two.direct/n;
            out[5] += program.two.indirect/n;
            out[6] += program.two.c_total/n;
            out[7] += program.two.c_indirect/n;
            out[8] += double(reserve.size())/n;
            out[9] += double(zero)/n;
            out[10] += double(program.directions)/n;
            out[11] += double(program.largest_group)/n;
            out[12] += double(program.one.bonds)/n;
            out[13] += double(program.two.bonds)/n;
            out[14] += double(program.candidates)/n;
            out[15] += double(program.spans)/n;
            out[16] += (program.two.dimension == 2)/double(n);
            out[17] += program.two.physical_c/double(n);
            out[18] += double(reached.size()-rest.size())/n;
            out[19] += double(program.supportive)/n;
            out[21] += double(program.missing_targets)/n;
            out[22] += (program.two.c_indirect > 0)/double(n);
            out[23] += (program.two.gain > program.one.gain)/double(n);
        }
        out[24] = sampler.past;
        return out;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng;
    int n;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> r;
    std::vector<bool> reserved;
};

void check_formula() {
    for (const auto j : {std::array{0.23, 0.61, 0.0}, std::array{0.8, 0.27, 0.46}}) {
        const std::array h{0.03, 0.07, 0.53};
        const auto result = response({std::tanh(j[0]), std::tanh(j[1]), std::tanh(j[2])}, h);
        double exact = 0, normalizer = 0;
        for (const int a : {-1,1}) for (const int b : {-1,1}) {
            const double w = std::exp(j[0]*a+j[1]*b+j[2]*a*b);
            exact += w*(h[0]*a+h[1]*b+h[2]*a*b);
            normalizer += w;
        }
        if (std::abs(result.gain-exact/normalizer) > 1e-13) {
            throw std::logic_error("two-direction formula disagrees with exact spin enumeration");
        }
    }
    const OnSpan shared{0,0.37,0.29,0.4};
    std::map<int, Coset> cosets{{1, {{0.52,0.22,0.1,0.31}, {}}}, {2, {{0.19,0.0,0.23,0.0}, {}}}};
    const auto probabilities = common_probabilities(shared, cosets, 4);
    double check = 0;
    for (int s = 0; s < 4; ++s) check += probabilities[s]*character(s, 3)*cosets[1].field[s];
    double exact = 0, normalizer = 0;
    for (int s = 0; s < 4; ++s) for (int a : {-1,1}) for (int b : {-1,1}) {
        double energy = 0;
        for (int u = 0; u < 4; ++u) {
            energy += character(s,u)*(shared[u]+a*cosets[1].coupling[u]+b*cosets[2].coupling[u]);
        }
        const double w = std::exp(energy);
        exact += w*character(s,3)*a;
        normalizer += w;
    }
    if (std::abs(check-exact/normalizer) > 1e-13) {
        throw std::logic_error("split-coset formula disagrees with exact four-spin enumeration");
    }
}

} // namespace window_span

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            window_span::check_formula();
            return 0;
        }
        if (argc != 11) throw std::invalid_argument("expected six saved seeds, burn, length, batch, output");
        const Geometry g(16, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[1+i]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[7]), length = std::stoi(argv[8]), n = std::stoi(argv[9]);
        if (burn < 0 || length < 1 || n < 1) throw std::invalid_argument("invalid tape length");
        window_span::Replay replay(g, seeds[4], n);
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

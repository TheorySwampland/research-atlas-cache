#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

using Bits = std::uint64_t;
using Matrix = std::vector<std::vector<double>>;

struct Edge {
    int a, b;
    double j, bonus, p;
};

struct Arm {
    int site;
    double j, p;
};

struct Star {
    std::vector<Arm> arms;
    int copies;
    double mass;
};

struct LocalStar {
    int id;
    std::vector<unsigned> positions;
};

double log_cosh(double v) {
    return std::abs(v) + std::log1p(std::exp(-2 * std::abs(v))) - std::log(2.);
}

struct Message {
    double log_weight = -std::numeric_limits<double>::infinity();
    double magnetization = 0.;
};

Message sum_states(Message a, Message b) {
    if (a.log_weight < b.log_weight) std::swap(a, b);
    if (!std::isfinite(b.log_weight)) return a;
    const double odds = std::exp(b.log_weight - a.log_weight);
    return {a.log_weight + std::log1p(odds),
            a.magnetization + (b.magnetization - a.magnetization) * odds / (1. + odds)};
}

struct Bag {
    int site;
    std::vector<int> vars;
    std::vector<int> children;
    // Child separator assignments for each spin assignment of this bag.
    std::vector<std::vector<unsigned>> projections;
    std::vector<Message> local, up, down;
    std::vector<LocalStar> factors;
    std::vector<double> plus;
};

std::vector<Bag> elimination(std::vector<Bits> adj, int& width) {
    const int n = static_cast<int>(adj.size());
    Bits remaining = n == 64 ? ~Bits{0} : (Bits{1} << n) - 1;
    std::vector<Bag> bags;
    std::vector<int> position(n);
    width = 0;
    while (remaining) {
        std::tuple<int,int,int> best{n*n, n+1, n};
        for (Bits rest = remaining; rest; rest &= rest-1) {
            int v = std::countr_zero(rest);
            Bits nbr = adj[v] & remaining;
            int fill = 0;
            for (Bits s = nbr; s; s &= s-1)
                fill += std::popcount(nbr & ~adj[std::countr_zero(s)]) - 1;
            best = std::min(best, std::tuple{fill, std::popcount(nbr), v});
        }
        const auto [_, degree, v] = best;
        width = std::max(width, degree);
        Bits nbr = adj[v] & remaining;
        Bag b{};
        b.site = v;
        b.vars.push_back(v);
        for (Bits rest = nbr; rest; rest &= rest-1) {
            int w = std::countr_zero(rest);
            b.vars.push_back(w);
            adj[w] |= nbr & ~(Bits{1} << w);
        }
        position[v] = static_cast<int>(bags.size());
        bags.push_back(std::move(b));
        remaining &= ~(Bits{1} << v);
    }
    for (int k = 0; k < n; ++k) {
        int parent = n;
        for (std::size_t p = 1; p < bags[k].vars.size(); ++p)
            parent = std::min(parent, position[bags[k].vars[p]]);
        if (parent != n) bags[parent].children.push_back(k);
    }
    return bags;
}

int spin(unsigned state, unsigned bit) {
    return ((state >> bit) & 1U) ? 1 : -1;
}

std::vector<double> responses(const Matrix& j, const std::vector<double>& mass,
                              const std::vector<Star>& stars, std::vector<Bag>& bags) {
    std::vector<int> pos(j.size());
    for (int i = 0; i < static_cast<int>(bags.size()); ++i) pos[bags[i].site] = i;
    for (int i = 0; i < static_cast<int>(stars.size()); ++i) {
        int k = static_cast<int>(bags.size());
        for (const auto& a : stars[i].arms) k = std::min(k, pos[a.site]);
        auto& b = bags[k];
        LocalStar local{i, {}};
        for (const auto& a : stars[i].arms) {
            auto it = std::find(b.vars.begin(), b.vars.end(), a.site);
            if (it == b.vars.end()) throw std::logic_error("star is not contained in its assigned bag");
            local.positions.push_back(static_cast<unsigned>(it - b.vars.begin()));
        }
        b.factors.push_back(std::move(local));
    }
    for (auto& b : bags) {
        const unsigned states = 1U << b.vars.size();
        b.local.resize(states);
        b.up.resize(states / 2);
        b.down.resize(states / 2, {0., 0.});
        for (int c : b.children) {
            std::vector<unsigned> indices;
            const auto& child = bags[c];
            for (std::size_t p = 1; p < child.vars.size(); ++p) {
                auto it = std::find(b.vars.begin(), b.vars.end(), child.vars[p]);
                if (it == b.vars.end()) throw std::logic_error("separator missing in parent");
                indices.push_back(static_cast<unsigned>(it - b.vars.begin()));
            }
            std::vector<unsigned> table(states);
            for (unsigned s = 0; s < states; ++s)
                for (unsigned p = 0; p < indices.size(); ++p)
                    table[s] |= ((s >> indices[p]) & 1U) << p;
            b.projections.push_back(std::move(table));
        }
        for (unsigned s = 0; s < states; ++s) {
            const int value = spin(s, 0);
            Message m{0., mass[b.site] * value};
            for (unsigned p = 1; p < b.vars.size(); ++p)
                m.log_weight += j[b.site][b.vars[p]] * value * spin(s, p);
            for (const auto& f : b.factors) {
                const auto& star = stars[f.id];
                double field = 0.;
                for (unsigned p = 0; p < f.positions.size(); ++p)
                    field += star.arms[p].j * spin(s, f.positions[p]);
                m.log_weight += star.copies * log_cosh(field);
                m.magnetization += star.mass * std::tanh(field);
            }
            for (std::size_t i = 0; i < b.children.size(); ++i) {
                const auto& child = bags[b.children[i]].up[b.projections[i][s]];
                m.log_weight += child.log_weight;
                m.magnetization += child.magnetization;
            }
            b.local[s] = m;
            b.up[s >> 1] = sum_states(b.up[s >> 1], m);
        }
        b.plus.resize(states / 2);
        for (unsigned t = 0; t < states / 2; ++t)
            b.plus[t] = std::exp(b.local[2*t+1].log_weight - b.up[t].log_weight);
    }
    std::vector<double> result(j.size());
    for (auto it = bags.rbegin(); it != bags.rend(); ++it) {
        auto& b = *it;
        for (int c : b.children)
            std::fill(bags[c].down.begin(), bags[c].down.end(), Message{});
        Message total;
        for (unsigned s = 0; s < b.local.size(); ++s) {
            const double l = b.local[s].log_weight + b.down[s >> 1].log_weight;
            const double m = b.local[s].magnetization + b.down[s >> 1].magnetization;
            total = sum_states(total, {l, spin(s, 0) * m});
            for (std::size_t i = 0; i < b.children.size(); ++i) {
                auto& child = bags[b.children[i]];
                const unsigned state = b.projections[i][s];
                const auto& up = child.up[state];
                child.down[state] = sum_states(child.down[state], {l - up.log_weight, m - up.magnetization});
            }
        }
        result[b.site] = total.magnetization;
    }
    return result;
}

struct Groups {
    std::array<int,64> parent{};
    explicit Groups(int n) { std::iota(parent.begin(), parent.begin()+n, 0); }
    int root(int v) {
        while (parent[v] != v) {
            parent[v] = parent[parent[v]];
            v = parent[v];
        }
        return v;
    }
    void unite(int a, int b) { parent[root(a)] = root(b); }
};

struct DrawStats {
    double excess = 0., excess_sq = 0., sampled_anchor = 0., old_excess = 0., second_increment = 0.;
};

DrawStats sample_max(const std::vector<Bag>& bags, const std::vector<Edge>& edges,
                     const std::vector<Star>& stars, const std::vector<double>& base,
                     const std::vector<double>& response, Bits old, int draws, std::uint64_t seed) {
    DrawStats out;
    if (!draws) return out;
    std::mt19937_64 generator(seed);
    auto uniform = [&] { return (generator() >> 11) * 0x1.0p-53; };
    const int n = static_cast<int>(base.size());
    const int anchor = static_cast<int>(std::max_element(response.begin(), response.end()) - response.begin());
    int old_anchor = std::countr_zero(old);
    for (int i = 0; i < n; ++i)
        if (((old >> i) & 1) && response[i] > response[old_anchor]) old_anchor = i;
    for (int draw = 0; draw < draws; ++draw) {
        std::array<int,64> signs{};
        for (auto it = bags.rbegin(); it != bags.rend(); ++it) {
            unsigned t = 0;
            for (unsigned k = 1; k < it->vars.size(); ++k)
                t |= static_cast<unsigned>(signs[it->vars[k]] > 0) << (k-1);
            signs[it->site] = uniform() < it->plus[t] ? 1 : -1;
        }
        Groups groups(n);
        std::array<double,64> masses{}, totals{};
        std::copy(base.begin(), base.end(), masses.begin());
        for (const auto& e : edges) {
            if (signs[e.a] == signs[e.b] && uniform() < e.p) {
                groups.unite(e.a, e.b);
                masses[e.a] += e.bonus;
            }
        }
        for (const auto& star : stars) {
            double field = 0.;
            for (const auto& a : star.arms) field += a.j * signs[a.site];
            const double p_plus = (1 + std::tanh(field)) * .5;
            for (int copy = 0; copy < star.copies; ++copy) {
                const int sign = uniform() < p_plus ? 1 : -1;
                int first = -1;
                for (const auto& a : star.arms) {
                    if (signs[a.site] != sign || uniform() >= a.p) continue;
                    if (first < 0) first = a.site;
                    else groups.unite(first, a.site);
                }
                if (first >= 0) masses[first] += star.mass / star.copies;
            }
        }
        for (int i = 0; i < n; ++i) totals[groups.root(i)] += masses[i];
        const double best = *std::max_element(totals.begin(), totals.begin()+n);
        const double found = totals[groups.root(anchor)];
        double old_best = 0.;
        for (Bits t = old; t; t &= t-1) old_best = std::max(old_best, totals[groups.root(std::countr_zero(t))]);
        const double excess = best - found;
        out.excess += excess;
        out.excess_sq += excess * excess;
        out.sampled_anchor += found;
        out.old_excess += old_best - totals[groups.root(old_anchor)];
        const double offset = best - response[anchor];
        out.second_increment += offset * offset + 2 * response[anchor] * excess;
    }
    return out;
}

double log_partition(const std::vector<Bag>& bags) {
    double total = 0.;
    for (const auto& b : bags)
        if (b.vars.size() == 1) total += b.up[0].log_weight;
    return total;
}

double maximum(const std::vector<double>& x) { return *std::max_element(x.begin(), x.end()); }

// Unnormalized anchored responses restricted to the event that the specified
// effective bonds are closed. Closing a bond also removes its open-state bonus.
std::vector<double> closed_responses(const Matrix& j, const std::vector<Bag>& layout,
                                     const std::vector<double>& mass, const std::vector<Star>& stars,
                                     const std::vector<Edge>& edges, const std::vector<int>& omitted,
                                     double log_z) {
    Matrix active = j;
    auto m = mass;
    double removed = 0.;
    for (int id : omitted) {
        const auto& e = edges[id];
        active[e.a][e.b] -= e.j;
        active[e.b][e.a] -= e.j;
        m[e.a] -= e.p * e.bonus / 2;
        m[e.b] -= e.p * e.bonus / 2;
        removed += e.j;
    }
    // The original decomposition remains valid when bonds are cut.
    auto bags = layout;
    auto value = responses(active, m, stars, bags);
    const double prob = std::exp(std::min(0., log_partition(bags) - log_z - removed));
    for (double& x : value) x *= prob;
    return value;
}

std::pair<double,double> query_scores(const Matrix& j, const std::vector<Bag>& layout,
                                      const std::vector<double>& mass, const std::vector<Star>& stars,
                                      const std::vector<Edge>& edges, const std::vector<double>& full,
                                      double log_z) {
    double one = maximum(full);
    std::vector<std::pair<double,int>> ranks;
    std::vector<std::vector<double>> closed;
    for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
        auto sub = closed_responses(j, layout, mass, stars, edges, {i}, log_z);
        double yes = 0.;
        for (std::size_t a = 0; a < full.size(); ++a) yes = std::max(yes, full[a] - sub[a]);
        double score = maximum(sub) + yes;
        ranks.emplace_back(-score, i);
        one = std::max(one, score);
        closed.push_back(std::move(sub));
    }
    std::sort(ranks.begin(), ranks.end());
    const int limit = std::min<int>(ranks.size(), 5);
    double two = one;
    for (int s = 0; s < limit; ++s)
        for (int t = 0; t < s; ++t) {
            const int i = ranks[s].second, k = ranks[t].second;
            auto both = closed_responses(j, layout, mass, stars, edges, {i,k}, log_z);
            std::array<double,4> best{};
            for (std::size_t v = 0; v < full.size(); ++v) {
                best[0] = std::max(best[0], both[v]);
                best[1] = std::max(best[1], closed[i][v] - both[v]);
                best[2] = std::max(best[2], closed[k][v] - both[v]);
                best[3] = std::max(best[3], full[v] - closed[i][v] - closed[k][v] + both[v]);
            }
            two = std::max(two, std::accumulate(best.begin(), best.end(), 0.));
        }
    return {one,two};
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout << std::setprecision(17);
    int n, links, count, draws, queries;
    std::uint64_t seed, old;
    while (std::cin >> n >> links >> count >> draws >> seed >> old >> queries) {
        if (n <= 0 || n > 64 || links < 0 || count < 0 || draws < 0 || !old || (n < 64 && (old >> n))) return 1;
        std::vector<double> base(n);
        Matrix coupling(n, std::vector<double>(n));
        std::vector<Bits> adj(n);
        std::vector<Edge> edges;
        std::vector<Star> stars;
        for (double& value : base)
            if (!(std::cin >> value) || value < 0 || !std::isfinite(value)) return 1;
        std::vector<double> mass = base;
        for (int i = 0; i < links; ++i) {
            int a, b;
            double j, d;
            if (!(std::cin >> a >> b >> j >> d) || a < 0 || a >= n || b < 0 || b >= n || a == b
                || j <= 0 || d < 0 || !std::isfinite(j) || !std::isfinite(d)) return 1;
            coupling[a][b] += j;
            coupling[b][a] += j;
            adj[a] |= Bits{1} << b;
            adj[b] |= Bits{1} << a;
            const double p = -std::expm1(-2*j);
            mass[a] += p*d*.5;
            mass[b] += p*d*.5;
            edges.push_back({a,b,j,d,p});
        }
        for (int i = 0; i < count; ++i) {
            int k, copies;
            double wt;
            if (!(std::cin >> k >> copies >> wt) || k <= 0 || k > n || copies <= 0 || wt < 0 || !std::isfinite(wt)) return 1;
            Star star{{}, copies, wt};
            Bits seen = 0;
            for (int t = 0; t < k; ++t) {
                int v;
                double j;
                if (!(std::cin >> v >> j) || v < 0 || v >= n || j <= 0 || !std::isfinite(j)
                    || (seen & (Bits{1} << v))) return 1;
                seen |= Bits{1} << v;
                star.arms.push_back({v, j, -std::expm1(-2*j)});
            }
            for (const auto& a : star.arms) adj[a.site] |= seen & ~(Bits{1} << a.site);
            stars.push_back(std::move(star));
        }
        int width;
        const auto layout = elimination(adj, width);
        if (width > 18) {
            std::cout << width << '\n';
            continue;
        }
        auto bags = layout;
        auto values = responses(coupling, mass, stars, bags);
        auto stats = sample_max(bags, edges, stars, base, values, old, draws, seed);
        const auto bounds = queries ? query_scores(coupling, layout, mass, stars, edges, values, log_partition(bags))
                                    : std::pair{maximum(values),maximum(values)};
        std::cout << width;
        for (double value : values) std::cout << ' ' << value;
        std::cout << ' ' << stats.excess << ' ' << stats.excess_sq << ' ' << stats.sampled_anchor
                  << ' ' << stats.old_excess << ' ' << stats.second_increment
                  << ' ' << bounds.first << ' ' << bounds.second << '\n';
    }
    return std::cin.eof() ? 0 : 1;
}

#include "seed-bridge-observer.hpp"
#include <iomanip>

namespace {

struct Contact {
    int vertex, count;
};

double equivalent_series(double x, double y) {
    // Half the log-cosh difference, with the dominant linear terms already cancelled.
    return std::min(x, y) +
           .5 * (std::log1p(std::exp(-2 * (x + y))) - std::log1p(std::exp(-2 * std::abs(x - y))));
}

double log_survival_cost(double j, double c) {
    if (c == 0)
        return 0;
    const double loss = std::tanh(j) * (-std::expm1(-2 * c));
    if (loss < .5)
        return -std::log1p(-loss);
    const double adjustment = std::log1p(std::exp(-2 * j));
    const double closed = std::log(2.) - 2 * j - adjustment;
    const double opened = std::log(-std::expm1(-2 * j)) - adjustment - 2 * c;
    return -(std::max(closed, opened) + std::log1p(std::exp(-std::abs(closed - opened))));
}

class GeometryRecord : public BridgeRecord {
    std::vector<std::pair<int, int>> physical;
    std::vector<std::vector<Contact>> graph;
    std::vector<int> dense, incidence, bare_mass;
    std::vector<std::array<double, 2>> share;
    const std::array<double, 2> temperatures{beta, std::atanh(.2)};

  public:
    explicit GeometryRecord(int side) : BridgeRecord(side), dense(volume, -1) {
        const std::array<int, 3> strides{area, L, 1};
        for (int d = 0; d < 3; ++d)
            for (int plane = 1; plane < 4; ++plane)
                for (int i = 0; i < L; ++i)
                    for (int j = 0; j < L; ++j) {
                        std::array<int, 3> xyz{};
                        xyz[d] = plane * s - 1;
                        xyz[(d + 1) % 3] = i;
                        xyz[(d + 2) % 3] = j;
                        const int v = xyz[0] * area + xyz[1] * L + xyz[2];
                        physical.emplace_back(v, v + strides[d]);
                    }
    }

    void prepare(Forest &f) {
        freeze(f);
        graph.clear();
        bare_mass.clear();
        std::fill(dense.begin(), dense.end(), -1);
        auto vertex = [&](int root) {
            if (dense[root] < 0) {
                dense[root] = static_cast<int>(graph.size());
                graph.emplace_back();
                bare_mass.push_back(f.mass(root));
            }
            return dense[root];
        };
        for (const auto &labels : reps)
            for (int v : labels)
                vertex(leaf_root[v]);
        std::vector<std::pair<int, int>> pairs;
        pairs.reserve(physical.size());
        for (const auto &[v, w] : physical) {
            const int x = vertex(leaf_root[v]), y = vertex(leaf_root[w]);
            if (x == y)
                throw std::logic_error("leaf partition crossed an unopened seam");
            pairs.emplace_back(std::min(x, y), std::max(x, y));
        }
        std::sort(pairs.begin(), pairs.end());
        std::size_t i = 0;
        while (i < pairs.size()) {
            std::size_t last = i + 1;
            while (last < pairs.size() && pairs[last] == pairs[i])
                ++last;
            const auto [x, y] = pairs[i];
            const int count = static_cast<int>(last - i);
            graph[x].push_back({y, count});
            graph[y].push_back({x, count});
            i = last;
        }
        incidence.assign(graph.size(), 0);
        share.resize(graph.size());
    }

    std::pair<int, std::array<double, 2>> direction(int a, int b) {
        for (const auto &arm : graph[a]) {
            if (arm.vertex == b)
                continue;
            incidence[arm.vertex] = arm.count;
            share[arm.vertex] = {0., 0.};
        }
        int middle_bundles = 0;
        for (const auto &last : graph[b]) {
            const int v = last.vertex;
            if (v == a)
                continue;
            if (incidence[v])
                throw std::logic_error("terminal neighborhoods are not disjoint");
            int lambda = 0;
            for (const auto &link : graph[v])
                if (incidence[link.vertex]) {
                    lambda += link.count;
                    ++middle_bundles;
                }
            if (!lambda)
                continue;
            std::array<double, 2> unit{};
            for (int t = 0; t < 2; ++t)
                unit[t] = equivalent_series(temperatures[t] * lambda, temperatures[t] * last.count) / lambda;
            for (const auto &link : graph[v])
                if (incidence[link.vertex])
                    for (int t = 0; t < 2; ++t)
                        share[link.vertex][t] += link.count * unit[t];
        }
        std::array<double, 2> total{};
        for (const auto &arm : graph[a]) {
            if (arm.vertex == b)
                continue;
            for (int t = 0; t < 2; ++t)
                total[t] += log_survival_cost(temperatures[t] * arm.count, share[arm.vertex][t]);
            incidence[arm.vertex] = 0;
        }
        return {middle_bundles, total};
    }

    int short_mass(Forest &f) {
        std::vector<std::vector<int>> edges(graph.size());
        std::sort(opened.begin(), opened.end());
        opened.erase(std::unique(opened.begin(), opened.end()), opened.end());
        for (const auto &[u, v] : opened) {
            const int x = dense[u], y = dense[v];
            if (x < 0 || y < 0)
                throw std::logic_error("observed open edge lacks geometric endpoint");
            edges[x].push_back(y);
            edges[y].push_back(x);
        }
        std::vector<int> seen(graph.size(), -1), queue;
        int best = 0;
        for (int q = 0; q < 64; ++q) {
            const int site = reps[q][0], source = dense[leaf_root[site]];
            seen[source] = q;
            queue.clear();
            queue.push_back(source);
            int received = bare_mass[source];
            std::size_t begin = 0;
            for (int depth = 0; depth < 3; ++depth) {
                const auto end = queue.size();
                for (; begin < end; ++begin) {
                    for (int v : edges[queue[begin]]) {
                        if (seen[v] == q)
                            continue;
                        seen[v] = q;
                        queue.push_back(v);
                        received += bare_mass[v];
                    }
                }
            }
            if (received > f.mass(f.root(site)))
                throw std::logic_error("short BFS exceeded its original FK cluster");
            best = std::max(best, received);
        }
        return best;
    }

    void output(Forest &f, int sample) {
        std::cout << "A," << sample << ',' << short_mass(f);
        f.write(std::cout);
        for (int q = 0; q < 64; ++q)
            std::cout << ',' << mass[q] << ',' << reps[q][0];
        std::cout << '\n';
        const std::array<int, 3> step{16, 4, 1};
        for (int d = 0; d < 3; ++d)
            for (int q = 0; q < 64; ++q) {
                if ((q / step[d]) % 4 != 1)
                    continue;
                const int other = q + step[d], left = reps[q][0], right = reps[other][d + 1];
                const int a = dense[leaf_root[left]], b = dense[leaf_root[right]];
                int direct = 0;
                for (const auto &arm : graph[a])
                    if (arm.vertex == b)
                        direct = arm.count;
                const auto [routes, ab] = direction(a, b);
                const auto [reverse_routes, ba] = direction(b, a);
                if (routes != reverse_routes)
                    throw std::logic_error("asymmetric three-bundle geometry");
                std::cout << "P," << sample << ',' << d << ',' << q << ',' << other << ',' << mass[q] << ','
                          << mass[other] << ',' << f.root(left) << ',' << f.root(right) << ','
                          << (leaf_root[right] != leaf_root[reps[other][0]]) << ',' << direct << ','
                          << routes;
                for (int t = 0; t < 2; ++t) {
                    const double j = temperatures[t] * direct, base = std::tanh(j);
                    const double lower = std::tanh(j + .5 * std::max(ab[t], ba[t]));
                    if (!(ab[t] >= 0 && ba[t] >= 0 && lower >= base && lower <= 1))
                        throw std::logic_error("invalid three-bundle lower bound");
                    std::cout << ',' << ab[t] << ',' << ba[t] << ',' << base << ',' << lower;
                }
                std::cout << '\n';
            }
    }
};
} // namespace

int main(int argc, char **argv) {
    if (argc != 5)
        return 1;
    const int L = std::stoi(argv[1]), burn = std::stoi(argv[3]), frames = std::stoi(argv[4]);
    Chain chain(L, std::stoull(argv[2]), true, true);
    for (int i = 0; i < burn; ++i)
        chain.sweep();
    GeometryRecord report(L);
    int frame = 0;
    chain.bridge_freeze = [&](Forest &f) { report.prepare(f); };
    chain.bridge_open = [&](int a, int b, bool outer) { report.add(a, b, outer); };
    chain.bridge_finish = [&](Forest &f) { report.output(f, frame); };
    std::cout << std::setprecision(17);
    for (; frame < frames; ++frame)
        chain.sweep();
}

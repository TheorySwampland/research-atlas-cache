#include "seed-bridge-observer.hpp"
#include <iomanip>
#include <tuple>
#include <unordered_set>

namespace {

struct Bundle {
    int a, b, count;
    bool open;
    bool queried = false;

    int other(int v) const { return a == v ? b : a; }
};

#include "frontier-stopped-diagonal.hpp"
#include "frontier-stopped-cut.hpp"
#include "frontier-stopped-tree.hpp"
#include "frontier-stopped-outlet.hpp"

double log_cosh_offset(double x) { return std::log1p(std::exp(-2 * x)) - std::log(2.); }
#include "frontier-stopped-plane.hpp"
#include "frontier-stopped-bypass.hpp"
#include "frontier-stopped-cycle.hpp"
#include "frontier-stopped-face.hpp"
#include "frontier-stopped-face-hist.hpp"
#include "frontier-stopped-face-dyadic.hpp"
#include "frontier-stopped-face-stages.hpp"


double log_sinh_sq(double x) { return 2 * (x - std::log(2.) + std::log(-std::expm1(-2 * x))); }

double add_log(double a, double b) { return std::max(a, b) + std::log1p(std::exp(-std::abs(a - b))); }

double logistic(double x) {
    if (x < 0) {
        const double y = std::exp(x);
        return y / (1 + y);
    }
    return 1 / (1 + std::exp(-x));
}

struct FeedbackComponent {
    int exits = 0;
    double direct = 0, weight = 0, pair_gain = 0, log_scale = 0;
    double log_s = -std::numeric_limits<double>::infinity();

    void add(int mass, double j, double j_aux, double t) {
        ++exits;
        direct += mass * t;
        weight += mass * t * t;
        log_scale += log_cosh_offset(j);
        log_s = add_log(log_s, log_sinh_sq(j_aux));
    }
};

struct FeedbackGroup {
    int components = 0;
    double gain = 0, weighted_gain = 0, projection_gain = 0;
};

class StoppedRecord : public BridgeRecord {
    std::vector<std::pair<int, int>> seam;
    std::vector<int> dense, bare_mass, seam_root;
    std::array<int, 64> source{};
    bool feedback, diagonal_windows, plane_response, cut_response, tree_response, outlet_response, bypass_response;
    bool cycle_response, face_response, face_maximum, face_hist_response, face_dyadic_response;
    bool face_thick_response, face_stages_response;
    FaceHistogram face_histogram;

    static std::pair<int, int> pair(int a, int b) { return {std::min(a, b), std::max(a, b)}; }

  public:
    StoppedRecord(int side, const std::string &mode)
        : BridgeRecord(side), dense(volume, -1), feedback(mode == "--feedback"),
          diagonal_windows(mode == "--diagonal"), plane_response(mode == "--plane"),
          cut_response(mode == "--cut"), tree_response(mode == "--tree"),
          outlet_response(mode == "--outlet"), bypass_response(mode == "--bypass"),
          cycle_response(mode == "--cycle"), face_response(mode == "--face" || mode == "--face-maximum"),
          face_maximum(mode == "--face-maximum"),
          face_hist_response(mode == "--face-hist"), face_dyadic_response(mode == "--face-dyadic"),
          face_thick_response(mode == "--face-thick"), face_stages_response(mode == "--face-stages") {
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
                        seam.emplace_back(v, v + strides[d]);
                    }
    }

    void prepare(Forest &f) {
        freeze(f);
        if (face_hist_response)
            face_histogram.clear();
        std::fill(dense.begin(), dense.end(), -1);
        bare_mass.clear();
        seam_root.clear();
        auto vertex = [&](int site) {
            const int root = leaf_root[site];
            if (dense[root] < 0) {
                dense[root] = static_cast<int>(bare_mass.size());
                bare_mass.push_back(f.mass(root));
                if (diagonal_windows || plane_response || cut_response || tree_response || outlet_response ||
                    bypass_response || cycle_response || face_response || face_hist_response || face_dyadic_response ||
                    face_thick_response || face_stages_response)
                    seam_root.push_back(root);
            }
            return dense[root];
        };
        for (int q = 0; q < 64; ++q)
            source[q] = vertex(reps[q][0]);
        for (const auto &[a, b] : seam) {
            vertex(a);
            vertex(b);
        }
    }

    void add(int a, int b, bool outer) {
        BridgeRecord::add(a, b, outer);
        if (face_hist_response && outer)
            face_histogram.opened(a, b, L);
    }

    void finish(Forest &f, int frame) {
        std::vector<std::pair<int, int>> contacts;
        contacts.reserve(seam.size());
        for (const auto &[a, b] : seam)
            contacts.push_back(pair(leaf_root[a], leaf_root[b]));
        std::sort(contacts.begin(), contacts.end());
        std::sort(opened.begin(), opened.end());
        std::size_t actual = 0;
        const int n = static_cast<int>(bare_mass.size());
        std::vector<Bundle> edges;
        std::vector<std::vector<int>> adjacency(n);
        for (std::size_t i = 0; i < contacts.size();) {
            const auto [u, v] = contacts[i];
            std::size_t next = i + 1;
            while (next < contacts.size() && contacts[next] == contacts[i])
                ++next;
            const std::size_t before = actual;
            while (actual < opened.size() && opened[actual] == contacts[i])
                ++actual;
            if (u == v || actual - before > next - i)
                throw std::logic_error("invalid seam bundle");
            const int a = dense[u], b = dense[v];
            adjacency[a].push_back(static_cast<int>(edges.size()));
            adjacency[b].push_back(static_cast<int>(edges.size()));
            edges.push_back({a, b, static_cast<int>(next - i), actual > before});
            i = next;
        }
        if (actual != opened.size())
            throw std::logic_error("open seam key absent from potential geometry");

        // Search the original leaf graph each time. The union records the common transcript.
        Forest known(n);
        known.reset();
        std::vector<int> seen(n, -1), queue;
        int best = 0, choice = -1, queried = 0, queried_open = 0, queried_keys = 0;
        for (int q = 0; q < 64; ++q) {
            const int start = source[q];
            queue.assign(1, start);
            seen[start] = q;
            int ball_mass = bare_mass[start];
            std::size_t first = 0;
            for (int depth = 0; depth < 3; ++depth) {
                const std::size_t end = queue.size();
                for (; first < end; ++first) {
                    const int u = queue[first];
                    for (const int id : adjacency[u]) {
                        auto &e = edges[id];
                        if (!e.queried) {
                            e.queried = true;
                            ++queried;
                            queried_keys += e.count;
                            if (e.open) {
                                known.join(e.a, e.b);
                                ++queried_open;
                            }
                        }
                        const int v = e.other(u);
                        if (e.open && seen[v] != q) {
                            queue.push_back(v);
                            seen[v] = q;
                            ball_mass += bare_mass[v];
                        }
                    }
                }
            }
            if (ball_mass > best) {
                best = ball_mass;
                choice = q;
            }
        }

        const int root = known.root(source[choice]);
        std::array<TreeMass, 3> tree_report{};
        OutletRead outlet_report;
        BypassPlan bypass_plan;
        CycleRead cycle_report;
        FaceRead face_report;
        if (tree_response || outlet_response || bypass_response || cycle_response || face_response) {
            std::vector<ReportEdge> remaining;
            for (const auto &e : edges)
                if (!e.queried)
                    remaining.push_back({e.a, e.b, e.count});
            if (tree_response)
                tree_report = tree_prices(known, root, remaining, seam_root, bare_mass, choice, L);
            else if (outlet_response)
                outlet_report = outlet_prices(known, root, remaining, seam_root, bare_mass, choice, L);
            else if (bypass_response)
                bypass_plan = plan_bypasses(known, root, remaining, seam_root, bare_mass, choice, L);
            else if (cycle_response)
                cycle_report = cycle_prices(known, root, remaining, seam_root, bare_mass, choice, L);
            else
                face_report = face_window_read(known, f, remaining, seam_root, leaf_root, dense, bare_mass, L,
                                               face_maximum);
        }
        // The root arms survive this reveal, including those that happen to be open.
        Forest passive = known;
        std::vector<int> outlet(n, 0);
        for (const auto &e : edges) {
            if (e.queried)
                continue;
            const int a = known.root(e.a), b = known.root(e.b);
            if ((a == root) != (b == root))
                outlet[a == root ? b : a] += e.count;
            else if (a != root && e.open)
                passive.join(a, b);
        }
        std::vector<int> known_mass(n, 0), passive_mass(n, 0);
        for (int v = 0; v < n; ++v) {
            known_mass[known.root(v)] += bare_mass[v];
            passive_mass[passive.root(v)] += bare_mass[v];
        }
        const int m0 = known_mass[root];
        if (passive_mass[passive.root(root)] != m0)
            throw std::logic_error("passive reveal exposed a root arm");

        std::vector<int> final_count(n, 0);
        // Only the reconstruction audit can look at the realized root arms.
        std::vector<bool> final_open(n, false);
        for (const auto &e : edges) {
            if (e.queried || !e.open)
                continue;
            const int a = known.root(e.a), b = known.root(e.b);
            if ((a == root) != (b == root))
                final_open[passive.root(a == root ? b : a)] = true;
        }
        const double auxiliary = std::atanh(.2);
        double direct = m0, diagonal_sq = 0;
        std::vector<FeedbackComponent> components(feedback ? n : 0);
        int exits = 0, keys = 0;
        for (int v = 0; v < n; ++v) {
            if (!outlet[v])
                continue;
            const double j_aux = auxiliary * outlet[v], t = std::tanh(j_aux);
            const double charge = known_mass[v] * t;
            direct += charge;
            diagonal_sq += charge * charge;
            const int c = passive.root(v);
            final_count[c] += outlet[v];
            if (feedback)
                components[c].add(known_mass[v], beta * outlet[v], j_aux, t);
            ++exits;
            keys += outlet[v];
        }
        if (feedback)
            for (int v = 0; v < n; ++v) {
                if (!outlet[v])
                    continue;
                const int c = passive.root(v);
                const double t = std::tanh(auxiliary * outlet[v]), weight = known_mass[v] * t * t;
                auto &part = components[c];
                part.pair_gain += weight * (2 * (passive_mass[c] - known_mass[v]) - (part.weight - weight));
            }
        double star_aux = m0, star_native = m0;
        double weighted_gain = 0, projection_gain = 0, upper_sq = 0;
        std::vector<FeedbackGroup> groups(feedback ? exits + 1 : 0);
        int final_exits = 0, reconstructed = m0;
        for (int v = 0; v < n; ++v) {
            if (!final_count[v])
                continue;
            const double charge = passive_mass[v] * std::tanh(auxiliary * final_count[v]);
            star_aux += charge;
            star_native += passive_mass[v] * std::tanh(beta * final_count[v]);
            if (feedback) {
                const auto &part = components[v];
                // The linear terms cancel because the couplings add when the component contracts.
                const double log_weight = part.log_scale - log_cosh_offset(beta * final_count[v]);
                const double weight = part.exits == 1 ? 1. : std::exp(std::min(0., log_weight));
                const double gain = charge - part.direct;
                if (gain < -1e-8 || part.pair_gain < -1e-8 || log_weight > 1e-8)
                    throw std::logic_error("passive feedback sign mismatch");
                weighted_gain += weight * gain;
                projection_gain += weight * part.pair_gain;
                upper_sq += static_cast<double>(passive_mass[v]) * passive_mass[v] * logistic(part.log_s);
                auto &group = groups[part.exits];
                ++group.components;
                group.gain += gain;
                group.weighted_gain += weight * gain;
                group.projection_gain += weight * part.pair_gain;
            }
            if (final_open[v])
                reconstructed += passive_mass[v];
            ++final_exits;
        }
        const int site = reps[choice][0], selected = f.mass(f.root(site));
        const double diagonal = m0 + std::sqrt(diagonal_sq);
        constexpr double tolerance = 1e-6;
        if (best > m0 || m0 > selected || selected != reconstructed || diagonal > direct + tolerance ||
            direct > star_aux + tolerance || star_aux > star_native + tolerance)
            throw std::logic_error("inconsistent stopped root or star");

        std::cout << frame << ',' << choice << ',' << site << ',' << best << ',' << m0 << ',' << selected
                  << ',' << queried << ',' << queried_open << ',' << queried_keys << ',' << exits << ','
                  << keys << ',' << final_exits << ',' << diagonal << ',' << direct << ',' << star_aux << ','
                  << star_native << ',' << root_open;
        f.write(std::cout);
        for (int q = 0; q < 64; ++q)
            std::cout << ',' << mass[q] << ',' << reps[q][0];
        if (feedback) {
            std::cout << ',' << m0 + std::sqrt(diagonal_sq + projection_gain) << ',' << direct + weighted_gain
                      << ',' << upper_sq;
            for (int k = 1; k <= exits; ++k) {
                const auto &group = groups[k];
                if (group.components)
                    std::cout << ',' << k << ',' << group.components << ',' << group.gain << ','
                              << group.weighted_gain << ',' << group.projection_gain;
            }
        }
        if (diagonal_windows)
            write_diagonal(std::cout, f, known, root, edges, seam_root, leaf_root, dense, source, L);
        if (plane_response)
            write_plane(std::cout, f, known, passive, root, edges, seam_root, bare_mass, outlet,
                        final_count, final_open, choice, L);
        if (cut_response)
            write_cut_prices(std::cout, known, root, edges, seam_root, bare_mass, outlet, choice, L);
        if (tree_response)
            for (const auto &row : tree_report)
                row.write(std::cout);
        if (outlet_response)
            outlet_report.write(std::cout);
        if (bypass_response)
            write_bypass(std::cout, bypass_plan, known, passive, root, edges, outlet, final_count);
        if (cycle_response)
            cycle_report.write(std::cout);
        if (face_response)
            face_report.write(std::cout);
        if (face_hist_response)
            face_histogram.write(std::cout, f, seam_root, dense, bare_mass, L, root_open);
        if (face_dyadic_response)
            for (const auto &level : face_dyadic_read(f, seam_root, dense, bare_mass, L))
                level.write(std::cout);
        if (face_thick_response) {
            std::vector<FaceThickLevel> levels;
            face_dyadic_read(f, seam_root, dense, bare_mass, L, &levels);
            for (const auto &level : levels)
                level.write(std::cout);
        }
        if (face_stages_response)
            write_face_stages(std::cout, known, f, edges, adjacency, seam_root, leaf_root, dense, source, L);
        std::cout << std::endl;
    }
};
} // namespace

int main(int argc, char **argv) {
    if (argc < 5 || argc > 6)
        return 1;
    const std::string mode = argc == 6 ? argv[5] : "";
    if (!mode.empty() && mode != "--feedback" && mode != "--diagonal" && mode != "--plane" &&
        mode != "--cut" && mode != "--tree" && mode != "--outlet" && mode != "--bypass" && mode != "--cycle" &&
        mode != "--face" && mode != "--face-maximum" && mode != "--face-hist" && mode != "--face-dyadic" &&
        mode != "--face-thick" && mode != "--face-stages")
        return 1;
    const int L = std::stoi(argv[1]), burn = std::stoi(argv[3]), frames = std::stoi(argv[4]);
    Chain chain(L, std::stoull(argv[2]), true, true);
    for (int i = 0; i < burn; ++i)
        chain.sweep();
    StoppedRecord report(L, mode);
    int frame = 0;
    chain.bridge_freeze = [&](Forest &f) { report.prepare(f); };
    chain.bridge_open = [&](int a, int b, bool outer) { report.add(a, b, outer); };
    chain.bridge_finish = [&](Forest &f) { report.finish(f, frame); };
    std::cout << std::setprecision(17);
    for (; frame < frames; ++frame)
        chain.sweep();
}

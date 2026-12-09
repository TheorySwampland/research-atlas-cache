// The driver adds a single read-only mask accessor to a temporary copy of the old reader.
#define OVERLAP_COLLAR_NO_MAIN
#include "passive-collar.hpp"
#include <iomanip>

namespace passive {

struct Cut {
    int left, right;
    bool open;
};

struct Targets {
    std::vector<Mass> degree;
    int reached = -1; // Root in the actual completed quotient.
};

class Section {
  public:
    Section(const collar::Replay &replay, int L, int axis)
        : w(L / 4), axis(axis), core(w * w * w, -1) {
        const int C = L / 2, p = 3 * w / 2, low = (C - p) / 2;
        const int steps[]{p * p, p, 1};
        const auto &mask = replay.open_mask();
        Forest forest(p * p * p);
        for (int x = 0; x < p; ++x)
            for (int y = 0; y < p; ++y)
                for (int z = 0; z < p; ++z) {
                    const int xy[]{x, y, z};
                    const int site = index(x, y, z, p);
                    const auto open = mask[index(x + low, y + low, z + low, C)];
                    for (int d = 0; d < 3; ++d)
                        if (xy[d] + 1 < p && !(d == axis && xy[d] + 1 == w) && (open & (1 << d)))
                            forest.join(site, site + steps[d]);
                }
        std::unordered_map<int, int> compact;
        for (int x = 0; x < p; ++x)
            for (int y = 0; y < p; ++y)
                for (int z = 0; z < p; ++z) {
                    const int xy[]{x, y, z};
                    if (xy[axis] != w - 1)
                        continue;
                    const int site = index(x, y, z, p);
                    auto id = [&](int q) {
                        return compact.try_emplace(forest.root(q), compact.size()).first->second;
                    };
                    const int a = id(site), b = id(site + steps[axis]);
                    const auto open = mask[index(x + low, y + low, z + low, C)];
                    cuts.push_back({a, b, bool(open & (1 << axis))});
                }
        nodes = compact.size();
        if (cuts.size() != static_cast<std::size_t>(p * p))
            throw std::logic_error("wrong cut area");
        for (int x = 0; x < w; ++x)
            for (int y = 0; y < w; ++y)
                for (int z = 0; z < w; ++z) {
                    const int root = forest.root(index(x + w / 4, y + w / 4, z + w / 4, p));
                    if (auto it = compact.find(root); it != compact.end())
                        core[index(x, y, z, w)] = it->second;
                }
        Forest completed(nodes);
        for (const auto &e : cuts)
            if (e.open)
                completed.join(e.left, e.right);
        full.resize(nodes);
        for (int i = 0; i < nodes; ++i)
            full[i] = completed.root(i);
    }

    Targets read(int representative) const {
        const int root = core.at(representative);
        Targets result;
        result.degree.resize(nodes);
        if (root < 0)
            return result;
        Forest forest(nodes);
        for (const auto &e : cuts)
            if (e.left != root && e.open)
                forest.join(e.left, e.right);
        std::vector<Mass> degree(nodes, 0);
        for (const auto &e : cuts)
            if (e.left == root)
                ++degree[forest.root(e.right)];
        if (degree[forest.root(root)] != 0)
            throw std::logic_error("root remains linked after deleting its cut edges");
        for (int i = 0; i < nodes; ++i)
            result.degree[i] = degree[forest.root(i)];
        result.reached = full[root];
        return result;
    }

    std::pair<Mass, bool> lookup(int site, const Targets &targets) const {
        int i = core.at(site);
        if (i < 0)
            return {0, false};
        return {targets.degree[i], full[i] == targets.reached};
    }

    bool target(int site) const {
        const int coord = axis == 0 ? site / (w * w) : axis == 1 ? (site / w) % w : site % w;
        return coord >= 3 * w / 4;
    }

  private:
    int w, axis, nodes = 0;
    std::vector<int> core, full;
    std::vector<Cut> cuts;
};

void analyze(int L, int frames, double beta, double weight_beta, const char *path, char **paths) {
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    for (int i = 0; i < chains; ++i)
        replicas.emplace_back(L, paths[2 * i], paths[2 * i + 1]);
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    const int w = L / 4, p = 3 * w / 2, V = w * w * w;
    std::vector<double> lower(p * p + 1), upper(p * p + 1);
    for (int n = 0; n <= p * p; ++n) {
        lower[n] = std::tanh(weight_beta * n);
        upper[n] = -std::expm1(-2 * weight_beta * n);
    }
    std::ofstream out(path);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17)
        << "sample,left,right,w,axis,x,rep,actual,target,lower,upper,target_sites,d1sum,d2sum\n";
    for (int f = 0; f < frames; ++f) {
        for (auto &r : replicas) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing frozen ES seed");
            r.take(seed, cutoff);
        }
        for (int d = 0; d < 3; ++d) {
            std::vector<Section> sections;
            sections.reserve(chains);
            for (const auto &r : replicas)
                sections.emplace_back(r, L, d);
            for (int a = 0; a < chains; ++a)
                for (int b = a + 1; b < chains; ++b) {
                    Mass x, expected;
                    int rep;
                    if (!(std::cin >> x >> rep >> expected))
                        throw std::logic_error("missing archived source seed");
                    const auto left = sections[a].read(rep), right = sections[b].read(rep);
                    Mass actual = 0, common = 0, d1sum = 0, d2sum = 0;
                    double low = 0, high = 0;
                    for (int site = 0; site < V; ++site) {
                        if (!sections[a].target(site))
                            continue;
                        const auto [n, aa] = sections[a].lookup(site, left);
                        const auto [m, bb] = sections[b].lookup(site, right);
                        if ((aa && n == 0) || (bb && m == 0))
                            throw std::logic_error("actual site absent from passive target set");
                        actual += aa && bb;
                        if (n && m) {
                            ++common;
                            d1sum += n;
                            d2sum += m;
                            low += lower.at(n) * lower.at(m);
                            high += upper.at(n) * upper.at(m);
                        }
                    }
                    if (actual != expected || actual > common || low > high + 1e-8 ||
                        high > common + 1e-8)
                        throw std::logic_error(
                            "completed mass differs or passive target weights invalid");
                    out << f << ',' << a << ',' << b << ',' << w << ',' << d << ',' << x << ','
                        << rep << ',' << x * actual << ',' << x * common << ',' << x * low << ','
                        << x * high << ',' << common << ',' << d1sum << ',' << d2sum << '\n';
                }
        }
    }
}
} // namespace passive

int main(int argc, char **argv) {
    try {
        if (argc != 14)
            throw std::invalid_argument(
                "expected L, frames, beta, weight beta, output and four spin/label paths");
        passive::analyze(std::stoi(argv[1]), std::stoi(argv[2]), std::stod(argv[3]),
                         std::stod(argv[4]), argv[5], argv + 6);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

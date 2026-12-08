#define OVERLAP_COLLAR_NO_MAIN
#include "overlap-collar.cpp"

#include <bit>

namespace balance {
constexpr std::array<int,3> fragment_caps{1,2,4};
constexpr std::array<const char*,2> selected_modes{"oracle","fixed"};
constexpr std::array<const char*,13> component_names{
    "y2","cross_face","cross_edge","cross_corner","one_face","one_edge","one_corner",
    "reassembly","selection_loss","one_square","one_active","one_nonwinner","one_nonwinner_mass"
};

struct ChildFragments {
    std::array<std::vector<Candidate>,8> cells;
    Leaders leaders{};
    Mass squares = 0, baseline = 0;

    ChildFragments(const collar::Geometry &g, const collar::Partitions &a, const collar::Partitions &b,
                   std::vector<std::uint64_t> &keys) {
        constexpr int bits = 18;
        constexpr unsigned mask = (1u << bits)-1;
        for (int i = 0; i < 8; ++i) {
            keys.clear();
            for (std::size_t p = 0; p < g.child_sites[i].size(); ++p)
                keys.push_back((std::uint64_t(a.child[1][i][p]) << (2*bits))
                               | (std::uint64_t(b.child[1][i][p]) << bits) | p);
            std::sort(keys.begin(),keys.end());
            for (auto it = keys.cbegin(); it != keys.cend();) {
                const auto first = it;
                const auto label = *it >> bits;
                const int representative = g.child_sites[i][*it & mask];
                do {
                    ++it;
                } while (it != keys.cend() && (*it >> bits) == label);
                const Mass n = it-first;
                squares += n*n;
                cells[i].push_back({representative,n});
                auto &best = leaders[i].front();
                if (n > best.mass || (n == best.mass && representative < best.representative))
                    best = {representative,n};
            }
            baseline += leaders[i].front().mass*leaders[i].front().mass;
        }
    }
};

struct ChildParts {
    Mass total = 0;
    std::array<Candidate,fragment_caps.back()> top{};

    void add(Candidate cell) {
        total += cell.mass;
        if (cell.mass < top.back().mass)
            return;
        const auto earlier = [](Candidate a, Candidate b) {
            return a.mass > b.mass || (a.mass == b.mass && a.representative < b.representative);
        };
        const auto position = std::lower_bound(top.begin(),top.end(),cell,earlier);
        if (position != top.end()) {
            std::move_backward(position,top.end()-1,top.end());
            *position = cell;
        }
    }
};

struct ParentParts {
    std::array<ChildParts,8> children;
    int representative = INT32_MAX;

    Mass mass() const {
        return std::accumulate(children.begin(),children.end(),Mass{0},
                               [](Mass m,const ChildParts &a) { return m+a.total; });
    }

    Mass capped_mass(int k) const {
        Mass m = 0;
        for (const auto &a : children)
            for (int j = 0; j < k; ++j)
                m += a.top[j].mass;
        return m;
    }
};

struct Decomposition {
    Mass y2 = 0, reassembly = 0, loss = 0, one_square = 0;
    Mass active = 0, nonwinner = 0, nonwinner_mass = 0;
    std::array<Mass,3> cross{}, compatible_cross{};

    Decomposition(const ParentParts &parent, const ChildFragments &child) {
        const Mass y = parent.mass();
        y2 = y*y;
        const Mass one = parent.capped_mass(1);
        one_square = one*one;
        for (int i = 0; i < 8; ++i) {
            const auto &head = parent.children[i].top.front();
            const auto &winner = child.leaders[i].front();
            const Mass vi = parent.children[i].total, ai = head.mass;
            if (ai > winner.mass || ai > vi)
                throw std::logic_error("a compatible fragment exceeds its child or mother maximum");
            reassembly += vi*vi-ai*ai;
            loss += winner.mass*winner.mass-ai*ai;
            if (ai) {
                ++active;
                if (head.representative != winner.representative) {
                    ++nonwinner;
                    nonwinner_mass += ai;
                }
            }
            for (int j = 0; j < i; ++j) {
                const int distance = std::popcount(unsigned(i^j));
                cross[distance-1] += 2*vi*parent.children[j].total;
                compatible_cross[distance-1] += 2*ai*parent.children[j].top.front().mass;
            }
        }
        const Mass total_cross = std::accumulate(cross.begin(),cross.end(),Mass{0});
        const Mass total_one_cross = std::accumulate(compatible_cross.begin(),compatible_cross.end(),Mass{0});
        if (y2+loss != child.baseline+reassembly+total_cross
            || one_square+loss != child.baseline+total_one_cross)
            throw std::logic_error("integer cross-child identity failed");
    }

    void write(std::ostream &out) const {
        out << ',' << y2;
        for (Mass n : cross)
            out << ',' << n;
        for (Mass n : compatible_cross)
            out << ',' << n;
        out << ',' << reassembly << ',' << loss << ',' << one_square << ',' << active
            << ',' << nonwinner << ',' << nonwinner_mass;
    }
};

void measure_scope(std::ostream &out, const collar::Geometry &g, const ChildFragments &fragments,
                   const Labels &a, const Labels &b, std::vector<std::uint64_t> &keys) {
    const auto label = [&](int site) { return pair_label(a[site],b[site]); };
    std::map<std::uint64_t,ParentParts> selected;
    Candidate fixed{};
    for (const auto &child : fragments.leaders) {
        const auto &anchor = child.front();
        auto &parent = selected[label(anchor.representative)];
        parent.representative = std::min(parent.representative,anchor.representative);
        if (anchor.mass > fixed.mass || (anchor.mass == fixed.mass && anchor.representative < fixed.representative))
            fixed = anchor;
    }
    for (int i = 0; i < 8; ++i)
        for (const auto &cell : fragments.cells[i]) {
            const auto it = selected.find(label(cell.representative));
            if (it != selected.end())
                it->second.children[i].add(cell);
        }
    const ParentParts *winning = nullptr;
    Mass largest = 0;
    std::array<Mass,fragment_caps.size()> cap{};
    for (const auto &[_,parent] : selected) {
        const Mass m = parent.mass();
        if (!winning || m > largest || (m == largest && parent.representative < winning->representative)) {
            winning = &parent;
            largest = m;
        }
        for (std::size_t i = 0; i < cap.size(); ++i)
            cap[i] = std::max(cap[i],parent.capped_mass(fragment_caps[i]));
    }
    const auto hist = measure_parent(g.w,a,b,fragments.leaders,keys);
    const auto filtered = measure_picked(fragments.leaders,a,b,1);
    if (largest*largest != hist.oracle1_square || cap.front()*cap.front() < filtered.square
        || !std::is_sorted(cap.begin(),cap.end()) || cap.back() > largest || hist.within < fragments.squares)
        throw std::logic_error("completed candidates or compatible truncation disagree with the full histogram");
    out << ',' << hist.square << ',' << hist.within << ',' << hist.max_square << ',' << filtered.square;
    const Decomposition oracle(*winning,fragments), anchored(selected.at(label(fixed.representative)),fragments);
    oracle.write(out);
    anchored.write(out);
    for (Mass m : cap)
        out << ',' << m*m;
}

void analyze(int L, int frames, double beta, const char *destination, char **paths) {
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    for (int i = 0; i < chains; ++i)
        replicas.emplace_back(L,paths[2*i],paths[2*i+1]);
    std::vector<collar::Geometry> windows;
    for (int w = 8; w <= L/4; w *= 2)
        windows.emplace_back(w,L/2);
    std::ofstream out(destination);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,left,right,w,baseline,child_H";
    for (const char *scope : collar::parent_modes) {
        out << ',' << scope << "_H," << scope << "_within," << scope << "_K2," << scope << "_truncated";
        for (const char *selected : selected_modes)
            for (const char *name : component_names)
                out << ',' << scope << '_' << selected << '_' << name;
        for (int cap : fragment_caps)
            out << ',' << scope << "_z" << cap << "_square";
    }
    out << '\n';
    std::vector<std::uint64_t> keys;
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53);
    for (int frame = 0; frame < frames; ++frame) {
        for (auto &replica : replicas) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing archived FK seed");
            replica.take(seed,cutoff);
        }
        for (const auto &g : windows) {
            std::vector<collar::Partitions> parts;
            parts.reserve(chains);
            for (const auto &r : replicas)
                parts.emplace_back(r,g);
            for (int a = 0; a < chains; ++a)
                for (int b = a+1; b < chains; ++b) {
                    const ChildFragments fragments(g,parts[a],parts[b],keys);
                    out << frame << ',' << a << ',' << b << ',' << g.w.w << ',' << fragments.baseline
                        << ',' << fragments.squares;
                    for (std::size_t p = 0; p < collar::parent_modes.size(); ++p)
                        measure_scope(out,g,fragments,parts[a].parent[p],parts[b].parent[p],keys);
                    out << '\n';
                }
        }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc != 13)
            throw std::invalid_argument("expected L, frames, beta, output, and four spin/label pairs");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        const double beta = std::stod(argv[3]);
        if (L < 32 || L > 256 || L%4 || frames < 1 || !(beta > 0))
            throw std::invalid_argument("invalid original ES dimensions or beta");
        balance::analyze(L,frames,beta,argv[4],argv+5);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

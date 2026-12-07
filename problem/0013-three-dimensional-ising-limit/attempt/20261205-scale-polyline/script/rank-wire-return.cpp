// Native near-current return bound with tip-conditional pinned auxiliaries.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main current_geometry_original_cli
#include "rank-wire-return-fk.inc"
#undef main
#pragma GCC diagnostic pop

namespace wire_return {

constexpr double beta = 0.221654626;
constexpr int initial_fields = 8, result_fields = 8, pools = 2, arms = 2;
constexpr int legacy_fields = initial_fields+pools*arms*result_fields, translation_fields = 6;
using Row = std::array<double,legacy_fields+translation_fields>;
using Mask = std::vector<std::uint8_t>;

class Lattice {
public:
    Lattice(int side, bool periodic)
        : g(side,periodic), side(side), ell(side == 48 ? 4 : side/8), origin(source_position(side,periodic)),
          x(site(origin[0],origin[1],origin[2])), y(site(origin[0]+ell,origin[1],origin[2])),
          Y(site(origin[0]+2*ell,origin[1],origin[2])), radius(std::max(1,ell/2)),
          incident(g.n), distance(g.n), tip_index(g.n,-1) {
        for (auto& list : incident) list.fill(-1);
        for (int e = 0; e < int(g.edges.size()); ++e) {
            const auto [a,b] = g.edges[e];
            const auto u = coordinate(a), v = coordinate(b);
            const int axis = u[0] != v[0] ? 0 : u[1] != v[1] ? 1 : 2;
            incident[a][2*axis] = e;
            incident[b][2*axis+1] = e;
        }
        for (int v = 0; v < g.n; ++v) {
            const auto xyz = coordinate(v);
            for (int axis = 0; axis < 3; ++axis) {
                const int separation = std::abs(xyz[axis]-origin[axis]);
                distance[v] = std::max(distance[v],periodic ? std::min(separation,side-separation) : separation);
            }
        }
        add_tip(0,0,0);
        for (int a = -radius; a <= radius; ++a) {
            for (int b = -radius; b <= radius; ++b) {
                for (int c = -radius; c <= radius; ++c)
                    if (std::max({std::abs(a),std::abs(b),std::abs(c)}) == radius) add_tip(a,b,c);
            }
        }
    }

    int other(int e, int v) const { return g.edges[e].first ^ g.edges[e].second ^ v; }
    int target(int tag) const { return tag == 0 ? y : Y; }

    int translated(int v, const std::array<int,3>& step) const {
        const auto p = coordinate(v);
        return site(p[0]+step[0],p[1]+step[1],p[2]+step[2]);
    }

    Graph g;
    int side, ell;
    std::array<int,3> origin;
    int x, y, Y, radius;
    std::vector<std::array<int,6>> incident;
    std::vector<int> distance, tip_index, tips;
    std::vector<std::array<int,3>> coordinates;

private:
    static std::array<int,3> source_position(int side, bool periodic) {
        const int center = (side-1)/2;
        return periodic ? std::array{0,0,0} : std::array{center-side/8,center,center};
    }

    int site(int a, int b, int c) const { return ((a+side)%side*side+(b+side)%side)*side+(c+side)%side; }
    std::array<int,3> coordinate(int v) const { return {v/(side*side),(v/side)%side,v%side}; }

    void add_tip(int a, int b, int c) {
        const int v = site(origin[0]+a,origin[1]+b,origin[2]+c);
        tip_index[v] = static_cast<int>(tips.size());
        tips.push_back(v);
        coordinates.push_back({a,b,c});
    }
};

struct Forest {
    std::vector<int> tree, non_tree;
};

class AuxPool {
public:
    AuxPool(const Lattice& lattice, std::uint64_t seed)
        : l(lattice), chain(l.g,beta,seed), candidates(l.tips.size()), counts(l.tips.size()) {}

    void fill(int burn, int kept) {
        graphs.reserve(kept);
        for (int k = 0; k < burn; ++k) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            chain.sweep();
            const int slot = static_cast<int>(graphs.size());
            bool usable = false;
            for (int i = 0; i < int(l.tips.size()); ++i) {
                for (int tag = 0; tag < 2; ++tag) {
                    if (!chain.connected(l.tips[i],l.target(tag))) continue;
                    candidates[i].push_back(2*slot+tag);
                    ++counts[i][tag];
                    usable = true;
                }
            }
            if (usable) graphs.push_back({chain.tree,chain.non_tree});
        }
        for (const auto& eligible : candidates)
            if (eligible.empty()) throw std::runtime_error("a tip has empty auxiliary conditional support");
    }

    std::pair<const Forest&,int> draw(int tip, Rng& rng) const {
        const auto& eligible = candidates.at(tip);
        const int pick = eligible[std::uniform_int_distribution<std::size_t>(0,eligible.size()-1)(rng)];
        return {graphs[pick/2],pick%2};
    }

    const Lattice& l;
    FKChain chain;
    std::vector<std::vector<int>> candidates;
    std::vector<std::array<int,2>> counts;

private:
    std::vector<Forest> graphs;
};

class Current {
public:
    explicit Current(const Graph& g) : parity(g.n,g.edges), kind(g.edges.size()) {}

    void sample(const std::vector<int>& tree, const std::vector<int>& non_tree, int a, int b, Rng& rng) {
        parity.sample(tree,non_tree,a,b,rng);
        std::fill(kind.begin(),kind.end(),0);
        for (int e : parity.odd) kind[e] = 1;
        // Given parity, current values on all bonds are independent Poisson
        // weights restricted to their respective parity classes.
        const auto gap = [&]() {
            const double n = std::log1p(-uniform(rng))/log_even_vacancy;
            return static_cast<std::size_t>(std::min(n,static_cast<double>(kind.size())));
        };
        for (std::size_t e = gap(); e < kind.size(); e += 1+gap())
            if (!kind[e]) kind[e] = 2;
    }

    Parity parity;
    Mask kind;

private:
    const double log_even_vacancy = -std::log(std::cosh(beta));
};

struct Scan {
    explicit Scan(const Lattice& l) : l(l), queried(l.g.edges.size()) {}

    int trace(const Mask& kind, int first, int target, bool stop_on_sphere) {
        std::fill(queried.begin(),queried.end(),0);
        spine.clear();
        queries = 0;
        int v = first;
        while (stop_on_sphere ? l.distance[v] < l.radius : v != target) {
            bool moved = false;
            for (const int e : l.incident[v]) {
                if (e < 0 || queried[e]) continue;
                queried[e] = 1;
                ++queries;
                if (kind[e] != 1) continue;
                spine.push_back(e);
                v = l.other(e,v);
                moved = true;
                break;
            }
            if (!moved) throw std::logic_error("odd backbone stopped before its required tip");
        }
        if (stop_on_sphere && (l.distance[v] != l.radius || v == target))
            throw std::logic_error("backbone left the stopping sphere");
        return v;
    }

    const Lattice& l;
    Mask queried;
    std::vector<int> spine;
    int queries = 0;
};

class Connectivity {
public:
    explicit Connectivity(const Lattice& l) : l(l), seen(l.g.n), incoming(l.g.n) {}

    bool search(const Mask& red, const Mask* blue, const Mask& excluded, bool parity_only, bool save_path = false) {
        ++epoch;
        queue.clear();
        queue.push_back(l.y);
        seen[l.y] = epoch;
        const auto occupies = [parity_only](std::uint8_t n) { return parity_only ? n == 1 : n > 0; };
        for (std::size_t k = 0; k < queue.size() && seen[l.Y] != epoch; ++k) {
            const int v = queue[k];
            for (int e : l.incident[v]) {
                if (e < 0 || excluded[e] || (!occupies(red[e]) && !(blue && occupies((*blue)[e])))) continue;
                const int next = l.other(e,v);
                if (seen[next] == epoch) continue;
                seen[next] = epoch;
                incoming[next] = e;
                queue.push_back(next);
            }
        }
        if (save_path) {
            path.clear();
            if (seen[l.Y] == epoch)
                for (int v = l.Y; v != l.y; v = l.other(incoming[v],v)) path.push_back(incoming[v]);
        }
        return seen[l.Y] == epoch;
    }

    std::vector<int> path;

private:
    const Lattice& l;
    int epoch = 0;
    std::vector<int> seen, incoming, queue;
};

int multiplicity(std::uint8_t kind, Rng& rng) {
    if (kind == 0) return 0;
    static const double odd_normalizer = std::sinh(beta);
    static const double even_normalizer = std::cosh(beta)-1;
    int n = kind == 1 ? 1 : 2;
    double term = kind == 1 ? beta : beta*beta/2;
    double u = uniform(rng)*(kind == 1 ? odd_normalizer : even_normalizer);
    while (u >= term) {
        u -= term;
        term *= beta*beta/((n+1)*(n+2));
        n += 2;
        if (n > 25) throw std::logic_error("parity-conditioned Poisson tail exceeded numerical precision");
    }
    return n;
}

class Experiment {
public:
    Experiment(const Lattice& l, const std::array<std::uint64_t,6>& seed)
        : l(l), near_chain(l.g,beta,seed[0]), aux{AuxPool(l,seed[1]),AuxPool(l,seed[2])},
          near_rng(seed[3]), aux_rng(seed[4]), switch_rng(seed[5]),
          near(l.g), forward(l.g), reverse(l.g), near_scan(l), aux_scan(l), connected(l),
          no_exclusions(l.g.edges.size()), switched(l.g.edges.size()), syndrome(l.g.n) {
        if (l.side == 48) {
            constexpr std::array shifts{std::array{4,0,0},std::array{8,0,0},
                                        std::array{24,0,0},std::array{8,24,0},std::array{8,0,24}};
            translation.resize(l.g.n);
            for (int v = 0; v < l.g.n; ++v) {
                for (int k = 0; k < int(shifts.size()); ++k) translation[v][k] = l.translated(v,shifts[k]);
            }
        }
    }

    void initialize(int burn, int pool_size) {
        for (auto& pool : aux) pool.fill(burn,pool_size);
        for (int k = 0; k < burn; ++k) near_chain.sweep();
    }

    void report_pool(std::ostream& out) const {
        for (int i = 0; i < int(l.tips.size()); ++i) {
            out << i;
            for (int coord : l.coordinates[i]) out << ' ' << coord;
            for (const auto& pool : aux) {
                for (int n : pool.counts[i]) out << ' ' << n;
            }
            out << '\n';
        }
    }

    Row sample(bool verify, bool read_translation) {
        Row row{};
        near_chain.sweep();
        if (read_translation) {
            std::array<int,5> mass{};
            for (int v = 0; v < l.g.n; ++v) {
                for (int k = 0; k < int(mass.size()); ++k) mass[k] += near_chain.connected(v,translation[v][k]);
            }
            row[legacy_fields] = 1;
            for (int k = 0; k < int(mass.size()); ++k) row[legacy_fields+1+k] = double(mass[k])/l.g.n;
        }
        row[0] = near_chain.connected(l.x,l.y);
        row[1] = near_chain.connected(l.x,l.Y);
        row[2] = -1;
        if (!row[0]) return row;
        near.sample(near_chain.tree,near_chain.non_tree,l.x,l.y,near_rng);
        const int z = near_scan.trace(near.kind,l.x,l.y,true);
        const int tip = l.tip_index[z];
        row[2] = tip;
        row[3] = near_scan.spine.size();
        row[4] = near_scan.queries;
        row[5] = connected.search(near.kind,nullptr,near_scan.queried,false);
        row[6] = connected.search(near.kind,nullptr,no_exclusions,false);
        row[7] = near.parity.odd.size();
        if (verify) check_sources(near.kind,near_scan.queried,z,l.y);
        for (int arm = 0; arm < arms; ++arm) {
            const int at = arm == 0 ? tip : 0;
            const auto& excluded = arm == 0 ? near_scan.queried : no_exclusions;
            for (int pool = 0; pool < pools; ++pool)
                read(at,excluded,pool,row.data()+initial_fields+(arm*pools+pool)*result_fields,verify);
        }
        return row;
    }

private:
    const Lattice& l;
    FKChain near_chain;
    std::array<AuxPool,pools> aux;
    Rng near_rng, aux_rng, switch_rng;
    Current near, forward, reverse;
    Scan near_scan, aux_scan;
    Connectivity connected;
    Mask no_exclusions, switched, syndrome;
    std::vector<std::array<int,5>> translation;

    void check_sources(const Mask& kind, const Mask& excluded, int a, int b) {
        std::fill(syndrome.begin(),syndrome.end(),0);
        for (int e = 0; e < int(kind.size()); ++e) {
            if (kind[e] != 1 || excluded[e]) continue;
            const auto [u,v] = l.g.edges[e];
            syndrome[u] ^= 1;
            syndrome[v] ^= 1;
        }
        for (int v = 0; v < l.g.n; ++v)
            if (bool(syndrome[v]) != ((v == a) != (v == b)))
                throw std::logic_error("stopped or switched current has wrong sources");
    }

    void read(int tip, const Mask& excluded, int pool, double* out, bool verify) {
        const int z = l.tips[tip];
        const auto [graph,tag] = aux[pool].draw(tip,aux_rng);
        forward.sample(graph.tree,graph.non_tree,z,l.target(tag),aux_rng);
        aux_scan.trace(forward.kind,z,l.target(tag),false);
        const bool avoids = std::none_of(aux_scan.spine.begin(),aux_scan.spine.end(),
                                         [&](int e) { return excluded[e] != 0; });
        const bool parity_only = connected.search(near.kind,&forward.kind,excluded,true);
        const bool event = connected.search(near.kind,&forward.kind,excluded,false,true);
        if ((parity_only || (tag && avoids)) && !event)
            throw std::logic_error("a sufficient return event was lost from the full common-edge event");
        out[0] = tag;
        out[1] = event;
        out[2] = parity_only;
        out[3] = avoids;
        out[4] = event && avoids;
        out[5] = tag && avoids;
        if (!event) return;
        switched = near.kind;
        for (int e : connected.path) {
            const int red = multiplicity(near.kind[e],switch_rng);
            const int blue = multiplicity(forward.kind[e],switch_rng);
            if (red+blue <= 0 || excluded[e]) throw std::logic_error("switch used a vacant or excluded edge");
            const int picked = std::uniform_int_distribution<int>(0,red+blue-1)(switch_rng);
            const int result = red+(picked < red ? -1 : 1);
            switched[e] = result == 0 ? 0 : result%2 == 0 ? 2 : 1;
        }
        if (verify) check_sources(switched,excluded,z,l.Y);
        const auto [reverse_graph,reverse_tag] = aux[1-pool].draw(tip,aux_rng);
        reverse.sample(reverse_graph.tree,reverse_graph.non_tree,z,l.target(reverse_tag),aux_rng);
        const bool reverse_event = connected.search(switched,&reverse.kind,excluded,false);
        out[6] = !reverse_event;
        out[7] = reverse_tag;
        if (reverse_tag == 0 && tip == 0 && !reverse_event)
            throw std::logic_error("empty-history reverse near tag must connect");
    }
};

} // namespace wire_return

int main(int argc, char** argv) {
    using namespace wire_return;
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        if (argc != 14 && argc != 15)
            throw std::invalid_argument("expected side burn sweeps pool-size verify two output paths and six seeds [boundary]");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[2]), draws = std::stoi(argv[3]);
        const int pool_size = std::stoi(argv[4]);
        const bool verify = std::stoi(argv[5]);
        const std::string_view boundary = argc == 15 ? argv[14] : "periodic";
        if ((side != 16 && side != 32 && side != 48) || (boundary != "periodic" && (boundary != "free" || side != 32)) ||
            burn < 0 || draws < 1 || pool_size < 1)
            throw std::invalid_argument("invalid wire return settings");
        std::array<std::uint64_t,6> seed{};
        for (int i = 0; i < int(seed.size()); ++i) seed[i] = std::stoull(argv[8+i]);
        const Lattice lattice(side,boundary == "periodic");
        wire_return::Experiment experiment(lattice,seed);
        experiment.initialize(burn,pool_size);
        std::ofstream output(argv[6],std::ios::binary), info(argv[7]);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        info.exceptions(std::ios::failbit|std::ios::badbit);
        experiment.report_pool(info);
        for (int k = 0; k < draws; ++k) {
            const auto row = experiment.sample(verify && k < 128,side == 48 && k%8 == 0);
            const auto width = side == 48 ? row.size() : legacy_fields;
            output.write(reinterpret_cast<const char*>(row.data()),width*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

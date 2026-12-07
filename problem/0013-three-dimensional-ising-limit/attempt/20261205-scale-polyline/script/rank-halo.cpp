// Ordered lower kernels for the fixed-amplitude four-color Ising bond law.
#include "rank-halo-witness.inc"

namespace rank_halo {

constexpr int models = 5;
constexpr int stages = 5;
constexpr int stage_fields = 15;
enum Model { independent, static_square, ordered_square, halo, native };
enum StageField { edges_seen, square_a, halo_a, square_a_on_new, halo_a_on_new,
                  square_new_with_a, halo_new_with_a, square_extra_open, halo_extra_open,
                  square_extra_new, halo_extra_new, square_extra_live, halo_extra_live,
                  halo_tests, halo_hits };
using Row = std::array<double, 3*models+2*stages+stages*stage_fields>;

struct Leg {
    int a, b, id;
};

struct Patch {
    std::array<int,18> sites{};
    std::array<Leg,32> edges{};
    std::array<std::array<int,3>,4> squares{};
    std::array<std::array<int,3>,4> square_slots{};
    int stage = 0;
};

struct Past {
    Dsu dsu;
    std::vector<std::uint8_t> magnet;

    Past(int size, const std::vector<std::uint8_t>& roots) : dsu(size), magnet(roots) {}

    void join(int a, int b) {
        a = dsu.root(a);
        b = dsu.root(b);
        if (a == b) return;
        const bool reaches = magnet[a] || magnet[b];
        dsu.join(a,b);
        magnet[dsu.root(a)] = reaches;
    }
};

double conditional_probability(double p, double a) {
    return p*(1+a)/(1+p*a);
}

double secant(double p, double a) {
    return p*(1-p)/((1+p*a)*(1+p));
}

class Sampler {
public:
    Sampler(const Geometry& g, Word bonds, Word order, Word futures)
        : g(g), bond_rng(bonds), order_rng(order), halo_rng(futures), rank(g.volume),
          signs(g.volume), amplitudes(g.volume), magnet(4*g.volume), patches(g.edges.size()),
          position(4*g.edges.size()), probability(4*g.edges.size()), random(4*g.edges.size()),
          index_of(4*g.edges.size()), order_key(4*g.edges.size()) {
        if (int(g.edges.size()) != 3*g.volume) throw std::logic_error("ordered halo uses periodic edge indexing");
        for (int i = 0; i < int(g.edges.size()); ++i) make_patch(i);
    }

    Row draw(const std::array<Chain,4>& chains, bool read_stages, bool verify) {
        prepare(chains, order_rng());
        Past squares(4*g.volume,magnet), halos(4*g.volume,magnet);
        Row row{};
        for (int i = 0; i < int(order.size()); ++i) {
            const int key = order[i], idx = index_of[key], color = key%4, base = color*g.volume;
            const auto& edge = edges[idx];
            const auto& patch = patches[key/4];
            const double p = probability[key], u = random[key];
            auto* log = row.data()+3*models+2*stages+patch.stage*stage_fields;
            ++log[edges_seen];
            const int a = base+edge.a, b = base+edge.b;
            const double native_p = conditional_probability(p,1);
            const double frozen_a = square_bound(key, nullptr);
            const bool square_join = squares.dsu.root(a) != squares.dsu.root(b);
            const bool halo_join = halos.dsu.root(a) != halos.dsu.root(b);
            const double square_bound_a = square_join ? square_bound(key, &squares.dsu) : 1;
            const double halo_bound_a = halo_join ? square_bound(key, &halos.dsu) : 1;
            const double halo_q = conditional_probability(p,halo_bound_a);
            bool opened_halo = u < halo_q;
            if (!opened_halo && halo_join && u < halo_q+secant(p,halo_bound_a)) {
                ++log[halo_tests];
                if (extra_contact(key, halos.dsu)) {
                    ++log[halo_hits];
                    opened_halo = true;
                }
            }
            open[independent][idx] = u < p;
            open[static_square][idx] = u < conditional_probability(p,frozen_a);
            open[ordered_square][idx] = u < conditional_probability(p,square_bound_a);
            open[halo][idx] = opened_halo;
            open[native][idx] = edge.compatible && u < native_p;
            if (open[independent][idx] > open[static_square][idx] ||
                open[static_square][idx] > open[ordered_square][idx] ||
                open[ordered_square][idx] > open[halo][idx])
                throw std::logic_error("paired ordered probabilities failed their enclosure");
            log[square_a] += square_bound_a;
            log[halo_a] += halo_bound_a;
            if (square_join) {
                log[square_a_on_new] += square_bound_a;
                log[square_new_with_a] += square_bound_a > 0;
            }
            if (halo_join) {
                log[halo_a_on_new] += halo_bound_a;
                log[halo_new_with_a] += halo_bound_a > 0;
            }
            const auto record = [&](Model model, Past& past, bool joins, int slot) {
                if (!open[model][idx]) return;
                if (!open[independent][idx]) {
                    ++log[slot];
                    if (joins) {
                        log[slot+2] += 1;
                        log[slot+4] += past.magnet[past.dsu.root(a)] || past.magnet[past.dsu.root(b)];
                    }
                }
                past.join(a,b);
            };
            record(ordered_square,squares,square_join,square_extra_open);
            record(halo,halos,halo_join,halo_extra_open);
        }
        for (int m = 0; m < models; ++m) {
            const auto& state = open[m];
            opened.clear();
            for (int i = 0; i < int(edges.size()); ++i) if (state[i]) opened.push_back(i);
            row[m] = observe(state,verify);
            row[models+m] = opened.size();
            row[2*models+m] = rank.measure(edges,opened,corners);
            if (m > independent && m <= halo &&
                (row[m] < row[m-1]-1e-12 || row[2*models+m] < row[2*models+m-1]))
                throw std::logic_error("increasing four-window witness or rank failed");
        }
        for (int i = 0; i < 2; ++i) {
            const Model model = i ? halo : ordered_square;
            auto state = open[independent];
            auto* witness = row.data()+3*models+i*stages;
            std::fill_n(witness,stages,-1);
            const int last = std::countr_zero(unsigned(g.side))-1;
            if (read_stages) {
                auto previous = row[independent];
                for (int j = 0; j < last; ++j) {
                    bool changed = false;
                    for (const int idx : by_stage[j]) {
                        changed |= state[idx] != open[model][idx];
                        state[idx] = open[model][idx];
                    }
                    witness[j] = changed ? observe(state,verify) : previous;
                    if (witness[j] < previous-1e-12)
                        throw std::logic_error("stage hybrid four-window witness failed monotonicity");
                    previous = witness[j];
                }
                if (row[model] < previous-1e-12) throw std::logic_error("last stage hybrid failed monotonicity");
            }
            witness[last] = row[model];
        }
        return row;
    }

private:
    const Geometry& g;
    std::mt19937_64 bond_rng, order_rng, halo_rng;
    ContractedRank rank;
    std::vector<Spin> signs, amplitudes;
    std::vector<std::uint8_t> magnet;
    std::vector<Patch> patches;
    std::vector<int> position;
    std::vector<double> probability, random;
    std::vector<int> index_of;
    std::vector<Word> order_key;
    std::vector<int> order, corners, opened;
    std::vector<ColoredEdge> edges;
    std::array<std::vector<std::uint8_t>,models> open;
    std::array<std::vector<int>,stages> by_stage;

    int shifted(int site, int axis, int delta) const {
        const int stride = axis == 0 ? g.side*g.side : axis == 1 ? g.side : 1;
        const int x = (site/stride)%g.side;
        return site+((x+delta+g.side)%g.side-x)*stride;
    }

    void make_patch(int id) {
        const auto [a,b] = g.edges[id];
        const int axis = id%3, transverse_1 = (axis+1)%3, transverse_2 = (axis+2)%3;
        auto& patch = patches[id];
        int width = 2;
        while (tile(g,a,width) != tile(g,b,width)) width *= 2;
        patch.stage = std::countr_zero(unsigned(width))-1;
        const auto site = [](int plane, int x, int y) { return 9*plane+3*x+y; };
        for (int plane = 0; plane < 2; ++plane)
            for (int x = 0; x < 3; ++x)
                for (int y = 0; y < 3; ++y)
                    patch.sites[site(plane,x,y)] = shifted(shifted(plane ? b : a,transverse_1,x-1),transverse_2,y-1);
        int used = 0;
        const auto add = [&](int u, int v, int along) {
            const int index = 3*patch.sites[u]+along;
            if (g.edges[index].b != patch.sites[v] || index == id)
                throw std::logic_error("halo patch physical indexing failed");
            patch.edges[used++] = {u,v,index};
        };
        for (int plane = 0; plane < 2; ++plane) {
            for (int x = 0; x < 3; ++x) {
                for (int y = 0; y < 3; ++y) {
                    const int u = site(plane,x,y);
                    if (x < 2) add(u,site(plane,x+1,y),transverse_1);
                    if (y < 2) add(u,site(plane,x,y+1),transverse_2);
                    if (plane == 0 && (x != 1 || y != 1)) add(u,site(1,x,y),axis);
                }
            }
        }
        if (used != int(patch.edges.size())) throw std::logic_error("halo patch lost an edge");
        int j = 0;
        std::vector<int> used_square;
        for (const int transverse : {transverse_1,transverse_2}) {
            for (const int shift : {-1,1}) {
                const int u = shifted(a,transverse,shift), v = shifted(b,transverse,shift);
                patch.squares[j] = {3*(shift > 0 ? a : u)+transverse,3*u+axis,
                                    3*(shift > 0 ? b : v)+transverse};
                for (int k = 0; k < 3; ++k) {
                    const int edge = patch.squares[j][k];
                    const auto found = std::find_if(patch.edges.begin(),patch.edges.end(),
                                                    [&](const Leg& leg) { return leg.id == edge; });
                    if (std::count(used_square.begin(),used_square.end(),edge) ||
                        found == patch.edges.end())
                        throw std::logic_error("square detours must have disjoint halo edges");
                    patch.square_slots[j][k] = static_cast<int>(found-patch.edges.begin());
                    used_square.push_back(edge);
                }
                ++j;
            }
        }
    }

    void prepare(const std::array<Chain,4>& chains, Word priority) {
        std::fill(magnet.begin(),magnet.end(),0);
        std::fill(position.begin(),position.end(),-1);
        corners.clear();
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i],chains[1].spin[i],chains[2].spin[i],chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitudes[i][c] = std::abs(signs[i][c]);
            if (amplitudes[i][0] == 1) corners.push_back(i);
        }
        for (const auto& window : g.windows)
            for (const auto entry : window)
                for (int c = 0; c < 4; ++c)
                    magnet[c*g.volume+entry.site] |= amplitudes[entry.site][c] > 0;
        order.clear();
        edges.clear();
        for (auto& stage : by_stage) stage.clear();
        for (int id = 0; id < int(g.edges.size()); ++id) {
            const auto [a,b] = g.edges[id];
            for (int c = 0; c < 4; ++c) {
                const int product = signs[a][c]*signs[b][c], key = 4*id+c;
                if (product == 0) continue;
                const double w = std::expm1(2*beta*std::abs(product));
                probability[key] = w/(2+w);
                random[key] = uniform(bond_rng);
                order_key[key] = hash_var(priority+key);
                index_of[key] = static_cast<int>(edges.size());
                by_stage[patches[id].stage].push_back(index_of[key]);
                order.push_back(key);
                edges.push_back({a,b,c,0,0,product > 0});
            }
        }
        std::sort(order.begin(),order.end(),[&](int a,int b) {
            const int i = patches[a/4].stage, j = patches[b/4].stage;
            return i == j ? order_key[a] < order_key[b] : i < j;
        });
        for (int i = 0; i < int(order.size()); ++i) position[order[i]] = i;
        for (auto& state : open) state.resize(edges.size());
    }

    double square_bound(int key, Dsu* past) const {
        const int color = key%4, base = color*g.volume;
        double none = 1;
        for (const auto& detour : patches[key/4].squares) {
            double q = 1;
            for (int id : detour) {
                const auto [a,b] = g.edges[id];
                const int f = 4*id+color;
                if (past && past->root(base+a) == past->root(base+b)) continue;
                if (position[f] <= position[key]) {
                    q = 0;
                    break;
                }
                q *= probability[f];
            }
            none *= 1-q;
        }
        return 1-none;
    }

    bool extra_contact(int key, Dsu& past) {
        constexpr int source = 4, sink = 13;
        const int color = key%4, base = color*g.volume;
        const auto& patch = patches[key/4];
        std::array<bool,32> future_open{};
        for (int j = 0; j < int(patch.edges.size()); ++j) {
            const int f = 4*patch.edges[j].id+color;
            future_open[j] = position[f] > position[key] && uniform(halo_rng) < probability[f];
        }
        const auto passed_leg = [&](int j) {
            const auto& leg = patch.edges[j];
            return future_open[j] || past.root(base+patch.sites[leg.a]) == past.root(base+patch.sites[leg.b]);
        };
        for (const auto& square : patch.square_slots) {
            if (std::all_of(square.begin(),square.end(),passed_leg)) return false;
        }
        std::array<std::pair<int,int>,18> ordered_roots{};
        Dsu local(18);
        for (int i = 0; i < int(patch.sites.size()); ++i)
            ordered_roots[i] = {past.root(base+patch.sites[i]),i};
        std::sort(ordered_roots.begin(),ordered_roots.end());
        for (int i = 1; i < int(ordered_roots.size()); ++i) {
            if (ordered_roots[i].first == ordered_roots[i-1].first)
                local.join(ordered_roots[i].second,ordered_roots[i-1].second);
        }
        for (int j = 0; j < int(patch.edges.size()); ++j) {
            const auto& leg = patch.edges[j];
            if (future_open[j]) local.join(leg.a,leg.b);
        }
        return local.root(source) == local.root(sink);
    }

    double observe(const std::vector<std::uint8_t>& mask, bool verify) const {
        const double x = window_path::pruned_contact(g,amplitudes,corners,edges,mask);
        if (!std::isfinite(x) || x < 0) throw std::logic_error("invalid four-window positive witness");
        if (verify && std::abs(x-contact(g,amplitudes,edges,mask)) > 1e-12)
            throw std::logic_error("pruned and original corner quotient witnesses disagree");
        return x;
    }
};

void check_secant() {
    for (const double p : {0.1,0.2,0.4,0.8}) {
        for (const double a : {0.,0.2,0.4,0.8,1.}) {
            for (int j = 0; j <= 8; ++j) {
                const double b = (1-a)*j/8;
                const double added = conditional_probability(p,a)+secant(p,a)*b;
                if (added > conditional_probability(p,a+b)+1e-14 ||
                    (j == 8 && std::abs(added-conditional_probability(p,1)) > 1e-14))
                    throw std::logic_error("halo secant failed its exact probability bound");
            }
        }
    }
}

} // namespace rank_halo

int main(int argc, char** argv) {
    try {
        rank_halo::check_secant();
        if (argc != 14) throw std::invalid_argument("expected side burn kept stage stride verify output and seven seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[2]), kept = std::stoi(argv[3]);
        const int stride = std::stoi(argv[4]);
        const bool verify = std::stoi(argv[5]);
        if ((side != 8 && side != 16 && side != 32) || burn < 0 || kept <= 0 || stride < 0)
            throw std::invalid_argument("invalid ordered halo sample settings");
        std::array<Word,7> seeds{};
        for (int i = 0; i < int(seeds.size()); ++i) seeds[i] = std::stoull(argv[7+i]);
        const Geometry g(side,true);
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        rank_halo::Sampler sampler(g,seeds[4],seeds[5],seeds[6]);
        std::ofstream out(argv[6],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const auto row = sampler.draw(chains,stride > 0 && k%stride == 0,verify && k == 0);
            out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Local lower and wired upper bounds for a single frozen cavity order.
#include "rank-dose-bracket-rank.inc"

namespace bracket {

constexpr int models = 6;
enum Model { base, square, local, wired, dose, native };
constexpr int metrics = 9;
using Row = std::array<double,2*models+metrics>;
using Couplings = std::array<int,4>;
constexpr std::array<int,8> corner_states{0,3,5,6,9,10,12,15};

class Wired {
public:
    Wired() {
        for (int n = -128; n <= 128; ++n) exponential[n+128] = std::exp(n*beta);
    }

    double correlation(const Couplings& field_a, const Couplings& field_b, const Couplings& direct,
                       bool corner_a, bool corner_b, int color) const {
        const int charge = 1<<color;
        double total = 0, same = 0;
        const int count_a = corner_a ? 8 : 2, count_b = corner_b ? 8 : 2;
        for (int i = 0; i < count_a; ++i) {
            const int a = corner_a ? corner_states[i] : i*charge;
            const int ha = dot(field_a,a);
            for (int j = 0; j < count_b; ++j) {
                const int b = corner_b ? corner_states[j] : j*charge;
                const int relative = a^b;
                const int energy = ha+dot(field_b,b)+dot(direct,relative);
                const double weight = exponential[128+energy];
                total += weight;
                if (!(relative&charge)) same += weight;
            }
        }
        return std::clamp(2*same/total-1,0.,1.);
    }

private:
    static int dot(const Couplings& weights, int state) {
        return (state&1 ? -weights[0] : weights[0])+(state&2 ? -weights[1] : weights[1])
             +(state&4 ? -weights[2] : weights[2])+(state&8 ? -weights[3] : weights[3]);
    }
    std::array<double,257> exponential{};
};

class Sampler {
public:
    Sampler(const Geometry& geometry, Word bond_seed, Word order_seed)
        : g(geometry), rng(bond_seed), order_rng(order_seed), signs(g.volume), amplitudes(g.volume),
          strength(4*g.edges.size()), priority(4*g.edges.size()), incident(g.volume), detours(g.edges.size()) {
        for (int id = 0; id < int(g.edges.size()); ++id) {
            const auto [a,b] = g.edges[id];
            const int axis = id%3;
            incident[a][axis] = id;
            incident[b][3+axis] = id;
            int j = 0;
            for (int transverse = 0; transverse < 3; ++transverse) {
                if (transverse == axis) continue;
                for (int direction : {-1,1}) {
                    const int u = shifted(a,transverse,direction), v = shifted(b,transverse,direction);
                    detours[id][j++] = {3*(direction > 0 ? a : u)+transverse,3*u+axis,
                                        3*(direction > 0 ? b : v)+transverse};
                    if (g.edges[3*u+axis].b != v) throw std::logic_error("invalid square detour");
                }
            }
        }
        for (int n = 0; n <= 4; ++n) {
            bare[n] = std::tanh(beta*n);
            fugacity[n] = std::expm1(2*beta*n);
        }
    }

    Row draw(const std::array<Chain,4>& chains, bool verify) {
        corners.clear();
        edges.clear();
        physical_keys.clear();
        for (auto& mask : open) mask.clear();
        for (int v = 0; v < g.volume; ++v) {
            signs[v] = transform({chains[0].spin[v],chains[1].spin[v],chains[2].spin[v],chains[3].spin[v]});
            for (int c = 0; c < 4; ++c) amplitudes[v][c] = std::abs(signs[v][c]);
            if (amplitudes[v][0] == 1) corners.push_back(v);
        }
        const Word salt = order_rng();
        for (int id = 0; id < int(g.edges.size()); ++id) {
            const auto [a,b] = g.edges[id];
            for (int c = 0; c < 4; ++c) {
                const int k = 4*id+c, product = signs[a][c]*signs[b][c];
                priority[k] = hash_var(salt+k);
                strength[k] = std::abs(product);
                if (!product) continue;
                physical_keys.push_back(k);
                edges.push_back({a,b,c,0,0,product > 0});
            }
        }
        Row row{};
        row[2*models] = edges.size();
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const int key = physical_keys[i], id = key/4, color = key%4;
            const auto& edge = edges[i];
            const Word order = priority[key];
            double failure = 1, positive = 1, negative = 1;
            for (const auto detour : detours[id]) {
                double t = 1;
                for (const int bond : detour) {
                    const int f = 4*bond+color;
                    if (priority[f] <= order || strength[f] == 0) { t = 0; break; }
                    t *= bare[strength[f]];
                }
                failure *= 1-t;
                positive *= 1+t;
                negative *= 1-t;
            }
            const double a_square = 1-failure;
            Couplings later_direct{}, all_direct{};
            double parallel = 1;
            for (int c = 0; c < 4; ++c) {
                if (c == color) continue;
                const int f = 4*id+c;
                all_direct[c] = strength[f];
                if (priority[f] > order) later_direct[c] = strength[f];
                parallel *= bare[later_direct[c]];
            }
            positive *= 1+parallel;
            negative *= 1-parallel;
            const double a_local = (positive-negative)/(positive+negative);
            Couplings h_a{}, h_b{}, all_a{}, all_b{};
            fields(edge.a,id,order,h_a,all_a);
            fields(edge.b,id,order,h_b,all_b);
            const bool corner_a = amplitudes[edge.a][0] == 1, corner_b = amplitudes[edge.b][0] == 1;
            const double a_wired = evaluator.correlation(h_a,h_b,later_direct,corner_a,corner_b,color);
            const double a_wired_all = evaluator.correlation(all_a,all_b,all_direct,corner_a,corner_b,color);
            if (a_square > a_local+1e-12 || a_local > a_wired+1e-12 || a_wired > a_wired_all+1e-12)
                throw std::logic_error("local cavity bracket failed");
            row[2*models+1] += a_square;
            row[2*models+2] += a_local;
            row[2*models+3] += a_wired;
            row[2*models+4] += a_wired_all;
            row[2*models+5] += a_square > 1e-12;
            row[2*models+6] += a_local > 1e-12;
            row[2*models+7] += a_wired > 1e-12;
            row[2*models+8] += a_wired >= .25;
            const double w = fugacity[strength[key]], u = uniform(rng);
            const auto bond = [&](double t) { return u < t*w/(2+t*w); };
            open[base].push_back(bond(1));
            open[square].push_back(bond(1+a_square));
            open[local].push_back(bond(1+a_local));
            open[wired].push_back(bond(1+a_wired));
            open[dose].push_back(bond(1.25));
            open[native].push_back(edge.compatible && bond(2));
        }
        for (int j = 0; j < models; ++j) {
            row[models+j] = std::count(open[j].begin(),open[j].end(),1);
            const double x = window_path::pruned_contact(g,amplitudes,corners,edges,open[j]);
            if (!std::isfinite(x) || x < 0) throw std::logic_error("invalid four-window witness");
            if (verify && std::abs(x-contact(g,amplitudes,edges,open[j])) > 1e-12)
                throw std::logic_error("pruned and full source quotients disagree");
            row[j] = x;
            if (j > base && j <= wired && row[j]+1e-12 < row[j-1])
                throw std::logic_error("four-window bracket is not increasing");
        }
        return row;
    }

private:
    int shifted(int site, int axis, int direction) const {
        const int stride = axis == 0 ? g.side*g.side : axis == 1 ? g.side : 1;
        const int coordinate = site/stride%g.side;
        return site+((coordinate+direction+g.side)%g.side-coordinate)*stride;
    }

    void fields(int site, int excluded, Word order, Couplings& later, Couplings& all) const {
        for (const int id : incident[site]) {
            if (id == excluded) continue;
            for (int c = 0; c < 4; ++c) {
                const int f = 4*id+c;
                all[c] += strength[f];
                if (priority[f] > order) later[c] += strength[f];
            }
        }
    }

    const Geometry& g;
    std::mt19937_64 rng, order_rng;
    Wired evaluator;
    std::array<double,5> bare{}, fugacity{};
    std::vector<Spin> signs, amplitudes;
    std::vector<int> strength;
    std::vector<Word> priority;
    std::vector<std::array<int,6>> incident;
    std::vector<std::array<std::array<int,3>,4>> detours;
    std::vector<ColoredEdge> edges;
    std::vector<int> corners, physical_keys;
    std::array<std::vector<std::uint8_t>,models> open;
};
} // namespace bracket

int main(int argc, char** argv) {
    try {
        if (argc != 12) throw std::invalid_argument("expected side burn kept verify output and six seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[2]), kept = std::stoi(argv[3]);
        const bool verify = std::stoi(argv[4]);
        if ((side != 8 && side != 16) || burn < 0 || kept <= 0) throw std::invalid_argument("invalid sample settings");
        std::array<Word,6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[6+i]);
        const Geometry g(side,true);
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        bracket::Sampler sampler(g,seeds[4],seeds[5]);
        std::ofstream output(argv[5],std::ios::binary);
        output.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const auto row = sampler.draw(chains,verify && k==0);
            output.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

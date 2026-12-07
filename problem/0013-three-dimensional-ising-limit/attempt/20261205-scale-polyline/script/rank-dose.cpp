// Original-window responses to independent bonds at fixed native amplitudes.
#include "rank-dose-rank.inc"

namespace rank_dose {

constexpr std::array doses{1.0, 1.10, 1.25, 1.50, 2.0};
constexpr int count = doses.size();
constexpr int native_index = count;
constexpr int certified_index = count+1;
constexpr int models = count+2;
using Row = std::array<double, 2*models+3>;

class Sampler {
public:
    Sampler(const Geometry& geometry, Word bond_seed, Word priority_seed)
        : g(geometry), rng(bond_seed), order_rng(priority_seed), signs(g.volume), amplitudes(g.volume),
          priority(4*g.edges.size()), base_probability(4*g.edges.size()),
          detours(g.edges.size()) {
        for (int id = 0; id < int(g.edges.size()); ++id) {
            const auto [a,b] = g.edges[id];
            const int axis = id%3;
            int j = 0;
            for (int transverse = 0; transverse < 3; ++transverse) {
                if (transverse == axis) continue;
                for (int direction : {-1,1}) {
                    const int u = shifted(a,transverse,direction), v = shifted(b,transverse,direction);
                    const int left = direction > 0 ? a : u;
                    const int right = direction > 0 ? b : v;
                    detours[id][j++] = {3*left+transverse,3*u+axis,3*right+transverse};
                    if (g.edges[3*u+axis].b != v) throw std::logic_error("square detour geometry failed");
                }
            }
        }
    }

    Row draw(const std::array<Chain,4>& chains, int last_dose, bool verify) {
        corners.clear();
        for (int v = 0; v < g.volume; ++v) {
            signs[v] = transform({chains[0].spin[v], chains[1].spin[v], chains[2].spin[v], chains[3].spin[v]});
            for (int c = 0; c < 4; ++c) amplitudes[v][c] = std::abs(signs[v][c]);
            if (amplitudes[v][0] == 1) corners.push_back(v);
        }
        edges.clear();
        first.clear();
        native_open.clear();
        physical_id.clear();
        uniforms.clear();
        std::fill(base_probability.begin(),base_probability.end(),0);
        const Word order = order_rng();
        for (int id = 0; id < int(g.edges.size()); ++id) {
            const auto [a,b] = g.edges[id];
            for (int c = 0; c < 4; ++c) {
                const int product = signs[a][c]*signs[b][c];
                if (!product) continue;
                const double weight = std::expm1(2*beta*std::abs(product));
                const int key = 4*id+c;
                priority[key] = hash_var(order+key);
                base_probability[key] = weight/(2+weight);
                const double u = uniform(rng);
                uniforms.push_back(u);
                physical_id.push_back(key);
                int level = 0;
                for (; level < count; ++level) {
                    const double adjusted = doses[level]*weight;
                    if (u < adjusted/(2+adjusted)) break;
                }
                edges.push_back({a,b,c,0,0,product > 0});
                first.push_back(level);
                native_open.push_back(product > 0 && level < count);
            }
        }
        Row row{};
        row[2*models] = edges.size();
        const auto observe = [&](int index, const std::vector<std::uint8_t>& mask) {
            row[models+index] = std::count(mask.begin(), mask.end(), 1);
            const double x = window_path::pruned_contact(g, amplitudes, corners, edges, mask);
            if (!std::isfinite(x) || x < 0) throw std::logic_error("invalid four-window witness");
            if (verify && std::abs(x-contact(g, amplitudes, edges, mask)) > 1e-12)
                throw std::logic_error("pruned and full four-window signatures disagree");
            row[index] = x;
        };
        observe(native_index,native_open);
        certified.resize(edges.size());
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const int key = physical_id[i], color = key%4;
            double none = 1;
            for (const auto path : detours[key/4]) {
                double path_probability = 1;
                for (const int id : path) {
                    const int f = 4*id+color;
                    if (base_probability[f] == 0 || priority[f] <= priority[key]) {
                        path_probability = 0;
                        break;
                    }
                    path_probability *= base_probability[f];
                }
                none *= 1-path_probability;
            }
            const double headroom = 1-none;
            row[2*models+1] += headroom > 0;
            row[2*models+2] += headroom;
            const double p = base_probability[key];
            certified[i] = uniforms[i] < p*(1+headroom)/(1+p*headroom);
            if (certified[i] < (first[i] == 0) || certified[i] > (first[i] < count))
                throw std::logic_error("certified odds failed their bondwise enclosure");
        }
        observe(certified_index,certified);
        open.resize(edges.size());
        for (int index = count-1; index > last_dose; --index) {
            row[index] = -1;
            row[models+index] = -1;
        }
        for (int index = last_dose; index >= 0; --index) {
            for (std::size_t i = 0; i < edges.size(); ++i) open[i] = first[i] <= index;
            observe(index,open);
            if (index < last_dose && row[index] > row[index+1]+1e-12)
                throw std::logic_error("nested independent-edge witnesses failed monotonicity");
        }
        if (row[certified_index]+1e-12 < row[0] || (last_dose == count-1 && row[certified_index] > row[count-1]+1e-12))
            throw std::logic_error("certified witnessed response failed its common-graph enclosure");
        if (last_dose == count-1 && row[native_index] > row[count-1]+1e-12)
            throw std::logic_error("native sign-compatible witness exceeds its unsigned two-dose majorant");
        return row;
    }

private:
    int shifted(int site, int axis, int direction) const {
        const int stride = axis == 0 ? g.side*g.side : axis == 1 ? g.side : 1;
        const int coordinate = (site/stride)%g.side;
        const int wrapped = (coordinate+direction+g.side)%g.side;
        return site+(wrapped-coordinate)*stride;
    }

    const Geometry& g;
    std::mt19937_64 rng, order_rng;
    std::vector<Spin> signs, amplitudes;
    std::vector<int> corners, first, physical_id;
    std::vector<Word> priority;
    std::vector<double> uniforms, base_probability;
    std::vector<std::array<std::array<int,3>,4>> detours;
    std::vector<ColoredEdge> edges;
    std::vector<std::uint8_t> open, native_open, certified;
};
} // namespace rank_dose

int main(int argc, char** argv) {
    try {
        if (argc != 13) throw std::invalid_argument("expected side burn kept dense stride verify output and six seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[2]), kept = std::stoi(argv[3]);
        const int dense_stride = std::stoi(argv[4]);
        const bool verify = std::stoi(argv[5]);
        if ((side != 8 && side != 16 && side != 32) || burn < 0 || kept <= 0 || dense_stride < 0)
            throw std::invalid_argument("invalid sample settings");
        std::array<Word,6> seeds{};
        for (int k = 0; k < 6; ++k) seeds[k] = std::stoull(argv[7+k]);
        const Geometry g(side,true);
        std::array<Chain,4> chains{Chain(g,seeds[0]), Chain(g,seeds[1]), Chain(g,seeds[2]), Chain(g,seeds[3])};
        rank_dose::Sampler sampler(g,seeds[4],seeds[5]);
        std::ofstream stream(argv[6], std::ios::binary);
        stream.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const int last_dose = dense_stride > 0 && k%dense_stride == 0 ? rank_dose::count-1 : 2;
            const auto row = sampler.draw(chains, last_dose, verify && k == 0);
            stream.write(reinterpret_cast<const char*>(row.data()), row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

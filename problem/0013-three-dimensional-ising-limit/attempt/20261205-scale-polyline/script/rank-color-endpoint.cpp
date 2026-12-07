// All physical source relations at the exact corner-unglued FK endpoint.
#include "rank-color-endpoint-sampler.inc"

namespace magnetic_probe {
struct WindowEntry {
    int member;
    int window;
    double weight;
};
}

#include "rank-color-endpoint-source.inc"

#include <memory>

namespace color_endpoint {

constexpr int models = 6, moments = 5, baseline_fields = models*moments+6, fields = baseline_fields+12;
using Data = std::array<double, fields>;
using Mass = magnetic_extension::Mass;

double mean(const Mass& x) {
    double m = 0;
    for (const double value : x) m += value/x.size();
    return m;
}

void record(Data& out, int i, const Mass& x, int n) {
    const double total = mean(x);
    out[i] += total/n;
    out[i+1] += total*total/n;
    out[i+2] += (total > 0)/double(n);
    out[i+3] += x[0]/n;
    out[i+4] += x[0]*x[0]/n;
}

class Trial {
public:
    Trial(const Geometry& g, Word proposal_seed, Word native_seed, int n, bool sensitivity)
        : g(g), source(g), rng(proposal_seed), native_rng(native_seed), n(n), sensitivity(sensitivity),
          edges(4*g.edges.size()), amplitude(g.volume), signs(g.volume) {}

    Data measure(const std::array<Chain, 4>& chains) {
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            signs[i] = transform({chains[0].spin[i], chains[1].spin[i], chains[2].spin[i], chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) amplitude[i][c] = std::abs(signs[i][c]);
            if (amplitude[i][0] == 1) corners.push_back(i);
        }
        std::vector<int> eligible;
        for (int i = 0; i < static_cast<int>(g.edges.size()); ++i) {
            const auto [a,b] = g.edges[i];
            for (int c = 0; c < 4; ++c) {
                const int u = signs[a][c]*signs[b][c];
                if (!u) continue;
                const int id = 4*i+c;
                const double weight = beta*std::abs(u);
                edges[id] = {a, b, c, std::tanh(weight), -std::expm1(-2*weight), u > 0};
                eligible.push_back(id);
            }
        }
        corner_source::ColorSampler sampler(g, amplitude);
        std::unique_ptr<corner_source::ColorSampler> dose10, dose25;
        if (sensitivity) {
            dose10 = std::make_unique<corner_source::ColorSampler>(g, amplitude, 1.10);
            dose25 = std::make_unique<corner_source::ColorSampler>(g, amplitude, 1.25);
        }
        Data out{};
        for (int p = 0; p < n; ++p) {
            std::array<Word, 4> seeds{};
            if (sensitivity) for (auto& seed : seeds) seed = rng();
            const auto draw = sensitivity ? sampler.draw_edges(seeds, true) : sampler.draw_edges(rng);
            Mass floor_one{}, color_one{}, native_one{};
            const auto floor_all = source.sum(amplitude, edges, draw.floor, corners, &floor_one);
            const auto color_all = source.sum(amplitude, edges, draw.fk, corners, &color_one);
            std::vector<int> native;
            for (const int id : eligible) {
                const auto& e = edges[id];
                if (e.compatible && uniform(native_rng) < e.hi) native.push_back(id);
            }
            const auto native_all = source.sum(amplitude, edges, native, corners, &native_one);
            for (int m = 0; m < magnetic_extension::members; ++m) {
                if (floor_all[m] > color_all[m]+1e-12 || floor_one[m] > color_one[m]+1e-12 ||
                    floor_one[m] > floor_all[m]+1e-12 || color_one[m] > color_all[m]+1e-12 ||
                    native_one[m] > native_all[m]+1e-12) {
                    throw std::logic_error("nested source witness enclosure failed");
                }
            }
            if (checked < 2) {
                verify(draw.floor, floor_all, corners);
                verify(draw.fk, color_all, corners);
                verify(native, native_all, corners);
                ++checked;
            }
            record(out, 0, floor_all, n);
            record(out, 5, color_all, n);
            record(out, 10, native_all, n);
            record(out, 15, floor_one, n);
            record(out, 20, color_one, n);
            record(out, 25, native_one, n);
            out[31] += double(draw.floor.size())/n;
            out[32] += double(draw.fk.size())/n;
            out[33] += double(native.size())/n;
            if (sensitivity) {
                const auto a = dose10->draw_edges(seeds, false), b = dose25->draw_edges(seeds, false);
                verify_subset(draw.fk, a.fk);
                verify_subset(a.fk, b.fk);
                const auto x = source.sum(amplitude, edges, a.fk, corners, nullptr);
                const auto y = source.sum(amplitude, edges, b.fk, corners, nullptr);
                for (int m = 0; m < magnetic_extension::members; ++m) {
                    if (color_all[m] > x[m]+1e-12 || x[m] > y[m]+1e-12) {
                        throw std::logic_error("nested dose source enclosure failed");
                    }
                }
                record(out, 36, x, n);
                record(out, 41, y, n);
                out[46] += double(a.fk.size())/n;
                out[47] += double(b.fk.size())/n;
            }
        }
        out[30] = sensitivity ? std::max({sampler.past, dose10->past, dose25->past}) : sampler.past;
        out[34] = eligible.size();
        for (const auto& chain : chains) {
            for (const auto& window : g.windows) {
                double m = 0;
                for (const auto& e : window) m += e.weight*chain.spin[e.site];
                out[35] += m*m/16;
            }
        }
        return out;
    }

private:
    const Geometry& g;
    magnetic_extension::SourceReadout source;
    std::mt19937_64 rng, native_rng;
    int n, checked = 0;
    bool sensitivity;
    std::vector<ColoredEdge> edges;
    std::vector<Spin> amplitude, signs;

    static void verify_subset(const std::vector<int>& low, const std::vector<int>& high) {
        const auto order = [](int a, int b) {
            if (a%4 != b%4) return a%4 < b%4;
            return a < b;
        };
        if (!std::includes(high.begin(), high.end(), low.begin(), low.end(), order)) {
            throw std::logic_error("common CFTP tape failed dose inclusion");
        }
    }

    void verify(const std::vector<int>& open, const Mass& x, const std::vector<int>& corners) const {
        // The older direct reader gives an independent identity-window check.
        // Its unpruned meet-in-the-middle is costly at width 32.
        if (g.side > 16) return;
        std::vector<std::uint8_t> mask(edges.size());
        for (const int id : open) mask[id] = 1;
        if (std::abs(contact(g, amplitude, edges, mask)-x[0]) > 1e-12) {
            throw std::logic_error("optimized and original source span disagree");
        }
        if (corners.size() == 0 && x[0] != 0) throw std::logic_error("a source was read without corner rows");
    }
};

} // namespace color_endpoint

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            corner_source::affine_self_test();
            corner_source::color_self_test();
            return 0;
        }
        if (argc != 12 && argc != 13) throw std::invalid_argument("expected L, six seeds, burn, length, batch, output and optional dose flag");
        const int side = std::stoi(argv[1]);
        if (side != 8 && side != 16 && side != 32) throw std::invalid_argument("unsupported lattice size");
        const Geometry g(side, true);
        std::array<Word, 6> seeds{};
        for (int i = 0; i < 6; ++i) seeds[i] = std::stoull(argv[i+2]);
        std::array<Chain, 4> chains{Chain(g, seeds[0]), Chain(g, seeds[1]), Chain(g, seeds[2]), Chain(g, seeds[3])};
        const int burn = std::stoi(argv[8]), length = std::stoi(argv[9]), proposals = std::stoi(argv[10]);
        if (burn < 0 || length < 1 || proposals < 1) throw std::invalid_argument("invalid sampling budget");
        const bool sensitivity = argc == 13 && std::string_view(argv[12]) == "--doses";
        if (argc == 13 && !sensitivity) throw std::invalid_argument("expected --doses as last argument");
        color_endpoint::Trial trial(g, seeds[4], seeds[5], proposals, sensitivity);
        std::ofstream out(argv[11], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& chain : chains) chain.sweep();
        for (int i = 0; i < length; ++i) {
            for (auto& chain : chains) chain.sweep();
            const auto row = trial.measure(chains);
            const int width = sensitivity ? row.size() : color_endpoint::baseline_fields;
            out.write(reinterpret_cast<const char*>(row.data()), width*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

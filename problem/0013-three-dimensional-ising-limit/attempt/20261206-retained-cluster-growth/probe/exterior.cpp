#include <bit>
#include <iomanip>
#include <limits>
#include <map>
#include <numeric>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-exterior.hpp"

namespace {

constexpr std::array tile_widths{2, 4, 8};
constexpr std::array graph_names{"p75", "native"};

struct Partner {
    int contacts = 0;
    std::uint32_t left_mass = 0, right_mass = 0;
    bool star = false, fixed_star = false;
};

using Partners = std::unordered_map<PairKey, Partner>;

PairKey key_for(ExteriorSite left, ExteriorSite right) {
    return (static_cast<PairKey>(left.label) << 32) | right.label;
}

void add_contact(Partners& contacts, PairKey key, ExteriorSite left, ExteriorSite right) {
    auto [entry, inserted] = contacts.try_emplace(key);
    auto& partner = entry->second;
    if (inserted) {
        partner.left_mass = left.mass;
        partner.right_mass = right.mass;
    }
    ++partner.contacts;
}

class Tiles {
public:
    void prepare(const ExteriorSite* face, int side, int width, std::uint32_t cutoff) {
        labels.clear();
        offsets.assign(1, 0);
        std::array<ExteriorSite, 64> scratch{};
        for (int x = 0; x < side; x += width)
            for (int y = 0; y < side; y += width) {
                auto end = scratch.begin();
                for (int u = 0; u < width; ++u)
                    for (int v = 0; v < width; ++v) {
                        const auto site = face[(x + u) * side + y + v];
                        if (site.mass > cutoff) *end++ = site;
                    }
                std::sort(scratch.begin(), end, [](auto a, auto b) { return a.label < b.label; });
                end = std::unique(scratch.begin(), end, [](auto a, auto b) { return a.label == b.label; });
                labels.insert(labels.end(), scratch.begin(), end);
                offsets.push_back(static_cast<int>(labels.size()));
            }
    }

    std::vector<ExteriorSite> labels;
    std::vector<int> offsets;
};

Partners tile_contacts(const Tiles& left, const Tiles& right) {
    Partners contacts;
    for (std::size_t tile = 1; tile < left.offsets.size(); ++tile)
        for (int a = left.offsets[tile - 1]; a < left.offsets[tile]; ++a)
            for (int b = right.offsets[tile - 1]; b < right.offsets[tile]; ++b) {
                const auto l = left.labels[a], r = right.labels[b];
                add_contact(contacts, key_for(l, r), l, r);
            }
    return contacts;
}

struct Bin {
    std::int64_t mass = 0;
    double w1 = 0, w2 = 0;
};

using Bins = std::map<std::pair<int, int>, Bin>;

std::int64_t mass_product(const Partner& pair) {
    return static_cast<std::int64_t>(pair.left_mass) * pair.right_mass;
}

void add_bin(Bins& bins, const Partner& pair) {
    auto& bin = bins[{std::bit_width(pair.left_mass) - 1, std::bit_width(pair.right_mass) - 1}];
    const auto weight = mass_product(pair);
    bin.mass += weight;
    const double first = static_cast<double>(weight) * pair.contacts;
    bin.w1 += first;
    bin.w2 += first * pair.contacts;
}

struct SiteScores {
    Bins heavy;
    std::int64_t all_any = 0, heavy_three = 0, heavy_star = 0, heavy_fixed_star = 0;
};

SiteScores compare_sites(const ExteriorSite* left, const ExteriorSite* right, int side,
                         std::uint32_t cutoff) {
    std::vector<PairKey> heavy_labels(side * side);
    Partners contacts;
    for (int i = 0; i < side * side; ++i) {
        const auto key = key_for(left[i], right[i]);
        add_contact(contacts, key, left[i], right[i]);
        if (left[i].mass > cutoff && right[i].mass > cutoff) heavy_labels[i] = key;
    }
    for (int i = 0; i + 1 < side; ++i)
        for (int j = 0; j + 1 < side; ++j) {
            const int base = i * side + j;
            const std::array labels{heavy_labels[base], heavy_labels[base + 1],
                                    heavy_labels[base + side], heavy_labels[base + side + 1]};
            for (int skip = 0; skip < 4; ++skip) {
                const auto key = labels[(skip + 1) % 4];
                if (key && key == labels[(skip + 2) % 4] && key == labels[(skip + 3) % 4]) {
                    auto& pair = contacts.at(key);
                    pair.star = true;
                    // Top-left, top-right and bottom-left, at every tile origin.
                    if (skip == 3) pair.fixed_star = true;
                }
            }
        }
    SiteScores scores;
    for (const auto& entry : contacts) {
        const auto& pair = entry.second;
        const auto weight = mass_product(pair);
        scores.all_any += weight;
        if (pair.left_mass <= cutoff || pair.right_mass <= cutoff) continue;
        add_bin(scores.heavy, pair);
        if (pair.contacts >= 3) scores.heavy_three += weight;
        if (pair.star) {
            if (pair.contacts < 3) throw std::runtime_error("local witness lacks three matched sites");
            scores.heavy_star += weight;
        }
        if (pair.fixed_star) scores.heavy_fixed_star += weight;
    }
    return scores;
}

void write_bins(std::ostream& out, const Bins& bins, int sample, int left, int right,
                int axis, int graph, int width) {
    for (const auto& [mass_bin, value] : bins)
        out << sample << ',' << left << ',' << right << ',' << axis << ',' << graph_names[graph]
            << ',' << width << ',' << mass_bin.first << ',' << mass_bin.second << ',' << value.mass
            << ',' << value.w1 << ',' << value.w2 << '\n';
}

void capture(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("capture expects side seed burn kept trace audit shadow-seed");
    const int side = std::stoi(argv[2]), burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
    const auto seed = std::stoull(argv[3]), shadow = std::stoull(argv[8]);
    std::ofstream trace(argv[6], std::ios::binary), audit(argv[7]);
    trace.exceptions(std::ios::failbit | std::ios::badbit);
    audit.exceptions(std::ios::failbit | std::ios::badbit);
    audit << std::setprecision(std::numeric_limits<double>::max_digits10);
    ExteriorTrace buffer(side);
    active_exterior_trace = &buffer;
    active_exterior_output = &trace;
    Chain chain(side, seed, true, true);
    LayerObserver observer(side, shadow, audit, false);
    observer.write_header();
    for (int i = 0; i < burn; ++i) chain.sweep();
    for (int i = 0; i < kept; ++i) chain.observe_layers(observer);
}

void analyze(int argc, char** argv) {
    if (argc != 10) throw std::invalid_argument("analyze expects side kept sites moments trace0 trace1 trace2 trace3");
    const int side = std::stoi(argv[2]), kept = std::stoi(argv[3]);
    const auto cutoff = static_cast<std::uint32_t>(std::sqrt(2 * side));
    std::ofstream sites(argv[4]), moments(argv[5]);
    sites.exceptions(std::ios::failbit | std::ios::badbit);
    moments.exceptions(std::ios::failbit | std::ios::badbit);
    sites << "sample,left_chain,right_chain,axis,graph,all_any,heavy_three,heavy_star,heavy_fixed_star\n";
    moments << std::setprecision(std::numeric_limits<double>::max_digits10)
            << "sample,left_chain,right_chain,axis,graph,tile,left_mass_bin,right_mass_bin,event,w1,w2\n";
    constexpr int chain_count = 4;
    std::vector<ExteriorTrace> traces;
    std::array<std::ifstream, chain_count> inputs;
    for (int i = 0; i < chain_count; ++i) {
        inputs[i].open(argv[6 + i], std::ios::binary);
        inputs[i].exceptions(std::ios::failbit | std::ios::badbit);
        traces.emplace_back(side);
    }
    using TileScales = std::array<Tiles, tile_widths.size()>;
    std::array<std::array<TileScales, 2>, chain_count> tiles;
    for (int sample = 0; sample < kept; ++sample) {
        for (int i = 0; i < chain_count; ++i) traces[i].read(inputs[i]);
        for (int graph = 0; graph < exterior_arms; ++graph)
            for (int axis = 0; axis < exterior_axes; ++axis) {
                for (int i = 0; i < chain_count; ++i)
                    for (int sign = 0; sign < 2; ++sign)
                        for (std::size_t width = 0; width < tile_widths.size(); ++width)
                            tiles[i][sign][width].prepare(traces[i].face(graph, axis, sign), side,
                                                          tile_widths[width], cutoff);
                for (int left = 0; left < chain_count; ++left)
                    for (int right = 0; right < chain_count; ++right) {
                        if (left == right) continue;
                        const auto score = compare_sites(traces[left].face(graph, axis, 1),
                                                         traces[right].face(graph, axis, 0), side, cutoff);
                        sites << sample << ',' << left << ',' << right << ',' << axis << ',' << graph_names[graph]
                              << ',' << score.all_any << ',' << score.heavy_three << ',' << score.heavy_star
                              << ',' << score.heavy_fixed_star << '\n';
                        write_bins(moments, score.heavy, sample, left, right, axis, graph, 1);
                        for (std::size_t width = 0; width < tile_widths.size(); ++width) {
                            Bins bins;
                            const auto pairs = tile_contacts(tiles[left][1][width], tiles[right][0][width]);
                            for (const auto& entry : pairs) add_bin(bins, entry.second);
                            write_bins(moments, bins, sample, left, right, axis, graph, tile_widths[width]);
                        }
                    }
            }
    }
}

#include "exterior-charge.inc"
#include "free-face-ball.inc"

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc < 2) throw std::invalid_argument("expected capture, analyze, charge or ball");
        const std::string mode(argv[1]);
        if (mode == "capture") capture(argc, argv);
        else if (mode == "analyze") analyze(argc, argv);
        else if (mode == "charge") charge_exteriors(argc, argv);
        else if (mode == "ball") analyze_free_face_ball(argc, argv);
        else throw std::invalid_argument("expected capture, analyze, charge or ball");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}

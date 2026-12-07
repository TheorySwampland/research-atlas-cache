#include <iomanip>
#include <limits>
#include <map>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-collar.hpp"

namespace {

constexpr int chain_count = 4;
constexpr int face_count = 12;
constexpr int tile_width = 4;

struct Site {
    std::uint32_t label = 0, mass = 0;
};

class Traces {
public:
    explicit Traces(int side) : side_(side), child_(side / 2), area_(child_ * child_),
        depth_{0, 4, 8, child_}, faces_(depth_.size() * face_count * 2 * area_) {
        for (std::size_t d = 0; d < depth_.size(); ++d) {
            for (int face = 0; face < face_count; ++face) {
                const int axis = face / 4;
                std::array<int, 3> origin{};
                origin[(axis + 1) % 3] = (face % 4 / 2) * child_;
                origin[(axis + 2) % 3] = (face % 2) * child_;
                for (int arm = 0; arm < 2; ++arm) {
                    origin[axis] = arm == 0 ? child_ - depth_[d] : depth_[d];
                    boxes_[origin].push_back({d, face, arm});
                }
            }
        }
    }

    const auto& depths() const { return depth_; }
    const auto* face(std::size_t depth, int face_id, int arm) const {
        return faces_.data() + ((depth * face_count + face_id) * 2 + arm) * area_;
    }

    void capture(const std::vector<std::uint8_t>& mask, Chain& local) {
        std::vector<std::uint8_t> piece(child_ * area_);
        const int cutoff = static_cast<int>(std::sqrt(side_));
        for (const auto& [origin, reports] : boxes_) {
            for (int x = 0; x < child_; ++x) {
                for (int y = 0; y < child_; ++y) {
                    const int start = ((origin[0] + x) * side_ + origin[1] + y) * side_ + origin[2];
                    std::copy_n(mask.begin() + start, child_, piece.begin() + (x * child_ + y) * child_);
                }
            }
            auto& forest = local.collar_partition(piece);
            for (const auto& [depth, face_id, arm] : reports) {
                auto* trace = faces_.data() + ((depth * face_count + face_id) * 2 + arm) * area_;
                const int axis = face_id / 4;
                std::array<int, 3> xyz{};
                xyz[axis] = arm == 0 ? child_ - 1 : 0;
                for (int u = 0; u < child_; ++u) {
                    xyz[(axis + 1) % 3] = u;
                    for (int v = 0; v < child_; ++v) {
                        xyz[(axis + 2) % 3] = v;
                        const int site = (xyz[0] * child_ + xyz[1]) * child_ + xyz[2];
                        const int root = forest.root(site);
                        const int mass = forest.mass(root);
                        trace[u * child_ + v] = mass > cutoff
                            ? Site{static_cast<std::uint32_t>(root + 1), static_cast<std::uint32_t>(mass)} : Site{};
                    }
                }
            }
        }
    }

    void write(std::ostream& out) const {
        out.write(reinterpret_cast<const char*>(faces_.data()), faces_.size() * sizeof(Site));
    }

    void read(std::istream& in) {
        in.read(reinterpret_cast<char*>(faces_.data()), faces_.size() * sizeof(Site));
    }

private:
    struct Report { std::size_t depth; int face, arm; };
    int side_, child_, area_;
    std::array<int, 4> depth_;
    std::map<std::array<int, 3>, std::vector<Report>> boxes_;
    std::vector<Site> faces_;
};

struct Contacts {
    std::int64_t mass_product;
    int sites;
};

struct Scores {
    std::int64_t any = 0, three = 0, tiled = 0;
    int pairs = 0, pairs_three = 0;
    double direct = 0;
};

PairKey key(Site a, Site b) { return (static_cast<PairKey>(a.label) << 32) | b.label; }
std::int64_t mass_product(Site a, Site b) { return std::int64_t(a.mass) * b.mass; }

using Tile = std::array<Site, tile_width * tile_width>;

int prepare_tile(Tile& tile, const Site* face, int side, int u, int v) {
    int count = 0;
    for (int i = 0; i < tile_width; ++i)
        for (int j = 0; j < tile_width; ++j) {
            const auto site = face[(u + i) * side + v + j];
            if (site.label) tile[count++] = site;
        }
    const auto end = tile.begin() + count;
    std::sort(tile.begin(), end, [](Site a, Site b) { return a.label < b.label; });
    return static_cast<int>(std::unique(tile.begin(), end, [](Site a, Site b) { return a.label == b.label; }) - tile.begin());
}

Scores measure(const Site* a, const Site* b, int side, const std::vector<double>& weight) {
    std::unordered_map<PairKey, Contacts> contacts;
    std::unordered_map<PairKey, std::int64_t> tile_contacts;
    for (int i = 0; i < side * side; ++i) {
        if (!a[i].label || !b[i].label) continue;
        const auto [it, fresh] = contacts.try_emplace(key(a[i], b[i]), Contacts{mass_product(a[i], b[i]), 0});
        ++it->second.sites;
    }
    Tile a_tile{}, b_tile{};
    for (int u = 0; u < side; u += tile_width)
        for (int v = 0; v < side; v += tile_width) {
            const int a_count = prepare_tile(a_tile, a, side, u, v);
            const int b_count = prepare_tile(b_tile, b, side, u, v);
            for (int i = 0; i < a_count; ++i)
                for (int j = 0; j < b_count; ++j)
                    tile_contacts.try_emplace(key(a_tile[i], b_tile[j]), mass_product(a_tile[i], b_tile[j]));
        }
    Scores result;
    for (const auto& entry : contacts) {
        const auto& pair = entry.second;
        result.any += pair.mass_product;
        result.direct += 2 * pair.mass_product * weight[pair.sites];
        ++result.pairs;
        if (pair.sites >= 3) {
            result.three += pair.mass_product;
            ++result.pairs_three;
        }
    }
    for (const auto& entry : tile_contacts) result.tiled += entry.second;
    if (result.three > result.any || result.any > result.tiled)
        throw std::runtime_error("inconsistent collar contact mass");
    return result;
}

void capture(int argc, char** argv) {
    if (argc != 8) throw std::invalid_argument("capture expects side seed burn kept traces replay");
    const int side = std::stoi(argv[2]), burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
    const auto seed = std::stoull(argv[3]);
    if (side < 32 || side > 128 || (side & (side - 1)) || burn < 0 || kept <= 0)
        throw std::invalid_argument("invalid collar parameters");
    std::ofstream trace(argv[6], std::ios::binary), replay(argv[7]);
    trace.exceptions(std::ios::failbit | std::ios::badbit);
    replay.exceptions(std::ios::failbit | std::ios::badbit);
    Chain host(side, seed, true, true), local(side / 2, 0, true, true);
    Traces traces(side);
    std::vector<std::uint8_t> mask;
    for (int i = 0; i < burn; ++i) host.sweep();
    for (int i = 0; i < kept; ++i) {
        host.capture(mask, replay);
        traces.capture(mask, local);
        traces.write(trace);
    }
}

void analyze(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("analyze expects side kept results trace0 trace1 trace2 trace3");
    const int side = std::stoi(argv[2]), kept = std::stoi(argv[3]), child = side / 2;
    std::vector<double> weight(child * child + 1);
    for (std::size_t i = 0; i < weight.size(); ++i) weight[i] = std::tanh(beta * i);
    std::ofstream out(argv[4]);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(std::numeric_limits<double>::max_digits10);
    out << "sample,left_chain,right_chain,face,depth,any,three,tile4,pairs,pairs_three,direct\n";
    std::array<std::ifstream, chain_count> inputs;
    std::vector<Traces> traces;
    for (int chain = 0; chain < chain_count; ++chain) {
        inputs[chain].open(argv[5 + chain], std::ios::binary);
        inputs[chain].exceptions(std::ios::failbit | std::ios::badbit);
        traces.emplace_back(side);
    }
    const auto& depths = traces.front().depths();
    for (int sample = 0; sample < kept; ++sample) {
        for (int chain = 0; chain < chain_count; ++chain) traces[chain].read(inputs[chain]);
        for (int left = 0; left < chain_count; ++left)
            for (int right = 0; right < chain_count; ++right)
                for (int face = 0; face < face_count; ++face)
                    for (std::size_t d = 0; d < depths.size(); ++d) {
                        if (left == right && depths[d] != child) continue;
                        const auto result = measure(traces[left].face(d, face, 0), traces[right].face(d, face, 1), child, weight);
                        out << sample << ',' << left << ',' << right << ',' << face << ',' << depths[d]
                            << ',' << result.any << ',' << result.three << ',' << result.tiled << ',' << result.pairs
                            << ',' << result.pairs_three << ',' << result.direct << '\n';
                    }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc < 2) throw std::invalid_argument("expected capture or analyze");
        const std::string mode(argv[1]);
        if (mode == "capture") capture(argc, argv);
        else if (mode == "analyze") analyze(argc, argv);
        else throw std::invalid_argument("expected capture or analyze");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

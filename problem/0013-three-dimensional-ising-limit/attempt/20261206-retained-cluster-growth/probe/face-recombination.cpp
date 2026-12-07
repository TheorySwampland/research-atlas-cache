#include <bit>
#include <iomanip>
#include <limits>
#include <numeric>
#include <unordered_map>

#define FK_PARENT_PRUNE_LIBRARY
#include "instrumented-face-recombination.hpp"

namespace {

struct Contact {
    std::int64_t weight = 0;
    int multiplicity = 0, small_bin = 0, large_bin = 0;
    int star_witnesses = 0;
    bool retained = false;
};

struct Collision {
    double first = 0, second = 0;

    void add(std::int64_t weight, double triples) {
        first += weight * triples;
        second += weight * triples * triples;
    }

    double lower() const { return second > 0 ? first * first / second : 0; }
};

struct Metrics {
    std::int64_t ab_any = 0, ab_three = 0, ab_star = 0;
    int pairs_any = 0, pairs_three = 0, pairs_star = 0;
    double direct = 0, collision_binned = 0;
    Collision collision;

    void write(std::ostream& out) const {
        out << ',' << ab_any << ',' << ab_three << ',' << ab_star
            << ',' << pairs_any << ',' << pairs_three << ',' << pairs_star
            << ',' << direct << ',' << collision.first << ',' << collision.second
            << ',' << collision.lower() << ',' << collision_binned;
    }
};

struct FaceMetrics {
    Metrics all, retained;
};

constexpr int face_mass_bins = 24;

struct BinnedMoments {
    std::int64_t ab_three = 0, ab_star = 0;
    Collision triple, star;
};

using FaceBins = std::array<BinnedMoments, face_mass_bins * face_mass_bins>;

template<class Label, class Witness>
void visit_local_witnesses(int width, Label label, Witness record) {
    for (int i = 0; i + 1 < width; ++i)
        for (int j = 0; j + 1 < width; ++j) {
            const int corner = i * width + j;
            const std::array square{label(corner), label(corner + 1), label(corner + width), label(corner + width + 1)};
            for (int skip = 0; skip < 4; ++skip) {
                const auto key = square[(skip + 1) % 4];
                if (key && key == square[(skip + 2) % 4] && key == square[(skip + 3) % 4]) record(key);
            }
        }
}

using OneSideCounts = std::unordered_map<std::uint32_t, int>;

OneSideCounts one_side_counts(const TraceSite* face, int width, bool left) {
    OneSideCounts counts;
    visit_local_witnesses(width,
        [&](int i) { return left ? face[i].left & ~trace_retained : face[i].right; },
        [&](std::uint32_t id) { ++counts[id]; });
    return counts;
}

FaceMetrics measure_face(const TraceSite* left, const TraceSite* right, int width, bool matched,
                         FaceBins* moments = nullptr, const OneSideCounts* left_counts = nullptr,
                         const OneSideCounts* right_counts = nullptr, double* normalized_dot = nullptr) {
    std::unordered_map<PairKey, Contact> contacts;
    std::vector<PairKey> labels(width * width);
    for (int i = 0; i < width * width; ++i) {
        const auto a = left[i].left & ~trace_retained, b = right[i].right;
        if (!a || !b) continue;
        const auto key = (static_cast<PairKey>(a) << 32) | b;
        labels[i] = key;
        auto [entry, inserted] = contacts.try_emplace(key);
        auto& pair = entry->second;
        const bool retained = matched && (left[i].left & trace_retained);
        if (inserted) {
            const auto a_mass = left[i].left_mass, b_mass = right[i].right_mass;
            pair.weight = static_cast<std::int64_t>(a_mass) * b_mass;
            pair.small_bin = static_cast<int>(std::bit_width(std::min(a_mass, b_mass))) - 1;
            pair.large_bin = static_cast<int>(std::bit_width(std::max(a_mass, b_mass))) - 1;
            pair.retained = retained;
        } else if (pair.retained != retained) {
            throw std::runtime_error("inconsistent P75 membership on a physical face");
        }
        ++pair.multiplicity;
    }

    visit_local_witnesses(width, [&](int i) { return labels[i]; },
                          [&](PairKey key) { ++contacts.at(key).star_witnesses; });

    FaceMetrics result;
    FaceBins all_bins{}, retained_bins{};
    auto add = [](Metrics& metrics, BinnedMoments& bin, const Contact& pair) {
        const double n = pair.multiplicity;
        metrics.ab_any += pair.weight;
        ++metrics.pairs_any;
        metrics.direct += 2 * pair.weight * std::tanh(beta * n);
        if (n >= 3) {
            metrics.ab_three += pair.weight;
            ++metrics.pairs_three;
            const double triples = n * (n - 1) * (n - 2) / 6;
            metrics.collision.add(pair.weight, triples);
            bin.triple.add(pair.weight, triples);
            bin.ab_three += pair.weight;
        }
        if (pair.star_witnesses > 0) {
            if (n < 3) throw std::runtime_error("three-site witness lacks three physical contacts");
            metrics.ab_star += pair.weight;
            ++metrics.pairs_star;
            bin.star.add(pair.weight, pair.star_witnesses);
            bin.ab_star += pair.weight;
        }
    };
    for (const auto& [key, pair] : contacts) {
        const int bin = pair.small_bin * face_mass_bins + pair.large_bin;
        add(result.all, all_bins[bin], pair);
        if (pair.retained) add(result.retained, retained_bins[bin], pair);
        if (normalized_dot && pair.star_witnesses && (!matched || pair.retained)) {
            const int a = left_counts->at(static_cast<std::uint32_t>(key >> 32));
            const int b = right_counts->at(static_cast<std::uint32_t>(key));
            if (pair.star_witnesses > std::min(a, b))
                throw std::runtime_error("shared local labels exceed a whole trace");
            *normalized_dot += pair.weight * pair.star_witnesses / std::sqrt(static_cast<double>(a) * b);
        }
    }
    for (const auto& bin : all_bins) result.all.collision_binned += bin.triple.lower();
    for (const auto& bin : retained_bins) result.retained.collision_binned += bin.triple.lower();
    if (moments) *moments = matched ? retained_bins : all_bins;
    return result;
}

void capture_sample(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("capture expects side seed burn kept trace audit shadow-seed");
    const int side = std::stoi(argv[2]), burn = std::stoi(argv[4]), kept = std::stoi(argv[5]);
    const auto seed = std::stoull(argv[3]), shadow_seed = std::stoull(argv[8]);
    std::ofstream trace(argv[6], std::ios::binary), audit(argv[7]);
    trace.exceptions(std::ios::failbit | std::ios::badbit);
    audit.exceptions(std::ios::failbit | std::ios::badbit);
    audit << std::setprecision(std::numeric_limits<double>::max_digits10);
    FaceTrace frame(side / 2);
    active_face_trace = &frame;
    active_face_output = &trace;
    Chain chain(side, seed, true, true);
    LayerObserver observer(side, shadow_seed, audit, false, false, false, true);
    observer.write_header();
    for (int i = 0; i < burn; ++i) chain.sweep();
    for (int i = 0; i < kept; ++i) chain.observe_layers(observer);
}

void analyze(int argc, char** argv) {
    if (argc < 9 || argc > 11)
        throw std::invalid_argument("analyze expects side kept output trace0 trace1 trace2 trace3 [moments [dot]]");
    const int child = std::stoi(argv[2]) / 2, kept = std::stoi(argv[3]);
    std::ofstream out(argv[4]);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(std::numeric_limits<double>::max_digits10);
    out << "sample,left_chain,right_chain,face";
    for (const auto* arm : {"all", "retained"})
        for (const auto* field : {"ab_any", "ab_three", "ab_star", "pairs_any", "pairs_three", "pairs_star",
                                  "direct", "triple_w1", "triple_w2", "collision", "collision_binned"})
            out << ',' << arm << '_' << field;
    out << '\n';
    const bool collect_moments = argc >= 10 && std::string(argv[9]) != "-";
    const bool collect_dot = argc == 11;
    std::ofstream moments;
    if (collect_moments) {
        moments.open(argv[9]);
        moments.exceptions(std::ios::failbit | std::ios::badbit);
        moments << std::setprecision(std::numeric_limits<double>::max_digits10);
        moments << "sample,left_chain,right_chain,face,small_mass_bin,large_mass_bin,"
                   "ab_three,ab_star,triple_w1,triple_w2,star_w1,star_w2\n";
    }
    std::ofstream dot;
    if (collect_dot) {
        dot.open(argv[10]);
        dot.exceptions(std::ios::failbit | std::ios::badbit);
        dot << std::setprecision(std::numeric_limits<double>::max_digits10)
            << "sample,left_chain,right_chain,face,ab_star,normalized_dot\n";
    }
    FaceBins bins{};
    constexpr int count = 4;
    std::array<std::ifstream, count> input;
    std::vector<FaceTrace> traces;
    for (int i = 0; i < count; ++i) {
        input[i].open(argv[5 + i], std::ios::binary);
        input[i].exceptions(std::ios::failbit | std::ios::badbit);
        traces.emplace_back(child);
    }
    for (int sample = 0; sample < kept; ++sample) {
        for (int i = 0; i < count; ++i) traces[i].read(input[i]);
        std::array<std::array<OneSideCounts, trace_face_count>, count> left_counts, right_counts;
        if (collect_dot)
            for (int chain = 0; chain < count; ++chain)
                for (int face = 0; face < trace_face_count; ++face) {
                    left_counts[chain][face] = one_side_counts(traces[chain].face(face), child, true);
                    right_counts[chain][face] = one_side_counts(traces[chain].face(face), child, false);
                }
        for (int left = 0; left < count; ++left)
            for (int right = 0; right < count; ++right)
                for (int face = 0; face < trace_face_count; ++face) {
                    double normalized_dot = 0;
                    const auto metrics = measure_face(traces[left].face(face), traces[right].face(face),
                        child, left == right, collect_moments ? &bins : nullptr,
                        collect_dot ? &left_counts[left][face] : nullptr,
                        collect_dot ? &right_counts[right][face] : nullptr, collect_dot ? &normalized_dot : nullptr);
                    out << sample << ',' << left << ',' << right << ',' << face;
                    metrics.all.write(out);
                    metrics.retained.write(out);
                    out << '\n';
                    if (collect_dot) {
                        const auto weight = (left == right ? metrics.retained : metrics.all).ab_star;
                        if (normalized_dot > weight * (1 + 1e-12))
                            throw std::runtime_error("normalized local witness score exceeds deduplicated mass");
                        dot << sample << ',' << left << ',' << right << ',' << face << ',' << weight
                            << ',' << normalized_dot << '\n';
                    }
                    if (collect_moments)
                        for (std::size_t i = 0; i < bins.size(); ++i) {
                            const auto& bin = bins[i];
                            if (!bin.ab_three) continue;
                            moments << sample << ',' << left << ',' << right << ',' << face << ','
                                    << i / face_mass_bins << ',' << i % face_mass_bins
                                    << ',' << bin.ab_three << ',' << bin.ab_star
                                    << ',' << bin.triple.first << ',' << bin.triple.second
                                    << ',' << bin.star.first << ',' << bin.star.second << '\n';
                        }
                }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc < 2) throw std::invalid_argument("expected capture or analyze");
        const std::string mode(argv[1]);
        if (mode == "capture") capture_sample(argc, argv);
        else if (mode == "analyze") analyze(argc, argv);
        else throw std::invalid_argument("expected capture or analyze");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}

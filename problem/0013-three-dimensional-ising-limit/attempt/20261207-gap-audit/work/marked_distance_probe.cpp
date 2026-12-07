// Distances between the two marked components of the total odd graph.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

namespace {
constexpr std::array<int, 3> radii{1, 2, 4};
constexpr int beyond_cutoff = radii.back() + 1;
constexpr int fixed_fields = 5;
constexpr int fields_per_radius = 6;
using Observation = std::array<double, fixed_fields + fields_per_radius * radii.size()>;

// Each search needs only the first hit within the largest recorded radius.
class DistanceSearch {
public:
    explicit DistanceSearch(int width)
        : width_(width), plane_(width * width), distance_(plane_ * width, -1) {}

    int nearest(const vector<int>& sources, const vector<unsigned char>& is_target) {
        std::fill(distance_.begin(), distance_.end(), -1);
        queue_ = sources;
        for (int site : sources) {
            distance_[site] = 0;
        }
        for (size_t index = 0; index < queue_.size(); ++index) {
            const int site = queue_[index];
            if (is_target[site]) {
                return distance_[site];
            }
            if (distance_[site] == radii.back()) {
                continue;
            }

            const int x = site % width_;
            const int y = site / width_ % width_;
            const int z = site / plane_;
            const int next_distance = distance_[site] + 1;
            if (x > 0) visit(site - 1, next_distance);
            if (x + 1 < width_) visit(site + 1, next_distance);
            if (y > 0) visit(site - width_, next_distance);
            if (y + 1 < width_) visit(site + width_, next_distance);
            if (z > 0) visit(site - plane_, next_distance);
            if (z + 1 < width_) visit(site + plane_, next_distance);
        }
        return beyond_cutoff;
    }

private:
    void visit(int site, int distance) {
        if (distance_[site] < 0) {
            distance_[site] = distance;
            queue_.push_back(site);
        }
    }

    int width_;
    int plane_;
    vector<signed char> distance_;
    vector<int> queue_;
};

vector<Site> magnetic_window(int width) {
    vector<double> profile(width);
    for (int x = 0; x < width; ++x) {
        const double coordinate = (2 * x + 1 - width) / (0.9 * width);
        if (std::abs(coordinate) < 1) {
            profile[x] = std::exp(1.0 - 1.0 / (1.0 - coordinate * coordinate));
        }
    }

    vector<Site> window;
    double total_weight = 0;
    for (int z = 0; z < width; ++z) {
        for (int y = 0; y < width; ++y) {
            for (int x = 0; x < width; ++x) {
                const double weight = profile[x] * profile[y] * profile[z];
                if (weight > 0) {
                    window.push_back({(z * width + y) * width + x, weight});
                    total_weight += weight;
                }
            }
        }
    }
    for (auto& site : window) {
        site.weight /= total_weight;
    }
    return window;
}
} // namespace

int main(int argc, char** argv) {
    if (argc != 5) {
        return 1;
    }
    const int width = std::stoi(argv[1]);
    const int chain = std::stoi(argv[2]);
    const int warmup = std::stoi(argv[3]);
    const int sweeps = std::stoi(argv[4]);
    if (width < 4 || width > 64 || chain < 0 || warmup < 0 || sweeps < 1) {
        return 2;
    }

    std::mt19937_64 rng(0xc5148de37ULL + Bits(width) * 78791 + Bits(chain) * 220823);
    constexpr double coupling = 0.221654626;
    Sample red(width, width - 1, 1, false, coupling, rng(), chain % 2 == 0);
    Sample blue(width, width - 1, 1, false, coupling, rng(), chain % 2 != 0);
    const auto window = magnetic_window(width);
    const int site_count = red.size;
    Components red_current(site_count), blue_current(site_count);
    Components positive_union(site_count), total_odd(site_count);
    vector<unsigned char> red_positive, blue_positive;
    vector<int> first_sites, first_interior;
    vector<unsigned char> second_sites(site_count), second_interior(site_count);
    DistanceSearch search(width);
    std::array<Observation, 3> totals{};

    for (int sweep = -warmup; sweep < sweeps; ++sweep) {
        red.sweep();
        blue.sweep();
        if (sweep < 0) {
            continue;
        }
        const auto red_pair = magnetic_pair(red, window, rng);
        const auto blue_pair = magnetic_pair(blue, window, rng);
        const double weight = red_pair.mass * blue_pair.mass;

        red_current.reset();
        blue_current.reset();
        positive_union.reset();
        total_odd.reset();
        red.add_current(red_current, red_pair.a, red_pair.b, &red_positive);
        blue.add_current(blue_current, blue_pair.a, blue_pair.b, &blue_positive);
        for (size_t edge = 0; edge < red_positive.size(); ++edge) {
            const auto [start, end] = red.edges[edge];
            if (red_positive[edge] || blue_positive[edge]) {
                positive_union.join(start, end);
            }
            if (red.odd[edge] != blue.odd[edge]) {
                total_odd.join(start, end);
            }
        }

        const std::array<int, 4> marks{red_pair.a, red_pair.b, blue_pair.a, blue_pair.b};
        const int first_root = total_odd.root(red_pair.a);
        int second_root = -1;
        int mark_separation = width;
        for (size_t i = 0; i < marks.size(); ++i) {
            const int root = total_odd.root(marks[i]);
            if (root != first_root) {
                second_root = root;
            }
            for (size_t j = 0; j < i; ++j) {
                mark_separation = std::min(mark_separation, site_distance(width, marks[i], marks[j], true));
            }
        }
        const bool one_component = second_root < 0;
        const bool across = first_root != total_odd.root(red_pair.b);
        const bool connected = positive_union.root(red_pair.a) == positive_union.root(blue_pair.a);
        int nearest = beyond_cutoff;
        int nearest_interior = beyond_cutoff;
        if (!one_component) {
            first_sites.clear();
            first_interior.clear();
            std::fill(second_sites.begin(), second_sites.end(), 0);
            std::fill(second_interior.begin(), second_interior.end(), 0);
            for (int site = 0; site < site_count; ++site) {
                const int root = total_odd.root(site);
                if (root != first_root && root != second_root) {
                    continue;
                }
                const bool interior = std::all_of(marks.begin(), marks.end(), [&](int mark) {
                    return 8 * site_distance(width, mark, site, true) >= width;
                });
                if (root == first_root) {
                    first_sites.push_back(site);
                    if (interior) first_interior.push_back(site);
                } else {
                    second_sites[site] = true;
                    second_interior[site] = interior;
                }
            }
            nearest = search.nearest(first_sites, second_sites);
            nearest_interior = search.nearest(first_interior, second_interior);
        }

        // The second field becomes the sum of squared magnetic weights after accumulation.
        Observation observation{1.0, weight, double(connected), double(one_component), double(across)};
        for (size_t i = 0; i < radii.size(); ++i) {
            const bool near = nearest <= radii[i];
            const bool inner = nearest_interior <= radii[i];
            const size_t start = fixed_fields + fields_per_radius * i;
            observation[start] = near;
            observation[start + 1] = inner;
            observation[start + 2] = near && across;
            observation[start + 3] = inner && across;
            observation[start + 4] = near && connected;
            observation[start + 5] = inner && connected;
        }
        const std::array<bool, 3> selected{true, 8 * mark_separation >= width, 4 * mark_separation >= width};
        for (size_t group = 0; group < selected.size(); ++group) {
            if (selected[group]) {
                for (size_t field = 0; field < observation.size(); ++field) {
                    totals[group][field] += weight * observation[field];
                }
            }
        }
    }

    std::cout << std::setprecision(17) << width << ' ' << chain << ' ' << warmup << ' ' << sweeps;
    for (const auto& group : totals) {
        for (double value : group) {
            std::cout << ' ' << value;
        }
    }
    std::cout << '\n';
}

#define FK_PARENT_PRUNE_LIBRARY
#include "seed-bridge-native.hpp"

#include <cstdlib>
#include <tuple>

namespace {
constexpr int dimensions = 3;
const auto blue_cutoff = static_cast<std::uint64_t>(-std::expm1(-4 * beta) * 0x1p53);

struct Contact {
    std::uint64_t clusters;
    int row;
    int column;

    auto order() const { return std::tie(clusters, row, column); }
};

struct Counts {
    int unlike = 0;
    std::vector<std::uint64_t> shells;

    explicit Counts(std::size_t bands) : shells(bands) {}
};

struct CubeCounts {
    std::uint64_t unlike, simultaneous, far, cross_children, overlap_square, within_overlap_square;
};

class BlueGraph {
public:
    explicit BlueGraph(int side)
        : side_(side), area_(side * side), ell_(side / 4), lower_(ell_), upper_(3 * ell_),
          colors_(side * area_), forest_(side * area_) {}

    void reset(const std::vector<std::uint8_t> &left, const std::vector<std::uint8_t> &right,
               std::uint64_t seed) {
        generator_.seed(seed);
        forest_.reset();
        for (std::size_t site = 0; site < colors_.size(); ++site)
            colors_[site] = left[site] | (right[site] << 1);
    }

    void draw_central() {
        for (int x = lower_; x < upper_; ++x)
            for (int y = lower_; y < upper_; ++y)
                draw_row(x, y, lower_, upper_ - 1, x + 1 < upper_, y + 1 < upper_, false);
    }

    void draw_complement() {
        for (int x = 0; x < side_; ++x)
            for (int y = 0; y < side_; ++y) {
                const bool step_x = x + 1 < side_, step_y = y + 1 < side_;
                if (x < lower_ || x >= upper_ || y < lower_ || y >= upper_) {
                    draw_row(x, y, 0, side_ - 1, step_x, step_y, false);
                    continue;
                }
                draw_row(x, y, 0, lower_ - 1, step_x, step_y, true);
                draw_row(x, y, upper_, side_ - 1, step_x, step_y, false);

                // These are exactly the positive-coordinate edges leaving the central cube.
                const int last = x * area_ + y * side_ + upper_ - 1;
                if (x + 1 == upper_)
                    for (int site = last - (upper_ - lower_ - 1); site <= last; ++site)
                        draw(site, site + area_);
                if (y + 1 == upper_)
                    for (int site = last - (upper_ - lower_ - 1); site <= last; ++site)
                        draw(site, site + side_);
                draw(last, last + 1);
            }
    }

    Counts measure(const std::vector<int> &radii, bool audit) {
        Counts counts(radii.size());
        const std::array stride{area_, side_, 1};
        std::vector<Contact> contacts;
        contacts.reserve(ell_ * ell_);
        const int cutoff = 2 * radii.back();
        for (int axis = 0; axis < dimensions; ++axis)
            for (int a = 1; a <= 2; ++a)
                for (int b = 1; b <= 2; ++b) {
                    contacts.clear();
                    const int base = (side_ / 2 - 1) * stride[axis] + a * ell_ * stride[(axis + 1) % dimensions]
                        + b * ell_ * stride[(axis + 2) % dimensions];
                    for (int row = 0; row < ell_; ++row)
                        for (int column = 0; column < ell_; ++column) {
                            const int u = base + row * stride[(axis + 1) % dimensions]
                                + column * stride[(axis + 2) % dimensions];
                            const int v = u + stride[axis];
                            const bool minus = overlap_minus(u);
                            if (minus == overlap_minus(v))
                                continue;
                            contacts.push_back({contact_key(u, v, minus), row, column});
                        }
                    counts.unlike += static_cast<int>(contacts.size());
                    if (audit)
                        for (std::size_t band = 0; band < radii.size(); ++band)
                            counts.shells[band] += brute_shell(contacts, radii[band]);
                    else {
                        std::sort(contacts.begin(), contacts.end(), [](const Contact &u, const Contact &v) {
                            return u.order() < v.order();
                        });
                        for (auto u = contacts.begin(); u != contacts.end(); ++u)
                            for (auto v = u + 1;
                                 v != contacts.end() && v->clusters == u->clusters && v->row - u->row < cutoff; ++v) {
                                const int distance = std::max(v->row - u->row, std::abs(v->column - u->column));
                                for (std::size_t band = 0; band < radii.size(); ++band)
                                    if (radii[band] <= distance && distance < 2 * radii[band])
                                        counts.shells[band] += 2;
                            }
                    }
                }
        return counts;
    }

    CubeCounts measure_cube(int width) {
        const int low = (side_ - width) / 2, mid = side_ / 2, high = low + width;
        std::vector<std::pair<std::uint64_t, int>> contacts;
        contacts.reserve(3 * width * width * (width - 1));
        std::array<std::int64_t, 8> overlap{};
        for (int x = low; x < high; ++x)
            for (int y = low; y < high; ++y)
                for (int z = low; z < high; ++z) {
                    const int quarter = (x - low) / (width / 4);
                    const int child = 4 * (x >= mid) + 2 * (y >= mid) + (z >= mid);
                    const int site = (x * side_ + y) * side_ + z;
                    const bool minus = overlap_minus(site);
                    overlap[child] += minus ? -1 : 1;
                    const auto include = [&](int next) {
                        if (minus != overlap_minus(next))
                            contacts.emplace_back(contact_key(site, next, minus), 8 * quarter + child);
                    };
                    if (x + 1 < high) include(site + area_);
                    if (y + 1 < high) include(site + side_);
                    if (z + 1 < high) include(site + 1);
                }
        std::sort(contacts.begin(), contacts.end());
        CubeCounts counts{contacts.size(), 0, 0, 0, 0, 0};
        std::int64_t overlap_total = 0;
        for (std::int64_t child_overlap : overlap) {
            overlap_total += child_overlap;
            counts.within_overlap_square += child_overlap * child_overlap;
        }
        counts.overlap_square = overlap_total * overlap_total;
        for (auto first = contacts.begin(); first != contacts.end();) {
            auto last = first;
            std::uint64_t left = 0, right = 0;
            std::array<std::uint64_t, 8> children{};
            while (last != contacts.end() && last->first == first->first) {
                const int quarter = last->second / 8, child = last->second % 8;
                left += quarter == 0;
                right += quarter == 3;
                ++children[child];
                ++last;
            }
            const std::uint64_t n = last - first;
            std::uint64_t within_children = 0;
            for (std::uint64_t mass : children)
                within_children += mass * mass;
            counts.simultaneous += n * n;
            counts.far += left * right;
            counts.cross_children += n * n - within_children;
            first = last;
        }
        return counts;
    }

private:
    bool overlap_minus(int site) const { return colors_[site] == 1 || colors_[site] == 2; }

    std::uint64_t contact_key(int u, int v, bool minus) {
        const auto plus_root = static_cast<std::uint64_t>(forest_.root(minus ? v : u));
        const auto minus_root = static_cast<std::uint64_t>(forest_.root(minus ? u : v));
        return (plus_root << 32) | minus_root;
    }

    void draw(int a, int b) {
        if (colors_[a] == colors_[b] && (generator_() >> 11) < blue_cutoff)
            forest_.join(a, b);
    }

    void draw_row(int x, int y, int first, int last, bool step_x, bool step_y, bool step_z_last) {
        const int row = x * area_ + y * side_;
        for (int site = row + first; site < row + last; ++site) {
            if (step_x) draw(site, site + area_);
            if (step_y) draw(site, site + side_);
            draw(site, site + 1);
        }
        const int site = row + last;
        if (step_x) draw(site, site + area_);
        if (step_y) draw(site, site + side_);
        if (step_z_last) draw(site, site + 1);
    }

    std::uint64_t brute_shell(const std::vector<Contact> &contacts, int r) const {
        std::vector<std::uint64_t> keys(ell_ * ell_);
        for (const auto &contact : contacts)
            keys[contact.row * ell_ + contact.column] = contact.clusters;
        std::uint64_t ordered = 0;
        for (int di = 1 - 2 * r; di < 2 * r; ++di)
            for (int dj = 1 - 2 * r; dj < 2 * r; ++dj) {
                if (std::max(std::abs(di), std::abs(dj)) < r)
                    continue;
                for (const auto &contact : contacts) {
                    const int i = contact.row + di, j = contact.column + dj;
                    if (0 <= i && i < ell_ && 0 <= j && j < ell_
                        && keys[i * ell_ + j] == contact.clusters)
                        ++ordered;
                }
            }
        return ordered;
    }

    int side_, area_, ell_, lower_, upper_;
    std::vector<std::uint8_t> colors_;
    Forest forest_;
    std::mt19937_64 generator_;
};

void crosscheck(BlueGraph &graph, const Counts &fast, const std::vector<int> &radii) {
    const auto direct = graph.measure(radii, true);
    if (fast.unlike != direct.unlike || fast.shells != direct.shells)
        throw std::logic_error("BLUE cluster pair counts disagree with direct shell enumeration");
}

void write(int sample, const char *scope, std::uint64_t seed, const std::vector<int> &radii, const Counts &counts) {
    for (std::size_t band = 0; band < radii.size(); ++band)
        std::cout << sample << ',' << scope << ',' << radii[band] << ',' << seed << ','
                  << counts.unlike << ',' << counts.shells[band] << '\n';
}

void measure(int side, int frames, const char *left_path, const char *right_path, const char *cube_path,
             bool audit, const std::vector<int> &radii) {
    const int volume = side * side * side;
    std::ifstream left_file(left_path, std::ios::binary), right_file(right_path, std::ios::binary);
    left_file.exceptions(std::ios::eofbit | std::ios::failbit | std::ios::badbit);
    right_file.exceptions(std::ios::eofbit | std::ios::failbit | std::ios::badbit);
    std::ofstream cube_file(cube_path);
    cube_file.exceptions(std::ios::failbit | std::ios::badbit);
    cube_file << "sample,blue_seed,w,unlike,simultaneous,far,cross_children,overlap_square,within_overlap_square\n";
    std::vector<std::uint8_t> left(volume), right(volume);
    BlueGraph graph(side);
    std::cout << "sample,scope,r,blue_seed,unlike,count\n";
    for (int sample = 0; sample < frames; ++sample) {
        std::uint64_t seed;
        if (!(std::cin >> seed))
            throw std::invalid_argument("missing BLUE seed");
        left_file.read(reinterpret_cast<char *>(left.data()), left.size());
        right_file.read(reinterpret_cast<char *>(right.data()), right.size());
        graph.reset(left, right, seed);

        graph.draw_central();
        const auto central = graph.measure(radii, false);
        if (sample == 0 && audit)
            crosscheck(graph, central, radii);
        write(sample, "central", seed, radii, central);

        graph.draw_complement();
        const auto full = graph.measure(radii, false);
        if (sample == 0 && audit)
            crosscheck(graph, full, radii);
        if (central.unlike != full.unlike)
            throw std::logic_error("unlike count changed when adding BLUE bonds");
        for (std::size_t band = 0; band < radii.size(); ++band)
            if (central.shells[band] > full.shells[band])
                throw std::logic_error("adding BLUE bonds removed a pair of contacts");
        write(sample, "full", seed, radii, full);
        for (int width = 8; width <= 64 && width <= side / 2; width *= 2) {
            const auto counts = graph.measure_cube(width);
            cube_file << sample << ',' << seed << ',' << width << ',' << counts.unlike << ','
                      << counts.simultaneous << ',' << counts.far << ',' << counts.cross_children << ','
                      << counts.overlap_square << ',' << counts.within_overlap_square << '\n';
        }
    }
}
}  // namespace

int main(int argc, char **argv) {
    try {
        if (argc < 8)
            throw std::invalid_argument("expected L frames left-spins right-spins cube-output audit radius...");
        const int side = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        const int audit = std::stoi(argv[6]);
        std::vector<int> radii;
        for (int i = 7; i < argc; ++i)
            radii.push_back(std::stoi(argv[i]));
        if (side < 64 || side > 256 || (side & (side - 1)) != 0 || frames < 1 || (audit != 0 && audit != 1)
            || !std::is_sorted(radii.begin(), radii.end()) || radii.front() < 1 || radii.back() > side / 8
            || std::adjacent_find(radii.begin(), radii.end()) != radii.end())
            throw std::invalid_argument("unsupported BLUE parameters");
        measure(side, frames, argv[3], argv[4], argv[5], audit != 0, radii);
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

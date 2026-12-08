#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
int width_max(int L) { return std::min(64, L / 2); }

class Forest {
public:
    explicit Forest(int n) : parent_(n) {}

    void reset() { std::fill(parent_.begin(), parent_.end(), -1); }

    int root(int x) {
        while (parent_[x] >= 0) {
            const int p = parent_[x];
            if (parent_[p] >= 0)
                parent_[x] = parent_[p];
            x = p;
        }
        return x;
    }

    void join(int x, int y) {
        x = root(x);
        y = root(y);
        if (x == y)
            return;
        if (parent_[x] > parent_[y])
            std::swap(x, y);
        parent_[x] += parent_[y];
        parent_[y] = x;
    }

private:
    std::vector<int> parent_;
};

class Sample {
public:
    Sample(int L, double beta)
        : side_(L), area_(L*L), low_(L/4), high_(3*L/4),
          cutoff_(static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53)),
          spins_(L*area_), forest_(L*area_) {}

    void take(std::istream &in, std::ostream &out, std::uint64_t seed) {
        in.read(reinterpret_cast<char*>(spins_.data()), spins_.size());
        if (std::any_of(spins_.begin(), spins_.end(), [](auto s) { return s > 1; }))
            throw std::logic_error("native spin file contains a non-binary spin");
        forest_.reset();
        generator_.seed(seed);
        draw_center();
        const auto cropped = labels();
        draw_complement();
        const auto full = labels();
        for (std::size_t i = 0; i < cropped.size(); ++i)
            if (forest_.root(cropped[i]) != static_cast<int>(full[i]))
                throw std::logic_error("the full ES partition does not merge the cropped partition");
        for (const auto *labels : {&cropped, &full})
            out.write(reinterpret_cast<const char*>(labels->data()), labels->size()*sizeof(labels->front()));
    }

private:
    int side_, area_, low_, high_;
    std::uint64_t cutoff_;
    std::vector<std::uint8_t> spins_;
    Forest forest_;
    std::mt19937_64 generator_;

    void draw(int x, int y) {
        if (spins_[x] == spins_[y] && (generator_() >> 11) < cutoff_)
            forest_.join(x, y);
    }

    void row(int x, int y, int first, int last, bool step_x, bool step_y, bool last_z) {
        const int base = x*area_ + y*side_;
        for (int k = base + first; k < base + last; ++k) {
            if (step_x) draw(k, k + area_);
            if (step_y) draw(k, k + side_);
            draw(k, k + 1);
        }
        const int k = base + last;
        if (step_x) draw(k, k + area_);
        if (step_y) draw(k, k + side_);
        if (last_z) draw(k, k + 1);
    }

    void draw_center() {
        for (int x = low_; x < high_; ++x)
            for (int y = low_; y < high_; ++y)
                row(x, y, low_, high_ - 1, x + 1 < high_, y + 1 < high_, false);
    }

    void draw_complement() {
        for (int x = 0; x < side_; ++x)
            for (int y = 0; y < side_; ++y) {
                const bool step_x = x + 1 < side_, step_y = y + 1 < side_;
                if (x < low_ || x >= high_ || y < low_ || y >= high_) {
                    row(x, y, 0, side_ - 1, step_x, step_y, false);
                    continue;
                }
                row(x, y, 0, low_ - 1, step_x, step_y, true);
                row(x, y, high_, side_ - 1, step_x, step_y, false);

                // Finish the positive-direction edges that begin inside the crop and leave it.
                const int base = x*area_ + y*side_;
                if (x + 1 == high_)
                    for (int k = base + low_; k < base + high_; ++k)
                        draw(k, k + area_);
                if (y + 1 == high_)
                    for (int k = base + low_; k < base + high_; ++k)
                        draw(k, k + side_);
                draw(base + high_ - 1, base + high_);
            }
    }

    std::vector<std::uint32_t> labels() {
        const int w = width_max(side_), low = (side_ - w)/2, high = low + w;
        std::vector<std::uint32_t> result;
        result.reserve(w*w*w);
        for (int x = low; x < high; ++x)
            for (int y = low; y < high; ++y)
                for (int z = low; z < high; ++z)
                    result.push_back(forest_.root(x*area_ + y*side_ + z));
        return result;
    }
};

void sample(int L, int frames, double beta, const char *spins, const char *labels) {
    std::ifstream in(spins, std::ios::binary);
    std::ofstream out(labels, std::ios::binary);
    in.exceptions(std::ios::failbit | std::ios::badbit);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    Sample state(L, beta);
    for (int frame = 0; frame < frames; ++frame) {
        std::uint64_t seed;
        if (!(std::cin >> seed))
            throw std::runtime_error("missing per-frame ES seed");
        state.take(in, out, seed);
    }
}

struct Counts {
    std::uint64_t square = 0, within = 0, cross = 0;
    double fractional = 0., fractional_within = 0.;

    void write(std::ostream &out) const { out << ',' << square << ',' << within << ',' << cross; }
};

Counts measure(const std::vector<std::uint32_t> &left, const std::vector<std::uint32_t> &right,
               int side, int width, std::vector<std::uint64_t> &keys, const std::vector<double> &powers) {
    const int low = (side - width)/2, high = low + width, mid = side/2, volume = width*width*width;
    keys.clear();
    for (int x = low; x < high; ++x)
        for (int y = low; y < high; ++y)
            for (int z = low; z < high; ++z) {
                const int site = (x*side + y)*side + z;
                const int child = 4*(x >= mid) + 2*(y >= mid) + (z >= mid);
                keys.push_back((std::uint64_t(left[site]) << 27) | (std::uint64_t(right[site]) << 3) | child);
            }
    std::sort(keys.begin(), keys.end());
    Counts counts;
    std::array<std::uint64_t, 8> child_mass{};
    std::uint64_t mass = 0;
    for (auto i = keys.cbegin(); i != keys.cend();) {
        const auto cluster_pair = *i >> 3;
        std::uint64_t in_pair = 0;
        do {
            const auto key = *i;
            const auto first = i;
            do {
                ++i;
            } while (i != keys.cend() && *i == key);
            const std::uint64_t child = i - first;
            counts.within += child * child;
            counts.fractional_within += powers[child];
            counts.cross += 2 * in_pair * child;
            child_mass[key & 7] += child;
            in_pair += child;
        } while (i != keys.cend() && (*i >> 3) == cluster_pair);
        counts.square += in_pair * in_pair;
        counts.fractional += powers[in_pair];
        mass += in_pair;
    }
    if (mass != std::uint64_t(volume) || counts.within < mass || counts.square != counts.within + counts.cross
        || counts.fractional*(1+1e-10) < counts.fractional_within || counts.fractional > counts.square*(1+1e-10)
        || std::any_of(child_mass.begin(), child_mass.end(), [&](auto n) { return n != mass/8; }))
        throw std::logic_error("the overlap histogram does not preserve mass, diagonal or child decomposition");
    return counts;
}

void analyze(int L, int frames, const char *out_path, char **paths) {
    constexpr int chains = 4, replica_scopes = 2;
    const int side = width_max(L), sites = side*side*side;
    std::array<std::ifstream, chains> in;
    std::array<std::array<std::vector<std::uint32_t>, replica_scopes>, chains> labels;
    for (int c = 0; c < chains; ++c) {
        in[c].open(paths[c],std::ios::binary);
        in[c].exceptions(std::ios::failbit | std::ios::badbit);
        for (auto &part : labels[c])
            part.resize(sites);
    }
    std::ofstream out(out_path);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17)
        << "sample,left,right,w,cropped_square,cropped_within,cropped_cross,full_square,full_within,full_cross"
           ",cropped_fractional,cropped_fractional_within,full_fractional,full_fractional_within\n";
    std::vector<std::uint64_t> keys;
    keys.reserve(sites);
    std::vector<double> powers(sites + 1);
    for (int n = 1; n <= sites; ++n)
        powers[n] = std::pow(n, 1.75);
    for (int i = 0; i < frames; ++i) {
        for (int c = 0; c < chains; ++c)
            for (auto &part : labels[c]) {
                in[c].read(reinterpret_cast<char*>(part.data()), part.size()*sizeof(part.front()));
                if (std::any_of(part.begin(), part.end(), [L](auto root) { return root >= std::uint64_t(L*L*L); }))
                    throw std::logic_error("ES label lies outside its original volume");
            }
        for (int a = 0; a < chains; ++a)
            for (int b = a + 1; b < chains; ++b)
                for (int w = 8; w <= side; w *= 2) {
                    const auto cropped = measure(labels[a][0], labels[b][0], side, w, keys, powers);
                    const auto full = measure(labels[a][1], labels[b][1], side, w, keys, powers);
                    if (full.square < cropped.square || full.within < cropped.within || full.cross < cropped.cross
                        || full.fractional*(1+1e-10) < cropped.fractional
                        || full.fractional_within*(1+1e-10) < cropped.fractional_within)
                        throw std::logic_error("adding the complement decreased overlap connectivity");
                    out << i << ',' << a << ',' << b << ',' << w;
                    cropped.write(out);
                    full.write(out);
                    out << ',' << cropped.fractional << ',' << cropped.fractional_within
                        << ',' << full.fractional << ',' << full.fractional_within << '\n';
                }
    }
}
}

int main(int argc, char **argv) {
    try {
        if (argc < 4)
            throw std::invalid_argument("expected sample or analyze mode");
        const int L = std::stoi(argv[2]), frames = std::stoi(argv[3]);
        if (L < 16 || L > 256 || L%4 || frames < 1)
            throw std::invalid_argument("invalid original ES sample geometry");
        if (argc == 7 && std::string(argv[1]) == "sample") {
            const double beta = std::stod(argv[4]);
            if (!(beta > 0))
                throw std::invalid_argument("invalid original inverse temperature");
            sample(L, frames, beta, argv[5], argv[6]);
        } else if (argc == 9 && std::string(argv[1]) == "analyze")
            analyze(L, frames, argv[4], argv+5);
        else
            throw std::invalid_argument("expected sample L frames beta spins labels or analyze L frames out four_labels");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

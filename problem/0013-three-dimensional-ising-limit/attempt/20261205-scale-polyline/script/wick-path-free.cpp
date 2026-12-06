#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

namespace {

constexpr std::array corners{0, 3, 5, 6};
constexpr std::array contrast_masks{4, 2, 1, 6, 5, 3};

class FreeChain {
public:
    FreeChain(int side, double beta, std::uint64_t seed, bool periodic=false, double gate_unit=0.)
        : side_(side), volume_(side * side * side),
          cutoff_(static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53)),
          rng_(seed), face_rng_(seed ^ 0xaf82d1e3b75c4906ULL),
          mid_bias_(std::sqrt(-std::expm1(-4*beta))), beta_(beta), spin_(volume_), color_(volume_), cluster_(volume_),
          block_(volume_), block_sums_(volume_ / 8), cluster_type_(volume_),
          group_block_(16 * (volume_ / 8)) {
        const int half = side / 2;
        for (int x = 0; x < side; ++x) {
            for (int y = 0; y < side; ++y) {
                for (int z = 0; z < side; ++z) {
                    const int i = site(x, y, z);
                    if (x + 1 < side) edges_.emplace_back(i, site(x + 1, y, z));
                    if (y + 1 < side) edges_.emplace_back(i, site(x, y + 1, z));
                    if (z + 1 < side) edges_.emplace_back(i, site(x, y, z + 1));
                    if (periodic && x+1==side) edges_.emplace_back(i,site(0,y,z));
                    if (periodic && y+1==side) edges_.emplace_back(i,site(x,0,z));
                    if (periodic && z+1==side) edges_.emplace_back(i,site(x,y,0));
                    block_[i] = ((x / 2) * half + y / 2) * half + z / 2;
                    for (int k = 0; k < 4; ++k) {
                        const int c = corners[k];
                        const double weight = axis_weight(x, c >> 2)
                            * axis_weight(y, (c >> 1) & 1) * axis_weight(z, c & 1);
                        if (weight > 0) marks_[k].emplace_back(i, weight);
                    }
                }
            }
        }
        const auto count = static_cast<std::size_t>(3 * side * side * (periodic ? side : side-1));
        if (edges_.size() != count) throw std::runtime_error("incorrect edge count");
        if (gate_unit>0) prepare_hierarchy(gate_unit);
        for (int k = 0; k < 4; ++k) {
            auto& mark = marks_[k];
            double total = 0;
            for (const auto [i, w] : mark) {
                const int x = i / (side * side);
                const int y = (i / side) % side;
                const int z = i % side;
                const int octant = 4 * (x / half) + 2 * (y / half) + z / half;
                if (octant != corners[k]) throw std::runtime_error("window left its expected octant");
                total += w;
            }
            for (auto& entry : mark) entry.second /= total;
        }
        for (auto& s : spin_) s = rng_() >> 63 ? 1 : -1;
        for (int stride = 1; stride < half; stride *= 2) {
            for (int x = 0; x < half; ++x) {
                for (int y = 0; y < half; ++y) {
                    for (int z = 0; z < half; ++z) {
                        const int parity = (4 * ((x / stride) % 2) +
                                            2 * ((y / stride) % 2) + ((z / stride) % 2));
                        phase_.push_back(parity);
                    }
                }
            }
        }
        const int levels = static_cast<int>(phase_.size() / block_sums_.size());
        groups_.resize((5 + 6 * levels) * 16);
    }

    void sweep() {
        std::fill(cluster_.begin(), cluster_.end(), -1);
        std::size_t first=0;
        for (int level=0;level<(hierarchy_ ? 3 : 1);++level) {
            const auto last=hierarchy_ ? level_end_[level] : edges_.size();
            for (std::size_t j=first; j<last; ++j) {
                const auto [a,b]=edges_[j];
                if (spin_[a]==spin_[b] && (rng_() >> 11)<cutoff_) join(a,b);
            }
            if (hierarchy_) update_hierarchy(level);
            first=last;
        }
        for (int i = 0; i < volume_; ++i) {
            if (cluster_[i] < 0) color_[i] = rng_() >> 63 ? 1 : -1;
        }
        for (int i = 0; i < volume_; ++i) spin_[i] = color_[root(i)];
    }

    void write(std::ostream& out) {
        int energy = 0;
        for (const auto [a, b] : edges_) energy += spin_[a] * spin_[b];
        const std::int32_t output_energy = energy;
        std::array<double, 4> window{};
        for (int k = 0; k < 4; ++k) {
            for (const auto [i, w] : marks_[k]) window[k] += w * spin_[i];
        }
        std::fill(block_sums_.begin(), block_sums_.end(), 0);
        for (int i = 0; i < volume_; ++i) block_sums_[block_[i]] += spin_[i];
        out.write(reinterpret_cast<const char*>(&output_energy), sizeof(output_energy));
        out.write(reinterpret_cast<const char*>(window.data()), sizeof(window));
        out.write(reinterpret_cast<const char*>(block_sums_.data()), block_sums_.size());
    }

    void write_group_orbit(std::ostream& out) {
        std::fill(cluster_type_.begin(), cluster_type_.end(), 0);
        std::fill(group_block_.begin(), group_block_.end(), 0);
        std::fill(groups_.begin(), groups_.end(), 0.);
        const int count = static_cast<int>(block_sums_.size());
        const int levels = static_cast<int>(phase_.size()) / count;
        const int columns = 5 + 6 * levels;
        for (int k = 0; k < 4; ++k) {
            for (const auto& entry : marks_[k]) cluster_type_[root(entry.first)] |= 1 << k;
        }
        for (int i = 0; i < volume_; ++i) {
            const int type = cluster_type_[root(i)];
            group_block_[type * count + block_[i]] += spin_[i];
        }
        for (int k = 0; k < 4; ++k) {
            for (const auto [i, w] : marks_[k]) {
                const int type = cluster_type_[root(i)];
                groups_[type * columns + k] += w * spin_[i];
            }
        }
        for (int type = 0; type < 16; ++type) {
            double* row = &groups_[type * columns];
            for (int ib = 0; ib < count; ++ib) {
                const int sum = group_block_[type * count + ib];
                if (sum == 0) continue;
                row[4] += sum;
                for (int level = 0; level < levels; ++level) {
                    const unsigned int p = phase_[level * count + ib];
                    for (int mode = 0; mode < 6; ++mode) {
                        const unsigned int mask = contrast_masks[mode];
                        row[5 + 6 * level + mode] += ((std::popcount(p & mask) % 2) ? -sum : sum);
                    }
                }
            }
            for (int i = 4; i < columns; ++i) row[i] /= volume_;
        }
        out.write(reinterpret_cast<const char*>(groups_.data()), groups_.size() * sizeof(double));
    }

    // Integrate independent sign flips of the seven largest clusters and of the residue.
    // Each row holds the signed spin sums on a 4 x 4 x 4 subdivision of the free box.
    void write_tile_orbit(std::ostream& out) {
        if (tile_.empty()) {
            tile_.resize(volume_);
            const int width = side_ / 4;
            for (int i = 0; i < volume_; ++i)
                tile_[i] = ((i / (side_*side_) / width) * 4 + (i / side_ % side_) / width) * 4
                           + (i % side_) / width;
        }
        const auto largest = largest_clusters();
        std::fill(cluster_type_.begin(), cluster_type_.end(), 0);
        for (int j = 0; j < 7; ++j)
            if (largest[j] >= 0) cluster_type_[largest[j]] = j + 1;
        std::array<std::array<std::int32_t, 64>, 8> records{};
        for (int i = 0; i < volume_; ++i)
            records[cluster_type_[root(i)]][tile_[i]] += spin_[i];
        out.write(reinterpret_cast<const char*>(records.data()), sizeof(records));
    }

    // A midpoint spin per cut edge makes the two reflected halves conditionally independent.
    void write_face_report(std::ostream& out) {
        const int half = side_ / 2;
        std::array<std::array<std::int32_t, 18>, 3> report{};
        for (int i = 0; i < volume_; ++i) {
            const std::array<int, 3> coord{i/(side_*side_), i/side_%side_, i%side_};
            for (int axis = 0; axis < 3; ++axis) report[axis][coord[axis] >= half] += spin_[i];
        }
        for (int axis = 0; axis < 3; ++axis) {
            const int u = (axis+1)%3, v = (axis+2)%3;
            for (int j = 0; j < side_; ++j) {
                for (int k = 0; k < side_; ++k) {
                    std::array<int,3> coord{};
                    coord[axis] = half-1;
                    coord[u] = j;
                    coord[v] = k;
                    const int left = spin_[site(coord[0], coord[1], coord[2])];
                    ++coord[axis];
                    const int right = spin_[site(coord[0], coord[1], coord[2])];
                    const double probability = .5 + .25*(left+right)*mid_bias_;
                    const bool plus = (face_rng_() >> 11) < static_cast<std::uint64_t>(probability*0x1p53);
                    const int patch = (4*j/side_)*4 + (4*k/side_);
                    report[axis][2 + patch] += plus ? 1 : -1;
                }
            }
        }
        out.write(reinterpret_cast<const char*>(report.data()), sizeof(report));
    }

    // Heap order uses successive x, y, z bisections. A crossing midpoint belongs
    // to both endpoint subtrees up to (and excluding) their least common ancestor.
    void write_tree_report(std::ostream& out) {
        constexpr int leaves = 512;
        if (tree_leaf_.empty()) {
            tree_leaf_.resize(volume_);
            for (int i = 0; i < volume_; ++i) {
                const std::array<int,3> c{8*(i/(side_*side_))/side_,
                    8*(i/side_%side_)/side_, 8*(i%side_)/side_};
                int leaf = 1;
                for (int bit = 2; bit >= 0; --bit)
                    for (int axis = 0; axis < 3; ++axis) leaf = 2*leaf + ((c[axis] >> bit) & 1);
                tree_leaf_[i] = leaf;
            }
            for (const auto [i, j] : edges_) {
                int a = tree_leaf_[i], b = tree_leaf_[j];
                if (a == b) continue;
                while (a != b) { a /= 2; b /= 2; }
                tree_edges_.push_back({i,j,a});
            }
        }
        std::array<int, 2*leaves> boundary{};
        std::array<std::int16_t, leaves> magnetic{};
        for (int i = 0; i < volume_; ++i) magnetic[tree_leaf_[i]-leaves] += spin_[i];
        for (const auto [i,j,ancestor] : tree_edges_) {
            const double prob = .5 + .25*(spin_[i]+spin_[j])*mid_bias_;
            const int mid = (face_rng_() >> 11) < static_cast<std::uint64_t>(prob*0x1p53) ? 1 : -1;
            boundary[tree_leaf_[i]] += mid;
            boundary[tree_leaf_[j]] += mid;
            boundary[ancestor] -= 2*mid;
        }
        for (int i = 2*leaves-1; i >= 2; --i) boundary[i/2] += boundary[i];
        if (boundary[1] != 0) throw std::runtime_error("free root acquired an outside face");
        std::array<std::int16_t, 2*leaves-2> report{};
        for (int i = 2; i < 2*leaves; ++i) {
            if (std::abs(boundary[i]) > 32767) throw std::runtime_error("boundary sum overflow");
            report[i-2] = static_cast<std::int16_t>(boundary[i]);
        }
        out.write(reinterpret_cast<const char*>(report.data()), sizeof(report));
        out.write(reinterpret_cast<const char*>(magnetic.data()), sizeof(magnetic));
    }

    void write_total_orbit(std::ostream& out) {
        const auto largest = largest_clusters();
        std::array<std::int32_t,8> masses{};
        for (int i = 0; i < volume_; ++i) masses[0] += spin_[i];
        for (int j = 0; j < 7; ++j) if (largest[j] >= 0) {
            const int i = largest[j];
            masses[j+1] = -cluster_[i] * spin_[i];
            masses[0] -= masses[j+1];
        }
        out.write(reinterpret_cast<const char*>(masses.data()), sizeof(masses));
    }

    // Exact mean of each 2^3 cell in the given microscopic midpoint environment.
    // Interior spins are not read when evaluating this conditional mean.
    void write_small_cell(std::ostream& out) {
        if (cell_mean_.empty()) {
            cell_mean_.assign(5764801, std::numeric_limits<float>::quiet_NaN()); // 7^8 fields
            for (int m=0; m<256; ++m) {
                int energy=0, total=0;
                for (int j=0; j<8; ++j) {
                    const int z = ((m>>j)&1) ? 1 : -1;
                    total += z;
                    for (const int bit : {1,2,4}) if (!(j&bit))
                        energy += z * (((m>>(j|bit))&1) ? 1 : -1);
                }
                cube_weights_[m] = std::exp(beta_*energy);
                cube_spins_[m] = total;
            }
            const double g = std::acosh(std::exp(2*beta_))/2;
            for (int h=-3; h<=3; ++h) cube_field_[h+3] = std::exp(2*g*h);
        }
        std::vector<int> fields(volume_,0);
        for (const auto [i,j] : edges_) if (block_[i]!=block_[j]) {
            const double prob=.5+.25*(spin_[i]+spin_[j])*mid_bias_;
            const int mid=(face_rng_()>>11)<static_cast<std::uint64_t>(prob*0x1p53) ? 1 : -1;
            fields[i]+=mid;
            fields[j]+=mid;
        }
        double mean=0;
        for (int x=0; x<side_; x+=2) for (int y=0;y<side_;y+=2) for (int z=0;z<side_;z+=2) {
            std::array<int,8> h{};
            int code=0;
            for (int j=0;j<8;++j) {
                h[j]=fields[site(x+(j>>2),y+((j>>1)&1),z+(j&1))];
                code=7*code+h[j]+3;
            }
            if (std::isnan(cell_mean_[code])) {
                std::array<double,256> field;
                field[0]=1;
                double mass=0, marked=0;
                for (unsigned int m=0;m<256;++m) {
                    if (m) field[m]=field[m&(m-1)]*cube_field_[h[std::countr_zero(m)]+3];
                    const double w=field[m]*cube_weights_[m];
                    mass+=w;
                    marked+=w*cube_spins_[m];
                }
                cell_mean_[code]=static_cast<float>(marked/mass);
            }
            mean+=cell_mean_[code];
        }
        out.write(reinterpret_cast<const char*>(&mean), sizeof(mean));
    }

    // Keep the original FK connectivity. Emit a sparse histogram of component
    // size and contact flags; independent cluster signs are integrated downstream.
    void write_contact_histogram(std::ostream& out) {
        if (contact_sites_.empty()) {
            const int middle = side_ / 2;
            const int width = side_ / 8;
            for (int x=0; x<side_; ++x) for (int y=0; y<side_; ++y)
                for (int z=0; z<side_; ++z) {
                    const int center=(x==middle)+(y==middle)+(z==middle);
                    const int grid=(x>0 && x%width==0)+(y>0 && y%width==0)+(z>0 && z%width==0);
                    unsigned flags=0;
                    if (center==3) flags|=1;
                    if (x==middle && y==middle) flags|=2;
                    if (center>=2) flags|=4;
                    if (x==middle) flags|=8;
                    if (grid>=2) flags|=16;
                    if (grid>=1) flags|=32;
                    if (x==middle && y>=side_/4 && y<3*side_/4 && z>=side_/4 && z<3*side_/4) flags|=64;
                    if (flags) contact_sites_.emplace_back(site(x,y,z),flags);
                }
            contact_flags_.resize(volume_);
        }
        std::fill(contact_flags_.begin(),contact_flags_.end(),0);
        for (const auto [i,mask] : contact_sites_) contact_flags_[root(i)] |= mask;
        emit_contact_histogram(out);
    }

    void write_hierarchy_histogram(std::ostream& out) {
        locate_hierarchy();
        const std::uint32_t middle=std::count_if(nodes_[1].begin(),nodes_[1].end(),
                                                  [](const Node& b){return b.active;});
        const std::uint32_t top=nodes_[2].front().active;
        out.write(reinterpret_cast<const char*>(&middle),sizeof(middle));
        out.write(reinterpret_cast<const char*>(&top),sizeof(top));
        emit_contact_histogram(out);
    }

    void write_hierarchy_windows(std::ostream& out) {
        locate_hierarchy();
        if (window_mass_.empty()) window_mass_.resize(volume_);
        std::vector<int> touched;
        for (int i=0;i<4;++i) for (const auto [x,w] : marks_[i]) {
            const int id=root(x);
            auto& m=window_mass_[id];
            if (!(m[0]+m[1]+m[2]+m[3])) touched.push_back(id);
            m[i]+=w;
            m[4+i]+=w*w;
        }
        // Ten pair masses, the sum and the maximum of the four-window
        // products. Inactive components supply independent site spins.
        std::array<std::array<double,12>,4> report{};
        for (const int id : touched) {
            auto& m=window_mass_[id];
            const double prod=m[0]*m[1]*m[2]*m[3];
            for (int g=0;g<4;++g) {
                const bool kept=g==3 || ((contact_flags_[id]>>g)&1u);
                auto& a=report[g];
                int k=0;
                for (int i=0;i<4;++i) for (int j=i;j<4;++j)
                    a[k++]+=kept ? m[i]*m[j] : (i==j ? m[4+i] : 0.);
                if (kept) {
                    a[10]+=prod;
                    a[11]=std::max(a[11],prod);
                }
            }
            m.fill(0.);
        }
        for (const auto& row : report) out.write(reinterpret_cast<const char*>(row.data()),sizeof(row));
    }

private:
    std::vector<std::array<double,8>> window_mass_;
    void locate_hierarchy() {
        std::fill(contact_flags_.begin(),contact_flags_.end(),0);
        for (int level=0;level<3;++level) for (const auto& b : nodes_[level]) {
            const unsigned bits=4u | (b.active ? 2u : 0u) | (level==0 ? 1u : 0u);
            for (const int x : b.line) contact_flags_[root(x)] |= bits;
        }
    }

    struct Node {
        std::vector<int> line;
        std::vector<int> children;
        bool active=false;
        bool supplied=false;
    };
    bool hierarchy_=false;
    std::array<std::vector<Node>,3> nodes_;
    std::array<std::size_t,3> level_end_{};
    std::array<double,3> gate_threshold_{};

    void prepare_hierarchy(double unit) {
        hierarchy_=true;
        contact_flags_.resize(volume_);
        std::array<std::vector<std::pair<int,int>>,3> stages;
        auto cell=[&](int site_id,int b) {
            const int n=side_/b;
            return ((site_id/(side_*side_)/b)*n+((site_id/side_)%side_)/b)*n+(site_id%side_)/b;
        };
        for (const auto [a,b] : edges_) {
            const int j=cell(a,side_/4)==cell(b,side_/4) ? 0 : (cell(a,side_/2)==cell(b,side_/2) ? 1 : 2);
            stages[j].emplace_back(a,b);
        }
        edges_.clear();
        for (int level=0;level<3;++level) {
            edges_.insert(edges_.end(),stages[level].begin(),stages[level].end());
            level_end_[level]=edges_.size();
            const int n=4>>level, width=side_/n;
            gate_threshold_[level]=.5*unit*std::pow(1./n,2.25);
            nodes_[level].resize(n*n*n);
            for (int x=0;x<n;++x) for (int y=0;y<n;++y) for (int z=0;z<n;++z) {
                auto& node=nodes_[level][(x*n+y)*n+z];
                const int i=x*width, j=y*width, k=z*width, c=width/2;
                for (int u=0;u<width;++u) {
                    node.line.push_back(site(i+c,j+c,k+u));
                    if (level>0 && u!=c) {
                        node.line.push_back(site(i+u,j+c,k+c));
                        node.line.push_back(site(i+c,j+u,k+c));
                    }
                }
                if (level>0) for (int dx=0;dx<2;++dx) for (int dy=0;dy<2;++dy)
                    for (int dz=0;dz<2;++dz)
                        node.children.push_back(((2*x+dx)*(2*n)+2*y+dy)*(2*n)+2*z+dz);
            }
        }
    }

    void update_hierarchy(int level) {
        for (auto& b : nodes_[level]) {
            int votes=0;
            for (const int child : b.children) votes+=nodes_[level-1][child].supplied;
            b.active=(level==0 || votes>=4);
            if (level==2) continue;
            int largest=0;
            auto inspect=[&](const Node& reached) {
                for (const int i : reached.line) largest=std::max(largest,-cluster_[root(i)]);
            };
            if (b.active) inspect(b);
            for (const int child : b.children) inspect(nodes_[level-1][child]);
            b.supplied=largest>=gate_threshold_[level];
        }
    }

    void emit_contact_histogram(std::ostream& out) {
        // Most components are small. Count them without hashing or sorting sites.
        constexpr int small=192;
        std::array<std::array<int,128>,small> histogram{};
        std::vector<std::uint32_t> large;
        for (int i=0; i<volume_; ++i) if (cluster_[i]<0) {
            const int size=-cluster_[i], mask=contact_flags_[i];
            if (size<small) ++histogram[size][mask];
            else large.push_back((static_cast<std::uint32_t>(size)<<7)|mask);
        }
        std::sort(large.begin(),large.end());
        std::vector<std::uint32_t> packed;
        for (int n=1; n<small; ++n) for (int mask=0; mask<128; ++mask)
            if (histogram[n][mask]) {
                packed.push_back((static_cast<std::uint32_t>(n)<<7)|mask);
                packed.push_back(histogram[n][mask]);
            }
        for (std::size_t i=0; i<large.size();) {
            std::size_t j=i+1;
            while (j<large.size() && large[j]==large[i]) ++j;
            packed.push_back(large[i]);
            packed.push_back(static_cast<std::uint32_t>(j-i));
            i=j;
        }
        const auto pairs=static_cast<std::uint32_t>(packed.size()/2);
        out.write(reinterpret_cast<const char*>(&pairs),sizeof(pairs));
        out.write(reinterpret_cast<const char*>(packed.data()),packed.size()*sizeof(packed[0]));
    }

    int side_;
    int volume_;
    std::uint64_t cutoff_;
    std::mt19937_64 rng_;
    std::mt19937_64 face_rng_;
    double mid_bias_;
    double beta_;
    std::array<double,256> cube_weights_{};
    std::array<int,256> cube_spins_{};
    std::array<double,7> cube_field_{};
    std::vector<float> cell_mean_;
    std::vector<std::int8_t> spin_;
    std::vector<std::int8_t> color_;
    std::vector<int> cluster_;
    std::vector<int> block_;
    std::vector<std::uint8_t> tile_;
    std::vector<int> tree_leaf_;
    std::vector<std::pair<int,unsigned>> contact_sites_;
    std::vector<std::uint8_t> contact_flags_;
    std::vector<std::array<int,3>> tree_edges_;
    std::vector<std::int8_t> block_sums_;
    std::vector<int> cluster_type_;
    std::vector<std::int8_t> group_block_;
    std::vector<unsigned int> phase_;
    std::vector<double> groups_;
    std::vector<std::pair<int, int>> edges_;
    std::array<std::vector<std::pair<int, double>>, 4> marks_;

    std::array<int,7> largest_clusters() const {
        std::array<int, 7> largest;
        largest.fill(-1);
        for (int i = 0; i < volume_; ++i) {
            if (cluster_[i] >= 0) continue;
            if (largest.back() >= 0 && cluster_[i] >= cluster_[largest.back()]) continue;
            int j = static_cast<int>(largest.size()) - 1;
            while (j > 0 && (largest[j - 1] < 0 || cluster_[i] < cluster_[largest[j - 1]])) {
                largest[j] = largest[j - 1];
                --j;
            }
            largest[j] = i;
        }
        return largest;
    }

    int site(int x, int y, int z) const { return (x * side_ + y) * side_ + z; }

    double axis_weight(int coordinate, int bit) const {
        const int center = side_ / 4 + bit * side_ / 2;
        const int distance = std::abs(coordinate - center);
        if (6 * distance >= side_) return 0;
        const double r = 6.0 * distance / side_;
        return std::exp(1 - 1 / (1 - r * r));
    }

    int root(int i) {
        while (cluster_[i] >= 0) {
            if (cluster_[cluster_[i]] >= 0) cluster_[i] = cluster_[cluster_[i]];
            i = cluster_[i];
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (cluster_[a] > cluster_[b]) std::swap(a, b);
        cluster_[a] += cluster_[b];
        cluster_[b] = a;
    }
};

} // namespace

int main(int argc, char** argv) {
    static_assert(std::endian::native == std::endian::little && sizeof(double) == 8);
    try {
        if (argc<7 || argc>9) throw std::runtime_error("expected side beta seed burn kept output [mode [hierarchy-unit]]");
        const std::string_view mode=argc>=8 ? std::string_view(argv[7]) : std::string_view{};
        const bool windows=mode=="window-free" || mode=="window-torus";
        const bool hierarchy = argc==9 && (mode=="hierarchy-free" || mode=="hierarchy-torus" || windows);
        const double unit=hierarchy ? std::stod(argv[8]) : 0.;
        if (argc==9 && (!hierarchy || !std::isfinite(unit) || unit<=0)) throw std::runtime_error("invalid hierarchy mode or unit");
        const bool orbit = argc == 8 && std::string_view(argv[7]) == "orbit";
        const bool tiles = argc == 8 && std::string_view(argv[7]) == "tile-orbit";
        const bool faces = argc == 8 && std::string_view(argv[7]) == "face-report";
        const bool tree = argc == 8 && std::string_view(argv[7]) == "tree-report";
        const bool total = argc == 8 && std::string_view(argv[7]) == "total-orbit";
        const bool small = argc == 8 && std::string_view(argv[7]) == "small-cell";
        const bool contacts = argc == 8 && std::string_view(argv[7]) == "contact-histogram";
        if (argc == 8 && !orbit && !tiles && !faces && !tree && !total && !small && !contacts) throw std::runtime_error("unknown output mode");
        const int side = std::stoi(argv[1]);
        const double beta = std::stod(argv[2]);
        const auto seed = std::stoull(argv[3]);
        const int burn = std::stoi(argv[4]);
        const int kept = std::stoi(argv[5]);
        if (side < 8 || side > ((tree || total || contacts || hierarchy) ? 128 : 64) || (side & (side - 1)) || !std::isfinite(beta)
            || beta < 0 || burn < 0 || kept < 1) {
            throw std::invalid_argument("invalid free-box parameters");
        }
        std::ofstream output(argv[6], std::ios::binary);
        output.exceptions(std::ios::failbit | std::ios::badbit);
        FreeChain chain(side, beta, seed, hierarchy && (mode=="hierarchy-torus" || mode=="window-torus"),unit);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep();
            if (windows) chain.write_hierarchy_windows(output);
            else if (hierarchy) chain.write_hierarchy_histogram(output);
            else if (contacts) chain.write_contact_histogram(output);
            else if (small) chain.write_small_cell(output);
            else if (total) chain.write_total_orbit(output);
            else if (tree) chain.write_tree_report(output);
            else if (faces) chain.write_face_report(output);
            else if (tiles) chain.write_tile_orbit(output);
            else if (orbit) chain.write_group_orbit(output);
            else chain.write(output);
        }
        output.close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

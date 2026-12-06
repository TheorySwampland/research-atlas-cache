#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <queue>
#include <random>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {

constexpr double beta = .221654626;
constexpr std::array budgets{128, 1024};
constexpr std::array fractions{50, 75};
constexpr int rank_count = 256;

using Bond = std::pair<int, int>;
using PairKey = std::uint64_t;

class Forest {
public:
    explicit Forest(int volume) : tree_(volume) {}

    void reset() { std::fill(tree_.begin(), tree_.end(), -1); }
    bool is_root(int i) const { return tree_[i] < 0; }
    int mass(int root) const { return -tree_[root]; }

    int root(int i) {
        while (tree_[i] >= 0) {
            const int parent = tree_[i];
            if (tree_[parent] >= 0) tree_[i] = tree_[parent];
            i = parent;
        }
        return i;
    }

    void join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return;
        if (mass(a) < mass(b)) std::swap(a, b);
        tree_[a] += tree_[b];
        tree_[b] = a;
    }

    void write(std::ostream& out) const {
        std::priority_queue<int, std::vector<int>, std::greater<>> top;
        std::int64_t second = 0;
        for (const int entry : tree_) {
            if (entry >= 0) continue;
            const int size = -entry;
            second += static_cast<std::int64_t>(size) * size;
            if (top.size() < rank_count) top.push(size);
            else if (size > top.top()) {
                top.pop();
                top.push(size);
            }
        }
        std::array<int, rank_count> ranks{};
        for (std::size_t j = top.size(); j > 0; --j) {
            ranks[j - 1] = top.top();
            top.pop();
        }
        out << ',' << second;
        for (const int size : ranks) out << ',' << size;
    }

private:
    std::vector<int> tree_;
};

struct Matching {
    std::vector<PairKey> bond_pair;
    std::vector<PairKey> ranked_pair;
    int available = 0;
};

struct Counters {
    std::array<int, 2> available{}, selected{}, open{};
};

struct Audit {
    std::vector<int> leaf;
    std::array<std::vector<int>,2> middle;
    std::array<std::vector<unsigned char>,2> dirty, marked;
    std::array<std::array<int,2>,2> largest_omitted{};
    std::array<std::int64_t,2> max_product{};
    std::array<int,2> nonterminal{}, no_degree_two{}, discarded{};
    explicit Audit(int n=0) : leaf(n) {
        for(int i=0;i<2;i++){middle[i].resize(n);dirty[i].resize(n);marked[i].resize(n);}
    }
};

class Chain {
public:
    Chain(int side, std::uint64_t seed, bool fractional=false, bool deep=false, bool depth_match=false)
        : side_(side), area_(side * side), volume_(side * area_), leaf_(deep ? 8 : side / 4),
          rng_(seed), spin_(volume_), next_color_(volume_), internal_step_(side),
          native_(volume_), edited_{Forest(volume_), Forest(volume_)}, fractional_(fractional), deep_(deep), depth_match_(depth_match) {
        for (auto& sign : spin_) sign = static_cast<std::uint8_t>(rng_() >> 63);
        for (int i = 0; i < side_; ++i) internal_step_[i] = ((i + 1) % leaf_) != 0;
        for(int w=2*leaf_;w<=side_;w*=2){
            int blocks=side_/w;
            layers_.emplace_back(blocks*blocks*blocks);
        }
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                for (int z = 0; z < side_; ++z) {
                    const int a = x * area_ + y * side_ + z;
                    add_seam(x,a,area_,x,y,z);
                    add_seam(y,a,side_,x,y,z);
                    add_seam(z,a,1,x,y,z);
                }
            }
        }
        int width=2*leaf_;
        for(const auto& level:layers_){
            for(const auto& group:level)if(int(group.size())!=3*width*width)
                throw std::runtime_error("incorrect parent seam size");
            width*=2;
        }
        contact_weight_.resize(3*area_+1);
        for (std::size_t j = 0; j < contact_weight_.size(); ++j)
            contact_weight_[j] = std::tanh(beta * j);
    }

    using WindowObserver = std::function<void(Forest&,Forest&)>;
    void sweep(std::ostream* out = nullptr,bool audit_only=false,const WindowObserver& windows={}) {
        run([this](int a,int b){return draw(a,b);},out,audit_only,windows,true);
    }

    // Replay the x/y/z positive-neighbor open bits from an external native FK sweep.
    void read_mask(const std::uint8_t* mask, std::ostream& out) {
        auto open=[&](int a,int b){
            const int direction=b-a==area_ ? 0 : (b-a==side_ ? 1 : 2);
            return (mask[a]>>direction)&1u;
        };
        run(open,&out,false,{},false);
    }

    // Check the mask bridge against an ordinary CPU transition on its exact realization.
    void capture(std::vector<std::uint8_t>& mask, std::ostream& out) {
        mask.assign(volume_,0);
        auto open=[&](int a,int b){
            if(!draw(a,b))return false;
            const int direction=b-a==area_ ? 0 : (b-a==side_ ? 1 : 2);
            mask[a]|=std::uint8_t(1u<<direction);
            return true;
        };
        run(open,&out,false,{},true);
    }

private:
    template<class Open>
    void run(Open open,std::ostream* out,bool audit_only,const WindowObserver& windows,bool recolor) {
        const bool measure=out || static_cast<bool>(windows);
        native_.reset();
        for (int x = 0; x < side_; ++x) {
            for (int y = 0; y < side_; ++y) {
                const int start = x * area_ + y * side_;
                for (int z = 0; z < side_; ++z) {
                    const int a = start + z;
                    if (internal_step_[x] && open(a, a + area_)) native_.join(a, a + area_);
                    if (internal_step_[y] && open(a, a + side_)) native_.join(a, a + side_);
                    if (internal_step_[z] && open(a, a + 1)) native_.join(a, a + 1);
                }
            }
        }

        std::array<int, 2> native_open{};
        std::array<Counters, budgets.size()> counters;
        if (measure)
            for (auto& forest : edited_) forest = native_;
        Audit audit(out && audit_only ? volume_ : 0);
        if(!audit.leaf.empty())
            for(int i=0;i<volume_;i++) audit.leaf[i]=native_.root(i);
        for (std::size_t jlevel=0;jlevel<layers_.size();++jlevel) for(const auto& edges:layers_[jlevel]) {
            const int level = jlevel+1==layers_.size();
            leave_first_arm_uncut_=depth_match_ && jlevel+2<layers_.size();
            if (measure) {
                const auto first = rank_pairs(edited_.front(), edges, jlevel==0 && !leave_first_arm_uncut_ ? 1 : 0);
                if (jlevel==0) {
                    // The two arms have the same input leaf components at this parent.
                    join_group(edges, first, first, level, counters, native_open,audit,open);
                } else {
                    // Each arm's root sees that arm's completed lower-level graph.
                    if(!audit.leaf.empty() && level) for(int j=0;j<2;j++){
                        for(int i=0;i<volume_;i++){
                            audit.dirty[j][i]=audit.marked[j][audit.leaf[i]];
                            audit.middle[j][i]=edited_[j].root(i);
                        }
                        std::fill(audit.marked[j].begin(),audit.marked[j].end(),0);
                    }
                    const auto second = rank_pairs(edited_.back(), edges, 1);
                    join_group(edges, first, second, level, counters, native_open,audit,open);
                }
            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }
        }

        if(windows)windows(native_,edited_[1]);
        if(out && audit_only) {
            for(int j=0;j<2;j++){
                std::vector<int> full(volume_),modified(volume_);
                std::int64_t dirty=0,full2=0,mod2=0,outer_full2=0,outer_mod2=0;
                for(int i=0;i<volume_;i++){
                    const int a=native_.root(i), b=edited_[j].root(i);
                    full2+=native_.mass(a);mod2+=edited_[j].mass(b);
                    if(audit.dirty[j][i] || audit.marked[j][audit.middle[j][i]]){++dirty;continue;}
                    outer_full2+=2*full[a]+1;
                    outer_mod2+=2*modified[b]+1;
                    ++full[a];
                    ++modified[b];
                }
                if(j)*out<<',';
                *out<<full2<<','<<mod2<<','<<dirty<<','<<outer_full2<<','<<outer_mod2
                    <<','<<audit.largest_omitted[j][0]<<','<<audit.largest_omitted[j][1]
                    <<','<<audit.max_product[j]<<','<<audit.nonterminal[j]<<','<<audit.no_degree_two[j]<<','<<audit.discarded[j];
            }
            *out<<'\n';
        } else if (out) {
            *out << native_open[0] << ',' << native_open[1];
            for (const auto& count : counters)
                for (std::size_t level = 0; level < native_open.size(); ++level) {
                    *out << ',' << count.available[level] << ',' << count.selected[level]
                         << ',' << count.open[level];
                }
            native_.write(*out);
            for (const auto& forest : edited_) forest.write(*out);
            *out << '\n';
        }
        if(!recolor)return;
        for (int i = 0; i < volume_; ++i)
            if (native_.is_root(i)) next_color_[i] = static_cast<std::uint8_t>(rng_() >> 63);
        for (int i = 0; i < volume_; ++i) spin_[i] = next_color_[native_.root(i)];
    }

private:
    int side_, area_, volume_, leaf_;
    static inline const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2 * beta) * 0x1p53);
    std::mt19937_64 rng_;
    std::vector<std::uint8_t> spin_, next_color_, internal_step_;
    Forest native_;
    std::array<Forest, budgets.size()> edited_;
    bool fractional_,deep_,depth_match_,leave_first_arm_uncut_=false;
    std::vector<std::vector<std::vector<Bond>>> layers_;
    std::vector<double> contact_weight_;

    void add_seam(int coordinate, int a, int stride,int x,int y,int z) {
        const int boundary = coordinate + 1;
        if(boundary==side_ || boundary%leaf_)return;
        int step=boundary/leaf_,level=0,width=2*leaf_;
        while(step%2==0){step/=2;++level;width*=2;}
        const int n=side_/width;
        layers_[level][(x/width*n+y/width)*n+z/width].emplace_back(a,a+stride);
    }

    bool draw(int a, int b) {
        return spin_[a] == spin_[b] && (rng_() >> 11) < cutoff;
    }

    int budget_for(int available,int arm) const {
        if (depth_match_ && leave_first_arm_uncut_ && arm==0) return available;
        const int percent=deep_ ? (arm==0 && !depth_match_ ? 75 : 90) : fractions[arm];
        return fractional_ ? (available*percent+99)/100 : std::min(available,budgets[arm]);
    }

    Matching rank_pairs(Forest& forest, const std::vector<Bond>& edges, int arm) {
        Matching match;
        match.bond_pair.reserve(edges.size());
        for (const auto& [a, b] : edges) {
            auto left = forest.root(a), right = forest.root(b);
            if (left == right) throw std::runtime_error("unopened seam has an already joined pair");
            if (left > right) std::swap(left, right);
            match.bond_pair.push_back((static_cast<PairKey>(left) << 32) | static_cast<PairKey>(right));
        }
        auto pairs = match.bond_pair;
        std::sort(pairs.begin(), pairs.end());
        std::vector<std::pair<double, PairKey>> scores;
        for (std::size_t first = 0; first < pairs.size();) {
            const PairKey key = pairs[first];
            std::size_t last = first + 1;
            while (last < pairs.size() && pairs[last] == key) ++last;
            const auto left = static_cast<int>(key >> 32), right = static_cast<int>(key & 0xffffffffULL);
            scores.emplace_back(static_cast<double>(forest.mass(left)) * forest.mass(right)
                                * contact_weight_[last - first], key);
            first = last;
        }
        match.available = static_cast<int>(scores.size());
        const auto retained = budget_for(match.available,arm);
        std::partial_sort(scores.begin(), scores.begin() + retained, scores.end(), std::greater<>());
        match.ranked_pair.reserve(retained);
        for (int i = 0; i < retained; ++i) match.ranked_pair.push_back(scores[i].second);
        return match;
    }

    template<class Open>
    void join_group(const std::vector<Bond>& edges, const Matching& small, const Matching& large, int level,
                    std::array<Counters, budgets.size()>& counters, std::array<int, 2>& native_open,Audit& audit,Open& open) {
        const std::array choices{&small, &large};
        std::array<std::vector<PairKey>, budgets.size()> selected;
        for (std::size_t arm = 0; arm < budgets.size(); ++arm) {
            const auto& match = *choices[arm];
            const auto keep = budget_for(match.available,int(arm));
            selected[arm].assign(match.ranked_pair.begin(), match.ranked_pair.begin() + keep);
            std::sort(selected[arm].begin(), selected[arm].end());
            if(!audit.leaf.empty()) {
                auto pairs=match.bond_pair;
                std::sort(pairs.begin(),pairs.end());pairs.erase(std::unique(pairs.begin(),pairs.end()),pairs.end());
                std::vector<int> degree(volume_,0);
                for(auto key:pairs){++degree[int(key>>32)];++degree[int(key&0xffffffffULL)];}
                for(auto key:pairs){
                    if(std::binary_search(selected[arm].begin(),selected[arm].end(),key))continue;
                    int u=int(key>>32),v=int(key&0xffffffffULL);
                    int a=edited_[arm].mass(u),b=edited_[arm].mass(v);
                    audit.marked[arm][u]=audit.marked[arm][v]=1;
                    audit.largest_omitted[arm][level]=std::max({audit.largest_omitted[arm][level],a,b});
                    audit.max_product[arm]=std::max(audit.max_product[arm],std::int64_t(a)*b);
                    audit.nonterminal[arm]+=std::min(degree[u],degree[v])>1;
                    audit.no_degree_two[arm]+=std::min(degree[u],degree[v])>2;
                    ++audit.discarded[arm];
                }
            }
            counters[arm].available[level] += match.available;
            counters[arm].selected[level] += keep;
        }
        for (std::size_t j = 0; j < edges.size(); ++j) {
            const auto [a, b] = edges[j];
            if (!open(a, b)) continue;
            ++native_open[level];
            native_.join(a, b);
            for (std::size_t arm = 0; arm < budgets.size(); ++arm) {
                const auto key = choices[arm]->bond_pair[j];
                if (std::binary_search(selected[arm].begin(), selected[arm].end(), key)) {
                    edited_[arm].join(a, b);
                    ++counters[arm].open[level];
                }
            }
        }
    }
};

}  // namespace

#ifndef FK_PARENT_PRUNE_LIBRARY
int main(int argc, char** argv) {
    try {
        const bool audit=argc==7 && std::string(argv[6])=="--audit-fraction";
        const bool depth_match=argc==7 && std::string(argv[6])=="--matched-depth";
        const bool deep=depth_match || (argc==7 && std::string(argv[6])=="--deep-fraction");
        const bool fractional=audit || deep || (argc==7 && std::string(argv[6])=="--fraction");
        if (argc != 6 && !fractional) throw std::invalid_argument("expected side seed burn kept csv [--fraction]");
        const int side = std::stoi(argv[1]);
        const auto seed = std::stoull(argv[2]);
        const int burn = std::stoi(argv[3]), kept = std::stoi(argv[4]);
        if (side < 4 || side > (deep ? 256 : 128) || side % 4 || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid sample parameters");
        if(deep && (side<32 || (side&(side-1))))throw std::invalid_argument("deep mode requires dyadic side at least 32");
        std::ofstream out(argv[5]);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        const std::array<std::string,2> arms=depth_match ? std::array<std::string,2>{"P90last2","P90"} :
            deep ? std::array<std::string,2>{"P75","P90"} :
            (fractional ? std::array<std::string,2>{"P50","P75"} : std::array<std::string,2>{"B128","B1024"});
        if(audit){
            for(int j=0;j<2;j++)for(std::string key:{"full2","mod2","dirty","outer_full2","outer_mod2","lower_max","root_max","max_product","nonterminal","no_degree_two","discarded"}){
                if(j || key!="full2")out<<',';
                out<<arms[j]<<'_'<<key;
            }
        }else{
        out << "native_lower_open,native_root_open";
        for (const auto& arm : arms)
            for (const auto level : {"lower", "root"})
                for (const auto what : {"available", "selected", "open"})
                    out << ',' << arm << '_' << level << '_' << what;
        for (const auto& arm : std::array<std::string,3>{"native",arms[0],arms[1]}) {
            out << ',' << arm << "_second";
            for (int j = 1; j <= rank_count; ++j) out << ',' << arm << "_a" << j;
        }
        }
        out << '\n';
        const auto start = std::chrono::steady_clock::now();
        Chain chain(side, seed,fractional,deep,depth_match);
        for (int i = 0; i < burn; ++i) chain.sweep();
        for (int i = 0; i < kept; ++i) {
            chain.sweep(&out,audit);
            if ((i + 1) % 128 == 0) out.flush();
        }
        out.close();
        const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
        std::cout << side << ' ' << seed << ' ' << kept << ' ' << elapsed.count() << " s\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
#endif

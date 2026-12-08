#define main overlap_inheritance_cli
#include "overlap-inheritance.cpp"
#undef main

namespace collar {
using Point = std::array<int,3>;
constexpr std::array<const char*, 2> child_modes{"free", "halo"};
constexpr std::array<const char*, 2> parent_modes{"union", "parent"};

struct Box {
    Point low;
    int side;
};

class Replay {
public:
    Replay(int L, const char *spin_path, const char *label_path)
        : mask(L*L*L/8), C(L/2), saved(std::min(64,C)), L(L), spins(L*L*L),
          cropped(saved*saved*saved), spin_file(spin_path, std::ios::binary),
          label_file(label_path, std::ios::binary) {
        spin_file.exceptions(std::ios::failbit | std::ios::badbit);
        label_file.exceptions(std::ios::failbit | std::ios::badbit);
    }

    void take(std::uint64_t seed, std::uint64_t cutoff) {
        spin_file.read(reinterpret_cast<char*>(spins.data()), spins.size());
        label_file.read(reinterpret_cast<char*>(cropped.data()), cropped.size()*sizeof(cropped.front()));
        label_file.seekg(cropped.size()*sizeof(cropped.front()), std::ios::cur);
        const int start = L/4, offset = (C-saved)/2;
        const int local_edges[]{C*C,C,1}, physical_edges[]{L*L,L,1};
        std::mt19937_64 generator(seed);
        Forest forest(C*C*C);
        for (int x = 0; x < C; ++x)
            for (int y = 0; y < C; ++y)
                for (int z = 0; z < C; ++z) {
                    const int a = index(x,y,z,C), p = index(x+start,y+start,z+start,L);
                    const int coords[]{x,y,z};
                    std::uint8_t bits = 0;
                    if (spins[p] > 1)
                        throw std::logic_error("archived spin is not binary");
                    // Match bulk-overlap Sample::draw_center, including its conditional
                    // consumption of one PRNG word only for equal-spin endpoints.
                    for (int axis = 0; axis < 3; ++axis)
                        if (coords[axis]+1 < C && spins[p] == spins[p+physical_edges[axis]]
                            && (generator() >> 11) < cutoff) {
                            forest.join(a,a+local_edges[axis]);
                            bits |= 1 << axis;
                        }
                    mask[a] = bits;
                }
        for (int x = 0; x < saved; ++x)
            for (int y = 0; y < saved; ++y)
                for (int z = 0; z < saved; ++z) {
                    const int r = forest.root(index(x+offset,y+offset,z+offset,C));
                    const unsigned label = index(start+r/(C*C),start+(r/C)%C,start+r%C,L);
                    if (label != cropped[index(x,y,z,saved)])
                        throw std::logic_error("complete center replay differs from the archived crop root");
                }
    }

    Labels restricted(const Box &box, const Box &core) const {
        // The full center partition, when requested, was independently checked
        // against these retained representative IDs during replay.
        if (box.side == C) {
            Labels labels;
            labels.reserve(core.side*core.side*core.side);
            const int offset = (C-saved)/2;
            for (int x = 0; x < core.side; ++x)
                for (int y = 0; y < core.side; ++y)
                    for (int z = 0; z < core.side; ++z)
                        labels.push_back(cropped[index(x+core.low[0]-offset,y+core.low[1]-offset,
                                                       z+core.low[2]-offset,saved)]);
            return labels;
        }
        const int w = box.side;
        Forest forest(w*w*w);
        const int directions[]{w*w,w,1};
        for (int x = 0; x < w; ++x)
            for (int y = 0; y < w; ++y)
                for (int z = 0; z < w; ++z) {
                    const int i = index(x,y,z,w);
                    const auto bits = mask[index(x+box.low[0],y+box.low[1],z+box.low[2],C)];
                    const int p[]{x,y,z};
                    for (int axis = 0; axis < 3; ++axis)
                        if (p[axis]+1 < w && (bits & (1 << axis)))
                            forest.join(i,i+directions[axis]);
                }
        Point delta{};
        for (int axis = 0; axis < 3; ++axis)
            delta[axis] = core.low[axis]-box.low[axis];
        Labels labels;
        labels.reserve(core.side*core.side*core.side);
        for (int x = 0; x < core.side; ++x)
            for (int y = 0; y < core.side; ++y)
                for (int z = 0; z < core.side; ++z)
                    labels.push_back(forest.root(index(x+delta[0],y+delta[1],z+delta[2],w)));
        return labels;
    }

private:
    std::vector<std::uint8_t> mask;
    int C, saved, L;
    std::vector<std::uint8_t> spins;
    Labels cropped;
    std::ifstream spin_file, label_file;
};

Box centered(int width, int center) {
    const int low = (center-width)/2;
    return {{low,low,low},width};
}

struct Geometry {
    Window w;
    Box parent, union_halo, core;
    std::array<Box,8> child{}, halo{};
    std::array<std::vector<int>,8> child_sites{};

    Geometry(int width, int center)
        : w(width, center), parent(centered(2*width,center)), union_halo(centered(3*width/2,center)),
          core(centered(width,center)) {
        const int s = width/2;
        for (int i = 0; i < 8; ++i) {
            child[i] = core;
            child[i].side = s;
            for (int axis = 0; axis < 3; ++axis)
                child[i].low[axis] += s*((i >> (2-axis)) & 1);
            halo[i] = child[i];
            halo[i].side = 2*s;
            for (int &x : halo[i].low)
                x -= s/2;
        }
        for (std::size_t i = 0; i < w.child.size(); ++i)
            child_sites[w.child[i]].push_back(i);
    }
};

struct Partitions {
    std::array<Labels,2> parent;
    std::array<std::array<Labels,8>,2> child;

    Partitions(const Replay &replay, const Geometry &g) {
        parent[0] = replay.restricted(g.union_halo,g.core);
        parent[1] = replay.restricted(g.parent,g.core);
        for (int i = 0; i < 8; ++i) {
            child[0][i] = replay.restricted(g.child[i],g.child[i]);
            child[1][i] = replay.restricted(g.halo[i],g.child[i]);
        }
        std::unordered_map<std::uint32_t,std::uint32_t> seen;
        seen.reserve(g.w.saved_id.size()/2);
        for (std::size_t i = 0; i < parent[0].size(); ++i)
            if (seen.try_emplace(parent[0][i],parent[1][i]).first->second != parent[1][i])
                throw std::logic_error("the union of child halos does not refine the parent halo");
        for (int i = 0; i < 8; ++i) {
            seen.clear();
            for (std::size_t p = 0; p < child[1][i].size(); ++p)
                if (seen.try_emplace(child[1][i][p],parent[0][g.child_sites[i][p]]).first->second
                    != parent[0][g.child_sites[i][p]])
                    throw std::logic_error("a child halo does not refine its union halo");
        }
    }
};

struct Ranking {
    Leaders leaders{};
    Mass child_square_sum = 0;
};

Ranking rank(const Geometry &g, const Partitions &a, const Partitions &b, int mode,
             std::vector<std::uint64_t> &keys) {
    constexpr int child_bits = 18;
    constexpr unsigned mask = (1u << child_bits)-1;
    Ranking ranking;
    for (int i = 0; i < 8; ++i) {
        keys.clear();
        for (std::size_t p = 0; p < g.child_sites[i].size(); ++p)
            keys.push_back((std::uint64_t(a.child[mode][i][p]) << (2*child_bits))
                           | (std::uint64_t(b.child[mode][i][p]) << child_bits) | p);
        std::sort(keys.begin(), keys.end());
        for (auto it = keys.cbegin(); it != keys.cend();) {
            const auto first = it;
            const auto label = *it >> child_bits;
            const int representative = g.child_sites[i][*it & mask];
            do {
                ++it;
            } while (it != keys.cend() && (*it >> child_bits) == label);
            auto &best = ranking.leaders[i].front();
            const Mass n = it-first;
            ranking.child_square_sum += n*n;
            if (n > best.mass || (n == best.mass && representative < best.representative))
                best = {representative,n};
        }
    }
    return ranking;
}

void write_hist(std::ostream &out, const Histogram &hist) {
    out << ',' << hist.max_square << ',' << hist.square << ',' << hist.within;
}

void write_anchors(std::ostream &out, const Histogram &hist, const Picked &picked) {
    for (Mass mass : hist.anchor_mass)
        out << ',' << mass;
    out << ',' << hist.oracle1_square << ',' << picked.square;
}

void evaluate(std::ostream &out, const Geometry &g, const Partitions &a, const Partitions &b,
              std::vector<std::uint64_t> &keys) {
    const std::array ranked{rank(g,a,b,0,keys),rank(g,a,b,1,keys)};
    for (int i = 0; i < 8; ++i)
        if (ranked[0].leaders[i].front().mass > ranked[1].leaders[i].front().mass)
            throw std::logic_error("the child halo reduced the top joint mass");
    if (ranked[0].child_square_sum > ranked[1].child_square_sum)
        throw std::logic_error("the child halo reduced its total joint square mass");
    Mass max_previous = 0, square_previous = 0;
    for (int p = 0; p < 2; ++p) {
        std::array<Histogram,2> hist;
        for (int c = 0; c < 2; ++c)
            hist[c] = measure_parent(g.w,a.parent[p],b.parent[p],ranked[c].leaders,keys);
        if (hist[0].max_square != hist[1].max_square || hist[0].square != hist[1].square
            || hist[0].max_square < max_previous || hist[0].square < square_previous)
            throw std::logic_error("the core histogram depends on chosen anchors or violates refinement");
        max_previous = hist[0].max_square;
        square_previous = hist[0].square;
        write_hist(out,hist[0]);
        for (int c = 0; c < 2; ++c)
            write_anchors(out,hist[c],measure_picked(ranked[c].leaders,a.parent[p],b.parent[p],1));
    }
    for (const auto &mode : ranked) {
        out << ',' << mode.child_square_sum;
        for (const auto &child : mode.leaders)
            out << ',' << child.front().mass << ',' << child.front().representative;
    }
    out << '\n';
}

void analyze(int L, int frames, double beta, const char *destination, char **paths) {
    std::vector<Replay> replicas;
    replicas.reserve(chains);
    for (int i = 0; i < chains; ++i)
        replicas.emplace_back(L,paths[2*i],paths[2*i+1]);
    std::vector<Geometry> windows;
    for (int w = 8; w <= L/4; w *= 2)
        windows.emplace_back(w,L/2);
    std::ofstream out(destination);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << "sample,left,right,w";
    for (const char *p : parent_modes) {
        out << ',' << p << "_max_square," << p << "_square," << p << "_within";
        for (const char *c : child_modes) {
            for (int i = 0; i < 8; ++i)
                out << ',' << p << '_' << c << "_anchor" << i;
            out << ',' << p << '_' << c << "_oracle1_square," << p << '_' << c << "_y1_square";
        }
    }
    for (const char *c : child_modes) {
        out << ',' << c << "_child_square_sum";
        for (int i = 0; i < 8; ++i)
            out << ',' << c << "_child" << i << ',' << c << "_rep" << i;
    }
    out << '\n';
    std::vector<std::uint64_t> keys;
    const auto cutoff = static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53);
    for (int frame = 0; frame < frames; ++frame) {
        for (auto &replica : replicas) {
            std::uint64_t seed;
            if (!(std::cin >> seed))
                throw std::logic_error("missing archived FK seed");
            replica.take(seed,cutoff);
        }
        for (const auto &g : windows) {
            std::vector<Partitions> parts;
            parts.reserve(chains);
            for (const auto &r : replicas)
                parts.emplace_back(r,g);
            for (int a = 0; a < chains; ++a)
                for (int b = a+1; b < chains; ++b) {
                    out << frame << ',' << a << ',' << b << ',' << g.w.w;
                    evaluate(out,g,parts[a],parts[b],keys);
                }
        }
    }
}
}

#ifndef OVERLAP_COLLAR_NO_MAIN
int main(int argc, char **argv) {
    try {
        if (argc != 13)
            throw std::invalid_argument("expected L, frames, beta, output, and four spin/label pairs");
        const int L = std::stoi(argv[1]), frames = std::stoi(argv[2]);
        const double beta = std::stod(argv[3]);
        if (L < 32 || L > 256 || L%4 || frames < 1 || !(beta > 0))
            throw std::invalid_argument("invalid original ES dimensions or beta");
        collar::analyze(L,frames,beta,argv[4],argv+5);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
#endif

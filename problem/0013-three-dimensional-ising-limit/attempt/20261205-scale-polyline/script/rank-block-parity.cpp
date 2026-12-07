// Exact block-even source certificate on the native four-replica ES graph.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main rank_glue_reference_main
#include "rank-glue.cpp"
#undef main
#pragma GCC diagnostic pop

namespace block_parity {

constexpr std::array widths{2,4,8,16};
constexpr int prefix_fields = 5, block_fields = 6;
using BlockRow = std::array<int,4>;
using Row = std::array<double,prefix_fields+widths.size()*block_fields>;

class Basis {
public:
    explicit Basis(int size) : pivots(size), active_column(size) {}

    void add(Sparse row) {
        for (int col : row) active_column[col] = true;
        while (!row.empty()) {
            auto& pivot = pivots[row.front()];
            if (pivot.empty()) {
                pivot = std::move(row);
                ++rank;
                return;
            }
            row = difference(row,pivot);
        }
    }

    bool active(int col) const { return active_column[col]; }

    Sparse signature(int col) const {
        Sparse row{col}, signature;
        while (!row.empty()) {
            const auto& pivot = pivots[row.front()];
            if (pivot.empty()) {
                signature.push_back(row.front());
                row.erase(row.begin());
            } else {
                row = difference(row,pivot);
            }
        }
        return signature;
    }

    int rank = 0;

private:
    std::vector<Sparse> pivots;
    std::vector<bool> active_column;
};

using Endpoints = std::array<std::vector<std::pair<int,double>>,4>;

double witness(int volume, const std::array<Endpoints,4>& endpoint, const Basis& basis) {
    std::array<std::vector<Source>,4> source;
    std::vector<int> index(4*volume,-1);
    for (int c = 0; c < 4; ++c) {
        for (int w = 0; w < 4; ++w) {
            for (const auto [root,mass] : endpoint[c][w]) {
                if (!basis.active(root)) continue;
                if (index[root] < 0) {
                    index[root] = static_cast<int>(source[c].size());
                    Source row;
                    row.signature = basis.signature(root);
                    for (int col : row.signature) row.hash ^= hash_var(col);
                    source[c].push_back(std::move(row));
                }
                source[c][index[root]].mass[w] += mass;
            }
        }
        if (source[c].empty()) return 0;
    }
    struct Pair { const Source* a; const Source* b; Sparse signature; };
    std::unordered_multimap<Word,Pair> left;
    left.reserve(source[0].size()*source[1].size());
    for (const auto& a : source[0]) {
        for (const auto& b : source[1])
            left.emplace(a.hash^b.hash,Pair{&a,&b,difference(a.signature,b.signature)});
    }
    double x = 0;
    for (const auto& c : source[2]) {
        for (const auto& d : source[3]) {
            const auto [first,last] = left.equal_range(c.hash^d.hash);
            if (first == last) continue;
            const auto signature = difference(c.signature,d.signature);
            for (auto it = first; it != last; ++it) {
                const auto& [a,b,left_signature] = it->second;
                if (left_signature != signature) continue;
                std::array<int,4> permutation{0,1,2,3};
                do {
                    x += a->mass[permutation[0]]*b->mass[permutation[1]]*
                         c.mass[permutation[2]]*d.mass[permutation[3]];
                } while (std::next_permutation(permutation.begin(),permutation.end()));
            }
        }
    }
    return x/24;
}

Sparse sparse(const BlockRow& row) { return Sparse(row.begin(),row.end()); }

std::vector<bool> peel(int size, const std::vector<BlockRow>& rows, std::vector<bool> protected_column) {
    std::vector<int> degree(size), head(size,-1), tail(4*rows.size()), pending;
    std::vector<bool> live(rows.size(),true);
    for (int i = 0; i < int(rows.size()); ++i) {
        for (int c = 0; c < 4; ++c) {
            const int col = rows[i][c];
            ++degree[col];
            tail[4*i+c] = head[col];
            head[col] = 4*i+c;
        }
    }
    for (int col = 0; col < size; ++col)
        if (degree[col] == 1 && !protected_column[col]) pending.push_back(col);
    while (!pending.empty()) {
        const int col = pending.back();
        pending.pop_back();
        if (degree[col] != 1) continue;
        int item = head[col];
        while (item >= 0 && !live[item/4]) item = tail[item];
        if (item < 0) throw std::logic_error("peeled column lost its only live row");
        const int i = item/4;
        live[i] = false;
        for (int q : rows[i])
            if (--degree[q] == 1 && !protected_column[q]) pending.push_back(q);
    }
    return live;
}

class Sampler {
public:
    Sampler(const Geometry& g, Word seed)
        : g(g), rng(seed), transformed(g.volume), amplitude(g.volume) {}

    Row draw(const std::array<Chain,4>& chains, bool verify) {
        corners.clear();
        for (int v = 0; v < g.volume; ++v) {
            transformed[v] = transform({chains[0].spin[v],chains[1].spin[v],chains[2].spin[v],chains[3].spin[v]});
            for (int c = 0; c < 4; ++c) amplitude[v][c] = std::abs(transformed[v][c]);
            if (amplitude[v][0] == 1) corners.push_back(v);
        }
        const int size = 4*g.volume;
        Dsu dsu(size);
        int raw_rank = 0, edges = 0;
        std::vector<ColoredEdge> audit_edge;
        for (auto [a,b] : g.edges) {
            for (int c = 0; c < 4; ++c) {
                const int product = transformed[a][c]*transformed[b][c];
                if (product <= 0 || uniform(rng) >= -std::expm1(-2*beta*product)) continue;
                const int u = dsu.root(c*g.volume+a), v = dsu.root(c*g.volume+b);
                raw_rank += u != v;
                dsu.join(u,v);
                ++edges;
                if (verify) audit_edge.push_back({a,b,c,0,0,true});
            }
        }
        std::array<Endpoints,4> endpoint;
        std::vector<bool> protected_column(size);
        for (int c = 0; c < 4; ++c) {
            for (int w = 0; w < 4; ++w) {
                for (const auto entry : g.windows[w]) {
                    const int r = amplitude[entry.site][c];
                    if (!r) continue;
                    const int id = dsu.root(c*g.volume+entry.site);
                    endpoint[c][w].emplace_back(id,entry.weight*r);
                    protected_column[id] = true;
                }
            }
        }
        std::vector<BlockRow> rows;
        for (int v : corners) {
            rows.push_back({dsu.root(v),dsu.root(g.volume+v),dsu.root(2*g.volume+v),dsu.root(3*g.volume+v)});
        }
        const auto live = peel(size,rows,std::move(protected_column));
        const int peeled = static_cast<int>(std::count(live.begin(),live.end(),false));
        Basis physical(size);
        for (int i = 0; i < int(rows.size()); ++i)
            if (live[i]) physical.add(sparse(rows[i]));
        const double x = witness(g.volume,endpoint,physical);
        const int full_rank = raw_rank+peeled+physical.rank;
        if (verify) {
            const std::vector<std::uint8_t> open(audit_edge.size(),1);
            if (std::abs(x-contact(g,amplitude,audit_edge,open)) > 1e-12)
                throw std::logic_error("full witness disagrees with the native contact kernel");
        }
        Row result{};
        result[0] = x;
        result[1] = corners.size();
        result[2] = raw_rank;
        result[3] = full_rank;
        result[4] = edges;
        double previous_read = 0;
        int previous_missing = full_rank-raw_rank;
        for (int k = 0; k < int(widths.size()); ++k) {
            const int width = widths[k];
            auto* field = result.data()+prefix_fields+k*block_fields;
            if (width > g.side) {
                std::fill_n(field,block_fields,-1);
                continue;
            }
            const int m = g.side/width;
            std::vector<int> aux(m*m*m,-1);
            std::vector<int> block(corners.size());
            int occupied = 0;
            for (int i = 0; i < int(corners.size()); ++i) {
                const int key = tile(g,corners[i],width);
                if (aux[key] < 0) aux[key] = occupied++;
                block[i] = aux[key];
            }
            Basis augmented(size+occupied);
            for (int i = 0; i < int(rows.size()); ++i) {
                if (!live[i]) continue;
                auto row = sparse(rows[i]);
                row.push_back(size+block[i]);
                augmented.add(std::move(row));
            }
            if (occupied) augmented.add({size+block[0]});
            const int anchored_rank = raw_rank+peeled+augmented.rank-occupied;
            const int missing = full_rank-anchored_rank;
            const double certificate = missing ? witness(g.volume,endpoint,augmented) : x;
            if (missing < 0 || missing > previous_missing || missing > std::max(0,occupied-1) ||
                certificate < previous_read-1e-12 || certificate > x+1e-12 ||
                (width == g.side && missing != 0))
                throw std::logic_error("nested block parity certificate failed");
            if (verify) {
                Basis direct(size);
                std::vector<int> rep(occupied,-1);
                for (int i = 0; i < int(rows.size()); ++i) {
                    const int b = block[i];
                    if (rep[b] < 0) rep[b] = i;
                    else direct.add(difference(sparse(rows[i]),sparse(rows[rep[b]])));
                }
                if (occupied) direct.add(sparse(rows[0]));
                if (direct.rank+raw_rank != anchored_rank ||
                    std::abs(witness(g.volume,endpoint,direct)-certificate) > 1e-12 ||
                    std::abs(witness(g.volume,endpoint,augmented)-certificate) > 1e-12)
                    throw std::logic_error("auxiliary rank or source certificate fails direct even-difference check");
            }
            field[0] = certificate;
            field[1] = occupied;
            field[2] = missing;
            field[3] = anchored_rank;
            field[4] = missing == 0;
            field[5] = std::abs(x-certificate) <= 1e-12;
            previous_read = certificate;
            previous_missing = missing;
        }
        return result;
    }

private:
    const Geometry& g;
    std::mt19937_64 rng;
    std::vector<Spin> transformed, amplitude;
    std::vector<int> corners;
};

} // namespace block_parity

int main(int argc, char** argv) {
    try {
        if (argc != 11) throw std::invalid_argument("expected side burn kept verify output and five seeds");
        const int side = std::stoi(argv[1]), burn = std::stoi(argv[2]), kept = std::stoi(argv[3]);
        const bool verify = std::stoi(argv[4]);
        if ((side != 8 && side != 16) || burn < 0 || kept <= 0)
            throw std::invalid_argument("invalid block parity sample settings");
        std::array<Word,5> seeds{};
        for (int i = 0; i < int(seeds.size()); ++i) seeds[i] = std::stoull(argv[6+i]);
        const Geometry g(side,true);
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        block_parity::Sampler sampler(g,seeds[4]);
        std::ofstream out(argv[5],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int k = 0; k < burn; ++k) for (auto& chain : chains) chain.sweep();
        for (int k = 0; k < kept; ++k) {
            for (auto& chain : chains) chain.sweep();
            const auto row = sampler.draw(chains,verify && k < 3);
            out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

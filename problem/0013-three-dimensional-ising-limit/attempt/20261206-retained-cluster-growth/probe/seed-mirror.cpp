#define FK_PARENT_PRUNE_LIBRARY
#include "seed-mirror-native.hpp"

#include <limits>
#include <unordered_map>

namespace {

class MirrorRecord {
public:
    explicit MirrorRecord(int side) : L(side), s(side/4), area(side*side), n(side*area) {
        const std::uint64_t width = static_cast<std::uint64_t>(s);
        const auto square = width*width;
        const auto seventh = square*square*square*width;
        while (true) {
            const auto t = static_cast<std::uint64_t>(threshold);
            if (t*t*t*t >= seventh) break;
            ++threshold;
        }
    }

    int leaf(int v) const {
        const int x = (v/area)/s, y = (v/L%L)/s, z = (v%L)/s;
        return 16*x + 4*y + z;
    }

    void leaves(Forest& f) {
        pieces.clear();
        masses.fill(0);
        ties.fill(0);
        for (auto& row : keys) row.fill(std::numeric_limits<int>::max());
        for (int v=0; v<n; ++v) {
            if (!f.is_root(v)) continue;
            const int q=leaf(v), m=f.mass(v);
            pieces.emplace_back(v,m);
            if (m>masses[q]) {masses[q]=m; ties[q]=1;}
            else if (m==masses[q]) ++ties[q];
        }
        for (int v=0; v<n; ++v) {
            const int q=leaf(v);
            if (f.mass(f.root(v))!=masses[q]) continue;
            const std::array<int,4> priority{v,v+(L-1-2*(v/area))*area,
                                              v+(L-1-2*(v/L%L))*L,v+L-1-2*(v%L)};
            for (int d=0; d<4; ++d)
                if (priority[d]<keys[q][d]) {keys[q][d]=priority[d]; reps[q][d]=v;}
        }
    }

    void parents(const Forest& f) {
        parent_masses.fill(0);
        for (int v=0; v<n; ++v) {
            if (!f.is_root(v)) continue;
            const int p=4*(v/area/(2*s))+2*((v/L%L)/(2*s))+(v%L)/(2*s);
            parent_masses[p]=std::max(parent_masses[p], f.mass(v));
        }
    }

    void fragments(Forest& f, int sample) {
        int largest = 0;
        for (int v=0; v<n; ++v)
            if (f.is_root(v)) largest = std::max(largest, f.mass(v));
        int winner = -1, representative = -1;
        for (int v=0; v<n; ++v) {
            const int root = f.root(v);
            if (f.mass(root) == largest) {winner=root; representative=v; break;}
        }
        std::vector<std::array<int,3>> by_host(n, {0,0,0});
        for (const auto& [v,m] : pieces) {
            auto& sums = by_host[f.root(v)];
            sums[0] += m;
            if (m >= threshold) sums[1] += m;
            if (m >= s*s) sums[2] += m;
        }
        int max_first = 0, max_second = 0;
        for (int v=0; v<n; ++v) {
            if (!f.is_root(v)) continue;
            const auto& a = by_host[v];
            if (a[0] != f.mass(v) || a[2] > a[1] || a[1] > a[0])
                throw std::logic_error("leaf pieces do not partition the native host cluster");
            max_first=std::max(max_first,a[1]);
            max_second=std::max(max_second,a[2]);
        }
        int seed_mass=0, seed_count=0;
        std::uint64_t seed_mask=0;
        for (int q=0;q<64;++q) {
            if (f.root(reps[q][0])!=winner) continue;
            seed_mass+=masses[q];
            ++seed_count;
            seed_mask |= std::uint64_t{1} << q;
        }
        const auto& a=by_host[winner];
        std::cout<<"F,"<<sample<<','<<largest<<','<<representative<<','<<seed_count<<','<<seed_mask
                 <<','<<seed_mass<<','<<threshold<<','<<a[1]<<','<<max_first
                 <<','<<s*s<<','<<a[2]<<','<<max_second<<'\n';
    }

    void finish(Forest& f, int sample) {
        fragments(f,sample);
        std::cout<<"A,"<<sample;
        f.write(std::cout);
        for (int p:parent_masses) std::cout<<','<<p;
        for (int q=0; q<64; ++q) std::cout<<','<<masses[q]<<','<<reps[q][0];
        std::cout<<'\n';
        std::array<std::unordered_map<int,int>,64> counts;
        std::array<long long,64> squares{};
        for (int v=0; v<n; ++v) {
            const int q=leaf(v), rt=f.root(v);
            squares[q]+=2LL*counts[q][rt]++ + 1;
        }
        const std::array<int,3> stride{16,4,1};
        for (int d=0; d<3; ++d) for (int a=0; a<64; ++a) {
            if ((a/stride[d])%4 != 1) continue;
            const int b=a+stride[d], u=f.root(reps[a][0]), v=f.root(reps[b][d+1]);
            long long cross=0;
            for (const auto& [root,mass]:counts[a]) {
                const auto it=counts[b].find(root);
                if (it!=counts[b].end()) cross+=static_cast<long long>(mass)*it->second;
            }
            auto overlap=[&](int q,int root) {
                auto it=counts[q].find(root);
                return it==counts[q].end()?0:it->second;
            };
            std::cout<<"P,"<<sample<<','<<d<<','<<a<<','<<b<<','<<squares[a]<<','<<squares[b]
                     <<','<<cross<<','<<overlap(a,u)<<','<<overlap(b,v)<<','<<overlap(b,u)
                     <<','<<overlap(a,v)<<','<<u<<','<<v<<','<<ties[a]<<','<<ties[b]
                     <<','<<(f.root(reps[b][0])!=v)<<'\n';
        }
    }

private:
    int L,s,area,n,threshold=1;
    std::vector<std::pair<int,int>> pieces;
    std::array<int,64> masses{},ties{};
    std::array<int,8> parent_masses{};
    std::array<std::array<int,4>,64> keys{},reps{};
};
}

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    const int L=std::stoi(argv[1]), burn=std::stoi(argv[3]), frames=std::stoi(argv[4]);
    Chain chain(L,std::stoull(argv[2]),true,true);
    for (int i=0; i<burn; ++i) chain.sweep();
    MirrorRecord record(L);
    int pos=0;
    chain.mirror_observer=[&](int stage,Forest& f) {
        if (stage==0) record.leaves(f);
        if (stage==1) record.parents(f);
        if (stage==2) record.finish(f,pos);
    };
    for (;pos<frames;++pos) chain.sweep();
}

#include "rank-magnetic-extension-library.inc"

namespace magnetic_order {

using magnetic_extension::Handle;
using magnetic_extension::Product;
constexpr int fields = 18;
constexpr double low_inclusion = 0.35;
using RowData = std::array<double,fields>;

// The proxy uses folded reflection windows and a single common corner.
// It does not enter the exact four-window count or the rank-selector law.
class Screen {
public:
    explicit Screen(const Geometry& g) : g(g) {
        std::vector<std::array<double,8>> weight(g.volume);
        for (int m=0; m<16; ++m) {
            for (int w=0; w<4; ++w) {
                for (const auto& entry : g.windows[w]) {
                    auto p=g.coordinate(entry.site);
                    if (m&8) p[0]=(p[0]+g.side/2)%g.side;
                    for (int j=0; j<3; ++j) {
                        if (m&(1<<j)) {
                            const int half=g.side/2;
                            p[j]=p[j]/half*half+half-1-p[j]%half;
                        }
                    }
                    weight[(p[0]*g.side+p[1])*g.side+p[2]][4*(m>>3)+w]+=entry.weight/8;
                }
            }
        }
        for (int v=0; v<g.volume; ++v) {
            for (int w=0; w<8; ++w) {
                if (weight[v][w]>0) windows.push_back({v,w,weight[v][w]});
            }
        }
    }

    double score(const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges,
                 const std::vector<int>& open, const std::vector<int>& corners) const {
        const int n=g.volume;
        Dsu clusters(4*n);
        for (const int i : open) {
            const auto& e=edges[i];
            clusters.join(e.color*n+e.a,e.color*n+e.b);
        }
        std::vector<std::array<double,8>> mass(4*n);
        std::vector<unsigned> present(4*n);
        for (const auto& entry : windows) {
            for (int c=0; c<4; ++c) {
                if (!r[entry.site][c]) continue;
                const int root=clusters.root(c*n+entry.site);
                mass[root][entry.window]+=entry.weight*r[entry.site][c];
                present[root]|=1u<<entry.window;
            }
        }
        double max_score=0;
        for (const int v : corners) {
            const std::array<int,4> root{clusters.root(v),clusters.root(n+v),
                                         clusters.root(2*n+v),clusters.root(3*n+v)};
            for (int parity=0; parity<2; ++parity) {
                const int offset=4*parity;
                unsigned united=0;
                int colors=0;
                for (const int u : root) {
                    const unsigned pattern=(present[u]>>offset)&15u;
                    united|=pattern;
                    colors+=(pattern!=0);
                }
                if (colors<3 || std::popcount(united)<3) continue;
                std::array<int,4> p{0,1,2,3};
                do {
                    const double a=mass[root[0]][offset+p[0]], b=mass[root[1]][offset+p[1]];
                    const double c=mass[root[2]][offset+p[2]], d=mass[root[3]][offset+p[3]];
                    const double z=a*b*c*d + 0.001*(a*b*c+a*b*d+a*c*d+b*c*d);
                    max_score=std::max(max_score,z);
                } while (std::next_permutation(p.begin(),p.end()));
            }
        }
        return max_score;
    }

private:
    const Geometry& g;
    struct Folded { int site,window; double weight; };
    std::vector<Folded> windows;
};

int order(int a,int b) { return int(a>b)-int(a<b); }

class Trial {
public:
    Trial(const Geometry& g, std::array<int,4> cut, Word graph_seed, Word gate_seed, double cutoff)
        : g(g), cut(cut), graph_rng(graph_seed), gate_rng(gate_seed), cutoff(cutoff), proxy(g), readout(g) {}

    RowData measure(const std::array<Chain,4>& spins) {
        std::vector<Spin> r(g.volume);
        std::vector<int> corners;
        for (int v=0; v<g.volume; ++v) {
            const auto q=transform({spins[0].spin[v],spins[1].spin[v],spins[2].spin[v],spins[3].spin[v]});
            for (int c=0; c<4; ++c) r[v][c]=std::abs(q[c]);
            if (r[v][0]==1) corners.push_back(v);
        }
        const auto edges=eligible(g,r);
        Product law(g,r,edges);
        int draws=0;
        const auto a=incoming(3,law,draws), b=incoming(3,law,draws);
        const int da=a->report[3], db=b->report[3];
        const int sign=order(da,db);
        const double z=std::max(proxy.score(r,edges,a->open,corners),proxy.score(r,edges,b->open,corners));
        const double q=z>=cutoff ? 1 : low_inclusion;
        const bool keep=q==1 || uniform(gate_rng)<q;
        RowData result{};
        result[0]=z;
        result[1]=q;
        result[2]=keep;
        result[3]=da;
        result[4]=db;
        result[13]=draws;
        result[14]=law.horizon();
        for (const auto& chain : spins) {
            for (const auto& window : g.windows) {
                double m=0;
                for (const auto& entry : window) m+=entry.weight*chain.spin[entry.site];
                result[12]+=m*m/16;
            }
        }
        if (!keep) return result;
        const auto xa=readout.sum(r,edges,a->open,corners), xb=readout.sum(r,edges,b->open,corners);
        const double x=std::accumulate(xa.begin(),xa.end(),0.0)/xa.size();
        const double y=std::accumulate(xb.begin(),xb.end(),0.0)/xb.size();
        const double raw=(x+y)/2, gain=(x-y)*sign/4;
        result[5]=raw/q;
        result[6]=gain/q;
        result[7]=(x-y)*(int(da>=cut[3])-int(db>=cut[3]))/(4*q);
        if (sign==0) result[10]=raw/q;
        else {
            result[8]=(sign>0?x:y)/(2*q);
            result[9]=(sign>0?y:x)/(2*q);
        }
        result[11]=(int(x>0)+int(y>0))/(2*q);
        result[15]=raw;
        result[16]=gain;
        result[17]=(xa[0]+xb[0])/(2*q);
        return result;
    }

private:
    const Geometry& g;
    std::array<int,4> cut;
    std::mt19937_64 graph_rng,gate_rng;
    double cutoff;
    Screen proxy;
    magnetic_extension::SourceReadout readout;

    bool hit(const Handle& p,int stage) const { return p->report[stage]>=cut[stage]; }

    Handle incoming(int stage,Product& law,int& draws) {
        if (stage==0) {
            for (int i=0; i<1024; ++i) {
                ++draws;
                auto x=law.draw(graph_rng);
                if (!hit(x,0) || !(graph_rng()&1)) return x;
            }
            throw std::runtime_error("prepaid width-four rejection exceeded bound");
        }
        auto x=incoming(stage-1,law,draws);
        if ((graph_rng()&1) && !hit(x,stage-1)) {
            auto y=incoming(stage-1,law,draws);
            if (hit(y,stage-1)) return y;
        }
        return x;
    }
};

} // namespace magnetic_order

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string_view(argv[1])=="--self-test") {
            magnetic_extension::check();
            if (magnetic_order::order(3,8)!=-1 || magnetic_order::order(8,8)!=0 ||
                magnetic_order::order(8,3)!=1) throw std::logic_error("raw rank ordering check failed");
            return 0;
        }
        if (argc!=15) throw std::invalid_argument("expected six seeds, four old cutoffs, diagnostic cutoff, burn, kept, output");
        const Geometry g(32,true);
        std::array<Word,6> seed{};
        for (int i=0; i<6; ++i) seed[i]=std::stoull(argv[i+1]);
        const std::array<int,4> cuts{std::stoi(argv[7]),std::stoi(argv[8]),std::stoi(argv[9]),std::stoi(argv[10])};
        const double threshold=std::stod(argv[11]);
        const int burn=std::stoi(argv[12]), kept=std::stoi(argv[13]);
        if (burn<0 || kept<=0) throw std::invalid_argument("invalid chain length");
        std::array<Chain,4> spins{Chain(g,seed[0]),Chain(g,seed[1]),Chain(g,seed[2]),Chain(g,seed[3])};
        magnetic_order::Trial trial(g,cuts,seed[4],seed[5],threshold);
        std::ofstream out(argv[14],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<burn; ++i) for (auto& chain : spins) chain.sweep();
        for (int i=0; i<kept; ++i) {
            for (auto& chain : spins) chain.sweep();
            const auto row=trial.measure(spins);
            out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

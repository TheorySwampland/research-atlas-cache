// Retire shared physical bonds while moving four labeled tips on one actual four-source odd graph.
#include "native-bypass-repeat-calibration-clean.hpp"

#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_bypass_repeat_soft_seam_entry
#include "native-bypass-repeat-soft-seam.cpp"
#undef main
#pragma GCC diagnostic pop

namespace native_bypass_four_tip {

using namespace native_bypass_repeat_soft_seam;
constexpr std::array<std::array<int,2>,6> pairs{{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}};
constexpr std::array<std::array<int,2>,3> wick_pairs{{{0,5},{1,4},{2,3}}};
using Tips=std::array<int,4>;
using SourceWitness=std::array<double,7>;

class FourSources {
public:
    FourSources(const Graph& graph,Word seed) : g(graph),parts(g.n),m(g.n),rng(seed) {
        std::vector<int> marked(g.n,-1);
        for (int a=0; a<4; ++a) for (const auto& [v,w] : g.windows[a]) {
            if (marked[v]>=0 || w<=0) throw std::logic_error("original four window supports must be disjoint and positive");
            marked[v]=a;
        }
    }

    SourceWitness draw(const FKChain& snapshot,Tips& tips) {
        for (int r : touched) m[r].fill(0);
        touched.clear();
        parts.reset();
        for (int e : snapshot.tree) parts.join(g.edges[e].first,g.edges[e].second);
        for (int a=0; a<4; ++a) for (const auto& [v,w] : g.windows[a]) {
            const int r=parts.root(v);
            auto& row=m[r];
            if (row==std::array<double,4>{}) touched.push_back(r);
            row[a]+=w;
        }
        SourceWitness measure{};
        std::array<double,4> family{};
        for (int r : touched) {
            const auto& row=m[r];
            family[0]+=row[0]*row[1]*row[2]*row[3];
            for (int k=0; k<6; ++k) measure[1+k]+=pair_mass(r,k);
        }
        for (int k=0; k<3; ++k) {
            const auto [a,b]=wick_pairs[k];
            for (int r : touched) family[k+1]+=pair_mass(r,a)*std::max(0.0,measure[1+b]-pair_mass(r,b));
        }
        for (double w : family) measure[0]+=w;
        const double wick=measure[1]*measure[6]+measure[2]*measure[5]+measure[3]*measure[4];
        if (std::abs(measure[0]-(wick-2*family[0]))>2e-13*std::max(1e-20,wick))
            throw std::logic_error("compatible four-source masses do not match the FK identity");
        if (measure[0]==0) return measure;
        const auto which=pick(4,measure[0],[&](int i) { return family[i]; });
        if (which<0) throw std::logic_error("positive four-source mass did not yield a family");
        if (which==0) {
            const int i=pick(touched.size(),family[0],[&](int j) {
                const auto& row=m[touched[j]];
                return row[0]*row[1]*row[2]*row[3];
            });
            const int r=touched.at(i);
            for (int a=0; a<4; ++a) tips[a]=endpoint(a,r);
        } else {
            const auto [a,b]=wick_pairs[which-1];
            const int first=pick(touched.size(),family[which],[&](int i) {
                const int r=touched[i];
                return pair_mass(r,a)*std::max(0.0,measure[1+b]-pair_mass(r,b));
            });
            const int r=touched.at(first);
            const int second=pick(touched.size(),measure[1+b]-pair_mass(r,b),[&](int i) {
                return i==first ? 0 : pair_mass(touched[i],b);
            });
            const int s=touched.at(second);
            for (int w : pairs[a]) tips[w]=endpoint(w,r);
            for (int w : pairs[b]) tips[w]=endpoint(w,s);
        }
        return measure;
    }

private:
    const Graph& g;
    Components parts;
    std::vector<std::array<double,4>> m;
    std::vector<int> touched;
    Rng rng;

    double pair_mass(int r,int i) const { return m[r][pairs[i][0]]*m[r][pairs[i][1]]; }

    template<class Weight> int pick(int n,double total,Weight&& value) {
        double u=uniform(rng)*total;
        int last=-1;
        for (int i=0; i<n; ++i) {
            const auto w=value(i);
            if (w<=0) continue;
            last=i;
            if (u<w) return i;
            u-=w;
        }
        return last;
    }

    int endpoint(int which,int r) {
        const auto& window=g.windows[which];
        const int i=pick(window.size(),m[r][which],[&](int j) {
            const auto& [v,w]=window[j];
            return parts.root(v)==r ? w : 0;
        });
        return window.at(i).first;
    }
};

// Free non-tree bits give the full affine four-source parity law, including unmarked odd loops.
class FourParity {
public:
    FourParity(const Graph& graph,Word seed)
        : g(graph),rng(seed),incident(g.n),count(g.n),degree(g.n),need(g.n) {}

    void sample(const FKChain& fk,const Tips& sources) {
        odd.clear();
        std::fill(count.begin(),count.end(),0);
        std::fill(need.begin(),need.end(),0);
        for (int v : sources) need[v]^=1;
        for (int e : fk.non_tree) if (rng()>>63) append(e);
        for (int e : fk.tree) {
            const auto [a,b]=g.edges[e];
            incident[a][count[a]++]=e;
            incident[b][count[b]++]=e;
        }
        degree=count;
        queue.clear();
        for (int v=0; v<g.n; ++v) if (degree[v]==1) queue.push_back(v);
        for (std::size_t j=0; j<queue.size(); ++j) {
            const int v=queue[j];
            if (degree[v]!=1) continue;
            degree[v]=0;
            for (int i=0; i<count[v]; ++i) {
                const int e=incident[v][i];
                const auto [a,b]=g.edges[e];
                const int u=a^b^v;
                if (degree[u]==0) continue;
                if (need[v]) append(e);
                if (--degree[u]==1) queue.push_back(u);
                break;
            }
        }
        if (std::any_of(need.begin(),need.end(),[](int x) { return x!=0; }))
            throw std::logic_error("four-source parity has an unpaired odd FK cluster");
    }

    std::vector<int> odd;

private:
    const Graph& g;
    Rng rng;
    std::vector<std::array<int,6>> incident;
    std::vector<std::uint8_t> count,degree,need;
    std::vector<int> queue;

    void append(int e) {
        odd.push_back(e);
        const auto [a,b]=g.edges[e];
        need[a]^=1;
        need[b]^=1;
    }
};

using Approach=std::array<double,5>;
using PolicyHead=std::array<double,7>;
struct Policy {
    PolicyHead end{};
    std::array<Approach,3> first{};
};
struct Reached {
    Tips tips{};
    std::vector<int> removed;
};

class Route {
public:
    Route(const Graph& graph,const Bonds& bonds,int side,int width,Word sprinkle_seed)
        : g(graph),bonds(bonds),side(side),radii{width/2,width/4,1},coins(sprinkle_seed),cc(g.n),
          coordinate(g.n),incident(g.n),odd(g.edges.size()),retired(g.edges.size()) {
        for (int v=0; v<g.n; ++v) coordinate[v]={v/(side*side),(v/side)%side,v%side};
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            incident[a][2*(e%3)]=e;
            incident[b][2*(e%3)+1]=e;
        }
    }

    std::array<double,3> initial(const Tips& tips,const std::vector<int>& bits) {
        std::fill(odd.begin(),odd.end(),0);
        std::fill(retired.begin(),retired.end(),0);
        keys=&bits;
        for (int e : bits) odd[e]=1;
        sprinkle.clear();
        for (int k=0; k<2; ++k) {
            const auto& physical=bonds.physical[k];
            const auto gap=[&] {
                const double q=std::log1p(-uniform(coins))/bonds.log_even_closed[k];
                return static_cast<std::size_t>(std::min(q,double(physical.size())));
            };
            for (std::size_t j=gap(); j<physical.size(); j+=gap()+1) sprinkle.push_back(physical[j]);
        }
        rebuild();
        const bool supplied=all_join(tips);
        const auto first_cluster=cc.root(tips[0]);
        int same=0;
        for (int t : tips) same+=cc.root(t)==first_cluster;
        if (same!=2 && same!=4) throw std::logic_error("a true four-source odd component has invalid source count");
        if (!supplied) add_sprinkle();
        return {double(supplied),double(all_join(tips)),double(bits.size())};
    }

    Policy run(Tips tips,bool adaptive,std::array<Reached,2>* observed=nullptr) {
        std::fill(retired.begin(),retired.end(),0);
        Tips moves{};
        int checked=0,progress=0;
        Policy result;
        for (;;) {
            const auto [distance,a,b]=closest(tips);
            if (distance==0) {
                if (observed) snapshot(tips,(*observed)[1]);
                std::array<int,2> survivors{};
                int one=0;
                for (int i=0; i<4; ++i) if (i!=a && i!=b) survivors[one++]=tips[i];
                rebuild();
                if (cc.root(survivors[0])!=cc.root(survivors[1]))
                    throw std::logic_error("the shared residual odd graph does not join its two surviving sources");
                const bool hit=cc.root(tips[a])==cc.root(survivors[0]);
                if (!hit) add_sprinkle();
                const bool plus=cc.root(tips[a])==cc.root(survivors[0]);
                int walked=0;
                for (int m : moves) walked+=m;
                result.end={double(checked),double(walked),double(tips[a]),double(a),double(b),double(hit),double(plus)};
                if (progress!=int(radii.size())) throw std::logic_error("physical trail skipped a positive approach radius");
                return result;
            }
            while (progress<int(radii.size()) && distance<=radii[progress]) {
                if (observed && progress==1) snapshot(tips,(*observed)[0]);
                rebuild();
                const bool close=cc.root(tips[a])==cc.root(tips[b]);
                const bool all=all_join(tips);
                if (!all) add_sprinkle();
                const bool plus=all_join(tips);
                const int width=2*radii[progress];
                bool shared_block=true;
                for (int d=0; d<3; ++d) shared_block&=coordinate[tips[a]][d]/width==coordinate[tips[b]][d]/width;
                result.first[progress++]={double(checked),double(close),double(all),double(plus),double(shared_block)};
            }
            const int label=adaptive ? (moves[a]<=moves[b] ? a : b) : 0;
            const int partner=label==a ? b : a;
            const int x=tips[label];
            int best=-1,best_dist=side;
            for (int e : incident[x]) {
                if (retired[e]) continue;
                const auto [u,v]=g.edges[e];
                const int toward=adaptive ? separation(u^v^x,tips[partner]) : 0;
                if (toward>=best_dist) continue;
                best=e;
                best_dist=toward;
            }
            if (best<0) throw std::logic_error("distinct residual odd tip ran out of unqueried incident edges");
            retired[best]=1;
            ++checked;
            if (odd[best]) {
                const auto [u,v]=g.edges[best];
                tips[label]=u^v^x;
                ++moves[label];
            }
        }
    }

private:
    const Graph& g;
    const Bonds& bonds;
    int side;
    std::array<int,3> radii;
    Rng coins;
    Components cc;
    std::vector<std::array<int,3>> coordinate;
    std::vector<std::array<int,6>> incident;
    std::vector<std::uint8_t> odd,retired;
    std::vector<int> sprinkle;
    const std::vector<int>* keys=nullptr;

    int separation(int a,int b) const {
        int dist=0;
        for (int d=0; d<3; ++d) {
            const int raw=std::abs(coordinate[a][d]-coordinate[b][d]);
            dist=std::max(dist,std::min(raw,side-raw));
        }
        return dist;
    }

    std::array<int,3> closest(const Tips& tips) const {
        std::array<int,3> best{side,-1,-1};
        for (const auto& [a,b] : pairs) {
            const int d=separation(tips[a],tips[b]);
            if (d<best[0]) best={d,a,b};
        }
        return best;
    }

    bool all_join(const Tips& tips) {
        const int root=cc.root(tips[0]);
        return cc.root(tips[1])==root && cc.root(tips[2])==root && cc.root(tips[3])==root;
    }

    void join_remaining(int e) {
        if (!retired[e]) cc.join(g.edges[e].first,g.edges[e].second);
    }

    void rebuild() {
        cc.reset();
        for (int e : *keys) join_remaining(e);
    }

    void add_sprinkle() {
        for (int e : sprinkle) join_remaining(e);
    }

    void snapshot(const Tips& tips,Reached& out) const {
        out.tips=tips;
        out.removed.clear();
        for (int e=0; e<int(retired.size()); ++e) if (retired[e]) out.removed.push_back(e);
    }
};

template<std::size_t N> void write(std::ostream& out,const std::array<double,N>& row) {
    out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
}

void chain(const Graph& g,const Bonds& bonds,int side,int width,int warm,int kept,
           Word sw_seed,Word endpoint_seed,Word parity_seed,Word sprinkle_seed,std::ostream& out) {
    SoftFK sw(g,bonds,sw_seed);
    FKChain fk(g,beta,0);
    FourSources source(g,endpoint_seed);
    FourParity parity(g,parity_seed);
    Route paths(g,bonds,side,width,sprinkle_seed);
    for (int i=0; i<warm; ++i) sw.sweep(fk);
    for (int i=0; i<kept; ++i) {
        sw.sweep(fk);
        Tips tips;
        const auto mass=source.draw(fk,tips);
        write(out,mass);
        if (mass[0]<=0) {
            write(out,std::array<double,51>{});
            continue;
        }
        parity.sample(fk,tips);
        const std::array<double,4> endpoints{double(tips[0]),double(tips[1]),double(tips[2]),double(tips[3])};
        write(out,endpoints);
        write(out,paths.initial(tips,parity.odd));
        for (bool adaptive : {false,true}) {
            const auto policy=paths.run(tips,adaptive);
            write(out,policy.end);
            for (const auto& step : policy.first) write(out,step);
        }
    }
}

} // namespace native_bypass_four_tip

#ifndef NATIVE_BYPASS_FOUR_TIP_LIBRARY
int main(int argc,char** argv) {
    using namespace native_bypass_four_tip;
    try {
        if (argc!=10) throw std::invalid_argument("expected L, R, burn, kept, four seeds and an output");
        const int side=std::stoi(argv[1]),width=std::stoi(argv[2]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (side!=2*width || (side!=16 && side!=32 && side!=64) || burn<0 || kept<1)
            throw std::invalid_argument("invalid four-tip replay geometry");
        const Graph g=window_host(side,width);
        const Bonds bonds(g,side,std::pow(double(side),-.75));
        std::ofstream out(argv[9],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        chain(g,bonds,side,width,burn,kept,std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7]),std::stoull(argv[8]),out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
#endif

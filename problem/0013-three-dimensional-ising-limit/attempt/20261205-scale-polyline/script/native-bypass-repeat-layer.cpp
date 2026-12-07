// First red-prefix cuts of the unchanged wide-window blue parity trials.
#include "native-bypass-repeat-wide-lib.inc"
#include <bit>

namespace native_bypass_repeat_layer {

using native_bypass_repeat_wide::Record;
using native_bypass_repeat::Odd;
using native_bypass_repeat::Word;
using native_bypass_repeat::PairTest;
using native_bypass_repeat::kept_draws;
using native_bypass_repeat::shifts;

class Bottleneck {
public:
    Bottleneck(const Graph& graph,int side)
        : g(graph),side(side),area(side*side),infinity((side/2+1)*g.n),components(g.n),excluded(g.n) {}

    std::vector<int> order(const Odd& red) const {
        std::vector<int> result;
        for (std::size_t i=0; i<red.vertices.size(); ++i) {
            Word occupied = red.vertices[i];
            while (occupied) {
                const int v = 64*i+std::countr_zero(occupied);
                result.push_back(vertex_key(red.first,v));
                occupied &= occupied-1;
            }
        }
        if (result.empty()) throw std::logic_error("red root lost its marked endpoint");
        std::sort(result.begin(),result.end());
        return result;
    }

    std::array<double,3> read(const Odd& red,const std::vector<int>& prefix,const Odd& blue,bool audit) {
        const int hit = cut_key(red,blue);
        if (audit && hit<infinity && (connected_after(red,blue,hit) || !connected_after(red,blue,hit-1)))
            throw std::logic_error("direct prefix deletion failed to reproduce the first-cut site");
        if (audit && hit==infinity && !connected_after(red,blue,infinity-1))
            throw std::logic_error("direct full red deletion disagrees with a permanent bypass");
        if (hit==infinity) return {double(hit),0,0};
        const auto stopping = std::lower_bound(prefix.begin(),prefix.end(),hit);
        if (stopping==prefix.end() || *stopping!=hit) throw std::logic_error("cut key is not in the red root");
        const auto layer_end = std::lower_bound(prefix.begin(),prefix.end(),(hit/g.n+1)*g.n);
        return {double(hit),double(layer_end-prefix.begin())/prefix.size(),double(stopping-prefix.begin()+1)/prefix.size()};
    }

    std::array<double,2> separated(const Odd& red,const std::vector<int>& prefix,
                                   const Odd& first,const Odd& second,int hit) {
        if (hit==infinity) return {};
        const int cutoff = (hit/g.n+1)*g.n;
        ++stamp;
        for (int key : prefix) {
            if (key>=cutoff) break;
            const int v = key%g.n;
            if (first.contains(v)) exclude_neighborhood(v);
        }
        const auto eligible = [&](int v) { return lifetime(red,v)<cutoff; };
        const bool point = cut_by(second,[&](int v) { return eligible(v) && !first.contains(v); });
        const bool spaced = cut_by(second,[&](int v) { return eligible(v) && excluded[v]!=stamp; });
        if (spaced && !point) throw std::logic_error("a larger excluded neighborhood increased a blue cut");
        return {double(point),double(spaced)};
    }

private:
    const Graph& g;
    int side,area,infinity;
    Components components;
    std::vector<int> excluded;
    int stamp = 0;
    std::vector<std::pair<int,int>> finite_edges;

    int vertex_key(int center,int v) const {
        const int x = std::abs(v/area-center/area);
        const int y = std::abs((v/side)%side-(center/side)%side);
        const int z = std::abs(v%side-center%side);
        const int radius = std::max({std::min(x,side-x),std::min(y,side-y),std::min(z,side-z)});
        return radius*g.n+v;
    }

    int lifetime(const Odd& red,int v) const { return red.contains(v) ? vertex_key(red.first,v) : infinity; }

    void exclude_neighborhood(int v) {
        const int m = side/16, x = v/area, y = (v/side)%side, z = v%side;
        for (int i=-m; i<=m; ++i) for (int j=-m; j<=m; ++j) for (int k=-m; k<=m; ++k) {
            const int key = (x+i+side)%side*area+(y+j+side)%side*side+(z+k+side)%side;
            excluded[key] = stamp;
        }
    }

    template<class Deleted>
    bool cut_by(const Odd& blue,Deleted deleted) {
        if (deleted(blue.first) || deleted(blue.second)) return true;
        if (blue.first==blue.second) return false;
        components.reset();
        for (int e : blue.source_edges) {
            const auto [a,b] = g.edges[e];
            if (!deleted(a) && !deleted(b)) components.join(a,b);
        }
        return components.root(blue.first)!=components.root(blue.second);
    }

    int cut_key(const Odd& red,const Odd& blue) {
        if (blue.first==blue.second) return lifetime(red,blue.first);
        components.reset();
        finite_edges.clear();
        for (int e : blue.source_edges) {
            const auto [a,b] = g.edges[e];
            const int last = std::min(lifetime(red,a),lifetime(red,b));
            if (last==infinity) components.join(a,b);
            else finite_edges.emplace_back(last,e);
        }
        if (components.root(blue.first)==components.root(blue.second)) return infinity;
        std::sort(finite_edges.begin(),finite_edges.end(),[](const auto& a,const auto& b) { return a.first>b.first; });
        // Restore the potentially deleted path in reverse order. The earliest
        // successful restoration gives the path's largest possible bottleneck.
        for (auto [last,e] : finite_edges) {
            const auto [a,b] = g.edges[e];
            components.join(a,b);
            if (components.root(blue.first)==components.root(blue.second)) return last;
        }
        throw std::logic_error("wide-window blue endpoints did not connect at the native starting graph");
    }

    bool connected_after(const Odd& red,const Odd& blue,int key) {
        if (lifetime(red,blue.first)<=key || lifetime(red,blue.second)<=key) return false;
        if (blue.first==blue.second) return true;
        components.reset();
        for (int e : blue.source_edges) {
            const auto [a,b] = g.edges[e];
            if (lifetime(red,a)>key && lifetime(red,b)>key) components.join(a,b);
        }
        return components.root(blue.first)==components.root(blue.second);
    }
};

void compare(Bottleneck& paths,const std::vector<Record>& first,const std::vector<Record>& second,std::ostream& out) {
    using Orders = std::array<std::vector<int>,2>;
    std::array<std::vector<Orders>,2> profiles;
    for (int owner=0; owner<2; ++owner) {
        const auto& draws = owner==0 ? first : second;
        for (const auto& x : draws) profiles[owner].push_back({paths.order(x.colors[0]),paths.order(x.colors[1])});
    }
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        const std::array<int,2> index{i,(i+shift)%kept_draws};
        const std::array<const Record*,2> owners{&first[index[0]],&second[index[1]]};
        const std::array<double,2> weights{owners[0]->weight(),owners[1]->weight()};
        out.write(reinterpret_cast<const char*>(weights.data()),weights.size()*sizeof(double));
        for (int red=0; red<2; ++red) for (int owner=0; owner<2; ++owner) for (int blue=0; blue<2; ++blue) {
            const auto& order = profiles[owner][index[owner]][red];
            const auto& root = owners[owner]->colors[red];
            const auto& first_blue = owners[blue]->colors[1-red];
            const auto& second_blue = owners[1-blue]->colors[1-red];
            const auto hit = paths.read(root,order,first_blue,shift==0 && i%61==0);
            const auto separated = paths.separated(root,order,first_blue,second_blue,static_cast<int>(hit[0]));
            out.write(reinterpret_cast<const char*>(hit.data()),hit.size()*sizeof(double));
            out.write(reinterpret_cast<const char*>(separated.data()),separated.size()*sizeof(double));
        }
    }
}

} // namespace native_bypass_repeat_layer

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_layer;
    using native_bypass_repeat_wide::replay;
    try {
        if (argc!=18) throw std::invalid_argument("expected the wide-window seeds, side, burn, kept, bin, data and audit prefix");
        const int side=std::stoi(argv[1]),burn_a=std::stoi(argv[12]),burn_b=std::stoi(argv[13]),
                  kept=std::stoi(argv[14]),bin=std::stoi(argv[15]);
        if ((side!=16 && side!=32) || burn_a<0 || burn_b<0 || kept!=kept_draws || bin<1 || kept%bin)
            throw std::invalid_argument("invalid fixed first-hit replay plan");
        const Graph graph(side,true);
        PairTest own(graph);
        const std::string prefix(argv[17]);
        const auto a = replay(graph,own,{std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4])},
                              std::stoull(argv[8]),std::stoull(argv[9]),burn_a,bin,prefix+"-a");
        const auto b = replay(graph,own,{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])},
                              std::stoull(argv[10]),std::stoull(argv[11]),burn_b,bin,prefix+"-b");
        Bottleneck paths(graph,side);
        std::ofstream out(argv[16],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        compare(paths,a,b,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

#pragma once

#include "native-bypass-repeat-calibration.hpp"

namespace native_bypass_repeat_clean {

using native_bypass_repeat::Odd;
using native_bypass_repeat::Word;
using native_bypass_repeat_layer::Bottleneck;
using SeamMask = std::array<Word,3>;
using Score = std::array<double,18>;

struct Trail {
    SeamMask seams{};
    std::vector<Word> sites;
};

struct Evidence {
    SeamMask root{};
    Trail ordinary,late_seams;
};

class Certificates {
public:
    Certificates(const Graph& graph,int side,int margin)
        : g(graph),side(side),area(side*side),margin(margin),infinity((side/2+1)*g.n),paths(g,side),
          marked(g.n),excluded(g.n),components(g.n),adj(std::size_t(g.n)*6,-1),used(g.edges.size()) {
        std::array<int,3> lo{side,side,side},hi{-1,-1,-1};
        for (const auto& window : g.windows) for (const auto& [v,w] : window) {
            const auto x = coordinates(v);
            for (int d=0; d<3; ++d) { lo[d]=std::min(lo[d],x[d]); hi[d]=std::max(hi[d],x[d]); }
        }
        for (int d=0; d<3; ++d) {
            for (int face=0; face<side; ++face)
                if (face<lo[d] || face>=hi[d]) legal[d] |= Word{1}<<face;
            if (!(legal[d]&(Word{1}<<(side-1)))) throw std::logic_error("the fixed seam splits the original windows");
        }
    }

    SeamMask seams(const Odd& root) const {
        SeamMask mask{};
        for (int e : root.source_edges) {
            const int axis = e%3;
            mask[axis] |= Word{1}<<coordinates(g.edges[e].first)[axis];
        }
        return mask;
    }

    Evidence evidence(const Odd& root) {
        Evidence result;
        if (root.first==root.second) return result;
        result.root = seams(root);
        for (int v : active_adj) std::fill_n(adj.begin()+6*v,6,-1);
        active_adj.clear();
        for (int e : root.source_edges) {
            const int axis = e%3;
            const auto [a,b] = g.edges[e];
            adj[6*a+2*axis] = e;
            adj[6*b+2*axis+1] = e;
            active_adj.push_back(a);
            active_adj.push_back(b);
        }
        result.ordinary = trail(root,false);
        result.late_seams = trail(root,true);
        return result;
    }

    Score read(const Odd& red,const Evidence& r,const Odd& first,const Evidence& a,const Odd& second,const Evidence& b,
               bool first_hit,bool second_hit,int known_key=-1) {
        Score score{};
        const bool eligible = red.first!=red.second && first.first!=first.second;
        if (eligible) {
            const bool three = second.first!=second.second;
            if (intersects(r.ordinary,a.ordinary)) {
                score[8] = 1;
                const auto p = clean(r.ordinary.seams,a.ordinary.seams,SeamMask{});
                score[9] = p[0]; score[10] = p[1];
                if (three && intersects(r.ordinary,b.ordinary)) {
                    score[11] = 1;
                    const auto q = clean(r.ordinary.seams,a.ordinary.seams,b.ordinary.seams);
                    score[12] = q[0]; score[13] = q[1];
                }
            }
            if (intersects(r.late_seams,a.late_seams)) {
                score[14] = 1;
                score[15] = clean(r.late_seams.seams,a.late_seams.seams,SeamMask{})[0];
                if (three && intersects(r.late_seams,b.late_seams)) {
                    score[16] = 1;
                    score[17] = clean(r.late_seams.seams,a.late_seams.seams,b.late_seams.seams)[0];
                }
            }
        }
        score[0] = first_hit;
        if (!first_hit) return score;
        score[1] = eligible;
        if (eligible) {
            const auto p = clean(r.root,a.root,SeamMask{});
            score[2] = p[0];
            score[3] = p[1];
        }
        if (!second_hit) return score;
        const auto profile = paths.order(red);
        const int key = known_key>=0 ? known_key : static_cast<int>(paths.read(red,profile,first,false)[0]);
        if (key>=infinity) throw std::logic_error("certified first reaches no red radius");
        if (!spaced_cut(profile,first,second,key/g.n)) return score;
        score[4] = 1;
        score[5] = eligible && second.first!=second.second;
        if (score[5]) {
            const auto p = clean(r.root,a.root,b.root);
            score[6] = p[0];
            score[7] = p[1];
        }
        return score;
    }

private:
    const Graph& g;
    int side,area,margin,infinity;
    Bottleneck paths;
    std::vector<std::uint8_t> marked;
    std::vector<int> excluded,old_red;
    Components components;
    std::vector<int> adj,used,active_adj;
    SeamMask legal{};
    int serial=0,trail_serial=0;

    std::array<int,3> coordinates(int v) const { return {v/area,(v/side)%side,v%side}; }

    static bool intersects(const Trail& a,const Trail& b) {
        for (std::size_t i=0; i<a.sites.size(); ++i) if (a.sites[i]&b.sites[i]) return true;
        return false;
    }

    Trail trail(const Odd& source,bool delay) {
        Trail result;
        result.sites.resize((g.n+63)/64);
        ++trail_serial;
        int v = source.first;
        result.sites[v/64] |= Word{1}<<(v%64);
        while (v!=source.second) {
            int best = -1,late = -1;
            for (int d=0; d<6; ++d) {
                const int e = adj[6*v+d];
                if (e<0 || used[e]==trail_serial) continue;
                const bool seam = coordinates(g.edges[e].first)[e%3]==side-1;
                if (!delay || !seam) { best = e; break; }
                if (late<0) late = e;
            }
            if (best<0) best = late;
            if (best<0) throw std::logic_error("fixed neighbor-order odd trail terminated before the second source");
            used[best] = trail_serial;
            const auto [a,b] = g.edges[best];
            const int axis = best%3;
            result.seams[axis] |= Word{1}<<coordinates(a)[axis];
            v = a^b^v;
            result.sites[v/64] |= Word{1}<<(v%64);
        }
        return result;
    }

    std::array<double,2> clean(const SeamMask& a,const SeamMask& b,const SeamMask& c) const {
        bool fixed = true;
        double averaged = 1;
        for (int d=0; d<3; ++d) {
            const Word used = a[d]|b[d]|c[d];
            fixed &= !(used&(Word{1}<<(side-1)));
            averaged *= double(std::popcount(legal[d]&~used))/std::popcount(legal[d]);
        }
        return {double(fixed),averaged};
    }

    void block_neighborhood(int v) {
        const auto [x,y,z] = coordinates(v);
        for (int a=-margin; a<=margin; ++a) for (int b=-margin; b<=margin; ++b) for (int c=-margin; c<=margin; ++c) {
            const int n = ((x+a+side)%side*side+(y+b+side)%side)*side+(z+c+side)%side;
            excluded[n] = serial;
        }
    }

    bool spaced_cut(const std::vector<int>& red,const Odd& first,const Odd& second,int radius) {
        ++serial;
        for (int key : red) {
            if (key/g.n>radius) break;
            const int v = key%g.n;
            if (first.contains(v)) block_neighborhood(v);
        }
        for (int v : old_red) marked[v] = 0;
        old_red.clear();
        for (int key : red) {
            const int v = key%g.n;
            if (excluded[v]==serial) continue;
            old_red.push_back(v);
            marked[v] = 1;
        }
        if (marked[second.first] || marked[second.second]) return true;
        if (second.first==second.second) return false;
        components.reset();
        for (int e : second.source_edges) {
            const auto [a,b] = g.edges[e];
            if (!marked[a] && !marked[b]) components.join(a,b);
        }
        return components.root(second.first)!=components.root(second.second);
    }
};

} // namespace native_bypass_repeat_clean

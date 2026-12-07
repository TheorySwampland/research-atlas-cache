#pragma once

#include "native-bypass-repeat-host-lib.inc"

namespace native_bypass_repeat_calibration {

using native_bypass_repeat::Word;
using native_bypass_repeat::beta;
using native_bypass_repeat_host::fixed_window_host;

class Reflection {
public:
    Reflection(const Graph& graph,int side) : g(graph),fk(g.n) {
        for (auto& mass : masses) mass.resize(g.n);
        for (const auto& window : g.windows) for (auto [v,w] : window) {
            const std::array<int,3> x{v/(side*side),(v/side)%side,v%side};
            Mark row{{v,0,0,0},w};
            for (int axis=0; axis<3; ++axis) {
                auto reflected = x;
                reflected[axis] = (side+side/2-x[axis])%side;
                row.site[axis+1] = ((reflected[0]*side+reflected[1])*side+reflected[2]);
            }
            mark.push_back(row);
        }
    }

    std::array<double,4> read(const FKChain& chain) {
        fk.reset();
        for (int e : chain.tree) fk.join(g.edges[e].first,g.edges[e].second);
        for (const auto& site : mark) for (int j=0; j<4; ++j) {
            const int r = fk.root(site.site[j]);
            if (masses[j][r]==0) touched[j].push_back(r);
            masses[j][r] += site.weight;
        }
        std::array<double,4> result{};
        for (int r : touched[0]) for (int j=0; j<4; ++j) result[j] += masses[0][r]*masses[j][r];
        for (int j=0; j<4; ++j) {
            for (int r : touched[j]) masses[j][r] = 0;
            touched[j].clear();
        }
        return result;
    }

private:
    struct Mark { std::array<int,4> site; double weight; };
    const Graph& g;
    Components fk;
    std::vector<Mark> mark;
    std::array<std::vector<int>,4> touched;
    std::array<std::vector<double>,4> masses;
};

} // namespace native_bypass_repeat_calibration

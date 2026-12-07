#pragma once

#include <bit>

namespace native_root_overlap_four {

using namespace native_root_overlap_gate;

class OrdinaryDecomposition {
public:
    explicit OrdinaryDecomposition(const Graph& graph)
        : g(graph), blue_components(g.n), red_exterior(g.n), near(g.n), mass(g.n) {}

    std::array<double,7> read(const Snapshot& red,const Snapshot& blue,int partner) {
        mark_boundary(red.root);
        blue_components.reset();
        incident.clear();
        for (int e : blue.open) {
            const auto [a,b]=g.edges[e];
            if (red.root.contains(a) || red.root.contains(b)) incident.emplace_back(a,b);
            else blue_components.join(a,b);
        }
        const auto exterior=score(blue_components,red.root,partner);
        for (const auto& [a,b] : incident) blue_components.join(a,b);
        const auto full=score(blue_components,red.root,partner);

        red_exterior.reset();
        for (int e : red.open) {
            const auto [a,b]=g.edges[e];
            if (!red.root.contains(a) && !red.root.contains(b)) red_exterior.join(a,b);
        }
        const auto hard=score(red_exterior,red.root,partner);
        return {exterior[0],exterior[1],full[0],full[1],hard[0],hard[1],full[2]};
    }

private:
    using Mass=std::array<double,6>; // g, h, g far, h far, g unrestricted, h unrestricted
    const Graph& g;
    Components blue_components,red_exterior;
    std::vector<bool> near;
    std::vector<Mass> mass;
    std::vector<Edge> incident;
    std::vector<int> boundary,touched;

    void mark_boundary(const Odd& root) {
        for (int v : boundary) near[v]=false;
        boundary.clear();
        for (int j=0; j<int(root.vertices.size()); ++j) {
            Word sites=root.vertices[j];
            while (sites) {
                const int v=64*j+std::countr_zero(sites);
                sites&=sites-1;
                for (int d=0; d<g.degree[v]; ++d) {
                    const int u=g.neighbor[v][d];
                    if (!root.contains(u) && !near[u]) {
                        near[u]=true;
                        boundary.push_back(u);
                    }
                }
            }
        }
    }

    std::array<double,3> score(Components& components,const Odd& root,int partner) {
        touched.clear();
        int q=0;
        for (int k=1; k<4; ++k) if (k!=partner) {
            for (const auto& [v,w] : g.windows[k]) {
                const int r=components.root(v);
                auto& m=mass[r];
                if (!(m[4] || m[5])) touched.push_back(r);
                m[q+4]+=w;
                if (!root.contains(v)) {
                    m[q]+=w;
                    if (!near[v]) m[q+2]+=w;
                }
            }
            ++q;
        }
        std::array<double,3> result{};
        for (int r : touched) {
            auto& m=mass[r];
            for (int k=0; k<3; ++k) result[k]+=m[2*k]*m[2*k+1];
            m={};
        }
        return result;
    }
};

} // namespace native_root_overlap_four

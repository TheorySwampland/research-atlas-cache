#include <memory>
#include <numeric>
#include "rank-magnetic-probe-orbit.inc"
#include "rank-magnetic-probe-core.inc"
#include "rank-magnetic-extension-source.inc"

namespace magnetic_extension {

struct Snapshot {
    std::vector<int> open;
    std::array<int, 4> report{};
    double source = -1, identity = -1;
};
using Handle = std::shared_ptr<Snapshot>;

struct Node {
    std::vector<LocalEdge<4>> core;
    std::vector<int> crossing, corners;
    std::vector<Component> seam;
    std::array<int,8> children{};
};

class Product {
public:
    Product(const Geometry& g, const std::vector<Spin>& r, const std::vector<ColoredEdge>& edges)
        : g(g), r(r), edges(edges), depth(std::countr_zero(unsigned(g.side))), core(edges),
          seam(edges), contracted(g.volume), place(g.volume), face(g.volume) {
        for (int level = 2; level <= depth; ++level) {
            offset[level] = static_cast<int>(nodes.size());
            const int side = g.side >> level;
            nodes.resize(nodes.size()+side*side*side);
            if (level == 2) continue;
            for (int box = 0; box < side*side*side; ++box) {
                const int x = box/(side*side), y = (box/side)%side, z = box%side;
                auto& children = nodes[offset[level]+box].children;
                for (int j = 0; j < 8; ++j) {
                    const int a = 2*x+(j>>2), b = 2*y+((j>>1)&1), c = 2*z+(j&1);
                    children[j] = offset[level-1] + (a*2*side+b)*2*side+c;
                }
            }
        }
        std::vector<int> local(g.volume);
        for (int v = 0; v < g.volume; ++v) {
            const auto p = g.coordinate(v);
            local[v] = 16*(p[0]%4)+4*(p[1]%4)+p[2]%4;
            place[v] = tile(g, v, 4);
            for (int k = 0; k < 3; ++k) {
                if (p[k]%4 == 0) face[v] |= 1u << (2*k);
                if (p[k]%4 == 3) face[v] |= 2u << (2*k);
            }
            if (r[v][0] == 1) {
                for (int level = 3; level <= depth; ++level) {
                    nodes[offset[level]+tile(g,v,1<<level)].corners.push_back(v);
                }
            }
        }
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            const auto& e = edges[i];
            for (int level = 2; level <= depth; ++level) {
                const int a = tile(g,e.a,1<<level);
                if (a != tile(g,e.b,1<<level)) continue;
                auto& node = nodes[offset[level]+a];
                if (level == 2) {
                    Row<4> form{};
                    add_endpoint<4>(form,local[e.a],e.color,r[e.a][0]==1);
                    add_endpoint<4>(form,local[e.b],e.color,r[e.b][0]==1);
                    node.core.push_back({i,form});
                } else {
                    node.crossing.push_back(i);
                }
                break;
            }
        }
        std::fill(local.begin(),local.end(),-1);
        std::size_t accounted = 0;
        for (auto& node : nodes) {
            build_seam(node,local);
            accounted += node.core.size()+node.crossing.size();
        }
        if (accounted != edges.size()) throw std::logic_error("edge partition did not cover the original torus");
    }

    Handle draw(std::mt19937_64& rng) {
        auto graph = std::make_shared<Snapshot>();
        graph->open.reserve(edges.size()/3);
        sample(static_cast<int>(nodes.size()-1),depth,rng,*graph);
        graph->report[0] = cross(graph->open);
        return graph;
    }

    int horizon() const { return std::max(core.max_past,seam.max_past); }

private:
    const Geometry& g;
    const std::vector<Spin>& r;
    const std::vector<ColoredEdge>& edges;
    int depth;
    core_experiment::FullHeatBath<4> core;
    core_experiment::FullHeatBath<1> seam;
    ContractedRank contracted;
    std::vector<int> place;
    std::vector<unsigned> face;
    std::array<int,6> offset{};
    std::vector<Node> nodes;

    void build_seam(Node& node, std::vector<int>& local) {
        if (node.crossing.empty()) return;
        std::vector<int> vertices;
        for (const int i : node.crossing) {
            for (const int v : {edges[i].a,edges[i].b}) {
                if (local[v] >= 0) continue;
                local[v] = static_cast<int>(vertices.size());
                vertices.push_back(v);
            }
        }
        Dsu connected(static_cast<int>(vertices.size()));
        for (const int i : node.crossing) connected.join(local[edges[i].a],local[edges[i].b]);
        std::vector<int> group(vertices.size(),-1), position(vertices.size(),-1), size(vertices.size());
        for (const int i : node.crossing) {
            const auto& e = edges[i];
            const int root = connected.root(local[e.a]);
            if (group[root] < 0) {
                group[root] = static_cast<int>(node.seam.size());
                node.seam.emplace_back();
            }
            for (const int v : {e.a,e.b}) if (position[local[v]] < 0) position[local[v]] = size[root]++;
            if (size[root] > 8) throw std::logic_error("seam component has more than eight sites");
            Row<1> form{};
            add_endpoint<1>(form,position[local[e.a]],e.color,r[e.a][0]==1);
            add_endpoint<1>(form,position[local[e.b]],e.color,r[e.b][0]==1);
            node.seam[group[root]].rows.push_back({i,form});
        }
        Rank<1> test;
        for (auto& part : node.seam) {
            test.clear();
            part.independent = true;
            for (const auto& row : part.rows) if (!test.insert(row.relation)) part.independent = false;
        }
        for (const int v : vertices) local[v] = -1;
    }

    int sample(int id, int level, std::mt19937_64& rng, Snapshot& graph) {
        const auto& node = nodes[id];
        if (level == 2) return core.draw(node.core,rng,graph.open);
        int separate = 0;
        const auto start = graph.open.size();
        for (const int c : node.children) separate += sample(c,level-1,rng,graph);
        for (const auto& component : node.seam) {
            if (!component.independent) {
                separate += seam.draw(component.rows,rng,graph.open);
            } else {
                for (const auto& row : component.rows) {
                    if (uniform(rng) >= edges[row.index].lo) continue;
                    graph.open.push_back(row.index);
                    ++separate;
                }
            }
        }
        const std::vector<int> local(graph.open.begin()+start,graph.open.end());
        const int rank = contracted.measure(edges,local,node.corners);
        if (rank > separate) throw std::logic_error("overlap rank is negative");
        graph.report[level-2] += separate-rank;
        return rank;
    }

    int cross(const std::vector<int>& open) const {
        const int n = g.volume;
        Dsu clusters(4*n);
        for (const int i : open) {
            const auto& e = edges[i];
            if (place[e.a] == place[e.b]) clusters.join(e.color*n+e.a,e.color*n+e.b);
        }
        std::vector<unsigned> marking(4*n);
        std::vector<bool> complete(12*offset[3]);
        for (int c = 0; c < 4; ++c) {
            for (int v = 0; v < n; ++v) {
                if (face[v]) marking[clusters.root(c*n+v)] |= face[v];
            }
        }
        for (int c = 0; c < 4; ++c) {
            for (int v = 0; v < n; ++v) {
                const unsigned hit = marking[c*n+v];
                if (!hit) continue;
                for (int axis = 0; axis < 3; ++axis) {
                    if (((hit>>(2*axis)) & 3u) == 3u) complete[12*place[v]+3*c+axis] = true;
                }
            }
        }
        return std::count(complete.begin(),complete.end(),true);
    }
};

constexpr int columns = 17;
using Record = std::array<double,columns>;
using Trajectory = std::array<Handle,4>;

class Trial {
public:
    Trial(const Geometry& g, Word seed, int phase, std::array<int,4> threshold)
        : g(g), source(g), rng(seed), phase(phase), threshold(threshold) {}

    Record run(const std::array<Chain,4>& chains) {
        std::vector<Spin> r(g.volume);
        std::vector<int> corners;
        for (int i = 0; i < g.volume; ++i) {
            const auto q = transform({chains[0].spin[i],chains[1].spin[i],chains[2].spin[i],chains[3].spin[i]});
            for (int c = 0; c < 4; ++c) r[i][c] = std::abs(q[c]);
            if (r[i][0] == 1) corners.push_back(i);
        }
        const auto edges = eligible(g,r);
        Product product(g,r,edges);
        int draws = 0;
        unsigned reads = 0;
        Record out{};
        if (phase == 0) {
            out[12] = product.draw(rng)->report[0];
            ++draws;
        } else if (phase < 4) {
            out[12] = sample(phase,product,draws)[phase]->report[phase];
        } else {
            const auto a = sample(3,product,draws);
            const auto b = sample(3,product,draws);
            for (int j = 0; j < 4; ++j) {
                for (const auto& p : {a[j],b[j]}) {
                    if (p->source >= 0) continue;
                    const auto x = source.sum(r,edges,p->open,corners);
                    p->source = std::accumulate(x.begin(),x.end(),0.0)/members;
                    p->identity = x[0];
                    ++reads;
                }
                out[j] = (a[j]->source+b[j]->source)/2;
                out[13+j] = (int(bit(a[j],j))+int(bit(b[j],j)))/2.0;
            }
            out[4] = out[3]+(a[3]->source-b[3]->source)*(int(bit(a[3],3))-int(bit(b[3],3)))/4;
            for (const auto& p : {a[0],b[0]}) {
                out[5] += p->source*p->source/2;
                out[6] += p->identity/2;
                out[7] += p->identity*p->identity/2;
                out[11] += (p->source>0)/2.0;
            }
            for (const auto& chain : chains) {
                for (const auto& window : g.windows) {
                    double m = 0;
                    for (const auto& e : window) m += e.weight*chain.spin[e.site];
                    out[10] += m*m/16;
                }
            }
            out[12] = reads;
        }
        out[8] = draws;
        out[9] = product.horizon();
        return out;
    }

private:
    const Geometry& g;
    SourceReadout source;
    std::mt19937_64 rng;
    int phase;
    std::array<int,4> threshold;

    bool bit(const Handle& p, int stage) const { return p->report[stage] >= threshold[stage]; }

    Handle baseline(Product& p, int& draws) {
        for (int i = 0; i < 1024; ++i) {
            ++draws;
            auto graph = p.draw(rng);
            if (!bit(graph,0) || !(rng()&1)) return graph;
        }
        throw std::runtime_error("prepaid width-four rejection exceeded bound");
    }

    Trajectory sample(int stage, Product& p, int& draws) {
        if (stage == 0) {
            Trajectory answer{};
            answer[0] = baseline(p,draws);
            return answer;
        }
        auto result = sample(stage-1,p,draws);
        result[stage] = result[stage-1];
        // Half ordinary draw, half maximum of two. Ties retain the first.
        if ((rng()&1) && !bit(result[stage],stage-1)) {
            auto other = sample(stage-1,p,draws)[stage-1];
            if (bit(other,stage-1)) result[stage] = std::move(other);
        }
        return result;
    }
};

void check() {
    sparse_self_test();
    core_experiment::full_core_self_test();
    const Geometry g(16,true);
    std::array<Chain,4> chains{Chain(g,17),Chain(g,19),Chain(g,23),Chain(g,29)};
    for (int i = 0; i < 100; ++i) for (auto& chain : chains) chain.sweep();
    const SourceReadout fast(g);
    const magnetic_probe::WindowOrbit reference(g);
    for (int i = 0; i < 8; ++i) {
        for (auto& chain : chains) chain.sweep();
        std::vector<Spin> r(g.volume);
        std::vector<int> corners;
        for (int j = 0; j < g.volume; ++j) {
            const auto z = transform({chains[0].spin[j],chains[1].spin[j],chains[2].spin[j],chains[3].spin[j]});
            for (int c = 0; c < 4; ++c) r[j][c] = std::abs(z[c]);
            if (r[j][0] == 1) corners.push_back(j);
        }
        const auto edges = eligible(g,r);
        core_experiment::CoreTree old(g,r,edges);
        Product generalized(g,r,edges);
        std::array<int,9> cap{};
        std::mt19937_64 before(i+77), after(i+77);
        const auto a = old.propose(core_experiment::parent_count,cap,before);
        const auto b = generalized.draw(after);
        if (a.edges != b->open || a.duplicates[3] != b->report[1] || a.duplicates[4] != b->report[2]) {
            throw std::logic_error("generalized exact gluing law differs on the L16 replay");
        }
        const auto m = fast.sum(r,edges,a.edges,corners), n = reference.read(r,edges,a.edges,corners);
        for (int mbr = 0; mbr < members; ++mbr) {
            if (std::abs(m[mbr]-n[mbr]) > 1e-12) throw std::logic_error("pruned readout differs from exact source sum");
        }
    }
}

} // namespace magnetic_extension

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            magnetic_extension::check();
            return 0;
        }
        if (argc != 14) throw std::invalid_argument("expected phase, five seeds, four frozen cuts, burn, kept, output");
        const int phase = std::stoi(argv[1]);
        if (phase < 0 || phase > 4) throw std::invalid_argument("invalid run phase");
        const Geometry g(32,true);
        std::array<Word,5> seeds{};
        for (int i = 0; i < 5; ++i) seeds[i] = std::stoull(argv[i+2]);
        const std::array<int,4> threshold{std::stoi(argv[7]),std::stoi(argv[8]),std::stoi(argv[9]),std::stoi(argv[10])};
        const int burn = std::stoi(argv[11]), kept = std::stoi(argv[12]);
        if (burn < 0 || kept <= 0) throw std::invalid_argument("invalid chain length");
        std::array<Chain,4> chains{Chain(g,seeds[0]),Chain(g,seeds[1]),Chain(g,seeds[2]),Chain(g,seeds[3])};
        magnetic_extension::Trial trial(g,seeds[4],phase,threshold);
        std::ofstream out(argv[13],std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        for (int i = 0; i < burn; ++i) for (auto& c : chains) c.sweep();
        for (int i = 0; i < kept; ++i) {
            for (auto& c : chains) c.sweep();
            const auto record = trial.run(chains);
            out.write(reinterpret_cast<const char*>(record.data()),record.size()*sizeof(double));
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Two-source exterior FK stopping reports with parallel native red-port witnesses.
#include "native-four-bridge-replay.inc"
#include <set>
#include <tuple>

namespace native_front_port {

using namespace native_four_bridge_forest;

struct Contact {
    int edge,port,carrier;
};

struct Leg {
    int magnetic_wire,middle_wire,red_component;
};

struct Witness {
    int middle=-1;
    std::array<int,4> wires{-1,-1,-1,-1};
    std::array<int,2> red_components{-1,-1};
};

struct Contacts {
    int first=-1,other_carrier=-1,other_port=-1;
};

struct MiddleContacts {
    std::array<Leg,2> strict{Leg{-1,-1,-1},Leg{-1,-1,-1}};
    Contacts wide;
};

struct Birth {
    int count=0;
    Witness first;
};

struct SourceChoices {
    std::vector<std::pair<double,int>> first;
    std::map<int,std::vector<std::pair<double,int>>> second;
    double joint=0.;
};

struct PairTotals {
    double count=0.,mass=0.,hard_gain=0.,soft_gain=0.;

    void add(double weight,double hard,double soft) {
        ++count;
        mass+=weight;
        hard_gain+=weight*hard;
        soft_gain+=weight*soft;
    }

    void save(std::ostream& out) const { write(out,std::array{count,mass,hard_gain,soft_gain}); }
};

class Probe {
public:
    Probe(const Graph& graph,const Bonds& bonds,int side,double seam)
        : g(graph), bonds(bonds), side(side), levels(std::bit_width(unsigned(side))-2), strength{beta,seam},
          exterior(graph.n), red_ports(graph.n), incident(graph.n), site_side(graph.n), closed(graph.edges.size()),
          root_mask(graph.n), near(graph.n), port_groups(levels), witness_by_level(levels),
          wide_distinct_by_level(levels), wide_all_by_level(levels) {
        std::vector<int> degree(g.n);
        for (int edge=0; edge<int(g.edges.size()); ++edge) {
            const auto [a,b]=g.edges[edge];
            incident[a][degree[a]++]={b,edge};
            incident[b][degree[b]++]={a,edge};
        }
    }

    void read(const Trial& trial,const Bits& red,const Bits& blue,Word seed,int samples,std::ostream& out) {
        const auto [all_mass,choices]=prepare(trial,red,blue);
        write(out,std::array{all_mass,choices.joint});
        Rng coins(seed);
        for (int i=0; i<samples; ++i) {
            if (choices.joint==0.) {
                write(out,std::array{-1.,-1.,0.,0.,0.,0.,0.,0.,0.,0.,0.,-1.});
                for (int layer=0; layer<levels; ++layer) {
                    write(out,std::array{-1.,-1.,-1.,-1.,-1.,0.,-1.,-1.,-1.,-1.,-1.,0.,-1.,-1.,-1.,-1.,-1.});
                }
                continue;
            }
            const int a=pick(choices.first,coins);
            const int b=pick(choices.second.at(exterior.root(a)),coins);
            draw(a,b,red,out);
        }
    }

    void exhaust(const Trial& trial,const Bits& red,const Bits& blue,bool count_only,std::ostream& out) {
        const auto [all_mass,choices]=prepare(trial,red,blue);
        const auto sources=screened_sources(trial.j,choices);
        write(out,std::array{all_mass,choices.joint,double(sources.size())});
        for (const auto& [c,marks] : sources) {
            const auto& [g_marks,h_marks]=marks;
            std::array<double,2> totals{};
            for (int j=0; j<2; ++j) for (const auto& [v,w] : marks[j]) totals[j]+=w;
            int cluster_size=0;
            for (int v=0; v<g.n; ++v) if (!root_mask[v] && exterior.root(v)==c) ++cluster_size;
            write(out,std::array{double(c),double(g_marks.size()),double(h_marks.size()),double(cluster_size),totals[0],totals[1]});
            if (count_only) continue;
            // Per-cluster accumulators avoid writing every endpoint pair to disk.
            std::array<PairTotals,2*8> scores{};
            std::array<double,2> frontier_range{std::numeric_limits<double>::infinity(),0.};
            for (const auto& [a,g_weight] : g_marks) for (const auto& [b,h_weight] : h_marks) {
                const auto pair=analyze_pair(a,b,red);
                const double q=std::exp(-2*pair[6]);
                const double p=(1-q)/(1+q);
                const bool direct=pair[8]>0.;
                const double weight=g_weight*h_weight;
                for (int kind=0; kind<2; ++kind) {
                    const auto& births=kind==0 ? wide_distinct_by_level : wide_all_by_level;
                    int k=0;
                    bool same=false;
                    for (const auto& birth : births) {
                        k+=birth.count>0;
                        same|=birth.count>=2;
                    }
                    const bool multi=k>=2;
                    if (!same && !multi) continue;
                    const double t=std::tanh(k*std::atanh(1./levels));
                    const double soft=(2*q/(1+q))*t/(1+p*t);
                    const std::array<bool,8> criteria{true,same,same&&!multi,multi,multi&&!direct,same&&!direct,
                                                       multi&&p>=.1&&p<=.9,!direct};
                    for (int i=0; i<int(criteria.size()); ++i) if (criteria[i]) scores[kind*criteria.size()+i].add(weight,q,soft);
                    if (kind==1 && multi) {
                        frontier_range[0]=std::min(frontier_range[0],pair[4]);
                        frontier_range[1]=std::max(frontier_range[1],pair[4]);
                    }
                }
            }
            for (const auto& score : scores) score.save(out);
            if (!std::isfinite(frontier_range[0])) frontier_range[0]=0.;
            write(out,frontier_range);
        }
    }

private:
    static constexpr int left=-1,right=-2;
    const Graph& g;
    const Bonds& bonds;
    const int side,levels;
    const std::array<double,2> strength;
    Components exterior,red_ports;
    std::vector<std::array<Edge,6>> incident;
    std::vector<int> site_side,closed,queue;
    std::vector<std::uint8_t> root_mask,near;
    std::vector<Contact> wires;
    std::vector<std::vector<int>> port_groups;
    std::vector<Witness> witness_by_level;
    std::vector<Birth> wide_distinct_by_level,wide_all_by_level;
    int serial=0;

    using WindowPair=std::array<Window,2>;

    std::map<int,WindowPair> screened_sources(int partner,const SourceChoices& choices) {
        std::set<int> ports;
        std::map<int,std::map<int,int>> by_cluster,by_red;
        for (int i=0; i<int(wires.size()); ++i) {
            const int port=wires[i].port;
            if (!ports.insert(port).second) continue;
            const int c=exterior.root(port),rho=port_groups.back()[i];
            ++by_cluster[c][rho];
            ++by_red[rho][c];
        }
        std::set<int> source_clusters;
        for (const auto& item : choices.first) source_clusters.insert(exterior.root(item.second));
        std::map<int,WindowPair> sources;
        for (int c : source_clusters) {
            if (!by_cluster.contains(c)) continue;
            std::map<int,int> shared;
            std::set<int> wide;
            for (const auto& [rho,c_ports] : by_cluster.at(c)) {
                for (const auto& [b,b_ports] : by_red.at(rho)) if (b!=c) {
                    if (++shared[b]>=2 || (c_ports>=2 && b_ports>=2)) wide.insert(b);
                }
            }
            if (wide.size()>=2) sources.try_emplace(c);
        }
        int q=0;
        for (int j=1; j<4; ++j) if (j!=partner) {
            for (const auto& [v,w] : g.windows[j]) if (!root_mask[v] && !near[v]) {
                const auto it=sources.find(exterior.root(v));
                if (it!=sources.end()) it->second[q].emplace_back(v,w);
            }
            ++q;
        }
        return sources;
    }

    int release_level(int a,int b) const {
        const int diff=(a/(side*side)^b/(side*side))|((a/side)%side^(b/side)%side)|(a%side^b%side);
        return std::max(0,int(std::bit_width(unsigned(diff)))-2);
    }

    std::pair<double,SourceChoices> prepare(const Trial& trial,const Bits& red,const Bits& blue) {
        for (int v=0; v<g.n; ++v) root_mask[v]=trial.root.contains(v);
        std::fill(near.begin(),near.end(),0);
        exterior.reset();
        red_ports.reset();
        wires.clear();
        std::vector<std::vector<int>> batch(levels);
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            if (!root_mask[a] && !root_mask[b]) {
                if (contains(red,e)) exterior.join(a,b);
                continue;
            }
            if (root_mask[a]!=root_mask[b]) near[root_mask[a]?b:a]=true;
            // The independent H snapshot is read only on edges touching the red root.
            if (!contains(blue,e)) continue;
            batch[release_level(a,b)].push_back(e);
            if (root_mask[a]!=root_mask[b]) wires.push_back({e,root_mask[a]?b:a,root_mask[a]?a:b});
        }
        for (int layer=0; layer<levels; ++layer) {
            for (int e : batch[layer]) red_ports.join(g.edges[e].first,g.edges[e].second);
            auto& groups=port_groups[layer];
            groups.clear();
            for (const auto& wire : wires) {
                groups.push_back(release_level(wire.port,wire.carrier)<=layer ? red_ports.root(wire.port) : -1);
            }
        }

        std::array<int,2> passive{};
        int next=0;
        for (int window=1; window<4; ++window) if (window!=trial.j) passive[next++]=window;
        const auto& g_window=g.windows[passive[0]];
        const auto& h_window=g.windows[passive[1]];
        SourceChoices choices;
        std::map<int,double> total_h;
        for (const auto& [v,w] : h_window) if (!root_mask[v]) {
            const int r=exterior.root(v);
            total_h[r]+=w;
            if (!near[v]) {
                auto& list=choices.second[r];
                const double total=list.empty()?0.:list.back().first;
                list.emplace_back(total+w,v);
            }
        }
        double all_mass=0.;
        for (const auto& [v,w] : g_window) if (!root_mask[v]) {
            const int r=exterior.root(v);
            if (const auto it=total_h.find(r); it!=total_h.end()) all_mass+=w*it->second;
            if (near[v]) continue;
            if (const auto it=choices.second.find(r); it!=choices.second.end()) {
                choices.joint+=w*it->second.back().first;
                choices.first.emplace_back(choices.joint,v);
            }
        }
        return {all_mass,std::move(choices)};
    }

    static int pick(const std::vector<std::pair<double,int>>& cdf,Rng& coins) {
        const double target=uniform(coins)*cdf.back().first;
        const auto choice=std::upper_bound(cdf.begin(),cdf.end(),target,
            [](double x,const auto& item){ return x<item.first; });
        return choice==cdf.end() ? cdf.back().second : choice->second;
    }

    int side_of(int v) const {
        if (site_side[v]==serial) return left;
        if (site_side[v]==-serial) return right;
        return 0;
    }

    void grow(int a,int b,const Bits& red) {
        ++serial;
        queue={a,b};
        site_side[a]=serial;
        site_side[b]=-serial;
        for (std::size_t i=0; i<queue.size(); ++i) {
            const int v=queue[i];
            for (const auto& [u,e] : incident[v]) {
                // Never query an edge once both endpoints are assigned. A previously
                // queried closed edge can later straddle the two colors.
                if (root_mask[u] || side_of(u)) continue;
                if (contains(red,e)) {
                    site_side[u]=site_side[v];
                    queue.push_back(u);
                } else {
                    closed[e]=serial;
                }
            }
        }
    }

    int torus_distance(int a,int b) const {
        int d=0;
        for (int axis=0; axis<3; ++axis) {
            const int diff=std::abs(a%side-b%side);
            d+=std::min(diff,side-diff);
            a/=side;
            b/=side;
        }
        return d;
    }

    int separation(const Witness& a,const Witness& b) const {
        int d=3*side;
        for (int i : a.wires) for (int j : b.wires) {
            d=std::min(d,torus_distance(wires[i].carrier,wires[j].carrier));
        }
        return d;
    }

    void add_contact(Contacts& choices,int wire) const {
        if (choices.first<0) {
            choices.first=wire;
            return;
        }
        if (choices.other_carrier<0 && wires[choices.first].carrier!=wires[wire].carrier) choices.other_carrier=wire;
        if (choices.other_port<0 && wires[choices.first].port!=wires[wire].port) choices.other_port=wire;
    }

    int distinct_carrier(const Contacts& choices,int wire) const {
        if (choices.first<0 || wires[choices.first].carrier!=wires[wire].carrier) return choices.first;
        return choices.other_carrier;
    }

    std::array<int,5> find_witnesses(const std::vector<int>& attachment) {
        std::fill(witness_by_level.begin(),witness_by_level.end(),Witness{});
        std::fill(wide_distinct_by_level.begin(),wide_distinct_by_level.end(),Birth{});
        std::fill(wide_all_by_level.begin(),wide_all_by_level.end(),Birth{});
        if (std::find(attachment.begin(),attachment.end(),left)==attachment.end() ||
            std::find(attachment.begin(),attachment.end(),right)==attachment.end()) return {0,0,0,0,-1};
        const auto& final_groups=port_groups.back();
        // A compact hard quotient contracts every already-frozen exterior component.
        std::map<int,int> resources,blocks{{left,0},{right,1}};
        int nodes=2;
        auto node=[&](auto& index,int key) {
            const auto [it,added]=index.emplace(key,nodes);
            nodes+=added;
            return it->second;
        };
        std::vector<Edge> joined;
        for (int i=0; i<int(wires.size()); ++i) {
            const int r=node(resources,final_groups[i]);
            joined.emplace_back(r,node(blocks,attachment[i]));
        }
        Components hard(nodes);
        hard.reset();
        for (const auto& [a,b] : joined) hard.join(a,b);
        if (hard.root(0)!=hard.root(1)) return {0,0,0,0,-1};

        bool direct=false,loose=false;
        int selected=0,max_separation=-1;
        std::set<std::tuple<int,int,int>> seen;
        std::set<int> used_red,used_middle,seen_wide_distinct,seen_wide_all;
        for (int layer=0; layer<levels; ++layer) {
            const auto& group=port_groups[layer];
            std::map<int,std::array<Contacts,2>> ends;
            for (int i=0; i<int(wires.size()); ++i) if (group[i]>=0 && attachment[i]<0) {
                add_contact(ends[group[i]][attachment[i]==right],i);
            }
            for (const auto& [component,end] : ends) direct|=end[0].first>=0 && end[1].first>=0;
            if (ends.empty()) continue;
            std::map<int,std::map<int,MiddleContacts>> contacts;
            for (int i=0; i<int(wires.size()); ++i) if (group[i]>=0 && attachment[i]>=0) {
                const auto have=ends.find(group[i]);
                if (have==ends.end()) continue;
                auto& at_middle=contacts[attachment[i]][group[i]];
                add_contact(at_middle.wide,i);
                auto& legs=at_middle.strict;
                for (int q=0; q<2; ++q) if (legs[q].magnetic_wire<0) {
                    const int k=distinct_carrier(have->second[q],i);
                    if (k>=0) legs[q]={k,i,final_groups[i]};
                }
            }
            Witness best;
            int best_distance=-1;
            for (const auto& [middle,legs] : contacts) {
                for (const auto& [c,l_all] : legs) for (const auto& [d,r_all] : legs) {
                    const int u=ends.at(c)[0].first,v=ends.at(d)[1].first;
                    if (u<0 || v<0) continue;
                    const int port_left=l_all.wide.first;
                    const int port_right=c==d ? r_all.wide.other_port : r_all.wide.first;
                    if (port_right<0 || wires[port_left].port==wires[port_right].port) continue;
                    const Witness wide{middle,{u,port_left,port_right,v},{final_groups[port_left],final_groups[port_right]}};
                    if (seen_wide_all.insert(middle).second) {
                        auto& birth=wide_all_by_level[layer];
                        if (++birth.count==1) birth.first=wide;
                    }
                    if (c==d) continue;
                    if (seen_wide_distinct.insert(middle).second) {
                        auto& birth=wide_distinct_by_level[layer];
                        if (++birth.count==1) birth.first=wide;
                    }
                    loose=true;
                    const auto& l=l_all.strict;
                    const auto& r=r_all.strict;
                    if (l[0].magnetic_wire<0 || r[1].magnetic_wire<0 || l[0].red_component==r[1].red_component) continue;
                    const auto [cl,cr]=std::pair{l[0].red_component,r[1].red_component};
                    if (!seen.emplace(middle,cl,cr).second || used_middle.contains(middle) ||
                        used_red.contains(cl) || used_red.contains(cr)) continue;
                    const Witness candidate{middle,{l[0].magnetic_wire,l[0].middle_wire,r[1].middle_wire,r[1].magnetic_wire},{cl,cr}};
                    int distance=3*side;
                    for (int j=0; j<layer; ++j) if (witness_by_level[j].middle>=0) {
                        distance=std::min(distance,separation(candidate,witness_by_level[j]));
                    }
                    if (distance<=best_distance) continue;
                    best=candidate;
                    best_distance=distance;
                }
            }
            if (best.middle<0) continue;
            for (int j=0; j<layer; ++j) if (witness_by_level[j].middle>=0) {
                max_separation=std::max(max_separation,separation(best,witness_by_level[j]));
            }
            used_middle.insert(best.middle);
            used_red.insert(best.red_components.begin(),best.red_components.end());
            witness_by_level[layer]=best;
            ++selected;
        }
        return {1,int(direct),int(loose),selected,max_separation};
    }

    void write_witness(std::ostream& out,const Witness& witness) const {
        std::array<double,5> row{double(witness.middle),-1.,-1.,-1.,-1.};
        if (witness.middle>=0) for (int i=0; i<4; ++i) row[i+1]=wires[witness.wires[i]].edge;
        write(out,row);
    }

    std::array<double,12> analyze_pair(int a,int b,const Bits& red) {
        if (a==b || exterior.root(a)!=exterior.root(b)) throw std::logic_error("invalid magnetic endpoint pair");
        const int source=exterior.root(a);
        grow(a,b,red);
        int u_size=0,f=0,already_closed=0,open_frontier=0;
        double J=0.;
        for (int v : queue) if (side_of(v)==left) {
            ++u_size;
            for (const auto& [u,e] : incident[v]) if (side_of(u)==right) {
                if (closed[e]==serial) {
                    ++already_closed;
                    continue;
                }
                ++f;
                J+=strength[bonds.kind[e]];
                // Observe F only for this audit and only after its membership is fixed.
                open_frontier+=contains(red,e);
            }
        }
        if (!f || !open_frontier) throw std::logic_error("sampled connected endpoints without an open unread frontier");
        std::vector<int> attachment;
        attachment.reserve(wires.size());
        for (const auto& wire : wires) {
            const int side=side_of(wire.port);
            const int block=side ? side : exterior.root(wire.port);
            if (block==source) throw std::logic_error("unvisited port in the sampled open component");
            attachment.push_back(block);
        }
        const auto [hard,direct,loose,k,separation]=find_witnesses(attachment);
        return {double(a),double(b),double(u_size),double(queue.size()-u_size),double(f),
                double(already_closed),J,double(hard),double(direct),double(loose),double(k),double(separation)};
    }

    void draw(int a,int b,const Bits& red,std::ostream& out) {
        write(out,analyze_pair(a,b,red));
        for (int layer=0; layer<levels; ++layer) {
            write_witness(out,witness_by_level[layer]);
            for (const auto* birth : {&wide_distinct_by_level[layer],&wide_all_by_level[layer]}) {
                write(out,std::array{double(birth->count)});
                write_witness(out,birth->first);
            }
        }
    }
};

Word split_seed(Word seed,Word ordinal) {
    Word x=seed+0x9e3779b97f4a7c15ULL*(1+ordinal);
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}

} // namespace native_front_port

int main(int argc,char** argv) {
    using namespace native_front_port;
    try {
        if (argc!=11) throw std::invalid_argument("expected L, burn, retained, three seeds, coin seed, endpoint count, plan and output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]),samples=std::stoi(argv[8]);
        if ((side!=16 && side!=32 && side!=64) || samples==0 || samples< -2) throw std::invalid_argument("invalid lattice size or sample count");
        const std::array<Word,3> seeds{std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[6])};
        const Word coins=std::stoull(argv[7]);
        std::ifstream plan(argv[9]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> rows(n);
        for (auto& row : rows) {
            plan>>row.a>>row.t>>row.j>>row.b>>row.u>>row.endpoint_seed>>row.parity_seed;
            if (row.a==row.b || row.j<1 || row.j>3) throw std::logic_error("invalid original source geometry");
        }
        const Graph graph=window_host(side,side/2);
        const double seam=std::pow(double(side),-.75);
        const Bonds bonds(graph,side,seam);
        const auto frames=replay(graph,bonds,burn,kept,seeds,rows);
        Probe probe(graph,bonds,side,seam);
        std::ofstream out(argv[10],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<n; ++i) {
            const auto& row=rows[i];
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            if (samples<0) probe.exhaust(row,frames[row.a][row.t],frames[row.b][row.u],samples==-2,out);
            else probe.read(row,frames[row.a][row.t],frames[row.b][row.u],split_seed(coins,i),samples,out);
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

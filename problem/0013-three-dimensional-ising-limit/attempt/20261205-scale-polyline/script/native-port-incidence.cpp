// Exact ordinary exterior-cluster supply before selecting any passive endpoints.
#include "native-four-bridge-replay.inc"

namespace native_port_incidence {

using namespace native_four_bridge_forest;

class Incidence {
public:
    explicit Incidence(const Graph& graph)
        : g(graph), exterior(g.n), red_wires(g.n), near(g.n), port(g.n), masses(g.n) {}

    std::array<double,12> read(const Trial& trial,const Bits& red,const Bits& blue) {
        prepare(trial.root,red,blue);
        port_tables();
        windows(trial.root,trial.j);
        std::array<double,12> result{};
        for (int c : marked) {
            const double weight=masses[c][0]*masses[c][1];
            masses[c]={};
            if (weight<=0.) continue;
            result[0]+=weight;
            ++result[6];
            const auto row=cluster_table.find(c);
            if (row==cluster_table.end()) continue;
            candidates.clear();
            for (const auto& [rho,count] : row->second) {
                for (const auto& [b,n] : inverted.at(rho)) if (b!=c) {
                    auto& item=candidates[b];
                    item.shared.push_back(rho);
                    item.double_port|=(count>=2 && n>=2);
                }
            }
            int wide=0,distinct=0;
            two_class_candidates.clear();
            for (const auto& [b,item] : candidates) {
                const bool two_classes=item.shared.size()>=2;
                wide+=two_classes||item.double_port;
                distinct+=two_classes;
                if (two_classes) two_class_candidates.push_back(&item.shared);
            }
            const std::array<bool,5> tests{wide>=1,wide>=2,distinct>=1,distinct>=2,four_classes()};
            for (int j=0; j<5; ++j) if (tests[j]) {
                result[j+1]+=weight;
                ++result[j+7];
            }
        }
        return result;
    }

private:
    struct Candidate {
        std::vector<int> shared;
        bool double_port=false;
    };
    const Graph& g;
    Components exterior,red_wires;
    std::vector<bool> near,port;
    std::vector<int> boundary,ports,marked;
    std::vector<std::array<double,2>> masses;
    std::vector<std::pair<int,int>> entries; // True red class, frozen exterior class.
    std::map<int,std::vector<Edge>> inverted,cluster_table;
    std::map<int,Candidate> candidates;
    std::vector<const std::vector<int>*> two_class_candidates;

    void prepare(const Odd& S,const Bits& red,const Bits& blue) {
        exterior.reset();
        red_wires.reset();
        for (int v : boundary) near[v]=false;
        for (int v : ports) port[v]=false;
        boundary.clear();
        ports.clear();
        for (int e=0; e<int(g.edges.size()); ++e) {
            const auto [a,b]=g.edges[e];
            const bool in_a=S.contains(a),in_b=S.contains(b);
            if (!in_a&&!in_b) {
                if (contains(red,e)) exterior.join(a,b);
                continue;
            }
            const bool open=contains(blue,e);
            if (open) red_wires.join(a,b);
            if (in_a==in_b) continue;
            const int v=in_a ? b : a;
            if (!near[v]) {
                near[v]=true;
                boundary.push_back(v);
            }
            if (open&&!port[v]) {
                port[v]=true;
                ports.push_back(v);
            }
        }
    }

    void port_tables() {
        entries.clear();
        inverted.clear();
        cluster_table.clear();
        for (int v : ports) entries.emplace_back(red_wires.root(v),exterior.root(v));
        std::sort(entries.begin(),entries.end());
        for (auto i=entries.begin(); i!=entries.end();) {
            auto j=i+1;
            while (j!=entries.end()&&*i==*j) ++j;
            const auto [rho,c]=*i;
            const int count=int(j-i);
            inverted[rho].emplace_back(c,count);
            cluster_table[c].emplace_back(rho,count);
            i=j;
        }
    }

    void windows(const Odd& S,int partner) {
        marked.clear();
        int k=0;
        for (int j=1; j<4; ++j) if (j!=partner) {
            for (const auto& [v,w] : g.windows[j]) if (!S.contains(v)&&!near[v]) {
                const int c=exterior.root(v);
                auto& m=masses[c];
                if (!(m[0]||m[1])) marked.push_back(c);
                m[k]+=w;
            }
            ++k;
        }
    }

    bool four_classes() const {
        if (two_class_candidates.size()<2) return false;
        // The two sets each have size at least two. Distinct representatives exist
        // for two choices from each set iff their union has size at least four.
        for (std::size_t i=0; i<two_class_candidates.size(); ++i) {
            const auto& a=*two_class_candidates[i];
            if (a.size()>=4) return true;
            for (std::size_t j=i+1; j<two_class_candidates.size(); ++j) {
                const auto& b=*two_class_candidates[j];
                if (b.size()>=4) return true;
                int count=int(a.size());
                for (int rho : b) if (!std::binary_search(a.begin(),a.end(),rho)&&++count>=4) return true;
            }
        }
        return false;
    }
};

} // namespace native_port_incidence

int main(int argc,char** argv) {
    using namespace native_port_incidence;
    try {
        if (argc!=9) throw std::invalid_argument("expected L, burn, kept, three chain seeds, plan and output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[2]),kept=std::stoi(argv[3]);
        if (side!=16 && side!=32 && side!=64) throw std::invalid_argument("unrecognized scale");
        const std::array<Word,3> seeds{std::stoull(argv[4]),std::stoull(argv[5]),std::stoull(argv[6])};
        std::ifstream plan(argv[7]);
        plan.exceptions(std::ios::failbit|std::ios::badbit);
        int n=0;
        plan>>n;
        std::vector<Trial> rows(n);
        for (auto& row : rows) {
            plan>>row.a>>row.t>>row.j>>row.b>>row.u>>row.endpoint_seed>>row.parity_seed;
            if (row.a==row.b||row.j<1||row.j>3) throw std::logic_error("invalid original magnetic source pair");
        }
        const Graph graph=window_host(side,side/2);
        const Bonds bonds(graph,side,std::pow(double(side),-.75));
        const auto frames=replay(graph,bonds,burn,kept,seeds,rows);
        Incidence read(graph);
        std::ofstream out(argv[8],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        for (const auto& row : rows) {
            write(out,std::array{double(row.a),double(row.t),double(row.j),double(row.b),double(row.u),row.mass,
                                 double(row.root.first),double(row.root.second)});
            write(out,read.read(row,frames[row.a][row.t],frames[row.b][row.u]));
        }
    } catch (const std::exception& failure) {
        std::cerr<<failure.what()<<'\n';
        return 1;
    }
}

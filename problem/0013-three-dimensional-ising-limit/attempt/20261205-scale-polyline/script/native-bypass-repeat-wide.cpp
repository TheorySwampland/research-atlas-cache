// Repeat the two-blue measurement for Y equal to the sum of all four windows.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_bypass_repeat_separated_cli
#include "native-bypass-repeat.cpp"
#undef main
#pragma GCC diagnostic pop

namespace native_bypass_repeat_wide {

using namespace native_bypass_repeat;

struct Record {
    std::array<double,2> masses{};
    std::array<Odd,2> colors;
    double weight() const { return masses[0]*masses[1]; }
};

class Sampler {
public:
    Sampler(const Graph& graph,PairTest& test,Word first,Word second)
        : g(graph),rng{Rng(first),Rng(second)},test(test),fk(g.n),vacuum(g.n),
          parity(g.n,g.edges),cluster_mass(g.n) {
        for (const auto& window : g.windows) marks.insert(marks.end(),window.begin(),window.end());
    }

    static void read(void* context,const FKChain& a,const FKChain& b) {
        auto& self = *static_cast<Sampler*>(context);
        self.destination->masses[0] = self.draw(a,0,self.destination->colors[0]);
        self.destination->masses[1] = self.draw(b,1,self.destination->colors[1]);
    }

    Record* destination = nullptr;

private:
    const Graph& g;
    std::array<Rng,2> rng;
    PairTest& test;
    Components fk,vacuum;
    Parity parity;
    Window marks;
    std::vector<double> cluster_mass;
    std::vector<int> touched;

    int endpoint(int cluster,double mass,Rng& coins) {
        double threshold = uniform(coins)*mass;
        int last = -1;
        for (auto [site,w] : marks) {
            if (fk.root(site)!=cluster) continue;
            last = site;
            if (threshold<w) return site;
            threshold -= w;
        }
        if (last<0) throw std::logic_error("wide-window endpoint did not stay inside its FK cluster");
        return last;
    }

    double draw(const FKChain& chain,int color,Odd& output) {
        auto& coins = rng[color];
        fk.reset();
        for (int e : chain.tree) fk.join(g.edges[e].first,g.edges[e].second);
        touched.clear();
        for (auto [site,w] : marks) {
            const int r = fk.root(site);
            if (cluster_mass[r]==0) touched.push_back(r);
            cluster_mass[r] += w;
        }
        double total = 0;
        for (int r : touched) total += cluster_mass[r]*cluster_mass[r];
        double threshold = uniform(coins)*total;
        int selected = -1;
        for (int r : touched) {
            selected = r;
            const double sq = cluster_mass[r]*cluster_mass[r];
            if (threshold<sq) break;
            threshold -= sq;
        }
        if (selected<0 || total<=0) throw std::logic_error("wide-window FK source mass disappeared");
        const double mass = cluster_mass[selected];
        const Sources ends{total,endpoint(selected,mass,coins),endpoint(selected,mass,coins)};
        for (int r : touched) cluster_mass[r] = 0;
        parity.sample(chain.tree,chain.non_tree,ends.first,ends.second,coins);
        if (ends.first!=ends.second) test.fill(output,ends,parity.odd);
        else mark_coincident_root(output,ends.first);
        return total;
    }

    void mark_coincident_root(Odd& output,int site) {
        output.first = output.second = site;
        output.vertices.resize((g.n+63)/64);
        output.vertices[site/64] |= Word{1}<<(site%64);
        vacuum.reset();
        for (int e : parity.odd) vacuum.join(g.edges[e].first,g.edges[e].second);
        const int root = vacuum.root(site);
        for (int e : parity.odd) {
            const auto [a,b] = g.edges[e];
            if (vacuum.root(a)!=root) continue;
            output.vertices[a/64] |= Word{1}<<(a%64);
            output.vertices[b/64] |= Word{1}<<(b%64);
        }
    }
};

std::vector<Record> replay(const Graph& graph,PairTest& test,Seeds native,Word a,Word b,
                           int burn,int bin,const std::string& prefix) {
    Experiment experiment(graph,beta,native[0],native[1],native[2]);
    Sampler sampler(graph,test,a,b);
    std::vector<Record> rows(kept_draws);
    std::ofstream audit(prefix+".audit"),own(prefix+"-own.bin",std::ios::binary);
    audit.exceptions(std::ios::failbit|std::ios::badbit);
    own.exceptions(std::ios::failbit|std::ios::badbit);
    audit << std::setprecision(17);
    for (int i=0; i<burn; ++i) experiment.burn();
    for (int i=0; i<kept_draws; i+=bin) {
        Sample total{};
        for (int j=0; j<bin; ++j) {
            auto& row = rows[i+j];
            sampler.destination = &row;
            const auto recorded = experiment.read(nullptr,i+j,0,nullptr,&sampler,Sampler::read);
            for (int k=0; k<columns; ++k) total[k] += recorded[k];
            const std::array<double,5> check{recorded[mass_product],row.masses[0],row.masses[1],
                double(row.colors[0].first==row.colors[0].second),double(row.colors[1].first==row.colors[1].second)};
            own.write(reinterpret_cast<const char*>(check.data()),check.size()*sizeof(double));
        }
        for (int k=0; k<columns; ++k) audit << total[k]/bin << (k+1==columns ? '\n' : ' ');
    }
    return rows;
}

void compare(PairTest& test,const std::vector<Record>& first,const std::vector<Record>& second,std::ostream& out) {
    for (int shift : shifts) for (int i=0; i<kept_draws; ++i) {
        const auto& a = first[i];
        const auto& b = second[(i+shift)%kept_draws];
        const std::array<const Record*,2> owners{&a,&b};
        std::array<double,10> row{};
        row[0] = a.weight();
        row[1] = b.weight();
        int k = 2;
        for (int red=0; red<2; ++red) for (const auto* owner : owners) for (const auto* candidate : owners) {
            const auto& r = owner->colors[red];
            const auto& blue = candidate->colors[1-red];
            // A coincident blue source has the length-zero path at its mark.
            row[k++] = blue.first==blue.second ? double(r.contains(blue.first)) : test.read(r,blue)[0];
        }
        out.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(double));
    }
}

} // namespace native_bypass_repeat_wide

int main(int argc,char** argv) {
    using namespace native_bypass_repeat_wide;
    try {
        if (argc!=18) throw std::invalid_argument("expected side, two native seed triplets, four wide seeds, two burns, kept, bin, data, audit prefix");
        const int side=std::stoi(argv[1]),burn_a=std::stoi(argv[12]),burn_b=std::stoi(argv[13]),
                  kept=std::stoi(argv[14]),bin=std::stoi(argv[15]);
        if ((side!=16 && side!=32) || burn_a<0 || burn_b<0 || kept!=kept_draws || bin<1 || kept%bin)
            throw std::invalid_argument("invalid fixed wide repeat plan");
        const Graph graph(side,true);
        PairTest test(graph);
        const std::string prefix(argv[17]);
        const auto a = replay(graph,test,{std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4])},
                              std::stoull(argv[8]),std::stoull(argv[9]),burn_a,bin,prefix+"-a");
        const auto b = replay(graph,test,{std::stoull(argv[5]),std::stoull(argv[6]),std::stoull(argv[7])},
                              std::stoull(argv[10]),std::stoull(argv[11]),burn_b,bin,prefix+"-b");
        std::ofstream out(argv[16],std::ios::binary);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        compare(test,a,b,out);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

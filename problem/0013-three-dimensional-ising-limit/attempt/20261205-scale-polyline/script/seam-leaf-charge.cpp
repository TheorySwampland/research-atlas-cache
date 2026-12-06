// Independent stationary FK extensions of the native nested leaf reports.
#define main seam_cycle_probe_main
#include "seam-cycle-probe.cpp"
#undef main

namespace {
using BondState = std::vector<std::uint8_t>;

struct ConditionalDraw {
    PairMoments pair{};
    double variance = 0;
    size_t horizon = 0;
};

struct HeatBath {
    struct Arc {int vertex, edge;};
    const Report& leaf;
    const int vertices, contacts;
    std::vector<std::vector<Arc>> adjacency;
    std::vector<std::uint64_t> open_when_joined, open_when_split;
    std::vector<std::uint32_t> seen;
    std::uint32_t stamp = 0;
    std::array<std::vector<int>,2> queue;

    explicit HeatBath(const Report& report):
        leaf(report), vertices(int(report.mass.size())), contacts(int(report.graph.edges.size())),
        adjacency(vertices), open_when_joined(contacts), open_when_split(contacts), seen(vertices) {
        for(auto& q:queue)q.reserve(vertices);
        for(int e=0;e<contacts;++e) {
            const auto [i,j,n]=leaf.graph.edges[e];
            adjacency[i].push_back({j,e});
            adjacency[j].push_back({i,e});
            open_when_joined[e]=static_cast<std::uint64_t>(-std::expm1(-2*beta*n)*0x1p53);
            open_when_split[e]=static_cast<std::uint64_t>(std::tanh(beta*n)*0x1p53);
        }
    }

    bool connected_without(int excluded,const BondState& state) {
        const auto [i,j,n]=leaf.graph.edges[excluded];
        if(i==j)return true;
        stamp+=2;
        if(stamp==0) {
            std::fill(seen.begin(),seen.end(),0);
            stamp=2;
        }
        for(auto& q:queue)q.clear();
        queue[0].push_back(i);
        queue[1].push_back(j);
        seen[i]=stamp;
        seen[j]=stamp|1;
        std::array<size_t,2> next{};
        while(next[0]<queue[0].size() && next[1]<queue[1].size()) {
            const int side=(queue[1].size()-next[1])<(queue[0].size()-next[0]);
            const auto mark=stamp|side;
            const int a=queue[side][next[side]++];
            for(const auto [b,e]:adjacency[a]) {
                if(e==excluded || !state[e] || seen[b]==mark)continue;
                if(seen[b]==(mark^1))return true;
                seen[b]=mark;
                queue[side].push_back(b);
            }
        }
        return false;
    }

    void update(BondState& state,int e,std::uint64_t u) {
        state[e]=u<open_when_split[e] ||
            (u<open_when_joined[e] && connected_without(e,state));
    }

    BondState perfect(std::mt19937_64& rng,size_t& horizon) {
        // Store the newest sweep first and prepend earlier sweeps on doubling.
        // A full systematic scan preserves the random-cluster measure.
        std::vector<std::uint64_t> sweep_seed;
        BondState lower(contacts),upper(contacts);
        for(horizon=1;;horizon*=2) {
            while(sweep_seed.size()<horizon)sweep_seed.push_back(rng());
            std::fill(lower.begin(),lower.end(),0);
            std::fill(upper.begin(),upper.end(),1);
            for(size_t t=horizon;t>0;--t) {
                std::mt19937_64 sweep(sweep_seed[t-1]);
                for(int e=0;e<contacts;++e) {
                    const auto u=sweep()>>11;
                    update(lower,e,u);
                    update(upper,e,u);
                }
                if(lower==upper) {
                    for(--t;t>0;--t) {
                        std::mt19937_64 remaining(sweep_seed[t-1]);
                        for(int e=0;e<contacts;++e)update(lower,e,remaining()>>11);
                    }
                    return lower;
                }
            }
        }
    }

    template<class Observe>
    size_t visit(std::mt19937_64& cftp_rng,std::mt19937_64& sw_rng,int steps,Observe&& observe) {
        size_t horizon=0;
        const BondState initial=perfect(cftp_rng,horizon);
        std::vector<int> spin(vertices);
        std::vector<WindowMass> mass(vertices);
        for(int step=0;step<steps;++step) {
            Set set(vertices);
            for(int e=0;e<contacts;++e) {
                const auto [i,j,n]=leaf.graph.edges[e];
                const bool active=step==0 ? bool(initial[e]) :
                    spin[i]==spin[j] && (sw_rng()>>11)<open_when_joined[e];
                if(active)set.link(i,j);
            }
            std::fill(mass.begin(),mass.end(),WindowMass{});
            for(int i=0;i<vertices;++i) {
                auto& weight=mass[set.find(i)];
                for(int k=0;k<4;++k)weight[k]+=leaf.mass[i][k];
            }
            observe(set,mass);
            for(int i=0;i<vertices;++i)if(set.a[i]<0)spin[i]=(sw_rng()>>63)?1:-1;
            for(int i=0;i<vertices;++i)spin[i]=spin[set.find(i)];
        }
        return horizon;
    }

    ConditionalDraw draw(std::mt19937_64& cftp_rng,std::mt19937_64& sw_rng,int steps) {
        ConditionalDraw result;
        result.horizon=visit(cftp_rng,sw_rng,steps,[&](Set& set,const std::vector<WindowMass>& mass){
            result.variance+=leaf.isolated_variance;
            for(int i=0;i<vertices;++i)if(set.a[i]<0){
                const auto& m=mass[i];
                for(size_t p=0;p<pairs.size();++p)result.pair[p]+=m[pairs[p].first]*m[pairs[p].second];
                for(const double v:m)result.variance+=v*v/4.;
            }
        });
        for(double& g:result.pair)g/=steps;
        result.variance/=steps;
        return result;
    }
};

void verify_heat_bath() {
    Report leaf;
    leaf.mass.resize(4);
    leaf.graph.edges={{0,1,1},{1,2,2},{0,2,3},{2,3,1}};
    HeatBath sampler(leaf);
    for(unsigned mask=0;mask<16;++mask) {
        BondState state(4);
        for(int e=0;e<4;++e)state[e]=(mask>>e)&1;
        for(int skip=0;skip<4;++skip) {
            Set direct(4);
            for(int e=0;e<4;++e)if(e!=skip && state[e]) {
                const auto [i,j,n]=leaf.graph.edges[e];
                direct.link(i,j);
            }
            const auto [i,j,n]=leaf.graph.edges[skip];
            const bool joined=direct.find(i)==direct.find(j);
            if(sampler.connected_without(skip,state)!=joined)
                throw std::runtime_error("incorrect FK connectivity in heat bath");
            sampler.update(state,skip,sampler.open_when_split[skip]);
            if(state[skip]!=joined)
                throw std::runtime_error("incorrect FK heat-bath threshold");
            state[skip]=(mask>>skip)&1;
        }
    }
}

void measure_leaf(const Report& leaf,std::mt19937_64& cftp_rng,std::mt19937_64& sw_rng,
                  int blocks,int steps,std::ostream& out) {
    HeatBath sampler(leaf);
    const auto initial=forest_moments(leaf);
    out<<leaf.mass.size()<<','<<leaf.graph.edges.size();
    for(double g:initial.pair)out<<','<<g;
    for(int b=0;b<blocks;++b) {
        // Separate CFTP and equilibrium update streams, seeded before each block.
        std::mt19937_64 cftp(cftp_rng()),sw(sw_rng());
        const auto result=sampler.draw(cftp,sw,steps);
        out<<','<<result.horizon<<','<<result.variance;
        for(double g:result.pair)out<<','<<g;
    }
    out<<'\n';
}
}

#ifndef SEAM_LEAF_CHARGE_LIBRARY
int main(int argc,char** argv) {
    try {
        verify_heat_bath();
        verify_reports();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=9)throw std::invalid_argument("side seed burn observations stride blocks sweeps output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const int blocks=std::stoi(argv[6]),steps=std::stoi(argv[7]);
        const auto seed=std::stoull(argv[2]);
        if((side!=8 && side!=16) || burn<0 || kept<1 || stride<1 || blocks<2 || steps<1)
            throw std::invalid_argument("range");
        WindowChain sample(side,seed);
        std::mt19937_64 cftp_rng(seed^0x87ac53146e20df2bULL),sw_rng(seed^0x4e54f7a9b812c0beULL);
        std::ofstream out(argv[8]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17)<<"initial_atoms,contacts";
        for(const auto [i,j]:pairs)out<<",initial_g"<<i<<j;
        for(int b=0;b<blocks;++b) {
            out<<",q"<<b<<"_horizon,q"<<b<<"_v";
            for(const auto [i,j]:pairs)out<<",q"<<b<<"_g"<<i<<j;
        }
        out<<'\n';
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<kept;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            sample.sweep([&](Report leaf){measure_leaf(leaf,cftp_rng,sw_rng,blocks,steps,out);},true);
        }
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
#endif

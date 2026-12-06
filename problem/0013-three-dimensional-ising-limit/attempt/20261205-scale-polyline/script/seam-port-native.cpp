// One fixed physical contact, with every other native leaf interaction retained.
#define SEAM_LEAF_CHARGE_LIBRARY
#include "seam-leaf-charge.cpp"

namespace {
struct PortMoments {
    PairMoments pair{}, mixed{};
    WindowMass left{}, right{};
    double connected=0;
};

PortMoments port_moments(Set& set,const std::vector<WindowMass>& mass,Link contact) {
    PortMoments result;
    const int x=set.find(contact.i),y=set.find(contact.j);
    result.connected=x==y;
    result.left=mass[x];
    result.right=mass[y];
    for(size_t v=0;v<mass.size();++v)if(set.a[v]<0) {
        const auto& m=mass[v];
        for(size_t p=0;p<pairs.size();++p)
            result.pair[p]+=m[pairs[p].first]*m[pairs[p].second];
    }
    for(size_t p=0;p<pairs.size();++p) {
        const auto [i,j]=pairs[p];
        result.mixed[p]=x==y ? result.pair[p]
            : result.left[i]*result.right[j]+result.right[i]*result.left[j];
    }
    return result;
}

void verify_port_moments() {
    const Link contact{0,1,2};
    for(bool joined:{false,true}) {
        Set set(3);
        std::vector<WindowMass> mass{{1,2,3,4},{2,5,7,11},{17,19,23,29}};
        if(joined) {
            set.link(0,1);
            for(int w=0;w<4;++w)mass[0][w]+=mass[1][w];
            mass[1]={};
        }
        const auto formula=port_moments(set,mass,contact);
        PortMoments sum;
        for(int bits=0;bits<8;++bits) {
            const auto sign=[&](int v){return (bits>>set.find(v))&1 ? 1 : -1;};
            WindowMass spin{};
            for(int v=0;v<3;++v)for(int w=0;w<4;++w)spin[w]+=sign(v)*mass[v][w];
            for(size_t p=0;p<pairs.size();++p) {
                const auto [i,j]=pairs[p];
                sum.pair[p]+=spin[i]*spin[j]/8.;
                sum.mixed[p]+=spin[i]*spin[j]*sign(0)*sign(1)/8.;
            }
            for(int w=0;w<4;++w) {
                sum.left[w]+=spin[w]*sign(0)/8.;
                sum.right[w]+=spin[w]*sign(1)/8.;
            }
            sum.connected+=sign(0)*sign(1)/8.;
        }
        if(sum.connected!=formula.connected || sum.left!=formula.left || sum.right!=formula.right ||
           sum.pair!=formula.pair || sum.mixed!=formula.mixed)
            throw std::runtime_error("four-spin port formula disagrees with explicit cluster signs");
    }
}

void measure_native_port(Report leaf,std::mt19937_64& cftp_rng,std::mt19937_64& sw_rng,
                         int blocks,int steps,std::ostream& out) {
    const auto chosen=ranked_contacts(leaf,1);
    if(chosen.empty())throw std::runtime_error("native leaf has no candidate contact");
    const auto contact=leaf.graph.edges[chosen.front()];
    const auto initial=forest_moments(leaf);
    out<<leaf.mass.size()<<','<<leaf.graph.edges.size()<<','<<contact.n;
    for(double g:initial.pair)out<<','<<g;
    leaf.graph.edges.erase(leaf.graph.edges.begin()+chosen.front());
    HeatBath sampler(leaf);
    for(int b=0;b<blocks;++b) {
        std::mt19937_64 cftp(cftp_rng()),sw(sw_rng());
        PortMoments sum;
        const size_t horizon=sampler.visit(cftp,sw,steps,[&](Set& set,const std::vector<WindowMass>& mass){
            const auto value=port_moments(set,mass,contact);
            sum.connected+=value.connected;
            for(size_t p=0;p<pairs.size();++p) {
                sum.pair[p]+=value.pair[p];
                sum.mixed[p]+=value.mixed[p];
            }
            for(int w=0;w<4;++w) {
                sum.left[w]+=value.left[w];
                sum.right[w]+=value.right[w];
            }
        });
        out<<','<<horizon<<','<<sum.connected/steps;
        for(double v:sum.pair)out<<','<<v/steps;
        for(double v:sum.mixed)out<<','<<v/steps;
        for(double v:sum.left)out<<','<<v/steps;
        for(double v:sum.right)out<<','<<v/steps;
    }
    out<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        verify_heat_bath();
        verify_reports();
        verify_port_moments();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=8)throw std::invalid_argument("seed burn observations stride blocks sweeps output");
        const auto seed=std::stoull(argv[1]);
        const int burn=std::stoi(argv[2]),kept=std::stoi(argv[3]),stride=std::stoi(argv[4]);
        const int blocks=std::stoi(argv[5]),steps=std::stoi(argv[6]);
        if(burn<0 || kept<1 || stride<1 || blocks<4 || steps<1)throw std::invalid_argument("range");
        WindowChain sample(16,seed);
        std::mt19937_64 cftp_rng(seed^0x491c6aadb9f07e12ULL),sw_rng(seed^0xa95a836890b4c5ffULL);
        std::ofstream out(argv[7]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17)<<"initial_atoms,contacts,multiplicity";
        for(const auto [i,j]:pairs)out<<",initial_g"<<i<<j;
        for(int b=0;b<blocks;++b) {
            out<<",q"<<b<<"_horizon,q"<<b<<"_r";
            for(char token:{'g','h'})for(const auto [i,j]:pairs)out<<",q"<<b<<'_'<<token<<i<<j;
            for(char port:{'x','y'})for(int w=0;w<4;++w)out<<",q"<<b<<'_'<<port<<w;
        }
        out<<'\n';
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<kept;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            sample.sweep([&](Report leaf){measure_native_port(std::move(leaf),cftp_rng,sw_rng,blocks,steps,out);},
                         true);
        }
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}

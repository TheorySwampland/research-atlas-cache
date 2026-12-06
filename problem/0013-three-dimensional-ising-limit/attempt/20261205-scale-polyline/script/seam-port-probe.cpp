// One physical chord on the exact soft two-hub forest of the four original windows.
#define main seam_cycle_probe_main
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#include "seam-cycle-probe.cpp"
#pragma clang diagnostic pop
#undef main
#include <optional>
#include <set>
#include <sstream>

namespace {
struct PortLegs {
    WindowMass x{}, y{};
    double correlation = 0.;
};

PortLegs read_port_legs(const Cactus& graph,const std::vector<WindowMass>& mass,Link contact) {
    PortLegs legs;
    for(int first:{0,2}) {
        std::vector<WindowMass> marks(mass.size());
        for(size_t v=0;v<mass.size();++v) {
            marks[v][0]=mass[v][first];
            marks[v][1]=mass[v][first+1];
        }
        marks[contact.i][2]=1.;
        marks[contact.j][3]=1.;
        const auto g=Evaluator(graph,marks).read().pair;
        legs.x[first]=g[1];
        legs.x[first+1]=g[3];
        legs.y[first]=g[2];
        legs.y[first+1]=g[4];
        legs.correlation=g[5];
    }
    return legs;
}

struct PortProbe {
    WindowMoments minus, original, plus;
    WindowMass alignment{}, left_share{};
    double c=0.,p=0.,linear=0.,quadratic=0.,orientation_cost=1.,symmetric_cost=1.;
};

PortProbe read_contact(const Cactus& graph,const std::vector<WindowMass>& mass,Link contact) {
    const auto legs=read_port_legs(graph,mass,contact);
    PortProbe out;
    out.c=legs.correlation;
    const double t=std::tanh(beta*contact.n);
    out.p=t*(1.+out.c)/(1.+t*out.c);
    Evaluator evaluator(graph,mass);
    out.minus=evaluator.read();
    evaluator.retain(0);
    out.original=evaluator.read();
    PairMoments gain;
    for(size_t k=0;k<pairs.size();++k) {
        gain[k]=(out.original.pair[k]-out.minus.pair[k])/out.p;
        out.plus.pair[k]=out.minus.pair[k]+gain[k];
    }
    out.plus.fourth=out.minus.fourth+(out.original.fourth-out.minus.fourth)/out.p;
    out.quadratic=gain[0]*gain[5]+gain[1]*gain[4]+gain[2]*gain[3];
    out.linear=out.plus.negative_fourth()-out.minus.negative_fourth()-out.quadratic;
    for(int i=0;i<4;++i) {
        const double leg_sum=legs.x[i]+legs.y[i];
        out.alignment[i]=std::max(0.,leg_sum/(1.+out.c));
        if(leg_sum<=1e-9 || 1.-out.c<=1e-12)out.left_share[i]=-1.;
        else {
            const double r=(legs.x[i]-out.c*legs.y[i])/((1.-out.c)*leg_sum);
            if(r< -5e-6 || r>1.+5e-6) {
                std::ostringstream error;
                error<<std::setprecision(17)<<"port share outside probability range: "<<r
                     <<" (a="<<legs.x[i]<<", b="<<legs.y[i]<<", c="<<out.c<<')';
                throw std::runtime_error(error.str());
            }
            out.left_share[i]=std::clamp(r,0.,1.);
        }
    }
    const auto [min,max]=std::minmax_element(out.left_share.begin(),out.left_share.end());
    if(*min>=0.) {
        const double total=std::accumulate(out.left_share.begin(),out.left_share.end(),0.);
        const double wrong_side=std::min(total-*max,3.-total+*min);
        out.orientation_cost=std::clamp((1.-out.c)*(1.-out.c)*wrong_side,0.,1.);
        double two_successes=0.;
        for(unsigned mask=0;mask<16;++mask)if(std::popcount(mask)==2) {
            double probability=1.;
            for(unsigned i=0;i<4;++i)probability*=mask&(1u<<i) ? out.left_share[i] : 1.-out.left_share[i];
            two_successes+=probability;
        }
        const double slack=1.-out.c*out.c;
        out.symmetric_cost=slack*slack*two_successes;
    }
    if(out.linear< -1e-12 || out.quadratic< -1e-12)
        throw std::runtime_error("contact moment inequality failed");
    if(out.quadratic>out.symmetric_cost*out.plus.negative_fourth()+1e-12)
        throw std::runtime_error("symmetric port charge inequality failed");
    return out;
}

std::optional<std::pair<Quotient,Link>> first_chord(const Quotient& conditional) {
    const Cactus forest(conditional,false);
    std::set<Edge> kept;
    for(const auto [i,j,n]:forest.forest)kept.emplace(i,j);
    for(const auto contact:conditional.edges) {
        if(forest.is_hub(contact.i) || forest.is_hub(contact.j) || kept.contains({contact.i,contact.j}))continue;
        Quotient soft=conditional;
        soft.edges=forest.forest;
        soft.edges.insert(soft.edges.end(),forest.leads.begin(),forest.leads.end());
        soft.edges.push_back(contact);
        return std::pair(std::move(soft),contact);
    }
    return std::nullopt;
}

WindowMoments brute_contracted(Quotient q,std::vector<WindowMass> mass,Link contact) {
    for(auto& [i,j,n]:q.edges) {
        if(i==contact.j)i=contact.i;
        if(j==contact.j)j=contact.i;
    }
    for(int k=0;k<4;++k)mass[contact.i][k]+=mass[contact.j][k];
    mass[contact.j]={};
    return brute(q.edges,mass);
}

void verify_port_probe() {
    Quotient q{};
    q.m={4,3,2,1,8,7,6,10,9,1};
    q.edges={{0,1,3},{1,2,3},{2,3,3},{1,4,3},{4,5,3},{5,6,3},
             {0,2,2},{4,6,2},{1,3,1},{0,3,1},{7,8,4},{7,2,2},{8,4,2},{7,9,1}};
    const auto selected=first_chord(q);
    if(!selected)throw std::runtime_error("verification graph lacks a chord");
    const auto& [soft,contact]=*selected;
    const Cactus graph(soft);
    if(graph.chords.size()!=1)throw std::runtime_error("verification graph lacks a unique chord");
    std::vector<WindowMass> mass(q.m.size());
    for(size_t i=0;i<mass.size();++i)for(int k=0;k<4;++k)mass[i][k]=((17*i+11*k)%53)/101.;
    const auto result=read_contact(graph,mass,contact);
    const auto expected=brute_contracted(soft,mass,contact);
    if(std::abs(result.plus.fourth-expected.fourth)>1e-10)
        throw std::runtime_error("contracted fourth moment mismatch");
    for(size_t k=0;k<pairs.size();++k)if(std::abs(result.plus.pair[k]-expected.pair[k])>1e-10)
        throw std::runtime_error("contracted pair moment mismatch");
    for(int first:{0,2}) {
        for(size_t i=0;i<mass.size();++i) {
            mass[i][0]=((17*i+11*first)%53)/101.;
            mass[i][1]=((17*i+11*(first+1))%53)/101.;
            mass[i][2]=i==size_t(contact.i) ? 1. : 0.;
            mass[i][3]=i==size_t(contact.j) ? 1. : 0.;
        }
        const auto spin=brute_contracted(soft,mass,contact);
        if(std::abs(result.alignment[first]-spin.pair[1])>1e-10 ||
                std::abs(result.alignment[first+1]-spin.pair[3])>1e-10)
            throw std::runtime_error("contracted spin leg mismatch");
    }
}

void measure_port(Report report,int side,std::mt19937_64& queries,std::mt19937_64& inner,
                  std::ostream& out) {
    int previous=0;
    for(int budget:{side*side/128,side*side/32,side*side/8}) {
        reveal_native(report,budget-previous,queries);
        previous=budget;
    }
    double variance=0.;
    auto signs=report.signs;
    for(int i=0;i<4;++i)variance+=conditional_step(report,signs,inner).variance/4.;
    out<<variance;
    const auto selected=first_chord(report.graph);
    if(!selected) {
        for(int k=0;k<15;++k)out<<",0";
        out<<'\n';
        return;
    }
    const auto& [soft,contact]=*selected;
    const Cactus graph(soft);
    if(graph.chords.size()!=1)throw std::runtime_error("probe graph lacks a unique chord");
    const auto result=read_contact(graph,report.mass,contact);
    out<<','<<contact.n<<','<<result.c<<','<<result.p<<','<<result.minus.negative_fourth()
       <<','<<result.original.negative_fourth()<<','<<result.plus.negative_fourth()
       <<','<<result.linear<<','<<result.quadratic<<','<<result.orientation_cost<<','<<result.symmetric_cost;
    for(double share:result.left_share)out<<','<<share;
    const double h_product=std::accumulate(result.alignment.begin(),result.alignment.end(),1.,std::multiplies<double>());
    out<<','<<h_product<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        verify_cactus();
        verify_reports();
        verify_port_probe();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=7)throw std::invalid_argument("side seed burn observations stride output");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const auto seed=std::stoull(argv[2]);
        if((side!=16 && side!=32) || burn<0 || kept<1 || stride<1)throw std::invalid_argument("range");
        WindowChain sample(side,seed);
        std::mt19937_64 queries(seed^0xadc6ab79d15625adULL),inner(seed^0x27d96147ac3981bdULL);
        std::ofstream out(argv[6]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17)<<"native_v,n,c,p,k_minus,k_bond,k_plus,a,C,epsilon,eta,r0,r1,r2,r3,h_product\n";
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<kept;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            sample.sweep([&](Report report){measure_port(std::move(report),side,queries,inner,out);});
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n'; return 1;}
}

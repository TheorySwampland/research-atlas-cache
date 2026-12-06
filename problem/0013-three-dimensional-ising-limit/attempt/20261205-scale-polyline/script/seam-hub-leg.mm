// Exact contribution from fourth-index tuples containing a repeated hub.
#define main seam_reference_main
#include "metal-seam-forest.mm"
#undef main

namespace {

struct LegReading {
    double variance, fourth, repeated, q1, q2, corr;
};

// Changing only the coefficients in the magnetic observable gives the first
// derivative and mixed derivative of its quadratic second moment exactly.
// Positive increments preserve the set of the largest two hubs. The edge
// order was frozen by the physical report before entering this calculation.
LegReading read_legs(Quotient& graph, int hubs, int i, int j) {
    const double a=graph.m[i], b=graph.m[j];
    const auto base=graph.evaluate(hubs);
    constexpr double increment=1.;
    graph.m[i]=a+increment;
    const double vi=graph.evaluate(hubs)[0];
    graph.m[j]=b+increment;
    const double vij=graph.evaluate(hubs)[0];
    graph.m[i]=a;
    const double vj=graph.evaluate(hubs)[0];
    graph.m[j]=b;
    const double ui=(vi-base[0]-increment*increment)/(2*increment)-a;
    const double uj=(vj-base[0]-increment*increment)/(2*increment)-b;
    const double corr=(vij-vi-vj+base[0])/(2*increment*increment);
    const auto repeat=[](double weight, double leg){
        return 2*std::pow(weight,4)+8*std::pow(weight,3)*leg+12*weight*weight*leg*leg;
    };
    const double both=12*a*a*b*b*corr*corr;
    return {base[0],base[1],repeat(a,ui)+repeat(b,uj)-both,a+ui,b+uj,corr};
}

void verify_legs() {
    Quotient g;
    g.m={.4,.3,.2,.1};g.isolated2=g.isolated4=0;
    g.edges={{0,1,4},{0,2,3},{0,3,2},{1,2,1},{1,3,1},{2,3,1}};
    for(int h : {0,2}) {
        const auto actual=read_legs(g,h,0,1);
        // H0 is the three-edge star, and H2 contains all six edges.
        std::array<double,16> probability{};
        auto sign=[](int bits,int i){return (bits&(1<<i))?1.:-1.;};
        for(int bits=0;bits<16;bits++){
            double interaction=0;
            for(size_t e=0;e<(h?6:3);e++){
                const auto link=g.edges[e];
                interaction+=beta*link.n*sign(bits,link.i)*sign(bits,link.j);
            }
            probability[bits]=std::exp(interaction);
        }
        const double z=std::accumulate(probability.begin(),probability.end(),0.);
        auto moment=[&](std::initializer_list<int> indices){
            double sum=0;
            for(int bits=0;bits<16;bits++){
                double term=probability[bits];
                for(int index:indices)term*=sign(bits,index);
                sum+=term;
            }
            return sum/z;
        };
        for(int i : {0,1}) {
            double qi=0;
            for(int j=0;j<4;j++)qi+=g.m[j]*moment({i,j});
            if(std::abs(qi-(i==0?actual.q1:actual.q2))>1e-11)
                throw std::runtime_error("pin leg enumeration");
        }
        if(std::abs(actual.corr-moment({0,1}))>1e-11)
            throw std::runtime_error("pin correlation enumeration");
        double exact=0;
        for(int a=0;a<4;a++)for(int b=0;b<4;b++)
        for(int c=0;c<4;c++)for(int d=0;d<4;d++){
            const std::array ids{a,b,c,d};
            if(std::count(ids.begin(),ids.end(),0)<2 && std::count(ids.begin(),ids.end(),1)<2)continue;
            const double k=moment({a,b})*moment({c,d})+moment({a,c})*moment({b,d})
                +moment({a,d})*moment({b,c})-moment({a,b,c,d});
            exact+=g.m[a]*g.m[b]*g.m[c]*g.m[d]*k;
        }
        if(std::abs(actual.repeated-exact)>1e-11)throw std::runtime_error("repeated-index enumeration");
    }
}

void measure_legs(Quotient graph, std::vector<int> spin, int budget,
                  std::mt19937_64& reveal, std::mt19937_64& local, std::ostream& out, bool pins) {
    int previous=0;
    for(int stage : {8,32,128,512}) {
        if(stage>budget)break;
        auto next=graph.reveal(spin,stage-previous,reveal);
        graph=std::move(next.first);
        spin=std::move(next.second);
        previous=stage;
    }
    LegReading forest{}, two{};
    double a=0,b=0;
    if(graph.m.size()>=2) {
        std::vector<int> order(graph.m.size());
        std::iota(order.begin(),order.end(),0);
        std::partial_sort(order.begin(),order.begin()+2,order.end(),[&](int a,int b){
            return std::pair(graph.m[a],a)>std::pair(graph.m[b],b);
        });
        a=graph.m[order[0]]; b=graph.m[order[1]];
        forest=read_legs(graph,0,order[0],order[1]);
        two=read_legs(graph,2,order[0],order[1]);
    } else {
        const auto m=graph.evaluate(0);
        // With at most one seam spin the two graphs, and their repeated terms, coincide.
        a=graph.m.empty()?0.:graph.m[0];
        forest=two={m[0],m[1],2*std::pow(a,4),a,0.,0.};
    }
    const double gain=two.repeated-forest.repeated;
    const double tol=1e-8*(1+std::abs(two.fourth)+std::abs(forest.fourth));
    if(gain < -tol || gain > two.fourth-forest.fourth+tol)
        throw std::runtime_error("repeated-index inequality");
    double avg=0;
    for(int i=0;i<16;i++)avg+=graph.step(spin,local);
    out<<forest.variance<<','<<forest.fourth<<','<<two.variance<<','<<two.fourth<<','
       <<forest.repeated<<','<<two.repeated<<','<<avg/16;
    if(pins)
        out<<','<<a<<','<<b<<','<<forest.q1<<','<<forest.q2
           <<','<<two.q1<<','<<two.q2<<','<<two.corr;
    out<<'\n';
}

} // namespace

int main(int argc,char** argv) {
  @autoreleasepool {
    try {
        verify_legs();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        const bool pins=argc==9 && std::string(argv[8])=="--pins";
        if(argc!=8 && !pins)throw std::invalid_argument("expected side seed burn kept stride start output [--pins]");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const auto seed=std::stoull(argv[2]);
        const std::string start=argv[6];
        const std::filesystem::path target=argv[7];
        if((side!=64&&side!=128&&side!=256)||burn<0||kept<1||stride<1||stride>64||
           uint64_t(burn)+uint64_t(kept)*stride>UINT32_MAX||(start!="random"&&start!="ordered"))
            throw std::invalid_argument("invalid protocol");
        const int budget=side*side/128;
        const double unit=std::pow(double(side),2.5);
        auto device=MTLCreateSystemDefaultDevice();
        if(!device)throw std::runtime_error("no Metal device");
        const auto partial=reserve_output(target);
        std::ofstream out(partial);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(16)<<"v0,k0,v2,k2,f0,f2,t16";
        if(pins)out<<",a,b,q0_1,q0_2,q2_1,q2_2,c";
        out<<'\n';
        metal_fk::GPU gpu(device,side,beta,seed,true);
        std::mt19937_64 init(seed^0xcafaa74813a647d9ULL);
        auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
        for(int i=0;i<side*side*side;i++)signs[i]=start=="ordered"?1u:uint8_t(init()>>63);
        Chain reader(side,seed^0x6039a580d64f0035ULL,1);
        std::mt19937_64 reveal(seed^0xadc6ab79d15625adULL), local(seed^0x27d96147ac3981bdULL);
        for(int s=0;s<burn;s+=8)@autoreleasepool{gpu.sweeps(std::min(8,burn-s));}
        for(int j=0;j<kept;j++)@autoreleasepool{
            gpu.sweeps(stride);
            reader.observe_spins(signs,[&](const auto& parts,const auto& seam,double s2,double s4,const auto& outer){
                measure_legs(Quotient(parts,seam,s2,s4,unit),outer,budget,reveal,local,out,pins);
            });
            out.flush();
        }
        out.close();
        std::filesystem::create_hard_link(partial,target);
        std::filesystem::remove(partial);
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
  }
  return 0;
}

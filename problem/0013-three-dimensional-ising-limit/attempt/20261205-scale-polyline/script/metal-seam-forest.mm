#include "metal-fk-kernel.h"
#define SEAM_FOREST_LIBRARY
#include "seam-forest.cpp"
#include <cerrno>
#include <fcntl.h>
#include <filesystem>
#include <system_error>
#include <unistd.h>
#include <sstream>

namespace {
using Clock = std::chrono::steady_clock;

double elapsed(Clock::time_point start) {
    return std::chrono::duration<double>(Clock::now()-start).count();
}

void check_observation_bridge() {
    verify();
    constexpr int side=8;
    constexpr uint64_t seed=1973204;
    Chain original(side,seed,1), reader(side,seed,1);
    std::mt19937_64 init(seed);
    std::vector<uint8_t> initial(side*side*side);
    for(auto& s : initial)s=uint8_t(init()>>63);
    auto observe=[](Chain& chain, const uint8_t* signs) {
        std::ostringstream out;
        out<<std::setprecision(17);
        std::mt19937_64 reveal_rng(116), local(719);
        auto visit=[&](const auto& parts,const auto& seam,double s2,double s4,const auto& outer) {
            measure_reveal(Quotient(parts,seam,s2,s4,16.),outer,reveal_rng,local,out);
        };
        if(signs)chain.observe_spins(signs,visit);
        else chain.sweep(nullptr,visit);
        return out.str();
    };
    if(observe(original,nullptr)!=observe(reader,initial.data()))throw std::runtime_error("observation bridge mismatch");
}

// Match the 53-bit draws and the cluster-wide sign for every site. Deliberately
// put one threshold at a sampled leading word to exercise the 21-bit tiebreak.
void check_native_kernel(id<MTLDevice> device) {
    constexpr int side=8, area=side*side, n=area*side;
    for(uint64_t seed : {429496730012345ull, 9831045236708794217ull}) {
        metal_fk::GPU gpu(device,side,beta,seed,true);
        const uint32_t lo=uint32_t(seed), hi=uint32_t(seed>>32);
        std::mt19937_64 rng(seed);
        std::vector<uint8_t> old(n);
        for(auto& s:old)s=uint8_t(rng()>>63);
        old[0]=old[area];
        for(int test=0;test<3;test++) {
            std::memcpy(gpu.spin.contents,old.data(),n);
            const uint32_t step=gpu.p.step+1;
            if(test) {
                gpu.p.cut=metal_fk::philox(0,step,0,lo,hi)[0];
                const uint32_t tail=metal_fk::philox(0,step,1,lo,hi)[0]>>11;
                gpu.p.tail=tail+(test==2);
            }
            gpu.sweeps(1);
            auto* edges=static_cast<const uint8_t*>(gpu.edge.contents);
            auto* signs=static_cast<const uint8_t*>(gpu.spin.contents);
            Set set(n);
            for(int i=0;i<n;i++) {
                const auto u=metal_fk::philox(i,step,0,lo,hi);
                const auto low=metal_fk::philox(i,step,1,lo,hi);
                uint32_t mask=0;
                const int neighbor[]={i+area,i+side,i+1};
                const bool inside[]={i+area<n,i/side%side+1<side,i%side+1<side};
                const uint64_t cutoff=(uint64_t(gpu.p.cut)<<21)+gpu.p.tail;
                for(int k=0;k<3;k++) {
                    uint64_t draw=(uint64_t(u[k])<<21)+(low[k]>>11);
                    if(inside[k] && old[i]==old[neighbor[k]] && draw<cutoff) {
                        mask|=1u<<k;
                        set.link(i,neighbor[k]);
                    }
                }
                if(edges[i]!=mask)throw std::runtime_error("seeded 53-bit mask mismatch");
            }
            std::vector<int> canonical(n,n);
            for(int i=0;i<n;i++)canonical[set.find(i)]=std::min(canonical[set.find(i)],i);
            for(int i=0;i<n;i++) {
                const int root=canonical[set.find(i)];
                if(signs[i]!=(metal_fk::philox(root,step,0,lo,hi)[3]>>31))
                    throw std::runtime_error("seeded recoloring mismatch");
            }
        }
    }
}

std::filesystem::path reserve_output(const std::filesystem::path& output) {
    if(std::filesystem::exists(output))throw std::runtime_error("output already exists");
    const std::filesystem::path partial=output.string()+".partial";
    const int fd=open(partial.c_str(),O_WRONLY|O_CREAT|O_EXCL,0666);
    if(fd<0)throw std::system_error(errno,std::generic_category(),"reserve "+partial.string());
    if(close(fd)<0)throw std::system_error(errno,std::generic_category(),"close "+partial.string());
    if(std::filesystem::exists(output)) {
        std::filesystem::remove(partial);
        throw std::runtime_error("output already exists");
    }
    return partial;
}

void run(id<MTLDevice> device,int side,uint64_t seed,int burn,int kept,int stride,double unit,
         bool ordered,const std::filesystem::path& output,int final_stage) {
    const auto partial=reserve_output(output);
    metal_fk::GPU gpu(device,side,beta,seed,true);
    const int n=side*side*side;
    auto* native_spin=static_cast<uint8_t*>(gpu.spin.contents);
    std::mt19937_64 init(seed^0xcafaa74813a647d9ULL);
    for(int i=0;i<n;i++)native_spin[i]=ordered ? 1u : uint8_t(init()>>63);
    Chain reader(side,seed^0x6039a580d64f0035ULL,1);
    std::mt19937_64 reveal_rng(seed^0xadc6ab79d15625adULL), local(seed^0x27d96147ac3981bdULL);
    std::ofstream out(partial,std::ios::app);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out<<std::setprecision(16)<<"stage,v0,k0,v2,k2,v4,k4,t1,t4,t16\n";

    std::cerr<<std::setprecision(8)<<"device="<<device.name.UTF8String<<" side="<<side<<" seed="<<seed
             <<" burn="<<burn<<" kept="<<kept<<" stride="<<stride<<" unit="<<unit
             <<" final_stage="<<final_stage<<" start="<<(ordered?"ordered":"random")<<"\n";
    const auto clock=Clock::now();
    for(int s=0;s<burn;s+=8)@autoreleasepool{gpu.sweeps(std::min(8,burn-s));}
    const double warm=elapsed(clock);
    std::cerr<<"warm_s="<<warm<<"\n";
    double native_s=0, child_s=0, forest_s=0;
    for(int report=1;report<=kept;report++)@autoreleasepool{
        const auto before=Clock::now();
        gpu.sweeps(stride);
        native_s+=elapsed(before);
        const auto child=Clock::now();
        reader.observe_spins(native_spin,[&](const auto& parts,const auto& seam,double s2,double s4,const auto& outer) {
            child_s+=elapsed(child);
            const auto forest=Clock::now();
            measure_reveal(Quotient(parts,seam,s2,s4,unit),outer,reveal_rng,local,out,final_stage);
            forest_s+=elapsed(forest);
        });
        out.flush();
        if(report==1 || report%8==0 || report==kept)
            std::cerr<<"reports="<<report<<" native_s="<<native_s<<" child_s="<<child_s
                     <<" forest_s="<<forest_s<<" wall_s="<<elapsed(clock)<<"\n";
    }
    out.close();
    // Publish only to a fresh name; a completed file is never replaced.
    std::filesystem::create_hard_link(partial,output);
    std::filesystem::remove(partial);
}
}
int main(int argc,char** argv){
    @autoreleasepool{
        try{
            check_observation_bridge();
            if(argc==2 && std::string(argv[1])=="--verify")return 0;
            if(argc==2 && std::string(argv[1])=="--verify-metal"){
                auto device=MTLCreateSystemDefaultDevice();
                if(!device)throw std::runtime_error("no Metal device");
                check_native_kernel(device);
                std::cerr<<"seeded 53-bit masks, recoloring, reference reports verified\n";
                return 0;
            }
            if(argc!=9 && argc!=10)throw std::invalid_argument("side seed burn kept stride unit random|ordered output [128|512]");
            const int final_stage=argc==10 ? std::stoi(argv[9]) : 128;
            int side=std::stoi(argv[1]), burn=std::stoi(argv[3]), kept=std::stoi(argv[4]), stride=std::stoi(argv[5]);
            auto seed=std::stoull(argv[2]);
            const double unit=std::stod(argv[6]);
            const std::string start=argv[7];
            if((final_stage!=128 && final_stage!=512) || side<4 || side>256 || side%2 || burn<0 || kept<1 || stride<1 || stride>64 ||
               !(unit>0 && std::isfinite(unit)) || (start!="random" && start!="ordered") ||
               uint64_t(burn)+uint64_t(kept)*stride>UINT32_MAX)throw std::invalid_argument("invalid parameter range");
            auto device=MTLCreateSystemDefaultDevice();
            if(!device)throw std::runtime_error("no Metal device");
            run(device,side,seed,burn,kept,stride,unit,start=="ordered",argv[8],final_stage);
        }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
    }
    return 0;
}

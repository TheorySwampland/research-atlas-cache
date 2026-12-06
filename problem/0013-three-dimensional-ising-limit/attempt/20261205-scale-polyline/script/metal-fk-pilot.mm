// clang++ -std=c++20 -O3 -fobjc-arc -framework Metal -framework Foundation
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>

#define FK_PARENT_PRUNE_LIBRARY
#include "fk-parent-prune.cpp"
#include <cstring>
#include <iomanip>
#include <numeric>
#include <sstream>

namespace {
using Clock=std::chrono::steady_clock;
constexpr uint32_t key0=0x9c6ef372, key1=0xa53c49e7;

const char* kernels=R"MSL(
#include <metal_stdlib>
using namespace metal;
struct Param {uint l, n, step, cut;};

uint4 philox(uint i, uint step) {
    uint4 x=uint4(i,step,0,0);
    uint2 key=uint2(0x9c6ef372,0xa53c49e7);
    for(uint r=0;r<10;r++){
        const uint a=0xd2511f53u,b=0xcd9e8d57u;
        x=uint4(mulhi(b,x.z)^x.y^key.x,b*x.z,mulhi(a,x.x)^x.w^key.y,a*x.x);
        key+=uint2(0x9e3779b9,0xbb67ae85);
    }
    return x;
}
kernel void draw(device uchar* spin [[buffer(0)]], device uchar* edges [[buffer(1)]],
                 device uchar* choice [[buffer(2)]], constant Param& p [[buffer(3)]],
                 uint i [[thread_position_in_grid]]){
    uint4 u=philox(i,p.step);
    uint l=p.l,a=l*l,m=0;
    if(i+a<p.n && spin[i]==spin[i+a] && u.x<p.cut)m|=1;
    if((i/l)%l+1<l && spin[i]==spin[i+l] && u.y<p.cut)m|=2;
    if(i%l+1<l && spin[i]==spin[i+1] && u.z<p.cut)m|=4;
    edges[i]=uchar(m);choice[i]=uchar(u.w>>31);
}
kernel void initialize(device uchar* edges [[buffer(0)]],device atomic_uint* tree [[buffer(1)]],
                       device atomic_uint* counts [[buffer(2)]],constant Param& p [[buffer(3)]],
                       uint i [[thread_position_in_grid]]){
    uint l=p.l,a=l*l,v=i;
    if(i>=a && (edges[i-a]&1))v=i-a;
    else if(i>=l && (edges[i-l]&2))v=i-l;
    else if(i>0 && (edges[i-1]&4))v=i-1;
    atomic_store_explicit(tree+i,v,memory_order_relaxed);
    atomic_store_explicit(counts+i,0u,memory_order_relaxed);
}
inline uint root(device atomic_uint* tree,uint i){
    while(true){
        uint j=atomic_load_explicit(tree+i,memory_order_relaxed);
        if(i==j)return i;
        uint k=atomic_load_explicit(tree+j,memory_order_relaxed);
        if(j!=k){atomic_fetch_min_explicit(tree+i,k,memory_order_relaxed);}
        i=k;
    }
}
inline void connect(device atomic_uint* tree,uint i,uint j){
    while(true){
        i=root(tree,i);j=root(tree,j);
        if(i==j)return;
        uint hi=max(i,j);uint lo=min(i,j);
        uint expected=hi;
        if(atomic_compare_exchange_weak_explicit(tree+hi,&expected,lo,memory_order_relaxed,memory_order_relaxed))return;
    }
}
kernel void merge_edges(device uchar* edges [[buffer(0)]],device atomic_uint* tree [[buffer(1)]],
                    constant Param& p [[buffer(2)]],uint i [[thread_position_in_grid]]){
    // The first negative edge at this vertex is already part of the initial forest.
    uint l=p.l,a=l*l;bool attached=false;
    if(i>=a && (edges[i-a]&1))attached=true;
    if(i>=l && (edges[i-l]&2)){if(attached)connect(tree,i,i-l);attached=true;}
    if(i>0 && (edges[i-1]&4) && attached)connect(tree,i,i-1);
}
kernel void labels(device atomic_uint* tree [[buffer(0)]],device atomic_uint* counts [[buffer(1)]],
                   device uint* label [[buffer(2)]],uint i [[thread_position_in_grid]]){
    uint r=root(tree,i);label[i]=r;atomic_fetch_add_explicit(counts+r,1u,memory_order_relaxed);
}
kernel void recolor(device atomic_uint* tree [[buffer(0)]],device uchar* choice [[buffer(1)]],
                    device uchar* spin [[buffer(2)]],uint i [[thread_position_in_grid]]){
    spin[i]=choice[root(tree,i)];
}
)MSL";

struct Param {uint32_t l,n,step,cut;};
struct Timing {double wall=0, device=0;};
using Buffer=id<MTLBuffer>;
class GPU {
    id<MTLDevice> d_;id<MTLCommandQueue> queue_;
    id<MTLComputePipelineState> draw_,init_,merge_,labels_,color_;
    id<MTLComputePipelineState> pipe(id<MTLLibrary> lib,NSString* name){
        NSError* err=nil;
        auto state=[d_ newComputePipelineStateWithFunction:[lib newFunctionWithName:name] error:&err];
        if(!state)throw std::runtime_error(err.localizedDescription.UTF8String);
        return state;
    }
    void launch(id<MTLCommandBuffer> cmd,id<MTLComputePipelineState> state,
                std::initializer_list<Buffer> bufs,bool params){
        auto enc=[cmd computeCommandEncoder];[enc setComputePipelineState:state];
        NSUInteger k=0;for(auto b:bufs){[enc setBuffer:b offset:0 atIndex:k++];}
        if(params)[enc setBytes:&p length:sizeof(p) atIndex:k];
        [enc dispatchThreads:MTLSizeMake(p.n,1,1) threadsPerThreadgroup:MTLSizeMake(256,1,1)];
        [enc endEncoding];
    }
    void bonds_to_tree(id<MTLCommandBuffer> cmd){
        launch(cmd,init_,{edge,tree,counts},true);
        launch(cmd,merge_,{edge,tree},true);
    }
    Timing finish(id<MTLCommandBuffer> cmd,Clock::time_point start){
        [cmd commit];[cmd waitUntilCompleted];
        if(cmd.status!=MTLCommandBufferStatusCompleted)throw std::runtime_error(cmd.error.localizedDescription.UTF8String);
        return {std::chrono::duration<double,std::milli>(Clock::now()-start).count(),1000*(cmd.GPUEndTime-cmd.GPUStartTime)};
    }
public:
    Buffer edge,tree,counts,label,spin,choice;
    Param p{};
    GPU(id<MTLDevice> device,unsigned int l):d_(device){
        queue_=[d_ newCommandQueue];NSError* err=nil;
        auto lib=[d_ newLibraryWithSource:[NSString stringWithUTF8String:kernels] options:nil error:&err];
        if(!lib)throw std::runtime_error(err.localizedDescription.UTF8String);
        draw_=pipe(lib,@"draw");init_=pipe(lib,@"initialize");merge_=pipe(lib,@"merge_edges");
        labels_=pipe(lib,@"labels");color_=pipe(lib,@"recolor");
        p={l,l*l*l,0,uint32_t(-std::expm1(-2*beta)*4294967296.)};
        auto alloc=[&](size_t bytes){return [d_ newBufferWithLength:bytes options:MTLResourceStorageModeShared];};
        spin=alloc(p.n);choice=alloc(p.n);edge=alloc(p.n);tree=alloc(4ull*p.n);
        counts=alloc(4ull*p.n);label=alloc(4ull*p.n);
    }
    Timing partition(const std::vector<uint8_t>& input){
        auto start=Clock::now();std::memcpy(edge.contents,input.data(),p.n);
        auto cmd=[queue_ commandBuffer];bonds_to_tree(cmd);launch(cmd,labels_,{tree,counts,label},false);
        return finish(cmd,start);
    }
    Timing sweeps(unsigned int steps){
        auto start=Clock::now();auto cmd=[queue_ commandBuffer];
        for(unsigned int k=0;k<steps;k++){
            ++p.step;launch(cmd,draw_,{spin,edge,choice},true);bonds_to_tree(cmd);launch(cmd,color_,{tree,choice,spin},false);
        }
        return finish(cmd,start);
    }
};
void cpu_bonds(Forest& f,const std::vector<uint8_t>& m,int l){
    int a=l*l;f.reset();
    for(int i=0;i<int(m.size());i++){
        if(m[i]&1)f.join(i,i+a);
        if(m[i]&2)f.join(i,i+l);
        if(m[i]&4)f.join(i,i+1);
    }
}
std::array<uint32_t,4> philox(uint32_t i,uint32_t step){
    std::array<uint32_t,4> x{i,step,0,0};uint32_t k0=key0,k1=key1;
    for(int r=0;r<10;r++){
        uint64_t a=uint64_t(0xd2511f53u)*x[0],b=uint64_t(0xcd9e8d57u)*x[2];
        x={uint32_t(b>>32)^x[1]^k0,uint32_t(b),uint32_t(a>>32)^x[3]^k1,uint32_t(a)};
        k0+=0x9e3779b9u;k1+=0xbb67ae85u;
    }
    return x;
}
void check_mask(GPU& g,const std::vector<uint8_t>& old,const std::vector<uint8_t>& mask){
    auto p=g.p;
    for(unsigned i=0;i<p.n;i++){
        auto u=philox(i,p.step);unsigned l=p.l,a=l*l,m=0;
        if(i+a<p.n && old[i]==old[i+a] && u[0]<p.cut)m|=1;
        if(i/l%l+1<l && old[i]==old[i+l] && u[1]<p.cut)m|=2;
        if(i%l+1<l && old[i]==old[i+1] && u[2]<p.cut)m|=4;
        if(m!=mask[i])throw std::runtime_error("edge mismatch");
    }
}
double middle(std::vector<double> x){std::sort(x.begin(),x.end());return x[x.size()/2];}
void test(id<MTLDevice> d,int l,std::ostream& out){
    GPU g(d,l);int n=l*l*l;Forest cpu(n);
    std::mt19937_64 rng(190771+l);
    auto sp=static_cast<uint8_t*>(g.spin.contents);
    for(int i=0;i<n;i++)sp[i]=uint8_t(rng()>>63);
    std::vector<int> cl(n),map(n);
    std::vector<double> ctime,gtime,gdevice,csw,gsw;
    int frames=9,swbatch=4;
    for(int j=0;j<16;j++)@autoreleasepool{g.sweeps(8);}
    // Precompile/warm the additional label export pipeline once.
    std::vector<uint8_t> mask(n);std::memcpy(mask.data(),g.edge.contents,n);g.partition(mask);
    uint64_t checksum=0;
    for(int j=0;j<frames;j++)@autoreleasepool{
        auto t=g.sweeps(swbatch);gsw.push_back(t.wall/swbatch);
        std::vector<uint8_t> old(sp,sp+n);g.sweeps(1);
        std::memcpy(mask.data(),g.edge.contents,n);
        check_mask(g,old,mask);
        auto u=g.partition(mask);gtime.push_back(u.wall);gdevice.push_back(u.device);
        auto start=Clock::now();cpu_bonds(cpu,mask,l);
        for(int i=0;i<n;i++)cl[i]=cpu.root(i);
        ctime.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count());
        auto gl=static_cast<uint32_t*>(g.label.contents),cnt=static_cast<uint32_t*>(g.counts.contents);
        auto choice=static_cast<uint8_t*>(g.choice.contents);
        std::fill(map.begin(),map.end(),n);
        for(int i=0;i<n;i++)map[cl[i]]=std::min(map[cl[i]],i);
        for(int i=0;i<n;i++){
            if(gl[i]!=uint32_t(map[cl[i]]) || cnt[gl[i]]!=unsigned(cpu.mass(cl[i])) || sp[i]!=choice[gl[i]])
                throw std::runtime_error("partition/mass/recolor mismatch");
            if(choice[i]!=(philox(i,g.p.step)[3]>>31))throw std::runtime_error("color RNG mismatch");
        }
        for(int i=0;i<n;i++)if(cpu.is_root(i))checksum+=uint64_t(cpu.mass(i))*cpu.mass(i);
    }
    // Benchmark CPU native SW on an independent physical replica. This is the
    // production sampler's native-only update, with identical boundary and beta.
    Chain native(l,80421+l,true,true);
    int cpu_warm=l>=128?128:256;
    for(int i=0;i<cpu_warm;i++)native.sweep();
    for(int j=0;j<frames;j++){
        auto start=Clock::now();
        for(int k=0;k<swbatch;k++)native.sweep();
        csw.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count()/swbatch);
    }
    auto row=[&](const char* mode,const std::vector<double>& ct,const std::vector<double>& gt,bool label_mode=false){
        out<<l<<","<<mode<<","<<ct.size()<<","<<middle(ct)<<","<<middle(gt)<<","<<middle(ct)/middle(gt)
           <<","<<*std::min_element(ct.begin(),ct.end())<<","<<*std::max_element(ct.begin(),ct.end())
           <<","<<*std::min_element(gt.begin(),gt.end())<<","<<*std::max_element(gt.begin(),gt.end())
           <<","<<checksum<<","<<n*int64_t(frames)<<",";
        if(label_mode)out<<middle(gdevice);
        out<<"\n";
    };
    row("fixed_mask_components_and_masses",ctime,gtime,true);row("native_SW_update",csw,gsw);
    // GPU emits the true open-edge mask. The CPU applies the same adaptive
    // ranking and merges as the original sampler, including native/edited records.
    Chain reader(l,16703+l,true,true);std::ostringstream direct,replay;
    native.capture(mask,direct);reader.read_mask(mask.data(),replay);
    if(direct.str()!=replay.str())throw std::runtime_error("CPU capture/replay record mismatch");
    std::vector<double> full_cpu,hybrid;
    for(int j=0;j<frames;j++)@autoreleasepool{
        std::ostringstream cpu_out,gpu_out;
        auto start=Clock::now();
        native.sweep(&cpu_out);
        full_cpu.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count());
        std::vector<uint8_t> old(sp,sp+n);
        start=Clock::now();g.sweeps(1);
        reader.read_mask(static_cast<const uint8_t*>(g.edge.contents),gpu_out);
        hybrid.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count());
        if(j==0){
            std::memcpy(mask.data(),g.edge.contents,n);check_mask(g,old,mask);
            std::ostringstream oracle;reader.read_mask(mask.data(),oracle);
            if(oracle.str()!=gpu_out.str())throw std::runtime_error("GPU mask replay mismatch");
        }
    }
    row("native_P75_P90_record",full_cpu,hybrid);
    if(l==128){
        std::vector<double> cpu_stride8,hybrid_stride8;
        for(int j=0;j<5;j++)@autoreleasepool{
            std::ostringstream cpu_out,gpu_out;
            auto start=Clock::now();
            for(int k=0;k<7;k++)native.sweep();
            native.sweep(&cpu_out);
            cpu_stride8.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count());
            start=Clock::now();g.sweeps(8);
            reader.read_mask(static_cast<const uint8_t*>(g.edge.contents),gpu_out);
            hybrid_stride8.push_back(std::chrono::duration<double,std::milli>(Clock::now()-start).count());
        }
        row("eight_SW_steps_one_P75_P90_record",cpu_stride8,hybrid_stride8);
    }
    out.flush();
    std::cerr<<"L="<<l<<" verified "<<frames<<" FK masks; label CPU/GPU "<<middle(ctime)<<"/"<<middle(gtime)
             <<" ms, native SW CPU/GPU "<<middle(csw)<<"/"<<middle(gsw)
             <<" ms, full P75/P90 CPU/hybrid "<<middle(full_cpu)<<"/"<<middle(hybrid)<<" ms\n";
}
}
int main(int argc,char**argv){
    @autoreleasepool{
        try{
            if(argc!=2)throw std::runtime_error("expected output CSV path");
            auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
            std::ofstream out(argv[1]);out.exceptions(std::ios::failbit|std::ios::badbit);
            out<<std::setprecision(8)<<"side,mode,frames,cpu_median_ms,gpu_median_ms,cpu_over_gpu,cpu_min_ms,cpu_max_ms,gpu_min_ms,gpu_max_ms,partition_mass_squares_checksum,sites_checked,label_gpu_device_median_ms\n";
            std::cerr<<"GPU "<<device.name.UTF8String<<"\n";
            for(int l:{32,64,128})@autoreleasepool{test(device,l,out);}
        }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
    }
    return 0;
}

#pragma once
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <initializer_list>
#include <stdexcept>
#include <vector>

namespace metal_fk {
using Clock=std::chrono::steady_clock;
constexpr uint32_t key0=0x9c6ef372, key1=0xa53c49e7;

const char* kernels=R"MSL(
#include <metal_stdlib>
using namespace metal;
struct Param {uint l, n, step, cut, key_lo, key_hi, tail;};

uint4 philox(uint i, uint step, uint domain, uint2 key) {
    uint4 x=uint4(i,step,domain,0);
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
    uint2 key=uint2(p.key_lo,p.key_hi);
    uint4 u=philox(i,p.step,0u,key);
    bool3 open = u.xyz < uint3(p.cut);
    if (p.tail && any(u.xyz == uint3(p.cut))) {
        uint3 extra=philox(i,p.step,1u,key).xyz >> 11;
        open |= (u.xyz == uint3(p.cut)) & (extra < uint3(p.tail));
    }
    uint l=p.l,a=l*l,m=0;
    if(i+a<p.n && spin[i]==spin[i+a] && open.x)m|=1;
    if((i/l)%l+1<l && spin[i]==spin[i+l] && open.y)m|=2;
    if(i%l+1<l && spin[i]==spin[i+1] && open.z)m|=4;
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

struct Param {uint32_t l,n,step,cut,key_lo,key_hi,tail;};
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
    GPU(id<MTLDevice> device,unsigned int l,double beta,uint64_t key,bool full_precision):d_(device){
        queue_=[d_ newCommandQueue];NSError* err=nil;
        auto lib=[d_ newLibraryWithSource:[NSString stringWithUTF8String:kernels] options:nil error:&err];
        if(!lib)throw std::runtime_error(err.localizedDescription.UTF8String);
        draw_=pipe(lib,@"draw");init_=pipe(lib,@"initialize");merge_=pipe(lib,@"merge_edges");
        labels_=pipe(lib,@"labels");color_=pipe(lib,@"recolor");
        const uint64_t cutoff=uint64_t(-std::expm1(-2*beta)*0x1p53);
        p={l,l*l*l,0,uint32_t(cutoff>>21),uint32_t(key),uint32_t(key>>32),
           full_precision ? uint32_t(cutoff & 0x1fffff) : 0u};
        auto alloc=[&](size_t bytes){
            Buffer buf=[d_ newBufferWithLength:bytes options:MTLResourceStorageModeShared];
            if(!buf)throw std::runtime_error("Metal buffer allocation failed");
            return buf;
        };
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
std::array<uint32_t,4> philox(uint32_t i,uint32_t step,uint32_t domain=0,
                              uint32_t k0=key0,uint32_t k1=key1){
    std::array<uint32_t,4> x{i,step,domain,0};
    for(int r=0;r<10;r++){
        uint64_t a=uint64_t(0xd2511f53u)*x[0],b=uint64_t(0xcd9e8d57u)*x[2];
        x={uint32_t(b>>32)^x[1]^k0,uint32_t(b),uint32_t(a>>32)^x[3]^k1,uint32_t(a)};
        k0+=0x9e3779b9u;k1+=0xbb67ae85u;
    }
    return x;
}
}  // namespace metal_fk

// clang++ -std=c++20 -O3 -fobjc-arc -framework Metal -framework Foundation
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>

#define FK_PARENT_PRUNE_LIBRARY
#include "fk-parent-prune.cpp"
#include <cstring>
#include <iomanip>
#include <numeric>
#include <sstream>

#include "metal-fk-kernel.h"

namespace {
using namespace metal_fk;
void cpu_bonds(Forest& f,const std::vector<uint8_t>& m,int l){
    int a=l*l;f.reset();
    for(int i=0;i<int(m.size());i++){
        if(m[i]&1)f.join(i,i+a);
        if(m[i]&2)f.join(i,i+l);
        if(m[i]&4)f.join(i,i+1);
    }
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
    GPU g(d,l,beta,(uint64_t(key1)<<32)|key0,false);int n=l*l*l;Forest cpu(n);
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

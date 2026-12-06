#include "metal-fk-kernel.h"
#define SEAM_GRID_MODE_LIBRARY
#include "seam-grid-mode.cpp"
#include <filesystem>

namespace {
struct Shape { int l,n; };
struct PartitionView {
    const uint32_t* tree;
    uint32_t* labels;
    uint32_t* counts;
    PartitionView(metal_fk::GPU& gpu,int n):
        tree(static_cast<const uint32_t*>(gpu.tree.contents)),
        labels(static_cast<uint32_t*>(gpu.label.contents)),counts(static_cast<uint32_t*>(gpu.counts.contents)){
        std::fill_n(counts,n,0u);
        for(uint32_t i=0;i<uint32_t(n);i++){
            const auto parent=tree[i];
            if(parent>i)throw std::runtime_error("unordered Metal parent");
            labels[i]=parent==i?i:labels[parent];
            ++counts[labels[i]];
        }
    }
    int root(int i){return int(labels[i]);}
    bool is_root(int i){return tree[i]==uint32_t(i);}
    int mass(int i){return int(counts[i]);}
};
struct Lookup {
    double unit;
    std::vector<double> common;
    explicit Lookup(double u):unit(u),common(65536){
        for(size_t i=0;i<common.size();i++)common[i]=std::cos(i/u);
    }
    double operator[](int i) const { return size_t(i)<common.size()?common[i]:std::cos(i/unit); }
};

void verify_gpu(metal_fk::GPU& gpu){
    constexpr int l=8;
    Layout grid(l);
    std::mt19937_64 rng(23314);
    auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
    for(int i=0;i<grid.n;i++)signs[i]=rng()>>63;
    for(int k=0;k<12;k++){
        gpu.sweeps(1);
        PartitionView view(gpu,grid.n);
        const auto* mask=static_cast<const uint8_t*>(gpu.edge.contents);
        Forest reference(grid.n);reference.reset();
        for(auto e:grid.all){
            const int index=NativeGrid::index(grid,e),d=index%3;
            if(mask[index/3] & (1u<<d))reference.join(e.a,e.b);
        }
        Lookup cosine(13.2);
        const auto exact=measure(grid,reference,cosine),got=measure(grid,view,cosine);
        if(exact.second!=got.second || std::abs(exact.mixed_fourth-got.mixed_fourth)>1e-6 ||
           std::abs(exact.joint-got.joint)>1e-10)throw std::runtime_error("Metal/CPU root mismatch");
    }
}

void run(id<MTLDevice> device,int side,uint64_t seed,int burn,int kept,int stride,double unit,
         bool ordered,const std::filesystem::path& path){
    if(std::filesystem::exists(path))throw std::runtime_error("output exists");
    Shape grid{side,side*side*side};
    metal_fk::GPU gpu(device,side,beta,seed,true);
    auto* signs=static_cast<uint8_t*>(gpu.spin.contents);
    std::mt19937_64 rng(seed^0x6ab027e32dd661f5ULL);
    for(int i=0;i<grid.n;i++)signs[i]=ordered?1:(rng()>>63);
    for(int j=0;j<burn;j+=8)@autoreleasepool{gpu.sweeps(std::min(8,burn-j));}
    Lookup cosine(unit);
    std::ofstream out(path);out.exceptions(std::ios::badbit|std::ios::failbit);
    out<<"native_s,native_d,native_sd,native_v,native_odd2,native_mixed4\n"<<std::setprecision(16);
    for(int j=0;j<kept;j++)@autoreleasepool{
        gpu.sweeps(stride);PartitionView parts(gpu,grid.n);
        auto row=measure(grid,parts,cosine);
        out<<row.total<<','<<row.difference<<','<<row.joint<<','<<row.second/(unit*unit)<<','
           <<row.odd_second/(unit*unit)<<','<<row.mixed_fourth/std::pow(unit,4)<<'\n';
        out.flush();
    }
}
}
int main(int argc,char** argv){
    @autoreleasepool {try{
        verify();
        auto device=MTLCreateSystemDefaultDevice();if(!device)throw std::runtime_error("no Metal device");
        if(argc==2 && std::string(argv[1])=="--verify"){metal_fk::GPU gpu(device,8,beta,22021,true);verify_gpu(gpu);return 0;}
        if(argc!=9)throw std::invalid_argument("expected side seed burn kept stride unit start output");
        const int l=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const double unit=std::stod(argv[6]);
        const std::string start=argv[7];
        if((l!=128&&l!=256)||burn<0||kept<1||stride<1||stride>64||!std::isfinite(unit)||unit<=0 ||
           (start!="ordered"&&start!="random"))throw std::invalid_argument("invalid run");
        run(device,l,std::stoull(argv[2]),burn,kept,stride,unit,start=="ordered",argv[8]);
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
    return 0;
}

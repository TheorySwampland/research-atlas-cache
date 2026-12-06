#define INTERIOR_WINDOW_SAMPLER_LIBRARY
#include "interior-window-sampler.cpp"

#include <chrono>
#include <sys/resource.h>

namespace {

using Clock = std::chrono::steady_clock;

double elapsed(Clock::time_point from, Clock::time_point to) {
    return std::chrono::duration<double>(to-from).count();
}

long long peak_resident_bytes() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF,&usage)!=0) throw std::runtime_error("getrusage failed");
#ifdef __APPLE__
    return usage.ru_maxrss;
#else
    return 1024LL*usage.ru_maxrss;
#endif
}

int image_site(int site,int host,bool periodic,const std::array<int,3>& action) {
    std::array xyz{site/(host*host),(site/host)%host,site%host};
    for (int k=0;k<3;++k) {
        if (periodic) xyz[k]=(xyz[k]+action[k])%host;
        else if (action[k]) xyz[k]=host-1-xyz[k];
    }
    return (xyz[0]*host+xyz[1])*host+xyz[2];
}

std::vector<Windows> images(int host,int scale,bool periodic) {
    const Windows original(host,scale);
    std::vector<Windows> result;
    const int count=periodic?4:2;
    const int step=periodic?host/4:1;
    for (int x=0;x<count;++x) {
        for (int y=0;y<count;++y) {
            for (int z=0;z<count;++z) {
                if (x==0 && y==0 && z==0) continue;
                auto moved=original;
                for (auto& window:moved.sites) {
                    for (auto& entry:window) entry.first=image_site(entry.first,host,periodic,{x*step,y*step,z*step});
                }
                result.push_back(std::move(moved));
            }
        }
    }
    return result;
}

void accumulate(Moments& total,const Moments& draw,double factor=1.) {
    for (std::size_t i=0;i<total.size();++i) total[i]+=factor*draw[i];
}

void check() {
    self_test();
    for (int host:{96,128}) {
        if (images(host,host/8,false).size()!=7 || images(host,host/8,true).size()!=63) {
            throw std::runtime_error("symmetry image count mismatch");
        }
    }
}

} // namespace

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string_view(argv[1])=="--self-test") {
            check();
            return 0;
        }
        if (argc!=8 && argc!=9) throw std::runtime_error("expected host target boundary beta seed burn kept [--benchmark]");
        const int host=std::stoi(argv[1]),scale=std::stoi(argv[2]);
        const std::string_view boundary=argv[3];
        const bool periodic=boundary=="periodic";
        const double beta=std::stod(argv[4]);
        const auto seed=std::stoull(argv[5]);
        const int burn=std::stoi(argv[6]),kept=std::stoi(argv[7]);
        const bool benchmark=argc==9 && std::string_view(argv[8])=="--benchmark";
        constexpr int bins=16;
        if ((host!=96 && host!=128) || scale*8!=host || (boundary!="free" && !periodic)
            || !std::isfinite(beta) || beta<0 || burn<0 || kept<bins || kept%bins || (argc==9 && !benchmark)) {
            throw std::runtime_error("invalid second-scale geometry or sample length");
        }

        const auto start=Clock::now();
        Chain chain(host,periodic,beta,seed);
        const std::array<Windows,3> centered{Windows(host,8),Windows(host,scale),Windows(host,32)};
        const auto orbit=images(host,scale,periodic);
        const double orbit_weight=1./(orbit.size()+1);
        const auto built=Clock::now();
        for (int i=0;i<burn;++i) chain.sweep();
        const auto warmed=Clock::now();
        std::cout<<std::setprecision(17);

        for (int b=0;b<bins;++b) {
            std::array<Moments,4> total{};
            for (int i=0;i<kept/bins;++i) {
                chain.sweep();
                for (std::size_t j=0;j<centered.size();++j) {
                    const auto value=chain.measure(centered[j]);
                    accumulate(total[j],value);
                    if (j==1) accumulate(total.back(),value,orbit_weight);
                }
                for (const auto& window:orbit) accumulate(total.back(),chain.measure(window),orbit_weight);
            }
            if (!benchmark) {
                bool first=true;
                for (const auto& row:total) {
                    for (double v:row) {
                        if (!first) std::cout<<' ';
                        std::cout<<v/(kept/bins);
                        first=false;
                    }
                }
                std::cout<<'\n';
            }
        }
        if (benchmark) {
            const auto end=Clock::now();
            std::cout<<"{\"build_seconds\":"<<elapsed(start,built)
                     <<",\"burn_seconds\":"<<elapsed(built,warmed)
                     <<",\"retained_seconds\":"<<elapsed(warmed,end)
                     <<",\"peak_resident_bytes\":"<<peak_resident_bytes()<<"}\n";
        }
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

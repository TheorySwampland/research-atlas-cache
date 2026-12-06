// Reuse the unmodified nearest-neighbor FK sampler and the exact window moments.
#define INTERIOR_WINDOW_SAMPLER_LIBRARY
#include "interior-window-sampler.cpp"

namespace {

constexpr int host = 64;
constexpr std::array scales{4, 8, 16, 32};

int transform(int site, bool periodic, const std::array<int, 3>& argument) {
    std::array point{site/(host*host), (site/host)%host, site%host};
    for (int axis = 0; axis < 3; ++axis) {
        if (periodic) point[axis] = (point[axis]+argument[axis])%host;
        else if (argument[axis]) point[axis] = host-1-point[axis];
    }
    return (point[0]*host+point[1])*host+point[2];
}

std::vector<Windows> orbit(bool periodic) {
    std::vector<Windows> result;
    const Windows center(host,8);
    const int copies = periodic ? 4 : 2;
    const int stride = periodic ? host/4 : 1;
    for (int x=0; x<copies; ++x) {
        for (int y=0; y<copies; ++y) {
            for (int z=0; z<copies; ++z) {
                if (x==0 && y==0 && z==0) continue;
                auto shifted=center;
                for (auto& window : shifted.sites) {
                    for (auto& entry : window) {
                        entry.first=transform(entry.first,periodic,{stride*x,stride*y,stride*z});
                    }
                }
                result.push_back(std::move(shifted));
            }
        }
    }
    return result;
}

void add(Moments& sum,const Moments& sample,double weight=1.) {
    for (std::size_t j=0; j<sum.size(); ++j) sum[j]+=weight*sample[j];
}

void check() {
    self_test();
    const Windows r4(host,4);
    for (const auto& part : r4.sites) {
        if (part.size()!=1 || part.front().second!=1) throw std::runtime_error("R=4 kernel mismatch");
    }
    if (orbit(false).size()!=7 || orbit(true).size()!=63) {
        throw std::runtime_error("incorrect exact symmetry orbit");
    }
}

} // namespace

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string_view(argv[1])=="--self-test") {
            check();
            return 0;
        }
        if (argc!=6) throw std::runtime_error("expected boundary beta seed burn kept");
        const std::string_view boundary=argv[1];
        const bool periodic=boundary=="periodic";
        const double beta=std::stod(argv[2]);
        const auto seed=std::stoull(argv[3]);
        const int burn=std::stoi(argv[4]),kept=std::stoi(argv[5]);
        constexpr int bins=16;
        if ((boundary!="free" && !periodic) || !(beta>=0) || !std::isfinite(beta)
            || burn<0 || kept<bins || kept%bins) {
            throw std::runtime_error("invalid extension settings");
        }
        Chain chain(host,periodic,beta,seed);
        std::vector<Windows> windows;
        for (const int r : scales) windows.emplace_back(host,r);
        const auto images=orbit(periodic);
        for (int i=0;i<burn;++i) chain.sweep();
        std::cout<<std::setprecision(17);
        for (int b=0;b<bins;++b) {
            std::array<Moments,scales.size()+1> total{};
            for (int i=0;i<kept/bins;++i) {
                chain.sweep();
                for (std::size_t j=0;j<windows.size();++j) {
                    const auto measured=chain.measure(windows[j]);
                    add(total[j],measured);
                    if (scales[j]==8) add(total.back(),measured,1./(images.size()+1));
                }
                for (const auto& image:images) add(total.back(),chain.measure(image),1./(images.size()+1));
            }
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
    } catch (const std::exception& error) {
        std::cerr<<error.what()<<'\n';
        return 1;
    }
}

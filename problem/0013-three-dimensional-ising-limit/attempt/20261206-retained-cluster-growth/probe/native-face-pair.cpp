#define FK_PARENT_PRUNE_LIBRARY
#include "seed-bridge-native.hpp"
#include <iomanip>
#include <unordered_map>

namespace {
struct FaceSite { std::uint32_t label; };
#include "face-ball-kernel.hpp"

constexpr int inner_pairs = 12;

void capture(int L, std::uint64_t seed, int burn, int frames, const char* path) {
    const int s = L/4, area = s*s;
    const std::array strides{L*L, L, 1};
    Chain chain(L, seed, true, true);
    for (int j = 0; j < burn; ++j) chain.sweep();
    std::ofstream disk(path, std::ios::binary);
    disk.exceptions(std::ios::failbit | std::ios::badbit);
    int root_open = 0;
    std::vector<FaceSite> sites(2*inner_pairs*area);
    chain.bridge_freeze = [&](Forest& f) {
        root_open = 0;
        for (int axis = 0; axis < 3; ++axis)
            for (int u = 0; u < 2; ++u)
                for (int v = 0; v < 2; ++v) {
                    const int slot = 4*axis + 2*u + v;
                    for (int wing = 0; wing < 2; ++wing)
                        for (int i = 0; i < s; ++i)
                            for (int j = 0; j < s; ++j) {
                                const int site = strides[axis]*(2*s-1+wing) +
                                    strides[(axis+1)%3]*((u+1)*s+i) + strides[(axis+2)%3]*((v+1)*s+j);
                                sites[(2*slot+wing)*area+i*s+j].label = f.root(site);
                            }
                }
        disk.write(reinterpret_cast<const char*>(sites.data()), sites.size()*sizeof(FaceSite));
    };
    chain.bridge_open = [&](int, int, bool outer) { root_open += outer; };
    chain.bridge_finish = [&](Forest& f) {
        std::cout << root_open;
        f.write(std::cout);
        std::cout << '\n';
    };
    for (int j = 0; j < frames; ++j) chain.sweep();
}

void analyze(int L, int frames, const char* dest, char** paths) {
    const int s = L/4, area = s*s;
    std::array<std::ifstream, 4> input;
    std::array<std::vector<FaceSite>, 4> records;
    for (int c=0; c<4; ++c) {
        records[c].resize(2*inner_pairs*area);
        input[c].open(paths[c],std::ios::binary);
        input[c].exceptions(std::ios::failbit | std::ios::badbit);
    }
    std::ofstream out(dest);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(17) << "L,sample,left,right,slot,d0,d1,d2,d3,d4,d5,priced,top1,top4,top16,root_mean\n";
    for (int sample=0; sample<frames; ++sample) {
        for (int c=0; c<4; ++c)
            input[c].read(reinterpret_cast<char*>(records[c].data()), records[c].size()*sizeof(FaceSite));
        for (int l=0; l<4; ++l)
            for (int r=0; r<4; ++r)
                for (int slot=0; slot<inner_pairs; ++slot) {
                    const auto result = free_face_ball(records[l].data()+2*slot*area,
                                                       records[r].data()+(2*slot+1)*area,s,true);
                    out << L << ',' << sample << ',' << l << ',' << r << ',' << slot;
                    for (int mass : result.layers) out << ',' << mass;
                    out << ',' << result.priced;
                    for (int mass : result.capped_at_depth_three) out << ',' << mass;
                    out << ',' << result.mean_root_mass << '\n';
                }
    }
}
}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 7 && std::string(argv[1]) == "capture") {
            capture(std::stoi(argv[2]),std::stoull(argv[3]),std::stoi(argv[4]),std::stoi(argv[5]),argv[6]);
        } else if (argc == 9 && std::string(argv[1]) == "analyze") {
            analyze(std::stoi(argv[2]),std::stoi(argv[3]),argv[4],argv+5);
        } else throw std::invalid_argument("invalid capture or analyze arguments");
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
    return 0;
}

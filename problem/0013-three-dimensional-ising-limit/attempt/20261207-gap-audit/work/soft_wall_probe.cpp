// The two central lattice planes are one floating spin. Conditioning it
// positive leaves two independent mirror half-boxes with the original sources.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"

int main(int argc, char **argv) {
    if (argc != 5) return 1;
    const int w = std::atoi(argv[1]), id = std::atoi(argv[2]);
    const int burn = std::atoi(argv[3]), sweeps = std::atoi(argv[4]);
    if (w < 8 || w > 128 || w%8 || id < 0 || burn < 0 || sweeps <= 0) return 1;
    Geometry geometry(w);
    Random seeds{35120198ULL + Bits(w)*10137 + Bits(id)*1070151};
    Chain chain(geometry,geometry.edges,false,id%2,seeds());
    for (int i=(w-1)*w*w; i<(w+1)*w*w; ++i) {
        chain.pinned[i]=1;
        chain.spin[i]=1;
    }
    const Bits p=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626L),64));
    double sum=0;
    for (int step=-burn; step<sweeps; ++step) {
        chain.sweep(p);
        if (step<0) continue;
        const int wall=chain.clusters.root(geometry.volume);
        for (const auto &s : geometry.sites) {
            if (chain.clusters.root(s.id)==wall) sum+=.5*s.weight;
        }
    }
    std::cout<<std::setprecision(16)<<w<<'\t'<<id<<'\t'<<burn<<'\t'<<sweeps<<'\t'<<sum<<'\n';
}

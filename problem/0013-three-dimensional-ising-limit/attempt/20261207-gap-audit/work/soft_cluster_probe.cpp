// Reuse each free FK chain of the finite-field study and keep one crossing cluster.
#define SOFT_CELL_PROBE_ONLY
#include "soft_cell_probe.cpp"

int main(int argc, char **argv) {
    if (argc != 6) return 1;
    const int width=std::atoi(argv[1]), id=std::atoi(argv[2]);
    const int burn=std::atoi(argv[3]), sweeps=std::atoi(argv[4]);
    const double pilot=std::atof(argv[5]);
    if (width<8 || width>128 || width%8 || id<0 || burn<0 || sweeps<=0 || pilot<=0) return 1;

    const double t=2/std::sqrt(pilot);
    const std::array<double,4> caps{1,2,4,8};
    Geometry geometry(width);
    Random seeds{9471123891ULL + Bits(width)*10037 + Bits(id)*1900157};
    Chain chain(geometry,geometry.edges,false,id%2,seeds());
    CellProbe probe(geometry.volume);
    const Bits threshold=static_cast<Bits>(std::ldexp(-std::expm1(-2*.221654626L),64));
    std::array<double,12> sums{};
    for (int step=-burn; step<sweeps; ++step) {
        chain.sweep(threshold);
        if (step<0) continue;
        probe.read(geometry,chain);
        double log_weight=0, cross=0, total=0, max_loss=0, max_heavy=0;
        int heavy=0;
        for (int root : probe.touched) {
            const auto &mass=probe.mass[root];
            const double z=t*mass[0], y=mass[1]+mass[2]+mass[3]+mass[4];
            const double loss=t*y*(z-std::tanh(z));
            log_weight+=std::log(std::cosh(z));
            cross+=mass[0]*y;
            total+=loss;
            max_loss=std::max(max_loss,loss);
            if (z>=1 && y>0) {
                ++heavy;
                max_heavy=std::max(max_heavy,loss);
            }
        }
        const double weight=std::exp(log_weight);
        sums[0]+=weight; sums[1]+=cross; sums[2]+=weight*cross;
        sums[3]+=weight*total; sums[4]+=weight*max_loss; sums[5]+=weight*max_heavy;
        sums[6]+=weight*(heavy>0); sums[7]+=weight*heavy;
        for (size_t j=0; j<caps.size(); ++j) sums[8+j]+=weight*std::min(caps[j],max_heavy);
        probe.clear();
    }
    std::cout<<std::setprecision(16)<<width<<'\t'<<id<<'\t'<<burn<<'\t'<<sweeps<<'\t'<<pilot;
    for (double v : sums) std::cout<<'\t'<<v;
    std::cout<<'\n';
}

#include "face-ball-kernel.hpp"

void analyze_free_face_ball(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("ball expects side, frames, output and four traces");
    const int side = std::stoi(argv[2]), kept = std::stoi(argv[3]);
    std::ofstream out(argv[4]);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(std::numeric_limits<double>::max_digits10)
        << "side,sample,left,right,axis,d0,d1,d2,d3,d4,d5,priced\n";
    std::array<std::ifstream, 4> streams;
    std::vector<ExteriorTrace> samples;
    for (int c = 0; c < 4; ++c) {
        streams[c].open(argv[5+c], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
        samples.emplace_back(side);
    }
    for (int i = 0; i < kept; ++i) {
        for (int c = 0; c < 4; ++c) samples[c].read(streams[c]);
        for (int left = 0; left < 4; ++left)
            for (int right = 0; right < 4; ++right) {
                if (left == right) continue;
                for (int axis = 0; axis < 3; ++axis) {
                    const auto ball = free_face_ball(samples[left].face(1, axis, 1),
                                                      samples[right].face(1, axis, 0), side);
                    out << side << ',' << i << ',' << left << ',' << right << ',' << axis;
                    for (int mass : ball.layers) out << ',' << mass;
                    out << ',' << ball.priced << '\n';
                }
            }
    }
}

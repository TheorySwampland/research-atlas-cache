#pragma once

#include <array>

namespace native_star_window {

constexpr int window_count=4, pair_count=10;
using Mass=std::array<double,window_count>;
using Partition=std::array<double,pair_count>;

inline void add(Partition& score,const Mass& a,const Mass& b,double coefficient) {
    int k=0;
    for (int i=0; i<window_count; ++i) {
        score[k++]+=coefficient*a[i]*b[i];
        for (int j=i+1; j<window_count; ++j)
            score[k++]+=coefficient*(a[i]*b[j]+a[j]*b[i]);
    }
}

} // namespace native_star_window

#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Count=std::uint64_t;
using Big=__uint128_t;
using Labels=std::vector<std::uint32_t>;
constexpr int chains=4;
constexpr int site_bits=18, label_bits=24, quarter_bits=6;

void put_big(std::ostream &out,Big n) {
    std::string digits;
    do {
        digits.push_back('0'+n%10);
        n/=10;
    } while (n);
    for (auto it=digits.rbegin();it!=digits.rend();++it)
        out << *it;
}

struct Site {
    int location,quarter;
};

struct Window {
    int w;
    std::vector<Site> sites;
    Window(int width,int saved) : w(width) {
        const int offset=(saved-w)/2;
        sites.reserve(w*w*w);
        const auto quarter=[width](int at) {
            return at<width/4 ? 1 : (at>=3*width/4 ? 2 : 0);
        };
        for (int x=0; x<w; ++x)
            for (int y=0; y<w; ++y)
                for (int z=0; z<w; ++z) {
                    const int i=((x+offset)*saved+y+offset)*saved+z+offset;
                    const int q=quarter(x)|(quarter(y)<<2)|(quarter(z)<<4);
                    sites.push_back({i,q});
                }
    }
};

struct Ends {
    std::array<Count,3> a{},b{};

    void add(int code,Count mass) {
        for (int i=0; i<3; ++i) {
            const int side=(code>>(2*i))&3;
            a[i]+=mass*(side==1);
            b[i]+=mass*(side==2);
        }
    }
};

struct Single {
    Count R=0,H_U=0,H_V=0,X=0,winning_a=0,winning_b=0;
    Big T=0;
    std::uint32_t label=0;
    int first=INT32_MAX;

    void add(Count a,Count b,std::uint32_t id,int representative) {
        const Count product=a*b;
        R+=product;
        T+=Big(product)*product;
        H_U+=a*a;
        H_V+=b*b;
        if (product>X || (product==X && representative<first)) {
            X=product;
            winning_a=a;
            winning_b=b;
            label=id;
            first=representative;
        }
    }

    void write(std::ostream &out) const {
        out << ',' << R << ',';
        put_big(out,T);
        out << ',' << H_U << ',' << H_V << ',' << X << ',' << winning_a << ',' << winning_b
            << ',' << label << ',' << first;
    }
};

using Singles=std::array<Single,3>;

Singles measure_single(const Labels &labels,const Window &w,std::vector<Count> &keys) {
    constexpr unsigned local_mask=(1u<<site_bits)-1;
    keys.clear();
    for (std::size_t i=0; i<w.sites.size(); ++i)
        keys.push_back((Count(labels[w.sites[i].location])<<site_bits)|i);
    std::sort(keys.begin(),keys.end());
    Singles result{};
    for (auto it=keys.cbegin(); it!=keys.cend();) {
        const auto id=*it>>site_bits;
        const int first=*it&local_mask;
        Ends ends;
        do {
            ends.add(w.sites[*it&local_mask].quarter,1);
            ++it;
        } while (it!=keys.cend() && (*it>>site_bits)==id);
        for (int i=0; i<3; ++i)
            result[i].add(ends.a[i],ends.b[i],id,first);
    }
    return result;
}

struct Joint {
    Count selected=0,best=0,total=0,selected_a=0,selected_b=0;
    Count selected_left=0,selected_right=0;
};

void measure_pair(std::ostream &out,const Window &w,const Labels &a,const Labels &b,const Singles &A,const Singles &B,
                  std::vector<Count> &keys,int frame,int left,int right,const char *scope) {
    constexpr Count quarter_mask=(Count{1}<<quarter_bits)-1;
    keys.clear();
    for (const auto &site:w.sites)
        keys.push_back((Count(a[site.location])<<(label_bits+quarter_bits))
                       |(Count(b[site.location])<<quarter_bits)|site.quarter);
    std::sort(keys.begin(),keys.end());
    std::array<Joint,3> results{};
    Count square=0;
    for (auto it=keys.cbegin(); it!=keys.cend();) {
        const auto label=*it>>quarter_bits;
        const auto begin=it;
        Ends ends;
        do {
            const auto key=*it;
            const auto first=it;
            do {
                ++it;
            } while (it!=keys.cend() && *it==key);
            ends.add(key&quarter_mask,it-first);
        } while (it!=keys.cend() && (*it>>quarter_bits)==label);
        const Count m=it-begin;
        square+=m*m;
        for (int i=0; i<3; ++i) {
            const Count cross=ends.a[i]*ends.b[i];
            auto &j=results[i];
            j.total+=cross;
            j.best=std::max(j.best,cross);
            if ((label>>label_bits)==A[i].label)
                j.selected_left+=cross;
            if ((label&((Count{1}<<label_bits)-1))==B[i].label)
                j.selected_right+=cross;
            if (label==((Count(A[i].label)<<label_bits)|B[i].label)) {
                j.selected=cross;
                j.selected_a=ends.a[i];
                j.selected_b=ends.b[i];
            }
        }
    }
    for (int i=0; i<3; ++i) {
        const auto &j=results[i];
        if (!(j.selected<=j.best && j.best<=j.total && j.total<=square/4
              && j.selected<=std::min(j.selected_left,j.selected_right)
              && std::max(j.selected_left,j.selected_right)<=j.total
              && j.selected_a<=std::min(A[i].winning_a,B[i].winning_a)
              && j.selected_b<=std::min(A[i].winning_b,B[i].winning_b)))
            throw std::logic_error("far-window product exceeds its mass or oracle");
        out << frame << ',' << left << ',' << right << ',' << w.w << ',' << scope << ',' << i << ',' << square
            << ',' << j.selected << ',' << j.best << ',' << j.total << ',' << j.selected_a << ',' << j.selected_b
            << ',' << j.selected_left << ',' << j.selected_right << '\n';
    }
}

void analyze(int L,int frames,const char *single_path,const char *pair_path,char **paths) {
    const int saved=std::min(64,L/2),sites=saved*saved*saved;
    constexpr std::array<const char*,2> scopes{"cropped","full"};
    std::array<std::ifstream,chains> streams;
    std::array<std::array<Labels,2>,chains> labels;
    for (int c=0; c<chains; ++c) {
        streams[c].open(paths[c],std::ios::binary);
        streams[c].exceptions(std::ios::badbit|std::ios::failbit);
        for (auto &part:labels[c])
            part.resize(sites);
    }
    std::ofstream single(single_path),pairs(pair_path);
    single.exceptions(std::ios::badbit|std::ios::failbit);
    pairs.exceptions(std::ios::badbit|std::ios::failbit);
    single << "sample,chain,w,scope,axis,R,T,H_U,H_V,X,winning_a,winning_b,label,first\n";
    pairs << "sample,left,right,w,scope,axis,square,selected,best,total,selected_a,selected_b,selected_left,selected_right\n";
    std::vector<Window> windows;
    for (int w=8;w<=saved;w*=2)
        windows.emplace_back(w,saved);
    std::vector<Count> keys;
    keys.reserve(sites);
    for (int frame=0; frame<frames; ++frame) {
        for (int c=0; c<chains; ++c)
            for (auto &part:labels[c]) {
                streams[c].read(reinterpret_cast<char*>(part.data()),part.size()*sizeof(part.front()));
                if (std::any_of(part.begin(),part.end(),[L](auto q) { return q>=Count(L)*L*L; }))
                    throw std::logic_error("retained label outside native volume");
            }
        for (const auto &w:windows)
            for (int s=0; s<2; ++s) {
                std::array<Singles,chains> stats;
                for (int c=0; c<chains; ++c) {
                    stats[c]=measure_single(labels[c][s],w,keys);
                    for (int i=0; i<3; ++i) {
                        single << frame << ',' << c << ',' << w.w << ',' << scopes[s] << ',' << i;
                        stats[c][i].write(single);
                        single << '\n';
                    }
                }
                for (int a=0; a<chains; ++a)
                    for (int b=a+1; b<chains; ++b)
                        measure_pair(pairs,w,labels[a][s],labels[b][s],stats[a],stats[b],keys,frame,a,b,scopes[s]);
            }
    }
}
}

int main(int argc,char **argv) {
    try {
        if (argc!=9)
            throw std::invalid_argument("expected L, frames, two output files, and four FK label files");
        const int L=std::stoi(argv[1]),frames=std::stoi(argv[2]);
        if (L<16 || L>256 || L%4 || frames<1)
            throw std::invalid_argument("invalid original FK dimensions");
        analyze(L,frames,argv[3],argv[4],argv+5);
        return 0;
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

// Translation-averaged opposed-face overlap products from the original SW chains.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main overlap_domain_original_cli
#include "overlap-domain-sampler.cpp"
#undef main
#pragma GCC diagnostic pop

namespace gate_h {

struct Faces { int width, separation; };
constexpr std::array<Faces,4> geometries{{{5,2},{7,2},{4,3},{6,3}}};
using FaceMean = std::array<double,3>;

class PeriodicBoxes {
public:
    explicit PeriodicBoxes(int side) : side(side), n(side*side*side), first(n), second(n) {
        for (int d = 0; d < 3; ++d) {
            next[d].resize(n);
            for (int v = 0; v < n; ++v) {
                if (coordinate(v,d)==0) starts[d].push_back(v);
                next[d][v] = shift(v,d,1);
            }
        }
        for (int s = 2; s <= 3; ++s) for (int d = 0; d < 3; ++d) {
            auto& dest = other[s-2][d];
            dest.resize(n);
            for (int v = 0; v < n; ++v) dest[v] = shift(v,d,s);
        }
    }

    FaceMean read(const std::vector<int>& q,Faces faces) {
        FaceMean result{};
        for (int d = 0; d < 3; ++d) {
            line_sum(q,first,(d+1)%3,faces.width);
            line_sum(first,second,(d+2)%3,faces.width);
            const auto& maps = other[faces.separation-2][d];
            std::int64_t total = 0;
            for (int v = 0; v < n; ++v) total += second[v]*second[maps[v]];
            result[d] = double(total)/n;
        }
        return result;
    }

    FaceMean direct_check(const std::vector<int>& q,Faces faces) const {
        FaceMean result{};
        for (int d = 0; d < 3; ++d) {
            std::int64_t total = 0;
            for (int v = 0; v < n; ++v) {
                int a = 0,b = 0;
                for (int i = 0; i < faces.width; ++i) for (int j = 0; j < faces.width; ++j) {
                    const int w = shift(shift(v,(d+1)%3,i),(d+2)%3,j);
                    a += q[w];
                    b += q[shift(w,d,faces.separation)];
                }
                total += a*b;
            }
            result[d] = double(total)/n;
        }
        return result;
    }

private:
    int side,n;
    std::array<std::vector<int>,3> starts,next;
    std::array<std::array<std::vector<int>,3>,2> other;
    std::vector<int> first,second;

    int stride(int d) const { return d==0 ? side*side : (d==1 ? side : 1); }
    int coordinate(int v,int d) const { return (v/stride(d))%side; }
    int shift(int v,int d,int k) const {
        const int c = coordinate(v,d);
        return v + ((c+k)%side-c)*stride(d);
    }

    void line_sum(const std::vector<int>& src,std::vector<int>& dst,int axis,int width) const {
        const auto& advance = next[axis];
        for (int start : starts[axis]) {
            int a = start,b = start,total = 0;
            for (int i = 0; i < width; ++i) { total += src[b]; b = advance[b]; }
            do {
                dst[a] = total;
                total += src[b]-src[a];
                a = advance[a];
                b = advance[b];
            } while (a!=start);
        }
    }
};

void check() {
    constexpr int side = 8;
    PeriodicBoxes boxes(side);
    std::mt19937_64 rng(53305);
    std::vector<int> q(side*side*side,1);
    for (auto g : geometries) {
        const double perfect = std::pow(g.width,4);
        if (boxes.read(q,g)!=FaceMean{perfect,perfect,perfect}) throw std::logic_error("constant box fixture failed");
    }
    for (auto& x : q) x = (rng()>>63) ? 1 : -1;
    for (auto g : geometries) if (boxes.read(q,g)!=boxes.direct_check(q,g))
        throw std::logic_error("rolling face sum disagrees with periodic direct fixture");
}

} // namespace gate_h

int main(int argc,char** argv) {
    using namespace gate_h;
    try {
        if (argc==2 && std::string_view(argv[1])=="--self-test") { check(); return 0; }
        if (argc!=6) throw std::invalid_argument("expected seeds a,b, burn, kept, output");
        const auto a_seed=std::stoull(argv[1]),b_seed=std::stoull(argv[2]);
        const int burn=std::stoi(argv[3]),kept=std::stoi(argv[4]);
        if (a_seed==b_seed || burn<0 || kept<1) throw std::invalid_argument("invalid SW replay settings");
        constexpr int side=32;
        Geometry graph(side,true);
        NativeChain a(graph,a_seed),b(graph,b_seed);
        PeriodicBoxes boxes(side);
        std::vector<int> q(graph.volume);
        std::ofstream file(argv[5],std::ios::binary);
        file.exceptions(std::ios::failbit|std::ios::badbit);
        for (int i=0; i<burn; ++i) { a.sweep(); b.sweep(); }
        for (int i=0; i<kept; ++i) {
            a.sweep();
            b.sweep();
            std::array<double,9> audit{};
            const auto left = a.native(),right = b.native();
            for (std::size_t j=0; j<left.size(); ++j) audit[j] = (left[j]+right[j])/2;
            int agree = 0;
            for (int v=0; v<graph.volume; ++v) {
                const bool same = a.spin[v]==b.spin[v];
                q[v] = same ? 1 : -1;
                agree += same;
            }
            audit.back() = double(agree)/graph.volume;
            file.write(reinterpret_cast<const char*>(audit.data()),audit.size()*sizeof(double));
            for (auto g : geometries) {
                const auto values = boxes.read(q,g);
                file.write(reinterpret_cast<const char*>(values.data()),values.size()*sizeof(double));
            }
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

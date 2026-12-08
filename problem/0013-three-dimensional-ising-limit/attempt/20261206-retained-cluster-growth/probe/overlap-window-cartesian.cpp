#define main aligned_window_main
#include "overlap-window.cpp"
#undef main

#include <bit>

namespace cartesian {
using Panel=std::vector<Count>;

struct Record {
    std::array<std::array<Panel,2>,3> panel;
};

Count intersection(const Panel &a,const Panel &b) {
    Count sum=0;
    for (std::size_t i=0; i<a.size(); ++i)
        sum+=std::popcount(a[i]&b[i]);
    return sum;
}

class Data {
public:
    Data(int width,int loaded,int frames)
        : geometry(width,loaded),words(width*width*width/256) {
        for (auto &chain:records)
            for (auto &scope:chain)
                scope.resize(frames);
    }

    void fill(int frame,int c,int scope,const Labels &labels) {
        std::array<std::uint32_t,3> selected;
        for (auto &id:selected)
            if (!(std::cin>>id))
                throw std::logic_error("independently selected label is missing");
        auto &rec=records[c][scope][frame];
        for (auto &axis:rec.panel)
            for (auto &side:axis)
                side.resize(words);
        std::array<std::array<int,2>,3> index{};
        for (const auto &p:geometry.sites)
            for (int axis=0; axis<3; ++axis) {
                const int side=((p.quarter>>(2*axis))&3)-1;
                if (side>=0) {
                    const int location=index[axis][side]++;
                    if (labels[p.location]==selected[axis])
                        rec.panel[axis][side][location/64]|=Count{1}<<(location%64);
                }
            }
    }

    void write(std::ostream &out,int frames) const {
        constexpr std::array<const char*,2> scopes{"cropped","full"};
        for (int g=0;g<2;++g)
            for (int axis=0;axis<3;++axis)
                for (int a=0;a<chains;++a)
                    for (int b=a;b<chains;++b) {
                        Count sum=0,aligned=0;
                        for (int i=0;i<frames;++i)
                            for (int j=0;j<frames;++j) {
                                const auto &l=records[a][g][i].panel[axis];
                                const auto &r=records[b][g][j].panel[axis];
                                const Count y=intersection(l[0],r[0])*intersection(l[1],r[1]);
                                sum+=y;
                                if (i==j)
                                    aligned+=y;
                            }
                        out << geometry.w << ',' << scopes[g] << ',' << axis << ',' << a << ','
                            << b << ',' << sum << ',' << aligned << '\n';
                    }
    }

private:
    Window geometry;
    int words;
    std::array<std::array<std::vector<Record>,2>,chains> records;
};

void analyze(int L,int frames,const char *out,char **paths) {
    const int saved=std::min(64,L/2);
    std::array<std::ifstream,chains> streams;
    for (int c=0;c<chains;++c) {
        streams[c].open(paths[c],std::ios::binary);
        streams[c].exceptions(std::ios::badbit|std::ios::failbit);
    }
    std::vector<Data> data;
    for (int w=8;w<=saved;w*=2)
        data.emplace_back(w,saved,frames);
    Labels native(saved*saved*saved);
    for (int i=0;i<frames;++i)
        for (int c=0;c<chains;++c)
            for (int g=0;g<2;++g) {
                streams[c].read(reinterpret_cast<char*>(native.data()),native.size()*sizeof(native.front()));
                for (auto &window:data)
                    window.fill(i,c,g,native);
            }
    std::ofstream stream(out);
    stream.exceptions(std::ios::badbit|std::ios::failbit);
    stream << "w,scope,axis,left,right,selected_sum,aligned_sum\n";
    for (const auto &window:data)
        window.write(stream,frames);
}
}

int main(int argc,char **argv) {
    try {
        if (argc!=8)
            throw std::invalid_argument("expected L, frame count, output, and four FK label files");
        const int L=std::stoi(argv[1]),frames=std::stoi(argv[2]);
        if (L<16 || L>256 || L%4 || frames<1 || frames>32)
            throw std::invalid_argument("invalid retained ES dimensions");
        cartesian::analyze(L,frames,argv[3],argv+4);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

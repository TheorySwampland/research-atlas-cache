#define OVERLAP_COLLAR_NO_MAIN
#include "overlap-collar.cpp"

namespace binary_probe {
constexpr std::array<int,3> place{9,3,1};
constexpr std::array<const char*,7> fields{"base","true","heavy","best","Sgain","tau_num","eta_num"};
constexpr int core_bits = 18;
constexpr unsigned core_mask = (1u << core_bits)-1;

struct Geometry {
    int w;
    collar::Box core, halo;
    std::vector<int> child;
    std::array<int,8> singleton{};

    Geometry(int width,int center) : w(width),core(collar::centered(w,center)),
                                    halo(collar::centered(3*w/2,center)),child(w*w*w) {
        for (int i = 0; i < 8; ++i)
            singleton[i] = 9*((i>>2)&1)+3*((i>>1)&1)+(i&1);
        for (int x = 0; x < w; ++x)
            for (int y = 0; y < w; ++y)
                for (int z = 0; z < w; ++z)
                    child[index(x,y,z,w)] = 4*(x>=w/2)+2*(y>=w/2)+(z>=w/2);
    }
};

struct Rectangle {
    int lower = -1, upper = -1;
};

struct Cut {
    int rectangle, lower, upper, stage, multiplicity;
};

struct Hierarchy {
    std::array<Rectangle,27> rectangles{};
    std::vector<Cut> cuts;

    Hierarchy() {
        for (int rectangle = 0; rectangle < 27; ++rectangle) {
            int free = 0;
            for (int power : place)
                free += (rectangle/power)%3 == 2;
            for (int power : place) {
                if ((rectangle/power)%3 != 2)
                    continue;
                const int lower = rectangle-2*power, upper = rectangle-power;
                rectangles[rectangle] = {lower,upper};
                // One previously merged axis fixes a unique ordering.
                // At stages 0 and 2 the remaining pair can be swapped.
                cuts.push_back({rectangle,lower,upper,free-1,free == 2 ? 1 : 2});
            }
        }
        if (cuts.size() != 27)
            throw std::logic_error("the hierarchy must have 27 distinct rectangular cuts");
    }
};

struct CellSide {
    Mass mass = 0, across = 0;
    int physical_first = INT32_MAX;

    void update(Mass n,Mass other,int representative) {
        if (n > mass || (n == mass && representative < physical_first))
            *this = {n,other,representative};
    }
};

struct Local {
    CellSide left,right;
    Mass maximum = 0,cross = 0;

    void update(Mass l,Mass r,int left_site,int right_site) {
        left.update(l,r,left_site);
        right.update(r,l,right_site);
        maximum = std::max(maximum,l+r);
        cross += 2*l*r;
    }
};

struct Stage {
    std::int64_t base=0, full=0, heavy=0, best=0, Sgain=0, tau=0, eta=0;

    void add(const Local &q,int weight) {
        const auto l=q.left.mass, r=q.right.mass, rL=q.left.across, lR=q.right.across;
        const auto left_score=(l+rL)*(l+rL), right_score=(r+lR)*(r+lR);
        const bool left_heavy=l>r || (l==r && q.left.physical_first<q.right.physical_first);
        base += weight*(l*l+r*r);
        full += weight*q.maximum*q.maximum;
        heavy += weight*(left_heavy ? left_score : right_score);
        best += weight*std::max(left_score,right_score);
        Sgain += weight*q.cross;
        tau += weight*(l*rL+r*lR);
        eta += weight*(rL*rL+lR*lR);
    }

    void write(std::ostream &out) const {
        if (heavy>best || best>full)
            throw std::logic_error("the completed local winners exceed their true parent");
        out << ',' << base << ',' << full-base << ',' << heavy-base << ',' << best-base
            << ',' << Sgain << ',' << tau << ',' << eta;
    }
};

void measure(std::ostream &out,const Geometry &g,const Labels &a,const Labels &b,
             const Hierarchy &hierarchy,std::vector<std::uint64_t> &keys) {
    keys.clear();
    for (std::size_t s=0; s<g.child.size(); ++s)
        keys.push_back((std::uint64_t(a[s]) << (2*core_bits+5)) | (std::uint64_t(b[s]) << (core_bits+3))
                       | (std::uint64_t(g.child[s]) << core_bits) | s);
    std::sort(keys.begin(),keys.end());
    std::vector<Local> local(hierarchy.cuts.size());
    std::array<Mass,8> maxima{};
    Mass total_square=0, within=0, root_max=0;
    for (auto it=keys.cbegin(); it!=keys.cend();) {
        const auto label=*it>>(core_bits+3);
        std::array<Mass,27> mass{};
        std::array<int,27> first;
        first.fill(INT32_MAX);
        do {
            const int i=(*it>>core_bits)&7;
            const int rectangle=g.singleton[i];
            const auto start=it;
            const int site=*it&core_mask;
            do {
                ++it;
            } while (it!=keys.cend() && (*it>>core_bits)==(*start>>core_bits));
            const Mass n=it-start;
            mass[rectangle]=n;
            first[rectangle]=site;
            maxima[i]=std::max(maxima[i],n);
            within+=n*n;
        } while (it!=keys.cend() && (*it>>(core_bits+3))==label);
        for (std::size_t i=0; i<hierarchy.rectangles.size(); ++i) {
            const auto [l,r]=hierarchy.rectangles[i];
            if (l >= 0) {
                mass[i]=mass[l]+mass[r];
                first[i]=std::min(first[l],first[r]);
            }
        }
        total_square+=mass.back()*mass.back();
        root_max=std::max(root_max,mass.back());
        for (std::size_t i=0; i<hierarchy.cuts.size(); ++i) {
            const auto &cut=hierarchy.cuts[i];
            if (mass[cut.rectangle])
                local[i].update(mass[cut.lower],mass[cut.upper],first[cut.lower],first[cut.upper]);
        }
    }
    Mass leaves=0;
    for (Mass n:maxima)
        leaves+=n*n;
    std::array<Stage,3> stages{};
    for (std::size_t i=0; i<hierarchy.cuts.size(); ++i)
        stages[hierarchy.cuts[i].stage].add(local[i],hierarchy.cuts[i].multiplicity);
    std::int64_t growth=0,bubbles=0;
    for (const auto &s:stages) {
        growth+=s.full-s.base;
        bubbles+=s.Sgain;
    }
    if (growth!=6*(std::int64_t(root_max*root_max)-std::int64_t(leaves)) || bubbles!=6*std::int64_t(total_square-within))
        throw std::logic_error("binary hierarchy does not telescope to its original union labels");
    out << ',' << root_max*root_max << ',' << leaves << ',' << total_square << ',' << within;
    for (const auto &s:stages)
        s.write(out);
    out << '\n';
}

void analyze(int L,int frames,double beta,const char *path,char **files) {
    std::vector<collar::Replay> replicas;
    replicas.reserve(chains);
    for (int i=0; i<chains; ++i)
        replicas.emplace_back(L,files[2*i],files[2*i+1]);
    std::vector<Geometry> windows;
    for (int w=8; w<=L/4; w*=2)
        windows.emplace_back(w,L/2);
    std::ofstream out(path);
    out.exceptions(std::ios::badbit | std::ios::failbit);
    out << "sample,left,right,w,K2,leaf_K2,H,leaf_H";
    for (int stage=0; stage<3; ++stage)
        for (const char *name:fields)
            out << ",stage" << stage << '_' << name;
    out << '\n';
    const Hierarchy hierarchy;
    const auto cutoff=static_cast<std::uint64_t>(-std::expm1(-2*beta)*0x1p53);
    std::vector<std::uint64_t> keys;
    for (int frame=0; frame<frames; ++frame) {
        for (auto &r:replicas) {
            std::uint64_t seed;
            if (!(std::cin>>seed))
                throw std::logic_error("missing archived FK seed");
            r.take(seed,cutoff);
        }
        for (const auto &g:windows) {
            std::array<Labels,chains> labels;
            for (int c=0; c<chains; ++c)
                labels[c]=replicas[c].restricted(g.halo,g.core);
            for (int a=0; a<chains; ++a)
                for (int b=a+1; b<chains; ++b) {
                    out << frame << ',' << a << ',' << b << ',' << g.w;
                    measure(out,g,labels[a],labels[b],hierarchy,keys);
                }
        }
    }
}
}

int main(int argc,char **argv) {
    try {
        if (argc!=13)
            throw std::invalid_argument("expected L, frames, beta, output, and four spin/label pairs");
        const int L=std::stoi(argv[1]),frames=std::stoi(argv[2]);
        const double beta=std::stod(argv[3]);
        if (L<32 || L>256 || L%4 || frames<1 || !(beta>0))
            throw std::invalid_argument("invalid original ES dimensions or beta");
        binary_probe::analyze(L,frames,beta,argv[4],argv+5);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

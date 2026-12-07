// Free cube, two independent FK chains and their unplanted magnetic source currents.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main original_distance_main
#include "unplanted_distance_probe.cpp"
#undef main
#pragma GCC diagnostic pop

using Six = std::array<int,6>;
using Pair = std::pair<int,int>;
struct Grid {
    int w;
    vector<Six> edge, neighbor;
    explicit Grid(const Sample& s): w(s.width), edge(s.size), neighbor(s.size) {
        for (auto& a:edge) a.fill(-1);
        for (auto& a:neighbor) a.fill(-1);
        for (int e=0;e<(int)s.edges.size();++e) {
            auto [u,v]=s.edges[e]; int delta=v-u;
            int j=delta==1 ? 0 : delta==w ? 2 : 4;
            edge[u][j]=edge[v][j+1]=e;
            neighbor[u][j]=v; neighbor[v][j+1]=u;
        }
    }
    vector<char> trace(const Sample& s, int a, int b, std::mt19937_64& rng) const {
        std::array<int,3> axes{0,1,2};
        std::shuffle(axes.begin(),axes.end(),rng);
        Six priority{};
        for (int i=0;i<3;++i) {
            int sign=rng()&1;
            priority[2*i]=2*axes[i]+sign; priority[2*i+1]=2*axes[i]+(1-sign);
        }
        vector<char> retired(s.edges.size()), seen(s.size);
        seen[a]=true;
        while(a!=b) {
            int next_vertex=-1;
            for(int j:priority) {
                int e=edge[a][j];
                if(e<0 || retired[e])continue;
                retired[e]=true;
                if(s.odd[e]) {next_vertex=neighbor[a][j];break;}
            }
            if(next_vertex<0)std::abort();
            a=next_vertex;seen[a]=true;
        }
        return seen;
    }
};

struct Result { bool one=false, two=false; };
Result separated(const vector<Pair>& candidates,int w,int separation) {
    Result result{!candidates.empty(),false};
    if(candidates.size()<2)return result;
    for(size_t j=1;j<candidates.size();++j) {
        auto [u,v]=candidates[j];
        for(size_t k=0;k<j;++k) {
            auto [x,y]=candidates[k];
            if(site_distance(w,u,x,true)>=separation && site_distance(w,v,y,true)>=separation)
                return {true,true};
        }
    }
    return result;
}

vector<Site> full_window(int w) {
    vector<Site> window; double total=0;
    for(int z=0;z<w;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x) {
        auto f=[w](int j) {return bump((2*j+1-w)/(.9*w));};
        double v=f(x)*f(y)*f(z);
        if(v>0){window.push_back({(z*w+y)*w+x,v});total+=v;}
    }
    for(auto& s:window)s.weight/=total;
    return window;
}

bool check_small() {
    std::mt19937_64 rng(0xabb4032);
    Sample cube(2,1,1,false,.221654626,17,false);
    Grid grid(cube);
    int tested=0;
    for(unsigned mask=0;mask<(1u<<cube.edges.size());++mask) {
        Components odd(cube.size);
        vector<char> parity(cube.size);
        for(size_t i=0;i<cube.edges.size();++i) {
            cube.odd[i]=(mask>>i)&1;
            if(cube.odd[i]) {
                auto [a,b]=cube.edges[i];
                parity[a]^=1;parity[b]^=1;odd.join(a,b);
            }
        }
        vector<int> ends;
        for(int v=0;v<cube.size;++v)if(parity[v])ends.push_back(v);
        if(ends.size()!=2)continue;
        for(int orientation=0;orientation<2;++orientation) {
            int a=ends[orientation],b=ends[1-orientation];
            auto visited=grid.trace(cube,a,b,rng);
            if(!visited[a]||!visited[b])return false;
            for(int v=0;v<cube.size;++v)
                if(visited[v]&&odd.root(v)!=odd.root(a))return false;
            ++tested;
        }
    }
    auto first=separated({{0,1},{4,3}},8,4);
    auto second=separated({{0,1},{4,5}},8,4);
    if(!first.one||first.two||!second.one||!second.two)return false;
    std::cout<<tested<<" two-source oriented traces on a 2x2x2 free cube; "
             <<"two independent-color separation examples verified\n";
    return true;
}

int main(int argc,char** argv) {
    if(argc==2&&std::string(argv[1])=="check")return check_small()?0:1;
    if(argc!=5) return 1;
    int w=std::stoi(argv[1]),chain=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w>48||w%8||chain<0||burn<0||steps<1)return 2;
    std::mt19937_64 rng(0xbd7e4073ULL+Bits(chain)*914173+Bits(w)*499093);
    Sample red(w,w-1,1,false,.221654626,rng(),chain%2==0),blue(w,w-1,1,false,.221654626,rng(),chain%2!=0);
    Grid g(red);auto f=full_window(w);
    Components red_root(red.size),blue_root(blue.size);
    std::array<double,10> sum{};
    std::array<long,10> count{};
    for(int i=-burn;i<steps;++i) {
        red.sweep();blue.sweep();if(i<0)continue;
        auto a=magnetic_pair(red,f,rng),b=magnetic_pair(blue,f,rng);
        double weight=a.mass*b.mass;
        sum[0]+=weight;count[0]++;
        std::array<int,4> ends{a.a,a.b,b.a,b.b};
        bool apart=true;
        for(int u=0;u<4;++u)for(int v=0;v<u;++v)if(site_distance(w,ends[u],ends[v],true)<w/8)apart=false;
        if(!apart)continue;
        sum[1]+=weight;count[1]++;
        red_root.reset();blue_root.reset();
        red.add_current(red_root,a.a,a.b); blue.add_current(blue_root,b.a,b.b);
        auto rtrace=g.trace(red,a.a,a.b,rng),btrace=g.trace(blue,b.a,b.b,rng);
        int ra=red_root.root(a.a),rb=blue_root.root(b.a);
        vector<char> allowed(red.size,true);
        for(int v=0;v<red.size;++v)for(int z:ends)
            if(site_distance(w,v,z,true)<w/8){allowed[v]=false;break;}
        vector<Pair> candidates[2][2];
        for(int x=0;x<red.size;++x)if(allowed[x]&&red_root.root(x)==ra) {
            for(int j=-1;j<6;++j) {
                int y=j<0 ? x : g.neighbor[x][j];
                if(y<0||!allowed[y]||blue_root.root(y)!=rb)continue;
                candidates[1][1].emplace_back(x,y);
                if(j<0)candidates[1][0].emplace_back(x,y);
                if(rtrace[x]&&btrace[y]) {
                    candidates[0][1].emplace_back(x,y);
                    if(j<0)candidates[0][0].emplace_back(x,y);
                }
            }
        }
        for(int k=0;k<2;++k)for(int r=0;r<2;++r) {
            auto e=separated(candidates[k][r],w,w/4);
            int col=2+4*k+2*r;
            if(e.one){sum[col]+=weight;count[col]++;}
            if(e.two){sum[col+1]+=weight;count[col+1]++;}
        }
    }
    std::cout<<std::setprecision(17)<<w<<' '<<chain<<' '<<burn<<' '<<steps;
    for(double x:sum)std::cout<<' '<<x;
    for(long x:count)std::cout<<' '<<x;
    std::cout<<'\n';
}

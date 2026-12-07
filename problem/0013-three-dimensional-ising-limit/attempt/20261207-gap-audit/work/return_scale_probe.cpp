// A scale-dependent guessing law for each of three paired reports.
#define PAIR_REPORT_NO_MAIN
#include "pair_median_probe.cpp"

struct ScaleScore {
    static constexpr int fields=8;
    Pool& g;
    vector<unsigned char> support;
    Components red,blue,shared;
    explicit ScaleScore(Pool& graph):g(graph),support(graph.edges.size()),
        red(graph.deg.size()),blue(graph.deg.size()),shared(graph.deg.size()) {}
    void reset(){std::fill(support.begin(),support.end(),0);}
    void record(size_t e,int label,int){support[e]|=1<<label;}
    static int shell(int distance){
        int level=0;
        while(distance>1){++level;distance/=2;}
        return level;
    }
    // Compute the leaf weight by following its ancestors in the visible set.
    static double tree_weight(vector<int> points,int x,int w) {
        double weight=1;
        for(int spacing=2;points.size()>1;spacing*=2){
            vector<int> parents,children;
            int ancestor=-1;
            for(int v:points){
                auto p=xyz(v,w);
                size_t j=0;
                while(j<parents.size()&&dist_inf(xyz(parents[j],w),p)>=spacing)++j;
                if(j==parents.size()){parents.push_back(v);children.push_back(0);}
                ++children[j];
                if(v==x)ancestor=j;
            }
            if(ancestor<0)std::abort();
            weight/=children[ancestor];x=parents[ancestor];points.swap(parents);
        }
        return weight;
    }
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x){
        array<double,3> uniform{},tree{},mixed{};
        array<int,3> shells{},others{};
        for(int j=0;j<3;++j){
            red.reset();blue.reset();shared.reset();
            int mask=1|(1<<(j+1)),blue_label=(j==0?2:1);
            for(size_t e=0;e<support.size();++e){
                bool r=support[e]&mask,b=support[e]&(15^mask);
                auto [u,v]=g.edges[e];
                if(r)red.join(u,v);
                if(b)blue.join(u,v);
                if(r&&b)shared.join(u,v);
            }
            int first=red.root(ends[0]),second=blue.root(ends[blue_label]);
            vector<int> points;unsigned levels=0,outside=0;
            for(int v:domain)if(red.root(v)==first&&blue.root(v)==second){
                points.push_back(v);
                if(v!=x){
                    unsigned bit=1U<<shell(dist_inf(xyz(v,w),xyz(x,w)));
                    levels|=bit;
                    if(shared.root(v)!=shared.root(x))outside|=bit;
                }
            }
            std::sort(points.begin(),points.end());
            if(!std::binary_search(points.begin(),points.end(),x))std::abort();
            uniform[j]=1./points.size();tree[j]=tree_weight(points,x,w);
            mixed[j]=(uniform[j]+tree[j])/2;
            shells[j]=__builtin_popcount(levels);others[j]=__builtin_popcount(outside);
        }
        auto paid=[](array<double,3> a){std::sort(a.begin(),a.end());return (a[0]+a[1])/3;};
        std::sort(shells.begin(),shells.end());std::sort(others.begin(),others.end());
        return {paid(uniform),paid(tree),paid(mixed),double(shells[1]),double(others[1]),
                double(others[1]<=1),double(others[1]<=2),double(others[1]<=3)};
    }
};
static void check_set(const vector<int>& points,int width){
    double total=0;
    for(int x:points){
        unsigned mask=0;
        for(int v:points)if(v!=x)mask|=1U<<ScaleScore::shell(dist_inf(xyz(v,width),xyz(x,width)));
        double weight=ScaleScore::tree_weight(points,x,width);
        double bound=std::pow(125.,-4*__builtin_popcount(mask));
        if(weight<bound||weight<=0)std::abort();
        total+=weight;
    }
    if(std::abs(total-1)>1.e-12)std::abort();
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="check"){
        const vector<int> cube{0,1,19,20,361,362,380,381};
        for(unsigned mask=1;mask<256;++mask){
            vector<int> subset;
            for(unsigned i=0;i<8;++i)if(mask&(1U<<i))subset.push_back(cube[i]);
            check_set(subset,19);
        }
        check_set({0,1,2,4,8,16,31,32,63,64,128,4096,6400,131072},128);
        std::cout<<"Checked 256 sets, leaf normalization and shell bound at every site.\n";
        return 0;
    }
    return sample_pair_reports<ScaleScore>(argc,argv);
}

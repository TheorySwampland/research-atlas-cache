// Compile with -I path/to/20261207-gap-audit/work if that work directory is separate.
#define CONTACT_CURRENT_NO_MAIN
#include "contact_current_probe.cpp"
#include "residual_reduction.hpp"

int main(int argc,char** argv) {
    if(argc!=7)return 1;
    int w=std::atoi(argv[1]), chain=std::atoi(argv[2]), burn=std::atoi(argv[3]);
    int batches=std::atoi(argv[4]), steps=std::atoi(argv[5]), length=std::atoi(argv[6]);
    if(w<8||w%8||w>64||chain<0||burn<0||batches<1||steps<1||length<2||length>10)return 1;
    constexpr double beta=.221654626;
    double rho=1-1/std::cosh(beta);
    Bits seed=0x91d7603aa131ULL+Bits(w)*770723+Bits(chain)*51827;
    std::mt19937_64 setup(seed), adjust(seed^0x107d9ea57241ULL);
    Sample red(w,2*w-1,1,false,beta,setup(),chain%2==0);
    Sample blue(w,2*w-1,1,false,beta,setup(),chain%2==0);
    int n=red.volume;
    const auto edges=red.edges;
    vector<int> block(n),sites;
    int rep[3]={-1,-1,-1};
    for(int u=0;u<n;++u) {
        int x=u%w,y=u/w%w,z=u/(w*w);
        if(x<3*w/8||x>=5*w/8||y<3*w/8||y>=5*w/8)continue;
        if(z>=5*w/8&&z<7*w/8)block[u]=1;
        if(z>=9*w/8&&z<11*w/8)block[u]=2;
        if(block[u]) {sites.push_back(u);if(rep[block[u]]<0)rep[block[u]]=u;}
    }
    for(auto& e:red.edges) {
        if(block[e.first])e.first=rep[block[e.first]];
        if(block[e.second])e.second=rep[block[e.second]];
    }
    Components before(n),after(n),dummy(n);
    vector<unsigned char> red_open,blue_open,par(n),mark(n);
    vector<int> sources;
    for(int j=0;j<burn;++j){red.sweep();blue.sweep();}
    std::cout<<std::setprecision(15);
    for(int batch=0;batch<batches;++batch) {
        int empty=0,two=0,truth=0,miss=0,multi=0,no_short=0,all_two=0,has_direct=0,positive_deep=0;
        int live_direct=0, live_short=0, live_terminal=0;
        double direct=0,short_path=0,final=0,late=0,off_short=0,first=0;
        for(int j=0;j<steps;++j) {
            red.sweep();blue.sweep();
            dummy.reset();red.add_current(dummy,-1,-1,&red_open);
            dummy.reset();blue.add_current(dummy,-1,-1,&blue_open);
            before.reset();after.reset();
            std::fill(par.begin(),par.end(),0);
            for(size_t i=0;i<edges.size();++i) {
                auto [u,v]=edges[i];
                if(red.odd[i]) {par[u]^=1;par[v]^=1;}
                if(red_open[i]||blue_open[i])after.join(u,v);
                bool internal=block[u]&&block[u]==block[v];
                if(red_open[i]||blue.odd[i]||(internal&&blue_open[i]))before.join(u,v);
            }
            auto odd_mark=[&](Components& cc) {
                sources.clear();
                for(int v:sites) if(block[v]==2&&par[v]) mark[cc.root(v)]^=1;
                for(int v:sites) if(block[v]==2&&par[v]) {
                    int h=cc.root(v);
                    if(mark[h]){sources.push_back(h);mark[h]=0;}
                }
                if(sources.size()%2)std::abort();
            };
            odd_mark(after);bool success=sources.empty();truth+=success;
            odd_mark(before);
            if(sources.empty()){++empty;if(!success)std::abort();continue;}
            if(sources.size()!=2){++miss;continue;}
            ++two;all_two+=success;
            residual::OpenGraph open;
            auto graph=residual::corridor(before,edges,block,sources[0],sources[1],length,rho,
                                          blue_open,open);
            auto z=residual::reduce(std::move(graph),adjust,&open);
            if(z.live_direct>z.live_short || z.live_short>z.live_terminal ||
               z.live_terminal>success)std::abort();
            live_direct+=z.live_direct;live_short+=z.live_short;live_terminal+=z.live_terminal;
            if(z.terminal+1e-13<z.short_path||z.short_path+1e-13<z.direct)std::abort();
            has_direct+=z.direct>0;
            positive_deep+=z.short_path==0 && z.terminal>0;
            direct+=z.direct;short_path+=z.short_path;final+=z.terminal;first+=z.after_first;
            if(z.cut_rounds>=2){++multi;late+=z.terminal-z.short_path;}
            if(z.short_path==0){++no_short;off_short+=z.terminal;}
        }
        std::cout<<w<<'\t'<<chain<<'\t'<<seed<<'\t'<<burn<<'\t'<<batch<<'\t'
            <<steps<<'\t'<<length<<'\t'<<empty<<'\t'<<two<<'\t'<<miss<<'\t'<<truth
            <<'\t'<<all_two<<'\t'<<direct<<'\t'<<short_path<<'\t'<<first<<'\t'<<final
            <<'\t'<<multi<<'\t'<<late<<'\t'<<no_short<<'\t'<<off_short<<'\t'<<has_direct<<'\t'<<positive_deep<<'\t'<<live_direct<<'\t'<<live_short<<'\t'<<live_terminal<<'\n';
    }
}

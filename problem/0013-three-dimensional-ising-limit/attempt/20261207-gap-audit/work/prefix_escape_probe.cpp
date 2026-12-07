// The three augmented companions use independent unconditioned vacua.
#define main completed_prefix_standalone_main
#include "completed_prefix_probe.cpp"
#undef main
#include <memory>

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if (w<8||w%8||w>64||id<0||burn<0||steps<1) return 2;
    PlantedArms a(w,id);
    CompletedPrefix probe(a,w);
    Bits seed=0xcc7001969fe5ULL+Bits(w)*102497+Bits(id)*33713;
    std::mt19937_64 setup(seed);
    std::array<std::unique_ptr<Sample>,3> vac;
    std::array<vector<unsigned char>,3> extra, paired;
    for (int j=0;j<3;++j)
        vac[j]=std::make_unique<Sample>(w,2*w-1,1,false,.221654626,setup(),(id+j)%2==0);
    Components tmp(a.layers[0].size);
    std::array<double,18> sums{};
    int nz=0;
    for (int t=-burn;t<steps;++t) {
        a.sweep();for (auto& v:vac) v->sweep();
        if(t<0) continue;
        bool present=a.draw();
        sums[0]+=a.variance;sums[1]+=a.weight;sums[2]+=a.weight*a.weight;
        if(!present)continue;
        ++nz;
        probe.prefix(a);
        double single_miss=0,all_single_miss=1,pair_miss=0,first=0,unrestricted_first=0;
        std::array<int,3> max_dist{-1,-1,-1};
        for (int j=0;j<3;++j) {
            tmp.reset();vac[j]->add_current(tmp,-1,-1,&extra[j]);
            auto& native=a.occupied[j+1];
            // Flood the one planted source plus its own independently drawn vacuum.
            auto& hit=probe.blue;
            std::fill(hit.begin(),hit.end(),0);
            auto& q=probe.queue;q.clear();q.push_back(a.x);hit[a.x]=1;
            for (size_t k=0;k<q.size();++k) {
                int pos=q[k];
                for(int e:probe.incident[pos]) if (native[e]||extra[j][e]) {
                    auto [u,v]=probe.edges[e];int nxt=u+v-pos;
                    if(!hit[nxt]){hit[nxt]=1;q.push_back(nxt);}
                }
            }
            bool miss=true;
            for(int u:probe.order) if(hit[u]) {miss=false;break;}
            single_miss+=double(miss)/3;all_single_miss*=miss;
            int b0=1+(j+1)%3,b1=1+(j+2)%3;
            probe.flood(a,b0,b1,false,paired[j]=vector<unsigned char>(hit.size()));
            bool before=false,before_d=false;
            for(int u:probe.order) if(paired[j][u]){
                before=true;before_d|=probe.inside(u);
                max_dist[j]=std::max(max_dist[j],probe.distance(u,a.x));
            }
            pair_miss+=double(!before)/3;
            probe.flood(a,0,j+1,true,probe.red);
            bool viable=!probe.past[a.endpoint[j+1]] && probe.red[a.endpoint[j+1]];
            first+=double(viable&&!before_d)/3;
            unrestricted_first+=double(viable&&!before)/3;
        }
        int common_far=-1,ncommon=0;
        for(int u:probe.order)
            if(paired[0][u]&&paired[1][u]&&paired[2][u]){
                ++ncommon;common_far=std::max(common_far,probe.distance(u,a.x));
            }
        int min_max=*std::min_element(max_dist.begin(),max_dist.end());
        std::array<double,15> data{single_miss,all_single_miss,pair_miss,first,unrestricted_first,
            double(min_max>=0),double(min_max>1),double(min_max>2),double(min_max>4),
            double(ncommon),double(common_far>1),double(common_far>2),double(common_far>4),
            double(min_max>2&&common_far<=2),double(min_max>4&&common_far<=4)};
        for(size_t i=0;i<data.size();++i)sums[3+i]+=a.weight*data[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nz;
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}

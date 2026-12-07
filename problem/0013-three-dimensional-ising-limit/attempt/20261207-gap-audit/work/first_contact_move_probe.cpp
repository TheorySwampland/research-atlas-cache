#define main completed_prefix_standalone_main
#include "completed_prefix_probe.cpp"
#undef main

int main(int argc,char** argv) {
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<8||w%8||w>64||id<0||burn<0||steps<1)return 2;
    PlantedArms a(w,id);CompletedPrefix p(a,w);
    int npos=0;std::array<double,18> sum{};
    for(int step=-burn;step<steps;++step) {
        a.sweep();if(step<0)continue;
        bool ok=a.draw();sum[0]+=a.variance;sum[1]+=a.weight;sum[2]+=a.weight*a.weight;
        if(!ok)continue;
        ++npos;std::array<int,3> z{},dist{};int eligible=0,goodmax=0;
        for(int j=1;j<4;++j) {
            int k=1+j%3,l=1+(j+1)%3;
            p.flood(a,k,l,false,p.blue);
            int v=a.endpoint[0];bool partner_before=false;
            std::fill(p.retired.begin(),p.retired.end(),0);
            while(!p.blue[v]) {
                partner_before|=v==a.endpoint[j];
                v=p.walk(v,a.layers[0].odd,p.retired);
            }
            z[j-1]=v;dist[j-1]=p.distance(v,a.x);
            p.flood(a,0,j,true,p.red);
            if (!p.red[v])std::abort();
            bool good=!partner_before && p.red[a.endpoint[j]];
            eligible+=good;
            if(good)goodmax=std::max(goodmax,dist[j-1]);
        }
        if(eligible<2)std::abort();
        int diameter=0;
        for(int j=0;j<3;++j)for(int k=0;k<j;++k)diameter=std::max(diameter,p.distance(z[j],z[k]));
        std::sort(dist.begin(),dist.end());
        std::array<double,15> val{double(eligible),double(dist[0]),double(dist[1]),double(dist[2]),
            double(diameter),double(eligible==3),double(dist[0]>1),double(dist[0]>2),double(dist[0]>4),
            double(dist[1]>2),double(dist[1]>4),double(diameter>1),double(diameter>2),
            double(diameter>4),double(goodmax)};
        for(size_t k=0;k<val.size();++k)sum[3+k]+=a.weight*val[k];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<npos;
    for(double s:sum)std::cout<<' '<<s;
    std::cout<<'\n';
}

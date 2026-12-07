// W chain burn batches steps. Two independent XY sourced currents, with their native odd edges.
#define main archived_fragment_main
#include "root_fragment_probe.cpp"
#undef main
struct SourceTrace {
    Sample fk;
    WindowMass mass;
    Components full,odd;
    vector<unsigned char> occupied;
    std::mt19937_64 choose;
    int x=-1,y=-1;
    SourceTrace(int w,int levels,Bits seed,Bits select,bool cold):
        fk(w,levels-1,1,false,.221654626,seed,cold),mass(fk.volume),
        full(fk.volume),odd(fk.volume),choose(select){}
    void sweep(const Points& sites) {fk.sweep();mass.scan(fk.fk,sites);}
    void trace(const Points& sites) {
        auto endpoints=mass.draw_pair(fk.fk,sites,choose);x=endpoints.first;y=endpoints.second;
        full.reset();odd.reset();fk.add_current(full,x,y,&occupied);
        for(size_t e=0;e<fk.edges.size();++e)if(fk.odd[e]){
            auto [u,v]=fk.edges[e];odd.join(u,v);
        }
        if(odd.root(x)!=odd.root(y)||full.root(x)!=full.root(y))std::abort();
    }
};
int main(int argc,char** argv) {
    if(argc!=6 && argc!=7)return 1;
    bool mid=argc==7&&std::string(argv[6])=="mid";
    if(argc==7&&!mid)return 1;
    int w=std::stoi(argv[1]),c=std::stoi(argv[2]),burn=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    if((w!=1&&w!=2&&(w<8||w%8||w>64))||c<0||burn<0||batches<1||steps<1)return 1;
    if(mid&&w<8)return 1;
    int levels=w==1?5:w==2?3:2*w;
    auto sites=windows(w,levels);
    Bits s=0x49d2c3116af2ULL+23057ULL*w+45523ULL*c;
    SourceTrace a(w,levels,s^0x81a27cff8a109ULL,s^0x72be73ff34ULL,c%2==0);
    SourceTrace b(w,levels,s^0x53403273bcaefULL,s^0x948fe5ec13ULL,c%2!=0);
    Components united(a.fk.volume);
    for(int i=0;i<burn;++i){a.fk.sweep();b.fk.sweep();}
    for(int batch=0;batch<batches;++batch){
        int active=0;double weight=0,weight_square=0,odd=0,full=0,switched=0,middle_odd=0,middle_full=0;
        for(int t=0;t<steps;++t){
            a.sweep(sites);b.sweep(sites);
            double h=a.mass.cross*b.mass.cross;
            weight+=h;weight_square+=h*h;
            if(h==0)continue;
            ++active;a.trace(sites);b.trace(sites);
            int ax=a.odd.root(a.x),bx=b.odd.root(b.x);
            int af=a.full.root(a.x),bf=b.full.root(b.x);
            bool intersect_odd=false,intersect_full=false;
            for(int z=0;z<a.fk.volume;++z){
                if(!intersect_odd&&a.odd.root(z)==ax&&b.odd.root(z)==bx)intersect_odd=true;
                if(!intersect_full&&a.full.root(z)==af&&b.full.root(z)==bf)intersect_full=true;
                if(intersect_odd&&intersect_full)break;
            }
            if(mid){
                bool om=false,fm=false;
                for(int z=(7*w/8)*w*w;z<(9*w/8)*w*w;++z){
                    if(!om&&a.odd.root(z)==ax&&b.odd.root(z)==bx)om=true;
                    if(!fm&&a.full.root(z)==af&&b.full.root(z)==bf)fm=true;
                    if(om&&fm)break;
                }
                if(om&&!fm)std::abort();
                middle_odd+=h*om;middle_full+=h*fm;
            }
            bool joined=intersect_full;
            if(!joined){
                // The two source components may communicate through other, even components.
                united.reset();
                for(size_t e=0;e<a.fk.edges.size();++e)if(a.occupied[e]||b.occupied[e]){
                    auto [u,v]=a.fk.edges[e];united.join(u,v);
                }
                joined=united.root(a.x)==united.root(b.x);
            }
            if(intersect_odd&&!intersect_full)std::abort();
            odd+=h*intersect_odd;full+=h*intersect_full;switched+=h*joined;
        }
        std::cout<<w<<'\t'<<c<<'\t'<<batch<<'\t'<<steps<<'\t'<<active<<'\t'
                 <<std::setprecision(16)<<weight<<'\t'<<weight_square<<'\t'<<odd<<'\t'<<full<<'\t'<<switched;
        if(mid)std::cout<<'\t'<<middle_odd<<'\t'<<middle_full;
        std::cout<<'\n';
    }
}

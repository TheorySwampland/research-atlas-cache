// Magnetic Palm sample, followed by one stationary pinned single-sheet SW trajectory.
#define TWIN_WINDOW_GEOMETRY_ONLY
#include "twin_window_probe.cpp"
#include <cassert>
#include <unordered_map>

using Score = std::array<double, 16>;
constexpr double critical_beta = .221654626;
static Bits cutoff(double probability) {return static_cast<Bits>(std::ldexp(probability,64));}

struct PinnedSheet {
    const Geometry& box;
    Components blue, sheet;
    Random rng;
    std::vector<unsigned char> removed, boundary, pinned, spin;
    std::vector<int> root_sign, touched, contact;
    std::vector<double> mass;
    std::vector<Edge> remainder;
    const Bits physical=cutoff(-std::expm1(-2*critical_beta));
    const Bits blue_rate=cutoff(-std::expm1(-4*critical_beta));
    std::array<Bits,7> mark_rate{};
    explicit PinnedSheet(const Geometry& box, Bits seed):box(box),blue(box.volume),sheet(box.volume),
        rng{seed},removed(box.volume),boundary(box.volume),pinned(box.volume),spin(box.volume),
        root_sign(box.volume),mass(box.volume) {
        for(int j=0;j<7;++j) mark_rate[j]=cutoff(-std::expm1(-2*critical_beta*j));
        remainder.reserve(box.edges.size());
    }
    Score choose_cluster(const Chain& a,const Chain& b,int& selected) {
        blue.reset();
        for(auto e:box.edges)
            if(a.spin[e.u]==a.spin[e.v] && b.spin[e.u]==b.spin[e.v] && rng()<blue_rate)
                blue.join(e.u,e.v);
        for(auto s:box.sites) {
            int u=blue.root(s.id);
            if(mass[u]==0)touched.push_back(u);
            mass[u]+=s.weight/2;
        }
        Score row{};std::array<double,2> color{};
        for(int v:touched){
            double piece=mass[v]*mass[v];
            row[1]+=2*row[0]*piece;row[0]+=piece;
            color[a.spin[v]^b.spin[v]]+=piece;
        }
        row[2]=4*color[0]*color[1];
        double pick=std::ldexp(double(rng()),-64)*row[0];
        selected=touched.back();
        for(int v:touched)if((pick-=mass[v]*mass[v])<=0){selected=v;break;}
        for(int v:touched)mass[v]=0;
        touched.clear();return row;
    }
    void prepare(const Chain& a,const Chain& b,int k,bool mark_pins=true) {
        for(int i=0;i<box.volume;++i){removed[i]=blue.root(i)==k;spin[i]=a.spin[i];}
        std::fill(boundary.begin(),boundary.end(),0);remainder.clear();
        for(auto e:box.edges) {
            if(!removed[e.u]&&!removed[e.v])remainder.push_back(e);
            else if(removed[e.u]!=removed[e.v])++boundary[removed[e.u]?e.v:e.u];
        }
        int color=a.spin[k]^b.spin[k];
        contact.clear();
        for(int i=0;i<box.volume;++i){
            bool eligible=boundary[i] && (a.spin[i]^b.spin[i])!=color;
            pinned[i]=0;
            if(eligible){
                contact.push_back(i);
                // Reserve the same random-stream position in the mark-integrated run.
                Bits uniform=rng();
                if(mark_pins)pinned[i]=uniform<mark_rate[boundary[i]];
            }
        }
    }
    // Draw horizontal bonds conditional on spin, with every pin sign unchanged.
    void draw_horizontal(){
        sheet.reset();
        for(auto e:remainder)if(spin[e.u]==spin[e.v] && rng()<physical)sheet.join(e.u,e.v);
    }
    std::array<double,3> bonds(){
        draw_horizontal();
        std::fill(root_sign.begin(),root_sign.end(),-1);
        for(int i=0;i<box.volume;++i)if(pinned[i])root_sign[sheet.root(i)]=spin[i];
        std::array<double,3> score{};
        for(auto s:box.sites)if(!removed[s.id]){
            int u=sheet.root(s.id);
            if(mass[u]==0)touched.push_back(u);
            mass[u]+=s.weight/2;
        }
        for(int u:touched){
            if(root_sign[u]<0)score[2]+=mass[u]*mass[u];else score[root_sign[u]]+=mass[u];
            mass[u]=0;
        }
        touched.clear();return score;
    }
    struct Fragment { double mass=0; int dose=0; };
    struct Partition {
        std::unordered_map<int,Fragment> fragments;
        std::vector<int> at_contact;
        double escaped=0,pure=0,mark_variance=0;
    };
    Partition partition() {
        Partition part;
        for(auto s:box.sites)if(!removed[s.id])part.fragments[sheet.root(s.id)].mass+=s.weight/2;
        for(int v:contact){
            int root=sheet.root(v);part.at_contact.push_back(root);
            part.fragments[root].dose+=boundary[v];
        }
        for(auto entry:part.fragments){
            auto [f,n]=entry.second;double q=std::exp(-2*critical_beta*n);
            part.escaped+=f*q;part.pure+=f*f*q;
            part.mark_variance+=f*f*q*(-std::expm1(-2*critical_beta*n));
        }return part;
    }
    double shared_mark_covariance(const Partition& a,const Partition& b) {
        std::unordered_map<Bits,int> overlap;
        for(size_t i=0;i<contact.size();++i) {
            Bits key=(Bits(a.at_contact[i])<<32)|Bits(b.at_contact[i]);
            overlap[key]+=boundary[contact[i]];
        }
        double sum=0;
        for(auto [key,n]:overlap) {
            auto u=a.fragments.at(int(key>>32)),v=b.fragments.at(int(key&0xffffffffULL));
            int joint=u.dose+v.dose-n;
            sum+=u.mass*v.mass*std::exp(-2*critical_beta*joint)*(-std::expm1(-2*critical_beta*n));
        }return sum;
    }
    void recolor() {
        for(int v=0;v<box.volume;++v)if(!removed[v]){
            int u=sheet.root(v);
            if(root_sign[u]<0)root_sign[u]=rng()>>63;
            spin[v]=root_sign[u];
        }
    }
    Score observe(const Chain& a,const Chain& b){
        int k;auto row=choose_cluster(a,b,k);prepare(a,b,k);
        auto current=bonds();auto first_report=partition();double pure=current[2],start=current[1]-current[0];
        // The original spin is an exact conditional recoloring of the first bond state.
        // Keeping it for the first independent bond refresh shares the same spin sample.
        auto next=bonds();auto second_report=partition();
        auto sq=[](double v){return v*v;};
        row[12]=row[0]*sq(first_report.escaped-second_report.escaped)/2;
        double var=first_report.mark_variance+second_report.mark_variance
            -2*shared_mark_covariance(first_report,second_report);
        assert(var>=-1e-12);
        row[13]=row[12]+row[0]*std::max(0.,var)/2;
        row[14]=row[0]*(first_report.pure+second_report.pure)/2;
        row[15]=row[0]*sq((next[0]+next[1])-(current[0]+current[1]))/2;
        row[4]=row[0]*(sq(next[1]-current[1])+sq(next[0]-current[0]))/2;
        double mean_pure=pure+next[2];int column=5;
        for(int j=1;j<=8;++j){
            if(j>1){recolor();next=bonds();mean_pure+=next[2];}
            if(j==1||j==2||j==4||j==8)
                row[column++]=row[0]*sq(next[1]-next[0]-start)/2;
        }
        row[3]=row[0]*mean_pure/9;
        // Fresh opposite sheet is independent of the whole first-sheet path given marks.
        int flip=1^(a.spin[k]^b.spin[k]);
        for(int v=0;v<box.volume;++v)spin[v]=b.spin[v]^flip;
        auto other=bonds();
        row[9]=row[0]*sq((other[1]-other[0])-start)/2;
        row[10]=row[0]*pure;
        row[11]=row[0]*other[2];
        return row;
    }
};
#ifndef PINNED_SHEET_ONLY
int main(int argc,char** argv){
    if(argc!=5)return 1;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||id<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0x765a1cd348bULL+Bits(w)*34033+Bits(id)*125053};
    Chain a(g,g.edges,false,id%2,seeds()),b(g,g.edges,false,(id/2)%2,seeds());
    PinnedSheet draw(g,seeds());Score sums{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(draw.physical);b.sweep(draw.physical);
        if(j>=0){auto row=draw.observe(a,b);for(size_t i=0;i<row.size();++i)sums[i]+=row[i];}
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<sweeps;
    for(double v:sums)std::cout<<' '<<v;
    std::cout<<'\n';
}
#endif

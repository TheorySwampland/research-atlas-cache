// Horizontal bond temperature edits on the original conditioned spin domain.
#define PINNED_SHEET_ONLY
#include "pinned_sheet_response.cpp"

using SpectrumRow=std::array<double,14>;
using Leg=std::array<double,2>;
double inner(const Leg& left,const Leg& right){return left[0]*right[0]+left[1]*right[1];}
Leg difference(const Leg& a,const Leg& b){return {a[0]-b[0],a[1]-b[1]};}

struct ThermalProbe {
    PinnedSheet& base;
    const double p=-std::expm1(-2*critical_beta);
    std::vector<Edge> active;
    struct Uniforms {Bits x,z,y,w,mask,other_mask;};
    std::vector<Uniforms> random;
    std::vector<double> mass, escape;
    std::vector<int> dose, touched;
    std::vector<double> pilot, first_influence, second_influence;
    explicit ThermalProbe(PinnedSheet& b):base(b),mass(b.box.volume),escape(b.box.volume,1),dose(b.box.volume){}
    template<class F> Leg trace(F uniform,std::vector<double>* edge_loss=nullptr) {
        base.sheet.reset();
        for(size_t j=0;j<active.size();++j)if(uniform(j)){
            auto [u,v]=active[j];base.sheet.join(u,v);
        }
        for(auto s:base.box.sites)if(!base.removed[s.id]){
            int u=base.sheet.root(s.id);
            if(mass[u]==0&&dose[u]==0)touched.push_back(u);
            mass[u]+=s.weight/2;
        }
        for(int z:base.contact){
            int u=base.sheet.root(z);
            if(mass[u]==0&&dose[u]==0)touched.push_back(u);
            dose[u]+=base.boundary[z];
        }
        Leg result{};
        for(int u:touched){
            escape[u]=std::exp(-2*critical_beta*dose[u]);
            result[base.spin[u]]+=mass[u]*escape[u];
        }
        if(edge_loss){
            edge_loss->resize(active.size());
            for(size_t j=0;j<active.size();++j){
                int u=base.sheet.root(active[j].u),v=base.sheet.root(active[j].v);
                (*edge_loss)[j]= u==v ? 0 : mass[u]*escape[u]*(1-escape[v])+mass[v]*escape[v]*(1-escape[u]);
            }
        }
        for(int u:touched){mass[u]=0;dose[u]=0;escape[u]=1;}
        touched.clear();return result;
    }
    SpectrumRow observe(const Chain& a,const Chain& b) {
        int k;auto source=base.choose_cluster(a,b,k);base.prepare(a,b,k,false);
        active.clear();
        for(auto e:base.remainder)if(base.spin[e.u]==base.spin[e.v])active.push_back(e);
        random.resize(active.size());
        for(auto& u:random)u={base.rng(),base.rng(),base.rng(),base.rng(),base.rng(),base.rng()};
        auto leg_x=trace([&](size_t i){return random[i].x<base.physical;},&pilot);
        auto leg_y=trace([&](size_t i){return random[i].y<base.physical;},&first_influence);
        trace([&](size_t i){return random[i].w<base.physical;},&second_influence);
        auto diff=difference(leg_x,leg_y);
        SpectrumRow row{};row[0]=source[0];row[1]=source[1];row[2]=source[2];
        row[3]=source[0]*inner(diff,diff)/2;
        double cross=0,total_a=0,total_b=0,norm=0,first=0,second=0;
        for(size_t i=0;i<active.size();++i) {
            cross+=first_influence[i]*second_influence[i];
            total_a+=first_influence[i];total_b+=second_influence[i];
            norm+=pilot[i]*pilot[i];first+=pilot[i]*first_influence[i];second+=pilot[i]*second_influence[i];
        }
        const double pricing=source[0]*p/(1-p);
        row[4]=pricing*cross;
        if(!active.empty())row[5]=pricing*total_a*total_b/active.size();
        if(norm>0)row[6]=pricing*first*second/norm;
        int index=7;
        for(double rho:{.25,.5,.75}){
            Bits threshold=cutoff(rho);
            auto x=trace([&](size_t i){auto& u=random[i];return (u.mask<threshold?u.x:u.z)<base.physical;});
            auto y=trace([&](size_t i){auto& u=random[i];return (u.other_mask<threshold?u.y:u.w)<base.physical;});
            row[index++]=source[0]*inner(diff,difference(x,y))/2;
        }
        if(norm>0){
            std::vector<Bits> down(active.size()),up(active.size());
            double plus_log=0,minus_log=0;
            for(size_t j=0;j<active.size();++j){
                double u=.5*pilot[j]/std::sqrt(norm);
                double d=std::sqrt(p*(1-p))*u;down[j]=cutoff(p-d);up[j]=cutoff(p+d);
                plus_log+=std::log1p(u*u);minus_log+=std::log1p(-u*u);
            }
            double cost=2*(std::exp(plus_log)-std::exp(minus_log));
            auto lo1=trace([&](size_t i){return random[i].y<down[i];});
            auto hi1=trace([&](size_t i){return random[i].y<up[i];});
            auto lo2=trace([&](size_t i){return random[i].w<down[i];});
            auto hi2=trace([&](size_t i){return random[i].w<up[i];});
            auto x=difference(lo1,hi1),y=difference(lo2,hi2);
            double dx=x[0]+x[1],dy=y[0]+y[1];assert(dx>=-1e-12&&dy>=-1e-12);
            row[10]=source[0]*dx*dy/cost;
        }
        // Separate independent reports for the mean pure credit b.
        auto pure=[&](bool use_y){
            trace([&](size_t i){return (use_y?random[i].y:random[i].x)<base.physical;});
            return base.partition().pure;
        };
        row[11]=source[0]*(pure(false)+pure(true))/2;
        row[12]=source[0]*(leg_x[0]+leg_x[1]-leg_y[0]-leg_y[1])*(leg_x[0]+leg_x[1]-leg_y[0]-leg_y[1])/2;
        row[13]=source[0]*(norm>0);
        return row;
    }
};
#ifndef THERMAL_NOISE_ONLY
int main(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::atoi(argv[1]),id=std::atoi(argv[2]),burn=std::atoi(argv[3]),count=std::atoi(argv[4]);
    if(w<8||w%8||w>128||id<0||burn<0||count<1)return 2;
    Geometry g(w);Random random{0x1fc45b88acULL+Bits(w)*34033+Bits(id)*125053};
    Chain a(g,g.edges,false,id%2,random()),b(g,g.edges,false,(id/2)%2,random());
    PinnedSheet base(g,random());ThermalProbe draw(base);SpectrumRow sum{};
    for(int j=-burn;j<count;++j){
        a.sweep(base.physical);b.sweep(base.physical);
        if(j>=0){auto row=draw.observe(a,b);for(size_t i=0;i<sum.size();++i)sum[i]+=row[i];}
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<count;
    for(double value:sum)std::cout<<' '<<value;
    std::cout<<'\n';
}
#endif

// W chain burnin batches sweeps. Set W=2 for the independently enumerated 2x2x3 end-face test.
#define CONTACT_CURRENT_NO_MAIN
#include "contact_current_probe.cpp"
#include <array>
#include <string>

struct Site {int v; double weight;};
using Points=std::array<vector<Site>,2>;
using Mass=std::array<double,2>;

double bump(double x) {
    return std::abs(x)>=1 ? 0 : std::exp(1-1/(1-x*x));
}
Points windows(int w,int levels) {
    Points result;
    for(int z=0;z<levels;++z)for(int y=0;y<w;++y)for(int x=0;x<w;++x) {
        int h=z<w?0:1;
        double a;
        if(w==1) { h=z%2; a=1; }
        else if(w==2) {
            if(z==1)continue;
            h=z==0?0:1; a=1;
        } else {
            double cz=h==0?.75:1.25;
            a=bump(8*((x+.5)/w-.5))*bump(8*((y+.5)/w-.5))*bump(8*((z+.5)/w-cz));
        }
        if(a>0)result[h].push_back({(z*w+y)*w+x,a});
    }
    for(auto& vs:result){
        double sum=0;for(auto s:vs)sum+=s.weight;
        for(auto& s:vs)s.weight/=sum;
    }
    return result;
}

struct WindowMass {
    vector<Mass> m;
    vector<int> touched;
    double cross=0, qx=0, qy=0, three_one=0;
    explicit WindowMass(int n):m(n) {}
    void scan(Components& c,const Points& sites) {
        for(int i:touched)m[i]={};
        touched.clear();
        for(int h=0;h<2;++h)for(auto s:sites[h]) {
            int i=c.root(s.v);
            if(m[i][0]+m[i][1]==0)touched.push_back(i);
            m[i][h]+=s.weight;
        }
        cross=qx=qy=three_one=0;
        for(int i:touched) {
            auto [x,y]=m[i];
            cross+=x*y;qx+=x*x;qy+=y*y;three_one+=x*x*x*y;
        }
    }
    std::pair<int,int> draw_pair(Components& c,const Points& points,std::mt19937_64& rng) {
        int cluster=-1;
        double r=std::generate_canonical<double,53>(rng)*cross;
        for(int i:touched)if(m[i][0]*m[i][1]>0) {
            cluster=i;r-=m[i][0]*m[i][1];if(r<=0)break;
        }
        int v[2]={-1,-1};
        for(int h=0;h<2;++h) {
            r=std::generate_canonical<double,53>(rng)*m[cluster][h];
            for(auto s:points[h])if(c.root(s.v)==cluster) {
                v[h]=s.v;r-=s.weight;if(r<=0)break;
            }
        }
        if(v[0]<0||v[1]<0)std::abort();
        return {v[0],v[1]};
    }
};

struct Fragment {
    vector<double> erased,child,first,second;
    vector<int> children;
    double direct=0,split=0,large_split=0,top_pair=0,root_mass=0;
    int large=0;
    std::array<double,3> best{};
    explicit Fragment(int n):erased(n),child(n),first(n),second(n){}
    void scan(Components& before,Components& after,const vector<unsigned char>& gone,
              const vector<Site>& support,const WindowMass& wm,double reference) {
        direct=split=large_split=top_pair=root_mass=0;large=0;best.fill(0);
        for(auto s:support) {
            int parent=before.root(s.v);
            if(gone[s.v]) {erased[parent]+=s.weight;root_mass+=s.weight;}
            else {
                int i=after.root(s.v);
                if(child[i]==0)children.push_back(i);
                child[i]+=s.weight;
            }
        }
        double retained_square=0;
        for(int i:children) {
            int parent=before.root(i);
            double a=child[i];retained_square+=a*a;
            if(a>first[parent]){second[parent]=first[parent];first[parent]=a;}
            else if(a>second[parent])second[parent]=a;
        }
        double remaining=0;
        for(int parent:wm.touched) {
            double full=wm.m[parent][0], kept=full-erased[parent];
            direct+=erased[parent]*(full+kept);remaining+=kept*kept;
            if(full>=.5*std::sqrt(wm.qx) && second[parent]>=.25*full) {
                ++large;
                // Guaranteed split loss from just the two largest daughters.
                large_split+=2*first[parent]*second[parent];
            }
            top_pair+=2*first[parent]*second[parent];
            if(reference>0)for(int j=0;j<3;++j) {
                double threshold=std::ldexp(std::sqrt(reference),j-4);
                if(second[parent]>=threshold)
                    best[j]=std::max(best[j],2*first[parent]*second[parent]);
            }
            erased[parent]=first[parent]=second[parent]=0;
        }
        split=std::max(0.,remaining-retained_square);
        if(direct< -1e-10||top_pair>split+1e-10||large_split>top_pair+1e-10)std::abort();
        for(int i:children)child[i]=0;
        children.clear();
    }
};

#ifndef ROOT_FRAGMENT_NO_MAIN
int main(int argc,char** argv) {
    if(argc!=6 && argc!=7)return 1;
    double reference=argc==7?std::atof(argv[6]):0;
    if(argc==7 && reference<=0)return 1;
    int w=std::atoi(argv[1]),chain=std::atoi(argv[2]),burn=std::atoi(argv[3]);
    int batches=std::atoi(argv[4]),steps=std::atoi(argv[5]);
    if((w!=1&&w!=2&&(w<8||w%8||w>64))||chain<0||burn<0||batches<1||steps<1)return 1;
    int levels=w==1?5:w==2?3:2*w;
    constexpr double beta=.221654626;
    Bits seed=0x7c914e391a3ULL+Bits(w)*971117+Bits(chain)*17077;
    std::mt19937_64 setup(seed), choose(setup());
    Sample red(w,levels-1,1,false,beta,setup(),chain%2==0);
    Sample blue(w,levels-1,1,false,beta,setup(),chain%2==0);
    Sample observer(w,levels-1,1,false,beta,setup(),chain%2==0);
    auto points=windows(w,levels);
    int n=red.volume;
    WindowMass red_mass(n), independent_mass(n);
    Components combined(n), cut(n);
    Fragment loss(n);
    vector<unsigned char> gone(n);
    for(int i=0;i<burn;++i){red.sweep();blue.sweep();observer.sweep();}
    std::cout<<std::setprecision(16);
    for(int b=0;b<batches;++b) {
        int positive=0,any_large=0;
        double sum_b=0,sum_b2=0,varf=0,mixed=0,qx=0,eq3=0;
        double total=0,direct=0,split=0,large_split=0,top=0,large_freq=0;
        double root_mass=0,occupancy_check=0;
        std::array<double,3> abs_freq{},abs_mass{};
        for(int j=0;j<steps;++j) {
            red.sweep();blue.sweep();observer.sweep();
            red_mass.scan(red.fk,points);independent_mass.scan(observer.fk,points);
            const double weight=red_mass.cross;
            sum_b+=weight;sum_b2+=weight*weight;
            const auto& m=independent_mass;
            varf+=m.qx+m.qy+2*m.cross;qx+=m.qx;mixed+=m.cross;
            eq3+=2*m.three_one+3*m.qx*(weight-m.cross);
            // Switching: G_xy times P^{xy,0}(z in the complete root) = G_xz G_zy.
            for(auto s:points[0]) occupancy_check+=s.weight
                *red_mass.m[red.fk.root(s.v)][0]*m.m[observer.fk.root(s.v)][1];
            if(weight==0)continue;
            ++positive;
            auto [x,y]=red_mass.draw_pair(red.fk,points,choose);
            combined.reset();
            red.add_current(combined,x,y);blue.add_current(combined);
            int h=combined.root(x);
            if(combined.root(y)!=h)std::abort();
            for(int i=0;i<n;++i)gone[i]=combined.root(i)==h;
            cut.reset();
            for(size_t e=0;e<observer.edges.size();++e)if(observer.open[e]) {
                auto [u,v]=observer.edges[e];
                if(!gone[u]&&!gone[v])cut.join(u,v);
            }
            loss.scan(observer.fk,cut,gone,points[0],m,reference);
            if(reference>0)for(int l=0;l<3;++l) {
                abs_freq[l]+=weight*(loss.best[l]>0);
                abs_mass[l]+=weight*loss.best[l];
            }
            direct+=weight*loss.direct;split+=weight*loss.split;
            total+=weight*(loss.direct+loss.split);
            large_split+=weight*loss.large_split;top+=weight*loss.top_pair;
            any_large+=loss.large>0;large_freq+=weight*(loss.large>0);
            root_mass+=weight*loss.root_mass;
        }
        std::cout<<w<<'\t'<<chain<<'\t'<<seed<<'\t'<<burn<<'\t'<<b<<'\t'<<steps
                 <<'\t'<<positive<<'\t'<<sum_b<<'\t'<<sum_b2<<'\t'<<varf<<'\t'<<qx
                 <<'\t'<<mixed<<'\t'<<eq3<<'\t'<<total<<'\t'<<direct<<'\t'<<split
                 <<'\t'<<large_split<<'\t'<<top<<'\t'<<any_large<<'\t'<<large_freq
                 <<'\t'<<root_mass<<'\t'<<occupancy_check;
        if(reference>0) {
            std::cout<<'\t'<<reference;
            for(int l=0;l<3;++l)std::cout<<'\t'<<abs_freq[l]<<'\t'<<abs_mass[l];
        }
        std::cout<<'\n';
    }
}
#endif

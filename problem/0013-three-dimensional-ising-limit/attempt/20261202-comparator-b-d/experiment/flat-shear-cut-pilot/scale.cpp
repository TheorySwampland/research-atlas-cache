#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>
#ifdef __APPLE__
#include <dispatch/dispatch.h>
#endif

using Vec=std::vector<double>;
template<class F> void tiles(int n, F f) {
    const int jobs=n>=(1<<18)?8:1;
#ifdef __APPLE__
    if (jobs>1) {
        auto job=[&](size_t j) { f(n*j/jobs,n*(j+1)/jobs); };
        auto call=[](void* p,size_t j) { (*static_cast<decltype(job)*>(p))(j); };
        dispatch_apply_f(jobs,dispatch_get_global_queue(QOS_CLASS_UTILITY,0),&job,call);
        return;
    }
#endif
    (void)jobs;
    f(0,n);
}
double dot(const Vec& a,const Vec& b) {
    // Individual reductions retain determinism even if transfer tiles run in parallel.
    double x=0;
    for(size_t i=0;i<a.size();++i) x+=a[i]*b[i];
    return x;
}
double norm(const Vec& a){return std::sqrt(dot(a,a));}

struct Model {
    int n,w,count,mask;
    double t,beta;
    Vec diag;
    Model(int n_,double b):n(n_),w(n*n),count(1<<(w-1)),mask(count-1),
         t(std::exp(-2*b)),beta(b),diag(count) {
        int row_heads=0;
        for(int y=0;y<n;++y) row_heads|=1<<(y*n);
        const int heads=row_heads, full=(1<<w)-1;
        tiles(count,[&](int lo,int hi){
            for(int s=lo;s<hi;++s){
                const int xrot=((s&~(heads<<(n-1)))<<1)|((s>>(n-1))&heads);
                const int yrot=((s<<n)&full)|(s>>(w-n));
                const int bad=__builtin_popcount(unsigned(s^xrot))
                             +__builtin_popcount(unsigned(s^yrot));
                // Divide D by its constant maximum to keep intermediate values bounded.
                diag[s]=std::exp(-beta*bad);
            }
        });
    }
    void K(Vec& a,int parity) const {
        for(int j=0;j<w-1;++j){
            const int h=1<<j;
            tiles(count/2,[&](int lo,int hi){
                for(int q=lo;q<hi;){
                    int i=((q&~(h-1))<<1)|(q&(h-1));
                    const int end=i+std::min(hi-q,h-(q&(h-1)));
                    q+=end-i;
                    for(;i<end;++i){
                        const double x=a[i],y=a[i+h];
                        a[i]=x+t*y; a[i+h]=t*x+y;
                    }
                }
            });
        }
        tiles(count/2,[&](int lo,int hi){
            for(int s=lo;s<hi;++s){
                const int r=s^mask;
                const double x=a[s],y=a[r];
                a[s]=x+parity*t*y; a[r]=y+parity*t*x;
            }
        });
    }
    void evolve(Vec& a,int parity,double scale=1) const {
        tiles(count,[&](int lo,int hi){for(int s=lo;s<hi;++s)a[s]*=diag[s];});
        K(a,parity);
        tiles(count,[&](int lo,int hi){for(int s=lo;s<hi;++s)a[s]*=diag[s]/scale;});
    }
    Vec current(const Vec& a,int parity,double lambda) const {
        Vec result(count);
        const double c=beta/(2*std::sinh(2*beta));
        tiles(count,[&](int lo,int hi){
            for(int s=lo;s<hi;++s){
                double z=0;
                for(int j=0;j<w;++j){
                    int x=j%n, l=j+(x? -1:n-1), r=j+(x==n-1?1-n:1);
                    int diff=((s>>r)&1)-((s>>l)&1);
                    if(!diff)continue;
                    int q=j==w-1?s^mask:s^(1<<j);
                    double sign=j==w-1?parity:1;
                    z+=sign*(1-2*((s>>j)&1))*diff*diag[q]*a[q];
                }
                // The coefficient at the input configuration is odd under the flipped spin.
                result[s]=-2*c*z;
            }
        });
        K(result,parity);
        tiles(count,[&](int lo,int hi){for(int s=lo;s<hi;++s)result[s]*=diag[s]/lambda;});
        return result;
    }
    Vec magnetic(const Vec& psi,int my,bool difference) const {
        const double k=2*std::acos(-1.)/n;
        std::vector<Vec> row(n,Vec(1<<n));
        for(int y=0;y<n;++y)for(int b=0;b<(1<<n);++b)for(int x=0;x<n;++x){
            const double angle=k*(x+my*y);
            row[y][b]+=(1-2*((b>>x)&1))*(difference?std::sin(k)*std::sin(angle):std::cos(angle));
        }
        Vec a(count);
        tiles(count,[&](int lo,int hi){
            for(int s=lo;s<hi;++s){
                double f=0;
                for(int y=0;y<n;++y)f+=row[y][(s>>(y*n))&((1<<n)-1)];
                a[s]=psi[s]*f;
            }
        });
        return a;
    }
};

int main(int argc,char** argv){
    if(argc!=3)return 2;
    const int n=std::stoi(argv[1]);
    if(n<3||n>5)return 2;
    const Model m(n,std::stod(argv[2]));
    Vec psi(m.count,1/std::sqrt(double(m.count))),perron_tmp(m.count);
    double lambda=0, residual=1;
    int iteration=0;
    for(;iteration<200;++iteration){
        perron_tmp=psi;
        m.evolve(perron_tmp,+1);
        lambda=norm(perron_tmp);
        double err=0;
        for(int s=0;s<m.count;++s){
            perron_tmp[s]/=lambda;
            const double u=perron_tmp[s]-psi[s];err+=u*u;
        }
        psi.swap(perron_tmp);
        residual=std::sqrt(err);
        if(residual<3e-13)break;
    }
    if(residual>3e-12)return 1;
    std::cout<<std::setprecision(12)<<"N="<<n<<" beta="<<m.beta
             <<" iterations="<<iteration+1<<" residual="<<residual<<std::endl;
    Vec source=m.current(psi,+1,lambda);
    const int j=n,L=2*j+1,q=j/2;
    // Propagate the three even source depths for the two-null correction once.
    Vec Z=source,zl,z0,zr;
    for(int a=1;a<=j+q;++a){
        m.evolve(Z,+1,lambda);
        if(a==j-q) zl=Z;
        if(a==j) z0=Z;
        if(a==j+q) zr=Z;
    }
    Z.clear();Z.shrink_to_fit();source.clear();source.shrink_to_fit();
    for(int my:{0,1}){
        Vec f=m.magnetic(psi,my,false),g=m.magnetic(psi,my,true);
        const double normalization=norm(f);
        for(int s=0;s<m.count;++s){f[s]/=normalization;g[s]/=normalization;}
        Vec F=f,G=g,Fl,Gl;
        double bare0=0,bare1=0;
        // A uniform scalar scaling on the two odd probe propagators protects the ratios.
        const double scale=0.6;
        for(int a=1;a<=L;++a){
            m.evolve(F,-1,lambda*scale);m.evolve(G,-1,lambda*scale);
            if(a==j-q){Fl=F;Gl=G;}
            if(a==j){
                const Vec CF=m.current(F,-1,lambda),CG=m.current(G,-1,lambda);
                bare0=dot(F,CG)-dot(G,CF);
            }
            if(a==j+q){
                const Vec CF=m.current(F,-1,lambda),CG=m.current(G,-1,lambda);
                bare1=dot(Fl,CG)-dot(Gl,CF);
                Fl.clear();Fl.shrink_to_fit();Gl.clear();Gl.shrink_to_fit();
            }
        }
        const double target=-2*scale*dot(g,G);
        Vec h(m.count),tail(m.count);
        for(int s=0;s<m.count;++s)tail[s]=(f[s]*G[s]-g[s]*F[s])/psi[s];
        const double stationary=dot(tail,psi);
        for(int s=0;s<m.count;++s)tail[s]-=stationary*psi[s];
        h=tail;
        const double rhs=std::max(norm(tail),1e-250);
        double err=1;
        for(int i=0;i<100;++i){
            for(int b=0;b<L;++b)m.evolve(tail,+1,lambda);
            const double leak=dot(tail,psi);
            for(int s=0;s<m.count;++s){tail[s]-=leak*psi[s];h[s]+=tail[s];}
            err=norm(tail)/rhs;
            if(err<1e-11)break;
        }
        if(err>1e-10)return 1;
        const double cor0=2*scale*dot(h,z0),cor1=scale*(dot(h,zl)+dot(h,zr));
        std::cout<<"my="<<my<<" j="<<j<<" q="<<q
                 <<" exact="<<target*std::pow(scale,L-1)
                 <<" bare_center="<<bare0/target
                 <<" center="<<(bare0-cor0)/target
                 <<" offset="<<(bare1-cor1)/target
                 <<" poisson_tail="<<err<<std::endl;
    }
}

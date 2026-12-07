// Exact tensor-product transfer contraction; no stochastic sampling.
// clang++ -std=c++17 -O3 run.cpp -o ward && ./ward 4 4
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>

using Vec = std::vector<double>;
double dot(const Vec& a, const Vec& b) {
    double s=0;
    for (size_t i=0;i<a.size();++i) s += a[i]*b[i];
    return s;
}
void axpy(Vec& a, double s, const Vec& b) {
    for (size_t i=0;i<a.size();++i) a[i]+=s*b[i];
}
void scale(Vec& a,double s) { for(double& x:a) x*=s; }
double norm(const Vec& a) { return std::sqrt(dot(a,a)); }
int spin(size_t x,int bit) { return ((x>>bit)&1) ? -1:1; }

struct Cylinder {
    int w,h,n;
    size_t dim;
    double beta, stay, change, lambda=1;
    Vec d, v;
    double perron_error;
    std::vector<int> right, up;
    Cylinder(int w_,int h_,double b):w(w_),h(h_),n(w*h),
      dim(size_t(1)<<n),beta(b),stay(1/(1+std::exp(-2*b))),change(1-stay),
      d(dim),v(dim,1/std::sqrt(dim)),right(n),up(n) {
        for (int y=0;y<h;y++) for (int x=0;x<w;x++) {
            int i=x+w*y;
            right[i]=(x+1)%w+w*y;
            up[i]=x+w*((y+1)%h);
        }
        for(size_t s=0;s<dim;s++){
            int energy=0;
            for(int i=0;i<n;i++) energy+=spin(s,i)*(spin(s,right[i])+spin(s,up[i]));
            d[s]=std::exp(.5*beta*(energy-2*n));
        }
        for(int it=0;it<1200;it++) {
            Vec z=transfer(v);
            lambda=dot(v,z);
            scale(z,1/lambda);
            Vec e=z; axpy(e,-1,v);
            perron_error=norm(e);
            if(perron_error<1e-13) return;
            scale(z,1/norm(z)); v.swap(z);
        }
        throw std::runtime_error("Perron iteration");
    }
    void k(Vec& z) const {
        for(int j=0;j<n;j++) {
            size_t step=size_t(1)<<j;
            for(size_t i=0;i<dim;i+=2*step) for(size_t k=0;k<step;k++){
                size_t l=i+k,r=l+step;
                double x=z[l],y=z[r];
                z[l]=stay*x+change*y;
                z[r]=change*x+stay*y;
            }
        }
    }
    Vec transfer(Vec x) const {
        for(size_t s=0;s<dim;s++) x[s]*=d[s];
        k(x);
        for(size_t s=0;s<dim;s++) x[s]*=d[s];
        return x;
    }
    Vec p(Vec x,int m) const {
        for(int j=0;j<m;j++) { x=transfer(std::move(x)); scale(x,1/lambda); }
        return x;
    }
    Vec shear(const Vec& x) const {
        Vec out(dim);
        for(int j=0;j<n;j++){
            int r=right[j];
            Vec a(dim),b(dim);
            for(size_t s=0;s<dim;s++){
                a[s]=d[s]*spin(s,r)*x[s];
                b[s]=d[s]*spin(s,j)*x[s];
            }
            k(a); k(b);
            for(size_t s=0;s<dim;s++) out[s]+=d[s]*(spin(s,j)*a[s]-spin(s,r)*b[s]);
        }
        scale(out,beta/(2*lambda));
        return out;
    }
    // Exact centered endpoint sine of translation with orientation shared by shear.
    Vec sine(const Vec& x) const {
        Vec out(dim);
        for(size_t s=0;s<dim;s++){
            size_t r=0,l=0;
            for(int y=0;y<h;y++) for(int j=0;j<w;j++){
                int i=j+w*y;
                r|=((s>>i)&1)<<((j+1)%w+w*y);
                l|=((s>>i)&1)<<((j+w-1)%w+w*y);
            }
            out[s]=.5*(x[r]-x[l]);
        }
        return out;
    }
    void center(Vec& z) const { axpy(z,-dot(v,z),v); }
    Vec source(bool sin,int harmonic) const {
        Vec s(dim);
        const double k0=2*harmonic*std::acos(-1.0)/w;
        for(size_t x=0;x<dim;x++){
            double f=0;
            for(int i=0;i<n;i++) f+=spin(x,i)*(sin? std::sin(k0*(i%w)):std::cos(k0*(i%w)));
            s[x]=f*v[x]/n;
        }
        return s;
    }
    // Coordinates are v times the corresponding conditional expectations.
    Vec wedge_mean(const Vec& f,const Vec& g,int N) const {
        Vec q=p(f,N), r=p(g,N), z(dim);
        for(size_t i=0;i<dim;i++) z[i]=(f[i]*r[i]-g[i]*q[i])/v[i];
        center(z);
        return z;
    }
    Vec solve(Vec b,int N,double& residual) const {
        center(b);
        Vec x(dim),r=b,d0=b;
        const double target=std::max(1e-24,norm(b)*1e-11);
        for(int j=0;j<200;j++){
            if(norm(r)<target) {
                Vec check=p(x,N); axpy(check,-1,x); axpy(check,1,b); center(check);
                residual=norm(check);
                return x;
            }
            Vec Ad=d0, q=p(d0,N);
            axpy(Ad,-1,q); center(Ad);
            double rr=dot(r,r), den=dot(d0,Ad);
            if(!(den>0)) throw std::runtime_error("CG positivity");
            double alpha=rr/den;
            axpy(x,alpha,d0); axpy(r,-alpha,Ad); center(r);
            scale(d0,dot(r,r)/rr); axpy(d0,1,r);
        }
        throw std::runtime_error("Poisson solve");
    }
};

int main(int argc,char** argv) {
    if(argc!=3 && argc!=5 && argc!=6) return 2;
    int w=std::stoi(argv[1]), h=std::stoi(argv[2]);
    if(w<3||h<3||w*h>20) return 2;
    Cylinder c(w,h,0.221654626);
    int H=argc>=5?std::stoi(argv[3]):w/2, b=argc>=5?std::stoi(argv[4]):w;
    int harmonic=argc==6?std::stoi(argv[5]):1;
    if(H<0 || b<2 || harmonic<1 || 2*harmonic>=w) return 2;
    int N=2*H+1;
    Vec f=c.source(false,harmonic),g=c.source(true,harmonic);
    Vec zv=c.p(c.shear(c.v),H); c.center(zv);
    const double positive_endpoint=2*dot(c.p(f,2*b+N),c.sine(g));
    double first=0;
    std::vector<int> shifts{0,b/2,b-1};
    shifts.erase(std::unique(shifts.begin(),shifts.end()),shifts.end());
    for (int delta: shifts) {
        Vec fp=c.p(f,b+delta),fm=c.p(f,b-delta),gp=c.p(g,b+delta),gm=c.p(g,b-delta);
        Vec z=c.wedge_mean(fp,gm,N); axpy(z,1,c.wedge_mean(fm,gp,N)); scale(z,.5);
        Vec Fp=c.p(fp,H), Fm=c.p(fm,H), Gp=c.p(gp,H), Gm=c.p(gm,H);
        double raw=dot(Fp,c.shear(Gm))+dot(Fm,c.shear(Gp));
        double residual=0;
        Vec inv=c.solve(z,N,residual);
        double correction=2*dot(zv,inv);
        double ratio=(raw-correction)/positive_endpoint;
        Vec mode=Fm; scale(mode,1/norm(mode));
        Vec next=c.p(mode,1); double rayleigh=dot(mode,next);
        axpy(next,-rayleigh,mode); double mode_res=norm(next)/rayleigh;
        if(delta==0) first=ratio;
        std::cout <<std::setprecision(13)<<w<<'\t'<<h<<'\t'<<H<<'\t'<<b<<'\t'<<delta<<'\t'<<harmonic
                  <<'\t'<<positive_endpoint<<'\t'<<raw<<'\t'<<correction
                  <<'\t'<<ratio<<'\t'<<ratio/first-1
                  <<'\t'<<mode_res<<'\t'<<c.perron_error<<'\t'<<residual<<'\n';
    }
}

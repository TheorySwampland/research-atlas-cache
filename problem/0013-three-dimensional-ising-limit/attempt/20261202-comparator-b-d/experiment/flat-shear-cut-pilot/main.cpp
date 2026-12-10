#include <algorithm>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using Vec = std::vector<double>;

double dot(const Vec& a, const Vec& b) {
    return std::inner_product(a.begin(), a.end(), b.begin(), 0.0);
}
double norm(const Vec& a) { return std::sqrt(dot(a, a)); }
Vec times(Vec a, const Vec& b) {
    for (size_t i=0; i<a.size(); ++i) a[i] *= b[i];
    return a;
}

struct Cylinder {
    int nx, ny, n, count;
    double beta, cross;
    Vec diagonal;
    std::vector<Vec> spin;
    std::vector<int> next;
    Cylinder(int nx_, int ny_, double beta_):
        nx(nx_), ny(ny_), n(nx*ny), count(1<<n), beta(beta_),
        cross(std::exp(-2*beta)), diagonal(count), spin(n, Vec(count)), next(n) {
        for (int j=0; j<n; ++j) {
            next[j] = j-j%nx+(j+1)%nx;
            for (int s=0; s<count; ++s) spin[j][s] = 1-2*((s>>j)&1);
        }
        for (int s=0; s<count; ++s) {
            int u=0;
            for (int j=0; j<n; ++j) {
                u += spin[j][s]*(spin[next[j]][s]+spin[(j+nx)%n][s]);
            }
            diagonal[s]=std::exp(beta*u/2);
        }
    }
    Vec K(Vec a) const {
        // Same transfer after removing the constant exp(beta*n) from K.
        for (int j=0; j<n; ++j) {
            const int h=1<<j;
            for (int b=0; b<count; b+=2*h) for (int i=b; i<b+h; ++i) {
                double x=a[i], y=a[i+h];
                a[i]=x+cross*y; a[i+h]=cross*x+y;
            }
        }
        return a;
    }
    Vec T(const Vec& a) const { return times(diagonal, K(times(diagonal,a))); }

    Vec B(const Vec& input) const {
        // Direct physical two-slice signed bond score, not the commutator.
        Vec a=times(diagonal,input), out(count);
        for (int j=0; j<n; ++j) {
            Vec right=K(times(a,spin[next[j]])), left=K(times(a,spin[j]));
            for (int s=0;s<count;++s) out[s]+=spin[j][s]*right[s]-spin[next[j]][s]*left[s];
        }
        for (int s=0;s<count;++s) out[s]*=diagonal[s]*beta/2;
        return out;
    }
};

int main(int argc, char** argv) {
    if (argc!=4 && argc!=5) return 2;
    const int nx=std::stoi(argv[1]), ny=std::stoi(argv[2]);
    if (nx<3 || ny<3 || nx>6 || ny>6 || nx*ny>16) return 2;
    const Cylinder c(nx,ny,std::stod(argv[3]));
    Vec perron(c.count,1/std::sqrt(double(c.count)));
    double lambda=0, r=1;
    for (int iteration=0;iteration<10000;++iteration) {
        Vec z=c.T(perron);
        lambda=norm(z);
        r=0;
        for (int s=0;s<c.count;++s) {
            z[s]/=lambda;
            r+=std::pow(z[s]-perron[s],2);
        }
        perron.swap(z);
        if (std::sqrt(r)<3e-15) break;
    }
    Vec residual=c.T(perron);
    for (int s=0;s<c.count;++s) residual[s]=residual[s]/lambda-perron[s];
    if (norm(residual)>1e-12) return 1;
    const auto advance=[&](Vec a, int depth) {
        for (int j=0;j<depth;++j) {
            a=c.T(a);
            for (double& x:a) x/=lambda;
        }
        return a;
    };
    Vec source=c.B(perron);
    for (double& x:source) x/=lambda;
    const double k=2*std::acos(-1.0)/nx;
    const int y_mode=argc==5?std::stoi(argv[4]):0;
    const double ky=2*std::acos(-1.0)*y_mode/ny;
    Vec f(c.count), g(c.count);
    for (int s=0;s<c.count;++s) {
        for (int j=0;j<c.n;++j) {
            const double phase=k*(j%nx)+ky*(j/nx);
            f[s]+=std::cos(phase)*c.spin[j][s];
            g[s]+=std::sin(k)*std::sin(phase)*c.spin[j][s];
        }
        f[s]*=perron[s]; g[s]*=perron[s];
    }
    const double same=norm(f);
    for (int s=0;s<c.count;++s) { f[s]/=same; g[s]/=same; }
    std::vector<Vec> F{f},G{g};
    for (int j=1;j<=18;++j) {
        F.push_back(c.T(F.back())); G.push_back(c.T(G.back()));
        for (double& x:F.back()) x/=lambda;
        for (double& x:G.back()) x/=lambda;
    }
    std::cout<<std::setprecision(12)<<"case "<<nx<<'x'<<ny<<" beta="<<c.beta
             <<" y_mode="<<y_mode<<" relative_perron_residual="<<norm(residual)<<'\n';
    for (int j:{2,3,5,8}) {
        const int length=2*j+1;
        Vec testwall(c.count);
        for (int i=0;i<c.count;++i) {
            testwall[i]=(f[i]*G[length][i]-g[i]*F[length][i])/perron[i];
        }
        // Center away roundoff in the stationary mode; solve (I-P^L)h=testwall.
        const double stationary=dot(testwall,perron);
        for (int i=0;i<c.count;++i) testwall[i]-=stationary*perron[i];
        Vec h=testwall, tail=testwall;
        double relative_tail=1;
        for (int step=0;step<160;++step) {
            tail=advance(tail,length);
            const double leak=dot(tail,perron);
            for (int i=0;i<c.count;++i) {
                tail[i]-=leak*perron[i]; h[i]+=tail[i];
            }
            relative_tail=norm(tail)/std::max(norm(testwall),1e-250);
            if (relative_tail<1e-13) break;
        }
        assert(relative_tail<1e-12);
        const double target=-2*dot(G[0],G[2*j+1]);
        const auto read=[&](int q) {
            const int l=j-q, m=j+q;
            return (dot(F[l],c.B(G[m]))-dot(G[l],c.B(F[m])))/lambda;
        };
        const auto projected=[&](int q) {
            const Vec left=advance(source,j-q), right=advance(source,j+q);
            return read(q)-dot(h,left)-dot(h,right);
        };
        const double a=read(0), b=read(1), mirror=read(-1);
        const double displaced=read(j-1);
        std::cout<<"j="<<j<<" target="<<target
                 <<" centered_ratio="<<a/target
                 <<" one_step_ratio="<<b/target
                 <<" near_ratio="<<displaced/target
                 <<" two_null_center="<<projected(0)/target
                 <<" two_null_half="<<projected(j/2)/target
                 <<" two_null_near="<<projected(j-1)/target
                 <<" poisson_tail="<<relative_tail
                 <<" mirror_error="<<std::abs((b-mirror)/target)<<'\n';
    }
}

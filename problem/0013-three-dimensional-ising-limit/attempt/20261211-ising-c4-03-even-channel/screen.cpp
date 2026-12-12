// Small-graph search for negative mixed coefficients of phi(x-y)/(phi(x)phi(y)).
// Each variable occurs once. Integer high temperature edge parameters are k/16.
#include <vector>
#include <random>
#include <iostream>
#include <algorithm>
#include <iomanip>
#include <cstdlib>
#include <cmath>
using namespace std;
int main(int argc,char**argv) {
    int n=atoi(argv[1]), trials=atoi(argv[2]);
    mt19937 rng(314159);
    int N=1<<n;
    vector<int> bits(N),sg(N);
    for (int i=1;i<N;i++) bits[i]=bits[i>>1]+(i&1);
    for (int i=0;i<N;i++) sg[i]=((bits[i]/2)&1)?-1:1;
    vector<long double> m(N),q(N);
    for(int t=0;t<trials;t++) {
        fill(m.begin(),m.end(),0);
        m[0]=1;
        vector<pair<int,int>> edge;
        for (int i=1;i<n;i++) for (int j=0;j<i;j++) {
            if(j+1<i&&rng()%100>20+5*(t%10)) continue;
            int w=1+rng()%15;
            int b=(1<<i)|(1<<j);
            edge.emplace_back(b,w);
            for (int z=0;z<N;z++) if(z<(z^b)) {
                auto a=m[z],c=m[z^b];
                m[z]=a+c*w/16;m[z^b]=c+a*w/16;
            }
        }
        auto z0=m[0]; for(auto&x:m) x/=z0;
        q[0]=1;
        for(int i=1;i<N;i++) if(!(bits[i]&1)) {
            q[i]=0;
            for(int j=i;j;j=(j-1)&i) q[i]-=m[j]*sg[j]*q[i^j];
        }
        for(int a=1;a<N;a++) {
            if(bits[a]<3)continue;
            for(int b=(N-1)^a;b>=a&&b;b=(b-1)&((N-1)^a)) {
                if((bits[a]^bits[b])&1 || bits[b]<3)continue;
                long double val=0,absval=0;
                for(int i=a;;i=(i-1)&a){
                    if(q[a^i]!=0){
                        for(int j=b;;j=(j-1)&b){
                            long double u=sg[i]*sg[j]*q[a^i]*q[b^j]*m[i^j];
                            val+=u;absval+=abs(u);
                            if(!j)break;
                        }
                    }
                    if(!i)break;
                }
                if(val<-1.e-13L*absval) {
                    cout<<setprecision(16)<<n<<" "<<t<<" "<<a<<" "<<b<<" "<<val<<" "<<absval<<"\n";
                    for(auto [k,w]:edge) cout<<k<<" "<<w<<"\n";
                    return 1;
                }
            }
        }
    }
    cout<<"n="<<n<<" trials="<<trials<<" no negative witness (floating point)\n";
}

#define WIDTH_CHECK_ONLY
#include "axial_width_trace.cpp"

// Independent sum of all spin assignments. A nonnegative label imposes one
// equality class; separate classes retain their relative sign.
double brute(const std::vector<std::pair<Edge,int>>& edges,const std::vector<Mass>& mass,
             double beta,const std::vector<int>& label){
    double partition=0,numerator=0;
    const int n=mass.size();
    for(int mask=0;mask<(1<<n);++mask){
        int first[2]={0,0};bool allowed=true;
        auto spin=[&](int u){return ((mask>>u)&1)?1:-1;};
        double x=0,y=0,energy=0;
        for(int u=0;u<n;++u){
            int s=spin(u);x+=s*mass[u][0];y+=s*mass[u][1];
            if(label[u]<0)continue;
            int& flag=first[label[u]];
            if(flag && flag!=s){allowed=false;break;}
            flag=s;
        }
        if(!allowed)continue;
        for(auto [e,m]:edges)energy+=spin(e.u)*spin(e.v)*beta*m;
        double w=std::exp(energy);partition+=w;numerator+=w*x*y;
    }
    return numerator/partition;
}
int main(){
    Random rng{829042};
    int strict=0;
    for(int c=0;c<160;++c){
        const int n=8;
        const double beta=0.065+0.035*(c%5);
        std::vector<std::pair<Edge,int>> edges;
        std::vector<Mass> mass(n);
        for(int u=0;u<n;++u){
            mass[u]={double(rng()%6+1),double(rng()%6+1)};
            for(int v=0;v<u;++v)if(v+1==u || rng()%3!=0)
                edges.push_back({{u,v},int(1+rng()%3)});
        }
        const double physical=brute(edges,mass,beta,std::vector<int>(n,-1));
        for(int width:{1,2,4,7}){
            std::vector<int> label_one,label_two;
            auto one=component_trace(edges,mass,beta,width,false,&label_one);
            auto two=component_trace(edges,mass,beta,width,true,&label_two);
            const double tol=1e-9;
            assert(std::abs(one.upper-brute(edges,mass,beta,label_one))<tol);
            assert(std::abs(two.upper-brute(edges,mass,beta,label_two))<tol);
            assert(physical<=two.upper+tol && two.upper<=one.upper+tol);
            if(width==7)assert(std::abs(two.upper-physical)<tol);
            if(two.upper+tol<one.upper)++strict;
        }
    }
    assert(strict>0);std::cout<<"160 graphs x 4 widths; "<<strict<<" strict group corrections\n";
}

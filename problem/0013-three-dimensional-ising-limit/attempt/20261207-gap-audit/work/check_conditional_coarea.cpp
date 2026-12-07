// Test production DFS, first/second moments, union mask trace and physical distance.
#define CONDITIONAL_COAREA_NO_MAIN
#include "conditional_coarea.cpp"
using Group=std::array<int,4>;
Group groups(int mask,int removed){
    Components cc(4);int e=0;
    for(int i=0;i<4;++i)for(int j=i+1;j<4;++j,++e)
        if((mask>>e&1)&&!(removed>>i&1)&&!(removed>>j&1))cc.join(i,j);
    Group g{};for(int i=0;i<4;++i)g[i]=cc.root(i);return g;
}
void install(Colour& s,int mask){
    s.fk.edges.clear();s.fk.open.clear();s.fk.fk.reset();int e=0;
    for(int i=0;i<4;++i)for(int j=i+1;j<4;++j,++e){
        s.fk.edges.emplace_back(i,j);s.fk.open.push_back((mask>>e)&1);
        if(mask>>e&1)s.fk.fk.join(i,j);
    }
}
int main(){
    Colour a(8,1,false),b(8,2,true);CutDistance dist(8);
    vector<Site> f={{0,1},{1,2},{2,3},{3,5}};
    for(int i=0;i<64;++i)for(int j=0;j<64;++j){
        install(a,i);install(b,j);Group ds=groups(i&j,0),g1=groups(i,0),g2=groups(j,0);
        vector<int> roots(a.n);for(int v=0;v<a.n;++v)roots[v]=v<4?ds[v]:v;
        dist.reset(roots); a.build(roots,f);b.build(roots,f);
        std::map<Cell,vector<int>> cells;
        for(int v=0;v<4;++v)if(a.cut_weight[v]&&b.cut_weight[v])
            cells[{a.fk.fk.root(v),b.fk.fk.root(v)}].push_back(v);
        Result total;std::array<Weight,8> far{};
        for(auto& [k,c]:cells)integrate(total,a,b,k,c,&dist,&far);
        Weight first=0,second=0,yes=0;
        std::array<Weight,4> distant{};
        for(int x=0;x<4;++x)for(int y=0;y<4;++y)if(g1[x]==g1[y])
            for(int s=0;s<4;++s)for(int t=0;t<4;++t)if(g2[s]==g2[t]){
                int count=0;std::array<bool,4> seen{};
                Weight weight=f[x].weight*f[y].weight*f[s].weight*f[t].weight;
                for(int d=0;d<4;++d)if(ds[d]==d){
                    int rm=0,sd=10;
                    for(int v=0;v<4;++v)if(ds[v]==d){
                        rm|=1<<v;
                        for(int term:{x,y,s,t})sd=std::min(sd,std::abs(v-term));
                    }
                    if(rm&((1<<x)|(1<<y)|(1<<s)|(1<<t)))continue;
                    Group left=groups(i,rm),right=groups(j,rm);
                    if(left[x]!=left[y]&&right[s]!=right[t]){
                        ++count;for(int r=0;r<4;++r)seen[r]=seen[r]||(sd>=(8+(32>>r)-1)/(32>>r));
                    }
                }
                first+=weight*count;second+=weight*count*count;if(count)yes+=weight;
                for(int r=0;r<4;++r)if(seen[r])distant[r]+=weight;
            }
        if(first!=total.first||second!=total.second||yes!=total.traced||yes!=total.upper||
           total.cauchy>yes+1e-11L)std::abort();
        for(int r=0;r<4;++r)if(distant[r]!=far[2*r]||distant[r]!=far[2*r+1])std::abort();
    }
    std::cout<<"Production coarea and all four distance gates verified on 4096 four-site graph pairs.\n";
}

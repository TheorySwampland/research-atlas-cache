// Independent spin enumeration before and after a brute-force graph-theoretic bridge test.
#define TREE_CHECK_ONLY
#include "axial_bridge_tree.cpp"

int main(){
    const int n=5;
    const std::vector<Edge> possible{{0,1},{0,1},{1,2},{2,3},{3,4},{0,4},{1,4},{0,2}};
    std::vector<Mass> mass{{.25,.125},{.25,0},{.25,.25},{.125,.375},{.125,.25}};
    int cases=0;
    for(int mask=0;mask<(1<<possible.size());++mask){
        std::vector<Edge> edges;
        for(int e=0;e<int(possible.size());++e)if(mask>>e&1)edges.push_back(possible[e]);
        std::vector<bool> hard(edges.size());
        for(int remove=0;remove<int(edges.size());++remove){
            Components c(n);
            for(int e=0;e<int(edges.size());++e)if(e!=remove)c.join(edges[e].u,edges[e].v);
            hard[remove]=c.root(edges[remove].u)==c.root(edges[remove].v);
        }
        double z=0,numerator=0,zh=0,numerator_h=0;
        for(int signs=0;signs<(1<<n);++signs){
            double w=1,x=0,y=0;bool allowed=true;
            for(int s=0;s<n;++s){int sign=(signs>>s&1)?1:-1;x+=mass[s][0]*sign;y+=mass[s][1]*sign;}
            for(int e=0;e<int(edges.size());++e){
                bool equal=((signs>>edges[e].u)^(signs>>edges[e].v))%2==0;
                if(equal)w*=2;else if(hard[e])allowed=false;
            }
            z+=w;numerator+=w*x*y;
            if(allowed){zh+=w;numerator_h+=w*x*y;}
        }
        auto value=bridge_score(edges,mass,1./3);
        assert(std::abs(value.upper-numerator_h/zh)<1e-12);
        assert(value.upper+1e-12>=numerator/z && value.upper+1e-12>=value.same_block);
        ++cases;
    }
    std::cout<<"verified all "<<cases<<" multigraphs by spin trace\n";
}

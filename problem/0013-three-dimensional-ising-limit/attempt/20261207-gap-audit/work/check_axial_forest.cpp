// Exhaust the physical FK law and independent chord uniforms on small multigraphs.
// Fixed complete records may be read in an arbitrary order by expose_chords.
#define FOREST_CHECK_ONLY
#include "axial_forest_trace.cpp"

int main(){
    const std::vector<Edge> possible{{0,1},{0,1},{1,2},{2,0},{2,3},{3,4},{4,2},{1,4}};
    const std::vector<Mass> mass{{.4,0},{.2,.1},{.3,.2},{.1,.5},{0,.2}};
    const double p=.5, t=p/(2-p);
    int cases=0;
    for(int mask=0;mask<(1<<possible.size());mask++){
        std::vector<Edge> e;
        for(int j=0;j<int(possible.size());j++)if(mask>>j&1)e.push_back(possible[j]);
        int m=e.size(); double Z=0,fk=0,bond=0,terminal[2]={},blind_terminal=0;
        std::array<double,9> lower[2]{},upper[2]{},rank[2]{};
        double tilt=0,tilted_leg=0,partial=0,partial_leg=0,partial_partition=0;
        for(int obs=0;obs<(1<<m);obs++){
            ForestState q;q.mass=mass;
            Components c(mass.size());
            for(int j=0;j<m;j++){
                bool on=(obs>>j)&1;
                if(on)c.join(e[j].u,e[j].v);
                q.edges.push_back({e[j].u,e[j].v,on,on});
            }
            int components=0;
            double hit=0;
            for(size_t u=0;u<mass.size();u++){
                if(c.root(u)==int(u))components++;
                for(size_t v=0;v<mass.size();v++)if(c.root(u)==c.root(v))hit+=mass[u][0]*mass[v][1];
            }
            double factor=std::ldexp(1.,components);
            Z+=factor;fk+=factor*hit;bond+=hit;
            partial_partition+=std::pow(1.5,components);
            for(int edit=0;edit<2;edit++){
                auto state=q;
                double weight=edit?1:factor;
                for(int l=0;l<=m;l++){
                    auto step=expose_chords(state,t,edit);
                    for(int k=l;k<=m;k++){
                        lower[edit][k]+=weight*step.lower;
                        upper[edit][k]+=weight*step.upper;
                        rank[edit][k]+=weight*step.excess;
                        if(step.excess)break;
                    }
                    if(!step.excess){
                        terminal[edit]+=weight*step.lower;
                        if(edit){
                            std::vector<Edge> tree;
                            for(auto b:state.edges)tree.push_back({b.u,b.v});
                            blind_terminal+=bridge_score(tree,state.mass,p).upper;
                            double w=std::pow(2-p,tree.size());
                            tilt+=w; tilted_leg+=w*step.lower;
                            double w_partial=std::pow(p+1.5*(1-p),tree.size());
                            partial+=w_partial; partial_leg+=w_partial*step.lower;
                        }
                        break;
                    }
                    state=std::move(step.next);
                }
            }
        }
        double count=1<<m;
        Components initial(mass.size());for(auto bond:e)initial.join(bond.u,bond.v);
        int initial_components=0;for(int u=0;u<int(mass.size());u++)if(initial.root(u)==u)initial_components++;
        int tree_size=int(mass.size())-initial_components;
        int rank0=m-tree_size;
        assert(std::abs(tilt*std::pow(2.,initial_components)-Z)<1e-8);
        assert(std::abs(partial*std::pow(1.5,initial_components)-partial_partition)<1e-8);
        assert((tilt/count)/std::pow(2-p,tree_size)+1e-11>=std::pow(1-p+p/2,rank0));
        assert((partial/count)/std::pow(p+1.5*(1-p),tree_size)+1e-11>=std::pow(1-p+p/1.5,rank0));
        assert(std::abs(terminal[0]/Z-fk/Z)<1e-11);
        assert(fk/Z<=terminal[1]/count+1e-11 && terminal[1]/count<=bond/count+1e-11);
        assert(std::abs(blind_terminal/count-bond/count)<1e-11);
        assert(std::abs(tilted_leg/tilt-fk/Z)<1e-11);
        assert(partial_leg/partial+1e-11>=fk/Z);
        for(int k=0;k<=m;k++)for(int edit=0;edit<2;edit++){
            assert(lower[edit][k]<=terminal[edit]+1e-8 && upper[edit][k]+1e-8>=terminal[edit]);
            if(k)assert(rank[edit][k]<=p*rank[edit][k-1]+1e-8);
        }
        cases++;
    }
    std::cout<<"verified "<<cases<<" subgraphs, both record laws and every stopping round\n";
}

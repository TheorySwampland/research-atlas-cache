// Reveal FK chords, retain the physical spanning forest, and repeat on its quotient.
#define TREE_CHECK_ONLY
#include "axial_bridge_tree.cpp"

struct TraceBond {int u,v; bool open,blind;};
struct ForestState {std::vector<TraceBond> edges; std::vector<Mass> mass;};

ForestState initial_forest_state(Probe& p) {
    const int w=p.g.width,side=w/4,h=p.bottleneck_height();
    std::vector<unsigned char> seam(2*w);
    for(int z=1;z<2*w;++z){
        if(z%side==0){seam[z]=1;continue;}
        for(int par=side;par>1 && z/par==h/par;){
            const int smaller=par%2==0?par/2:1;
            if(z%smaller==0){seam[z]=1;break;}
            par=smaller;
        }
    }
    Components seen=p.observer;
    for(const auto& e:p.physical)if((e.axis!=2||!seam[e.plane])&&e.open)seen.join(e.u,e.v);
    std::vector<int> labels(p.g.volume,-1);
    ForestState out;
    auto label=[&](int v){
        int& a=labels[seen.root(v)];
        if(a<0){a=out.mass.size();out.mass.push_back({});}
        return a;
    };
    for(auto s:p.g.sites)if(!p.gone[s.id]){int a=label(s.id);out.mass[a][s.window]+=s.weight;}
    for(const auto& e:p.physical)if(e.axis==2 && seam[e.plane]){
        int a=label(e.u),b=label(e.v);if(a!=b)out.edges.push_back({a,b,bool(e.open),e.uniform<p.p});
    }
    return out;
}

struct ForestStep {
    int excess=0;
    double lower=0,upper=0;
    ForestState next;
};

ForestStep expose_chords(const ForestState& q,double t,bool edit){
    int n=q.mass.size();
    Components forest(n),opened(n);
    std::vector<Edge> all,tree;
    std::vector<TraceBond> retained;
    ForestStep out;
    for(auto e:q.edges){
        all.push_back({e.u,e.v});
        if(forest.root(e.u)!=forest.root(e.v)){
            forest.join(e.u,e.v);tree.push_back({e.u,e.v});retained.push_back(e);
        }else{
            out.excess++;
            if(edit?e.blind:e.open)opened.join(e.u,e.v);
        }
    }
    out.lower=bridge_score(tree,q.mass,t).upper;
    out.upper=out.excess?bridge_score(all,q.mass,t).upper:out.lower;
    if(out.excess==0)return out;
    std::vector<int> id(n,-1);
    for(int u=0;u<n;u++){
        int& group=id[opened.root(u)];
        if(group<0){group=out.next.mass.size();out.next.mass.push_back({});}
        for(int j=0;j<2;++j)out.next.mass[group][j]+=q.mass[u][j];
    }
    for(auto e:retained){
        int u=id[opened.root(e.u)],v=id[opened.root(e.v)];
        if(u!=v)out.next.edges.push_back({u,v,e.open,e.blind});
    }
    return out;
}

#ifndef FOREST_CHECK_ONLY
int main(int argc,char**argv){
    if(argc!=5)return 1;
    const int w=std::atoi(argv[1]),c=std::atoi(argv[2]),burn=std::atoi(argv[3]),sweeps=std::atoi(argv[4]);
    if(w<8||w%8||w>128||c<0||burn<0||sweeps<1)return 2;
    Geometry g(w);Random seeds{0xbc63bcf1ULL+Bits(w)*29173+Bits(c)*59539};
    Chain a(g,g.edges,false,c%2,seeds()),b(g,g.edges,false,(c/2)%2,seeds());
    Probe probe(g,seeds());std::array<double,4> ref{};
    constexpr int rounds=5;
    std::array<std::array<std::array<double,4>,rounds+1>,2> sums{};
    const double t=std::tanh(critical);
    // For the completed exact and edited forests: physical transmission,
    // Bernoulli transmission, and mass at forest distance zero and one.
    std::array<std::array<double,4>,2> terminal{};
    for(int j=-burn;j<sweeps;++j){
        a.sweep(probe.p);b.sweep(probe.p);if(j<0)continue;
        auto row=probe.observe(a,b);
        for(int i=0;i<3;++i)ref[i]+=row[i];
        ref[3]+=row[4];
        if(row[0]==0)continue;
        const auto initial=initial_forest_state(probe);
        for(int edit=0;edit<=1;edit++){
            auto q=initial;
            for(int layer=0;;layer++){
                auto step=expose_chords(q,t,edit);
                for(int l=layer;l<=rounds;l++){
                    sums[edit][l][0]+=row[0]*step.lower;
                    sums[edit][l][1]+=row[0]*step.upper;
                    sums[edit][l][2]+=row[0]*step.excess;
                    sums[edit][l][3]+=row[0]*(step.excess>0);
                    if(step.excess>0)break;
                }
                if(step.excess==0){
                    std::vector<Edge> tree;
                    double zero=0,one=0;
                    for(auto m:q.mass)zero+=m[0]*m[1];
                    for(auto e:q.edges){
                        tree.push_back({e.u,e.v});
                        one+=q.mass[e.u][0]*q.mass[e.v][1]+q.mass[e.u][1]*q.mass[e.v][0];
                    }
                    terminal[edit][0]+=row[0]*step.lower;
                    terminal[edit][1]+=row[0]*bridge_score(tree,q.mass,1-std::exp(-2*critical)).upper;
                    terminal[edit][2]+=row[0]*zero;
                    terminal[edit][3]+=row[0]*one;
                    break;
                }
                q=std::move(step.next);
            }
        }
    }
    std::cout<<std::setprecision(16)<<w<<' '<<c<<' '<<burn<<' '<<sweeps;
    for(double x:ref)std::cout<<' '<<x;
    for(auto path:sums)for(auto stage:path)for(double x:stage)std::cout<<' '<<x;
    for(auto path:terminal)for(double x:path)std::cout<<' '<<x;
    std::cout<<'\n';
}
#endif

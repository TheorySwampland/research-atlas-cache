// Exact four-source extraction on a two-hub cactus in the native seam quotient.
#define SEAM_FOREST_LIBRARY
#include "seam-forest.cpp"
#include <bit>


namespace {
using WindowMass = std::array<double,4>;
using PairMoments = std::array<double,6>;
constexpr std::array<Edge,6> pairs{{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}};
constexpr int conditional_block = 16;

struct WindowMoments {
    PairMoments pair{};
    double fourth = 0;
    double negative_fourth() const {
        return pair[0]*pair[5]+pair[1]*pair[4]+pair[2]*pair[3]-fourth;
    }
};

struct Jet {
    // Coefficient of the squarefree monomial for each subset of the four sources.
    std::array<double,16> coefficient{1};
    double log_weight = 0;
};
Jet source(double field,const WindowMass& mass,int sign) {
    Jet out;
    out.log_weight=field;
    for(unsigned mask=1;mask<16;++mask) {
        const unsigned i=std::countr_zero(mask);
        out.coefficient[mask]=sign*mass[i]*out.coefficient[mask^(1u<<i)];
    }
    return out;
}
Jet product(const Jet& left,const Jet& right) {
    Jet out;
    out.log_weight=left.log_weight+right.log_weight;
    for(unsigned mask=1;mask<16;++mask) {
        double value=left.coefficient[mask]+right.coefficient[mask];
        for(unsigned sub=(mask-1)&mask;sub;sub=(sub-1)&mask)
            value+=left.coefficient[sub]*right.coefficient[mask^sub];
        out.coefficient[mask]=value;
    }
    return out;
}
Jet mix(const Jet& minus,const Jet& plus,double field) {
    Jet out;
    const double lo=minus.log_weight-field,hi=plus.log_weight+field;
    const double max_log=std::max(lo,hi);
    const double a=std::exp(lo-max_log),b=std::exp(hi-max_log);
    out.log_weight=max_log+std::log(a+b);
    const double w=b/(a+b);
    for(unsigned mask=1;mask<16;++mask)
        out.coefficient[mask]=(1-w)*minus.coefficient[mask]+w*plus.coefficient[mask];
    return out;
}
WindowMoments moments(const Jet& law) {
    WindowMoments out;
    for(unsigned k=0;k<pairs.size();++k) {
        const auto [i,j]=pairs[k];
        out.pair[k]=law.coefficient[(1<<i)|(1<<j)];
    }
    out.fourth=law.coefficient[15];
    return out;
}

struct Block {
    std::vector<int> vertices;
    std::vector<int> bonds;
    bool cycle=false;
};
struct Cactus {
    std::array<int,2> hubs;
    std::vector<Link> leads, forest, chords;
    std::vector<Block> blocks;

    explicit Cactus(const Quotient& q,bool prepare_chords=true) {
        if(q.m.size()<2)throw std::invalid_argument("need two seam atoms");
        const int n=int(q.m.size());
        std::vector<int> order(n);
        std::iota(order.begin(),order.end(),0);
        std::partial_sort(order.begin(),order.begin()+2,order.end(),[&](int i,int j){
            return std::pair(q.m[i],i)>std::pair(q.m[j],j);
        });
        hubs={order[0],order[1]};
        Set sets(n);
        std::vector<std::vector<Edge>> tree(n);
        std::vector<Link> omitted;
        for(auto edge:q.edges) {
            auto [i,j,c]=edge;
            if(is_hub(i) || is_hub(j))leads.push_back(edge);
            else if(sets.link(i,j)) {
                forest.push_back(edge);
                tree[i].emplace_back(j,c);
                tree[j].emplace_back(i,c);
            } else if(prepare_chords)omitted.push_back(edge);
        }
        std::vector<int> depth(n),parent(n,-2),bond(n);
        for(int i=0;i<n;++i)if(!is_hub(i) && parent[i]==-2) {
            parent[i]=-1;
            std::vector<int> work{i};
            for(size_t k=0;k<work.size();++k)for(auto [j,c]:tree[work[k]])if(parent[j]==-2) {
                parent[j]=work[k];
                depth[j]=depth[work[k]]+1;
                bond[j]=c;
                work.push_back(j);
            }
        }
        std::vector<bool> used(n);
        // Keep the original coupling/mass order, skipping chords whose paths share a tree edge.
        for(auto edge:omitted) {
            auto [i,j,count]=edge;
            std::vector<int> left{i},right{j},path;
            for(;i!=j;) {
                if(depth[i]>=depth[j]) {path.push_back(i);i=parent[i];left.push_back(i);}
                else {path.push_back(j);j=parent[j];right.push_back(j);}
            }
            if(std::any_of(path.begin(),path.end(),[&](int child){return used[child];}))continue;
            for(int child:path)used[child]=true;
            right.pop_back();
            left.insert(left.end(),right.rbegin(),right.rend());
            Block block{std::move(left),{},true};
            for(size_t k=1;k<block.vertices.size();++k) {
                const int a=block.vertices[k-1],b=block.vertices[k];
                block.bonds.push_back(bond[depth[a]>depth[b]?a:b]);
            }
            block.bonds.push_back(count);
            blocks.push_back(std::move(block));
            chords.push_back(edge);
        }
        for(int i=0;i<n;++i)if(parent[i]>=0 && !used[i])
            blocks.push_back({{parent[i],i},{bond[i]},false});
    }
    bool is_hub(int i) const {return i==hubs[0] || i==hubs[1];}
};

class Evaluator {
    using Signs = std::array<Jet,2>;
    using HubStates = std::array<Signs,2>;
    enum class Kind {atom, product, bridge, cycle};
    struct Node {
        Kind kind;
        HubStates rows;
        std::vector<int> children;
        std::vector<double> bonds;
        int parent=-1;
    };
    const Cactus& layout;
    const std::vector<WindowMass>& mass;
    std::vector<std::vector<int>> incidence;
    std::vector<std::array<double,2>> field;
    std::vector<Node> tape;
    std::vector<Edge> chord_node;
    int root;

    void update(int index) {
        auto& node=tape[index];
        const auto& child=node.children;
        for(int state=0;state<2;++state)for(int s=0;s<2;++s) {
            const int sign=2*s-1;
            switch(node.kind) {
                case Kind::atom: break;
                case Kind::product:
                    node.rows[state][s]=product(tape[child[0]].rows[state][s],tape[child[1]].rows[state][s]);
                    break;
                case Kind::bridge: {
                    const auto& at=tape[child[0]].rows[state];
                    node.rows[state][s]=mix(at[0],at[1],sign*node.bonds[0]);
                    break;
                }
                case Kind::cycle: {
                    Signs line=tape[child[0]].rows[state];
                    for(int t=0;t<2;++t)line[t].log_weight+=(2*t-1)*sign*node.bonds[0];
                    for(size_t k=1;k<child.size();++k) {
                        const auto& at=tape[child[k]].rows[state];
                        const double J=node.bonds[k];
                        line={product(at[0],mix(line[0],line[1],-J)),
                              product(at[1],mix(line[0],line[1],J))};
                    }
                    node.rows[state][s]=mix(line[0],line[1],sign*node.bonds.back());
                    break;
                }
            }
        }
    }
    int append(Kind kind, std::vector<int> children={}, std::vector<double> bonds={}, HubStates rows={}) {
        const int index=int(tape.size());
        for(int c:children)tape[c].parent=index;
        tape.push_back({kind,rows,std::move(children),std::move(bonds)});
        update(index);
        return index;
    }
    int multiply(const std::vector<int>& factors,size_t begin,size_t end) {
        if(end-begin==1)return factors[begin];
        const size_t mid=begin+(end-begin)/2;
        const int left=multiply(factors,begin,mid),right=multiply(factors,mid,end);
        return append(Kind::product,{left,right});
    }
    int vertex(int v,int from,std::vector<bool>& seen) {
        if(seen[v])throw std::runtime_error("repeated vertex in cactus block tree");
        seen[v]=true;
        HubStates spin;
        for(int a=0;a<2;++a)for(int s=0;s<2;++s)spin[a][s]=source((2*s-1)*field[v][a],mass[v],2*s-1);
        std::vector<int> factors{append(Kind::atom,{},{},spin)};
        for(int b:incidence[v])if(b!=from)factors.push_back(block(b,v,seen));
        return multiply(factors,0,factors.size());
    }
    int block(int id,int parent,std::vector<bool>& seen) {
        const auto& b=layout.blocks[id];
        if(!b.cycle) {
            const int other=b.vertices[0]==parent?b.vertices[1]:b.vertices[0];
            return append(Kind::bridge,{vertex(other,id,seen)},{beta*b.bonds[0]});
        }
        const size_t n=b.vertices.size();
        const size_t pivot=std::find(b.vertices.begin(),b.vertices.end(),parent)-b.vertices.begin();
        std::vector<int> children;
        std::vector<double> bonds;
        int closing=-1;
        for(size_t i=0;i<n;++i) {
            const size_t here=(pivot+i)%n;
            if(i)children.push_back(vertex(b.vertices[here],id,seen));
            if(here==n-1)closing=int(i);
            bonds.push_back(here==n-1 ? 0. : beta*b.bonds[here]);
        }
        const int result=append(Kind::cycle,std::move(children),std::move(bonds));
        chord_node[id]={result,closing};
        return result;
    }
public:
    Evaluator(const Cactus& graph,const std::vector<WindowMass>& weights):
        layout(graph),mass(weights),incidence(weights.size()),field(weights.size()),chord_node(graph.chords.size()) {
        for(int k=0;k<int(graph.blocks.size());++k)for(int v:graph.blocks[k].vertices)incidence[v].push_back(k);
        HubStates central;
        for(int state=0;state<2;++state) {
            const auto [left,right]=graph.hubs;
            auto hub_sign=[&](int v){return v==right ? 1:2*state-1;};
            double log_weight=0;
            for(auto [i,j,n]:graph.leads) {
                if(!graph.is_hub(i))field[i][state]+=beta*n*hub_sign(j);
                else if(!graph.is_hub(j))field[j][state]+=beta*n*hub_sign(i);
                else log_weight+=beta*n*hub_sign(i)*hub_sign(j);
            }
            WindowMass combined;
            for(int k=0;k<4;++k)combined[k]=hub_sign(left)*mass[left][k]+mass[right][k];
            central[state][0]=central[state][1]=source(log_weight,combined,1);
        }
        std::vector<int> roots{append(Kind::atom,{},{},central)};
        std::vector<bool> seen(weights.size());
        for(int i=0;i<int(weights.size());++i)if(!graph.is_hub(i) && !seen[i])
            roots.push_back(append(Kind::bridge,{vertex(i,-1,seen)},{0.}));
        root=multiply(roots,0,roots.size());
    }
    WindowMoments read() const {
        return moments(mix(tape[root].rows[0][0],tape[root].rows[1][0],0.));
    }
    void retain(int chord) {
        const auto [where,offset]=chord_node[chord];
        tape[where].bonds[offset]=beta*layout.chords[chord].n;
        for(int i=where;i>=0;i=tape[i].parent)update(i);
    }
};

WindowMoments brute(const std::vector<Link>& edges,const std::vector<WindowMass>& mass) {
    WindowMoments out;
    double z=0;
    for(unsigned configuration=0;configuration<(1u<<mass.size());++configuration) {
        auto sign=[&](int i){return (configuration&(1u<<i))?1:-1;};
        WindowMass x{};
        for(size_t i=0;i<mass.size();++i)for(int k=0;k<4;++k)x[k]+=sign(i)*mass[i][k];
        double energy=0;
        for(auto [i,j,c]:edges)energy+=beta*c*sign(i)*sign(j);
        const double weight=std::exp(energy);
        z+=weight;
        for(size_t k=0;k<pairs.size();++k)out.pair[k]+=weight*x[pairs[k].first]*x[pairs[k].second];
        out.fourth+=weight*x[0]*x[1]*x[2]*x[3];
    }
    for(auto& item:out.pair)item/=z;
    out.fourth/=z;
    return out;
}

double comparison(const WindowMoments& before,const WindowMoments& after) {
    PairMoments gain;
    for(int k=0;k<6;++k) {
        gain[k]=after.pair[k]-before.pair[k];
        if(gain[k]<-1e-12)throw std::runtime_error("two-point monotonicity failed");
    }
    double lower=gain[0]*gain[5]+gain[1]*gain[4]+gain[2]*gain[3];
    if(after.negative_fourth()-before.negative_fourth()<lower-1e-12)
        throw std::runtime_error("four-point chord inequality failed");
    return lower;
}

void verify_cactus() {
    Quotient q;
    q.m={4,3,2,1,8,7,6,10,9,1};
    q.edges={{0,1,3},{1,2,3},{2,3,3},{1,4,3},{4,5,3},{5,6,3},
             {0,2,2},{4,6,2},{1,3,1},{0,3,1},{7,8,4},{7,2,2},{8,4,2},{7,9,1}};
    std::vector<WindowMass> mass(q.m.size());
    for(size_t i=0;i<mass.size();++i)for(int k=0;k<4;++k)mass[i][k]=((17*i+11*k)%53)/101.;
    Cactus cactus(q);
    if(cactus.chords.size()!=2)throw std::runtime_error("verification cactus has wrong block count");
    Evaluator e(cactus,mass);
    std::vector<Link> exact=cactus.forest;
    exact.insert(exact.end(),cactus.leads.begin(),cactus.leads.end());
    for(size_t i=0;i<=cactus.chords.size();++i) {
        auto a=e.read(),b=brute(exact,mass);
        if(std::abs(a.fourth-b.fourth)>1e-10)throw std::runtime_error("verification fourth moment mismatch");
        for(size_t k=0;k<pairs.size();++k)if(std::abs(a.pair[k]-b.pair[k])>1e-10)
            throw std::runtime_error("verification pair moment mismatch");
        if(i<cactus.chords.size()) {
            exact.push_back(cactus.chords[i]);
            e.retain(int(i));
            comparison(a,e.read());
        }
    }
}

struct Report {
    Quotient graph;
    std::vector<int> signs;
    std::vector<WindowMass> mass;
    double isolated_variance = 0;
    std::vector<int> octant;
};

// Same free-cube Edwards-Sokal sweep and seam order as fk-parentage.cpp.
// Window marks are read from the unreduced child union-find before the outer seam is drawn.
class WindowChain {
    int side;
    std::vector<Edge> inside,seam,nested_seams;
    std::vector<bool> lower_edge;
    std::vector<std::uint8_t> spin,color;
    std::array<std::vector<std::pair<int,double>>,4> windows;
    std::mt19937_64 random;
    static inline const auto cutoff=static_cast<uint64_t>(-std::expm1(-2*beta)*0x1p53);

    bool bond(int i,int j) {return spin[i]==spin[j] && (random()>>11)<cutoff;}
    static double bump(int point,int center,int side) {
        const int distance=std::abs(point-center);
        if(6*distance>=side)return 0;
        const double t=6.*distance/side;
        return std::exp(1.-1./(1.-t*t));
    }
    Report report(Set& set,const std::vector<Edge>& live) const {
        std::vector<Component> parts;
        std::vector<int> index(spin.size(),-1),signs,octants;
        auto remember=[&](int v){
            const int root=set.find(v);
            if(index[root]<0) {
                index[root]=int(parts.size());
                const int octant=4*(root/(side*side)/(side/2))+2*(root/side%side/(side/2))+root%side/(side/2);
                parts.push_back({-set.a[root],root,octant});
                signs.push_back(spin[root]?1:-1);
                octants.push_back(octant);
            }
            return index[root];
        };
        std::vector<Edge> links;
        for(auto [i,j]:live){const int a=remember(i),b=remember(j);links.emplace_back(a,b);}
        std::vector<WindowMass> masses(parts.size());
        std::vector<double> isolated(spin.size());
        for(int k=0;k<4;++k)for(auto [i,w]:windows[k]) {
            const int root=set.find(i),v=index[root];
            if(v<0)isolated[root]+=w;
            else masses[v][k]+=w;
        }
        // A child cluster touches at most one window before the seam; isolated signs
        // therefore contribute only to the four individual variances used as units.
        double s2=0,s4=0,individual=0;
        for(size_t i=0;i<spin.size();++i)if(set.a[i]<0) {
            const double square=double(set.a[i])*set.a[i];
            s2+=square;
            s4+=square*square;
            individual+=isolated[i]*isolated[i]/4.;
        }
        return {Quotient(parts,std::move(links),s2,s4,std::pow(side,2.5)),std::move(signs),
                std::move(masses),individual,std::move(octants)};
    }
public:
    WindowChain(int size,uint64_t seed):side(size),spin(size*size*size),color(spin.size()),random(seed) {
        for(auto& s:spin)s=uint8_t(random()>>63);
        const std::array<int,3> step{side*side,side,1};
        const std::array<int,4> octants{0,3,5,6};
        std::array<double,4> totals{};
        for(int x=0;x<side;++x)for(int y=0;y<side;++y)for(int z=0;z<side;++z) {
            const std::array<int,3> c{x,y,z};
            const int v=(x*side+y)*side+z;
            for(int axis=0;axis<3;++axis) {
                const int forward=c[axis]+1;
                if(forward==side)continue;
                const Edge edge{v,v+step[axis]};
                if(forward==side/2)seam.push_back(edge);
                else {
                    inside.push_back(edge);
                    const bool lower=forward==side/4 || forward==3*side/4;
                    lower_edge.push_back(lower);
                    if(lower)nested_seams.push_back(edge);
                }
            }
            for(int k=0;k<4;++k) {
                double w=1;
                for(int axis=0;axis<3;++axis)w*=bump(c[axis],side/4+side/2*((octants[k]>>(2-axis))&1),side);
                if(w>0){windows[k].emplace_back(v,w);totals[k]+=w;}
            }
        }
        for(int k=0;k<4;++k)for(auto& site:windows[k])site.second/=totals[k];
        nested_seams.insert(nested_seams.end(),seam.begin(),seam.end());
    }
    void sweep(const std::function<void(Report)>& observe={},bool nested=false) {
        Set set(spin.size());
        if(nested && observe) {
            Set grandchildren(spin.size());
            for(size_t k=0;k<inside.size();++k) {
                const auto [i,j]=inside[k];
                if(!bond(i,j))continue;
                set.link(i,j);
                if(!lower_edge[k])grandchildren.link(i,j);
            }
            observe(report(grandchildren,nested_seams));
        } else {
            for(auto [i,j]:inside)if(bond(i,j))set.link(i,j);
            if(observe)observe(report(set,seam));
        }
        for(auto [i,j]:seam)if(bond(i,j))set.link(i,j);
        for(int i=0;i<int(spin.size());++i)if(set.a[i]<0)color[i]=uint8_t(random()>>63);
        for(int i=0;i<int(spin.size());++i)spin[i]=color[set.find(i)];
    }
};

void verify_reports() {
    WindowChain sample(8,425);
    Chain reference(8,425,1);
    for(int i=0;i<5;++i) {
        Quotient expected;
        std::vector<int> initial;
        reference.sweep(nullptr,[&](const auto& parts,const auto& seam,double s2,double s4,const auto& spin){
            expected=Quotient(parts,seam,s2,s4,std::pow(8.,2.5));
            initial=spin;
        });
        sample.sweep([&](const Report& actual){
            const auto& q=actual.graph;
            if(q.m!=expected.m || initial!=actual.signs || q.evaluate(2)!=expected.evaluate(2))
                throw std::runtime_error("window sampler does not replay native quotient");
        });
    }
    WindowChain nested(16,463),reference_nested(16,463);
    nested.sweep([](const Report& grandchild){
        std::array<int,8> lower{};
        int parent=0;
        for(const auto [i,j,n]:grandchild.graph.edges) {
            const int left=grandchild.octant[i],right=grandchild.octant[j];
            if(left==right)lower[left]+=n;
            else parent+=n;
        }
        if(parent!=3*16*16 || std::any_of(lower.begin(),lower.end(),[](int n){return n!=3*8*8;}))
            throw std::runtime_error("incorrect partition of physical contacts across nested seams");
    },true);
    reference_nested.sweep();
    Report expected;
    reference_nested.sweep([&](Report report){expected=std::move(report);});
    nested.sweep([&](const Report& actual){
        if(actual.graph.m!=expected.graph.m || actual.signs!=expected.signs)
            throw std::runtime_error("nested observer changed the native sampler");
    });
}

std::vector<WindowMass> contract_mass(const Report& report,const std::vector<int>& map,size_t n) {
    std::vector<WindowMass> weight(n);
    for(size_t i=0;i<map.size();++i)for(int k=0;k<4;++k)weight[map[i]][k]+=report.mass[i][k];
    return weight;
}

std::vector<int> contract_octants(const Report& report,const std::vector<int>& map,size_t n) {
    std::vector<int> octants(n,-2);
    for(size_t i=0;i<map.size();++i) {
        int& octant=octants[map[i]];
        if(octant==-2)octant=report.octant[i];
        else if(octant!=report.octant[i])octant=-1;
    }
    return octants;
}

void reveal_native(Report& report,int budget,std::mt19937_64& rng) {
    std::vector<int> map;
    auto [graph,signs]=report.graph.reveal(report.signs,budget,rng,false,&map);
    report.mass=contract_mass(report,map,graph.m.size());
    report.octant=contract_octants(report,map,graph.m.size());
    report.graph=std::move(graph);
    report.signs=std::move(signs);
}

struct TrialCounts {
    int weak=0,strong=0,weak_contract=0,strong_contract=0;
};

std::vector<int> ranked_contacts(const Report& report,int budget,int region=-2) {
    const auto& graph=report.graph;
    std::vector<int> order;
    for(int k=0;k<int(graph.edges.size());++k) {
        const auto [i,j,n]=graph.edges[k];
        if(region==-2 || (region==-1 && report.octant[i]!=report.octant[j]) ||
                (region>=0 && report.octant[i]==region && report.octant[j]==region))order.push_back(k);
    }
    const int count=std::min(budget,int(order.size()));
    auto merit=[&](int k){auto [i,j,n]=graph.edges[k];return std::pair(graph.m[i]*graph.m[j]*std::tanh(beta*n),k);};
    std::partial_sort(order.begin(),order.begin()+count,order.end(),[&](int i,int j){return merit(i)>merit(j);});
    order.resize(count);
    return order;
}

void edit_graph(Report& report,const std::vector<bool>& chosen,Set& groups) {
    const auto& old=report.graph;
    Quotient graph;
    graph.isolated2=old.isolated2;
    graph.isolated4=old.isolated4;
    std::vector<int> root_id(old.m.size(),-1),map(old.m.size());
    for(int i=0;i<int(old.m.size());++i) {
        const int root=groups.find(i);
        if(root_id[root]<0){root_id[root]=int(graph.m.size());graph.m.push_back(0.);}
        map[i]=root_id[root];
        graph.m[map[i]]+=old.m[i];
    }
    std::vector<Link> residual;
    for(int k=0;k<int(old.edges.size());++k)if(!chosen[k]) {
        const auto [i,j,n]=old.edges[k];
        const auto [a,b]=std::minmax(map[i],map[j]);
        if(a!=b)residual.push_back({a,b,n});
    }
    std::sort(residual.begin(),residual.end(),[](Link a,Link b){return std::pair(a.i,a.j)<std::pair(b.i,b.j);});
    for(auto e:residual) {
        if(!graph.edges.empty() && graph.edges.back().i==e.i && graph.edges.back().j==e.j)graph.edges.back().n+=e.n;
        else graph.edges.push_back(e);
    }
    std::sort(graph.edges.begin(),graph.edges.end(),[&](Link a,Link b){
        return std::tuple(a.n,graph.m[a.i]*graph.m[a.j],a.i,a.j)>std::tuple(b.n,graph.m[b.i]*graph.m[b.j],b.i,b.j);
    });
    report.mass=contract_mass(report,map,graph.m.size());
    report.octant=contract_octants(report,map,graph.m.size());
    report.graph=std::move(graph);
}

// Independently decide each chosen bundle, and use the actual resulting graph to rank the next batch.
void reveal_squared(Report& report,int budget,std::mt19937_64& rng,TrialCounts& counts) {
    const auto& old=report.graph;
    std::vector<bool> chosen(old.edges.size());
    Set groups(old.m.size());
    for(int k:ranked_contacts(report,budget)) {
        const auto [i,j,n]=old.edges[k];
        chosen[k]=true;
        const double t=std::tanh(beta*n);
        const bool contract=std::generate_canonical<double,53>(rng)<t*t;
        if(contract)groups.link(i,j);
        if(n==1){++counts.weak;counts.weak_contract+=contract;}
        else {++counts.strong;counts.strong_contract+=contract;}
    }
    edit_graph(report,chosen,groups);
}

WindowMoments forest_moments(const Report& report) {
    Cactus graph(report.graph,false);
    return Evaluator(graph,report.mass).read();
}

double forest_fourth(const Report& report) {return forest_moments(report).negative_fourth();}

struct Lookahead {
    double gain=0,deleted=0,contracted=0,probability=0;
    int rank=0,multiplicity=0,index=-1;
};
Lookahead choose_contact(const Report& report,double initial,int budget=4,int region=-2) {
    const auto& old=report.graph;
    std::vector<bool> chosen(old.edges.size());
    int rank=0;
    Lookahead best;
    for(int k:ranked_contacts(report,budget,region)) {
        ++rank;
        chosen[k]=true;
        const auto [i,j,n]=old.edges[k];
        Set groups(old.m.size());
        Report branch=report;
        edit_graph(branch,chosen,groups);
        const double deleted=forest_fourth(branch);
        groups.link(i,j);
        branch=report;
        edit_graph(branch,chosen,groups);
        const double contracted=forest_fourth(branch);
        const double t=std::tanh(beta*n);
        const double gain=(1-t*t)*(deleted-initial)+t*t*(contracted-initial);
        if(gain>best.gain+1e-16)best={gain,deleted,contracted,t*t,rank,n,k};
        chosen[k]=false;
    }
    return best;
}

struct FKWindowMoments {WindowMoments mixed; double variance=0;};
FKWindowMoments conditional_step(const Report& report,std::vector<int>& signs,std::mt19937_64& rng) {
    const int n=int(signs.size());
    Set set(n);
    for(auto [i,j,c]:report.graph.edges)if(signs[i]==signs[j] &&
            std::generate_canonical<double,53>(rng)<-std::expm1(-2*beta*c))set.link(i,j);
    std::vector<WindowMass> weight(n);
    for(int i=0;i<n;++i) {
        auto& dest=weight[set.find(i)];
        for(int k=0;k<4;++k)dest[k]+=report.mass[i][k];
    }
    FKWindowMoments result;
    result.variance=report.isolated_variance;
    double common=0;
    for(int i=0;i<n;++i)if(set.a[i]<0) {
        const auto& m=weight[i];
        for(size_t k=0;k<pairs.size();++k)result.mixed.pair[k]+=m[pairs[k].first]*m[pairs[k].second];
        for(double v:m)result.variance+=v*v/4.;
        common+=m[0]*m[1]*m[2]*m[3];
        signs[i]=(rng()>>63)?1:-1;
    }
    for(int i=0;i<n;++i)signs[i]=signs[set.find(i)];
    result.mixed.fourth=result.mixed.negative_fourth()-2*common;
    return result;
}

void measure(Report report,int side,std::mt19937_64& queries,std::mt19937_64& squared_rng,
             std::mt19937_64& inner,std::ostream& out) {
    const double initial=forest_fourth(report);
    const auto lookahead=choose_contact(report,initial);
    Report modified=report;
    TrialCounts counts;
    int previous_budget=0;
    for(int budget:{side*side/128,side*side/32,side*side/8}) {
        reveal_native(report,budget-previous_budget,queries);
        reveal_squared(modified,budget-previous_budget,squared_rng,counts);
        previous_budget=budget;
    }
    const double squared=forest_fourth(modified);
    Cactus cactus(report.graph);
    Evaluator current(cactus,report.mass);
    const auto forest=current.read();
    auto previous=forest;
    double lower=0,first=0;
    for(int c=0;c<int(cactus.chords.size());++c) {
        current.retain(c);
        const auto next=current.read();
        lower+=comparison(previous,next);
        if(c==0)first=next.negative_fourth()-forest.negative_fourth();
        previous=next;
    }
    const auto final=previous;
    int physical=0;
    for(auto e:cactus.chords)physical+=e.n;
    out<<report.graph.m.size()<<','<<report.graph.edges.size()<<','<<cactus.forest.size()+cactus.leads.size()
       <<','<<cactus.chords.size()<<','<<physical<<','<<lower<<','<<first<<','<<initial<<','<<squared
       <<','<<counts.weak<<','<<counts.strong<<','<<counts.weak_contract<<','<<counts.strong_contract
       <<','<<lookahead.gain<<','<<lookahead.rank<<','<<lookahead.multiplicity;
    for(auto model:{forest,final}) {
        out<<','<<model.negative_fourth();
        for(double g:model.pair)out<<','<<g;
    }
    auto spin=report.signs;
    FKWindowMoments blocks[3];
    for(auto& block:blocks)for(int i=0;i<conditional_block;++i) {
        const auto next=conditional_step(report,spin,inner);
        for(size_t k=0;k<pairs.size();++k)block.mixed.pair[k]+=next.mixed.pair[k]/conditional_block;
        block.mixed.fourth+=next.mixed.fourth/conditional_block;
        block.variance+=next.variance/conditional_block;
    }
    for(const auto& block:blocks) {
        out<<','<<block.variance<<','<<block.mixed.fourth;
        for(double g:block.mixed.pair)out<<','<<g;
    }
    out<<'\n';
}

void measure_nested(Report report,std::mt19937_64& policy,std::mt19937_64& inner,std::ostream& out) {
    const size_t initial_atoms=report.graph.m.size();
    const auto initial_moments=forest_moments(report);
    const double initial=initial_moments.negative_fourth();
    const auto parent_only=choose_contact(report,initial,4,-1);
    auto spin=report.signs;
    double native_variance=0;
    std::array<PairMoments,2> native_pairs{};
    for(auto& block:native_pairs)for(int k=0;k<conditional_block;++k) {
        const auto current=conditional_step(report,spin,inner);
        native_variance+=current.variance/(2*conditional_block);
        for(size_t p=0;p<pairs.size();++p)block[p]+=current.mixed.pair[p]/conditional_block;
    }

    double current=initial,child_gain=0;
    int trials=0,contracts=0;
    for(int child=0;child<8;++child) {
        const auto best=choose_contact(report,current,2,child);
        if(best.index<0)continue;
        const auto [i,j,n]=report.graph.edges[best.index];
        const bool contract=std::generate_canonical<double,53>(policy)<best.probability;
        std::vector<bool> chosen(report.graph.edges.size());
        chosen[best.index]=true;
        Set groups(report.graph.m.size());
        if(contract)groups.link(i,j);
        edit_graph(report,chosen,groups);
        current=contract?best.contracted:best.deleted;
        child_gain+=best.gain;
        ++trials;
        contracts+=contract;
    }
    if(initial_atoms-report.graph.m.size()!=size_t(contracts))
        throw std::runtime_error("incorrect atom count after child contractions");
    const auto parent=choose_contact(report,current,4,-1);
    out<<initial<<','<<child_gain<<','<<current-initial<<','<<parent.gain<<','<<parent_only.gain
       <<','<<trials<<','<<contracts<<','<<parent.rank<<','<<parent_only.rank<<','<<parent.multiplicity
       <<','<<initial_atoms<<','<<report.graph.m.size()<<','<<native_variance;
    for(double g:initial_moments.pair)out<<','<<g;
    for(const auto& block:native_pairs)for(double g:block)out<<','<<g;
    out<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        verify_cactus();
        verify_reports();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        const bool nested=argc==8 && std::string(argv[7])=="--nested";
        if(argc!=7 && !nested)throw std::invalid_argument("side seed burn observations stride output [--nested]");
        const int side=std::stoi(argv[1]),burn=std::stoi(argv[3]),kept=std::stoi(argv[4]),stride=std::stoi(argv[5]);
        const auto seed=std::stoull(argv[2]);
        if((side!=16 && side!=32) || burn<0 || kept<1 || stride<1)throw std::invalid_argument("range");
        WindowChain sample(side,seed);
        std::mt19937_64 queries(seed^0xadc6ab79d15625adULL),squared(seed^0x7a3748d276e42c11ULL),inner(seed^0x27d96147ac3981bdULL);
        std::ofstream out(argv[6]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        if(nested) {
            out<<std::setprecision(17)<<"initial_k,child_expected_gain,child_realized_gain,parent_gain,parent_only_gain,"
               <<"child_trials,child_contracts,parent_rank,parent_only_rank,parent_multiplicity,initial_atoms,arrived_atoms,native_v";
            for(const std::string source:{"initial","native0","native1"})for(const auto [i,j]:pairs)out<<','<<source<<"_g"<<i<<j;
            out<<'\n';
            for(int i=0;i<burn;++i)sample.sweep();
            for(int rep=0;rep<kept;++rep) {
                for(int skip=1;skip<stride;++skip)sample.sweep();
                sample.sweep([&](Report r){measure_nested(std::move(r),squared,inner,out);},true);
            }
            return 0;
        }
        out<<std::setprecision(17)<<"vertices,contacts,forest_contacts,chords,physical_bonds,quadratic_lower,first_gain"
           <<",initial_k,squared_k,weak_trials,strong_trials,weak_contract,strong_contract"
           <<",lookahead_gain,lookahead_rank,lookahead_multiplicity";
        for(const std::string model:{"forest","cactus"}) {
            out<<','<<model<<"_k";
            for(auto [i,j]:pairs)out<<','<<model<<"_g"<<i<<j;
        }
        for(int b=0;b<3;++b) {
            out<<",q"<<b<<"_v,q"<<b<<"_m4";
            for(auto [i,j]:pairs)out<<",q"<<b<<"_g"<<i<<j;
        }
        out<<'\n';
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<kept;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            sample.sweep([&](Report r){measure(std::move(r),side,queries,squared,inner,out);});
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n'; return 1;}
}

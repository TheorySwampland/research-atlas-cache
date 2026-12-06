// Exact four-window moments after retaining native contacts within fixed elimination width.
#define main seam_cycle_probe_main
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#include "seam-cycle-probe.cpp"
#pragma clang diagnostic pop
#undef main
#include <queue>
#include <set>

namespace {
constexpr size_t terminal_width=7;
constexpr int side=16;
constexpr int physical_seam_bonds=9*side*side; // Three planes perpendicular to each of the three axes.

int physical_bonds(const std::vector<Link>& edges) {
    return std::accumulate(edges.begin(),edges.end(),0,[](int sum,Link edge){return sum+edge.n;});
}

std::vector<int> elimination_order(const Quotient& graph,const Cactus& forest) {
    const size_t count=graph.m.size();
    std::vector<std::set<int>> filled(count);
    std::vector<std::vector<int>> tree(count);
    std::vector<int> degree(count),rank(count,-1),order;
    for(const auto [i,j,n]:graph.edges){filled[i].insert(j);filled[j].insert(i);}
    for(const auto [i,j,n]:forest.forest){tree[i].push_back(j);tree[j].push_back(i);++degree[i];++degree[j];}
    using Key=std::tuple<size_t,double,int>;
    std::priority_queue<Key,std::vector<Key>,std::greater<Key>> leaves;
    const auto offer=[&](int v) {
        if(rank[v]<0 && degree[v]<=1 && !forest.is_hub(v))leaves.emplace(filled[v].size(),graph.m[v],v);
    };
    for(int v=0;v<int(count);++v)offer(v);
    while(!leaves.empty()) {
        const auto [cost,mass,v]=leaves.top();
        leaves.pop();
        if(rank[v]>=0 || filled[v].size()!=cost)continue;
        rank[v]=int(order.size());
        order.push_back(v);
        for(int u:tree[v])if(rank[u]<0){--degree[u];offer(u);}
        for(int u:filled[v]) {
            filled[u].erase(v);
            for(int w:filled[v])if(u!=w)filled[u].insert(w);
            offer(u);
        }
        filled[v].clear();
    }
    order.insert(order.end(),forest.hubs.begin(),forest.hubs.end());
    if(order.size()!=count)throw std::runtime_error("forest elimination did not visit all vertices");
    return order;
}

class ChordalFill {
    size_t width;
    bool add_recursive(int left,int right,std::vector<Edge>& inserted) {
        if(left>right)std::swap(left,right);
        auto& successors=later[left];
        if(successors.contains(right))return true;
        if(successors.size()==width)return false;
        inserted.emplace_back(left,right);
        for(int successor:successors)if(!add_recursive(successor,right,inserted))return false;
        successors.insert(right);
        return true;
    }
public:
    std::vector<std::set<int>> later;
    ChordalFill(size_t count,size_t limit):width(limit),later(count){}
    bool add(int left,int right) {
        std::vector<Edge> inserted;
        if(add_recursive(left,right,inserted))return true;
        for(const auto [i,j]:inserted)later[i].erase(j);
        return false;
    }
};

struct TerminalGraph {
    std::vector<int> order,rank;
    ChordalFill fill;
    std::vector<Link> physical;
    size_t forest_size;
    explicit TerminalGraph(const Quotient& graph,size_t width):
        rank(graph.m.size()),fill(graph.m.size(),width) {
        const Cactus forest(graph,false);
        order=elimination_order(graph,forest);
        for(int i=0;i<int(order.size());++i)rank[order[i]]=i;
        std::set<Edge> baseline;
        const auto keep=[&](Link edge){
            if(!fill.add(rank[edge.i],rank[edge.j]))return false;
            physical.push_back(edge);
            return true;
        };
        for(const auto& edges:{&forest.forest,&forest.leads})for(const auto e:*edges) {
            if(!keep(e))throw std::runtime_error("unable to preserve the soft forest");
            baseline.emplace(e.i,e.j);
        }
        forest_size=physical.size();
        for(const auto e:graph.edges)if(!baseline.contains({e.i,e.j}))keep(e);
    }
};

struct Factor {
    std::vector<int> scope;
    std::vector<Jet> values;
};

WindowMoments eliminate(const TerminalGraph& graph,const std::vector<WindowMass>& mass) {
    const size_t count=mass.size();
    std::vector<std::vector<Factor>> buckets(count);
    std::vector<std::vector<Edge>> couplings(count);
    for(const auto [i,j,n]:graph.physical) {
        const auto [x,y]=std::minmax(graph.rank[i],graph.rank[j]);
        couplings[x].emplace_back(y,n);
    }
    Jet total;
    for(int v=0;v<int(count);++v) {
        const auto& later=graph.fill.later[v];
        Factor next{{later.begin(),later.end()},std::vector<Jet>(1u<<later.size())};
        const auto bit_of=[&](int site) {
            const auto pos=std::lower_bound(next.scope.begin(),next.scope.end(),site);
            if(pos==next.scope.end() || *pos!=site)throw std::runtime_error("terminal fill missed a dependency");
            return 1u<<(pos-next.scope.begin());
        };
        std::vector<std::pair<unsigned,int>> interactions;
        for(const auto [w,n]:couplings[v])interactions.emplace_back(bit_of(w),n);
        std::vector<std::vector<unsigned>> masks;
        for(const auto& factor:buckets[v]) {
            if(factor.scope.front()!=v)throw std::runtime_error("misplaced elimination factor");
            std::vector<unsigned> bits;
            for(size_t j=1;j<factor.scope.size();++j)bits.push_back(bit_of(factor.scope[j]));
            masks.push_back(std::move(bits));
        }
        for(unsigned state=0;state<next.values.size();++state) {
            int local_field=0;
            for(const auto [bit,n]:interactions)local_field+=(state&bit)?n:-n;
            Jet minus=source(-beta*local_field,mass[graph.order[v]],-1);
            Jet plus=source(beta*local_field,mass[graph.order[v]],1);
            for(size_t i=0;i<buckets[v].size();++i) {
                const auto& bits=masks[i];
                unsigned assignment=0;
                for(size_t j=0;j<bits.size();++j)if(state&bits[j])assignment|=1u<<(j+1);
                const auto& values=buckets[v][i].values;
                minus=product(minus,values[assignment]);
                plus=product(plus,values[assignment|1u]);
            }
            next.values[state]=mix(minus,plus,0.);
        }
        buckets[v].clear();
        if(next.scope.empty())total=product(total,next.values[0]);
        else buckets[next.scope.front()].push_back(std::move(next));
    }
    return moments(total);
}

struct TerminalValue {double value,retained,extra,physical_omitted,geometric_upper;};
TerminalValue terminal(const Report& report,double forest) {
    const TerminalGraph retained(report.graph,terminal_width);
    const double value=eliminate(retained,report.mass).negative_fourth();
    if(value<forest-1e-12)throw std::runtime_error("wider endpoint lost the baseline forest");
    const int retained_bonds=physical_bonds(retained.physical);
    const int omitted_bonds=physical_bonds(report.graph.edges)-retained_bonds;
    const int geometric_upper=physical_seam_bonds-retained_bonds;
    if(omitted_bonds<0 || omitted_bonds>geometric_upper)
        throw std::runtime_error("physical seam bond budget failed");
    return {std::max(value,forest),double(retained.physical.size()),double(retained.physical.size()-retained.forest_size),
            double(omitted_bonds),double(geometric_upper)};
}

void verify_terminal() {
    Quotient graph{};
    graph.m={4,3,1,5,2,1,7,9};
    for(int i=0;i<8;++i)for(int j=i+1;j<8;++j)graph.edges.push_back({i,j,1+(7*i+11*j)%5});
    std::vector<WindowMass> mass(graph.m.size());
    for(size_t i=0;i<mass.size();++i)for(int k=0;k<4;++k)mass[i][k]=((17*i+11*k)%53)/101.;
    for(size_t width:{3,7}) {
        const TerminalGraph sample(graph,width);
        if((sample.physical.size()==graph.edges.size())!=(width==7))
            throw std::runtime_error("unexpected dense verification graph retention");
        const auto value=eliminate(sample,mass);
        const auto expected=brute(sample.physical,mass);
        if(std::abs(value.fourth-expected.fourth)>1e-10)
            throw std::runtime_error("terminal fourth moment mismatch");
        for(size_t k=0;k<pairs.size();++k)if(std::abs(value.pair[k]-expected.pair[k])>1e-10)
            throw std::runtime_error("terminal pair moment mismatch");
    }
}

void measure_terminal(Report report,std::mt19937_64& policy,std::ostream& out) {
    const size_t initial_atoms=report.graph.m.size();
    const auto initial=forest_moments(report);
    const double initial_k=initial.negative_fourth();
    if(physical_bonds(report.graph.edges)!=physical_seam_bonds)
        throw std::runtime_error("initial quotient does not cover all physical seam bonds");
    const auto initial_wide=terminal(report,initial_k);
    double current=initial_k,child_gain=0;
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
    }
    const auto parent=choose_contact(report,current,4,-1);
    TerminalValue widened;
    double reached_contacts,most_omitted_bonds;
    if(parent.index<0) {
        widened=terminal(report,current);
        reached_contacts=report.graph.edges.size();
        most_omitted_bonds=widened.physical_omitted;
    } else {
        const auto [i,j,n]=report.graph.edges[parent.index];
        std::vector<bool> chosen(report.graph.edges.size());
        chosen[parent.index]=true;
        Set groups(report.graph.m.size());
        auto deleted=report;
        edit_graph(deleted,chosen,groups);
        const auto wide_minus=terminal(deleted,parent.deleted);
        groups.link(i,j);
        auto contracted=report;
        edit_graph(contracted,chosen,groups);
        const auto wide_plus=terminal(contracted,parent.contracted);
        const double p=parent.probability;
        widened={(1-p)*wide_minus.value+p*wide_plus.value,
                 (1-p)*wide_minus.retained+p*wide_plus.retained,
                 (1-p)*wide_minus.extra+p*wide_plus.extra,
                 (1-p)*wide_minus.physical_omitted+p*wide_plus.physical_omitted,
                 (1-p)*wide_minus.geometric_upper+p*wide_plus.geometric_upper};
        most_omitted_bonds=std::max(wide_minus.physical_omitted,wide_plus.physical_omitted);
        reached_contacts=(1-p)*deleted.graph.edges.size()+p*contracted.graph.edges.size();
    }
    const double immediate_parent_forest=current+parent.gain;
    if(widened.value<immediate_parent_forest-1e-12)throw std::runtime_error("terminal mixture lost baseline");
    out<<initial_k<<','<<initial_atoms<<','<<child_gain<<','<<current-initial_k<<','<<parent.gain
       <<','<<report.graph.m.size()<<','<<initial_wide.value<<','<<widened.value-immediate_parent_forest
       <<','<<initial_wide.retained<<','<<initial_wide.extra<<','<<widened.retained<<','<<widened.extra
       <<','<<reached_contacts<<','<<initial_wide.physical_omitted<<','<<widened.physical_omitted
       <<','<<widened.geometric_upper<<','<<most_omitted_bonds;
    for(double pair:initial.pair)out<<','<<pair;
    out<<'\n';
}
}

#ifndef SEAM_PORT_ENDPOINT_LIBRARY
int main(int argc,char** argv) {
    try {
        verify_terminal();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=6)throw std::invalid_argument("seed burn count stride output");
        const auto seed=std::stoull(argv[1]);
        const int burn=std::stoi(argv[2]),kept=std::stoi(argv[3]),stride=std::stoi(argv[4]);
        if(burn<0 || kept<1 || stride<1)throw std::invalid_argument("range");
        WindowChain sample(side,seed);
        std::mt19937_64 policy(seed^0x7a3748d276e42c11ULL);
        std::ofstream out(argv[5]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17)<<"initial_k,initial_atoms,child_expected_gain,child_realized_gain,"
           <<"parent_gain,arrived_atoms,initial_wide,terminal_gain,initial_retained,initial_extra,"
           <<"terminal_retained,terminal_extra,terminal_contacts,initial_physical_omitted,terminal_physical_omitted,"
           <<"terminal_geometric_upper,terminal_most_omitted";
        for(const auto [i,j]:pairs)out<<",initial_g"<<i<<j;
        out<<'\n';
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<kept;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            sample.sweep([&](Report report){measure_terminal(std::move(report),policy,out);},true);
        }
    } catch(const std::exception& error){std::cerr<<error.what()<<'\n';return 1;}
}
#endif

// Replay a fixed panel while hiding every leaf that meets an original window.
#ifdef PARTIAL_LEAF_ENDPOINT
#define SEAM_PORT_ENDPOINT_LIBRARY
#include "seam-port-endpoint.cpp"
#else
#define SEAM_LEAF_CHARGE_LIBRARY
#include "seam-leaf-charge.cpp"
#endif

namespace {
constexpr int original_side=16;
constexpr int leaf_side=4;
constexpr int volume=original_side*original_side*original_side;
constexpr int full_live_bonds=2304;
constexpr int hidden_bonds=4608;
constexpr int first_report=3, report_stride=32, panel_count=4;
constexpr int conditional_blocks=4, conditional_steps=128;

class PartialChain {
    std::vector<Edge> inside,parent_seams,full_live,partial_live;
    std::vector<int> leaf_of_inside;
    std::array<bool,64> marked_leaf{};
    std::array<std::vector<std::pair<int,double>>,4> windows;
    std::vector<std::uint8_t> spin,color;
    std::mt19937_64 random;
    static inline const auto cutoff=static_cast<uint64_t>(-std::expm1(-2*beta)*0x1p53);

    bool bond(int i,int j) {return spin[i]==spin[j] && (random()>>11)<cutoff;}
    static double bump(int point,int center) {
        const int distance=std::abs(point-center);
        if(6*distance>=original_side)return 0;
        const double t=6.*distance/original_side;
        return std::exp(1.-1./(1.-t*t));
    }
    static int leaf_index(int x,int y,int z) {
        return 16*(x/leaf_side)+4*(y/leaf_side)+z/leaf_side;
    }

    Report quotient(Set& groups,const std::vector<Edge>& live,bool partial) const {
        std::vector<Component> parts;
        std::vector<int> index(volume,-1);
        std::vector<Edge> links;
        auto remember=[&](int v) {
            const int root=groups.find(v);
            if(index[root]<0) {
                index[root]=int(parts.size());
                parts.push_back({-groups.a[root],root,0});
            }
            return index[root];
        };
        for(const auto [i,j]:live) {
            const int a=remember(i),b=remember(j);
            if(a==b)throw std::runtime_error("unqueried physical edge became a loop");
            links.emplace_back(a,b);
        }
        std::vector<WindowMass> masses(parts.size());
        std::vector<double> isolated(volume);
        for(int k=0;k<4;++k)for(const auto [i,w]:windows[k]) {
            const int root=groups.find(i),v=index[root];
            if(v>=0)masses[v][k]+=w;
            else if(partial)throw std::runtime_error("partial endpoint detached an original window site");
            else isolated[root]+=w;
        }
        double s2=0,s4=0,individual=0;
        for(int i=0;i<volume;++i)if(groups.a[i]<0) {
            const double square=double(groups.a[i])*groups.a[i];
            s2+=square;
            s4+=square*square;
            individual+=isolated[i]*isolated[i]/4.;
        }
        return {Quotient(parts,std::move(links),s2,s4,std::pow(original_side,2.5)),{},
                std::move(masses),individual,{}};
    }

public:
    explicit PartialChain(uint64_t seed):spin(volume),color(volume),random(seed) {
        const std::array<int,3> step{original_side*original_side,original_side,1};
        const std::array<int,4> octants{0,3,5,6};
        std::array<double,4> totals{};
        for(auto& s:spin)s=uint8_t(random()>>63);
        for(int x=0;x<original_side;++x)for(int y=0;y<original_side;++y)for(int z=0;z<original_side;++z) {
            const std::array<int,3> point{x,y,z};
            const int v=(x*original_side+y)*original_side+z;
            const int leaf=leaf_index(x,y,z);
            for(int axis=0;axis<3;++axis) {
                const int forward=point[axis]+1;
                if(forward==original_side)continue;
                const Edge edge{v,v+step[axis]};
                if(forward==original_side/2)parent_seams.push_back(edge);
                else {
                    inside.push_back(edge);
                    const bool lower=forward==leaf_side || forward==3*leaf_side;
                    leaf_of_inside.push_back(lower?-1:leaf);
                    if(lower)full_live.push_back(edge);
                }
            }
            for(int k=0;k<4;++k) {
                double w=1;
                for(int axis=0;axis<3;++axis)w*=bump(
                    point[axis],original_side/4+original_side/2*((octants[k]>>(2-axis))&1)
                );
                if(w>0) {
                    windows[k].emplace_back(v,w);
                    totals[k]+=w;
                    marked_leaf[leaf]=true;
                }
            }
        }
        for(int k=0;k<4;++k)for(auto& site:windows[k])site.second/=totals[k];
        full_live.insert(full_live.end(),parent_seams.begin(),parent_seams.end());
        partial_live=full_live;
        for(size_t e=0;e<inside.size();++e) {
            const int leaf=leaf_of_inside[e];
            if(leaf>=0 && marked_leaf[leaf])partial_live.push_back(inside[e]);
        }
        if(std::count(marked_leaf.begin(),marked_leaf.end(),true)!=32 ||
           full_live.size()!=full_live_bonds || partial_live.size()!=full_live_bonds+hidden_bonds)
            throw std::runtime_error("wrong frozen leaf partition");
    }

    void sweep(const std::function<void(Report,Report)>& observe={}) {
        Set native(volume);
        if(observe) {
            Set full(volume),partial(volume);
            for(size_t e=0;e<inside.size();++e) {
                const auto [i,j]=inside[e];
                if(!bond(i,j))continue;
                native.link(i,j);
                const int leaf=leaf_of_inside[e];
                if(leaf<0)continue;
                full.link(i,j);
                if(!marked_leaf[leaf])partial.link(i,j);
            }
            observe(quotient(full,full_live,false),quotient(partial,partial_live,true));
        } else {
            for(const auto [i,j]:inside)if(bond(i,j))native.link(i,j);
        }
        for(const auto [i,j]:parent_seams)if(bond(i,j))native.link(i,j);
        for(int v=0;v<volume;++v)if(native.a[v]<0)color[v]=uint8_t(random()>>63);
        for(int v=0;v<volume;++v)spin[v]=color[native.find(v)];
    }
};

void write_header(std::ostream& out) {
    out<<"report_index,initial_atoms,contacts";
    for(const auto [i,j]:pairs)out<<",initial_g"<<i<<j;
    out<<",partial_atoms,partial_contacts";
#ifdef PARTIAL_LEAF_ENDPOINT
    out<<",full_width,partial_width,full_omitted,partial_omitted";
#else
    for(int b=0;b<conditional_blocks;++b) {
        out<<",p"<<b<<"_horizon,p"<<b<<"_v";
        for(const auto [i,j]:pairs)out<<",p"<<b<<"_g"<<i<<j;
    }
#endif
    out<<'\n';
}

void measure(int report_index,const Report& full,const Report& partial,uint64_t seed,std::ostream& out) {
    const auto baseline=forest_moments(full);
    out<<report_index<<','<<full.mass.size()<<','<<full.graph.edges.size();
    for(const double g:baseline.pair)out<<','<<g;
    out<<','<<partial.mass.size()<<','<<partial.graph.edges.size();
#ifdef PARTIAL_LEAF_ENDPOINT
    if(physical_bonds(partial.graph.edges)!=full_live_bonds+hidden_bonds)
        throw std::runtime_error("partial residual graph misses physical bonds");
    const auto full_endpoint=terminal(full,baseline.negative_fourth());
    const TerminalGraph retained(partial.graph,terminal_width);
    const double value=eliminate(retained,partial.mass).negative_fourth();
    const double partial_forest=forest_moments(partial).negative_fourth();
    if(value<partial_forest-1e-12)throw std::runtime_error("partial width lost its baseline forest");
    out<<','<<full_endpoint.value<<','<<value<<','<<full_endpoint.physical_omitted
       <<','<<physical_bonds(partial.graph.edges)-physical_bonds(retained.physical);
#else
    std::mt19937_64 stream(seed ^ (0x815c9722e1ac87d3ULL+report_index));
    HeatBath sampler(partial);
    for(int b=0;b<conditional_blocks;++b) {
        std::mt19937_64 cftp(stream()),sw(stream());
        const auto draw=sampler.draw(cftp,sw,conditional_steps);
        out<<','<<draw.horizon<<','<<draw.variance;
        for(const double g:draw.pair)out<<','<<g;
    }
#endif
    out<<std::endl;
}
}

int main(int argc,char** argv) {
    try {
        if(argc==2 && std::string(argv[1])=="--verify") {
            verify_reports();
#ifdef PARTIAL_LEAF_ENDPOINT
            verify_terminal();
#else
            verify_heat_bath();
#endif
            WindowChain reference(original_side,7145);
            PartialChain candidate(7145);
            for(int i=0;i<3;++i) {
                Report full;
                reference.sweep([&](Report point){full=std::move(point);},true);
                candidate.sweep([&](const Report& replay,const Report&) {
                    const auto& a=full.graph;
                    const auto& b=replay.graph;
                    if(a.m!=b.m || full.mass!=replay.mass || full.isolated_variance!=replay.isolated_variance ||
                       a.edges.size()!=b.edges.size())
                        throw std::runtime_error("incorrect full report replay");
                    for(size_t e=0;e<a.edges.size();++e)
                        if(std::tie(a.edges[e].i,a.edges[e].j,a.edges[e].n)!=
                           std::tie(b.edges[e].i,b.edges[e].j,b.edges[e].n))
                            throw std::runtime_error("incorrect full report edge");
                });
            }
            return 0;
        }
        if(argc!=5)throw std::invalid_argument("seed burn stride output");
        const auto seed=std::stoull(argv[1]);
        const int burn=std::stoi(argv[2]),stride=std::stoi(argv[3]);
        if(burn<0 || stride<1)throw std::invalid_argument("invalid burn or stride");
        PartialChain sample(seed);
        std::ofstream out(argv[4]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17);
        write_header(out);
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<=first_report+report_stride*(panel_count-1);++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            if(rep%report_stride==first_report)sample.sweep(
                [&](const Report& full,const Report& partial){measure(rep,full,partial,seed,out);}
            );
            else sample.sweep();
        }
    } catch(const std::exception& error) {std::cerr<<error.what()<<'\n';return 1;}
}

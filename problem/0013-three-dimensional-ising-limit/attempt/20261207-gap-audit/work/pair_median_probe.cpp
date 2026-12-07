// Ordered pair-sum intersections on the native, four-sourced, five-box law.
#define FIVE_BOX_DECODER_NO_MAIN
#include "five_box_decoder.cpp"
#include <unordered_set>

struct JointReport {
    Components mobile;
    vector<char> defect;
    explicit JointReport(int n):mobile(n),defect(n){}
    int origin_class(const Pool& g,const vector<int>& first,const vector<int>& second,int a0){
        mobile.reset();std::fill(defect.begin(),defect.end(),0);defect[a0]=1;
        for(size_t e=0;e<g.cap.size();++e)if(g.cap[e]){
            int lower=std::max(0,first[e]+second[e]-g.cap[e]);
            int upper=std::min(first[e],second[e]);
            auto [u,v]=g.edges[e];
            if(lower<upper)mobile.join(u,v);
            if(lower&1){defect[u]^=1;defect[v]^=1;}
        }
        std::unordered_set<int> odd;
        for(int u=0;u<int(defect.size());++u)if(defect[u]){
            int root=mobile.root(u);
            if(!odd.insert(root).second)odd.erase(root);
        }
        if(odd.size()!=1)std::abort();
        return *odd.begin();
    }
};

struct Analyzer {
    static constexpr int fields=43;
    Pool& g;
    vector<unsigned char> support;
    vector<int> sum[3],queue,seen,incidence,joint;
    int stamp=0;
    JointReport decoder;
    explicit Analyzer(Pool& graph):g(graph),support(g.edges.size()),seen(g.deg.size()),
        incidence(g.deg.size()),joint(g.deg.size()),decoder(g.deg.size()){
        for(auto& layer:sum)layer.resize(g.edges.size());
    }
    void reset(){
        std::fill(support.begin(),support.end(),0);
        for(auto& layer:sum)std::fill(layer.begin(),layer.end(),0);
    }
    void record(size_t e,int label,int units){
        support[e]|=1<<label;
        for(int j=1;j<4;++j)if(label==0||label==j)sum[j-1][e]+=units;
    }
    void flood(int x,int mask,int bit){
        ++stamp;queue.clear();queue.push_back(x);seen[x]=stamp;
        for(size_t k=0;k<queue.size();++k){
            int u=queue[k];incidence[u]|=1<<bit;
            for(int j=0;j<g.deg[u];++j){
                int e=g.adj[u][j];if(!(mask&support[e]))continue;
                auto [a,b]=g.edges[e];int v=a+b-u;
                if(seen[v]!=stamp){seen[v]=stamp;queue.push_back(v);}
            }
        }
    }
    vector<double> read(const array<int,4>& ends,const vector<int>& domain,int w,int x){
        std::fill(incidence.begin(),incidence.end(),0);
        std::fill(joint.begin(),joint.end(),0);
        for(int i=0;i<4;++i)flood(x,1<<i,i);
        for(int j=1;j<4;++j){
            int mask=1|(1<<j);flood(x,mask,4+2*(j-1));flood(x,15^mask,5+2*(j-1));
        }
        array<int,3> joint_number{},joint_radius{};
        for(int j=0;j<3;++j){
            auto& first=sum[(j+1)%3];auto& second=sum[(j+2)%3];
            int root=decoder.origin_class(g,first,second,ends[0]);
            if(root!=decoder.mobile.root(x))std::abort();
            for(int v:domain)if(root==decoder.mobile.root(v)){
                joint[v]|=1<<j;++joint_number[j];
                joint_radius[j]=std::max(joint_radius[j],dist_inf(xyz(v,w),xyz(x,w)));
            }
        }
        array<int,3> count{},radius{};
        int n_same=0,n_pure=0,n_joint=0;
        array<int,2> far_same{},far_pure{},far_triple{},far_joint{},far_no_pure{},far_joint_sites{};
        array<int,2> threshold{(w+15)/16,(w+7)/8};
        for(int v:domain){
            int d=dist_inf(xyz(v,w),xyz(x,w)),inc=incidence[v],p=0;
            int singles=__builtin_popcount(unsigned(inc&15));
            for(int j=0;j<3;++j)if(((inc>>(4+2*j))&3)==3){
                p|=1<<j;++count[j];radius[j]=std::max(radius[j],d);
            }
            for(int j=0;j<3;++j)if((joint[v]&(1<<j))&&((p&(7^(1<<j)))!=(7^(1<<j))))std::abort();
            bool same=__builtin_popcount(unsigned(p))>=2,pure=singles>=2;
            if((pure&&!same)||(joint[v]&&!same))std::abort();
            n_same+=same;n_pure+=pure;n_joint+=bool(joint[v]);
            for(int r=0;r<2;++r)if(d>=threshold[r]){
                far_same[r]+=same;far_pure[r]+=pure;far_triple[r]+=singles>=3;
                far_joint[r]|=joint[v];far_no_pure[r]+=same&&!pure;
                far_joint_sites[r]+=bool(joint[v]);
            }
        }
        array<int,3> classes{};
        for(int j=0;j<3;++j){
            int first_mask=1|(1<<(j+1)),second_mask=15^first_mask;
            decoder.mobile.reset();
            for(size_t e=0;e<support.size();++e)if((support[e]&first_mask)&&(support[e]&second_mask)){
                auto [u,v]=g.edges[e];decoder.mobile.join(u,v);
            }
            std::unordered_set<int> roots;
            for(int v:domain)if(((incidence[v]>>(4+2*j))&3)==3)
                roots.insert(decoder.mobile.root(v));
            classes[j]=int(roots.size());
            if(classes[j]>count[j]||classes[j]<1)std::abort();
        }
        std::sort(classes.begin(),classes.end());
        std::sort(count.begin(),count.end());std::sort(radius.begin(),radius.end());
        if(count[0]==0)std::abort();
        vector<double> out{
            double(count[0]),double(count[1]),double(count[2]),(1./count[1]+1./count[2])/3.,
            double(count[1]<=4),double(count[1]<=8),double(count[1]<=16),
            double(n_same),double(n_pure),double(n_joint),
            (1./joint_number[0]+1./joint_number[1]+1./joint_number[2])/3.,
            (joint_number[0]+joint_number[1]+joint_number[2])/3.,
            (joint_radius[0]+joint_radius[1]+joint_radius[2])/3.,
            double(radius[1])
        };
        for(int r=0;r<2;++r){
            out.push_back(radius[1]>=threshold[r]);
            out.push_back(far_same[r]>0);out.push_back(far_pure[r]>0);
            out.push_back(far_same[r]>0&&far_pure[r]==0);
            out.push_back(far_triple[r]>0);out.push_back(far_joint[r]>0);
            out.push_back(far_same[r]);out.push_back(far_pure[r]);
            out.push_back(far_no_pure[r]);out.push_back(far_joint_sites[r]);
            out.push_back(__builtin_popcount(unsigned(far_joint[r]))/3.);
        }
        out.push_back(classes[0]);out.push_back(classes[1]);out.push_back(classes[2]);
        out.push_back(1./classes[1]);out.push_back(1./count[1]);
        out.push_back(classes[1]<=4);out.push_back(classes[1]<=8);
        if(out.size()!=fields)std::abort();
        return out;
    }
};
template<class Measure>
int sample_pair_reports(int argc,char**argv){
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if(w<16||w>64||w%8||id<0||warm<0||steps<1)return 2;
    double beta=.221654626;
    std::mt19937_64 rng(0xfa9cb2ee12ULL+Bits(w)*162531+Bits(id)*143645);
    auto uniform=[&](){return std::generate_canonical<double,53>(rng);};
    vector<Sample> layers;layers.reserve(4);
    for(int i=0;i<4;++i)layers.emplace_back(w,2*w-1,1,false,beta,rng(),(i+id)%2==0);
    int n=layers[0].size;Pool graph(layers[0]);Measure analyze(graph);Components merged(n);
    vector<Site> f;array<vector<Site>,4> ports;vector<int> domain;
    make_boxes(w,f,ports,domain);
    array<int,4> order{0,1,2,3};vector<array<int,4>> perms;
    do{perms.push_back(order);}while(std::next_permutation(order.begin(),order.end()));
    vector<vector<array<double,4>>> mass(4,vector<array<double,4>>(n));
    vector<double> full(n),weight(domain.size());vector<double> sums(3+Measure::fields);int nonzero=0;
    vector<unsigned char> occupied;
    for(int iter=-warm;iter<steps;++iter){
        for(auto& l:layers)l.sweep();if(iter<0)continue;
        double g=0;
        for(int i=0;i<4;++i){
            std::fill(full.begin(),full.end(),0.);
            std::fill(mass[i].begin(),mass[i].end(),array<double,4>{});
            for(auto a:f){int r=layers[i].fk.root(a.v);g+=a.weight*(2*full[r]+a.weight)/4;full[r]+=a.weight;}
            for(int j=0;j<4;++j)for(auto a:ports[j])mass[i][layers[i].fk.root(a.v)][j]+=a.weight;
        }
        sums[0]+=g;
        auto by_perm=[&](int v,const array<int,4>& p){
            double h=1;for(int i=0;i<4;++i)h*=mass[i][layers[i].fk.root(v)][p[i]];return h;
        };
        double H=0;
        for(size_t j=0;j<domain.size();++j){weight[j]=0;for(auto& p:perms)weight[j]+=by_perm(domain[j],p);H+=weight[j];}
        sums[1]+=H;sums[2]+=H*H;if(H==0)continue;
        ++nonzero;double draw=uniform()*H;int x=-1;
        for(size_t j=0;j<domain.size();++j)if(weight[j]>0){x=domain[j];draw-=weight[j];if(draw<=0)break;}
        double hx=0;for(auto& p:perms)hx+=by_perm(x,p);
        draw=uniform()*hx;array<int,4> selected{};
        for(auto& p:perms)if(by_perm(x,p)>0){selected=p;draw-=by_perm(x,p);if(draw<=0)break;}
        array<int,4> ends{};merged.reset();std::fill(graph.cap.begin(),graph.cap.end(),0);analyze.reset();
        for(int i=0;i<4;++i){
            int j=selected[i],r=layers[i].fk.root(x);draw=uniform()*mass[i][r][j];
            for(auto a:ports[j])if(layers[i].fk.root(a.v)==r){ends[j]=a.v;draw-=a.weight;if(draw<=0)break;}
            layers[i].add_current(merged,x,ends[j],&occupied);
            for(size_t e=0;e<occupied.size();++e)if(occupied[e])
                {int units=positive_units(beta,layers[i].odd[e],uniform());
                    graph.cap[e]+=units;analyze.record(e,j,units);}
        }
        auto credits=analyze.read(ends,domain,w,x);
        for(size_t i=0;i<credits.size();++i)sums[i+3]+=H*credits[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<warm<<' '<<steps<<' '<<nonzero;
    for(double a:sums)std::cout<<' '<<a;std::cout<<'\n';
    return 0;
}


#ifndef PAIR_REPORT_NO_MAIN
int main(int argc,char**argv) { return sample_pair_reports<Analyzer>(argc,argv); }
#endif

// Prefixes of two native odd trails, and all alternative origins left after the queries.
#include "planted_arm_sample.hpp"
#include <iomanip>

struct StoppedArm {
    const vector<Edge>& edges;
    vector<std::array<int,6>> incident;
    vector<int> degree;
    vector<unsigned char> support, parity, in_domain;
    vector<unsigned char> seen[2], asked[2], component[2];
    vector<int> queue;
    explicit StoppedArm(const PlantedArms& a) : edges(a.layers[0].edges),
        incident(a.layers[0].size), degree(incident.size()), support(edges.size()),
        parity(edges.size()), in_domain(incident.size()) {
        for (size_t e=0;e<edges.size();++e) {
            auto [v,w]=edges[e];
            incident[v][degree[v]++]=e;incident[w][degree[w]++]=e;
        }
        for (int v : a.domain) in_domain[v]=1;
        for (int h=0;h<2;++h) {
            seen[h].resize(incident.size());asked[h].resize(edges.size());
            component[h].resize(incident.size());
        }
    }

    void read(const PlantedArms& a) {
        for (size_t e=0;e<edges.size();++e) {
            support[e]=0;parity[e]=0;
            for (int i=0;i<4;++i) {
                if (a.occupied[i][e]) support[e]|=1<<i;
                if (a.layers[i].odd[e]) parity[e]|=1<<i;
            }
        }
    }
    void clear_queries() {
        for (int i=0;i<2;++i) {
            std::fill(asked[i].begin(),asked[i].end(),0);
            std::fill(seen[i].begin(),seen[i].end(),0);
        }
    }
    void flood(int side,int start,int mask) {
        auto& found=component[side];
        std::fill(found.begin(),found.end(),0);
        queue.clear();queue.push_back(start);found[start]=1;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int t=0;t<degree[v];++t) {
                int e=incident[v][t];
                if (!(support[e]&mask)||asked[side][e]) continue;
                auto [a,b]=edges[e];int u=a+b-v;
                if (!found[u]) { found[u]=1;queue.push_back(u); }
            }
        }
    }
    bool advance(int side,int label,int& v) {
        for (int i=0;i<degree[v];++i) {
            int e=incident[v][i];if (asked[side][e]) continue;
            asked[side][e]=1;
            if (parity[e]&(1<<label)) {
                auto [a,b]=edges[e];v=a+b-v;seen[side][v]=1;
                return true;
            }
        }
        return false;
    }
    int candidates(const vector<int>& domain) const {
        int n=0;for (int v : domain) if (component[0][v]&&component[1][v]) ++n;
        return n;
    }
    std::array<double,9> partition(const PlantedArms& a,int j,int k,int l) {
        int red=(1<<0)|(1<<j), blue=(1<<k)|(1<<l);
        clear_queries();
        flood(0,a.endpoint[j],red);flood(1,a.endpoint[l],blue);
        int initial=candidates(a.domain);
        if (!initial||!component[0][a.x]||!component[1][a.x]) std::abort();
        std::array<double,9> out{};
        out[0]=1./initial;
        // Two single-trail requests: anywhere in the other root, and inside D.
        for (int local=0;local<=1;++local) {
            clear_queries();
            int v=a.endpoint[0];seen[0][v]=1;
            while (!component[1][v] || (local && !in_domain[v])) {
                if (!advance(0,0,v)) std::abort(); // A planted trail always visits X.
            }
            flood(0,a.endpoint[j],red);
            int count=candidates(a.domain);
            bool survives=component[0][a.x];
            if (survives&&!count) std::abort();
            out[1+2*local]=survives?1./count:0.;
            out[2+2*local]=survives;
        }
        // Alternate single odd-edge steps. A stuck lane stays at rest while the other advances.
        clear_queries();
        int position[2]={a.endpoint[0],a.endpoint[k]};
        int label[2]={0,k};
        bool moving[2]={true,true};
        for (int h=0;h<2;++h) seen[h][position[h]]=1;
        bool meet=position[0]==position[1]&&in_domain[position[0]];
        int hit=meet?position[0]:-1;
        for (int turn=0;!meet&& (moving[0]||moving[1]);turn=1-turn) {
            if (!moving[turn]) continue;
            moving[turn]=advance(turn,label[turn],position[turn]);
            int v=position[turn];
            if (moving[turn]&&in_domain[v]&&seen[1-turn][v]) {meet=true;hit=v;}
        }
        if (!meet) std::abort();
        flood(0,a.endpoint[j],red);flood(1,a.endpoint[l],blue);
        int count=candidates(a.domain);
        bool survives=component[0][a.x]&&component[1][a.x];
        out[5]=survives?1./count:0.;
        out[6]=survives;
        out[7]=survives && hit==a.x;
        out[8]=initial;
        return out;
    }
};

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),steps=std::stoi(argv[4]);
    if (w<8||w%8||w>64||id<0||burn<0||steps<1) return 2;
    PlantedArms arms(w,id);StoppedArm probe(arms);
    std::array<double,12> sums{};int nonzero=0;
    for (int t=-burn;t<steps;++t) {
        arms.sweep();if (t<0) continue;
        bool present=arms.draw();
        sums[0]+=arms.variance;sums[1]+=arms.weight;sums[2]+=arms.weight*arms.weight;
        if (!present) continue;
        ++nonzero;probe.read(arms);
        std::array<double,9> score{};
        int successes=0;
        for (const auto roles : {std::array<int,3>{1,2,3},{2,1,3},{3,1,2}}) {
            auto result=probe.partition(arms,roles[0],roles[1],roles[2]);
            successes+=int(result[2]);
            for (size_t i=0;i<score.size();++i) score[i]+=result[i]/3;
        }
        if (successes<2) std::abort();
        for (size_t i=0;i<score.size();++i) sums[3+i]+=arms.weight*score[i];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<steps<<' '<<nonzero;
    for (double s:sums) std::cout<<' '<<s;
    std::cout<<'\n';
}

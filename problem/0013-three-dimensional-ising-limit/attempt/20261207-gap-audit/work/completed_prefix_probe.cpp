// Complete the actual ordered suffix by switching one labelled unit on each BFS path edge.
#include "planted_arm_sample.hpp"
#include <iomanip>
#include <set>

struct CompletedPrefix {
    const vector<Edge>& edges;
    int w, origin, diameter;
    vector<vector<int>> incident;
    vector<unsigned char> retired, past, red, blue, flipped, read, future;
    vector<int> order, queue, parent;
    static constexpr int block_sizes = 4, column_count = 26 + 4*block_sizes;
    using Scores = std::array<double,column_count>;

    CompletedPrefix(const PlantedArms& a,int width) : edges(a.layers[0].edges), w(width),
        origin(a.domain.front()), diameter(w/4-1), incident(a.layers[0].size),
        retired(edges.size()), past(incident.size()), red(incident.size()), blue(incident.size()),
        flipped(edges.size()), read(edges.size()), future(incident.size()), parent(incident.size()) {
        for (size_t i=0; i<edges.size(); ++i) {
            auto [v,u]=edges[i];
            incident[v].push_back(i);
            incident[u].push_back(i);
        }
    }

    int walk(int v,const vector<unsigned char>& odd,vector<unsigned char>& checked,
             const vector<unsigned char>* toggle=nullptr) {
        for (int e : incident[v]) {
            if (checked[e]) continue;
            checked[e]=1;
            if (!(bool(odd[e]) ^ (toggle && (*toggle)[e]))) continue;
            auto [u,z]=edges[e];
            return u+z-v;
        }
        std::abort();
    }

    void prefix(const PlantedArms& a) {
        std::fill(retired.begin(),retired.end(),0);
        std::fill(past.begin(),past.end(),0);
        order.clear();
        int v=a.endpoint[0];
        while (v!=a.x) {
            if (!past[v]) order.push_back(v);
            past[v]=1;
            v=walk(v,a.layers[0].odd,retired);
        }
    }

    void flood(const PlantedArms& a,int i,int j,bool cut,vector<unsigned char>& found) {
        std::fill(found.begin(),found.end(),0);
        queue.clear();queue.push_back(a.x);found[a.x]=1;
        for (size_t h=0;h<queue.size();++h) {
            int v=queue[h];
            for (int e : incident[v]) {
                if ((cut&&retired[e]) || !(a.occupied[i][e]||a.occupied[j][e])) continue;
                auto [u,z]=edges[e];
                int next=u+z-v;
                if (!found[next]) {
                    found[next]=1;queue.push_back(next);
                    if (cut) parent[next]=e;
                }
            }
        }
    }

    std::array<int,3> coord(int v) const {
        return {v%w,(v/w)%w,v/(w*w)};
    }
    bool inside(int v) const {
        auto q=coord(v),p=coord(origin);
        for (int d=0;d<3;++d) if (q[d]<p[d] || q[d]>p[d]+diameter) return false;
        return true;
    }
    int distance(int v,int u) const {
        auto p=coord(v),q=coord(u);
        return std::max({std::abs(p[0]-q[0]),std::abs(p[1]-q[1]),std::abs(p[2]-q[2])});
    }
    int cell(int v,int side) const {
        auto p=coord(v),q=coord(origin);
        return (p[0]-q[0])/side + w*((p[1]-q[1])/side + w*((p[2]-q[2])/side));
    }
    int span(const vector<int>& sites,int x) const {
        auto lo=coord(x),hi=lo;
        for (int v : sites) {
            auto p=coord(v);
            for (int d=0;d<3;++d) { lo[d]=std::min(lo[d],p[d]);hi[d]=std::max(hi[d],p[d]); }
        }
        return std::max({hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]});
    }

    Scores measure(const PlantedArms& a) {
        Scores out{};
        prefix(a);
        for (int i=1;i<4;++i) {
            int mates[2], k=0;
            for (int j=1;j<4;++j) if (j!=i) mates[k++]=j;
            flood(a,0,i,true,red);
            flood(a,mates[0],mates[1],false,blue);
            if (past[a.endpoint[i]]) continue;
            vector<int> allowed, earlier, later;
            for (int v : a.domain)
                if (v!=a.x && !past[v] && red[v] && blue[v]) allowed.push_back(v);
            out[0]+=allowed.size();
            if (!red[a.endpoint[i]]) continue;
            for (int v : order) if (inside(v)&&blue[v]) earlier.push_back(v);
            std::fill(flipped.begin(),flipped.end(),0);
            for (int v=a.endpoint[i];v!=a.x;) {
                int e=parent[v];flipped[e]=1;
                auto [p,q]=edges[e];v=p+q-v;
            }
            read=retired;
            std::fill(future.begin(),future.end(),0);
            int pos=a.x;
            while (pos!=a.endpoint[i]) {
                pos=walk(pos,a.layers[0].odd,read,&flipped);
                if (!red[pos]) std::abort();
                if (pos!=a.x && !past[pos] && !future[pos] && blue[pos] && inside(pos))
                    later.push_back(pos);
                future[pos]=1;
            }
            if (later.size()>allowed.size()) std::abort();
            int P=earlier.size(),F=later.size(),C=allowed.size();
            int gap=earlier.empty()?diameter:distance(a.x,earlier.back());
            int budget=span(allowed,a.x), exact=span(later,a.x);
            double logcap=std::log1p(diameter);
            out[1]+=1;out[2]+=P==0;out[3]+=F==0;out[4]+=1./(1+P+F);
            out[5]+=C;out[6]+=F;out[7]+=P;out[8]+=C==0;out[9]+=(C<2)/2.;
            out[10]+=(C<4)/4.;out[11]+=std::max(0.,std::log1p(gap)-std::log1p(budget))/logcap;
            out[12]+=std::max(0.,std::log1p(gap)-std::log1p(exact))/logcap;
            out[13]+=budget<1&&gap>=1;out[14]+=budget<2&&gap>=2;
            out[15]+=budget<4&&gap>=4;out[16]+=budget<8&&gap>=8;
            out[17]+=C>=1 && budget<gap;out[18]+=C>=1 && P>=1 && budget<gap;
            out[19]+=P>=1 && F>=1;
            if (P>0) {
                auto prev=coord(earlier.back()), center=coord(a.x);
                double gap_square=0, direction_mean=0;
                for (int dx=-1;dx<=1;++dx) for (int dy=-1;dy<=1;++dy) for (int dz=-1;dz<=1;++dz) {
                    int norm_square=dx*dx+dy*dy+dz*dz;
                    if (!norm_square) continue;
                    auto at=[&](const std::array<int,3>& q) {return dx*q[0]+dy*q[1]+dz*q[2];};
                    int top=at(center);
                    for (int v:allowed) top=std::max(top,at(coord(v)));
                    int clearance=std::max(0,at(prev)-top);
                    gap_square=std::max(gap_square,double(clearance*clearance)/norm_square);
                    direction_mean+=double(clearance)/(diameter*(std::abs(dx)+std::abs(dy)+std::abs(dz))*26);
                }
                double convex=gap_square/(3*diameter*diameter);
                size_t s=20+4*block_sizes;
                out[s]+=convex/16;out[s+1]+=direction_mean;
                out[s+2]+=convex>=1./16;
                out[s+3]+=(C>0)*convex/16;out[s+4]+=(C>0)*direction_mean;
                out[s+5]+=C>0 && budget>=gap && convex>0;
            }
            for (int h=0;h<block_sizes;++h) {
                int side=1<<h, here=cell(a.x,side);
                std::set<int> seen,poss,real;
                for (int v:earlier) seen.insert(cell(v,side));
                if (seen.count(here)) continue;
                seen.insert(here);
                for (int v:allowed) if (!seen.count(cell(v,side))) poss.insert(cell(v,side));
                for (int v:later) if (!seen.count(cell(v,side))) real.insert(cell(v,side));
                size_t j=20+4*h;
                out[j]+=1;out[j+1]+=poss.empty();out[j+2]+=(poss.size()<2)/2.;
                out[j+3]+=1./(seen.size()+real.size());
            }
        }
        for (double& v : out) v/=3;
        return out;
    }
};

int main(int argc,char** argv) {
    if (argc!=5) return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),burn=std::stoi(argv[3]),sweeps=std::stoi(argv[4]);
    if (w<8||w%8||w>64||id<0||burn<0||sweeps<1) return 2;
    PlantedArms a(w,id);CompletedPrefix probe(a,w);
    std::array<double,3> totals{};
    CompletedPrefix::Scores scores{};
    int nz=0;
    for (int t=-burn;t<sweeps;++t) {
        a.sweep();if(t<0)continue;
        bool any=a.draw();
        totals[0]+=a.variance;totals[1]+=a.weight;totals[2]+=a.weight*a.weight;
        if (!any) continue;
        ++nz;auto val=probe.measure(a);
        for (size_t j=0;j<scores.size();++j) scores[j]+=a.weight*val[j];
    }
    std::cout<<std::setprecision(16)<<w<<' '<<id<<' '<<burn<<' '<<sweeps<<' '<<nz;
    for (double t:totals) std::cout<<' '<<t;
    for (double s:scores) std::cout<<' '<<s;
    std::cout<<'\n';
}

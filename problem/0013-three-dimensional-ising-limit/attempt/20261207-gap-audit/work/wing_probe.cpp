// Read one native-root TSV from contact_current_probe.cpp. Output conditional FK moments.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using std::array;
using std::pair;
using std::vector;

struct Edge { int a, b, stage; };

struct Geometry {
    int w, k, layers, n;
    vector<Edge> edges;
    vector<vector<pair<int,int>>> neighbors;
    vector<vector<int>> windows;
    vector<char> cap;
    Geometry(int width, int spacing, int x, int y, const vector<int>& root, bool both, bool window_cap)
        : w(width), k(spacing), layers(2*w+k-1), n(w*w*layers), neighbors(n), cap(n) {
        const int area=w*w, offset=w*area;
        vector<bool> marked(n);
        for (int v : root) marked.at(v+offset)=true;
        for (int i=0; i<n; ++i) {
            int z=i/area, h=i%area;
            auto add = [&](int j) {
                int stage=0;
                if (marked[i] || marked[j]) {
                    auto depth=[&](int v) {
                        int d=v/area-w;
                        return marked[v] ? (both ? std::min(d,k-2-d) : d) : -1;
                    };
                    int first=std::max(depth(i),depth(j));
                    stage=first<2 ? 1 : first<4 ? 2 : 3;
                }
                int e=edges.size();
                edges.push_back({i,j,stage});
                neighbors[i].push_back({j,e});
                neighbors[j].push_back({i,e});
            };
            if (h%w+1<w) add(i+1);
            if (h/w+1<w) add(i+w);
            if (z+1<layers) add(i+area);
        }
        for (auto [tip,r] : vector<pair<int,int>>{{x,2},{x,3},{y,2},{y,3}}) {
            const int ox=std::clamp(tip%w-r/2,0,w-r);
            const int oy=std::clamp(tip%area/w-r/2,0,w-r);
            const int oz=tip==x ? w-r : w+k-1;
            vector<int> window;
            for (int z=oz;z<oz+r;++z)
                for (int j=oy;j<oy+r;++j)
                    for (int i=ox;i<ox+r;++i)
                        window.push_back(z*area+j*w+i);
            windows.push_back(window);
        }
        if(window_cap) {
            for(int i : windows[1]) cap[i]=1;
        } else {
            for(int z : {w-1,w+k-1})
                for(int i=z*area;i<(z+1)*area;++i) cap[i]=1;
        }
    }
};

struct Graph {
    const Geometry& g;
    vector<char> open;
    vector<int> mark, queue, parent, count;
    int tag=0;
    explicit Graph(const Geometry& geometry, int level, bool cold)
        : g(geometry), open(g.edges.size()), mark(g.n), parent(g.n), count(g.n) {
        queue.reserve(g.n);
        if (cold)
            for (int j=0;j<(int)open.size();++j) open[j]=g.edges[j].stage<=level;
    }
    bool alternative_path(int edge) {
        auto [start,target,stage]=g.edges[edge];
        ++tag;
        queue.clear();
        queue.push_back(start);
        mark[start]=tag;
        for (size_t i=0;i<queue.size();++i) {
            for (auto [u,e] : g.neighbors[queue[i]]) {
                if (e==edge || !open[e] || mark[u]==tag) continue;
                if (u==target) return true;
                queue.push_back(u);
                mark[u]=tag;
            }
        }
        return false;
    }
    bool is_cap(int v) const {
        return g.cap[v];
    }
    int reach_wall_or_target(int start, int target, int skip) {
        ++tag;
        queue.clear();
        queue.push_back(start);
        mark[start]=tag;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            if(v==target) return 2;
            if(is_cap(v)) return 1;
            for(auto [u,e] : g.neighbors[v]) {
                if(e==skip || !open[e] || mark[u]==tag) continue;
                queue.push_back(u); mark[u]=tag;
            }
        }
        return 0;
    }
    bool wired_path(int e) {
        auto [a,b,stage]=g.edges[e];
        int first=reach_wall_or_target(a,b,e);
        if(first==2) return true;
        return first==1 && reach_wall_or_target(b,-1,e)==1;
    }
    int find(int a) {
        while (a!=parent[a]) { parent[a]=parent[parent[a]]; a=parent[a]; }
        return a;
    }
    int cap_components(bool erase) {
        std::iota(parent.begin(),parent.end(),0);
        for(size_t i=0;i<open.size();++i) {
            auto [a,b,stage]=g.edges[i];
            if(open[i] && (!erase || stage==0)) parent[find(a)]=find(b);
        }
        int total=0;
        ++tag;
        for(int v=0;v<g.n;++v) if(is_cap(v)) {
            int c=find(v);
            if(mark[c]!=tag) { ++total; mark[c]=tag; }
        }
        return total;
    }
    vector<pair<double,double>> moments() {
        std::iota(parent.begin(),parent.end(),0);
        for (size_t i=0;i<open.size();++i) {
            if (!open[i]) continue;
            auto e=g.edges[i];
            parent[find(e.a)]=find(e.b);
        }
        vector<pair<double,double>> result;
        for (auto& win : g.windows) {
            vector<int> touch;
            for (int i : win) { int a=find(i); if (!count[a]++) touch.push_back(a); }
            double v=0,four=0;
            for (int a : touch) {
                double square=count[a]*count[a];
                v+=square;
                four+=square*square;
                count[a]=0;
            }
            result.push_back({v,3*v*v-2*four});
        }
        return result;
    }
};

int main(int argc,char**argv) {
    if (argc<8 || argc>10) return 1;
    std::ifstream input(argv[1]);
    int row=std::stoi(argv[2]), chain=std::stoi(argv[3]);
    int warm=std::stoi(argv[4]), batches=std::stoi(argv[5]), steps=std::stoi(argv[6]);
    double beta=std::stod(argv[7]);
    bool pressure=argc>=9;
    bool both=argc==10 && std::string(argv[9])=="both";
    bool window_cap=argc==10 && std::string(argv[9])=="left3";
    if (argc==10 && !both && !window_cap) return 1;
    double fugacity=pressure ? std::stod(argv[8]) : 2.;
    if(fugacity<1 || fugacity>2) return 4;
    std::string line, cell;
    std::getline(input,line);
    for (int i=0;i<=row;++i) if (!std::getline(input,line)) return 2;
    std::istringstream stream(line);
    vector<std::string> data;
    while(std::getline(stream,cell,'\t')) data.push_back(cell);
    int w=std::stoi(data.at(0)), k=std::stoi(data.at(1));
    if(std::stoi(data.at(2))!=0 || w<3) return 3;
    std::istringstream rootstream(data.at(13)); vector<int> root;
    while(std::getline(rootstream,cell,',')) root.push_back(std::stoi(cell));
    Geometry g(w,k,std::stoi(data.at(11)),std::stoi(data.at(12)),root,both,window_cap);
    vector<Graph> graph;
    for(int d=0;d<4;++d) graph.emplace_back(g,d,chain%2==1);
    std::mt19937_64 rng(12348701ull+w*421363ull+chain*131449ull+k*591311ull+row*323713ull);
    auto low=uint64_t(std::ldexp(std::tanh(beta),64));
    auto high=uint64_t(std::ldexp(-std::expm1(-2*beta),64));
    vector<int> order(g.edges.size()); std::iota(order.begin(),order.end(),0);
    vector<double> v(16), fourth(16), gain(12);
    double p_edge=-std::expm1(-2*beta);
    auto middle=uint64_t(std::ldexp(p_edge/(p_edge+fugacity*(1-p_edge)),64));
    double direct=0, induced=0, one=0;
    array<double,3> layer{};
    for(int iter=-warm;iter<batches*steps;++iter) {
        std::shuffle(order.begin(),order.end(),rng);
        for(int e : order) {
            auto u=rng();
            bool is_open=u<low;
            for(int d=g.edges[e].stage;d<4;++d) {
                if(pressure && !both && !window_cap && d!=0 && d!=3) continue;
                if (!is_open && u<high)
                    is_open=u<middle ? graph[d].wired_path(e) : graph[d].alternative_path(e);
                graph[d].open[e]=is_open;
            }
        }
        if(iter<0) continue;
        if(pressure) {
            int base=graph[0].cap_components(false), full=graph[3].cap_components(false);
            int erased=graph[3].cap_components(true);
            if(both || window_cap) {
                array<int,4> clusters={base,graph[1].cap_components(false),graph[2].cap_components(false),full};
                for(int j=0;j<3;++j) {
                    if(clusters[j]<clusters[j+1]) throw std::runtime_error("FK shell coupling lost ordering");
                    layer[j]+=clusters[j]-clusters[j+1];
                }
            }
            if(erased<full || base<erased) throw std::runtime_error("FK wall coupling lost ordering");
            direct+=erased-full; induced+=base-erased; one+=std::exp2(full-erased);
            if((iter+1)%steps==0) {
                std::cout<<w<<'\t'<<k<<'\t'<<row<<'\t'<<chain<<'\t'<<iter/steps<<'\t'<<steps
                    <<'\t'<<std::setprecision(15)<<fugacity<<'\t'<<direct/steps<<'\t'<<induced/steps
                    <<'\t'<<one/steps;
                if(both || window_cap) for(double a : layer) std::cout<<'\t'<<a/steps;
                std::cout<<'\n'; layer.fill(0);
                direct=0; induced=0; one=0;
            }
            continue;
        }
        vector<pair<double,double>> last;
        for(int d=0;d<4;++d) {
            auto current=graph[d].moments();
            for(int i=0;i<4;++i) {
                v[d*4+i]+=current[i].first;
                fourth[d*4+i]+=current[i].second;
                if(d>0) {
                    double dv=current[i].first-last[i].first;
                    if(dv<0) throw std::runtime_error("nested FK connectivity lost");
                    gain[(d-1)*4+i]+=dv;
                }
            }
            last=std::move(current);
        }
        if((iter+1)%steps==0) {
            for(int d=1;d<=3;++d) for(int i=0;i<4;++i)
                std::cout<<w<<'\t'<<k<<'\t'<<row<<'\t'<<chain<<'\t'<<iter/steps<<'\t'<<steps<<'\t'
                  <<d<<'\t'<<i<<'\t'<<std::setprecision(15)<<v[d*4+i]/steps<<'\t'
                  <<fourth[d*4+i]/steps<<'\t'<<gain[(d-1)*4+i]/steps<<'\n';
            std::fill(v.begin(),v.end(),0); std::fill(fourth.begin(),fourth.end(),0);
            std::fill(gain.begin(),gain.end(),0);
        }
    }
}

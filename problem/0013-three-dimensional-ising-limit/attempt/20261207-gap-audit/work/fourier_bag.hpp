// Exact unnormalized posterior numerators at all vertices of a connected block.
// Three binary Fourier coordinates encode the first three color-parity constraints.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <queue>
#include <set>
#include <tuple>
#include <vector>

struct FourierBag {
    using Integer=mpz_class;
    using EdgeData=std::tuple<int,int,int>;
    struct Bucket {
        std::vector<int> separator,child;
        std::vector<std::pair<int,int>> bonds;
        std::vector<unsigned> outer_index;
        std::vector<std::vector<unsigned>> child_index;
        std::vector<signed char> outer_sign,up_sign;
        std::vector<int> shift;
        std::vector<signed char> edge_sign;
        std::vector<Integer> up,down;
        int charge=0;
    };
    int width=0;
    std::uint64_t work=0;
    std::vector<Integer> score;
    std::vector<int> order;
    std::vector<Bucket> bags;
    static int character(int a,int s){return __builtin_parity(unsigned(a&s))?-1:1;}
    static int spin(unsigned z,int slot){return slot<0?0:int(z>>(3*slot)&7);}
    // Width is a certificate from this explicit greedy ordering.
    bool solve(int n,const std::vector<EdgeData>& edges,const std::array<int,3>& terminal,
               int limit=4,std::uint64_t budget=1200000) {
        if(n<1)return false;
        width=0;work=0;order.clear();bags.assign(n,{});score.clear();
        std::vector<std::set<int>> adj(n);
        for(auto [u,v,m]:edges){if(m<1||u==v)std::abort();adj[u].insert(v);adj[v].insert(u);}
        using Entry=std::pair<int,int>;
        std::priority_queue<Entry,std::vector<Entry>,std::greater<Entry>> todo;
        for(int u=0;u<n;++u)todo.push({int(adj[u].size()),u});
        std::vector<int> rank(n,-1);
        while(!todo.empty()){
            auto [d,u]=todo.top();todo.pop();
            if(rank[u]>=0||d!=int(adj[u].size()))continue;
            width=std::max(width,d);if(width>limit)return false;
            rank[u]=order.size();order.push_back(u);
            auto& sep=bags[u].separator;sep.assign(adj[u].begin(),adj[u].end());
            for(int v:sep){adj[v].erase(u);for(int w:sep)if(w!=v)adj[v].insert(w);
                todo.push({int(adj[v].size()),v});}
        }
        for(int u:order){
            auto& sep=bags[u].separator;
            std::sort(sep.begin(),sep.end(),[&](int a,int b){return rank[a]<rank[b];});
            if(!sep.empty())bags[sep[0]].child.push_back(u);
        }
        for(int u:order){
            const auto& b=bags[u];
            work+=(std::uint64_t(1)<<(3*b.separator.size()))*(1+b.child.size());
        }
        if(work>budget)return false;
        for(auto [u,v,m]:edges){
            if(rank[u]>rank[v])std::swap(u,v);
            const auto& sep=bags[u].separator;
            int slot=std::find(sep.begin(),sep.end(),v)-sep.begin();
            if(slot==int(sep.size()))std::abort();bags[u].bonds.push_back({slot,m});
        }
        for(int j=0;j<3;++j)bags[terminal[j]].charge^=1<<j;
        for(int u:order){
            auto& b=bags[u];for(int c:b.child)b.charge^=bags[c].charge;
            int d=b.separator.size();
            unsigned entries=1u<<(3*d),boundary=d?entries/8:1;
            b.up.assign(boundary,0);b.down.assign(boundary,0);
            b.outer_index.assign(entries,0);b.outer_sign.resize(entries);b.up_sign.resize(entries);
            b.edge_sign.resize(entries);b.shift.resize(entries);
            std::vector<std::vector<int>> slot(b.child.size());
            b.child_index.assign(b.child.size(),std::vector<unsigned>(entries));
            for(size_t j=0;j<b.child.size();++j){
                auto& cs=bags[b.child[j]].separator;if(cs.empty()||cs[0]!=u)std::abort();
                for(size_t h=1;h<cs.size();++h){
                    auto it=std::find(b.separator.begin(),b.separator.end(),cs[h]);
                    if(it==b.separator.end())std::abort();slot[j].push_back(it-b.separator.begin());
                }
            }
            for(unsigned z=0;z<entries;++z){
                int first=d?spin(z,0):0;unsigned dest=0;
                for(int j=1;j<d;++j)dest|=unsigned(spin(z,j)^first)<<(3*(j-1));
                b.outer_index[z]=dest;b.up_sign[z]=character(b.charge,first);
                b.outer_sign[z]=character(7^b.charge,first);
                int sign=1,shift=0;
                for(auto [s,m]:b.bonds){
                    int k=__builtin_popcount(unsigned(spin(z,s)));
                    if(k==0)shift+=m;
                    if(k==2){sign=0;break;}
                    if(k==3&&(m&1))sign=-sign;
                }
                b.edge_sign[z]=sign;b.shift[z]=shift;
                if(!sign)continue;
                Integer value=sign;value<<=shift;
                for(size_t j=0;j<b.child.size();++j){
                    unsigned idx=0;
                    for(size_t h=0;h<slot[j].size();++h)idx|=unsigned(spin(z,slot[j][h]))<<(3*h);
                    b.child_index[j][z]=idx;
                    value*=bags[b.child[j]].up[idx];
                }
                if(b.up_sign[z]>0)b.up[dest]+=value;else b.up[dest]-=value;
            }
        }
        int root=order.back();if(bags[root].charge!=7)std::abort();bags[root].down[0]=1;
        score.assign(n,0);
        for(auto it=order.rbegin();it!=order.rend();++it){
            int u=*it;auto& b=bags[u];size_t degree=b.child.size();
            std::vector<Integer> prefix(degree+1);
            for(unsigned z=0;z<b.edge_sign.size();++z){
                if(!b.edge_sign[z])continue;
                prefix[0]=b.down[b.outer_index[z]];
                if(prefix[0]==0)continue;
                prefix[0]<<=b.shift[z];
                if(b.edge_sign[z]*b.outer_sign[z]<0)prefix[0]=-prefix[0];
                for(size_t j=0;j<degree;++j)
                    prefix[j+1]=prefix[j]*bags[b.child[j]].up[b.child_index[j][z]];
                score[u]+=prefix[degree];
                Integer suffix=1;
                for(size_t j=degree;j-->0;){
                    unsigned i=b.child_index[j][z];auto& c=bags[b.child[j]];
                    if(suffix==1)c.down[i]+=prefix[j];else c.down[i]+=prefix[j]*suffix;
                    suffix*=c.up[i];
                }
            }
            if(score[u]<0)std::abort();
        }
        return true;
    }
};

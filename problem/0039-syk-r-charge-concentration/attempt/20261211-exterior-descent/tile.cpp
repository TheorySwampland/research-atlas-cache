// Scalar exterior actions of four independent quintic blocks.
#define SEPTIC_INPUT_ONLY
#include "septic.cpp"
#include <array>

struct Tile {
    int states;
    vector<int> deg;
    vector<vector<int>> move;
    vector<int> cost;
    // k=0 is the six-state summand. k>0 is a negative copy and k markers.
    Tile(int k) {
        if(!k) {
            states=6;
            deg={0,1,2,3,1,2};
            cost={0,2,3,1,2};
            move={{0,1,2,3,4,5},{2,3,-1,-1,-1,-1},{3,-1,-1,-1,-1,-1},
                  {-1,-1,-1,-1,5,-1},{-1,-1,-1,-1,3,-1}};
            return;
        }
        states=4*(k+1);
        cost={0,2,3};
        move.assign(3+2*k,vector<int>(states,-1));
        for(int j=0;j<states;++j) {
            deg.push_back(j%4);
            move[0][j]=j;
            if(j%4<2) move[1][j]=j+2;
            if(j%4==0 && j) move[2][j]=j+3;
        }
        for(int j=1;j<=k;++j) {
            cost.push_back(1);
            cost.push_back(3);
            move[2*j+1][0]=4*j+1;
            move[2*j+1][2]=4*j+3;
            move[2*j+2][0]=4*j+3;
        }
    }
};

using Index=array<int,4>;
struct Product {
    array<Tile,4> tiles;
    vector<Index> words;
    map<int,vector<Index>> basis;
    void list(int p,int d,Index a,bool operators) {
        if(p==4) {
            if(!operators) basis[d].push_back(a);
            else if(d==5) words.push_back(a);
            return;
        }
        const auto& weight=operators?tiles[p].cost:tiles[p].deg;
        for(int i=0;i<int(weight.size());++i) {
            a[p]=i;
            list(p+1,d+weight[i],a,operators);
        }
    }
    Product(int n,int k):tiles{Tile(0),Tile(n>=3?k:0),Tile(n>=2?k:0),Tile(n>=1?k:0)} {
        list(0,0,{},true);
        list(0,0,{},false);
    }
    int check() {
        int miss=0;
        for(int d=0;d<4;++d) {
            auto& src=basis[d];
            auto& tgt=basis[d+5];
            Mat m(tgt.size(),src.size());
            for(int j=0;j<m.cols();++j) {
                int seq=2;
                for(const auto& h:words) {
                    int value=power(++seq);
                    Index out{};
                    int prefix=0;
                    for(int p=0;p<4;++p) {
                        int x=src[j][p];
                        out[p]=tiles[p].move[h[p]][x];
                        if(out[p]<0) {value=0;break;}
                        if((prefix*tiles[p].cost[h[p]])%2) value=-value;
                        prefix+=tiles[p].deg[x];
                    }
                    if(value) {
                        int row=lower_bound(tgt.begin(),tgt.end(),out)-tgt.begin();
                        assert(row<m.rows() && tgt[row]==out);
                        m.at(row,j)=mod(m.get(row,j)+value);
                    }
                }
            }
            int r=m.rank();
            cout<<" ("<<m.rows()<<","<<m.cols()<<","<<r<<")";
            miss+=m.cols()-r;
        }
        cout<<endl;
        return miss;
    }
};

#ifndef TILE_INPUT_ONLY
int main() {
    flint_set_num_threads(1);
    int defect=0;
    for(int n=0;n<=2;++n) {
        Product p(n,2);
        cout<<n<<" marked "<<p.words.size()<<" words";
        defect+=p.check();
    }
    return defect?1:0;
}
#endif

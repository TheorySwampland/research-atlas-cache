// Additional weak summand, including both orders of M followed by u.
#define TILE_INPUT_ONLY
#include "tile.cpp"

Tile special(int k) {
    if(k<0) {
        Tile a(0);
        a.states=1;
        a.deg={2};
        a.move={{0}};
        a.cost={0};
        return a;
    }
    if(k==0) {
        Tile a(0);
        a.states=5;
        a.deg={0,1,2,3,1};
        a.move={{0,1,2,3,4},{2,3,-1,-1,-1},{3,-1,-1,-1,-1},{-1,-1,-1,-1,3}};
        a.cost={0,2,3,2};
        return a;
    }
    Tile a(2*k);
    int d=a.states++;
    a.deg.push_back(2);
    a.cost.resize(3+2*k);
    a.move.resize(3+2*k);
    for(auto& m:a.move) m.push_back(-1);
    a.move[0][d]=d;
    vector<int> M(a.states,-1);
    M[0]=d;
    for(int j=1;j<=k;++j) {
        int tgt=4*(j+k)+3;
        M[4*j+1]=tgt;
        a.move[2*j+1][d]=tgt;
        vector<int> Mu(a.states,-1);
        Mu[0]=tgt;
        a.move.push_back(Mu);
        a.cost.push_back(3);
    }
    a.move.push_back(M);
    a.cost.push_back(2);
    return a;
}

int main() {
    flint_set_num_threads(1);
    int defect=0;
    for(int pattern=0;pattern<4;++pattern) {
        Tile left((pattern&1)?2:0), right((pattern&2)?3:0);
        for(int h=-1;h<=1;++h) {
            Product a(0,1);
            a.tiles={left,right,Tile(0),special(h)};
            a.words.clear(); a.basis.clear();
            a.list(0,0,{},true);
            a.list(0,0,{},false);
            cout<<pattern<<" "<<h<<" "<<a.words.size();
            defect+=a.check();
        }
    }
    return defect?1:0;
}

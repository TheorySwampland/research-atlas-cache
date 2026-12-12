// The four-label summands, with the first two blocks as in tile.cpp.
#define TILE_INPUT_ONLY
#include "tile.cpp"

Tile linked() {
    Tile t(3);
    t.cost={0,2,3,1,2,3,3};
    t.move.resize(3);
    t.move.resize(7,vector<int>(16,-1));
    t.move[3][0]=5; t.move[3][2]=7; t.move[3][8]=13; t.move[3][10]=15;
    t.move[4][0]=10; t.move[4][5]=15;
    t.move[5][0]=7; t.move[5][8]=15;
    t.move[6][0]=15;
    return t;
}

#ifndef TWO_INPUT_ONLY
int main() {
    flint_set_num_threads(1);
    int defect=0;
    for(int pattern=0;pattern<4;++pattern) for(int h=0;h<=2;++h) {
        Product a(0,1);
        a.tiles={Tile((pattern&1)?2:0),Tile((pattern&2)?3:0),h?linked():Tile(0),h==2?linked():Tile(0)};
        a.words.clear(); a.basis.clear();
        a.list(0,0,{},true);
        a.list(0,0,{},false);
        cout<<pattern<<" "<<h<<" "<<a.words.size();
        defect+=a.check();
    }
    return defect?1:0;
}
#endif

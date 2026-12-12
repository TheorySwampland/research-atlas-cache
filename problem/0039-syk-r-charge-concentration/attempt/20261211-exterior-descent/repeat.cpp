// Replacing both ordinary marked inputs by the same two-direction module.
#define TWO_INPUT_ONLY
#include "two.cpp"

int main() {
    flint_set_num_threads(1);
    int defect=0;
    for(int h=1;h<=2;++h) {
        Product a(0,1);
        a.tiles={Tile(2),Tile(2),linked(),h==1?Tile(0):linked()};
        a.words.clear(); a.basis.clear();
        a.list(0,0,{},true);
        a.list(0,0,{},false);
        cout<<h<<" "<<a.words.size();
        defect+=a.check();
    }
    return defect?1:0;
}

// The additional 14-variable middle pairing in the quintic case.
#define ODD_INPUT_ONLY
#include "odd.cpp"

int main() {
    flint_set_num_threads(1);
    Algebra old13(13);
    Form c13=old13.f(5,0,2),p13=old13.f(3,0,41);
    Test adjacent{"C4-13"},cubic{"P-13"};
    for(int i=0;i<13;++i) {
        adjacent.check(old13.act(c13,old13.b(4,i),old13.b(9,i)),-1,i);
        Layer a(old13,c13,5,i),b(old13,c13,5,-i);
        cubic.check(a.pairing(p13,b),-1,i);
    }
    int d=adjacent.report()+cubic.report();
    Algebra e(14);
    Form C=e.f(5,0,2),L=e.f(2,0,27),U=e.square(L),P=e.f(3,0,41);
    Test old{"C4"},middle{"middle"},bottom{"bottom"};
    map<int,Layer> A,J;
    for(int i=0;i<7;++i) {
        old.check(e.act(C,e.b(4,i),e.b(9,i)),-1,i);
        A.emplace(i,Layer(e,C,5,i));
        J.emplace(i,Layer(e,C,6,i));
    }
    for(int i=0;i<7;++i) {
        int j=e.norm(-i);
        bottom.check(A.at(i).pairing(U,A.at(j)),-1,i);
        int x=J.at(i).dim(),y=J.at(j).dim();
        Mat m(y+A.at(j).dim(),x+A.at(i).dim());
        m.put(0,0,J.at(i).pairing(L,J.at(j)));
        m.put(0,x,A.at(i).pairing(P,J.at(j)));
        m.put(y,0,J.at(i).pairing(P,A.at(j)));
        middle.check(m,-1,i);
    }
    int failure=old.report()+middle.report()+bottom.report();
    return (failure+d)?1:0;
}

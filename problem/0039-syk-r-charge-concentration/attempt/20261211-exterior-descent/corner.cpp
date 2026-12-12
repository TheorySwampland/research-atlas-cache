// Extra maps on one marked summand. Refer to odd.cpp for the coefficient data.
#define ODD_INPUT_ONLY
#include "odd.cpp"

Mat join(const Mat& a,const Mat& b) {
    assert(a.rows()==b.rows());
    Mat m(a.rows(),a.cols()+b.cols());
    m.put(0,0,a);
    m.put(0,a.cols(),b);
    return m;
}

int main() {
    flint_set_num_threads(1);
    Algebra e(17);
    Form C=e.f(5,0,2),P=e.f(3,0,41),L=e.f(2,1,27),M=e.f(2,-1,73);
    Form Lu,Mu;
    int u=1<<8;
    for(auto [a,x]:L) if(!(a&u)) Lu[a|u]=mod(sign(a,u)*x);
    for(auto [a,x]:M) if(!(a&u)) Mu[a|u]=mod(sign(a,u)*x);
    map<int,Layer> A,J;
    for(int w=-2;w<=2;++w) {
        A.emplace(w,Layer(e,C,7,w));
        J.emplace(w,Layer(e,C,8,w));
    }
    Mat W=A.at(0).pairing(P,A.at(0)).kernel();
    assert(W.cols()==1);
    Mat lu=A.at(0).pairing(Lu,A.at(-1))*W;
    Mat mu=A.at(0).pairing(Mu,A.at(1))*W;
    Mat B0=J.at(0).pairing(L,A.at(-1)).kernel();
    Mat image=J.at(0).pairing(M,A.at(1))*B0;
    Mat augmented=join(image,mu);
    cout<<"MB,Mu "<<image.cols()<<" "<<augmented.rank()<<endl;
    assert(augmented.rank()==image.cols()+1);

    Mat pa=A.at(1).pairing(P,A.at(-1));
    Mat relation=join(pa,lu).kernel();
    assert(relation.cols()==1 && relation.get(pa.cols(),0)!=0);
    // The first coordinates specify a nonzero multiple of P^{-1}LuW.
    Mat lift=relation.sub(pa.cols(),1);
    Mat mw=A.at(0).pairing(M,J.at(1))*W;
    Mat ma=A.at(1).pairing(M,J.at(0))*lift;
    Mat testW=join(A.at(-2).pairing(L,J.at(1)),mw);
    Mat testA=join(A.at(-1).pairing(L,J.at(0)),ma);
    cout<<"MW,Ma modulo LA "<<testW.rank()<<" "<<testA.rank()<<endl;
    assert(testW.rank()==testW.cols() && testA.rank()==testA.cols());

    Mat middle=J.at(-1).pairing(M,A.at(2));
    assert(middle.rank()==middle.rows());
    Mat km=middle.kernel();
    Mat edges=J.at(-1).pairing(L,A.at(0))*km;
    Mat B1=J.at(1).pairing(L,A.at(-2)).kernel();
    Mat base=J.at(1).pairing(M,A.at(0))*B1;
    Mat pairing=W.trans()*edges;
    cout<<"edge "<<pairing.rank()<<" "<<base.cols()<<" "<<join(base,edges).rank()<<endl;
    assert(pairing.rank()==1 && join(base,edges).rank()>base.cols());
    return 0;
}

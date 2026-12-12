// Three independent vector actions on the common kernel at degree 6.
#define ODD_INPUT_ONLY
#include "odd.cpp"

int main() {
    flint_set_num_threads(1);
    Algebra e(14);
    Form C=e.f(5,0,2),P=e.f(3,0,41),R=e.f(3,0,97);
    map<int,Layer> A,J;
    map<int,Mat> kernel;
    Test pair{"pair"},four{"four"},gram{"gram"},corner{"corner"},together{"together"};
    for(int i=0;i<7;++i) {
        A.emplace(i,Layer(e,C,5,i));
        J.emplace(i,Layer(e,C,6,i));
    }
    int dim=0;
    for(int i=0;i<7;++i) {
        Layer& dual=A.at(e.norm(-i));
        Mat m(2*dual.dim(),J.at(i).dim());
        m.put(0,0,J.at(i).pairing(P,dual));
        m.put(dual.dim(),0,J.at(i).pairing(R,dual));
        pair.check(m,m.rows(),i);
        kernel.emplace(i,m.kernel());
        dim+=kernel.at(i).cols();
    }
    cout<<"joint kernel "<<dim<<endl;
    assert(dim==625);
    for(int i=0;i<7;++i) {
        int width=e.b(2,i).size();
        for(int h=0;h<4;++h) width+=kernel.at(e.norm(i-h)).cols();
        Mat out(e.b(7,i).size(),width);
        out.put(0,0,e.act(C,e.b(2,i),e.b(7,i)));
        int pos=e.b(2,i).size();
        for(int h=0;h<4;++h) {
            int w=e.norm(i-h);
            Form u={{1<<h,1}};
            Mat m=e.act(u,J.at(w).rep,e.b(7,i))*J.at(w).cycles*kernel.at(w);
            out.put(0,pos,m);
            pos+=m.cols();
        }
        assert(pos==width);
        four.check(out,-1,i);
    }
    Form L=e.f(2,0,27),O=e.f(2,0,47),LL=e.square(L),OO=e.square(O),LO;
    for(auto [a,x]:L) for(auto [b,y]:O) if(!(a&b))
        LO[a|b]=mod(LO[a|b]+sign(a,b)*int((long long)x*y%prime));
    for(int i=0;i<7;++i) {
        auto& a=A.at(i);
        auto& b=A.at(e.norm(-i));
        Mat m(2*b.dim(),2*a.dim());
        Mat prod=a.pairing(LO,b);
        m.put(0,0,a.pairing(LL,b)); m.put(b.dim(),a.dim(),a.pairing(OO,b));
        m.put(0,a.dim(),prod); m.put(b.dim(),0,prod);
        gram.check(m,-1,i);
        Form ww={{(1<<0)|(1<<7),1}};
        Mat u=J.at(i).pairing(ww,J.at(e.norm(-i)));
        Mat f=kernel.at(e.norm(-i)).trans()*u*kernel.at(i);
        corner.check(f,-1,i);
        int width=e.b(2,i).size()+2*a.dim();
        for(int h=0;h<3;++h) width+=kernel.at(e.norm(i-h)).cols();
        int top=e.b(7,i).size();
        Mat aug(top+b.dim(),width);
        aug.put(0,0,e.act(C,e.b(2,i),e.b(7,i)));
        int pos=e.b(2,i).size();
        for(int h=0;h<3;++h) {
            int w=e.norm(i-h);
            Mat action=e.act({{1<<h,1}},J.at(w).rep,e.b(7,i))*J.at(w).cycles*kernel.at(w);
            aug.put(0,pos,action);
            pos+=action.cols();
        }
        aug.put(0,pos,e.act(O,a.rep,e.b(7,i))*a.cycles);
        aug.put(top,pos,prod);
        pos+=a.dim();
        aug.put(0,pos,e.act(L,a.rep,e.b(7,i))*a.cycles);
        aug.put(top,pos,a.pairing(LL,b));
        together.check(aug,-1,i);
    }
    return pair.report()+four.report()+gram.report()+corner.report()+together.report()?1:0;
}

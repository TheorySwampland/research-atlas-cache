// Nonic strong blocks in 17 variables, with two alternating slots and
// a symmetric slot. All arithmetic is over F_65521.
#define SEPTIC_INPUT_ONLY
#include "septic.cpp"

int main() {
    flint_set_num_threads(1);
    Algebra e(17);
    Form C=e.f(9,0,2),P=e.f(7,0,27),R=e.f(5,0,41),L=e.f(2,0,73);
    Form N=e.square(L);
    Form O;
    for(auto [a,x]:L) for(auto [b,y]:N) if(!(a&b))
        O[a|b]=mod(O[a|b]+sign(a,b)*int((long long)x*y%prime));
    Test strong{"strong"},bottom{"P"},next{"R"},l0{"L0"},l1{"L1"},l2{"L2"},q1{"N1"},q0{"O0"},r0{"R0"};
    for(int w=-36;w<=36;++w) {
        strong.check(e.act(C,e.b(4,w),e.b(13,w)),-1,w);
        auto test=[&](int j,int a,const Form& f,Test& checker) {
            const auto& x=e.b(j,w); const auto& y=e.b(j+a-9,w);
            const auto& u=e.b(j+9,w); const auto& v=e.b(j+a,w);
            Mat m(u.size()+v.size(),x.size()+y.size());
            m.put(0,0,e.act(C,x,u));
            m.put(u.size(),0,e.act(f,x,v));
            m.put(u.size(),x.size(),e.act(C,y,v));
            checker.check(m,-1,w);
        };
        test(5,7,P,bottom); test(6,5,R,next);
        test(5,2,L,l0); test(6,2,L,l1); test(7,2,L,l2);
        test(6,4,N,q1); test(5,6,O,q0); test(5,5,R,r0);
    }
    map<int,Mat> H;
    int total=0;
    for(int w=-35;w<=35;++w) {
        auto& a=e.b(7,w);
        auto& y=e.b(3,w);
        auto& u=e.b(16,w);
        auto& t=e.b(12,w);
        Mat m(u.size()+t.size(),a.size()+y.size());
        m.put(0,0,e.act(C,a,u));m.put(u.size(),0,e.act(R,a,t));
        m.put(u.size(),a.size(),e.act(C,y,t));
        Mat z=m.kernel();
        H.emplace(w,z.sub(a.size(),z.cols()));
        total+=z.cols();
    }
    cout<<"H "<<total<<endl;
    assert(total==13923);
    Test restricted{"restricted"},extra{"extra"};
    Form d=e.f(3,0,109),d1=e.f(3,1,67);
    for(int w=0;w<=35;++w) {
        auto& x=e.b(7,w); auto& y=e.b(7,-w);
        Mat pair(y.size(),x.size());
        for(int i=0;i<pair.rows();++i) for(int j=0;j<pair.cols();++j) {
            if(y[i]&x[j]) continue;
            int h=e.full^(x[j]|y[i]);
            pair.at(i,j)=mod(d.at(h)*sign(h,x[j])*sign(h|x[j],y[i]));
        }
        Mat g=H.at(-w).trans()*pair*H.at(w);
        restricted.check(g,g.cols()-(w==0),w);
        if(w!=0) restricted.check(g.trans(),g.rows(),-w);
        if(w==0) {
            Mat z=H.at(w)*g.kernel();
            Mat j=e.act(C,e.b(6,1),e.b(15,1)).kernel();
            auto& v=e.b(10,1);
            auto& b=e.b(1,1);
            Mat m(v.size(),b.size()+j.cols()+z.cols());
            m.put(0,0,e.act(C,b,v));
            m.put(0,b.size(),e.act(N,e.b(6,1),v)*j);
            m.put(0,b.size()+j.cols(),e.act(d1,x,v)*z);
            extra.check(m);
        }
    }
    return restricted.report()+extra.report()+strong.report()+bottom.report()+next.report()+l0.report()
        +l1.report()+l2.report()+q1.report()+q0.report()+r0.report()?1:0;
}

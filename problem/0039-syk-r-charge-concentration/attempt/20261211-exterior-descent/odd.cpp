// Exact weight blocks of the quintic on 17 variables.
#define SEPTIC_INPUT_ONLY
#include "septic.cpp"

struct Layer {
    int top;
    Basis rep;
    Mat cycles;
    static Basis complement(Algebra& e, const Form& C, int k,int w) {
        auto& src=e.b(k,w);
        Mat boundary=e.act(C,e.b(k-5,w),src).trans();
        int rank=nmod_mat_rref(boundary.a);
        assert(rank==boundary.rows());
        Basis rep;
        int r=0;
        for(int j=0;j<boundary.cols();++j) {
            if(r<rank && boundary.get(r,j)!=0) ++r;
            else rep.push_back(src[j]);
        }
        assert(r==rank);
        return rep;
    }
    Layer(Algebra& e,const Form& C,int k,int w):
        top(e.full), rep(complement(e,C,k,w)),cycles(e.act(C,rep,e.b(k+5,w)).kernel()) {}
    int dim() const {return cycles.cols();}
    Mat pairing(const Form& f,const Layer& b) const {
        Mat m(b.rep.size(),rep.size());
        for(int i=0;i<m.rows();++i) for(int j=0;j<m.cols();++j) {
            int u=rep[j],v=b.rep[i];
            if(u&v) continue;
            int a=top^(u|v);
            auto pos=f.find(a);
            if(pos!=f.end()) m.at(i,j)=mod(pos->second*sign(a,u)*sign(a|u,v));
        }
        return b.cycles.trans()*m*cycles;
    }
};

#ifndef ODD_INPUT_ONLY
int main() {
    flint_set_num_threads(1);
    Algebra e(17);
    Form C=e.f(5,0,2),P=e.f(3,0,41),L=e.f(2,1,27),M=e.f(2,-1,73);
    map<int,Layer> A,J;
    map<int,Mat> W,B;
    Test fourth{"C4"},fifth{"C5"},sixth{"C6"};
    for(int w=-36;w<=36;++w) {
        fourth.check(e.act(C,e.b(4,w),e.b(9,w)),-1,w);
        fifth.check(e.act(C,e.b(5,w),e.b(10,w)),e.b(5,w).size()-(w==0),w);
        sixth.check(e.act(C,e.b(6,w),e.b(11,w)),e.b(6,w).size()-e.b(1,w).size(),w);
    }
    int failure=fourth.report()+fifth.report()+sixth.report();
    if(failure) return 1;
    for(int w=-37;w<=37;++w) {
        A.emplace(w,Layer(e,C,7,w));
        J.emplace(w,Layer(e,C,8,w));
    }
    int kw=0,kb=0;
    Test p{"P"},l{"L"},dual{"M"};
    for(int w=-36;w<=36;++w) {
        Mat gram=A.at(w).pairing(P,A.at(-w));
        p.check(gram,gram.cols()-(w==0),w);
        W.emplace(w,gram.kernel());
        kw+=W.at(w).cols();
        Mat ell=J.at(w).pairing(L,A.at(-w-1));
        l.check(ell,ell.rows(),w);
        B.emplace(w,ell.kernel());
        kb+=B.at(w).cols();
        Mat m=J.at(w).pairing(M,A.at(1-w))*B.at(w);
        dual.check(m,-1,w);
    }
    failure+=p.report()+l.report()+dual.report();
    cout<<"W,B "<<kw<<" "<<kb<<endl;
    assert(kw==1 && kb==8125 && W.at(0).cols()==1);
    Test vectors{"vectors"};
    for(int i=0;i<17;++i) {
        int w=i-7;
        Mat m=J.at(w+1).pairing(M,A.at(-w))*B.at(w+1);
        Form Lv;
        int v=1<<i;
        for(auto [u,z]:L) if(!(u&v)) Lv[u|v]=mod(sign(u,v)*z);
        Mat direction=A.at(0).pairing(Lv,A.at(-w))*W.at(0);
        Mat aug(m.rows(),m.cols()+1);
        aug.put(0,0,m);
        aug.put(0,m.cols(),direction);
        vectors.check(aug,-1,w);
    }
    failure+=vectors.report();
    return failure?1:0;
}
#endif

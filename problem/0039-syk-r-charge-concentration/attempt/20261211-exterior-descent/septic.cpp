// Small exact linear systems for the 13-, 15- and 17-variable septic blocks.
// All matrices and coefficients live in F_65521. No sampled inputs.
#include <flint/nmod_mat.h>
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>
using namespace std;
constexpr int prime = 65521;

struct Mat {
    nmod_mat_t a;
    Mat(int rows, int cols) { nmod_mat_init(a, rows, cols, prime); }
    Mat(const Mat& b) { nmod_mat_init_set(a, b.a); }
    ~Mat() { nmod_mat_clear(a); }
    int rows() const { return nmod_mat_nrows(a); }
    int cols() const { return nmod_mat_ncols(a); }
    auto& at(int i, int j) { return nmod_mat_entry(a, i, j); }
    int get(int i, int j) const { return nmod_mat_entry(a, i, j); }
    void put(int r, int c, const Mat& b) {
        assert(r>=0 && c>=0 && r+b.rows()<=rows() && c+b.cols()<=cols());
        for(int i=0;i<b.rows();++i) for(int j=0;j<b.cols();++j)
            at(i+r,j+c)=b.get(i,j);
    }
    Mat sub(int r,int c) const {
        assert(r<=rows() && c<=cols());
        Mat out(r,c);
        for(int i=0;i<r;++i) for(int j=0;j<c;++j) out.at(i,j)=get(i,j);
        return out;
    }
    Mat trans() const {
        Mat out(cols(),rows());
        nmod_mat_transpose(out.a,a);
        return out;
    }
    Mat operator*(const Mat& b) const {
        assert(cols()==b.rows());
        Mat out(rows(),b.cols());
        nmod_mat_mul(out.a,a,b.a);
        return out;
    }
    int rank() const {return nmod_mat_rank(a);}
    Mat kernel() const {
        Mat out(cols(),cols());
        int k=nmod_mat_nullspace(out.a,a);
        Mat b=out.sub(cols(),k);
        assert(b.rank()==k && k+rank()==cols());
        assert(nmod_mat_is_zero(((*this)*b).a));
        return b;
    }
};

int power(int x) {
    long long y=1, z=x%prime;
    for(int k=433;k;k/=2) {
        if(k%2) y=y*z%prime;
        z=z*z%prime;
    }
    return int(y);
}

int sign(int a,int b) {
    int parity=0;
    while(a) {
        int bit=a&-a;
        parity^=__builtin_parity(b&(bit-1));
        a-=bit;
    }
    return parity?-1:1;
}
int mod(int x) {return (x%prime+prime)%prime;}

using Basis=vector<int>;
using Form=map<int,int>;
struct Algebra {
    int n, full;
    map<pair<int,int>,Basis> bases;
    Algebra(int n):n(n),full((1<<n)-1) {
        for(int a=0;a<=full;++a) {
            int wt=0;
            for(int i=0;i<n;++i) if(a&(1<<i)) wt+=i-(n==17?8:0);
            bases[{__builtin_popcount(a),norm(wt)}].push_back(a);
        }
    }
    int norm(int w) const {
        if(n==17) return w;
        int modulus=n==14?7:n;
        return (w%modulus+modulus)%modulus;
    }
    const Basis& b(int j,int w) {return bases[{j,norm(w)}];}
    Form f(int j,int w,int seed) {
        Form out;
        for(int a:b(j,w)) out[a]=power(++seed);
        return out;
    }
    Form square(const Form& g) {
        Form out;
        for(auto [a,u]:g) for(auto [b,v]:g) if(!(a&b))
            out[a|b]=mod(out[a|b]+sign(a,b)*int((long long)u*v%prime));
        return out;
    }
    Mat act(const Form& g,const Basis& src,const Basis& tgt) {
        Mat out(tgt.size(),src.size());
        for(int i=0;i<out.rows();++i) for(int j=0;j<out.cols();++j) {
            int a=src[j],v=tgt[i];
            if((v&a)!=a) continue;
            auto it=g.find(v^a);
            if(it!=g.end()) out.at(i,j)=mod(it->second*sign(v^a,a));
        }
        return out;
    }
    Mat low(int k,int w,const Form& C) {
        return act(C,b(k,w),b(k+7,w)).kernel();
    }
    Mat gram(const Form& g,int k,int w,int l,int z,const Form& C) {
        auto& src=b(k,w);
        auto& dual=b(l,z);
        Mat m(dual.size(),src.size());
        for(int i=0;i<m.rows();++i) for(int j=0;j<m.cols();++j) {
            int a=src[j],v=dual[i];
            if(a&v) continue;
            int u=full^(a|v);
            auto it=g.find(u);
            if(it!=g.end()) m.at(i,j)=mod(it->second*sign(u,a)*sign(u|a,v));
        }
        return low(l,z,C).trans()*m*low(k,w,C);
    }
};

struct Test {
    string name;
    int total=0,largest=0,defect=0;
    void check(const Mat& a,int want=-1,int w=0) {
        if(want<0) want=a.cols();
        const int actual=a.rank();
        if(want!=actual) {
            cout<<name<<" weight "<<w<<" expected "<<want<<" got "<<actual<<endl;
            defect+=abs(want-actual);
        }
        total+=actual;
        largest=max(largest,a.cols());
    }
    int report() const {
        cout<<name<<" total "<<total<<" max_columns "<<largest<<" defect "<<defect<<endl;
        return defect;
    }
};

int small() {
    Algebra e(13);
    Form C=e.f(7,0,2),L=e.f(2,0,27),L2=e.square(L);
    Test strong{"strong13"},depth1{"depth1"},depth2{"depth2"},quart{"quart"},
        qmod{"qmod"},mixed{"mixed"},span{"span"},qker{"qker"},dker{"dker"};
    const int shift[]={1,-1,-2,7,5};
    for(int w=0;w<13;++w) {
        strong.check(e.act(C,e.b(3,w),e.b(10,w)),-1,w);
        const int a=e.low(4,w,C).cols(), b=e.low(5,w,C).cols(), k=e.low(6,w,C).cols();
        assert(a==49 && b==98 && k==132-(w==0));
        Mat l=e.gram(L,5,w,6,-w,C);
        Mat g=e.gram(L2,4,w,5,-w,C);
        depth1.check(l,-1,w);
        depth2.check(g,-1,w);
        Mat jmap(2*a,b), amap(2*b,3*a), emap(2*b,k+a);
        Mat cover(e.b(6,w).size(),4*a), stacked(3*b,k+3*a);
        Mat B=e.gram(L2,5,w,4,-w,C).kernel();
        assert(B.cols()==b-a);
        int rows=0;
        for(int h:shift) rows+=e.low(6,-w-h,C).cols();
        Mat quotient(rows,B.cols()+5*b);
        int row=0;
        for(int i=0;i<5;i++) {
            int h=shift[i];
            Form Q=e.f(2,h,41+i*13);
            Mat t=e.gram(Q,6,w,5,-w-h,C);
            Mat l2=e.gram(L2,4,w+h,5,-w-h,C);
            Mat map=e.gram(Q,5,w,6,-w-h,C)*B;
            quotient.put(row,0,map);
            quotient.put(row,B.cols()+i*b,e.gram(L,5,w+h,6,-w-h,C));
            row+=map.rows();
            if(i<4) cover.put(0,i*a,e.act(Q,e.b(4,w-h),e.b(6,w))*e.low(4,w-h,C));
            if(i>=3) continue;
            stacked.put(i*b,0,t);
            stacked.put(i*b,k+i*a,l2);
            if(i==2) continue;
            Form R=e.f(4,h,91+i*17);
            Mat ra=e.gram(R,4,w,5,-w-h,C);
            jmap.put(i*a,0,e.gram(R,5,w,4,-w-h,C));
            amap.put(i*b,0,ra);
            amap.put(i*b,a+i*a,l2);
            emap.put(i*b,0,t);
            emap.put(i*b,k,ra);
        }
        quart.check(jmap,-1,w);
        qmod.check(amap,-1,w);
        mixed.check(emap,-1,w);
        span.check(cover,k,w);
        qker.check(stacked,-1,w);
        dker.check(quotient,-1,w);
    }
    return strong.report()+depth1.report()+depth2.report()+quart.report()
        +qmod.report()+mixed.report()+span.report()+qker.report()+dker.report();
}

int middle() {
    Algebra e(15);
    Form C=e.f(7,0,2);
    Test strong{"strong15"};
    for(int i=0;i<15;++i) strong.check(e.act(C,e.b(4,i),e.b(11,i)),-1,i);
    return strong.report();
}

int large_block() {
    Algebra e(17);
    Form C=e.f(7,0,2),P=e.f(5,0,27),R=e.f(3,0,41);
    Test strong{"strong17"},iso{"iso17"},separate{"separate"};
    map<int,Basis> normal;
    map<int,Mat> radical;
    int kernel_size=0;
    for(int w=-35;w<=35;++w) {
        strong.check(e.act(C,e.b(5,w),e.b(12,w)),-1,w);
        auto& a=e.b(6,w); auto& z=e.b(4,w);
        auto& d=e.b(13,w); auto& t=e.b(11,w);
        Mat test(d.size()+t.size(),a.size()+z.size());
        test.put(0,0,e.act(C,a,d));
        test.put(d.size(),0,e.act(P,a,t));
        test.put(d.size(),a.size(),e.act(C,z,t));
        iso.check(test,-1,w);

        auto& src=normal[w];
        src=e.b(7,w);
        if(!w) { assert(C.at(src.front())!=0); src.erase(src.begin()); }
        auto& y=e.b(3,w); auto& b=e.b(14,w); auto& v=e.b(10,w);
        Mat eq(b.size()+v.size(),src.size()+y.size());
        eq.put(0,0,e.act(C,src,b));
        eq.put(b.size(),0,e.act(R,src,v));
        eq.put(b.size(),src.size(),e.act(C,y,v));
        Mat ker=eq.kernel();
        radical.emplace(w,ker.sub(src.size(),ker.cols()));
        kernel_size+=ker.cols();
    }
    assert(kernel_size==1685);
    cout<<"R kernel "<<kernel_size<<endl;
    map<int,Mat> systems;
    for(int w=-36;w<=36;++w) {
        int width=e.b(3,w).size();
        for(int h=-1;h<=1;++h) if(radical.count(w-h)) width+=radical.at(w-h).cols();
        auto& v=e.b(10,w);
        Mat out(v.size(),width);
        out.put(0,0,e.act(C,e.b(3,w),v));
        int pos=e.b(3,w).size();
        for(int h=-1;h<=1;++h) if(radical.count(w-h)) {
            Mat block=e.act(e.f(3,h,97+23*h),normal.at(w-h),v)*radical.at(w-h);
            out.put(0,pos,block);
            pos+=block.cols();
        }
        assert(pos==width);
        if(w==0 || w==2) systems.emplace(w,out);
        if(w==0) { assert(out.cols()-out.rank()==1); cout<<"defect at zero 1"<<endl; }
        else separate.check(out,-1,w);
    }
    const Mat& zero=systems.at(0);
    const Mat& two=systems.at(2);
    Mat jet(two.rows()+zero.rows(),two.cols()+zero.cols());
    jet.put(0,0,two);
    jet.put(two.rows(),two.cols(),zero);
    int pos=two.cols()+e.b(3,0).size();
    for(int h=-1;h<=1;++h) {
        Mat block=e.act(e.f(3,h+2,197+23*h),normal.at(-h),e.b(10,2))*radical.at(-h);
        jet.put(0,pos,block);
        pos+=block.cols();
    }
    assert(pos==jet.cols());
    Test repair{"repair"};
    repair.check(jet);
    return strong.report()+iso.report()+separate.report()+repair.report();
}

#ifndef SEPTIC_INPUT_ONLY
int main() {
    for(int i=2;i*i<=prime;++i) assert(prime%i!=0);
    flint_set_num_threads(1);
    int a=small();
    int b=middle()+large_block();
    return (a+b==0)?0:1;
}
#endif

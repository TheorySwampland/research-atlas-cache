// Exact thirteen-variable checks for the cubic action on the 23-block.
#define SEPTIC_INPUT_ONLY
#include "septic.cpp"

int main() {
    flint_set_num_threads(1);
    Algebra e(13);
    Form C=e.f(7,0,2), L=e.f(2,0,27), U=e.square(L);
    int h[]={1,-1,-2,7};
    Form r=e.f(3,1,61),s=e.f(3,-1,80),v=e.f(1,0,0),Q=e.f(2,1,37);
    Test sk{"K"},sj{"J"},sa{"A"},third{"iii"},fourth{"iv"},
         fifth{"v"},sixth{"vi"};
    for(int w=0;w<13;++w) {
        int a=49,b=98,k=e.low(6,w,C).cols();
        int rows=0;
        for(int z:h) rows+=e.low(6,-w-z,C).cols();
        Mat m1(4*a,k),m2(4*b,b+4*a),m3(rows,a+4*b);
        int pos=0;
        for(int i=0;i<4;++i) {
            Form f=e.f(3,h[i],61+19*i);
            int z=-w-h[i];
            m1.put(i*a,0,e.gram(f,6,w,4,z,C));
            m2.put(i*b,0,e.gram(f,5,w,5,z,C));
            m2.put(i*b,b+i*a,e.gram(U,4,-z,5,z,C));
            Mat ma=e.gram(f,4,w,6,z,C);
            m3.put(pos,0,ma);
            m3.put(pos,a+i*b,e.gram(L,5,-z,6,z,C));
            pos+=ma.rows();
        }
        sk.check(m1,-1,w);
        sj.check(m2,-1,w);
        sa.check(m3,-1,w);

        third.check(e.gram(s,4,w,6,1-w,C),-1,w);
        Mat rk=e.gram(r,6,w,4,-1-w,C),skm=e.gram(s,6,w,4,1-w,C);
        Mat rj=e.gram(r,5,w,5,-1-w,C),sjm=e.gram(s,5,w,5,1-w,C);
        Mat vk=e.gram(v,6,w,6,-w,C);
        Mat m4(2*a+vk.rows(),k);
        m4.put(0,0,rk); m4.put(a,0,skm); m4.put(2*a,0,vk);
        fourth.check(m4,-1,w);
        Mat vj=e.act(v,e.b(5,w),e.b(6,w))*e.low(5,w,C);
        Mat m5(b+vj.rows(),b);
        m5.put(0,0,e.gram(e.f(3,0,80),5,w,5,-w,C)); m5.put(b,0,vj);
        fifth.check(m5,-1,w);
        Mat m6(2*a+2*b,k+b);
        m6.put(0,0,rk); m6.put(a,0,skm); m6.put(2*a,k,sjm);
        m6.put(2*a+b,0,e.gram(Q,6,w,5,-1-w,C));
        m6.put(2*a+b,k,rj);
        sixth.check(m6,-1,w);
    }
    int d=sk.report()+sj.report()+sa.report()+third.report()+fourth.report()
        +fifth.report()+sixth.report();
    return d==0?0:1;
}

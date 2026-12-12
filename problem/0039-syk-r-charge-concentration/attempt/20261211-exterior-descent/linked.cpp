// Exact supplementary conditions for the four-label summand in dimension 17.
#define ODD_INPUT_ONLY
#include "odd.cpp"

Mat together(initializer_list<const Mat*> args) {
    int rows=(*args.begin())->rows(),width=0;
    for(auto a:args) {assert(a->rows()==rows);width+=a->cols();}
    Mat m(rows,width);
    int pos=0;
    for(auto a:args) {m.put(0,pos,*a);pos+=a->cols();}
    return m;
}
Mat inverse(const Mat& m) {
    assert(m.rows()==m.cols());
    Mat out(m.rows(),m.rows());
    int ok=nmod_mat_inv(out.a,m.a);
    if(!ok) {
        cout<<"singular "<<m.cols()<<" "<<m.rank()<<endl;
        abort();
    }
    return out;
}
Mat rows_of(const Mat& m,int start,int count) {
    Mat out(count,m.cols());
    assert(start+count<=m.rows());
    for(int i=0;i<count;++i) for(int j=0;j<m.cols();++j) out.at(i,j)=m.get(start+i,j);
    return out;
}
Form product_v(const Form& g) {
    Form out;
    int v=1<<8;
    for(auto [u,x]:g) if(!(u&v)) out[u|v]=mod(sign(u,v)*x);
    return out;
}

int main() {
    flint_set_num_threads(1);
    Algebra e(17);
    Form C=e.f(5,0,2),P=e.f(3,0,41),L=e.f(2,0,27),M=e.f(2,0,73);
    Form v={{1<<8,1}},Lv=product_v(L);
    int defect=0;
    Test sat{"L"},pencil{"rho"},mainM{"M"};
    Test jet{"jet"};
    map<int,Mat> images;
    for(int z=0;z<=36;++z) for(int t=0;t<(z?2:1);++t) {
        int r=t?-z:z;
        Layer A(e,C,7,r),J(e,C,8,r),Ad(e,C,7,-r),Jd(e,C,8,-r);
        Mat ell=J.pairing(L,Ad),mt=J.pairing(M,Ad),vec=J.pairing(v,Jd);
        Mat B=ell.kernel(), Bd=Jd.pairing(L,A).kernel();
        sat.check(ell,ell.rows(),r);
        pencil.check(Bd.trans()*vec*B,-1,r);
        Mat image=mt*B;
        int loss=0;
        if(z>=22 && z%2==0) loss=z>=24 && z<=30?2:1;
        mainM.check(image,image.cols()-loss,r);
        images.emplace(r,image);
        if(loss) {
            int delta=r>0?-8:8;
            Layer other(e,C,7,-r-delta);
            Mat d=J.pairing(e.f(2,delta,12),other)*B*image.kernel();
            const Mat& base=images.at(r+delta);
            Mat aug=together({&base,&d});
            jet.check(aug,base.rank()+loss,r);
        }
        if(z!=0) continue;
        int a0=A.dim();
        Mat p=A.pairing(P,Ad),w=p.kernel(),phi=A.pairing(Lv,Ad);
        assert(w.cols()==1);
        int pivot=0;
        while(!w.get(pivot,0)) ++pivot;
        Mat row=w.trans()*phi;
        int column=0;
        while(column<a0 && !row.get(0,column)) ++column;
        assert(column<a0);
        Mat y(a0,1); y.at(column,0)=1;
        Mat tau=phi*y;
        Mat I(p);
        // Extend P on the coordinate complement of w by I w = tau.
        Mat iw(1,1); iw.at(0,0)=w.get(pivot,0);
        int inv=inverse(iw).get(0,0);
        for(int i=0;i<a0;++i)
            I.at(i,pivot)=(I.get(i,pivot)+(long long)inv*tau.get(i,0))%prime;
        Mat II=inverse(I);
        Mat l=ell.trans(),vb=vec*B;
        Mat full=together({&l,&vb}),fi=inverse(full);
        Mat c0=rows_of(fi,0,a0),bmap=rows_of(fi,a0,B.cols());
        Mat m=c0*mt.trans(),R=II*phi,Z=II*mt,s=c0.trans()*I;
        Mat a=R*w,c=m*w,b0=bmap*mt.trans()*w,n=R*c,ZB=Z*B;
        Mat d=ZB*b0,h=Z*s*w;
        assert(b0.rank()==1);
        Mat H=together({&a,&c,&d,&h});
        Mat ac=together({&w,&a,&c,&h,&ZB});
        Mat adh=together({&a,&d,&h}),cdh=together({&c,&d,&h}),cd=together({&c,&d});
        Mat ma=m*H,rb=R*adh,zc=Z*s*cdh,vc=c0*vec*s*cd;
        Mat test=together({&ac,&ma,&rb,&zc,&vc,&n});
        cout<<"zero "<<a0<<" "<<B.cols()<<" "<<ac.cols()<<" "<<ac.rank()
            <<" "<<test.cols()<<" "<<test.rank()<<" "<<test.sub(test.rows(),test.cols()-1).rank()<<endl;
        if(test.rank()!=test.cols()) defect++;
    }
    return (defect+sat.report()+pencil.report()+mainM.report()+jet.report())?1:0;
}

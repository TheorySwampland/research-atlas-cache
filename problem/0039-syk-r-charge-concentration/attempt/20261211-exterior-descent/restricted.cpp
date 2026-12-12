// Exact checks on the two restricted kernels of a cubic on a septic block.
#define SEPTIC_INPUT_ONLY
#include "septic.cpp"
using Layers=map<int,Mat>;
using Bases=map<int,Basis>;

struct Restricted {
    Algebra e{17};
    Form C=e.f(7,0,2),R=e.f(3,0,41);
    Bases rep7,rep8;
    Layers W,H,G;
    void solve(int k, int w, Bases& normal, Layers& space) {
        // Solve Cj=0, Rj+Cy=0 in the weight-w complement of C E^{k-7}.
        auto& src=normal[w];
        src=e.b(k,w);
        const Basis& in=e.b(k-7,w);
        if(!in.empty()) {
            assert(in.size()==1);
            Mat line=e.act(C,in,src);
            int i=0;
            while(i<line.rows() && line.get(i,0)==0) ++i;
            assert(i<line.rows());
            src.erase(src.begin()+i);
        }
        auto& y=e.b(k-4,w);
        auto& b=e.b(k+7,w);
        auto& v=e.b(k+3,w);
        Mat eq(b.size()+v.size(),src.size()+y.size());
        eq.put(0,0,e.act(C,src,b));
        eq.put(b.size(),0,e.act(R,src,v));
        eq.put(b.size(),src.size(),e.act(C,y,v));
        Mat ker=eq.kernel();
        space.emplace(w,ker.sub(src.size(),ker.cols()));
    }

    void prepare() {
        int nw=0, nh=0, ng=0;
        for(int w=-36;w<=36;++w) {
            solve(7,w,rep7,W);
            solve(8,w,rep8,H);
            nw+=W.at(w).cols();
            nh+=H.at(w).cols();
        }
        cout<<"W,H "<<nw<<" "<<nh<<endl;
        assert(nw==1685 && nh==14161);
        // Middle vertex v. On H, the radical of top(v h h') is G.
        const int v=1<<8;
        for(int w=-36;w<=36;++w) {
            auto& src=rep8.at(w);
            auto& dual=rep8.at(-w);
            Mat a(dual.size(),src.size());
            for(int i=0;i<a.rows();++i) for(int j=0;j<a.cols();++j) {
                if((src[j]|dual[i]|v)!=e.full) continue;
                a.at(i,j)=mod(sign(v,src[j])*sign(src[j]|v,dual[i]));
            }
            Mat m=H.at(-w).trans()*a*H.at(w);
            G.emplace(w,H.at(w)*m.kernel());
            ng+=G.at(w).cols();
        }
        cout<<"G "<<ng<<endl;
    }

    int six() {
        Test test{"six"};
        for(int w=-39;w<=39;++w) {
            auto& target=e.b(9,w);
            auto& old=e.b(2,w);
            int width=old.size();
            const int shift[]={-3,-2,-1,1,2,3};
            for(int h:shift) if(W.count(w-h)) width+=W.at(w-h).cols();
            Mat out(target.size(),width);
            out.put(0,0,e.act(C,old,target));
            int pos=old.size();
            for(int h:shift) if(W.count(w-h)) {
                Mat m=e.act(e.f(2,h,101+11*h),rep7.at(w-h),target)*W.at(w-h);
                out.put(0,pos,m);
                pos+=m.cols();
            }
            assert(pos==width);
            test.check(out,-1,w);
        }
        return test.report();
    }

    Mat coupled(int w,int d) {
        // All columns belong to weight w. The derivative has weight shift d.
        const int quad[]={-2,0,2}, cub[]={-3,0,3};
        auto& target=e.b(10,w+d);
        auto& old=e.b(3,w);
        int width=2*old.size();
        for(int h:quad) if(G.count(w-h)) width+=G.at(w-h).cols();
        for(int h:cub) if(W.count(w-h)) width+=2*W.at(w-h).cols();
        Mat out(2*target.size(),width);
        int pos=0;
        for(int i=0;i<2;++i) {
            int row=i*target.size();
            if(d==0) out.put(row,pos,e.act(C,old,target));
            pos+=old.size();
            for(int h:cub) if(W.count(w-h)) {
                Form f=e.f(3,h+d,171+23*h+39*i+31*abs(d));
                Mat m=e.act(f,rep7.at(w-h),target)*W.at(w-h);
                out.put(row,pos,m);
                pos+=m.cols();
            }
        }
        for(int h:quad) if(G.count(w-h)) {
            for(int i=0;i<2;++i) {
                Form f=e.f(2,h+d,67+17*h+47*i+19*abs(d));
                Mat m=e.act(f,rep8.at(w-h),target)*G.at(w-h);
                out.put(i*target.size(),pos,m);
            }
            pos+=G.at(w-h).cols();
        }
        assert(pos==width);
        return out;
    }

    int joint() {
        Test test{"joint"}, jets{"joint-jet"};
        for(int w=-39;w<=39;++w) {
            Mat base=coupled(w,0);
            int loss=(w==0)?2:(abs(w)==32 || abs(w)==36 || abs(w)==37);
            test.check(base,base.cols()-loss,w);
            if(loss) {
                int d=w<=0?8:-8;
                Mat regular=coupled(w+d,0);
                Mat dx=coupled(w,d)*base.kernel();
                Mat jet(regular.rows(),regular.cols()+loss);
                jet.put(0,0,regular);
                jet.put(0,regular.cols(),dx);
                jets.check(jet,-1,w);
            }
        }
        return test.report()+jets.report();
    }
};

int main() {
    flint_set_num_threads(1);
    Restricted block;
    block.prepare();
    int d=block.six();
    int f=block.joint();
    return d+f==0?0:1;
}

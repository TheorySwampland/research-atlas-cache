// Translation-invariant flat magnetic window. Enumerate the complete relative difference set.
#define SHIFTED_ROOT_NO_MAIN
#include "shifted_root_probe.cpp"
#include <stdexcept>

using Mask=vector<int>;
Mask box_count(Mask values,int w,int radius){
    if(2*radius+1>w)throw std::domain_error("box overlaps itself");
    Mask next(values.size());
    for(int stride:{1,w,w*w}){
        for(int start=0;start<w*w*w;++start)if((start/stride)%w==0){
            int sum=0;
            for(int j=-radius;j<=radius;++j)sum+=values[start+((j+w)%w)*stride];
            for(int i=0;i<w;++i){
                next[start+i*stride]=sum;
                sum+=values[start+((i+radius+1)%w)*stride]
                    -values[start+((i-radius+w)%w)*stride];
            }
        }
        values.swap(next);
    }
    return values;
}
Root entire_root(Sample& layer,const vector<Site>& f,std::mt19937_64& rng){
    auto ends=magnetic_pair(layer,f,rng);
    Components graph(layer.size);
    layer.add_current(graph,ends.a,ends.b);
    int tag=graph.root(ends.a);
    Root out{{},ends.mass};
    for(int i=0;i<layer.size;++i)if(graph.root(i)==tag)out.site.push_back(unpack(i,layer.width));
    return out;
}
Mask difference(const Root& a,const Root& b,int w){
    Mask support(w*w*w);
    vector<int> mod(2*w);
    for(int j=0;j<2*w;++j)mod[j]=j%w;
    for(auto x:a.site)for(auto y:b.site){
        int t=(mod[w+x[2]-y[2]]*w+mod[w+x[1]-y[1]])*w+mod[w+x[0]-y[0]];
        support[t]=1;
    }
    return support;
}
std::array<double,6> observe(const Mask& support,int w,int r){
    auto close=box_count(support,w,r);
    auto nearby=box_count(support,w,2*r);
    int n=support.size(), k=(4*r+1)*(4*r+1)*(4*r+1);
    std::array<double,6> out{};
    for(int i=0;i<n;++i){
        double fraction=nearby[i]/double(k);
        out[0]+=support[i];
        out[1]+=close[i]>0;
        if(close[i] && !support[i]){
            out[2]+=fraction;
            out[3]+=fraction>=.25;
            out[4]+=fraction>=.5;
        }
        out[5]+=fraction;
    }
    for(double& x:out)x/=n;
    if(std::abs(out[0]-out[5])>1e-10)std::abort(); // Translation mass transport.
    return out;
}
bool checks(){
    int w=16;
    Mask m(w*w*w);
    for(int x=0;x<w;++x)m[x]=1;
    auto s=observe(m,w,2);
    if(s[0]!=1./(w*w) || s[1]!=25./(w*w))return false;
    m.assign(w*w*w,0);for(int i=0;i<w*w;++i)m[i]=1;
    s=observe(m,w,2);
    if(s[0]!=1./w || s[1]!=5./w)return false;
    std::mt19937_64 rng(22); for(int& a:m)a=(rng()%20)==0;
    auto b=box_count(m,w,3);
    for(int t=0;t<20;++t){
        int i=rng()%m.size();auto v=unpack(i,w);int c=0;
        for(int x=-3;x<=3;++x)for(int y=-3;y<=3;++y)for(int z=-3;z<=3;++z)
            c+=m[(((v[2]+z+w)%w)*w+(v[1]+y+w)%w)*w+(v[0]+x+w)%w];
        if(b[i]!=c)return false;
    }
    return true;
}
int main(int argc,char** argv){
    if(argc==2&&std::string(argv[1])=="check")return checks()?0:1;
    if(argc!=5)return 1;
    int w=std::stoi(argv[1]), id=std::stoi(argv[2]), warm=std::stoi(argv[3]), draws=std::stoi(argv[4]);
    if(w<12||w%4||w>48||id<0||warm<0||draws<1)return 2;
    std::mt19937_64 rng(0x872eca12ULL+Bits(id)*66791+Bits(w)*145207);
    Sample red(w,w-1,1,false,.221654626,rng(),id%2==0), blue(w,w-1,1,false,.221654626,rng(),id%2!=0);
    make_periodic(red);make_periodic(blue);
    vector<Site> f; for(int i=0;i<red.size;++i)f.push_back({i,1./red.size});
    std::array<std::array<double,6>,2> totals{};
    double sum=0;
    for(int j=-warm;j<draws;++j){
        red.sweep();blue.sweep();if(j<0)continue;
        auto a=entire_root(red,f,rng), b=entire_root(blue,f,rng);
        auto support=difference(a,b,w);double weight=a.weight*b.weight;sum+=weight;
        for(int k=0;k<2;++k){
            int r=k?w/8:1;
            auto sample=observe(support,w,r);
            for(int l=0;l<6;++l)totals[k][l]+=weight*sample[l];
        }
    }
    std::cout<<std::setprecision(17)<<w<<' '<<id<<' '<<warm<<' '<<draws<<' '<<sum;
    for(auto block:totals)for(double v:block)std::cout<<' '<<v;
    std::cout<<'\n';
}

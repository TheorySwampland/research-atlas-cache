// Paired measurement of bridge and separator-contact certificates.
#define GATE_CHECK_ONLY
#include "cycle_gate.cpp"

struct SeparatorContacts {
    Components stripped,no_a,no_b,neither;
    vector<unsigned char> mandatory;
    vector<int> contacts;
    explicit SeparatorContacts(int n):stripped(n),no_a(n),no_b(n),neither(n),mandatory(n){}
    // The DFS in meter is on the punctured graph. An avoiding source path is there.
    int additional(BridgeGate& meter,const vector<unsigned char>& target,int x,int y) {
        std::fill(mandatory.begin(),mandatory.end(),0);
        mandatory[x]=mandatory[y]=1;
        for(int u=y;u!=x;u=meter.parent[u]) {
            int v=meter.parent[u];
            if(meter.low[u]>=meter.depth[v])mandatory[v]=1;
        }
        auto is_contact=[&](int e){
            auto [u,v]=meter.edges[e];
            return (mandatory[u]&&target[v])||(mandatory[v]&&target[u]);
        };
        contacts.clear();
        for(const auto& layer:meter.at_scale)for(int e:layer)
            if(is_contact(e))contacts.push_back(e);
        if(contacts.empty())return 0;
        stripped.reset();
        for(const auto& layer:meter.at_scale)for(int e:layer)
            if(!meter.gate[e]&&!is_contact(e)){
                auto [u,v]=meter.edges[e];stripped.join(u,v);
            }
        // Incremental restriction rank after the old bridge coordinates.
        int gain=0;
        for(int e:contacts){
            auto [u,v]=meter.edges[e];gain+=!stripped.join(u,v);
        }
        return gain;
    }
    int mixed_rank(BridgeGate& meter,const vector<unsigned char>& target) {
        no_a.reset();no_b.reset();neither.reset();
        int edges=0, cycles_a=0, cycles_b=0, cycles_common=0;
        for(const auto& layer:meter.at_scale)for(int e:layer){
            ++edges;
            auto [u,v]=meter.edges[e];
            bool use_a=!target[u]&&!target[v];
            bool use_b=!mandatory[u]&&!mandatory[v];
            if(use_a)cycles_a+=!no_a.join(u,v);
            if(use_b)cycles_b+=!no_b.join(u,v);
            if(use_a&&use_b)cycles_common+=!neither.join(u,v);
        }
        int roots=std::count_if(meter.full.parent.begin(),meter.full.parent.end(),[](int v){return v<0;});
        int cycles_full=edges-meter.n+roots;
        return cycles_full-cycles_a-cycles_b+cycles_common;
    }
};
#ifndef CONTACT_GATE_CHECK_ONLY
int main(int argc,char**argv) {
    if(argc==2&&std::string(argv[1])=="--self-check"){
        // The four-cycle through red vertex 2 meets the mandatory x=0 only at
        // distance two. It evades every bridge/contact coordinate and costs one bit.
        vector<Edge> es{{0,4},{0,1},{1,2},{2,3},{3,0}};
        vector<unsigned char> target(5),open(es.size(),1);target[2]=1;
        BridgeGate meter(es,5,5,1);SeparatorContacts contact(5);
        assert(meter.evaluate(open,target,0,4).back()==0);
        assert(contact.additional(meter,target,0,4)==0);
        assert(contact.mixed_rank(meter,target)==1);
        // Move the target next to x. The previously hidden bit is now a coordinate.
        target[2]=0;target[1]=1;
        assert(meter.evaluate(open,target,0,4).back()==0);
        assert(contact.additional(meter,target,0,4)==1);
        assert(contact.mixed_rank(meter,target)==1);
        std::cout<<"rooted four-cycle: projected/mixed ranks 0/1 and 1/1\n";
        return 0;
    }
    if(argc!=6)return 1;
    int w=std::stoi(argv[1]),id=std::stoi(argv[2]),warm=std::stoi(argv[3]);
    int batches=std::stoi(argv[4]),steps=std::stoi(argv[5]);
    if(w<8||w%8||w>96||id<0||warm<0||batches<1||steps<1)return 2;
    int height=2*w,n=height*w*w;
    Bits seed=0x72bce45a71ULL+Bits(w)*234713+Bits(id)*85667;
    std::mt19937_64 generator(seed),choose(generator());
    Sample red(w,height-1,1,false,.221654626,generator(),id%2==0);
    Sample blue(w,height-1,1,false,.221654626,generator(),id%2!=0);
    auto sites=windows(w,height);
    WindowMass r_mass(n),b_mass(n);Components dummy(n),rp(n),bp(n);
    BridgeGate meter(blue.edges,n,w,height);SeparatorContacts contact(n);
    vector<unsigned char> target(n);
    const int bottom=(7*w/8)*w*w,top=(9*w/8)*w*w;
    for(int j=0;j<warm;++j){red.sweep();blue.sweep();}
    for(int batch=0;batch<batches;++batch){
        std::array<double,13>sums{};
        for(int t=0;t<steps;++t) {
            red.sweep();blue.sweep();r_mass.scan(red.fk,sites);b_mass.scan(blue.fk,sites);
            double h=r_mass.cross*b_mass.cross;
            sums[0]+=h;sums[1]+=h*h;
            if(h==0)continue;
            auto [a,b]=r_mass.draw_pair(red.fk,sites,choose);
            auto [x,y]=b_mass.draw_pair(blue.fk,sites,choose);
            dummy.reset();red.add_current(dummy,a,b);rp.reset();
            for(size_t e=0;e<red.edges.size();++e)if(red.odd[e]) {
                auto [u,v]=red.edges[e];rp.join(u,v);
            }
            int ri=rp.root(a);std::fill(target.begin(),target.end(),0);
            for(int v=bottom;v<top;++v)target[v]=rp.root(v)==ri;
            int old=meter.evaluate(blue.open,target,x,y).back();bool cut=old<0;
            int increase=cut?0:contact.additional(meter,target,x,y);
            auto score=[&](int rank){return cut?1.:1.-std::ldexp(1.,-std::min(1000,rank));};
            int mixed=cut?0:contact.mixed_rank(meter,target);
            assert(cut||mixed>=old+increase);
            double before=score(old),after=score(old+increase),complete=score(mixed);
            sums[9]+=h*complete;sums[10]+=h*(complete-before);sums[11]+=h*(complete-after);
            sums[12]+=h*(old==0&&mixed>0);
            sums[2]+=h*before;sums[3]+=h*after;sums[4]+=h*(after-before);
            sums[5]+=h*(old==0&&increase>0);sums[8]+=h*(increase>0);
            dummy.reset();blue.add_current(dummy,x,y);bp.reset();
            bool certificate=cut;
            for(size_t e=0;e<blue.edges.size();++e){
                if(blue.odd[e]){auto [u,v]=blue.edges[e];bp.join(u,v);}
                else if(!cut&&meter.gate[e])certificate=true;
            }
            if(!cut)for(int e:contact.contacts)if(blue.odd[e])certificate=true;
            int bi=bp.root(x);bool hit=false;
            for(int v=bottom;v<top;++v)if(target[v]&&bp.root(v)==bi){hit=true;break;}
            assert(!certificate||hit);
            sums[6]+=h*hit;sums[7]+=h*certificate;
        }
        std::cout<<w<<'\t'<<id<<'\t'<<warm<<'\t'<<batch<<'\t'<<steps<<std::setprecision(15);
        for(double v:sums)std::cout<<'\t'<<v;
        std::cout<<'\n';
    }
}
#endif

// Replay the original leaf reports and select both seam layers by the same width-seven bound.
#define SEAM_PORT_ENDPOINT_LIBRARY
#include "seam-port-endpoint.cpp"

namespace {
Report contact_branch(const Report& report,int edge,bool contract) {
    const auto [i,j,n]=report.graph.edges[edge];
    std::vector<bool> chosen(report.graph.edges.size());
    chosen[edge]=true;
    Set groups(report.graph.m.size());
    if(contract)groups.link(i,j);
    Report branch=report;
    edit_graph(branch,chosen,groups);
    return branch;
}

Lookahead choose_width_contact(const Report& report,double current,int budget,int region,int& evaluations) {
    Lookahead best;
    int rank=0;
    for(int edge:ranked_contacts(report,budget,region)) {
        ++rank;
        const int multiplicity=report.graph.edges[edge].n;
        const double t=std::tanh(beta*multiplicity);
        const double q=t*t;
        const double deleted=terminal(contact_branch(report,edge,false),0.).value;
        const double contracted=terminal(contact_branch(report,edge,true),0.).value;
        evaluations+=2;
        const double gain=(1-q)*(deleted-current)+q*(contracted-current);
        if(gain>best.gain+1e-16)best={gain,deleted,contracted,q,rank,multiplicity,edge};
    }
    return best;
}

void measure_width_policy(Report report,int index,std::mt19937_64& policy,std::ostream& out) {
    const auto fingerprint=forest_moments(report);
    const auto initial_atoms=report.graph.m.size();
    const double initial_width=terminal(report,0.).value;
    double current=initial_width,child_expected_gain=0.;
    int child_trials=0,child_contracts=0,evaluations=1;
    for(int child=0;child<8;++child) {
        const auto best=choose_width_contact(report,current,2,child,evaluations);
        if(best.index<0)continue;
        const bool contract=std::generate_canonical<double,53>(policy)<best.probability;
        report=contact_branch(report,best.index,contract);
        current=contract?best.contracted:best.deleted;
        child_expected_gain+=best.gain;
        ++child_trials;
        child_contracts+=contract;
    }
    if(report.graph.m.size()+child_contracts!=initial_atoms)
        throw std::runtime_error("width policy did not propagate contracted atoms");
    const auto parent=choose_width_contact(report,current,4,-1,evaluations);
    out<<index<<','<<initial_atoms<<','<<initial_width<<','<<child_expected_gain<<','<<current-initial_width
       <<','<<parent.gain<<','<<child_trials<<','<<child_contracts<<','<<(parent.index>=0)<<','<<evaluations;
    for(double pair:fingerprint.pair)out<<','<<pair;
    out<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        verify_terminal();
        if(argc==2 && std::string(argv[1])=="--verify")return 0;
        if(argc!=5)throw std::invalid_argument("seed burn stride output");
        const auto seed=std::stoull(argv[1]);
        const int burn=std::stoi(argv[2]),stride=std::stoi(argv[3]);
        if(burn<0 || stride<1)throw std::invalid_argument("range");
        WindowChain sample(side,seed);
        std::mt19937_64 policy(seed^0xcebc9ba26f63f307ULL);
        std::ofstream out(argv[4]);
        out.exceptions(std::ios::failbit|std::ios::badbit);
        out<<std::setprecision(17)<<"report_index,initial_atoms,initial_width,child_width_expected_gain,"
           <<"child_width_realized_gain,parent_width_gain,child_trials,child_contracts,parent_selected,evaluations";
        for(const auto [i,j]:pairs)out<<",initial_g"<<i<<j;
        out<<'\n';
        for(int i=0;i<burn;++i)sample.sweep();
        for(int rep=0;rep<128;++rep) {
            for(int skip=1;skip<stride;++skip)sample.sweep();
            if(rep%8==3)sample.sweep([&](Report report){measure_width_policy(std::move(report),rep,policy,out);},true);
            else sample.sweep();
        }
    } catch(const std::exception& error){std::cerr<<error.what()<<'\n';return 1;}
}

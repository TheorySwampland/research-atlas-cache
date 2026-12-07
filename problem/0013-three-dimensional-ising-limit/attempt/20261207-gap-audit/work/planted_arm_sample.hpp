// Four independently sampled FK arms with the original central-window importance weight.
#pragma once
#define ROOT_FRAGMENT_NO_MAIN
#include "root_fragment_probe.cpp"
#undef ROOT_FRAGMENT_NO_MAIN

class PlantedArms {
    std::mt19937_64 gen;
    vector<vector<double>> mass;
    vector<Site> window;
    vector<double> weights;
    Components merged;
    const double beta = .221654626;
    double uniform() { return std::generate_canonical<double,53>(gen); }
public:
    vector<Sample> layers;
    vector<int> domain, cap;
    std::array<vector<unsigned char>,4> occupied;
    std::array<int,4> endpoint;
    int x = -1;
    double variance = 0, weight = 0;

    PlantedArms(int w,int id)
        : gen(0xc532ce2ff1ULL+Bits(w)*162531+Bits(id)*143645), merged(2*w*w*w) {
        layers.reserve(4);
        for (int i=0;i<4;++i) layers.emplace_back(w,2*w-1,1,false,beta,gen(),(i+id)%2==0);
        for (const auto& block : windows(w,2*w))
            for (auto v : block) window.push_back({v.v,.5*v.weight});
        for (int z=w-w/8;z<w+w/8;++z)
            for (int y=w/2-w/8;y<w/2+w/8;++y)
                for (int x0=w/2-w/8;x0<w/2+w/8;++x0) domain.push_back((z*w+y)*w+x0);
        mass.assign(4,vector<double>(layers[0].size));
        weights.resize(domain.size());
        cap.resize(layers[0].edges.size());
    }
    void sweep() { for (auto& layer : layers) layer.sweep(); }

    bool draw() {
        variance=0;
        for (int i=0;i<4;++i) {
            std::fill(mass[i].begin(),mass[i].end(),0.);
            for (auto a : window) {
                int r=layers[i].fk.root(a.v);
                variance+=a.weight*(2*mass[i][r]+a.weight)/4;
                mass[i][r]+=a.weight;
            }
        }
        weight=0;
        for (size_t j=0;j<domain.size();++j) {
            double h=1;
            for (int i=0;i<4;++i) h*=mass[i][layers[i].fk.root(domain[j])];
            weights[j]=h;weight+=h;
        }
        if (weight==0) return false;
        double draw=weight*uniform();
        for (size_t j=0;j<domain.size();++j) if (weights[j]>0) {
            x=domain[j];draw-=weights[j];if (draw<=0) break;
        }
        const double odd_one=beta/std::sinh(beta), odd_three=beta*beta*beta/(6*std::sinh(beta));
        const double even_two=beta*beta/(2*(std::cosh(beta)-1));
        std::fill(cap.begin(),cap.end(),0);
        merged.reset();
        for (int i=0;i<4;++i) {
            int r=layers[i].fk.root(x);
            draw=mass[i][r]*uniform();
            for (auto a : window) if (layers[i].fk.root(a.v)==r) {
                endpoint[i]=a.v;draw-=a.weight;if (draw<=0) break;
            }
            layers[i].add_current(merged,x,endpoint[i],&occupied[i]);
            for (size_t e=0;e<occupied[i].size();++e) if (occupied[i][e]) {
                double u=uniform();
                int units=layers[i].odd[e]?(u<odd_one?1:(u<odd_one+odd_three?3:4)):(u<even_two?2:4);
                cap[e]=std::min(4,cap[e]+units);
            }
        }
        return true;
    }
};

// One original planted prefix, its own unused vacuum, and two independent full vacua.
#include "planted_arm_sample.hpp"
#include <iomanip>

struct OrderedBubble {
    const vector<Edge>& edges;
    vector<vector<int>> incident;
    vector<unsigned char> retired, visited, seen, in_domain;
    vector<int> queue;

    explicit OrderedBubble(const PlantedArms& a) : edges(a.layers[0].edges),
        incident(a.layers[0].size), retired(edges.size()), visited(incident.size()),
        seen(incident.size()), in_domain(incident.size()) {
        for (int v : a.domain) in_domain[v] = 1;
        for (size_t i = 0; i < edges.size(); ++i) {
            auto [v,w] = edges[i];
            incident[v].push_back(i);
            incident[w].push_back(i);
        }
    }

    void prefix(const PlantedArms& a) {
        std::fill(visited.begin(), visited.end(), 0);
        std::fill(retired.begin(), retired.end(), 0);
        int pos = a.endpoint[0];
        while (pos != a.x) {
            visited[pos] = 1;
            bool step = false;
            for (int e : incident[pos]) {
                if (retired[e]) continue;
                retired[e] = 1;
                if (!a.layers[0].odd[e]) continue;
                auto [u,v] = edges[e];
                pos = u + v - pos;
                step = true;
                break;
            }
            if (!step) std::abort();
        }
    }

    void flood(int x, const vector<unsigned char>& first,
               const vector<unsigned char>& second, bool cut) {
        std::fill(seen.begin(), seen.end(), 0);
        queue.clear();
        queue.push_back(x);
        seen[x] = 1;
        for (size_t i = 0; i < queue.size(); ++i) {
            int pos = queue[i];
            for (int e : incident[pos]) {
                if ((cut && retired[e]) || !(first[e] || second[e])) continue;
                auto [u,v] = edges[e];
                int next = u + v - pos;
                if (!seen[next]) { seen[next] = 1; queue.push_back(next); }
            }
        }
    }

    std::array<double,7> measure(const PlantedArms& a, const vector<unsigned char>& v1,
                                const vector<unsigned char>& v2) {
        prefix(a);
        double transfer = 0, magnetic_cost = 0, first = 0, joint_cost = 0;
        vector<unsigned char> red_component(incident.size());
        for (int i = 1; i < 4; ++i) {
            flood(a.x, a.occupied[0], a.occupied[i], true);
            bool viable = !visited[a.endpoint[i]] && seen[a.endpoint[i]];
            transfer += double(viable) / 3;
            red_component = seen;
            int blue[2], index = 0;
            for (int j=1; j<4; ++j) if (j!=i) blue[index++] = j;
            for (int j : blue) {
                flood(a.x, a.occupied[j], v1, false);
                for (int v : queue) {
                    if (v!=a.x && in_domain[v] && !visited[v] && red_component[v])
                        magnetic_cost += 1./6;
                }
            }
            if (!visited[a.endpoint[i]]) {
                flood(a.x, a.occupied[blue[0]], a.occupied[blue[1]], false);
                bool earliest = true;
                for (int v : queue) if (in_domain[v]) {
                    if (visited[v]) earliest = false;
                    else if (v != a.x && red_component[v]) joint_cost += 1./3;
                }
                first += double(viable && earliest) / 3;
            }
        }
        flood(a.x, a.occupied[0], v1, true);
        int cut = 0, cut_before_filter = 0;
        for (int v : queue) if (v != a.x && in_domain[v]) {
            ++cut_before_filter;
            if (!visited[v]) ++cut;
        }
        flood(a.x, v1, v2, false);
        int full = 0;
        for (int v : queue) if (v != a.x && in_domain[v]) ++full;
        return {transfer, double(cut), double(cut_before_filter), double(full), magnetic_cost, first, joint_cost};
    }
};

int main(int argc, char** argv) {
    if (argc != 5 && !(argc == 6 && std::string(argv[5]) == "--joint")) return 1;
    int w = std::stoi(argv[1]), id = std::stoi(argv[2]);
    int burn = std::stoi(argv[3]), steps = std::stoi(argv[4]);
    if (w<8 || w%8 || w>64 || id<0 || burn<0 || steps<1) return 2;
    PlantedArms arms(w,id);
    OrderedBubble probe(arms);
    Bits seed = 0x71f0bc31378ULL + Bits(w)*17999 + Bits(id)*28183;
    std::mt19937_64 setup(seed);
    Sample v1(w,2*w-1,1,false,.221654626,setup(),id%2==0);
    Sample v2(w,2*w-1,1,false,.221654626,setup(),id%2!=0);
    Components combined(arms.layers[0].size);
    vector<unsigned char> support1,support2;
    std::array<double,10> sums{};
    int nonzero = 0;
    for (int t=-burn; t<steps; ++t) {
        arms.sweep(); v1.sweep(); v2.sweep();
        if (t<0) continue;
        bool present = arms.draw();
        sums[0] += arms.variance; sums[1] += arms.weight;
        sums[2] += arms.weight * arms.weight;
        if (!present) continue;
        ++nonzero;
        combined.reset();
        v1.add_current(combined,-1,-1,&support1);
        v2.add_current(combined,-1,-1,&support2);
        auto result = probe.measure(arms,support1,support2);
        for (size_t j=0; j<result.size(); ++j) sums[3+j] += arms.weight*result[j];
    }
    std::cout << std::setprecision(16) << w << ' ' << id << ' ' << burn << ' ' << steps << ' ' << nonzero;
    for (size_t j=0; j<sums.size()-(argc==5); ++j) std::cout << ' ' << sums[j];
    std::cout << '\n';
}

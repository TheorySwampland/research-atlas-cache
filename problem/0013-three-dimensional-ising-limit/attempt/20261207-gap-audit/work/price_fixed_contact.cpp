// Exact source-parity success event for the price R_K of a fixed marked current root.
// Arguments: root_table row(1-based) left_wall last_z chain warmup batches sweeps.
#define CONTACT_CURRENT_NO_MAIN
#include "contact_current_probe.cpp"
#include <sstream>
#include <string>

int main(int argc, char** argv) {
    if (argc != 9) return 1;
    std::ifstream input(argv[1]);
    int row = std::atoi(argv[2]), p = std::atoi(argv[3]), last = std::atoi(argv[4]);
    int chain = std::atoi(argv[5]), warm = std::atoi(argv[6]), batches = std::atoi(argv[7]);
    int steps = std::atoi(argv[8]);
    std::string line;
    if (!input || row < 1 || p < 0 || last < 1 || last > 512 || chain < 0 ||
        warm < 0 || batches < 1 || steps < 1) return 1;
    for (int i = 0; i <= row; ++i) if (!std::getline(input, line)) return 1;
    std::istringstream data(line);
    int w, k, wing, root_chain, root_warm, batch, step, draw, candidates, draws, x, y;
    Bits old_seed;
    std::string vertices;
    if (!(data >> w >> k >> wing >> root_chain >> old_seed >> root_warm >> batch >>
          step >> draw >> candidates >> draws >> x >> y >> vertices)) return 1;
    if (wing != 0 || w < 2 || w > 64 || k < 4 || p+k > last) return 1;
    constexpr double beta = .221654626;
    Bits seed = 0xa71d58d173ULL + Bits(w)*65017 + Bits(k)*43017 + Bits(row)*65239
              + Bits(p)*48817 + Bits(last)*29947 + Bits(chain)*7919;
    std::mt19937_64 setup(seed);
    Sample red(w, last, 1, false, beta, setup(), chain%2 == 0);
    Sample blue(w, last, 1, false, beta, setup(), chain%2 == 0);
    int n = red.volume;
    if (red.layers != last+1) std::abort();
    int area = w*w;
    vector<unsigned char> erase(n), is_cap(n), odd(n), component_parity(n), occupied;
    std::istringstream list(vertices);
    while (std::getline(list, line, ',')) {
        int site = std::stoi(line);
        if (site < 0 || site >= area*(k-1)) return 1;
        erase[(p+1)*area+site] = 1;
    }
    for (int i = 0; i < area; ++i) is_cap[p*area+i] = is_cap[(p+k)*area+i] = 1;
    const vector<Edge> physical = red.edges;

    // The parity constraint is imposed modulo B, so all B sites are identified
    // for red sampling only. Parallel edges and self-loops are kept individually.
    // Odd physical degrees on B then recover the actual (random) source set A.
    for (auto& edge : red.edges) {
        if (is_cap[edge.first]) edge.first = p*area;
        if (is_cap[edge.second]) edge.second = p*area;
    }
    blue.edges.clear();
    for (auto [i, j] : physical)
        if (!erase[i] && !erase[j]) blue.edges.emplace_back(i, j);
    Components combined(n), dummy(n);
    for (int i = 0; i < warm; ++i) { red.sweep(); blue.sweep(); }
    for (int b = 0; b < batches; ++b) {
        int successes = 0;
        for (int j = 0; j < steps; ++j) {
            red.sweep();
            blue.sweep();
            dummy.reset();
            combined.reset();
            red.add_current(dummy, -1, -1, &occupied);
            blue.add_current(combined);
            std::fill(odd.begin(), odd.end(), 0);
            for (size_t e = 0; e < physical.size(); ++e) {
                auto [u,v] = physical[e];
                if (occupied[e] && !erase[u] && !erase[v]) combined.join(u,v);
                if (red.odd[e]) {
                    odd[u] ^= 1;
                    odd[v] ^= 1;
                }
            }
            std::fill(component_parity.begin(), component_parity.end(), 0);
            for (int i = 0; i < n; ++i) {
                if (!odd[i]) continue;
                if (!is_cap[i]) std::abort();
                component_parity[combined.root(i)] ^= 1;
            }
            successes += std::none_of(component_parity.begin(), component_parity.end(),
                                      [](unsigned char b) { return b != 0; });
        }
        std::cout << row << '\t' << w << '\t' << k << '\t' << p << '\t' << last << '\t'
                  << chain << '\t' << seed << '\t' << warm << '\t' << b << '\t' << steps
                  << '\t' << successes << '\n';
    }
}

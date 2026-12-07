// Physical union of a double-block quotient sourceless current and a free current.
// Args: W chain burn_in batches sweeps [extra]. W=2 uses a 2x2x3 box with both end faces.
// extra=1 records the exterior odd-edge stage; extra=2 also tests one available edge.
#define CONTACT_CURRENT_NO_MAIN
#include "contact_current_probe.cpp"

bool balanced(Components& components, const vector<int>& sources,
              vector<unsigned char>& parity) {
    for (int v : sources) parity[components.root(v)] ^= 1;
    bool success = true;
    for (int v : sources) {
        int h = components.root(v);
        if (parity[h]) success = false;
        parity[h] = 0;
    }
    return success;
}

int main(int argc, char** argv) {
    if (argc != 6 && argc != 7) return 1;
    int extra = argc == 7 ? std::atoi(argv[6]) : 0;
    if (extra < 0 || extra > 2) return 1;
    bool measure_loops = extra >= 1;
    bool measure_contacts = extra == 2;
    int w = std::atoi(argv[1]), chain = std::atoi(argv[2]), warm = std::atoi(argv[3]);
    int batches = std::atoi(argv[4]), steps = std::atoi(argv[5]);
    if ((w != 2 && (w < 8 || w%8 || w > 64)) || chain < 0 || warm < 0 ||
        batches < 1 || steps < 1) return 1;

    int levels = w == 2 ? 3 : 2*w;
    constexpr double beta = .221654626;
    Bits seed = 0xab56e841119ULL + Bits(w)*770723 + Bits(chain)*51827;
    std::mt19937_64 setup(seed);
    Sample red(w, levels-1, 1, false, beta, setup(), chain%2 == 0);
    Sample blue(w, levels-1, 1, false, beta, setup(), chain%2 == 0);
    const vector<Edge> physical = red.edges;
    int n = red.volume;
    vector<int> block(n), support, rep(3, -1);
    for (int u = 0; u < n; ++u) {
        int x = u%w, y = u/w%w, z = u/(w*w);
        if (w == 2) {
            block[u] = z == 0 ? 1 : z == 2 ? 2 : 0;
        } else if (3*w/8 <= x && x < 5*w/8 && 3*w/8 <= y && y < 5*w/8) {
            if (5*w/8 <= z && z < 7*w/8) block[u] = 1;
            if (9*w/8 <= z && z < 11*w/8) block[u] = 2;
        }
        if (block[u]) {
            if (rep[block[u]] < 0) rep[block[u]] = u;
            support.push_back(u);
        }
    }
    for (auto& e : red.edges) {
        if (block[e.first]) e.first = rep[block[e.first]];
        if (block[e.second]) e.second = rep[block[e.second]];
    }
    vector<int> internal;
    for (size_t e = 0; e < physical.size(); ++e) {
        auto [u,v] = physical[e];
        if (block[u] && block[u] == block[v]) internal.push_back(e);
    }
    Components combined(n), dummy(n);
    vector<unsigned char> occupied, odd(n), touches(n), parity_a(n), parity_b(n);
    vector<int> touched, boundary_sources;
    vector<unsigned char> blue_occupied, boundary_odd(n), stage_parity(n);
    for (int j = 0; j < warm; ++j) { red.sweep(); blue.sweep(); }

    for (int batch = 0; batch < batches; ++batch) {
        int fk = 0, cross1 = 0, cross2 = 0, odd2 = 0, odd4 = 0;
        long long pairs = 0;
        int exterior_successes = 0, interior_successes = 0, odd_edge_successes = 0, direct_contacts = 0;
        for (int j = 0; j < steps; ++j) {
            red.sweep();
            blue.sweep();
            fk += red.fk.root(rep[1]) == red.fk.root(rep[2]);
            dummy.reset();
            combined.reset();
            red.add_current(dummy, -1, -1, &occupied);
            blue.add_current(combined, -1, -1, &blue_occupied);
            dummy.reset();
            std::fill(boundary_odd.begin(), boundary_odd.end(), 0);
            std::fill(odd.begin(), odd.end(), 0);
            for (size_t e = 0; e < physical.size(); ++e) {
                auto [u,v] = physical[e];
                if (occupied[e]) {
                    combined.join(u,v);
                    if (!block[u] || block[u] != block[v]) dummy.join(u,v);
                }
                if (red.odd[e] && block[u] != block[v]) {
                    if (block[u] == 2) boundary_odd[u] ^= 1;
                    if (block[v] == 2) boundary_odd[v] ^= 1;
                }
                if (red.odd[e]) { odd[u] ^= 1; odd[v] ^= 1; }
            }
            boundary_sources.clear();
            for (int v : support)
                if (boundary_odd[v]) boundary_sources.push_back(v);
            bool exterior = balanced(dummy, boundary_sources, stage_parity);
            for (int e : internal)
                if (occupied[e] || blue_occupied[e])
                    dummy.join(physical[e].first, physical[e].second);
            bool interior = balanced(dummy, boundary_sources, stage_parity);
            exterior_successes += exterior;
            interior_successes += interior;
            bool with_odd = interior;
            if (measure_loops) {
                for (size_t e = 0; e < physical.size(); ++e)
                    if (blue.odd[e]) dummy.join(physical[e].first, physical[e].second);
                with_odd = balanced(dummy, boundary_sources, stage_parity);
                odd_edge_successes += with_odd;
                if (measure_contacts && !with_odd) {
                    for (int v : boundary_sources) stage_parity[dummy.root(v)] ^= 1;
                    int count = 0, left = -1, right = -1;
                    for (int v : boundary_sources) {
                        int h = dummy.root(v);
                        if (stage_parity[h]) {
                            left = right;
                            right = h;
                            ++count;
                        }
                        stage_parity[h] = 0;
                    }
                    if (count == 2) {
                        for (auto [u,v] : physical) {
                            if (block[u] && block[u] == block[v]) continue;
                            int i = dummy.root(u);
                            if (i != left && i != right) continue;
                            int j = dummy.root(v);
                            if ((i == left && j == right) || (i == right && j == left)) {
                                ++direct_contacts;
                                break;
                            }
                        }
                    }
                }
            }
            touched.clear();
            for (int u : support) {
                int h = combined.root(u);
                if (!touches[h]) touched.push_back(h);
                touches[h] |= block[u];
                if (block[u] == 1) parity_a[h] ^= odd[u];
                else parity_b[h] ^= odd[u];
            }
            int crossed = 0, odd_crossed = 0;
            for (int h : touched) {
                crossed += touches[h] == 3;
                if (parity_a[h] != parity_b[h] || (parity_b[h] && touches[h] != 3))
                    std::abort();
                odd_crossed += parity_b[h];
                touches[h] = parity_a[h] = parity_b[h] = 0;
            }
            if (odd_crossed%2 || (exterior && !interior) || (interior && !with_odd) || (with_odd && odd_crossed))
                std::abort();
            cross1 += crossed >= 1;
            cross2 += crossed >= 2;
            odd2 += odd_crossed >= 2;
            odd4 += odd_crossed >= 4;
            pairs += odd_crossed*(odd_crossed-1)/2;
        }
        std::cout << w << '\t' << chain << '\t' << seed << '\t' << warm << '\t' << batch
                  << '\t' << steps << '\t' << fk << '\t' << cross1 << '\t' << cross2
                  << '\t' << odd2 << '\t' << odd4 << '\t' << pairs << '\t' << exterior_successes
                  << '\t' << interior_successes;
        if (measure_loops) std::cout << '\t' << odd_edge_successes;
        if (measure_contacts) std::cout << '\t' << direct_contacts;
        std::cout << '\n';
    }
}

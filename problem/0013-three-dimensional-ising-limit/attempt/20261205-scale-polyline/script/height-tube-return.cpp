// Decode axial current parity and test transverse-to-axial return on native replays.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main current_geometry_original_cli
#include "height-tube-return-replay.inc"
#undef main
#pragma GCC diagnostic pop
#include <bit>

namespace tube_return {

constexpr double beta = 0.221654626;
constexpr int initial_fields = 7;
enum TerminalField { pair_score = 12, neutral_score, max_score, direct_edges, neutral_components, arm_fields };
using Word = std::uint64_t;
using Result = std::array<double,initial_fields+2*arm_fields>;
enum Width16Field { available_edges, selected_edges, shared_selected_edges, guided_open, control_open, shared_open,
                    guided_merges, control_merges, guided_joined, control_joined, guided_pi, control_pi,
                    guided_neutral, control_neutral, guided_max, control_max, parent_quota };
constexpr int parents16 = 8;
enum Width16Opportunity { proposed_direct_edges = parent_quota+parents16, proposed_neutral_components,
                          guided_exact_probability, width16_fields };
using Width16Result = std::array<double,2*width16_fields>;

struct Decode {
    std::vector<int> edges;
    double log_correct = 0;
    int changed_columns = 0;
};

class Decoder {
public:
    Decoder(const Graph& g, int side)
        : g(g), side(side), area(side*side), ring((Word{1}<<side)-1),
          parity(g.n), observed(area), log_prob(side/2+1) {
        const double log_theta = std::log(std::tanh(beta));
        for (int k = 0; k <= side/2; ++k)
            log_prob[k] = -std::log1p(std::exp((side-2*k)*log_theta));
    }

    Decode reconstruct(const Sources& pair, const std::vector<int>& original) {
        std::fill(parity.begin(),parity.end(),0);
        std::fill(observed.begin(),observed.end(),0);
        parity[pair.first] ^= 1;
        parity[pair.second] ^= 1;
        Decode result;
        result.edges.reserve(original.size());
        for (int e : original) {
            const auto [a,b] = g.edges[e];
            if (e%3 == 0) {
                observed[a%area] |= Word{1}<<(a/area);
            } else {
                parity[a] ^= 1;
                parity[b] ^= 1;
                result.edges.push_back(e);
            }
        }
        for (int col = 0; col < area; ++col) {
            Word chosen = 0;
            int previous = 0;
            for (int x = 0; x < side; ++x) {
                previous ^= parity[x*area+col];
                if (previous) chosen |= Word{1}<<x;
            }
            if (previous) throw std::logic_error("transverse syndrome had no periodic axial completion");
            int k = std::popcount(chosen);
            if (k > side/2) {
                chosen ^= ring;
                k = side-k;
            }
            result.log_correct += log_prob[k];
            result.changed_columns += chosen != observed[col];
            while (chosen) {
                const int x = std::countr_zero(chosen);
                result.edges.push_back(3*(x*area+col));
                chosen &= chosen-1;
            }
        }
        return result;
    }

private:
    const Graph& g;
    int side, area;
    Word ring;
    std::vector<std::uint8_t> parity;
    std::vector<Word> observed;
    std::vector<double> log_prob;
};

class GeometryProbe {
public:
    GeometryProbe(const Graph& g, int side, Word seed)
        : g(g), side(side), area(side*side), rng(seed), decode(g,side),
          first(g.n), second(g.n), united(g.n), projection(area), axial_odd(area), arrived(g.n),
          left_links(g.n), right_links(g.n) {
        for (int e = 0; e < int(g.edges.size()); ++e) {
            if (e%3 == 0) continue;
            const auto [a,b] = g.edges[e];
            const int axis_stride = e%3 == 1 ? side : 1;
            const int along_a = (a/axis_stride)%side, along_b = (b/axis_stride)%side;
            if (along_a/4 == along_b/4) eligible[0].push_back(e);
            else if (along_a/8 == along_b/8) eligible[1].push_back(e);
            else if (side == 32 && along_a/16 == along_b/16) {
                const int parent = 4*(a/area/16)+2*((a/side)%side/16)+(a%side/16);
                coarse_edges.push_back({e,parent});
            }
        }
        paths[0] = 1;
        for (int k = 1; k <= side; ++k) paths[k] = paths[k-1]*p;
    }

    void enable_width16(Word coin_seed, Word budget_seed) {
        width16_active = true;
        coarse_coin_rng.seed(coin_seed);
        budget_rng.seed(budget_seed);
        coarse_coins.resize(coarse_edges.size());
    }

    void reset() {
        row = {};
        widths16 = {};
        for (auto& arms : opened16)
            for (auto& edges : arms) edges.clear();
    }

    void write_width16_edges(std::ostream& out, int draw) const {
        for (int arm = 0; arm < 2; ++arm) {
            out << draw << ' ' << arm;
            for (const auto& edges : opened16[arm]) {
                out << ' ' << edges.size();
                for (int edge : edges) out << ' ' << edge;
            }
            out << '\n';
        }
    }

    void measure(const Sources& one, const Sources& two, const std::vector<int>& odd1, const std::vector<int>& odd2,
                 bool use_sprinkling = true) {
        row[0] = one.mass*two.mass;
        const auto first_decoded = decode.reconstruct(one,odd1);
        const auto second_decoded = decode.reconstruct(two,odd2);
        row[1] = std::exp(first_decoded.log_correct+second_decoded.log_correct);
        row[3] = first_decoded.changed_columns;
        row[4] = second_decoded.changed_columns;
        row[2] = row[3]+row[4] == 0;
        for (int stage = 0; stage < 2; ++stage) {
            opened[stage].clear();
            if (!use_sprinkling) continue;
            const auto& available = eligible[stage];
            const auto gap = [&]() {
                const double skip = std::log1p(-uniform(rng))/log_closed;
                return static_cast<std::size_t>(std::min(skip,static_cast<double>(available.size())));
            };
            for (std::size_t i = gap(); i < available.size(); i += 1+gap()) opened[stage].push_back(available[i]);
            row[5+stage] = opened[stage].size();
        }
        if (width16_active) {
            for (auto& open : coarse_coins) open = uniform(coarse_coin_rng) < p;
            local_budget_seed = budget_rng();
        }
        run_geometry(one,two,odd1,odd2,0);
        run_geometry(one,two,first_decoded.edges,second_decoded.edges,1);
        if (row[2]) {
            for (int j = 0; j < arm_fields; ++j) {
                const double a = row[initial_fields+j], b = row[initial_fields+arm_fields+j];
                const double tolerance = j < pair_score ? 0 : 1e-14;
                if (std::abs(a-b) > tolerance)
                    throw std::logic_error("matching decoded parity on the same coins changed the geometry");
            }
            if (width16_active) {
                for (int j = 0; j < width16_fields; ++j)
                    if (std::abs(widths16[j]-widths16[width16_fields+j]) > 1e-13)
                        throw std::logic_error("matching decoded parity changed the width-16 experiment");
                if (opened16[0] != opened16[1])
                    throw std::logic_error("matching decoded parity changed the width-16 physical edges");
            }
        }
    }

    static void read(void* context, const Sources& one, const Sources& two,
                     const std::vector<int>& odd1, const std::vector<int>& odd2) {
        static_cast<GeometryProbe*>(context)->measure(one,two,odd1,odd2);
    }

    Result row{};
    Width16Result widths16{};

private:
    const Graph& g;
    int side, area;
    Rng rng;
    Decoder decode;
    Components first, second, united;
    std::vector<std::uint8_t> projection;
    std::vector<Word> axial_odd;
    std::vector<int> arrived, left_links, right_links;
    std::array<std::vector<int>,2> eligible,opened;
    std::vector<std::pair<int,int>> coarse_edges;
    std::vector<std::uint8_t> coarse_coins;
    std::array<std::array<std::vector<int>,2>,2> opened16;
    Rng coarse_coin_rng, budget_rng;
    Word local_budget_seed = 0;
    bool width16_active = false;
    std::array<double,33> paths{};
    const double p = std::pow(std::tanh(beta),2), log_closed = std::log1p(-p);

    void install(const std::vector<int>& occupied, Components& one) {
        for (int e : occupied) {
            const auto [a,b] = g.edges[e];
            one.join(a,b);
            united.join(a,b);
            if (e%3 == 0) axial_odd[a%area] |= Word{1}<<(a/area);
        }
    }

    void count_source_incidence(int a, int b, int U, int V, int& direct) {
        if (a != U && a != V) std::swap(a,b);
        if (a == U) {
            if (b == V) ++direct;
            else ++left_links[b];
        } else if (a == V) {
            if (b == U) ++direct;
            else ++right_links[b];
        }
    }

    struct BundleScores { double pair, success; int neutral; };

    BundleScores bundle_scores(int direct) const {
        const auto opening = [&](int n) { return -std::expm1(n*log_closed); };
        double log_fail = direct*log_closed;
        int neutral = 0;
        for (int c = 0; c < g.n; ++c) {
            if (!left_links[c] || !right_links[c]) continue;
            // Every indexed term uses a different pair of physical bundles.
            log_fail += std::log1p(-opening(left_links[c])*opening(right_links[c]));
            ++neutral;
        }
        return {opening(direct),-std::expm1(log_fail),neutral};
    }

    void measure_component_bundles(int U, int V, double* result) {
        std::fill(left_links.begin(),left_links.end(),0);
        std::fill(right_links.begin(),right_links.end(),0);
        int direct = 0;
        // Contraction has already consumed all odd bonds. The only possible
        // new edges here are the as-yet unexposed even bonds parallel to x.
        for (int v = 0; v < g.n; ++v) {
            int a = arrived[v], b = arrived[g.edges[3*v].second];
            if (a != b) count_source_incidence(a,b,U,V,direct);
        }
        const auto bundle = bundle_scores(direct);
        result[pair_score] = bundle.pair;
        result[neutral_score] = bundle.success;
        result[max_score] = std::max(result[neutral_score],result[5]);
        result[direct_edges] = direct;
        result[neutral_components] = bundle.neutral;
        if (result[pair_score] > result[neutral_score]+1e-15 || result[max_score] > 1)
            throw std::logic_error("nested axial bundle probabilities failed");
    }

    void run_geometry(const Sources& one, const Sources& two, const std::vector<int>& odd1,
                      const std::vector<int>& odd2, int arm) {
        double* result = row.data()+initial_fields+arm*arm_fields;
        first.reset();
        second.reset();
        united.reset();
        std::fill(axial_odd.begin(),axial_odd.end(),0);
        install(odd1,first);
        install(odd2,second);
        const int a = one.first, b = two.first;
        const int root_one = first.root(a), root_two = second.root(b);
        if (root_one != first.root(one.second) || root_two != second.root(two.second))
            throw std::logic_error("a native or decoded odd source pair lost its connection");
        std::fill(projection.begin(),projection.end(),0);
        bool projected = false;
        for (int v = 0; v < g.n; ++v) {
            auto& mark = projection[v%area];
            mark |= int(first.root(v) == root_one)+2*int(second.root(v) == root_two);
            if (mark == 3) {
                projected = true;
                break;
            }
        }
        result[0] = projected;
        result[1] = united.root(a) == united.root(b);
        for (int stage = 0; stage < 2; ++stage) {
            for (int e : opened[stage]) united.join(g.edges[e].first,g.edges[e].second);
            result[2+stage] = united.root(a) == united.root(b);
        }
        terminal(united,a,b,result);
        if (width16_active) width16(united,a,b,result,arm);
    }

    void terminal(Components& graph, int a, int b, double* result) {
        const int U = graph.root(a), V = graph.root(b);
        result[3] = U == V;
        if (result[3]) {
            result[5] = result[6] = result[pair_score] = result[neutral_score] = result[max_score] = 1;
            return;
        }
        for (int v = 0; v < g.n; ++v) arrived[v] = graph.root(v);
        int intervals = 0, common = 0, minimum = side+1, minimal = 0, one_missing = 0;
        double log_fail = 0;
        for (int col = 0; col < area; ++col) {
            int begin = -1, end = -1, start_label = 0, end_label = 0, changes = 0;
            const auto gap = [&](int from, int to) {
                int missing = 0;
                for (int x = from; x != to; x = (x+1)%side)
                    missing += !(axial_odd[col] & (Word{1}<<x));
                if (!missing) throw std::logic_error("different source roots had an occupied axial interval");
                if (missing < minimum) {
                    minimum = missing;
                    minimal = 0;
                }
                minimal += missing == minimum;
                one_missing += missing == 1;
                log_fail += std::log1p(-paths[missing]);
                ++changes;
            };
            for (int x = 0; x < side; ++x) {
                const int root = arrived[x*area+col];
                const int label = root == U ? 1 : root == V ? 2 : 0;
                if (!label) continue;
                if (begin < 0) {
                    begin = x;
                    start_label = label;
                } else if (label != end_label) {
                    gap(end,x);
                }
                end = x;
                end_label = label;
            }
            if (start_label != end_label) gap(end,begin);
            if (changes%2) throw std::logic_error("cyclic intervals did not partition changes of label");
            common += changes != 0;
            intervals += changes;
        }
        if (result[0] && !intervals)
            throw std::logic_error("live pre-fine contact vanished from disjoint growing components");
        result[4] = common > 0;
        result[5] = -std::expm1(log_fail);
        result[6] = intervals ? paths[minimum] : 0;
        result[7] = intervals;
        result[8] = common;
        result[9] = intervals ? minimum : 0;
        result[10] = minimal;
        result[11] = one_missing;
        if (result[5] < result[6]-1e-15 || result[5] > 1)
            throw std::logic_error("probability of all intervals failed to dominate the best interval");
        measure_component_bundles(U,V,result);
    }

    void width16(Components& reached, int a, int b, const double* before, int arm) {
        auto* result = widths16.data()+arm*width16_fields;
        result[guided_joined] = result[control_joined] = before[3];
        result[guided_pi] = result[control_pi] = before[5];
        result[guided_neutral] = result[control_neutral] = before[neutral_score];
        result[guided_max] = result[control_max] = before[max_score];
        result[guided_exact_probability] = before[3];
        if (before[3]) return;
        const int S = reached.root(a), T = reached.root(b);
        std::fill(left_links.begin(),left_links.end(),0);
        std::fill(right_links.begin(),right_links.end(),0);
        int direct = 0;
        std::array<std::vector<int>,parents16> available;
        std::array<int,parents16> quota{};
        std::vector<std::uint8_t> guided(coarse_edges.size()), control(coarse_edges.size());
        for (int i = 0; i < int(coarse_edges.size()); ++i) {
            const auto [edge,parent] = coarse_edges[i];
            const auto [u,v] = g.edges[edge];
            const int L = reached.root(u), R = reached.root(v);
            if (L == R) continue;
            available[parent].push_back(i);
            if (L == S || L == T || R == S || R == T) {
                guided[i] = 1;
                ++quota[parent];
                count_source_incidence(L,R,S,T,direct);
            }
        }
        // Guided edges have no neutral-to-neutral link. The bundle formula
        // is therefore the entire width-16 connection law, before any coin.
        const auto guided_bundle = bundle_scores(direct);
        result[proposed_direct_edges] = direct;
        result[proposed_neutral_components] = guided_bundle.neutral;
        result[guided_exact_probability] = guided_bundle.success;
        Rng budget(local_budget_seed);
        for (int parent = 0; parent < parents16; ++parent) {
            auto& list = available[parent];
            result[available_edges] += list.size();
            result[selected_edges] += quota[parent];
            result[parent_quota+parent] = quota[parent];
            for (int i = 0; i < quota[parent]; ++i) {
                const int j = std::uniform_int_distribution<int>(i,static_cast<int>(list.size())-1)(budget);
                std::swap(list[i],list[j]);
                control[list[i]] = 1;
            }
        }
        for (int i = 0; i < int(coarse_edges.size()); ++i) {
            const bool overlap = guided[i] && control[i];
            result[shared_selected_edges] += overlap;
            if (!coarse_coins[i]) continue;
            result[shared_open] += overlap;
            if (guided[i]) opened16[arm][0].push_back(coarse_edges[i].first);
            if (control[i]) opened16[arm][1].push_back(coarse_edges[i].first);
        }
        for (int mode = 0; mode < 2; ++mode) {
            const auto& open = opened16[arm][mode];
            result[guided_open+mode] = open.size();
            if (open.empty()) continue;
            auto updated = reached;
            for (int edge : open)
                result[guided_merges+mode] += updated.join(g.edges[edge].first,g.edges[edge].second);
            std::array<double,arm_fields> after{};
            after[0] = before[0];
            terminal(updated,a,b,after.data());
            result[guided_joined+mode] = after[3];
            result[guided_pi+mode] = after[5];
            result[guided_neutral+mode] = after[neutral_score];
            result[guided_max+mode] = after[max_score];
        }
        if (result[guided_joined] && !(result[guided_exact_probability] > 0))
            throw std::logic_error("width-16 coins joined the sources without an available route");
    }
};

void fixture() {
    constexpr int side = 16, area = side*side;
    const Graph g(side,true);
    const Sources a{1,0,area}, b{1,3*area,4*area};
    const std::vector<int> odd1{0}, odd2{9*area};
    GeometryProbe probe(g,side,1729);
    probe.measure(a,b,odd1,odd2,false);
    const double p = std::pow(std::tanh(beta),2);
    const auto* result = probe.row.data()+initial_fields;
    const double q = std::pow(1+std::pow(std::tanh(beta),14),-2)*
                     std::pow(1+std::pow(std::tanh(beta),16),-2*(area-1));
    if (!probe.row[2] || std::abs(probe.row[1]-q) > 1e-12 || !result[0] || result[1] ||
        result[3] || result[7] != 2 || result[9] != 2 ||
        std::abs(result[5]-(p*p+std::pow(p,12)*(1-p*p))) > 1e-14 ||
        result[pair_score] != 0 || result[neutral_components] != 1 ||
        std::abs(result[neutral_score]-p*p) > 1e-14 || result[max_score] != result[5])
        throw std::logic_error("two disjoint axial intervals or decoder probability failed their fixture");
    const Sources adjacent{1,2*area,3*area};
    probe.measure(a,adjacent,odd1,{6*area},false);
    if (result[direct_edges] != 1 || std::abs(result[pair_score]-p) > 1e-14)
        throw std::logic_error("direct component-pair fixture failed");
}

} // namespace tube_return

int main(int argc, char** argv) {
    using namespace tube_return;
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            fixture();
            return 0;
        }
        if (argc != 11 && argc != 14)
            throw std::invalid_argument("expected side three archived seeds burn kept bin length fine seed raw and audit paths [two width16 seeds and opened-edge file]");
        const int side = std::stoi(argv[1]), warm = std::stoi(argv[5]), kept = std::stoi(argv[6]), bin = std::stoi(argv[7]);
        const bool extend = argc == 14;
        if ((side != 16 && side != 32) || (extend && side != 32) || warm < 0 || kept < bin || bin <= 0 || kept%bin)
            throw std::invalid_argument("invalid archived current replay settings");
        Graph graph(side,true);
        Experiment experiment(graph,beta,std::stoull(argv[2]),std::stoull(argv[3]),std::stoull(argv[4]));
        GeometryProbe probe(graph,side,std::stoull(argv[8]));
        std::ofstream output(argv[9],std::ios::binary), audit(argv[10]), edge_trace;
        if (extend) {
            probe.enable_width16(std::stoull(argv[11]),std::stoull(argv[12]));
            edge_trace.open(argv[13]);
            edge_trace.exceptions(std::ios::failbit|std::ios::badbit);
        }
        output.exceptions(std::ios::failbit|std::ios::badbit);
        audit.exceptions(std::ios::failbit|std::ios::badbit);
        audit << std::setprecision(17);
        for (int k = 0; k < warm; ++k) experiment.burn();
        for (int k = 0; k < kept; k += bin) {
            Sample total{};
            for (int i = 0; i < bin; ++i) {
                probe.reset();
                const auto x = experiment.read(nullptr,k+i,0,GeometryProbe::read,&probe);
                if (probe.row[0] != x[mass_product])
                    throw std::logic_error("observer uses a different native window weight");
                output.write(reinterpret_cast<const char*>(probe.row.data()),probe.row.size()*sizeof(double));
                if (extend) {
                    output.write(reinterpret_cast<const char*>(probe.widths16.data()),probe.widths16.size()*sizeof(double));
                    probe.write_width16_edges(edge_trace,k+i);
                }
                for (int c = 0; c < columns; ++c) total[c] += x[c];
            }
            for (int c = 0; c < columns; ++c) audit << total[c]/bin << (c+1 == columns ? '\n' : ' ');
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

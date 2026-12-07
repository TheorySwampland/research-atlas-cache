struct FreeFaceArc { int neighbor; double transfer; };

struct FreeFaceBall {
    std::array<int, 6> layers{};
    double priced = 0.;
};

FreeFaceBall free_face_ball(const ExteriorSite* left, const ExteriorSite* right, int side) {
    std::array<std::unordered_map<std::uint32_t, int>, 2> nodes;
    std::vector<int> trace, wing;
    std::unordered_map<PairKey, int> contacts;
    const int area = side * side;
    for (int i = 0; i < area; ++i) {
        std::array<int, 2> endpoints{};
        for (int w = 0; w < 2; ++w) {
            const auto label = (w == 0 ? left[i] : right[i]).label;
            auto [it, inserted] = nodes[w].try_emplace(label, static_cast<int>(trace.size()));
            if (inserted) {
                trace.push_back(0);
                wing.push_back(w);
            }
            endpoints[w] = it->second;
            ++trace[endpoints[w]];
        }
        ++contacts[(static_cast<PairKey>(endpoints[0]) << 32) | static_cast<PairKey>(endpoints[1])];
    }
    std::vector<std::vector<FreeFaceArc>> adjacent(trace.size());
    for (auto [key, n] : contacts) {
        const int u = static_cast<int>(key >> 32), v = static_cast<int>(key & 0xffffffffU);
        const double value = std::tanh(beta * n);
        adjacent[u].push_back({v, value});
        adjacent[v].push_back({u, value});
    }
    // Ties use first appearance on the physical face.
    std::array<int, 2> seed{-1, -1};
    for (int u = 0; u < static_cast<int>(trace.size()); ++u) {
        auto &best = seed[wing[u]];
        if (best < 0 || trace[u] > trace[best]) best = u;
    }
    FreeFaceBall result;
    for (int root : seed) {
        std::array<int, 2> cumulative{};
        std::vector<int> layer{root};
        std::vector<bool> seen(trace.size());
        seen[root] = true;
        for (int depth = 0; depth < static_cast<int>(result.layers.size()); ++depth) {
            std::vector<int> next;
            for (int u : layer) {
                cumulative[wing[u]] += trace[u];
                if (depth + 1 == static_cast<int>(result.layers.size())) continue;
                for (auto arc : adjacent[u]) {
                    if (!seen[arc.neighbor]) {
                        seen[arc.neighbor] = true;
                        next.push_back(arc.neighbor);
                    }
                }
            }
            result.layers[depth] = std::max(result.layers[depth], cumulative[wing[root] ^ (depth % 2)]);
            layer.swap(next);
        }
        std::vector<double> probability(trace.size());
        std::priority_queue<std::pair<double, int>> pending;
        probability[root] = 1.;
        pending.emplace(1., root);
        while (!pending.empty()) {
            const auto [p, u] = pending.top();
            pending.pop();
            if (p < probability[u]) continue;
            for (auto arc : adjacent[u]) {
                const double candidate = p * arc.transfer;
                if (candidate > probability[arc.neighbor]) {
                    probability[arc.neighbor] = candidate;
                    pending.emplace(candidate, arc.neighbor);
                }
            }
        }
        std::array<double, 2> priced{};
        for (int u = 0; u < static_cast<int>(trace.size()); ++u)
            priced[wing[u]] += probability[u] * trace[u];
        result.priced = std::max({result.priced, priced[0], priced[1]});
    }
    for (int depth = 0; depth < static_cast<int>(result.layers.size()); ++depth) {
        if (result.layers[depth] < 1 || result.layers[depth] > area ||
            (depth > 0 && result.layers[depth] < result.layers[depth-1]) ||
            result.priced + 1e-8 < std::pow(std::tanh(beta), depth) * result.layers[depth])
            throw std::logic_error("independent face ball violates a capacity bound");
    }
    return result;
}

void analyze_free_face_ball(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("ball expects side, frames, output and four traces");
    const int side = std::stoi(argv[2]), kept = std::stoi(argv[3]);
    std::ofstream out(argv[4]);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(std::numeric_limits<double>::max_digits10)
        << "side,sample,left,right,axis,d0,d1,d2,d3,d4,d5,priced\n";
    std::array<std::ifstream, 4> streams;
    std::vector<ExteriorTrace> samples;
    for (int c = 0; c < 4; ++c) {
        streams[c].open(argv[5+c], std::ios::binary);
        streams[c].exceptions(std::ios::failbit | std::ios::badbit);
        samples.emplace_back(side);
    }
    for (int i = 0; i < kept; ++i) {
        for (int c = 0; c < 4; ++c) samples[c].read(streams[c]);
        for (int left = 0; left < 4; ++left)
            for (int right = 0; right < 4; ++right) {
                if (left == right) continue;
                for (int axis = 0; axis < 3; ++axis) {
                    const auto ball = free_face_ball(samples[left].face(1, axis, 1),
                                                      samples[right].face(1, axis, 0), side);
                    out << side << ',' << i << ',' << left << ',' << right << ',' << axis;
                    for (int mass : ball.layers) out << ',' << mass;
                    out << ',' << ball.priced << '\n';
                }
            }
    }
}

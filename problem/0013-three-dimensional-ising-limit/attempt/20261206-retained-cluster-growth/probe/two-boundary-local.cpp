#include <array>

#define main original_outer_response_main
#include "outer-response.cpp"
#undef main

namespace {

// Both boundary spins remain available after all gate spins are summed out.
std::array<Moment, 2> pinned_moments(Layout& layout, const Model& model) {
    channel_factors(layout, model);
    auto& bags = layout.bags;
    const auto gates = bags.size() - model.seeds;
    for (std::size_t index = 0; index < gates; ++index) {
        auto& bag = bags[index];
        if (bag.vertices.front() < model.seeds)
            throw std::logic_error("a boundary was eliminated before the gates");
        const Evaluator evaluator(model, bags, bag);
        const State states = evaluator.assignments();
        if (states == 1) throw std::logic_error("a local gate lost its boundary component");
        bag.up.resize(states / 2);
        for (State sep = 0; sep < states; ++sep) {
            auto item = evaluator.local(2 * sep + 1);
            const auto [i, sign] = Evaluator::canonical(sep, evaluator.separator_mask());
            item.mass *= sign;
            add(bag.up[i], item);
        }
    }
    std::array<Moment, 2> result{Moment{0., 0.}, Moment{0., 0.}};
    for (std::size_t index = gates; index < bags.size(); ++index) {
        auto& bag = bags[index];
        // Each boundary bag is evaluated directly. Include only its gate
        // messages, since the other boundary bag is also evaluated directly.
        std::erase_if(bag.children, [&](int child) { return bags[child].vertices.front() < model.seeds; });
        const Evaluator evaluator(model, bags, bag);
        for (int opposite = 0; opposite < model.seeds; ++opposite) {
            State state = (State{1} << bag.vertices.size()) - 1;
            if (opposite) {
                const auto it = std::find(bag.vertices.begin(), bag.vertices.end(), 1);
                if (it != bag.vertices.end()) state ^= State{1} << (it - bag.vertices.begin());
            }
            const bool positive = state & 1;
            if (!positive) state ^= (State{1} << bag.vertices.size()) - 1;
            const auto item = evaluator.local(state);
            result[opposite].log_weight += item.log_weight;
            result[opposite].mass += positive ? item.mass : -item.mass;
        }
    }
    return result;
}

void measure_local(int n, int pairs, int seeds) {
    if (seeds < 1 || seeds > 2 || n <= seeds) throw std::invalid_argument("invalid local boundary size");
    auto model = read_model(n, pairs, 0, seeds);
    if (static_cast<int>(model.mass.size()) != n) throw std::invalid_argument("local component is disconnected");
    const auto graph = primal(model);
    auto layout = make_layout(graph, seeds, 0, true);
    if (!layout.possible()) {
        for (int mode : {1, 2}) {
            auto alternative = make_layout(graph, seeds, mode, true);
            if (alternative.possible()) {
                layout = std::move(alternative);
                break;
            }
        }
    }
    if (!layout.possible()) {
        std::cout << "fallback " << layout.width << "\n";
        return;
    }
    const auto moments = pinned_moments(layout, model);
    const double coupling = seeds == 2 ? (moments[0].log_weight - moments[1].log_weight) / 2 : 0;
    const double first = seeds == 2 ? (moments[0].mass + moments[1].mass) / 2 : moments[0].mass;
    const double second = seeds == 2 ? (moments[0].mass - moments[1].mass) / 2 : 0;
    if (!std::isfinite(coupling) || !std::isfinite(first) || !std::isfinite(second))
        throw std::runtime_error("nonfinite thermal local law");
    if (seeds == 2 && coupling <= 0) {
        // Keep the original component if a small positive log-ratio is lost
        // to cancellation. No numerical replacement of the coupling or marks.
        std::cout << "fallback " << layout.width << "\n";
        return;
    }
    std::cout << "exact " << layout.width << ' ' << coupling << ' ' << first << ' ' << second << "\n";
}

}  // namespace

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << std::setprecision(17);
        int n, pairs, seeds;
        while (std::cin >> n >> pairs >> seeds) measure_local(n, pairs, seeds);
        return std::cin.eof() ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

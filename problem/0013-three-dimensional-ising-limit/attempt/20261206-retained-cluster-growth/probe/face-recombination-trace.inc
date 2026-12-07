constexpr int trace_face_count = 12;
constexpr std::uint32_t trace_retained = 0x80000000u;

struct TraceSite {
    std::uint32_t left = 0, right = 0;
    std::uint32_t left_mass = 0, right_mass = 0;
};

class FaceTrace {
public:
    explicit FaceTrace(int child) : child_(child), sites_(trace_face_count * child * child) {}

    void capture(Forest& forest, const std::vector<Bond>& edges, const std::vector<PairKey>& selected,
                 int side, int cutoff) {
        std::fill(sites_.begin(), sites_.end(), TraceSite{});
        const int area = side * side;
        for (const auto& [a, b] : edges) {
            const int axis = b - a == area ? 0 : b - a == side ? 1 : 2;
            const std::array coordinates{a / area, (a / side) % side, a % side};
            const int u = coordinates[(axis + 1) % 3], v = coordinates[(axis + 2) % 3];
            const int face = 4 * axis + 2 * (u / child_) + (v / child_);
            auto& site = sites_[(face * child_ + u % child_) * child_ + v % child_];
            const int left = forest.root(a), right = forest.root(b);
            const int left_mass = forest.mass(left), right_mass = forest.mass(right);
            if (left_mass > cutoff) {
                site.left = static_cast<std::uint32_t>(left) + 1;
                site.left_mass = left_mass;
            }
            if (right_mass > cutoff) {
                site.right = static_cast<std::uint32_t>(right) + 1;
                site.right_mass = right_mass;
            }
            if (site.left_mass && site.right_mass) {
                const auto low = static_cast<PairKey>(std::min(left, right));
                const auto high = static_cast<PairKey>(std::max(left, right));
                if (std::binary_search(selected.begin(), selected.end(), (low << 32) | high))
                    site.left |= trace_retained;
            }
        }
    }

    void write(std::ostream& output) const {
        output.write(reinterpret_cast<const char*>(sites_.data()), sites_.size() * sizeof(TraceSite));
    }

    void read(std::istream& input) {
        input.read(reinterpret_cast<char*>(sites_.data()), sites_.size() * sizeof(TraceSite));
    }

    const TraceSite* face(int index) const { return sites_.data() + index * child_ * child_; }

private:
    int child_;
    std::vector<TraceSite> sites_;
};

// Each sampler process records one chain. This hook is only installed at its root.
FaceTrace* active_face_trace = nullptr;
std::ostream* active_face_output = nullptr;

void record_root_face_trace(Forest& forest, const std::vector<Bond>& edges,
                            const std::vector<PairKey>& selected, int side, int cutoff) {
    active_face_trace->capture(forest, edges, selected, side, cutoff);
    active_face_trace->write(*active_face_output);
}

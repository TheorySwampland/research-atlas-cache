constexpr int exterior_arms = 2;
constexpr int exterior_axes = 3;

struct ExteriorSite {
    std::uint32_t label, mass;
};

class ExteriorTrace {
public:
    explicit ExteriorTrace(int side) : side_(side), sites_(2 * exterior_arms * exterior_axes * side * side) {}

    void capture(Forest& retained, Forest& native) {
        const std::array forests{&retained, &native};
        const int area = side_ * side_;
        for (int arm = 0; arm < exterior_arms; ++arm)
            for (int axis = 0; axis < exterior_axes; ++axis)
                for (int sign = 0; sign < 2; ++sign) {
                    auto* result = sites_.data() + ((arm * exterior_axes + axis) * 2 + sign) * area;
                    std::array<int, 3> coordinate{};
                    coordinate[axis] = sign == 0 ? 0 : side_ - 1;
                    for (int u = 0; u < side_; ++u)
                        for (int v = 0; v < side_; ++v) {
                            coordinate[(axis + 1) % 3] = u;
                            coordinate[(axis + 2) % 3] = v;
                            const int site = coordinate[0] * area + coordinate[1] * side_ + coordinate[2];
                            const int root = forests[arm]->root(site);
                            result[u * side_ + v] = {static_cast<std::uint32_t>(root + 1),
                                                    static_cast<std::uint32_t>(forests[arm]->mass(root))};
                        }
                }
    }

    const ExteriorSite* face(int arm, int axis, int sign) const {
        return sites_.data() + ((arm * exterior_axes + axis) * 2 + sign) * side_ * side_;
    }

    void write(std::ostream& out) const {
        out.write(reinterpret_cast<const char*>(sites_.data()), sites_.size() * sizeof(ExteriorSite));
    }

    void read(std::istream& in) {
        in.read(reinterpret_cast<char*>(sites_.data()), sites_.size() * sizeof(ExteriorSite));
    }

private:
    int side_;
    std::vector<ExteriorSite> sites_;
};

ExteriorTrace* active_exterior_trace = nullptr;
std::ostream* active_exterior_output = nullptr;

void capture_exterior_trace(Forest& retained, Forest& native) {
    active_exterior_trace->capture(retained, native);
    active_exterior_trace->write(*active_exterior_output);
}

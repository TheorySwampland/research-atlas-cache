struct DirectedContact {
    std::uint32_t root, mass, partner_mass;
    int contacts;
};

struct FaceCharge {
    double quarter = 0, crossing = 0;
    std::int64_t heavy_mass_product = 0;
};

FaceCharge charge_pair(const ExteriorSite* left, const ExteriorSite* right, int side,
                       const std::vector<double>& reliability) {
    Partners pairs;
    for (int i = 0; i < side * side; ++i)
        add_contact(pairs, key_for(left[i], right[i]), left[i], right[i]);
    std::vector<DirectedContact> directed;
    directed.reserve(2 * pairs.size());
    const auto cutoff = static_cast<std::uint32_t>(std::sqrt(2 * side));
    FaceCharge result;
    for (const auto& [key, pair] : pairs) {
        const auto x = static_cast<std::uint32_t>(key >> 32);
        const auto y = static_cast<std::uint32_t>(key);
        directed.push_back({2 * x, pair.left_mass, pair.right_mass, pair.contacts});
        directed.push_back({2 * y + 1, pair.right_mass, pair.left_mass, pair.contacts});
        if (pair.left_mass > cutoff && pair.right_mass > cutoff)
            result.heavy_mass_product += mass_product(pair);
    }
    std::sort(directed.begin(), directed.end(), [](const auto& x, const auto& y) {
        if (x.root != y.root) return x.root < y.root;
        return x.contacts > y.contacts;
    });
    const auto threshold = static_cast<std::uint32_t>(4 * side * side);
    for (std::size_t i = 0; i < directed.size();) {
        const auto root = directed[i].root, mass = directed[i].mass;
        auto total = mass;
        double previous = std::sqrt(std::sqrt(double(mass))), missed = 1;
        do {
            const auto& other = directed[i++];
            const double p = reliability[other.contacts];
            total += other.partner_mass;
            const double grown = std::sqrt(std::sqrt(double(total)));
            result.quarter += mass * p * (grown - previous);
            previous = grown;
            if (mass < threshold && mass + other.partner_mass >= threshold)
                missed *= 1 - p;
        } while (i < directed.size() && directed[i].root == root);
        result.crossing += mass * (1 - missed);
    }
    return result;
}

void charge_exteriors(int argc, char** argv) {
    if (argc != 9) throw std::invalid_argument("charge expects side kept output and four traces");
    const int side = std::stoi(argv[2]), kept = std::stoi(argv[3]);
    std::vector<double> reliability(side * side + 1);
    for (int n = 1; n <= side * side; ++n) {
        const double odds = std::pow(2. / 3., n);
        reliability[n] = (1 - odds) / (1 + odds);
    }
    std::ofstream out(argv[4]);
    out.exceptions(std::ios::failbit | std::ios::badbit);
    out << std::setprecision(std::numeric_limits<double>::max_digits10)
        << "sample,left_chain,right_chain,axis,quarter,crossing,heavy_mass_product\n";
    std::array<std::ifstream, 4> inputs;
    std::vector<ExteriorTrace> faces;
    for (int i = 0; i < 4; ++i) {
        inputs[i].open(argv[i + 5], std::ios::binary);
        inputs[i].exceptions(std::ios::failbit | std::ios::badbit);
        faces.emplace_back(side);
    }
    for (int sample = 0; sample < kept; ++sample) {
        for (int i = 0; i < 4; ++i) faces[i].read(inputs[i]);
        for (int l = 0; l < 4; ++l)
            for (int r = 0; r < 4; ++r) {
                if (l == r) continue;
                for (int axis = 0; axis < 3; ++axis) {
                    const auto s = charge_pair(faces[l].face(1, axis, 1), faces[r].face(1, axis, 0),
                                               side, reliability);
                    out << sample << ',' << l << ',' << r << ',' << axis << ','
                        << s.quarter << ',' << s.crossing << ',' << s.heavy_mass_product << '\n';
                }
            }
    }
}

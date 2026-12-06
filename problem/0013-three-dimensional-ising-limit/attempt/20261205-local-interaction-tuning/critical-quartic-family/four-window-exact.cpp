// c++ -std=c++20 -O3 -Wall -Wextra -pedantic four-window-exact.cpp -o /tmp/four-window-exact
// /tmp/four-window-exact
// The transfer sum uses all configurations of an open L^3 box for L = 2, 3.
// Each tetrahedron has unit single-site variances and six equivalent pairs.
// C and W average the equivalent pairs and the two complementary tetrahedra.
// Printed values are floating-point evaluations of the finite sums.

#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstddef>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>

using Real = long double;
// Couplings and energy moments use the order E1, E2, Q.
using Energy = std::array<Real, 3>;
using Mask = unsigned;

constexpr Real beta = 0.221654626L;
constexpr Real h = 0.00055725393L;
constexpr Real derivative_step = 0.00001L;
constexpr std::array<std::array<std::size_t, 2>, 5> second_indices{
    {{0, 0}, {0, 1}, {1, 1}, {0, 2}, {1, 2}}
};
constexpr std::array<Mask, 7> corner_insertions{0, 1, 2, 4, 8, 6, 9};
using SecondMoment = std::array<Real, second_indices.size()>;

struct Terms {
    std::array<std::vector<Mask>, 3> masks;

    std::array<int, 3> evaluate(Mask bits) const {
        std::array<int, 3> energy{};
        for (std::size_t observable = 0; observable < masks.size(); ++observable) {
            for (Mask term : masks[observable]) {
                energy[observable] += 1 - 2 * (std::popcount(bits & term) % 2);
            }
        }
        return energy;
    }
};

struct Layer {
    Mask corner_bits;
    std::array<int, 3> energy;
};

struct FirstMoment {
    Real weight = 0;
    Energy energy{};
};

struct Slice {
    std::array<FirstMoment, 16> insertion{};
    SecondMoment second{};
};

struct Observable {
    Mask lower = 0;
    Mask upper = 0;
};

struct Sum {
    FirstMoment partition;
    SecondMoment second{};
    std::array<FirstMoment, 14> probe{};
};

struct Result {
    Real pair;
    Real four;
    Real deficit;
    Energy mean;
    Energy deficit_gradient;
    SecondMoment covariance;
};

struct Tetrahedron {
    std::array<Observable, 7> probe;
};

Tetrahedron tetrahedron(bool odd) {
    const std::array<Observable, 4> corners = odd
        ? std::array<Observable, 4>{{{2, 0}, {4, 0}, {0, 1}, {0, 8}}}
        : std::array<Observable, 4>{{{1, 0}, {8, 0}, {0, 2}, {0, 4}}};
    Tetrahedron out{};
    std::size_t index = 0;
    for (std::size_t first = 0; first < corners.size(); ++first) {
        for (std::size_t second = first + 1; second < corners.size(); ++second) {
            out.probe[index++] = {
                corners[first].lower | corners[second].lower,
                corners[first].upper | corners[second].upper
            };
        }
        out.probe.back().lower |= corners[first].lower;
        out.probe.back().upper |= corners[first].upper;
    }
    return out;
}

void check(bool passed, const char* message) {
    if (!passed) {
        throw std::runtime_error(message);
    }
}

Real sign(Mask bits, Mask insertion) {
    return 1 - 2 * (std::popcount(bits & insertion) % 2);
}

Energy rescale(const std::array<int, 3>& energy) {
    // Q gives each of the eight corner stars in a unit cube weight 1/8.
    return {
        static_cast<Real>(energy[0]), static_cast<Real>(energy[1]), energy[2] / 8.0L
    };
}

class Box {
public:
    explicit Box(int side) : side_(side), states_(1U << (side * side)) {
        Terms plane;
        Terms transition;
        const int area = side_ * side_;
        for (int first = 0; first < area; ++first) {
            for (int second = first + 1; second < 2 * area; ++second) {
                const int dx = std::abs(first % side_ - second % side_);
                const int dy = std::abs(first / side_ % side_ - second / side_ % side_);
                const int dz = second / area;
                const int distance = dx + dy + dz;
                if (dx <= 1 && dy <= 1 && distance <= 2) {
                    auto& terms = dz == 0 ? plane : transition;
                    terms.masks[static_cast<std::size_t>(distance - 1)].push_back(
                        (1U << first) | (1U << second)
                    );
                }
            }
        }
        for (int y = 0; y + 1 < side_; ++y) {
            for (int x = 0; x + 1 < side_; ++x) {
                for (int corner = 0; corner < 8; ++corner) {
                    transition.masks[2].push_back(
                        site(x, y, corner) | site(x, y, corner ^ 1)
                        | site(x, y, corner ^ 2) | site(x, y, corner ^ 4)
                    );
                }
            }
        }

        const int tiles = (side_ - 1) * (side_ - 1);
        check(plane.masks[0].size() == static_cast<std::size_t>(2 * side_ * (side_ - 1))
                  && plane.masks[1].size() == static_cast<std::size_t>(2 * tiles)
                  && transition.masks[0].size() == static_cast<std::size_t>(area)
                  && transition.masks[1].size() == static_cast<std::size_t>(4 * side_ * (side_ - 1))
                  && transition.masks[2].size() == static_cast<std::size_t>(8 * tiles),
              "Unexpected interaction count");

        layers_.reserve(states_);
        for (Mask state = 0; state < states_; ++state) {
            Mask corners = 0;
            for (int corner = 0; corner < 4; ++corner) {
                if (state & site(0, 0, corner, side_ - 1)) {
                    corners |= 1U << corner;
                }
            }
            layers_.push_back({corners, plane.evaluate(state)});
        }

        interface_.reserve(states_ * states_);
        for (Mask center = 0; center < states_; ++center) {
            for (Mask boundary = 0; boundary < states_; ++boundary) {
                auto energy = transition.evaluate(center | (boundary << area));
                for (std::size_t i = 0; i < energy.size(); ++i) {
                    energy[i] += layers_[boundary].energy[i];
                }
                interface_.push_back(energy);
            }
        }
    }

    Result evaluate(const Energy& coupling) const {
        const Tetrahedron even = tetrahedron(false);
        const Tetrahedron odd = tetrahedron(true);
        Sum sum;
        for (Mask center = 0; center < states_; ++center) {
            const Layer& layer = layers_[center];
            const Energy energy = rescale(layer.energy);
            const Real weight = boltzmann(energy, coupling);
            const Slice outer = fold_boundary(center, coupling);
            add_probe(sum.partition, outer, layer, energy, weight, {});
            add_partition_second(sum.second, outer, energy, weight);
            for (std::size_t i = 0; i < even.probe.size(); ++i) {
                add_probe(sum.probe[i], outer, layer, energy, weight, even.probe[i]);
                add_probe(sum.probe[i + even.probe.size()],
                          outer, layer, energy, weight, odd.probe[i]);
            }
        }

        Result result{};
        const Real partition = sum.partition.weight;
        for (std::size_t i = 0; i < result.mean.size(); ++i) {
            result.mean[i] = sum.partition.energy[i] / partition;
        }
        for (std::size_t i = 0; i < second_indices.size(); ++i) {
            const auto [a, b] = second_indices[i];
            result.covariance[i] = sum.second[i] / partition - result.mean[a] * result.mean[b];
        }

        Energy pair_covariance{};
        Energy four_covariance{};
        for (std::size_t i = 0; i < sum.probe.size(); ++i) {
            const bool quartet = i % even.probe.size() == even.probe.size() - 1;
            const Real mean = sum.probe[i].weight / partition;
            const int count = quartet ? 2 : 12;
            (quartet ? result.four : result.pair) += mean / count;
            for (std::size_t j = 0; j < result.mean.size(); ++j) {
                const Real covariance = sum.probe[i].energy[j] / partition
                    - mean * result.mean[j];
                (quartet ? four_covariance : pair_covariance)[j] += covariance / count;
            }
        }
        for (std::size_t i = 0; i < sum.probe.size(); ++i) {
            const bool quartet = i % even.probe.size() == even.probe.size() - 1;
            const Real mean = sum.probe[i].weight / partition;
            check(std::abs(mean - (quartet ? result.four : result.pair)) < 1e-12L,
                  "Corner moment violates cubic symmetry");
        }
        result.deficit = 3 * result.pair * result.pair - result.four;
        for (std::size_t i = 0; i < result.mean.size(); ++i) {
            result.deficit_gradient[i] = 6 * result.pair * pair_covariance[i]
                - four_covariance[i];
        }
        return result;
    }

private:
    int side_;
    Mask states_;
    std::vector<Layer> layers_;
    std::vector<std::array<int, 3>> interface_;

    Mask site(int x, int y, int corner, int stride = 1) const {
        return 1U << (x + stride * (corner & 1)
            + side_ * (y + stride * ((corner >> 1) & 1))
            + side_ * side_ * (corner >> 2));
    }

    static Real boltzmann(const Energy& energy, const Energy& coupling) {
        return std::exp(energy[0] * coupling[0] + energy[1] * coupling[1]
                        + energy[2] * coupling[2]);
    }

    // Condition on the center layer, then sum over one adjacent outer layer.
    // The outer-layer weight includes the interaction crossing the interface.
    Slice fold_boundary(Mask center, const Energy& coupling) const {
        Slice sum;
        for (Mask boundary = 0; boundary < states_; ++boundary) {
            const Layer& layer = layers_[boundary];
            const Energy energy = rescale(interface_[center * states_ + boundary]);
            const Real weight = boltzmann(energy, coupling);
            for (Mask insertion : corner_insertions) {
                const Real signed_weight = weight * sign(layer.corner_bits, insertion);
                auto& moment = sum.insertion[insertion];
                moment.weight += signed_weight;
                for (std::size_t i = 0; i < energy.size(); ++i) {
                    moment.energy[i] += signed_weight * energy[i];
                }
            }
            for (std::size_t i = 0; i < second_indices.size(); ++i) {
                const auto [a, b] = second_indices[i];
                sum.second[i] += weight * energy[a] * energy[b];
            }
        }
        return sum;
    }

    void add_probe(FirstMoment& total, const Slice& outer, const Layer& center,
                   const Energy& energy, Real weight, Observable probe) const {
        const auto& upper = outer.insertion[probe.upper];
        if (side_ == 2) {
            const Real term = weight * sign(center.corner_bits, probe.lower);
            total.weight += term * upper.weight;
            for (std::size_t i = 0; i < energy.size(); ++i) {
                total.energy[i] += term * (upper.energy[i] + upper.weight * energy[i]);
            }
            return;
        }

        // For L = 3 the two outer layers are independent conditional on the center.
        const auto& lower = outer.insertion[probe.lower];
        const Real product = lower.weight * upper.weight;
        total.weight += weight * product;
        for (std::size_t i = 0; i < energy.size(); ++i) {
            total.energy[i] += weight * (lower.energy[i] * upper.weight
                + lower.weight * upper.energy[i] + product * energy[i]);
        }
    }

    void add_partition_second(SecondMoment& total, const Slice& outer,
                              const Energy& energy, Real weight) const {
        const auto& boundary = outer.insertion[0];
        const Real upper_weight = side_ == 2 ? 1 : boundary.weight;
        const Real outer_count = side_ - 1;
        for (std::size_t i = 0; i < second_indices.size(); ++i) {
            const auto [a, b] = second_indices[i];
            const Real one_boundary = outer.second[i]
                + boundary.energy[a] * energy[b] + boundary.energy[b] * energy[a];
            const Real two_boundaries = (outer_count - 1) * boundary.energy[a] * boundary.energy[b];
            total[i] += weight * (
                outer_count * (upper_weight * one_boundary + two_boundaries)
                + upper_weight * boundary.weight * energy[a] * energy[b]
            );
        }
    }
};

std::array<Real, 2> solve(const SecondMoment& covariance,
                          const std::array<Real, 2>& rhs) {
    const Real a = covariance[0];
    const Real b = covariance[1];
    const Real d = covariance[2];
    const Real determinant = a * d - b * b;
    check(a > 0 && determinant > 0, "Energy covariance is singular");
    return {(d * rhs[0] - b * rhs[1]) / determinant, (a * rhs[1] - b * rhs[0]) / determinant};
}

struct Matched {
    Energy coupling;
    Result result;
    Real residual;
};

Matched match(const Box& box, const Result& baseline, Real perturbation,
              const std::array<Real, 2>& coupling_tangent) {
    Energy coupling{beta + perturbation * coupling_tangent[0],
                    perturbation * coupling_tangent[1], perturbation};
    for (int iteration = 0; iteration < 12; ++iteration) {
        const auto result = box.evaluate(coupling);
        const std::array<Real, 2> difference{
            baseline.mean[0] - result.mean[0], baseline.mean[1] - result.mean[1]
        };
        const Real residual = std::max(std::abs(difference[0]), std::abs(difference[1]));
        if (residual < 2e-12L) {
            return {coupling, result, residual};
        }
        const auto shift = solve(result.covariance, difference);
        coupling[0] += shift[0];
        coupling[1] += shift[1];
    }
    throw std::runtime_error("Energy matching failed to converge");
}

void run(int side) {
    const Box box(side);
    const auto free = box.evaluate({});
    const int neighbors = 3 * side * side * (side - 1);
    const int diagonals = 6 * side * (side - 1) * (side - 1);
    check(free.pair == 0 && free.four == 0 && free.mean == Energy{}
              && free.covariance == SecondMoment{
                  static_cast<Real>(neighbors), 0, static_cast<Real>(diagonals), 0, 0
              },
          "Zero-coupling moment or energy variance disagrees with independent spins");

    const auto baseline = box.evaluate({beta, 0, 0});
    const auto coupling_tangent = solve(
        baseline.covariance, {-baseline.covariance[3], -baseline.covariance[4]}
    );
    const Real tangent = baseline.deficit_gradient[2]
        + coupling_tangent[0] * baseline.deficit_gradient[0]
        + coupling_tangent[1] * baseline.deficit_gradient[1];

    const auto positive = match(box, baseline, h, coupling_tangent);
    const auto negative = match(box, baseline, -h, coupling_tangent);
    const Real difference = positive.result.deficit - baseline.deficit;
    const Real negative_difference = negative.result.deficit - baseline.deficit;
    check(difference * tangent > 0 && negative_difference * tangent < 0,
          "Perturbation at either sign disagrees with the tangent");

    const auto small_positive = match(box, baseline, derivative_step, coupling_tangent);
    const auto small_negative = match(box, baseline, -derivative_step, coupling_tangent);
    const Real central_difference = (small_positive.result.deficit - small_negative.result.deficit)
        / (2 * derivative_step);
    check(std::abs(tangent - central_difference) < 1e-8L,
          "Matched derivative disagrees with the centered finite difference");
    std::cout << side << ',' << side - 1 << ',' << beta << ',' << h << ','
              << baseline.pair << ',' << baseline.four << ',' << baseline.deficit << ','
              << positive.coupling[0] << ',' << positive.coupling[1] << ','
              << positive.result.pair << ',' << positive.result.four << ','
              << positive.result.deficit << ',' << difference << ',' << tangent << ','
              << coupling_tangent[0] << ',' << coupling_tangent[1] << ','
              << negative_difference << ',' << derivative_step << ',' << central_difference << ','
              << positive.residual << '\n';
}

int main() {
    std::cout << std::setprecision(15)
              << "L,corner_spacing,beta,h,C0,W0,d0,k1,k2,C_h,W_h,d_h,delta_d,dd_dh_0,"
                 "dk1_dh_0,dk2_dh_0,delta_d_minus_h,fd_step,fd_dd_dh_0,match_residual_max\n";
    run(2);
    run(3);
}

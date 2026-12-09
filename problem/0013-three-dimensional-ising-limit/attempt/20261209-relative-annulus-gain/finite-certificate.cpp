// Exact-arithmetic enclosure of four free-boundary Ising correlations.
// Build/run: clang++ -std=c++17 -O3 finite-certificate.cpp -o /tmp/ising-certificate && /tmp/ising-certificate
// The enclosure uses integer arithmetic, including 128-bit products.
//
// Geometry: axial coordinate [-layers,layers], transverse coordinates
// [-1,2] x [-2,2]. The marked spins a,c are (-r,0,0),(r,0,0),
// where r=1 or r=2.
// The deleted vertex b, when applicable, is (0,0,0).
//
// Put q=exp(2 beta)=1927/1250.  A transverse edge has weight 1
// on equal spins, and 1/q on unequal spins.  Thus the diagonal
// transverse factor D(s) is q^(-number of disagreements).
// Across an axial edge use the row-stochastic matrix
//     [1927 1250]
//     [1250 1927] / 3177.
// This gives the same partition-function ratios as the Ising
// weights: each surviving edge is multiplied by a constant
// independent of the spin assignment.  K is the tensor product
// of the 20 axial-edge matrices, applied by bit-pair sweeps.
//
// Let P(s) be the contribution of the left half (layers -layers
// through -1), including its links to central configuration s,
// restricted to spin a=+.  By spin-flip symmetry its a=- counterpart
// is P(~s). Reflection gives the analogous contribution on the
// right.  The correlation is therefore exactly
//
//      sum_s D(s) [P(s)-P(~s)]^2 /
//      sum_s D(s) [P(s)+P(~s)]^2.
//
// If b is deleted, omit its 4 transverse incident edges and average
// P(s), P(s xor 2^b) to replace its two axial matrices by 1/2.
// The remaining artificial spin of b doubles both sums equally.
//
// We propagate outward-rounded fixed-point integer intervals [lo,hi]
// representing endpoints lo/Q,hi/Q.  Every multiplication and
// weighted average is floor/ceil rounded separately.  After each
// full layer transfer rescale both endpoints by the same power of
// 2 (an exact operation; the correlation is homogeneous of degree
// zero).  The choice of scale depends only on the integer upper
// endpoints, not on any assumed property of the exact value.  The
// final squares and D multiplications are also rounded outwards.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;
constexpr unsigned WY = 4, WZ = 5;
constexpr unsigned BITS = WY * WZ;
constexpr unsigned N = 1u << BITS, MASK = N - 1;
constexpr unsigned B = 1 * WZ + 2; // transverse site (0,0) in this rectangle
constexpr unsigned MARK = 1u << B;
constexpr unsigned EDGES = (WY - 1) * WZ + WY * (WZ - 1);
constexpr u64 Q = u64(1) << 50, EQ = 1927, NE = 1250, DEN = EQ + NE;

struct Interval { u64 lo, hi; };
using Field = std::vector<Interval>;
// Each field endpoint stays <= Q, so products in mul() are <= Q^2.
// In finish() the sum P(s)+P(~s) may be <= 2Q instead. Even
// there, a 128-bit integer suffices for products (<= 4Q^2).
static Interval mul(Interval a, Interval b) {
    return {u64(u128(a.lo) * b.lo / Q),
            u64((u128(a.hi) * b.hi + Q - 1) / Q)};
}

static Field transverse(bool deleted) {
    std::vector<std::pair<unsigned,unsigned>> edges;
    for (unsigned y = 0; y < WY; ++y)
        for (unsigned z = 0; z < WZ; ++z) {
            unsigned i = y * WZ + z;
            if (y + 1 < WY) edges.emplace_back(i, i + WZ);
            if (z + 1 < WZ) edges.emplace_back(i, i + 1);
        }
    assert(edges.size() == EDGES);
    std::array<Interval, EDGES+1> pow_qinv;
    pow_qinv[0] = {Q,Q};
    for (unsigned i = 1; i <= EDGES; ++i) {
        auto a = pow_qinv[i-1];
        pow_qinv[i] = {a.lo * NE / EQ, (a.hi * NE + EQ - 1) / EQ};
    }
    Field d(N);
    for (unsigned s = 0; s < N; ++s) {
        unsigned k = 0;
        for (auto [i,j] : edges) {
            if (deleted && (i == B || j == B)) continue;
            k += ((s >> i) ^ (s >> j)) & 1u;
        }
        d[s] = pow_qinv[k];
    }
    return d;
}

static Interval mix(Interval a, Interval b) {
    // For row-stochastic mixing, both products and their sum
    // fit in 64 bits: DEN * Q + DEN - 1 < 2^62.
    return {(EQ*a.lo + NE*b.lo) / DEN, (EQ*a.hi + NE*b.hi + DEN-1) / DEN};
}
static void axial(Field& f) {
    for (unsigned bit = 0; bit < BITS; ++bit) {
        unsigned stride = 1u << bit;
        for (unsigned block = 0; block < N; block += 2 * stride)
            for (unsigned j = block; j < block + stride; ++j) {
                auto a = f[j], b = f[j+stride];
                f[j] = mix(a,b);
                f[j+stride] = mix(b,a);
            }
    }
}

static void rescale(Field& f) {
    u64 m = 0;
    for (auto a : f) m = std::max(m, a.hi);
    assert(m && m <= Q);
    unsigned shift = 0;
    while (m <= Q/2) { m <<= 1; ++shift; }
    for (auto& a : f) { a.lo <<= shift; a.hi <<= shift; }
}

// Add the current layer's transverse weight (and optionally fix the
// marked spin to +), then contract its axial links to the next layer.
static void transfer(Field& f, const Field& d, bool mark) {
    for (unsigned s = 0; s < N; ++s)
        f[s] = (mark && !(s & MARK)) ? Interval{0,0} : mul(f[s],d[s]);
    axial(f);
    rescale(f);
}

static Field delete_b(Field p) {
    for (unsigned s = 0; s < N; ++s) if (!(s & MARK)) {
        auto a = p[s], b = p[s | MARK];
        Interval c{(a.lo + b.lo)/2, (a.hi + b.hi + 1)/2};
        p[s] = p[s | MARK] = c;
    }
    return p;
}

struct Bounds { u128 numerator_lo, numerator_hi, denominator_lo, denominator_hi; };

static Bounds finish(const Field& p, const Field& d) {
    Bounds r{};
    for (unsigned s = 0; s < N; ++s) {
        const auto a = p[s], b = p[s ^ MASK];
        // Outward bounds on |P(s)-P(~s)|, allowing 0 if the
        // two intervals overlap. Avoid any signed overflow.
        Interval diff{
            a.lo > b.hi ? a.lo - b.hi : (b.lo > a.hi ? b.lo - a.hi : 0),
            std::max(a.hi >= b.lo ? a.hi - b.lo : b.lo - a.hi,
                     b.hi >= a.lo ? b.hi - a.lo : a.lo - b.hi)
        };
        Interval sum{a.lo + b.lo,a.hi + b.hi};
        auto num = mul(d[s], mul(diff,diff));
        auto den = mul(d[s], mul(sum,sum));
        r.numerator_lo += num.lo; r.numerator_hi += num.hi;
        r.denominator_lo += den.lo; r.denominator_hi += den.hi;
    }
    // Each summand <= 4Q, so the sums fit in 2^72. Multiplying
    // by 10^9 for an optional decimal display stays < 2^102.
    assert(r.denominator_lo > 0);
    return r;
}

static std::string decimal(u128 n) {
    std::string s;
    do { s += char('0' + n%10); n /= 10; } while (n);
    std::reverse(s.begin(),s.end());
    return s;
}

static bool verify(const char* name, const Bounds& x, u64 target_lo, u64 target_hi) {
    constexpr u64 scale = 1000000000;
    const auto lo = x.numerator_lo * scale / x.denominator_hi;
    const auto hi = (x.numerator_hi * scale + x.denominator_lo - 1) / x.denominator_lo;
    std::cout << name << ": numerator in [" << decimal(x.numerator_lo) << ", "
              << decimal(x.numerator_hi) << "]/Q\n"
              << "  denominator in [" << decimal(x.denominator_lo) << ", "
              << decimal(x.denominator_hi) << "]/Q\n"
              << "  correlation in [" << decimal(lo) << ", " << decimal(hi)
              << "]/" << scale << "\n";
    const bool ok = x.numerator_lo * scale >= x.denominator_hi * target_lo
                 && x.numerator_hi * scale <= x.denominator_lo * target_hi;
    std::cout << "  certified table interval " << (ok ? "YES" : "NO") << "\n";
    return ok;
}

int main() {
    constexpr unsigned layers = 6;
    // Increasing the number of axial layers above 6 only increases
    // the correlations by ferromagnetic monotonicity (GKS).
    const auto d = transverse(false);
    const auto d_deleted = transverse(true);
    Field f(N, {Q,Q}); // No exterior axial links (free boundary).
    // Common transfers for layers -6,-5,-4,-3.
    for (unsigned i = 0; i < layers - 2; ++i) transfer(f,d,false);

    // First marked pair: a=(-1,0,0), c=(1,0,0).
    // Mark the layer -1, then transfer to the central layer.
    auto p1 = f;
    transfer(p1,d,false); // -2
    transfer(p1,d,true);  // -1
    bool n1 = verify("n_F (r=1)", finish(p1,d), 103739316, 103739317);
    bool h1 = verify("h_F (r=1)", finish(delete_b(p1),d_deleted), 28266865, 28266866);

    // Second marked pair: a=(-2,0,0), c=(2,0,0).
    // Mark the layer -2, then let the layer -1 transfer unmarked.
    auto p2 = std::move(f);
    transfer(p2,d,true);  // -2
    transfer(p2,d,false); // -1
    bool n2 = verify("n_F (r=2)", finish(p2,d), 20668098, 20668099);
    bool h2 = verify("h_F (r=2)", finish(delete_b(p2),d_deleted), 11418894, 11418895);

    return n1 && h1 && n2 && h2 ? EXIT_SUCCESS : EXIT_FAILURE;
}

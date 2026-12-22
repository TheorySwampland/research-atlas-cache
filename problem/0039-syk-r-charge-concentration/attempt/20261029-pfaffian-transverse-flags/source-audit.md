# Sources, inherited scope, and proof audit

Date: 2026-10-29. This continuation works only in the new attempt
`20261029-pfaffian-transverse-flags`.

## 1. Repository state and scope

The reference head was checked as
`41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.
The working `main` head at the start was
`05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc`.
The problem's latest published attempt remained
`20261029-pfaffian-five-shadow`, committed in
`f4d689e67be996f2eb22145e62766f7e0c6e082b`.
The original problem statement, repository guide and attempt workflow
were reread. Earlier attempts and the problem statement were not edited.

The target remains full generic first-wall vanishing for odd
\(q\ge11\) and \(\dim V=3q+3\), followed by the original
all-odd-\(q\), all-\(N\) concentration statement. This attempt
proves a raw-source stratum exclusion, not the complete first wall.

## 2. Key original proofs reread

The following four original sources were read in full at the frozen
reference revision. Their boundaries are retained.

1. [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md):
   the polynomial Gaussian normal form is the exact interior differential.
   Its antidiagonal entries are compounds of the same matrix; the ordinary
   scalar Pfaffian kernel does not exhaust specialized cohomological kernels.
   The relevant nonflat residual is a Tor term. Primitive repairs remain.
2. [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md):
   raw coefficient rank one is excluded for every odd \(q\ge9\).
   At \(q=7\), the possible auxiliary stratum is only bounded; its body
   annihilator is not proved absent. The quantifier includes coefficients
   depending on the net.
3. [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md):
   the incidence is over the actual image of the coefficient-span map.
   Its rank is the sum of the fourth and third exterior shadows, including
   the spectator. Counting an independent auxiliary Grassmannian is not
   the required bound.
4. [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md):
   the numerical shadow minimum and low-dimensional equality cases do not
   assert that any minimizing space occurs in the actual compound kernel.
   The fixed spectator retains the third-shadow contribution.

The inherited first-compound scope is odd \(q\ge7\), body degrees
at most \(q\), on actual eta cohomology with the full incoming image.
The complete cubic-primitive elimination used for the second compound
has the stronger relevant range odd \(q\ge9\). These are inherited
results, not new claims of this continuation. The earlier
[handoff](../20261028-actual-pfaffian-eta-compound/work/HANDOFF.md)
and [transfer proof](../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
record their role in the corrected first-wall differential.

## 3. Immediate inputs from the preceding attempt

The latest [handoff](../20261029-pfaffian-five-shadow/work/HANDOFF.md)
was read before research began. The key original proof files used here
are the following.

- [five-shadow-planes.md](../20261029-pfaffian-five-shadow/work/five-shadow-planes.md):
  the entire depth-one \(b=2\) five-shadow plane scheme and its two
  normal forms after the rank-three-member exclusion; the literal five
  actual equations, with all coefficients correlated.
- [rank-three-integration.md](../20261029-pfaffian-five-shadow/work/rank-three-integration.md):
  the positive-second-label rank-three-member exclusion for every
  coefficient-rank-two raw source, with no response-rank assumption.
  Its scalar null-power exception is still open.
- [polarized-binary-kernel.md](../20261029-pfaffian-five-shadow/work/polarized-binary-kernel.md):
  the whole mixed second-compound kernel, not just its decomposable part,
  is an explicit \(h\)-space inside the Pfaffian span.
- [transverse-binary-residual.md](../20261029-pfaffian-five-shadow/work/transverse-binary-residual.md):
  the sandwich identity and uniform radical bounds over the full dual
  coefficient plane. Its necessary conditions were not a complete-system
  injectivity theorem.
- [response-seven-auxiliary.md](../20261029-pfaffian-five-shadow/work/response-seven-auxiliary.md):
  the simultaneous point-line nonvanishing open, in particular
  \(M_\ell P(p)\ne0\) for every incident flag.

The fixed-scheme scalar null-power classification in
[rank-nine-body.md](../20261028-pfaffian-response-nine/work/rank-nine-body.md),
Sections 3--4, was also reread. This continuation does not apply the
positive-label linear-annihilator argument to its curvilinear
triple-point annihilator.

## 4. What the present proofs add

The three main new arguments are separate and then combined.

1. [polarized-support.md](work/polarized-support.md) proves the exact
   low-rank Hankel support and endpoint strata, including nonreduced
   schemes and the exceptional full-rank \(h=5\) case.
2. [full-depth-one-system.md](work/full-depth-one-system.md) uses the
   previously unused first and second equations. It fixes the apparent
   free parameter in \(v\), fixes \(B_{FF}\) modulo
   \(u\wedge\ker M\), and proves \(h-1\) independent conditions
   in the same matrix's free complementary skew block when the sandwich
   is nonzero.
3. [transverse-incidence.md](work/transverse-incidence.md) counts every
   radical-intersection stratum, including the zero-sandwich locus, before
   varying the body coefficient plane. The full three-dimensional plane
   family is included. The radical is a function of the actual transverse
   matrix throughout.

## 5. Independent analytical checks

The primary researcher read the proofs and rederived the matrix blocks
from ordinary skew-matrix multiplication. Two collaborators independently
checked the complementary-block argument and the incidence counts.
The Hankel support proof was checked independently by the primary
researcher and the incidence author.

Particular checks were:

- the factors \(3/5\), \(3\epsilon/10\), \(3\epsilon/4\)
  and the transformed second-equation coefficients
  \(24,-15,6\epsilon,-8\);
- the zero last row of \(D_0^{\mathsf T}b^{\mathsf T}\), which
  supplies the endpoint equation omitted by a sandwich-only analysis;
- uniqueness of \(v\) before the transverse cross and complementary
  blocks vary; no affine \(v+tMu\) parameter is dropped;
- the full affine ambiguity \(u\wedge\ker M\) in \(B_{FF}\)
  and why its image is zero only after taking the stated output quotient;
- rank \(h-1\) of the skew map \(K\mapsto Kd\), including
  complex-isotropic coordinate vectors \(d\);
- radical dimensions one and two, all their intersections with the
  auxiliary support, and the zero-sandwich exceptional loci;
- the decomposable auxiliary extension, including nondegenerate
  transverse forms and the smaller radical family when the endpoint
  is outside the support but in support plus radical;
- the projective, rather than affine, coefficient dimensions and the
  three body-plane parameters;
- the absence of a unique cubic Hankel support scheme at \(h=5\).

No finite physical-parameter rank test, sampled determinant, independent
compound coefficient, or special-family failure is used as a proof.
The complete eta intersection and the higher corrected differential are
not removed by any result in this attempt.

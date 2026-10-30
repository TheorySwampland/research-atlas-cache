# Independent review of the block and incidence argument

Date: 2026-10-29. Status: independent algebraic review completed.

The author of [full-depth-one-system.md](full-depth-one-system.md)
independently checked the full proofs in
[transverse-incidence.md](transverse-incidence.md) and
[polarized-support.md](polarized-support.md). The root researcher
and the polarized-support author independently checked the block
calculation. No physical-parameter rank samples were used.

## 1. Block calculation checked in both directions

The review rederived the following from the original five equations,
retaining arbitrary skew blocks \(K_0,K_1,K\):

- The last equation forces \(B_{GG}=0\), then
  \(Q=MC/3+vu^{\mathsf T}\), including its zero last row.
- The penultimate equation gives
  \(N=MCM^{\mathsf T}=3Mu\wedge v\).
- The first equation gives
  \((S+3\epsilon I/4)Mu\wedge v=0\), with the indicated
  sign and coefficient. Since \(Mu\) and \(SMu\) are
  independent, this fixes \(v\) and \(b\) from \(M,C\).
- The transformed second equation has coefficients
  \(24,-15,6\epsilon,-8\), exactly as displayed in that note.
- The last \(GG\) block and second \(FF\) block leave precisely
  the affine ambiguity \(u\wedge\ker M\) in \(B_{FF}\).
- This entire ambiguity vanishes in the quotient of the second
  \(FG\) output by \(\mathbb C Mu\). Its linear dependence on
  the free block \(K\) then has rank \(h-1\) when \(N\ne0\).

The last point includes isotropic coordinate columns: for nonzero
\(d\), choose \(e\) with \(e^{\mathsf T}d=1\); then
\(K=we^{\mathsf T}-ew^{\mathsf T}\) realizes \(Kd=w\)
for every \(w\) with \(w^{\mathsf T}d=0\). No Euclidean
nonisotropy assumption is hidden in the rank claim.

## 2. Fixed-source incidence counts checked

For \(S_C=\operatorname{supp}C\), \(R=\ker M\),
\(D=R\cap S_C\), and \(j\) the rank of the inverse
symplectic form restricted to \(D\), the quotient rank is

\[
\operatorname{rank}\overline C=\dim S_C-2\dim D+j.
\]

The review checked each radical family before counting quotient
skew forms. In particular:

- Corank one and rank-four \(C\) require \(u\in S_C\).
  The radical lines have dimension two and the endpoint equation
  adds one independent scalar condition, giving codimension
  \(m-2\).
- Corank two and rank-six \(C\) require an isotropic radical
  plane in \(u^\perp\), disjoint from \(\mathbb Cu\).
  Its dimension is \(3+2=5\); two endpoint conditions give
  codimension \(2m-6\).
- For rank-four \(C\), \(\dim(R\cap S_C)=1\), and
  \(u\notin S_C\), the radical family
  \(R=\langle d,u-s\rangle\) has dimension \(3+2=5\).
  The two endpoint conditions are independent. No radical
  parameter is omitted.
- The nondegenerate and isotropic two-planes inside \(S_C\)
  are counted separately. The zero-sandwich branch has
  codimension \(2m-5\) or \(2m-4\), according as the endpoint
  lies in the support or outside it.

All quotient spaces in these counts have dimension at least four.
The displayed one or two linear zero-pairing conditions are
compatible with nondegenerate quotient forms, so the asserted
fiber dimensions are valid on the stated open strata.

## 3. Support dimensions and the smallest parameter

The binary apolar proof was checked directly: its coprime-form
argument proves the principal-ideal window in the precise degrees
used by the deficient middle Hankel matrix. Consequently the
rank-\(2r\) polarized coefficient stratum has projective dimension
\(2r-1\), and requiring its support to contain the endpoint
reduces that dimension by one.

The rank-four formulas include the double-point scheme at infinity.
The rank-six full Hankel matrix at \(h=5\) is explicitly retained
as a projective four-dimensional family; the proof does not assign
it a unique cubic support scheme. This is the only maximal-rank
exception needed in the displayed incidence tables.

## 4. The decomposable extension checked separately

Rank-two polarized bivectors form a projective one-dimensional
family. Its unique endpoint-containing member is
\(f_{h-1}\wedge f_h\), as can also be checked directly from
\(\mathcal P(E,Z)(u\wedge w)=Eu\wedge Zw\).

When \(N\ne0\), the nonendpoint family imposes two linear
conditions \(M(u,D_C)=0\), while the endpoint member costs
no coefficient-family parameter. Adding the free-block
codimension leaves respectively \(m-4\) and \(m-5\), after
the full three body-plane parameters are subtracted.

When \(N=0\), every radical position is included. In the
corank-two exceptional case \(u\notin D_C\) but
\(u\in D_C+R\), one has \(R\subset D_C+\mathbb Cu\).
The radical family is therefore an open part of
\(\operatorname{Gr}(2,3)\), of dimension two; its larger
codimension compensates for the endpoint condition becoming
automatic. The case \(R=D_C\) is separately counted.
Both endpoint-position strata ultimately leave the strictly
positive bound \(m-5\).

## 5. Uniform scope and remaining boundary

The uniform count varies the actual body \(\operatorname{SL}_2\)
element, with all three group parameters retained. At each such
element, the binary pencil is fixed before its third actual skew
matrix is varied. Its blocks \(M,T,K\) are free coordinates of
that same matrix. The dimension bounds therefore define proper
bad-net images; they do not treat the radical or compound
coefficients as independent data.

The resulting exclusion applies to every rank-two raw source with
a depth-one \(b=2\) projection of joint quadratic shadow five,
without a response-rank-seven assumption. For a projection whose
coefficient plane contains the rank-three body point, the inherited
rank-three-member theorem is applied to the **pure projected raw
source itself**. Thus no assumption about the rank of a coefficient
before projection is needed.

This result removes the response-seven case with that body
projection. It leaves larger shadows, greater depths, other labels,
scalar channels, and tensor coefficient ranks at least three. The
complete eta coefficient-span incidence and all higher corrected
terms remain separate first-wall obligations.

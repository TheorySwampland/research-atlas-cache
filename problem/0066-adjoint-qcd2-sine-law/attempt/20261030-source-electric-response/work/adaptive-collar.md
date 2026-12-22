# Adaptive collar width and an endpoint half-Casimir criterion

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30.

Status: a proved conditional reclosure theorem and an exact localization estimate for a smooth mass source. It weakens the endpoint moment required by a scale-selectable collar construction. It does **not** construct the canonical SU(4) endpoint representation, prove that its isotypic instrument is admissible, or prove a nonzero mass coefficient.

## Question and imported input

The reference unit has a normalized SU(4) matter cup on a punctured circle, a whole-circle current extension, and a matter extraction through a smooth collar. A physical reclosure also needs genuine compact endpoint generators and a bound on their electric cost. Its [source-index calculation](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/source-index-energy.md) proves that index, center charge, and normality alone do not control this cost. In particular, a fixed-width Wilson transport has cost

\[
\Delta E_E=\frac{g^2\ell}{2}C_2(R).
\tag{1}
\]

Its [punctured extraction](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/punctured-extraction.md) gives a smooth matter cost of order \(\ell^{-1}\). These are complementary estimates; that source explicitly leaves the physical gauge channel open.

This note asks what endpoint moment would suffice **if** the required physical construction can be made at a selectable width. The answer can be weaker than a bounded first Casimir moment. For a bulk tangent map the added total energy need only be subextensive. Moreover a compact-isotypic instrument can, when admissible, choose a different collar width in each branch.

All comparisons use the inherited local scalar convention. A source complement is retained until its lower bound is used. In particular none of the estimates below licenses discarding the complement energy.

## Dimensionless notation

Fix the rank and \(g>0\). Put

\[
x=gL,\qquad y=g\ell.
\]

Energy has the form \(g\) times a dimensionless quantity. A tangent family has excess energy \(o(gx)=o(g^2L)\). Let \(\mathcal R_L\) be the positive reference form from the imported stability argument. On the relevant source/input family suppose

\[
\operatorname{Tr}(\rho_L\mathcal R_L)\leq Cgx.
\tag{2}
\]

This is a first form-energy moment, not a bound on an arbitrary endpoint representation.

For a genuine endpoint type \(r\), let \(c_r\geq0\) be the sum of the Casimirs actually transported by the collar construction, with fixed rank-dependent factors absorbed into constants. Define

\[
z_r=\sqrt{1+c_r}.
\tag{3}
\]

The term 1 simply bounds the maximum collar width and includes a scalar reference contribution. Statistical dimension is not used in (3).

## Explicit construction hypothesis

The following three properties are hypotheses about a physical source construction. Neither finite index nor current branching implies them.

**Admissible instrument.** There is a normalized compact-isotypic instrument, with probabilities \(p_{L,r}\) and conditional source states \(\rho_{L,r}\). Its nonselective action preserves the protected core algebra, the intended center sector, and the source Ward expectation on that algebra. Its added source excess energy is \(o(gx)\). In particular any dependence of its projections on gauge coordinates and their electric derivatives has already been included in this assertion. Set

\[
\mathcal R_{L,r}=\operatorname{Tr}(\rho_{L,r}\mathcal R_L),
\qquad
\sum_r p_{L,r}\mathcal R_{L,r}\leq Cgx.
\tag{4}
\]

**Selectable physical collar.** For every type \(r\) and every \(0<y\leq\gamma\), where \(\gamma>0\) is fixed, there is a trace-preserving physical reclosure on a common target circle. It preserves the core outside the common maximum collar of width \(\gamma/g\), has the required Gauss law and center label, and satisfies

\[
q_{\rm out}[\rho_{L,r}]
\leq q_{\rm src}[\rho_{L,r}]
+ag/y+bgy(1+c_r)
+2\sqrt{\mathcal R_{L,r}\,bgy(1+c_r)}.
\tag{5}
\]

The constants are uniform in \(L,r,y\). A fixed finite number of collars is included in \(a,b\). The first term after the source energy is the smooth kinetic bound; the next is the transported electric square and scalar/local compensation; the final term retains the old-electric/new-electric cross term. For example it is exactly the term allowed by

\[
\|E+B\|^2-\|E\|^2
\leq2\|E\|\|B\|+\|B\|^2.
\]

This is an assumption on the **complete** reclosure form. Proving it only for a free kinetic term or for a Wilson multiplier does not prove it for a gauged cup. Any discarded source complement, seam normalization, changed local current, or mean-electric integration constant must first be accounted for in (5).

**Core locality.** The maps leave all gauge-covariant core field observables unchanged, with the desired source Ward action applied before reclosure. All outputs use the same circle and center convention. A formulation with a bounded length change can also be used after an explicit common-length sewing step, but that extra step is not silently presumed here.

These hypotheses are less than a fixed-cost reclosure theorem because (5) is allowed to depend on the actual endpoint type. They remain substantive hypotheses about the canonical source.

## The half-Casimir theorem

Define

\[
Z_L=\sum_rp_{L,r}\sqrt{1+c_r}.
\tag{6}
\]

Under (2)–(5), if

\[
\boxed{Z_L=o(gL),}
\tag{7}
\]

the representation-adapted choice

\[
y_r=\frac{\gamma}{z_r},
\qquad
\ell_r=\frac{\gamma}{g\sqrt{1+c_r}}
\tag{8}
\]

recloses a tangent family to a tangent family, retaining its center change and its bulk mass Ward expectation whenever the core locality hypothesis holds.

To prove the energy assertion, substitution into (5) gives, for a constant \(C_1\),

\[
q_{\rm out}[\rho_{L,r}]-q_{\rm src}[\rho_{L,r}]
\leq C_1gz_r+2\sqrt{b\gamma g\,z_r\mathcal R_{L,r}}.
\tag{9}
\]

The nonselective instrument produces a convex mixture, so Cauchy–Schwarz in the branch variable and (4) imply

\[
\begin{split}
\Delta q_L
&\leq C_1gZ_L
+2\sqrt{b\gamma gZ_L\sum_rp_{L,r}\mathcal R_{L,r}}\\
&\leq C_2g\left[Z_L+\sqrt{xZ_L}\right].
\end{split}
\tag{10}
\]

Consequently

\[
\frac{\Delta q_L}{g^2L}
\leq C_2\left[\frac{Z_L}{x}+\sqrt{\frac{Z_L}{x}}\right]
\longrightarrow0.
\tag{11}
\]

The cross term is essential to the stated estimate. Dropping it would give a better rate without a justification. The allowed instrument error is also \(o(gx)\), so it does not change the conclusion. If the source construction itself transfers only a subextensive energy error, that error can be included as well.

For countably many endpoint types, first take finite sums. Because the target shifted Hamiltonian is a nonnegative closed form, a normal convex mixture with finite averaged form moment lies in its trace form domain. The right side of (10) is finite whenever (4) and (6) are finite, and monotone convergence of that shifted form passes to the full mixture. No inverse probability or postselection factor appears.

The theorem preserves a specified core source observable under an instrument only when that instrument has the stated core-preservation property. A generic measurement of an endpoint label need not have it.

## What is weakened

A uniform first Casimir bound implies (7), but is stronger than necessary. A simpler sufficient condition without branchwise adaptation is

\[
\overline c_L:=\sum_rp_{L,r}c_r=o((gL)^2).
\tag{12}
\]

Choose a common width \(y=(1+\overline c_L)^{-1/2}\), truncated by a fixed maximum if necessary. Then (10) applies with \(Z_L\) replaced by \(\sqrt{1+\overline c_L}\). This proves the common-width version without measuring an additional label. Jensen gives

\[
Z_L\leq\sqrt{1+\overline c_L},
\]

so adaptive widths can be strictly better.

The distinction is already visible in the reference unit's explicit endpoint family. For SU(4), the neutral representations of highest weight \(q\theta=(q,0,q)\) have

\[
c_q=q(q+3),\qquad p_q=\frac{q^{-3}}{\sum_{j\geq1}j^{-3}}.
\]

Then

\[
\sum_qp_qc_q=\infty,
\qquad
\sum_qp_q\sqrt{1+c_q}<\infty.
\tag{13}
\]

Thus a fixed positive-width Wilson transport of that particular endpoint law has infinite electric energy, while the selectable-collar **budget** (9) is integrable. This does not make the fixed-length Wilson unitary finite-energy: (8) is a different construction. It also does not establish the hypotheses for this endpoint law inside the minimal SU(4) cup. The point of (13) is the strict distinction between the two moment conditions, not a new state of the gauge theory.

The threshold in (7) is natural for this energy budget. Pointwise minimization gives

\[
\inf_{y>0}\{a/y+by(1+c)\}=2\sqrt{ab}\sqrt{1+c}.
\tag{14}
\]

If this is all the available positive error budget, minimizing the average cannot improve its dependence on the half-Casimir moment. Equation (14) is **not** a lower bound on the true minimal gauge energy; cancellations or a different physical construction may do better.

## A finite-band mass localization lemma

The preceding energy estimate must be combined with a mass-source estimate before it becomes a tangent-map criterion. Here is an elementary operator estimate that keeps that step explicit.

Let \(B_Q=b_Q(D)\) on a circle, where \(D\) is a covariant one-dimensional Dirac momentum, \(0\leq b_Q\leq1\), and \(b_Q\) is a fixed smooth profile supported in \(|p|\leq2Q\). At fixed rank, uniformly in the unitary holonomy and spin shift,

\[
\operatorname{Tr}B_Q\leq C(QL+1),
\qquad
\operatorname{Tr}(P_JB_QP_J)\leq C(Q+L^{-1})|J|.
\tag{15}
\]

Here \(J\) is a collar union, \(P_J\) its one-particle spatial projection, and the trace includes the finite color multiplicity. In a constant-holonomy gauge these bounds follow by counting shifted momenta; unitary gauge conjugation preserves them. Put \(P_C=I-P_J\). Factorizing through \(B_Q^{1/2}\),

\[
\begin{split}
\|B_Q-P_CB_QP_C\|_1
&\leq\|P_JB_Q\|_1+\|P_CB_QP_J\|_1\\
&\leq2\sqrt{\operatorname{Tr}B_Q\operatorname{Tr}(P_JB_QP_J)}\\
&\leq C(Q+L^{-1})\sqrt{L|J|}.
\end{split}
\tag{16}
\]

The corresponding integrated left-right CAR bilinear has operator norm bounded by a fixed multiple of its one-particle trace norm. Therefore two states agreeing on the core CAR, and using the same covariant core kernel, satisfy

\[
\frac{|\omega_1(V_Q)-\omega_2(V_Q)|}{L}
\leq C(Q+L^{-1})\sqrt{|J|/L}.
\tag{17}
\]

This estimate is state-independent. It needs no estimate of the field energy inside an exceptionally narrow branch collar. A common maximum collar of fixed physical width has vanishing effect on each fixed-band mass density.

If the global holonomy changes during reclosure, agreement on core fields alone does not identify the full compressed kernel in (16). One can instead make the source local before taking the volume limit. At fixed \(Q\), its line convolution kernel is Schwartz. Multiply it by a smooth spatial cutoff supported at distances at most \(2R\). The discarded kernel and its derivatives have arbitrarily small Schwartz seminorms as \(R\to\infty\). Fourier inversion and the shifted momentum sum give

\[
L^{-1}\|B_Q-B_{Q,R}^{\rm loc}\|_1
\leq\varepsilon_Q(R)+o_L(1),
\qquad\varepsilon_Q(R)\longrightarrow0.
\tag{18}
\]

For completeness, for a Schwartz multiplier \(f\), shifted Riemann sums obey

\[
\frac1L\sum_{n\in\mathbb Z}
\left|f\left(\frac{2\pi n+\theta}{L}\right)\right|
\leq\frac1{2\pi}\int_{\mathbb R}|f(p)|\,dp
+\frac1L\int_{\mathbb R}|f'(p)|\,dp.
\]

Apply this to the Fourier transform of the discarded kernel. Its two displayed integrals tend to zero by the Schwartz-tail estimate. The same bound holds fiberwise in holonomy. For \(L>4R\), the retained kernel uses only parallel transports along intervals of length at most \(2R\), so it is an observable of the enlarged core, independent of the distant gluing data. The part meeting the enlarged collar can be bounded by (16) plus the error (18), with \(|J|\) replaced by \(|J|+4R\). Taking \(L\to\infty\) at fixed \(Q,R\), and then \(R\to\infty\), removes the global-kernel qualification in (17), provided the physical reclosure really preserves those local parallel transports.

Lastly use the reference unit's [physical tangent-source estimate](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-mass-source.md): after excess density tends to zero at fixed \(Q\), the error between the physical-band source and the renormalized tangent derivative tends to zero as \(Q\to\infty\), up to its common scalar. The order is

\[
L\to\infty\quad\text{at fixed }Q,R,
\qquad R\to\infty,
\qquad Q\to\infty.
\tag{19}
\]

No interchange with the original continuum limit is made. Arbitrarily small \(\ell_r\) in (8) are continuum lengths; no uniform statement at a fixed lattice spacing is asserted. If the collar map is built first with a cutoff, that cutoff must be removed for each fixed branch and width before invoking the closed-form mixture argument.

## Consequence for the open source problem

For the canonical SU(4) source, it would suffice to construct a genuine endpoint instrument and the complete selectable-width estimate (5), with

\[
\operatorname{Tr}\rho_L\sqrt{1+C_{\rm endpoint}}=o(gL).
\]

This is weaker than requiring a uniformly bounded \(\operatorname{Tr}\rho_L C_{\rm endpoint}\). It is not implied by the global Sugawara bound: \(C_2\leq8L_0\) and \(\langle L_0\rangle=O((gL)^2)\) only give an \(O(gL)\) half-Casimir bound, at the borderline rather than the needed little-o scale. The endpoint generator must also first be identified; an arbitrary compact charge cannot be substituted into Sugawara.

The accompanying source-current form theorem supplies a separate analytic prerequisite. Together these results specify a smaller and quantitative remaining task. They do not yet give a physical SU(4) charged tangent map or its sine-law mass selection.

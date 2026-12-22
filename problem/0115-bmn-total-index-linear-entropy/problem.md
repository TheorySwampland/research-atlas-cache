# 115. All-vacuum BMN matrix-model index entropy at quadratic charge

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-115) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bmn-total-index-admission-audit-2026-10-26.md)

Stable problem ID: 115. Formulated, audited and admitted 2026-10-26. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

This concerns BMN **matrix quantum mechanics**, with all fuzzy-sphere vacua included. The current target is a linear-in-rank entropy law after cancellations, superseding the positive quadratic-growth candidate in the [October 17 survey](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/chi-ming-chang-conjecture-survey-2026-10-17.md). It is distinct from the classical BMN subsector of four-dimensional SYM in [#84](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/84-n4-sym-classical-bmn-onset.md).

## Exact index and conventions

Use gauge group \(U(N)\), including its decoupled center-of-mass multiplet, and the supercharge \(\mathcal Q=Q^4_-\). Keep the BMN mass \(\mu>0\) and a finite positive dimensionless coupling fixed as \(N\) varies; no BFSS endpoint or free-theory unsigned count enters. Write \(\mathcal D=\{\mathcal Q,\mathcal Q^\dagger\}/2\), and
\[
q_a=M^{12}+M^{2a+2,2a+3},\qquad
j=2(q_1+q_2+q_3).
\]
The equal-fugacity protected trace has weight \((-1)^F t^j\), with \(t^2=e^{-\Delta_1}=e^{-\Delta_2}=e^{-\Delta_3}\). Equivalently it is the gauge-singlet trace of \((-1)^F e^{-\beta\mathcal D}t^j\). For the proposition, fix its coefficients by the following explicit sector formula, using [Chang–Duary–Liu, 2605.25560v3, Eqs. (2.8), (2.12)–(2.14), (3.1)–(3.3)](https://arxiv.org/html/2605.25560v3#S2.SS3).

Let \(\mathcal P_N\) consist of the tuples
\[
\lambda=((d_1,n_1),\ldots,(d_K,n_K)),\qquad
1\le d_1<\cdots<d_K,\quad n_a\ge1,\quad
\sum_{a=1}^K n_a d_a=N.
\]
Thus each partition-labelled vacuum is counted once, with no ordering multiplicity. For every integer \(r\ge1\), put
\[
f^{(r)}_{ab}(t)=\delta_{ab}
+(1-t^{2r})^3
\sum_{\ell=|d_a-d_b|/2}^{(d_a+d_b)/2-1}
(-1)^{2\ell r+1}t^{6\ell r},
\]
where the spin sum advances in steps of one. Define
\[
\begin{aligned}
\mathcal I_\lambda(t)
&=\int_{\prod_a U(n_a)}\prod_a dU_a\,
\exp\!\left[
\sum_{r\ge1}\frac1r\sum_{a,b=1}^K
f^{(r)}_{ab}(t)\operatorname{Tr}U_a^{-r}\operatorname{Tr}U_b^r
\right],\\
\mathcal I_N^{\rm tot}(t)
&=\sum_{\lambda\in\mathcal P_N}\mathcal I_\lambda(t)
=\sum_{j\ge0}d_N(j)t^j.
\end{aligned}
\]
Each Haar measure has total mass one. Expand formally at \(t=0\) before coefficientwise integration; the constant term of every \(f^{(r)}_{ab}\) vanishes, so each coefficient requires finitely many terms. In particular \(d_N(0)=p(N)\), the number of integer partitions of \(N\). This matrix-integral definition does not assume any gravity/product identity.

**The sign depends on \(r\).** For half-integral \(\ell\), replacing the full kernel by \(f^{(1)}_{ab}(t^r)\) gives a different answer. The formula above uses the revised v3 convention. Also, no center-of-mass factor is divided out: the \(SU(N)\) index would instead be \(\mathcal I_N^{\rm tot}(t)/\mathcal I_1(t)\), where
\[
\mathcal I_1(t)=\frac{(1+t^2)^3}{1-t^6}.
\]

The integers \(d_N(j)\) are already signed and already summed over **all** vacua. Neither an absolute sum of sector coefficients nor a choice of the largest sector defines them. Equal fugacities also sum over the three index-charge labels at fixed \(j\); this is not a three-charge microcanonical degeneracy.

## Specified entropy statement

Use \(\kappa=j/(2N^2)\), so the frequently sampled \(j\simeq N^2\) is \(\kappa=1/2\). For \(\kappa>0\) and \(0<\epsilon<\kappa/2\), define
\[
W_{N,\epsilon}(\kappa)=
\{j\in\mathbb Z_{\ge0}:|j/(2N^2)-\kappa|<\epsilon\},\qquad
L_{N,\epsilon}(\kappa)=\frac1N
\log\!\left(1+\sum_{j\in W_{N,\epsilon}(\kappa)}|d_N(j)|\right).
\]
The logarithm is natural. All positive integer ranks are retained. At fixed \(\epsilon\), take \(N\to\infty\) first, then \(\epsilon\downarrow0\). This avoids a choice of an even-charge subsequence or a special treatment of zero coefficients. The absolute value is taken after the sector sum but before the charge-window sum. A window contains \(O(N^2)\) lattice points, so its sum and its largest coefficient have the same exponential rate on the \(N\) scale.

Fix the comparison function independently of the matrix integrals:
\[
C=\frac83,\qquad
A(q)=\sum_{r\ge1}\frac{q^r}{r^2(1-q^r)},\qquad
B(q)=qA'(q),\qquad 0<q<1,
\]
\[
s_{\rm lin}(\kappa)
=\inf_{0<q<1}\left[-\log q+2\sqrt{C\kappa A(q)}\right].
\]
Equivalently, the unique \(q_\kappa\in(0,1)\) with
\[
\kappa=\frac{A(q_\kappa)}{C B(q_\kappa)^2}
\]
gives
\[
s_{\rm lin}(\kappa)=-\log q_\kappa+
\frac{2A(q_\kappa)}{B(q_\kappa)}.
\]
Determine whether, **for every fixed \(\kappa>0\)**,
\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}L_{N,\epsilon}(\kappa)
=\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}L_{N,\epsilon}(\kappa)
=s_{\rm lin}(\kappa).}
\]
An affirmative answer establishes the predicted positive, finite linear entropy rate, and hence vanishing entropy density on the \(N^2\) scale in the same local-window sense. A different linear rate, zero linear rate, faster growth, or unequal limiting envelopes at one fixed \(\kappa\) refutes the statement. Finite-rank deviations alone do not.

**Scope: candidate formalization / equal-fugacity entropy subproblem.** The local envelope is an atlas prescription, weaker than a coefficient-by-coefficient asymptotic. The rate is the current conditional prediction of [Komatsu–Lee–Patel, 2609.13386v2, Eqs. (138)–(140)](https://arxiv.org/html/2609.13386v2#S6.SS1.SSS2), with their rank \(m=N\) and charge \(Q=j/2\). The proposition does not assume their proposed grand-canonical identification, and does not require proving its full all-charge identity. It neither predicts positive \(N^2\) index entropy nor asserts the absence of exponentially many unsigned BPS states.

## Formulation and source-status audits

**Precision A.** The matrix model, gauge group, rank family, sector multiplicities, kernel signs, expansion, charge normalization, signed coefficients, comparison function, density domain and order of limits are fixed.

**Well-posedness: PASS for the specified candidate formulation.** The finite coefficients exist independently of the conjectured asymptotics. The comparison function also has no hidden saddle choice. To see uniqueness, write \(D=q\partial_q\). Positive coefficients of \(A\) give \((DA)^2\le A D^2A\), hence
\[
D\log\frac{A}{CB^2}=\frac BA-2\frac{DB}{B}<0.
\]
The ratio tends to infinity at \(q\downarrow0\) and to zero at \(q\uparrow1\) (use \(A\le B\) and \(B\to\infty\)). The variational objective diverges at both endpoints and is positive. These are elementary properties of the comparison function, not a derivation of the BMN entropy law.

**Existing baseline, checked 2026-10-26.** The original [Chang, 2404.18442v2, §2.4](https://arxiv.org/html/2404.18442v2#S2.SS4) studies a quadratic-entropy saddle in the trivial vacuum; that calculation does not control the complete signed sum. [Chang–Duary–Liu v3, §§5 and 7](https://arxiv.org/html/2605.25560v3#S5) reports all-vacuum computations through \(N=9\), emphasizes cancellations, and withdraws the earlier optimistic total-growth reading. These finite data do not settle the large-rank limit.

Komatsu–Lee–Patel already supplies an analytic linear-growth prediction. Its [§6.1, Eq. (124)](https://arxiv.org/html/2609.13386v2#S6.SS1) explicitly assumes that the gravity–ABJM index matching extends to the required triple-scaling limit. Equation (134) then gives a compact generating function; Eq. (140) gives the rate used here. Appendix A.1 reports direct checks. Their coefficientwise BMN–ABJM relation in §4 does not by itself discharge the gravity matching assumption. The remaining task is to justify the displayed entropy law for the independently defined full sector sum, with its specified coefficient limits; it is not first discovery of the proposed rate.

**Open status: Status uncertain.** A bounded primary-source search through 2026-10-26 found no unconditional theorem for this exact integral/window proposition and no counterexample. There is substantial existing conditional analytic work, so the entry is not described as an untouched open conjecture. Conversely, the explicit matching assumption prevents recording a full-scope unconditional resolution claim as if it had been supplied. The [admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bmn-total-index-admission-audit-2026-10-26.md) preserves the source update and the limits of this assessment.

## Current significance

**Pure theoretical physics: Tier 2, lower.** A complete affirmative result would establish, directly for the full matrix-model index, how cancellations reduce the protected entropy from the quadratic scale suggested by individual sectors to a specified linear rate. It would settle the information carried by this observable in a Matrix Theory setting. The conditional prediction is already baseline; no credit is assigned for discovering it anew, constructing a black hole, determining unsigned degeneracies, selecting a dominant vacuum, or establishing the full triality.

**Mathematics: Tier 3, upper.** The statement gives a large-rank coefficient law at every fixed positive charge density for a specified family of signed unitary-matrix integrals summed over partitions. Its mathematical increment is exact cancellation and coefficient control for this family. Uniform convergence in the density, a full grand-canonical product identity, multivariable refinement or general asymptotic method would be additional content and is not pre-credited.

**Plausible ranges and confidence:** physics Tier 3 upper–Tier 2 lower, medium; mathematics Tier 3 upper–Tier 2 lower, medium. No †: the statement is fixed. No ‡: the source's conditional prediction is credited as a prediction, without adopting its unresolved matching hypothesis as established knowledge.

**Negative answers.** A changed linear coefficient is a focused Tier 3 result. Demonstrating restored quadratic growth, or a broad failure of the proposed total-index matching, could merit Tier 2 physics significance according to what is actually proved. Failure of this smoothed limit alone would not refute Matrix Theory, prove unsigned black-hole entropy, or identify which step of the proposed product derivation fails.

**Cross-field contribution.** The concrete bridge is between the signed supersymmetric trace and coefficient asymptotics of partition sums of gauge-projection integrals. The physical interpretation does not replace the mathematical cancellation estimate.

## First research steps

1. Audit or derive the all-rank identity between the direct sector sum and the proposed product in Eq. (134), using the corrected Adams signs. Alternatively, establish the required coefficient asymptotics directly; the product is a sufficient route, not a premise.
2. Control coefficient extraction at fixed \(\kappa>0\), including the moving charge saddle and uniformity across the prescribed shrinking windows. The dilute approximation \(\kappa\gg1\) is not the statement for every fixed density.
3. Use increasing-rank exact data to test the linear rate and compare signed total coefficients with absolute sector sums. Such tests guide the proof but cannot replace it.

The [admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bmn-total-index-admission-audit-2026-10-26.md#proposed-product-and-its-logical-role) gives the comparison product and an elementary bound that already excludes quadratic entropy **conditional on that identity**. The principal unresolved link is the exact direct-sector identification or an alternative direct proof.

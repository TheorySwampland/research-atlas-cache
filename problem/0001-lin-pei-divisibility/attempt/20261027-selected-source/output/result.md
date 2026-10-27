# Selected-source continuation result

Research date: 2026-10-27. This attempt continues the read-only source unit at commit `adaae4f7dae63e75d0921576afbdae399a83a47b`. It integrates the nineteen notes left by the interrupted forty-sixth batch and adds three derivations and an exact certificate protocol. The [source review](../input/source-review.md) identifies the inherited statements and their scope.

**The universal Lin–Pei proposition remains unresolved.** The new result is a more precise arithmetic interface and two complementary source constructions. No proof for the complete specified VOA class and no counterexample satisfying all hypotheses have been obtained.

## Objective and unchanged arithmetic target

For every strongly rational holomorphic complex VOA of central charge \(c=24n\), the target is

\[
\frac{24}{\gcd(24,2n)}\mid\dim V_n
\quad\Longleftrightarrow\quad
\boxed{12\mid n\dim V_n.}
\tag{1}
\]

No VOA unitarity, integral TMF lift, or Stolz–Teichner correspondence is assumed. The precise original conjecture is [Lin–Pei, v2, Conjecture 1](https://arxiv.org/html/2112.10724v2); this attempt uses the strongly rational scope fixed in the repository's [problem statement](../../../problem.md).

The source's inherited character reduction is \(Z_V=P_V(j)\), \(P_V\in\mathbb Z[j]\), and \(\dim V_n\equiv P_V(0)\pmod{24}\). Its remaining prime conditions are:

| Condition on \(n\) | Required arithmetic |
| --- | --- |
| \(3\nmid n\) | \(3\mid P_V(0)\) |
| \(n\) odd | \(4\mid P_V(0)\) |
| \(n\equiv2\pmod4\) | \(2\mid P_V(0)\) |

Conditions at two and three combine when applicable. The cases \(12\mid n\) are tautological. The inherited obstruction is not a lack of finite complex state identities: it is the original normalization of the complete source, including the two inverse-Gram inputs and every retained correction/source row.

## Exact criterion for the specified source

The principal new theorem is proved in [Selected-source localization](../work/selected-source-localization.md). Let \(R\) be a DVR with uniformizer \(\pi\), and supply one genuine finite whole-series presentation

\[
B=R[t,D(t)^{-1}],\quad D(0)\in R^\times,
\qquad C:B^m\to B^r,\qquad h\in B^r.
\]

The rows include the complete actual state and original source tuple. Torsion source records have their explicit original modulus columns; exact free source rows have none. Let

\[
I_h=\{f\in B:fh\in\operatorname{im}C\},\qquad
\mathfrak m=(\pi,t)B.
\]

For every proposed original exponent \(a\ge0\),

\[
\boxed{
\begin{aligned}
\exists w\in R[[t]]^m:\ Cw=\pi^a h
&\Longleftrightarrow (I_h:\pi^a)\not\subseteq\mathfrak m\\
&\Longleftrightarrow
\exists u\in B^m,\ g\in B:\
Cu=g\pi^a h,\quad g(0)\in R^\times.
\end{aligned}}
\tag{2}
\]

The finite witness is \(w=u/g\). In particular, a positive certificate controls every Taylor coefficient without a further scalar denominator.

For necessity, a formal solution gives \(\pi^a[h]\in t^N\operatorname{coker}(C)_{\mathfrak m}\) for every \(N\). The local cokernel is finite over the Noetherian local ring \(B_{\mathfrak m}\). [Krull intersection](https://stacks.math.columbia.edu/tag/00IP) makes the intersection zero. Localization then provides the finite denominator \(g\). The proof does not require \(R\) itself to be complete.

This sharpens the source's whole-carrier unit-minor test. A unit maximal minor makes every target admissible, but (2) asks only about the prescribed complete \(h\). For example,

\[
C=\begin{pmatrix}\pi+t&0\\0&\pi^2\end{pmatrix},
\qquad h=\binom{\pi+t}{\pi^2}
\]

has the integral witness \((1,1)^T\), although its determinant is not a unit at \((\pi,t)\). This finite algebraic example is not asserted to be realized by a VOA; it proves why failure of the stronger matrix condition cannot reject a selected source.

### Exact conductor and obstruction

The least uniform clearing is

\[
\boxed{\kappa(C,h)=\min\{a\ge0:(I_h:\pi^a)\not\subseteq\mathfrak m\}.}
\tag{3}
\]

It is infinite precisely when \(I_h:\pi^\infty\subseteq\mathfrak m\). The colon chain stabilizes by Noetherianity, so a complete annihilator computation, a stable colon equality, and the inclusion in \(\mathfrak m\) give a finite algebraic negative certificate. Partial lists of syzygies are insufficient for that conclusion.

For the **same fixed presentation**, the finite-jet minimum \(\kappa_N\) satisfies

\[
\kappa(C,h)=\sup_N\kappa_N.
\tag{4}
\]

The bound must be uniform; separate solvability with growing costs does not suffice. For \(C=\pi+t\), \(h=1\), the exact values are \(\kappa_N=N\) and \(\kappa=\infty\). Both the upper witness and an independent modular lower detector are given in the [certificate protocol](../work/certificate-protocol.md).

If \(h_{\rm orig}=\pi^{-b}h_0\), the original assertion is checked with

\[
\boxed{(\pi^b C)u=g\pi^a h_0.}
\tag{5}
\]

The entire equation, including every source-modulus column, is scaled. Scaling only the target changes the question. A finite flat ramified extension of the fixed presentation multiplies the exact exponent by its ramification index; changing the actual model is a separate operation requiring its own source comparison.

## Complete primary-pair column generation

The [primary-column theorem](../work/primary-column-generation.md) supplies an exhaustive nonconformal source mechanism at the level of the characteristic-zero field. Write

\[
\mathcal N=DV+\sum_{k\ge3}L_{-k}V,
\qquad \mathcal Q=V/\mathcal N,
\qquad x=L_{-2},\quad \deg x=2.
\]

Using the inherited Virasoro PBW decomposition, with primary spaces \(\mathcal P_r\),

\[
\mathcal Q\simeq\bigoplus_{r\ge0}K[x]\otimes\mathcal P_r.
\]

Let \(\mathfrak r_{p,q,m}(a,b)=\langle a_{(-m)}b\rangle\), for actual primaries \(a\in\mathcal P_p\), \(b\in\mathcal P_q\), \(m\ge2\). The new equality is

\[
\boxed{
V/C_2(V)\simeq
\frac{\bigoplus_{r\ge0}K[x]\otimes\mathcal P_r}
{\sum_{p,q>0,\ m\ge2}K[x]\,
\mathfrak r_{p,q,m}(\mathcal P_p,\mathcal P_q)}.
}
\tag{6}
\]

The interrupted notes had constructed these full coupled columns. The new proof shows that descendant input pairs add no further generators. It follows from an explicit iterate recurrence, translation and skew symmetry, by induction on the two inputs' total descendant level. A useful specialization, when \(b\) is primary of weight \(q\), is

\[
\langle(L_{-2}u)_{(-m)}b\rangle
=x\langle u_{(-m)}b\rangle
+(q-m-1)\langle u_{(-m-2)}b\rangle.
\tag{7}
\]

For a fixed output weight \(H\), the complete finite list consists of

\[
x^\ell\mathfrak r_{p,q,m}(a,b),
\qquad p+q+m-1+2\ell=H.
\tag{8}
\]

Thus an exact finite coupled matrix \(A_H\) tests membership in the complex \(C_2\) source. This does not require OPE reflection positivity.

The arithmetic qualifications are essential to the interface. Ordinary integral \((-2)\)-source membership uses

\[
a_{(-m)}b=\frac{1}{(m-1)!}(D^{m-2}a)_{(-2)}b.
\]

The factorial, discarded derivative witnesses, primary projector, PBW Gram and Schur costs may all be nonunits. Their original labels and torsion remain in any matrix to which (2) is applied. The stress variable \(x\), which changes physical weight, is distinct from the external formal parameter \(t\). Separate finite matrices \(A_H\) do not establish one finite matrix controlling every physical weight.

## Optimal finite charged-return lattice

The [charged-return theorem](../work/charged-return-lattice.md) replaces separate one-way denominator bounds by the exact bound for returning compositions. Fix the original finite source lattice \(M_1\), an intermediate reference lattice \(M_2\), and actual finite maps

\[
U_i:E_1\to E_2,\qquad V_j:E_2\to E_1.
\]

The \(V_j\) already contain exactly one original dual clearing \(c\). For a supplied integral neutral action algebra \(\mathcal A_2\), with an \(R\)-basis \(a_\ell\), set

\[
L_2=\sum_{\ell,i}a_\ell U_iM_1,
\qquad d=\max_{j,\ell,i}\{-v_{\min}(V_ja_\ell U_i)\}.
\]

With signed edge exponents,

\[
\boxed{
\min_{\substack{N_2\ \mathrm{as\ below}\\a,b\in\mathbb Z}}(a+b)=d,
\quad
U_iM_1\subseteq\pi^{-a}N_2,
\quad V_jN_2\subseteq\pi^{-b}M_1,
}
\tag{9}
\]

where \(N_2\) is any full \(\mathcal A_2\)-stable lattice. An explicit minimizer is

\[
N_2=L_2+\pi^kM_2
\]

for sufficiently large \(k\). If costs are required to be nonnegative, the exact minimum is \(\max(0,d)\). When all compositions vanish, the signed infimum is \(-\infty\), the nonnegative minimum is zero, and the corresponding alternating return vanishes.

For the inherited four-field vacuum compiler, \(\mathcal A_2=RI\) suffices. It retains every compatible intermediate grade through the actual window \(22h+1\). The result is

\[
\boxed{c^2\ell_0(F_h-X_h)\in\pi^{-2d}R.}
\tag{10}
\]

This can improve the old \(d_++d_-\) bound strictly: a pair of mutually inverse shear matrices has arbitrarily poor separate costs and returned cost zero. The example distinguishes the criteria without asserting a VOA realization.

The theorem optimizes the intermediate lattice while keeping the original input lattice, vacuum and two dual factors. It does not prove \(d\le0\) uniformly as the auxiliary parameter grows. It also does not identify this primitive vacuum return with the complete physical-square, secondary and exterior tuple.

## Integration and verification

The inherited multiple-slot endpoint recursion is now included in the continuation record: every retained endpoint returns to one seed state plus a finite physical higher-circle witness, with weight bound \(12h-2n\). This closes a residual decomposition left open in the forty-fifth-batch summary, but the returned seed relation and canonical normalization remain unproved. The inherited dyadic energy bound improves to \(\Delta_N+v_\pi(\lfloor N/4\rfloor!)\); it is still a state bound rather than the missing integral labelled-circle comparison.

All nineteen interrupted notes are accounted for in [Source review](../input/source-review.md), with no change to the source repository. Results with restricted scope remain restricted; in particular, exact-depth ternary costs, source transgression, and nonvacuum annular repair are not declared resolved.

The standalone [verifier](../script/check-certificate.py) passed 42 exact finite certificates and rejected four intentionally invalid certificates. Its [result](certificate-check.json) distinguishes all-order witnesses, finite jet witnesses, finite jet obstructions and local-root obstructions. The code uses only standard-library rational arithmetic. The derivations of (2), (6) and (9) are written proofs; the arithmetic examples are verification aids and are not substitutes for those proofs.

## Remaining step

The useful next task is concrete: assemble a finite whole-series presentation for the **complete** original charged or ternary source, using the actual primary-pair columns and literal relation witnesses, then compute its selected annihilator or exhibit one identity (2) at the required original scalar. A failed whole-carrier unit minor should no longer terminate that search.

The fixed-window charged return table gives a second finite entry point: compute the actual two-step returned matrices before estimating their valuations, and use the explicit optimal carrier to remove losses caused only by the intermediate lattice. A further source identity or correlated cancellation is still required for the full first/secondary trace.

The present results reduce unnecessary arithmetic demands and give finite positive and negative certificates once the relevant carrier is supplied. They do not supply the universal carrier, its prime-specific vanishing, or a complete passage from the retained source identity to (1). These are the remaining mathematical limitations of this batch.

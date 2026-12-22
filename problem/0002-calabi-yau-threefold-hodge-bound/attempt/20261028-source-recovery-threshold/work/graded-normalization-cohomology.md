# Cohomology of the first moving polarization and the exact normalization gap

Date: 2026-10-29 UTC. Continuation of the actual source-recovery attempt.

## 1. Scope and notation

Work in the actual nonfibred minimum-selector sector of the current attempt, with all adopted-input and inherited-proof qualifications in `work/assumption-audit.md`. On the smooth strict CY source let

\[
H\text{ be integral nef-big},\qquad V=H^3=\mu_{\rm mov}(X).
\]

Resolve the complete degree-one base ideal on a smooth projective model:

\[
p:Z\longrightarrow X,\qquad P=p^*H=M+F.
\]

Here \(M\) is generated and big, the first complete map is birational, and \(F\ge0\) is exceptional over the smooth source. Use the source CY volume form to choose \(K_Z\ge0\), also exceptional. Put

\[
d=M^3,\quad \Delta=V-d,\quad \eta=K_ZM^2,
\]

and distinguish the three spaces

\[
B_n=H^0(Z,nM)\subset C_n=H^0(Z,K_Z+nM)\subset R_n=H^0(X,nH).
\]

The first inclusion is multiplication by the chosen volume form; the second is the source adjoint/multiplier-ideal inclusion. Define

\[
\varepsilon_n=\dim(R_n/B_n),\qquad
\delta_n=\dim(R_n/C_n),\qquad e_n=\dim(C_n/B_n).
\]

The audited `uniform-residual-adjoint-recovery.md` establishes

\[
\delta_1=0,\quad
\delta_n=\frac{n^3-n}{6}\Delta-\frac{n^2-n}{4}\eta,
\quad 0\le\eta\le2\Delta,\quad\eta\in2\mathbf Z.
\tag{1.1}
\]

Completeness also gives \(B_1=R_1\). The new assertions below only require these facts, the absence of a source fixed divisor, and the strict CY cohomology. They do not require freeness of \(|H|\), rational singularities of the normalized first image, or the later free-double refinement.

## 2. The canonical fixed part on a general moving surface

Take a general smooth \(S\in|M|\). It is connected: from the divisor sequence and nef-big vanishing,

\[
H^1(Z,-M)=H^2(Z,K_Z+M)^*=0.
\]

It is therefore integral. Set

\[
L=M|_S,\qquad E=K_Z|_S\ge0.
\]

The divisor \(L\) is generated and big, with \(L^2=d>0\), and adjunction gives \(K_S=L+E\). Since \(Z\) is birational to the strict CY source,

\[
h^0(K_Z)=1,\qquad h^1(K_Z)=h^2(\mathcal O_Z)=0,
\qquad h^1(\mathcal O_Z)=0.
\]

Both restriction maps, from \(M\) and from \(K_Z+M\), are surjective on global sections. Their kernels have dimension one. Equation (1.1) in degree one implies that multiplication by the source volume form identifies the entire two spaces upstairs, so on the surface

\[
\boxed{H^0(S,K_S)=s_E H^0(S,L),\qquad
p_g(S)=h^0(Z,M)-1.}
\tag{2.1}
\]

In particular, \(E\) is exactly the fixed divisor of the canonical system of \(S\); the residual \(|L|\) is generated. The same restriction sequence and vanishing give \(q(S)=0\).

Two elementary consequences of (2.1) are

\[
\boxed{h^0(S,E)=1,\qquad
h^0(S,E-jL)=0\quad(j\ge1).}
\tag{2.2}
\]

Here is a proof that does not require an unproved multiplication-rank assumption. A nonconstant rational function cannot preserve a nonzero finite-dimensional complex subspace of the function field: Cayley--Hamilton for its multiplication operator would make that rational function algebraic over \(\mathbf C\), hence constant. If \(t\in H^0(E)\), equation (2.1) says that \(t/s_E\) preserves the section space of \(L\), after a rational trivialization. Thus \(t\) is proportional to \(s_E\).

For the second assertion, suppose \(E-jL\) had a nonzero section. Multiplication by it would inject \(H^0((j+1)L)\) into \(H^0(K_S)\). But \(h^0((j+1)L)>h^0(L)\): choose independent sections \(a,b\) of \(L\), use the subspaces \(a^jH^0(L)\) and \(a^{j-1}bH^0(L)\), and apply the same finite-dimensional argument to \(b/a\). This contradicts (2.1).

By surface duality, (2.2) yields

\[
h^2(S,L)=1,\qquad h^2(S,nL)=0\quad(n\ge2).
\tag{2.3}
\]

## 3. Positive moving multiples have no second or third cohomology

For every \(n>0\),

\[
K_Z-nM=-nP+(K_Z+nF).
\]

The parenthesized divisor is effective and exceptional over the smooth source, so its direct image is \(\mathcal O_X\). Consequently

\[
h^3(Z,nM)=h^0(Z,K_Z-nM)=h^0(X,-nH)=0.
\tag{3.1}
\]

In the sequence

\[
0\longrightarrow\mathcal O_Z\longrightarrow
\mathcal O_Z(M)\longrightarrow\mathcal O_S(L)
\longrightarrow0,
\]

we have \(H^2(\mathcal O_Z)=0\), \(h^2(S,L)=1\), \(h^3(\mathcal O_Z)=1\), and \(H^3(Z,M)=0\). Thus the map \(H^2(S,L)\to H^3(\mathcal O_Z)\) is an isomorphism and \(H^2(Z,M)=0\). Induction in

\[
0\longrightarrow\mathcal O_Z((n-1)M)\longrightarrow
\mathcal O_Z(nM)\longrightarrow\mathcal O_S(nL)
\longrightarrow0
\]

using (2.3) proves the new uniform vanishing

\[
\boxed{H^2(Z,nM)=H^3(Z,nM)=0\quad\text{for every }n\ge1.}
\tag{3.2}
\]

This is not Kawamata--Viehweg vanishing for \(nM\). The latter theorem applies to \(K_Z+nM\). The nonzero possible first cohomology in (3.2) is essential below.

## 4. Exact normalized-ring defect, including the first-cohomology term

Riemann--Roch, with \(\chi(\mathcal O_Z)=0\), gives

\[
\chi(K_Z+nM)-\chi(nM)=\frac{n^2}{2}\eta.
\]

Nef-big vanishing computes \(h^0(K_Z+nM)\), while (3.2) gives
\(h^0(nM)=\chi(nM)+h^1(nM)\). Hence

\[
\boxed{e_n=\frac{n^2}{2}\eta-h^1(Z,nM).}
\tag{4.1}
\]

Adding the already known exact adjoint gap (1.1) proves

\[
\boxed{
\varepsilon_n=
\frac{n^3-n}{6}\Delta+
\frac{n^2+n}{4}\eta-h^1(Z,nM)
\qquad(n\ge1).
}
\tag{4.2}
\]

In particular,

\[
\boxed{h^1(Z,M)=\eta/2,\qquad
\varepsilon_2=\Delta+3\eta/2-h^1(Z,2M).}
\tag{4.3}
\]

Since \(e_n\ge0\), all the following inequalities are exact consequences:

\[
0\le h^1(Z,nM)\le\frac{n^2}{2}\eta,
\tag{4.4}
\]

\[
\delta_n\le\varepsilon_n\le
\frac{n^3-n}{6}\Delta+
\frac{n^2+n}{4}\eta,
\tag{4.5}
\]

and especially

\[
\boxed{
\Delta-\eta/2\le\varepsilon_2
\le\Delta+3\eta/2\le4\Delta.
}
\tag{4.6}
\]

The upper bound is useful as a geometric defect comparison. On inserting \(\Delta<26V^{3/4}\), it gives \(\varepsilon_2<104V^{3/4}\), which is numerically weaker than the independently established actual jet-ring bound \(\varepsilon_2<\tfrac{128}{3}V^{3/4}\). It should not be advertised as an improvement of that numerical constant.

### A concrete exact sequence for the intermediate gap

If \(K_Z\ne0\), view its chosen effective representative as a Cartier subscheme. The divisor exact sequence, (3.2), and nef-big vanishing give

\[
0\longrightarrow B_n\longrightarrow C_n
\longrightarrow
H^0\!\left(K_Z,(K_Z+nM)|_{K_Z}\right)
\longrightarrow H^1(Z,nM)\longrightarrow0,
\tag{4.7}
\]

and

\[
H^i\!\left(K_Z,(K_Z+nM)|_{K_Z}\right)=0\ (i>0),
\qquad
h^0\!\left(K_Z,(K_Z+nM)|_{K_Z}\right)=\frac{n^2}{2}\eta.
\tag{4.8}
\]

If \(K_Z=0\), the middle supported term is zero and the same assertions hold with that convention. This explains precisely why \(\delta_2=0\) is not the quadratic normalization equality: the intermediate contribution is

\[
\varepsilon_2-\delta_2=2\eta-h^1(Z,2M).
\]

In particular, silently imposing \(H^1(Z,nM)=0\) in every positive degree would already force \(\eta=0\) by degree one. Such vanishing is not available in the nonfree branch.

## 5. The saturated adjoint branch

The [local equality-branch analysis](curvilinear-adjoint-equality.md) uses the inherited normal-member/free-double result for the actual minimum selector. It identifies

\[
\eta=2\Delta
\quad\Longleftrightarrow\quad
\mathcal J(\mathfrak b_H^2)=\mathcal O_X
\quad\Longleftrightarrow\quad
\operatorname{lct}(\mathfrak b_H)>2.
\]

Under its separately checked hypotheses, the nonempty base is finite curvilinear, with completed local ideals \((x,y,z^{k_x})\) and \(\Delta=\sum k_x\). No existence claim for such actual minimum CYs is made here. In this numerical branch, (4.2) simplifies to

\[
\boxed{
\delta_n=\Delta\binom n3,
\qquad
\varepsilon_n=\Delta\binom{n+2}{3}-h^1(Z,nM),
}
\tag{5.1}
\]

so

\[
h^1(Z,M)=\Delta,
\qquad
\varepsilon_2=4\Delta-h^1(Z,2M).
\tag{5.2}
\]

The local ideal \((x,y,z^k)\) has integrally closed powers and
\(\operatorname{length}(\mathcal O/I^n)=k\binom{n+2}{3}\). Formula (5.1) retains the global superabundance term; it does **not** equate the normalized-ring gap with the local colength. In degree one the contrast is already decisive: the local colength is \(\Delta\), while \(\varepsilon_1=0\).

If this saturated branch is nonfree, the already proved quadratic criterion still gives \(\varepsilon_2>0\). Thus a zero degree-two adjoint gap can coexist with a nonzero normalization gap at the level of these conditional necessary identities. The classification is not an actual geometric counterexample to minimum-selector freeness.

## 6. A mixed-intersection constraint and the zero-defect case

Set \(\alpha=FM^2\ge0\). Since \(F\) is exceptional over \(X\),

\[
P^2F=0,\qquad P^2M=V,\qquad PM^2=d+\alpha.
\]

On the smooth surface \(S\), the two nef divisors \(P|_S\) and \(M|_S\) have self-intersections \(V\) and \(d\). Hodge index gives

\[
\boxed{(d+\alpha)^2\ge Vd,
\qquad \Delta\le2\alpha+\alpha^2/d.}
\tag{6.1}
\]

The previously established \(F\le2K_Z\) gives \(\alpha\le2\eta\). If the newly recovered normal-Du-Val-member input is used, its plt consequence improves this to \(F\le K_Z\), hence \(\alpha\le\eta\). In that refined scope,

\[
\boxed{
\eta\ge\sqrt{Vd}-d
=\frac{\Delta}{\sqrt{V/d}+1},
\qquad
\Delta\le2\eta+\eta^2/d.
}
\tag{6.2}
\]

Since \(\Delta/V\to0\) along the residual asymptotic regime, this says \(\eta\ge(\tfrac12-o(1))\Delta\). It supplies comparability of two original-base defects, without bounding either defect uniformly.

Already with \(F\le2K_Z\), equations (1.1), (4.2) and (6.1), together with the actual quadratic test, give

\[
\boxed{
\eta=0\Longleftrightarrow\Delta=0
\Longleftrightarrow\varepsilon_2=0
\Longleftrightarrow |H|\text{ is free}.
}
\tag{6.3}
\]

Indeed, \(\eta=0\) forces \(\alpha=0\) and then \(\Delta=0\). If \(\Delta=0\), (1.1) forces \(\eta=0\), and (4.2) gives \(\varepsilon_2=-h^1(Z,2M)\); nonnegativity forces both quantities to vanish. Conversely a free \(H\) makes \(F=0\), \(M=p^*H\), \(\Delta=\eta=0\). The equivalence with the quadratic gap is the previously proved theorem, not a new assumed generation statement.

## 7. What the vanishing says about the normalized first image

Let \(g:Z\to Y\) be the morphism to the normalized first image and write \(M=g^*B\), with \(B\) ample Cartier on \(Y\). For sufficiently large \(n\), Serre vanishing and Leray identify

\[
H^2(Z,nM)=H^0(Y,R^2g_*\mathcal O_Z\otimes\mathcal O_Y(nB)).
\]

Equation (3.2) therefore proves

\[
\boxed{R^2g_*\mathcal O_Z=0.}
\tag{7.1}
\]

The possible remaining higher-direct-image defect is \(R^1g_*\mathcal O_Z\), supported in dimension at most one because \(Y\) is normal and \(g\) is birational. In particular,

\[
h^1(Z,nM)=O(n)\qquad(n\to\infty),
\tag{7.2}
\]

for this fixed polarized model. The implied constant is not uniform in the CY family. This follows by the same large-degree Leray argument and the Hilbert polynomial of \(R^1g_*\mathcal O_Z\).

Equation (7.1) does not prove rational singularities of \(Y\). Nor has \(C_n=H^0(Y,g_*\omega_Z\otimes nB)\) been identified with the canonical-module piece \(H^0(Y,\omega_Y\otimes nB)\): that would require an additional assertion about \(g_*\omega_Z\). The proof above does not assume that the normal degree-one ring is Cohen--Macaulay.

## 8. Check against the historical quartic-generation theorem

The pinned reference `research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md` (reference commit `535f63be490220aa2c32d32dcb444323f30d7892`, blob `51d87efd3e0cc7e421b7a798fbd4ffd4b5ebc58e`) already proves generation of the complete CY ring in degrees at most four from a free double. Its proof uses a regular parameter sequence of degrees \((1,1,2,2)\), Artinian Gorenstein duality, and an integral moving-curve rank argument.

That theorem concerns the full source ring \(R_H\). It does not put its degree-two, -three, or -four generators into the normalized first ring \(B_H\), and it does not remove the first-cohomology term in (4.2). If such a generator improves a degree-one base valuation, normality of \(B_H\) does not make it integral over \(B_H\). No new implication from quartic generation to \(\varepsilon_2=0\) has been found here. The exact quartic obstruction recorded in the historical theorem must likewise not be confused with \(R_{H,2}/B_{H,2}\).

## 9. Source-volume accounting and remaining claim

The actual jet-ring quotient equals \(R_n/B_n\) in every degree by `marked-tuple-base-preservation.md`. Thus all the exact formulas above describe that same original-base obstruction on the actual marked model. They do not create a new divisor class on the CY source.

In particular, the vanishing of \(\delta_2\) leaves the explicitly measured term \(e_2\), and controlling either term does not by itself unload the marked exceptional contribution to produce a smaller eligible integral movable divisor. No lower bound for the earlier quartic-branch MMP threshold is proved here. No uniform bound for \(V\), global Hodge/birational boundedness, or deformation finiteness of all smooth CY models follows.

### Sources and dependence

- Current attempt `work/assumption-audit.md`, for the actual selector, nonfibred, smooth-flop, and adopted-input scope.
- Current attempt `work/uniform-residual-adjoint-recovery.md`, especially its exact degree-one equality and higher adjoint polynomial; its primary references include Kawamata's effective nonvanishing and Lazarsfeld's local multiplier-ideal vanishing exposition.
- Current attempt `work/quadratic-normalization-test.md`, for the actual quadratic freeness criterion and the numerical jet-ring upper bound.
- Current attempt `work/marked-tuple-base-preservation.md`, for the exact all-degree quotient transfer to the retained marked tuple.
- Pinned reference `all-chern-canonical-section-normality.md`, blob `4a74010a70ef6b9135bb7a54a13a82ba43cdf442`, only where the additional normal-Du-Val-member/free-double refinement is explicitly invoked; it retains its inherited pending-review status.
- Pinned reference [free-double-quartic-generation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md), read directly and distinguished from the normalized-ring defect problem.

All new deductions in this note are supplied with proofs and remain subject to independent mathematical review.

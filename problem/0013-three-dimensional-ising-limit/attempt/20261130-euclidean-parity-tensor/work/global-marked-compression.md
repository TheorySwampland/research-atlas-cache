# Global native-edge thinning with a quadratic marked error

**Status.** A new original-source-law approximation estimate on the inherited critical SQ scales. Independent thinning of native physical edges throughout a fixed macroscopic source-free window, while retaining the exact completion and the two known source-pair relations, has marked loss
\[
\delta_R\le \min\{1,C\varepsilon^2R^3A_R^2\mathcal L_R\}
          \le \min\{1,C'\varepsilon^2R^4\}.
\]
The quadratic power follows from a parity obstruction to a one-edge separating cut. The coefficient is paid by the previously established full-current pair envelope, with all endpoint normalizers unchanged. This extends the earlier small-box error theorem to a particular random modification spread over the whole window. It does not permit a fixed thinning density, and it supplies no positive retained connection probability or non-Gaussianity.

## 1. The original measure and the approximation

First work on a finite free nearest-neighbor graph \(\Gamma\), at the actual \(\beta_c\), with four distinct endpoints and source pairs \(ac\mid bd\). Use the exact coupling from [contact-activation.md](contact-activation.md):
\[
H=\eta_r\cup\eta_b\cup\zeta,\qquad
\partial\eta_r=\{a,c\},\quad
\partial\eta_b=\{b,d\},\qquad
\zeta\sim{\rm Ber}(\alpha)^{\otimes E(\Gamma)},\quad
\alpha=\tanh^2\beta_c .
\tag{GC1}
\]
The completion is independent of both original native parity graphs. All neutral components and the complete exterior of the selected window remain present.

Fix a deterministic set \(E_\star\) of physical edges to be eligible for thinning. Introduce fresh independent deletion bits \(D_e\), with
\(P(D_e=1)=\varepsilon_e\), independent of the entire original record. Put
\[
H^D=\zeta\ \cup\
\bigl((\eta_r\cup\eta_b)\setminus
       \{e\in E_\star:D_e=1\}\bigr).
\tag{GC2}
\]
One physical deletion bit is used even when an edge belongs to both native colors. An edge in \(\zeta\) remains present regardless of that bit.

For the final connectivity readout, restore the two relations \(a\sim c\), \(b\sim d\). Each was true in every original current configuration. Equivalently, join the terminal partition induced by \(H^D\) with
\[
\pi_0=\{\{a,c\},\{b,d\}\}.
\]
Let \(J\) be the original full joining indicator, and \(J^D\) the restored readout. Then
\[
0\le J^D\le J
\tag{GC3}
\]
pointwise. The restored relation is a valid certificate for the original graph, although it need not be the literal connectivity of the physically thinned support.

This construction is a stochastic partition approximation, not a new Ising law. The source-pair restoration is logical: all four spatial positions and the two-wire baseline in [marked-information-deficit.md](marked-information-deficit.md) remain. No physical wire is assigned zero Euclidean cost.

## 2. A single native physical edge cannot destroy the restored event

Condition on the complete original record
\(\mathcal F=(a,b,c,d,\eta_r,\eta_b,\zeta)\), before drawing \(D\).
Contract all certainly retained physical edges,
\[
\zeta\cup\bigl((\eta_r\cup\eta_b)\setminus E_\star\bigr),
\]
and the two restored source-pair relations. Keep each remaining editable native physical edge as one edge of a finite multigraph \(G_{\mathcal F}\); discard loops, but retain parallel physical edges separately. Write \(r,s\) for the two source-pair classes.

The contraction of the retained uneditable native edges is needed here. It ensures that all edges subsequently counted by a path budget are actually eligible for deletion. The retained exterior can be traversed and shared by different lifted paths without any deletion cost.

**Lemma 1 (no one-edge native cut).** Every nonempty cut of \(G_{\mathcal F}\) has at least two distinct physical edges.

*Proof.* Lift a quotient cut to a subset \(S\subseteq V(\Gamma)\). It cannot split either prescribed source pair. For each native color,
\[
|\eta_r\cap\delta_\Gamma S|
\equiv |\{a,c\}\cap S|\equiv0\pmod2,
\qquad
|\eta_b\cap\delta_\Gamma S|
\equiv |\{b,d\}\cap S|\equiv0\pmod2.
\tag{GC4}
\]
No retained physical edge crosses this cut. If only one distinct editable native edge crossed, at least one color would occupy it and would have exactly one crossing, contradicting (GC4). This also excludes a lone edge occupied by both colors: each color would have one crossing. \(\square\)

Thus every connected component of this quotient is bridgeless. If the source classes are already equal, deletion cannot change the marked event. Otherwise, on \(J=1\), the edge version of Menger's theorem gives two \(r\)-to-\(s\) paths \(P_1,P_2\) using disjoint sets of editable physical edges.

This statement concerns edge deletion. A single block replacement can erase several native edges simultaneously and need not have a quadratic error. Nor does the lemma cover deletion of a completion-only edge; such an edge can be a bridge, as shown in [completion-quotient.md](completion-quotient.md).

## 3. Conditional error with the original record fixed

Choose any two such paths measurably from \(\mathcal F\), before reading the fresh deletion bits. Survival of either path implies \(J^D=1\). Since their editable edge sets are disjoint, their failure events are independent. Therefore
\[
\boxed{
P(J^D=0\mid\mathcal F)
\le
\left[1-\prod_{e\in P_1}(1-\varepsilon_e)\right]
\left[1-\prod_{e\in P_2}(1-\varepsilon_e)\right]
\le
\left(\sum_{e\in P_1}\varepsilon_e\right)
\left(\sum_{e\in P_2}\varepsilon_e\right)
}
\tag{GC5}
\]
on \(J=1\), with loss zero when the source classes were already contracted together. The right side can be minimized over the path pair. This optimization is used to bound the error; it does not replace the original current law by a distribution selected for favorable paths.

For uniform rate \(\varepsilon\), let \(M(\mathcal F)\) count all editable native physical edges in the original full source-joining component. On \(J=1\), both paths lie in that component and
\[
|P_1|+|P_2|\le M.
\]
Consequently
\[
\boxed{
E(J-J^D\mid\mathcal F)
\le {\bf1}_{\{J=1\}}
       \min\{1,\varepsilon^2M^2/4\}.
}
\tag{GC6}
\]
The graph may use the retained exterior to connect distant pieces of the window. Such connections are already included in \(G_{\mathcal F}\); no boundary of the window is closed.

More generally, if the quotient has \(k\) edge-disjoint marked paths of total length at most \(M\), then
\[
E(J-J^D\mid\mathcal F)
\le{\bf1}_{\{J=1\}}
\min\{1,(\varepsilon M/k)^k\}.
\tag{GC7}
\]
Only \(k\ge2\) is guaranteed by parity. There is no claimed typical lower bound on larger \(k\) under the critical source law.

## 4. Paying the global coefficient with the critical pair envelope

Take \(E_\star\) to be any deterministic collection of edges with both endpoints in a fixed source-free window \(W_R\), of diameter \(O(R)\) and cardinality \(O(R^3)\). Require precisely the source margins of [critical-bond-cost.md](critical-bond-cost.md), (CB4)--(CB6), so its original-law envelope applies to every \(x,y\in W_R\).

Restore the unchanged endpoint prior
\[
\pi_{\Gamma,R}(a,b,c,d)
=\frac{\prod_{i=1}^{4}f_i(x_i/R)\,
              G_\Gamma(a,c)G_\Gamma(b,d)}
       {C_{13,\Gamma,R}C_{24,\Gamma,R}},
\qquad (x_1,x_2,x_3,x_4)=(a,b,c,d).
\tag{GC8}
\]
Let \(C_\star\) be the original full component containing all four sources on \(J=1\). Bounded lattice degree gives
\[
{\bf1}_{\{J=1\}}M^2
\le36\sum_{x,y\in W_R}
{\bf1}_{\{J=1,\ x,y\in C_\star\}}
\le36\sum_{x,y\in W_R}
{\bf1}_{\{x\leftrightarrow y\text{ in }H\}}.
\tag{GC9}
\]
No independence of different occupied edges, component vertices, or source records is used.

The existing critical input, after fixed-\(R\) free exhaustion, is
\[
P_{{\rm src},R}(x\leftrightarrow y\text{ in }H)
\le [G_c(x-y)+Ch_R]^2,
\qquad
h_R=R^{-3/2}A_R,\quad
\mathcal L_R=1+\log_+(R/A_R^2),
\tag{GC10}
\]
together with
\[
\sum_{|z|\le CR}G_c(z)^2\le C A_R^2\mathcal L_R,
\qquad
h_R^2|W_R|\le C A_R^2.
\tag{GC11}
\]
These are the same exact-critical SQ/source-comparison inputs already used in the local arm estimate, not a new exponent hypothesis. Equations (GC9)--(GC11) imply
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
E_{{\rm src},\Gamma,R}
       [{\bf1}_{\{J=1\}}M^2]
\le C R^3A_R^2\mathcal L_R.
\tag{GC12}
\]
One can pass this upper bound directly from the finite-volume switching envelope and spin-correlation convergence. Convergence of the whole joining component is not required.

**Theorem 2 (global native thinning).** With
\[
\delta_R(\varepsilon):=
\limsup_{\Gamma\uparrow\mathbb Z^3}
E_{{\rm src},\Gamma,R}[J-J^D],
\]
the original source-weighted loss obeys
\[
\boxed{
\delta_R(\varepsilon)
\le\min\{1,C\varepsilon^2R^3A_R^2\mathcal L_R\}.
}
\tag{GC13}
\]

The infrared bound gives \(A_R^2\le CR\). The function
\(x[1+\log_+(R/x)]\), for \(0<x\le CR\), is bounded by a constant times \(R\). Therefore
\[
\boxed{
\delta_R(\varepsilon)\le\min\{1,C'\varepsilon^2R^4\}.
}
\tag{GC14}
\]
In particular, \(\varepsilon_R=o(R^{-2})\) is sufficient for vanishing marked loss on all the inherited SQ scales. On a bounded-height branch, if one exists, the stronger sufficient condition is
\[
\varepsilon_R=o\!\left(
R^{-3/2}/\sqrt{\log R}\right).
\tag{GC15}
\]
No existence of such a bounded-height branch is assumed.

For comparison, the original one-edge arm estimate and a union bound over \(O(R^3)\) independently selected edits give only a first-order bound
\(C\varepsilon R^2A_R^2\mathcal L_R\). The parity-based bound (GC13) improves that estimate when \(\varepsilon R\) is small. It does not use a product of two arm probabilities: the two-path independence concerns only the fresh deletion bits; the original correlated graph is averaged using the full pair envelope.

## 5. The window modification is extensive in location, sparse in density

This theorem can remove a growing number of true physical native edges despite its vanishing thinning density. Suppose \(E_\star\) contains order \(R^3\) bulk edges of the window, and \(\Gamma\) contains a unit plaquette through each of them. Put \(t_c=\tanh\beta_c\).

For either original native source-parity law, flipping a plaquette preserves its source boundary. In the two-element orbit of this involution, exactly one configuration occupies a fixed edge of that plaquette. The weight ratio lies between \(t_c^4\) and \(t_c^{-4}\), hence
\[
P(\eta_r(e)=1\mid a,c)
\ge \frac{t_c^4}{1+t_c^4}.
\tag{GC16}
\]
This is uniform in the source endpoints and finite free volume. The same bound holds after their original weighted average.

Let \(N_{\rm del}\) count edges actually removed from the full physical support by (GC2), so a native edge also occupied by \(\zeta\) is not counted as removed. Independence of \(\zeta\) and the fresh deletion bits gives
\[
(1-\alpha)\frac{t_c^4}{1+t_c^4}
\,\varepsilon |E_\star|
\le E N_{\rm del}
\le\varepsilon |E_\star|.
\tag{GC17}
\]
Thus \(E N_{\rm del}\asymp\varepsilon R^3\). This count also holds with high probability when the eligible window contains order \(R^3\) disjoint unit plaquettes, as does any fixed-proportion lattice box.

Choose deterministically \(n_R\ge cR^3\) vertex-disjoint plaquettes inside the window, and one designated eligible edge in each. Condition on the source endpoints and the entire red native parity outside these plaquettes. The remaining boundary constraints separate across the plaquettes. Each compatible plaquette has exactly its two affine cycle states, and their native weights factor as products of \(t_c^{|\eta|}\). Hence the designated red-edge occupations are conditionally independent, each with probability at least the constant in (GC16). Combining their independent completion-off and deletion bits gives independent sufficient indicators of actual physical deletion, each with probability at least
\[
q_0\varepsilon,\qquad
q_0=(1-\alpha)\frac{t_c^4}{1+t_c^4}>0.
\]
No source or exterior record is selected or reweighted. The elementary Bernoulli Chernoff bound, followed by averaging all conditioned records, yields constants \(c_1,c_2>0\) such that
\[
\boxed{
P_{{\rm src},\Gamma,R}
  (N_{\rm del}<c_1\varepsilon R^3)
\le \exp(-c_2\varepsilon R^3).
}
\tag{GC17a}
\]
The bound is uniform in finite free volumes containing the prescribed source supports and plaquettes. It therefore requires no assumption about convergence of the complete joining component.

For an explicit choice valid on all inherited SQ scales, take
\[
\varepsilon_R=\frac1{R^2\log R}.
\]
Then
\[
\boxed{
\delta_R\le\frac{C}{(\log R)^2},\qquad
P(N_{\rm del}<cR/\log R)
\le \exp(-c'R/\log R).
}
\tag{GC17b}
\]
Thus a growing number of actual native physical edges can be removed, at locations spread throughout the macroscopic window, with vanishing original marked loss. On a bounded-height branch, the choice
\(\varepsilon_R=R^{-3/2}/\log R\) instead gives
\(\delta_R\le C/\log R\) and at least order \(R^{3/2}/\log R\) actual deletions with the corresponding exponentially small failure probability.

These counts are not a tensor-rank saving. The original source syndrome law and the stochastic thinning kernels are still retained. The result controls the marked consequence of a global family of physical edits; it does not assert efficient contraction of the remaining tensor.

## 6. Two-edge cuts give the exact leading sensitivity

For a fixed original record with \(J=1\) and distinct quotient source classes, let \(G\) be their connected quotient component, with \(m\) editable nonloop physical edges. Put
\[
F_G(\varepsilon)=P(r\not\leftrightarrow s
                      \text{ after independent deletion}),
\]
and let \(N_2(G;r,s)\) count unordered pairs of distinct physical edges whose removal separates \(r,s\). Since no single edge is a cut,
\[
\boxed{
F_G(\varepsilon)
=N_2(G;r,s)\varepsilon^2+O(m^3\varepsilon^3),
\qquad F_G'(0)=0.
}
\tag{GC18}
\]
This follows directly by separating deletion sets of size two from those of size at least three. One explicit error bound is
\[
|F_G(\varepsilon)-N_2\varepsilon^2|
\le 4\binom m3\varepsilon^3.
\tag{GC19}
\]
Indeed, the size-two term is
\(N_2\varepsilon^2(1-\varepsilon)^{m-2}\);
its difference from \(N_2\varepsilon^2\) is at most
\(N_2(m-2)\varepsilon^3\), and the probability of at least three deletions is at most \(\binom m3\varepsilon^3\).

There is an exact graph-theoretic expression requiring no choice of path pair:
\[
N_2(G;r,s)
=\frac12\sum_{e\in E(G)}
\#\{f:\ f\text{ is an }r\text{--}s
         \text{ separating bridge of }G-e\}.
\tag{GC20}
\]
Here \(G\) is restricted to the connected component containing both marked vertices. The graph \(G-e\) stays connected because that component is bridgeless. Deleting a second edge \(f\) separates the marked vertices precisely when it is a separating bridge in that graph; each unordered pair is counted twice.

Every two-edge cut must hit both members of any edge-disjoint path pair. Consequently \(N_2\le |P_1||P_2|\le M^2/4\), and (GC12) also controls its original weighted average. A smaller two-edge-cut count can improve the leading coefficient, but (GC18) is a fixed-graph expansion. Its remainder has not been bounded uniformly in the critical scale in a way that improves (GC13).

The absence of original one-edge pivotals is not enough to justify replacing the global loss by a sum of original first-order influences. Deletions can create pivotal edges in the intermediate graph. Equivalently, a telescoping over local kernel replacements evaluates a local oscillation in a hybrid exterior containing the earlier replacements, not necessarily under the original exterior law. Formula (GC5) avoids that change of law by placing every deletion on one original record and averaging only afterward.

## 7. A paid limitation and the Shannon-deficit transfer

For a quotient consisting of two length-\(L\) paths between the marked vertices, the exact loss is
\[
F_G(\varepsilon)
=\bigl[1-(1-\varepsilon)^L\bigr]^2,
\qquad N_2=L^2.
\tag{GC21}
\]
This realizes the quadratic coefficient sharply. At \(\varepsilon=c/L\), the loss tends to \((1-e^{-c})^2\); at fixed positive \(\varepsilon\), it tends to one.

Such a quotient is compatible with a finite source-parity record: a sourced native path passes through the other source component, and identification of its two certain source endpoints closes the two arcs. The other source component and all uneditable edges are retained. This is a finite conditional example, not a claim of positive scale-independent mass for that geometry in the critical lattice. It shows why parity alone supplies no aggressive thinning guarantee.

The source-pair-restored four-terminal law stays in the calibrated two-state family. Let \(\mathcal D_R\) be the original marked Shannon deficit and define the thinned deficit by the fixed-\(R\) liminf of its finite-volume values. The entropy continuity theorem in [marked-information-deficit.md](marked-information-deficit.md), (MI20)--(MI20a), gives
\[
\boxed{
0\le\mathcal D_R-\mathcal D_R^D
\le g_+R\,h_2\bigl(\delta_R(\varepsilon)/2\bigr).
}
\tag{GC22}
\]
For the explicit all-SQ choice in (GC17b), this gives
\[
\frac{\mathcal D_R-\mathcal D_R^D}{R}
=O\!\left(\frac{\log\log R}{(\log R)^2}\right).
\tag{GC23}
\]
The source endpoints, their positive near/far ratio, all two-point normalizers, the completion density, and the critical coupling remain unchanged. The free-volume limit is taken at fixed \(R\) before the SQ scale limit.

The new result is therefore an actual critical-law error budget for a global normalized partition approximation. A positive order-\(R\) lower bound for its retained \(\mathcal D_R^D\) would survive this approximation and imply a Binder floor. No such retained lower bound has been obtained.

## Verification and source

The cut-parity proof and disjoint-path calculation are finite and exact. The global estimate follows from the original pair envelope by summing over the same current support, and the deletion-count bound follows from a plaquette involution. No numerical experiment, independent-arm assumption, or change of temperature is used.

* [Exact completion and native source law](contact-activation.md), CA1--CA2 and Section 2.
* [Original full-current pair envelope and summed bubble bound](critical-bond-cost.md), CB4--CB6.
* [Original physical refinement and source-weighted local error](marked-partition-estimate.md), MP10--MP12.
* [Shannon deficit and finite-volume compression continuity](marked-information-deficit.md), MI20--MI22.
* [Completion-only relay and thinning cost](completion-quotient.md), for the distinct first-order completion mechanism.

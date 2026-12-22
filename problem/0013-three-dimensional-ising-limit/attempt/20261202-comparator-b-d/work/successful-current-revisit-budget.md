# Successful separated-current records retain the bubble in the marginal branch

**Result.** Assume the original critical axial magnetic amplitude
\(r^{3/2}G(0,\lfloor r\rfloor e_1)\) has bounded oscillation on
every sufficiently late power window \([\sqrt R,R^2]\). On this
branch, even the two-visit moment restricted to the successful
first-hit recoloring event in the
[mixed-source bound](separated-anti-bubble.md) retains the full
bubble order. A fixed share of that moment comes from *distinct*
visits closer than \(R^{1-\epsilon}\), for a fixed \(\epsilon>0\).
Moreover, under the original paired law conditioned on success,
at least two of the three pairings have a nonzero fraction of
records with \(\asymp B_R\) actual common visits. This is a
conditional obstruction to tightening the second-moment proof,
not a proof that the amplitude condition holds.

## Original law and the one input from the marginal upper bound

Take the four prescribed nonnegative smooth separated probes
in \(O(R)\) windows, and weight by the indicator of the fixed
central fifth box \(T_R\) of side \(\asymp R\), as before. Write
\(N_\pi=|K_{1j}\cap K_{kl}\cap T_R|\),
\(H_\pi=\{S_{1j}\cap K_{kl}\ne\varnothing\}\) and
\(A_\pi=V_{1j}V_{kl}\) in each pairing
\(\pi=(1j)(kl)\). These are the original paired endpoint measures
and colored currents; \(K\) includes one independent vacuum
per color, while \(S\) is the sourced component without its
vacuum. In particular success means the prescribed partially
unaugmented event \(H_\pi\), not only a common visit of the full
components and not the event where both vacua are discarded.

Put \(J_R=\chi_R^2/R^3\) and
\(D_R=-\kappa(M_1,M_2,M_3,M_4)\).
Use the cache's
[upper bound, equations (10)–(12)](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md#两点振幅在相邻幂尺度可比时容许振荡)
under exactly the above amplitude assumption. It is a result for
the same critical law and an enclosing fixed width probe, not
an input from asymptotic conformal data. Since the connected
four-point kernel has one sign by switching and the four profiles
are bounded by a common smooth enclosing probe, the one-probe
upper bound implies \(D_R\le C(R^3\chi_R)^2 J_R/B_R\).
The mixed-source lower bound supplies the reverse inequality
on SQ. Fixed-multiple enlargements of \(R\) change the norms,
\(J_R/B_R\), and the constants only by bounded factors.
The actual critical comparisons give
\[
 A_\pi\asymp(R^3\chi_R)^2,\quad
 \sum_{x\in T_R} W(x)\asymp A_\pi J_R,\quad
 B_R\ge c J_R\log R,\quad J_R\ge c.
 \tag{1}
\]
Here the constants can depend on all fixed geometries, including
any fixed positive near/far ratio. All limits below take that
ratio fixed.

## A statement under the actual successful paired law

The prior injection gives
\[
 \sum_\pi A_\pi\mathbb E_\pi[N_\pi;H_\pi]
            \ge 2\sum_{x\in T_R} W(x),
 \qquad
 A_\pi\mathbb E_\pi N_\pi=\sum_{x\in T_R} W(x).
 \tag{2}
\]
Thus in at least two pairings,
\(A_\pi\mathbb E_\pi[N_\pi;H_\pi]\ge
\tfrac12\sum_{x\in T_R}W(x)\), since
each summand is at most \(\sum W\). Those pairings may depend
on \(R\); a fixed pair of pairings recurs on an unbounded
subsequence by finiteness. By genuine switching and the exact
vacuum-completion bound,
\(D_R/(2A_\pi)\le\mathbb P_\pi(H_\pi)\le D_R/A_\pi\).
Hence
\[
 \mathbb P_\pi(H_\pi)\asymp J_R/B_R,\qquad
 \mathbb E_\pi[N_\pi\mid H_\pi]\asymp B_R
 \quad\text{in the selected two pairings}.
\]
The exact or diagrammatic unconditional two-visit upper bound
\(\mathbb E_\pi N_\pi^2\le C J_R B_R\) divides by this success
probability to give
\(\mathbb E_\pi[N_\pi^2\mid H_\pi]\le C B_R^2\).
Jensen gives its reverse, and Paley–Zygmund followed by Markov
gives fixed constants \(a,A,c>0\) such that
\[
  \mathbb P_\pi\{aB_R\le N_\pi\le A B_R\mid H_\pi\}\ge c.             \tag{3}
\]
Thus the large revisit count is not supported just on a
vanishing fraction of successful records with arbitrarily large
multiplicity. It is measured with the ordinary successful-event
conditioning, not a marked-root Palm bias.

In particular
\(A_\pi\mathbb E_\pi[N_\pi^2;H_\pi]\asymp
R^3\chi_R^4 B_R\) in at least two pairings. The suggested
\(\lesssim\chi_R^6\) successful-only bound would fail by
\(B_R/J_R\gtrsim\log R\) on this branch. The same conclusion
applies to a Cauchy–Schwarz bound retaining only these successful
records, with the prescribed central weight. It does not rule
out a different estimator on those records.

## Locating the successful second moment at submacroscopic separation

The original two-visit diagram, with both marks in \(T_R\),
bounds the unconditioned expectation of ordered visit pairs
with \(s<|x-y|_\infty\le C_0R\) by
\[
 C J_R\!\!\sum_{s<|z|_\infty\le C_0R}G(0,z)^2 .
\]
It still upper-bounds that contribution after restricting
to \(H_\pi\), since all pair indicators are nonnegative.
If \(s=R^{1-\epsilon}\) and \(0<\epsilon<1/4\), the
power-window hypothesis and MMS bound this shell sum by
\(C J_R(1+\epsilon\log R)\), uniformly for such \(\epsilon\).
Indeed each dyadic shell in that interval has square magnetic
mass at most \(C J_R\). The unrestricted successful second
moment in a selected pairing is at least \(c_1J_RB_R\).
By \(B_R\ge c J_R\log R\), choosing \(\epsilon\) sufficiently
small makes the long-separation contribution at most
\(c_1J_RB_R/3\) for all large \(R\). The diagonal \(x=y\)
contributes only \(\mathbb E_\pi[N_\pi;H_\pi]\le C J_R\),
also negligible because \(B_R\to\infty\). Therefore
\[
 \mathbb E_\pi\!\left[
    \sum_{\substack{x,y\in K_{1j}\cap K_{kl}\cap T_R\\
                0<|x-y|_\infty\le R^{1-\epsilon}}}1;\ H_\pi
   \right]\ge c_2 J_R B_R .                                       \tag{4}
\]
No collision is attributed to the diagonal, and no signs,
origins or endpoints are replaced in this test. The paired
current law before conditioning is the same as used in the
separated switching proof. It is the successful second moment,
not the four-source Wick deficit, that is localized here.

The logical limit of (3)–(4) is important: the proof uses an
upper bound on the actual deficit under the amplitude constraint,
so it identifies where this proposed inference cannot beat the
bubble **if that branch occurs**. To exclude the branch one still
needs a model-specific estimate that removes such short returns
*while retaining* its first-hit success weight, or information
independent of this moment method that contradicts the amplitude
constraint. Replacing \(\mathbb E N^2\) by
\(\mathbb E[N^2;H]\) alone does neither.

# The full two-visit moment pays the bubble for every deterministic weight

**Result.** For the actual critical free Ising law on SQ, and the
same four fixed separated probes as in the
[mixed-source anti-bubble bound](separated-anti-bubble.md),
the best bound from the full second moment of deterministic
weighted visits has order \(\chi_R^2/(R^3 B_R)\) in unit magnetic
variance. This remains true with the **exact** second moment in
place of the diagram upper bound, arbitrary nonnegative weights
depending on \(R\), and no restriction to the central box. In
particular deterministic sparse station sets, macroscopic
optimizations, and roots far outside the probes do not remove the
loss. This does not bound the true deficit from above.

## 1. The exact full two-visit moment is comparable to its diagram

Use the notation \(F_i,V_{ij},P_{ij},W,Q_\pi,H_\pi,N_\pi\)
of the [previous derivation](separated-anti-bubble.md).
In the two-visit deletion identity write \(a=F_i(x)\),
\(b=F_j(x)\), and \(a',b'\) for their original-domain-deleted
values. All four are nonnegative and \(a'\le a,b'\le b\).
Thus
\[
 \frac12[b(a-a')+a(b-b')]
 \le ab-a'b'\le b(a-a')+a(b-b').
\]
Indeed \(ab-a'b'\) is at least either single loss and at
most their sum. The original one-leg deletion identity then gives
\[
 \tfrac12 G(x,y)P_{ij}(x,y)
   \le V_{ij}\mathbb P_{ij}(x,y\in K_{ij})
   \le G(x,y)P_{ij}(x,y).
\]
This also covers \(x=y\); there the boost to the full two-visit
probability is exactly a factor two in the diagram. Pair
independence now gives, for each pairing \(\pi=(ij)(kl)\),
\[
 \tfrac14 Q_\pi\ \le\ \widetilde Q_\pi
 :=V_{ij}V_{kl}\mathbb E_\pi N_\pi^2\ \le\ Q_\pi .                 \tag{1}
\]
Every step holds first in finite free volume and then at fixed
finite station/source support under free exhaustion. In particular
the full visit moment is not an overestimate that can be repaired
by tightening its existing proof.

The exact version of the prior lower certificate is
\[
 L_R(w)=
 \frac{4(\sum_x w_xW(x))^2}
      {(\sum_\pi\sqrt{\widetilde Q_\pi})^2},
 \qquad -\kappa(M_1,M_2,M_3,M_4)\ge L_R(w).                         \tag{2}
\]
If the argument retains exact event probabilities instead of
the estimate \(\mathbb P_\pi(H_\pi)\le D/(V_{ij}V_{kl})\),
they are still of the same order: \(H_\pi\) contains the event
that both sourced components intersect, whose probability is
\(D/(2V_{ij}V_{kl})\). So this other full-moment substitution
also cannot change the attained order.

## 2. Capacity bound for every nonnegative station weight

The arithmetic-geometric mean inequality gives
\(P_{ij}(x,y)P_{kl}(x,y)\ge4\sqrt{W(x)W(y)}\).
Let \(v(x)=w_x\sqrt{W(x)}\) and \(J(z)=G(0,z)^2\). It follows
from (1) that each \(\widetilde Q_\pi\) is at least
\[
 {\cal E}(v)=\sum_{x,y}v(x)v(y)J(y-x).
\]
For \(v\ge0\) supported in a cube of radius at most \(s\), use
\(u=\mathbf1_{Q_{2s}}\) centered at the same point. Since
\(x+Q_s\subset Q_{2s}\) for every \(x\) in the smaller cube,
\(\langle v,Ju\rangle\ge B_s\sum v\).
The Schur square of the spin covariance is positive semidefinite
(equivalently it is the covariance of products of independent
centered spin copies). Hence Cauchy–Schwarz for this form, followed by
the row-sum bound \(\langle u,Ju\rangle\le C s^3 B_{4s}
\le C' s^3 B_s\), gives
\[
 {\cal E}(v)\ \ge\ c\frac{B_s}{s^3}(\sum v)^2.                    \tag{3}
\]
The fixed dilation bubble bound is the original MMS consequence
used in the prior anti-bubble derivation. Equation (3) does not use
any regularity of the weights or thickness of their support.

Put all the probes in a fixed-radius multiple of \(Q_R\) and
cover the lattice by the central cube and successive annuli
\(\mathcal A_j\), contained respectively in cubes \(Q_{s_j}\)
with \(s_j=2^j c_0R\), \(j\ge0\), for a fixed sufficiently
large \(c_0\). Write \(m_j=\sum_{\mathcal A_j}v\). Positivity
of the cross-shell terms and (3) give
\({\cal E}(v)\ge c\sum_j (B_{s_j}/s_j^3)m_j^2\).

Take the original SQ estimates, with \(h_R\asymp\chi_R/R^3\).
In the central cube, the UV \(3/2\) envelope and the fixed-range
shell bound give \(F_i(x)\le C\chi_R\): the singularity is
integrable when the fixed bounded source profile is summed.
Outside that cube, the
[sliding infrared estimate on SQ](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-lorentzian/work/point-causal-detection.md)
\(G(z)\le C h_R R/|z|\) for \(|z|\ge R\) gives
\(F_i(x)\le C\chi_R R/s_j\) on \(\mathcal A_j\) for \(j\ge1\).
Consequently \(\sup_{\mathcal A_j}\sqrt W\le
C\chi_R^2 (R/s_j)^2\), including \(j=0\) by a constant change.
Cauchy–Schwarz over shells gives
\[
 \begin{split}
 \left(\sum_x w_xW(x)\right)^2
 &\le \left(\sum_j m_j\sup_{\mathcal A_j}\sqrt W\right)^2\\
 &\le C{\cal E}(v)\sum_{j\ge0}\frac{s_j^3}{B_{s_j}}
                           \chi_R^4(R/s_j)^4\\
 &\le C{\cal E}(v)\frac{R^3\chi_R^4}{B_R}.                         \tag{4}
 \end{split}
\]
The last step uses \(B_{s_j}\ge B_R\) and the summable tail
\(\sum_j R/s_j\); no asymptotic law in \(s_j\) is assumed.
These inequalities apply uniformly to arbitrary finite support.
For nonnegative \(w\) with finite second moment they extend by
monotone convergence, which by (4) also ensures a finite
numerator. Dividing (2) by \((R^3\chi_R)^2\) and using (4) gives
the upper bound on the strength of the certificate,
\[
 \frac{L_R(w)}{(R^3\chi_R)^2}
 \le C\frac{\chi_R^2}{R^3 B_R}.
\]
Conversely, the existing fixed central box choice yields the
corresponding lower bound on \(L_R(w)/(R^3\chi_R)^2\) via
\(\widetilde Q_\pi\le Q_\pi\). Thus the order is optimal for
this class of certificates in exactly the original SQ units.
A fixed positive OPE ratio is allowed, with geometry-dependent
constants.

## Where a different argument could improve it

The original paired law contains the bubble-sized full
second moment; changing deterministic weights cannot help.
The step not covered by the obstruction is to use the
**event-restricted** moment
\(\widetilde Q_{\pi,H}=V_{ij}V_{kl}
  \mathbb E_\pi[N_\pi^2;\,H_\pi]\).
Cauchy–Schwarz in the original proof can retain that restriction.
For central weights of order one, \(Q_\pi\asymp
R^3\chi_R^4B_R\), whereas the sufficient restricted budget
for a constant normalized deficit is
\(\widetilde Q_{\pi,H}\lesssim\chi_R^6\) for all three
pairings on the same unbounded critical scales.
This precise gain is a genuine estimate on the successful
recoloring records, not an improved unconditional two-visit
diagram. A different possibility is a non-deterministic visit
cutoff with its common-root bias accounted for; (3) does not
control an observation-dependent weight. Neither gain is shown
here. The latest cache's isolation of summable three-arm
contamination does not itself supply these estimates for
the surviving two-arm returns.

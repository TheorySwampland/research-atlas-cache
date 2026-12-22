# A weighted anti-bubble bound for four distinct magnetic probes

**Result.** The equal-probe anti-bubble inequality in the
[original Ising cache](https://github.com/TheorySwampland/ising-model-cache/blob/8c9114efc22798ec06b00f92844666e56538d376/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)
extends to four unrelated nonnegative source profiles by combining
the three source pairings **before** removing the common-root bias.
No support overlap is required. On the actual critical SQ list it
gives the anti-bubble lower bound directly for four fixed separated
probe blocks, without a near-diagonal-to-separated transfer.
The lower bound is not shown to stay positive in the limit.

## Finite graph inequality

Work in a finite zero-field ferromagnetic Ising graph. Let
\(M_i=\sum_x f_i(x)\sigma_x\), \(i=1,2,3,4\), with \(f_i\ge0\).
Write \(F_i(x)=\mathbb E[\sigma_x M_i]\),
\(V_{ij}=\mathbb E[M_iM_j]\),
\(W(x)=\prod_i F_i(x)\),
and \(D=-\kappa(M_1,M_2,M_3,M_4)\). Assume \(V_{ij}>0\)
for the pairings below (the connected positive-coupling lattice
subgraphs used in the application have this property).
Choose any nonnegative deterministic station weight \(w_x\).
For a pairing \(\pi=(ij)(kl)\) define
\[
 \begin{split}
 P_{ij}(x,y)&=F_i(x)F_j(y)+F_i(y)F_j(x),\\
 Q_\pi&=\sum_{x,y}w_xw_y\,G_{xy}^2P_{ij}(x,y)P_{kl}(x,y).
 \end{split}
\]
Then, when the numerator is positive,
\[
 \boxed{\displaystyle
 D\ \ge\ \frac{4(\sum_x w_xW(x))^2}
              {(\sqrt{Q_{12|34}}+\sqrt{Q_{13|24}}+
                       \sqrt{Q_{14|23}})^2}.}
 \tag{1}
\]
If all profiles are the same, \(w=a/F^2\) where \(F>0\)
makes (1) exactly the equal-probe bound from the cited cache.
For unrelated profiles, a permissible weight can instead be
supported where all four magnetic legs have controlled magnitude
and the original square bubble is cheap.

## Common-root re-pairing preserves the original weights

For a pairing \(\pi=(1j)(kl)\), select the two independent
magnetic endpoint pairs with weights
\(f_1(a)f_j(b)G_{ab}/V_{1j}\) and
\(f_k(c)f_l(d)G_{cd}/V_{kl}\). Take independent sourced currents
and one independent vacuum per pair. Denote the two full
root components by \(K_{1j},K_{kl}\), and the first sourced
component without its vacuum by \(S_{1j}\).
Let \(H_\pi=\{S_{1j}\cap K_{kl}\ne\varnothing\}\) and
\(N_\pi=\sum_x w_x1_{\{x\in K_{1j}\cap K_{kl}\}}\).

The one-visit switching formula gives
\[
 V_{1j}V_{kl}\,\mathbb P_\pi(x\in K_{1j}\cap K_{kl})=W(x)
\]
for **each** pairing. Condition on that visit, where \(W(x)>0\).
The arm construction in the cited cache now starts with four
independent \(xb_i\) currents with labeled endpoint densities
\(f_i(b_i)G_{xb_i}/F_i(x)\). In a chosen pairing, uniformly
recolor the combined distinguishable units on each pair after
switching from the split \(xb_i,xb_j\) sources to the joined
\(b_i b_j,\varnothing\) sources. This returns exactly the labeled
conditional law of that pairing; no equality of the four
profiles is required.

For each arm \(2,3,4\) choose its original physical route to
\(x\), with the empty route allowed. For each possible partner
of arm 1 run the first-hit recoloring of the cited cache with
the other two routes as the target. Its injection holds at fixed
labels, total current, and other-arm records: a route to the
chosen partner that has not been queried can be flipped leaving
the first-color prefix to the target intact, and re-reading
that prefix recovers the inverse. Before splitting into
pairings, this input test succeeds for at least two partners
on each four-arm record, because at most one of the three
routes can be met strictly first by the actual exploration.
Each pairing's input/output count is separate. Thus
\[
 \sum_{\pi}\mathbb P_\pi(H_\pi\mid x\in K_{1j}\cap K_{kl})\ge2.
\]
This is a sum over different original paired laws, not a
\(2/3\) bound for any pairing in isolation. Multiplying by
the **common** unnormalized weight \(w_xW(x)\) and summing,
\[
 2\sum_x w_xW(x)
 \le\sum_\pi V_{1j}V_{kl}\,\mathbb E_\pi[N_\pi1_{H_\pi}].
 \tag{2}
\]

## Remove the visit bias for each pairing

Let \(p_\pi\) be the probability that the two **sourced**
components intersect, without their vacua. Exact switching
gives \(2V_{1j}V_{kl}p_\pi=D\), independent of the pairing.
The cache's vacuum-completion comparison applies separately
to the two labels \(k,l\): after revealing \(S_{1j}\), set
\(E=D_{\rm graph}\setminus S_{1j}\),
\(r=V_{kl,E}/V_{kl}\in[0,1]\), and sample the paired root
\(J\) in \(E\) with the **same** endpoint weights \(f_k,f_l\).
The two conditional avoidance probabilities in question are
\(r\,\mathbb E[\theta_J]\) and \(r\,\mathbb E[\theta_J^2]\),
where \(\theta_J=Z_{D_{\rm graph}-J}Z_E/
                  (Z_{D_{\rm graph}}Z_{E-J})\in[0,1]\).
They correspond to avoiding the first sourced component with
the second sourced component, or with the second sourced
component plus a full independent vacuum. Endpoint averaging
does not change this completion factor. By conditional and
unconditional Jensen,
\(\mathbb P_\pi(H_\pi)\le 2p_\pi\).

The unnormalized two-visit formula for a mixed pair is
\[
 V_{ij}\, \mathbb P_{ij}(x,y\in K_{ij})
  = F_i(x)F_j(x)
    -\mathbb E_{\varnothing,\varnothing}
       [F_{i,D_{\rm graph}-C_y}(x)F_{j,D_{\rm graph}-C_y}(x)],
\]
where \(C_y\) is the vacuum union at \(y\), and removed sites
carry zero. This is the quadratic identity of the cited cache
polarized in the source profile; exchanging the two endpoints
does not alter the event. The single-domain-loss identity
\(\mathbb E[F_i(x)-F_{i,D_{\rm graph}-C_y}(x)]=G_{xy}F_i(y)\)
and positivity bound the two-visit formula above by
\(G_{xy}P_{ij}(x,y)\).
The two independent pairs then give
\(V_{1j}V_{kl}\mathbb E_\pi N_\pi^2\le Q_\pi\).
In (2) each Cauchy–Schwarz term is therefore
at most \(\sqrt{D Q_\pi}\), proving (1).
The [rational finite-graph check](../script/check-separated-anti-bubble.py)
checks the weaker denominator \(3\sum_\pi Q_\pi\)
on unequal weights, disjoint and overlapping supports.

## Direct separated consequence on the original SQ scales

Take five fixed pairwise disjoint small boxes inside one
compact region of diameter less than one, and put the four
nonzero smooth positive profiles in four of the boxes and
the stationary weight \(w\) on a fixed inner part of the fifth.
Any fixed nonzero small OPE ratio between two source boxes
can be chosen at this point; do not send it to zero before
the lattice limit. For the true critical free model, first
exhaust at each finite radius in (1).
On the [actual SQ list](https://github.com/TheorySwampland/ising-model-cache/blob/8c9114efc22798ec06b00f92844666e56538d376/research/critical-3d-ising-lorentzian/work/ordered-packet-supply.md),
\(G(x,y)\asymp\chi_R/R^3\) for these fixed positive-separation
relative distances, by its upper envelope and lower axial
comparison. Hence on the fifth box \(F_i(x)\asymp\chi_R\),
\(V_{ij}\asymp R^3\chi_R\), and the square bubble row sum
over the fifth box is at most \(B_{CR}\lesssim B_R\),
where \(B_R=\sum_{|z|_\infty\le R}G(0,z)^2\).
The fixed-multiple comparison follows from the same MMS
shell bounds (or choose the fifth box of diameter below one).
Equation (1) gives, in the one-bump variance units,
\[
 -\kappa\!\left(\frac{M_1}{\sqrt{R^3\chi_R}},\ldots,
                \frac{M_4}{\sqrt{R^3\chi_R}}\right)
       \ \ge\ c_{f_1,\dots,f_4,w}\frac{\chi_R^2}{R^3 B_R}.
 \tag{3}
\]
The same order holds when dividing by the original crossed
Wick value with fixed separation. The lower bound constant
can depend on the chosen geometry, including the fixed OPE
ratio. It is not asserted uniform as the ratio goes to zero.

If the right side has a positive limsup on SQ and the Coulomb
tangent is absent, any actual extracted SQ law on that
subsequence gives B: the separated defect survives by moment
convergence, and contact-free Euclidean covariance and the
nonzero OS requirements are as in
[the SQ trace selector](actual-plane-trace.md). If a Coulomb
tangent exists, comparator D/E already follow by the separate
endpoint theorem. This conditional use does not remove the
critical bubble-loss gap. In the marginal branch with
\(\chi_R^2/R^3\ll B_R\), (3) still goes to zero; exploiting
the weighted denominator in (1) would need a sharper
actual-model square-bubble or encounter estimate, not a
different choice of normalization.

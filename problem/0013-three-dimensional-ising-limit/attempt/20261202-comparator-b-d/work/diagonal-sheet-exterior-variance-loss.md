# Exterior variance loss of the original critical diagonal sheet

The [diagonal strain sheet](diagonal-shear-area-variance.md) has a
positive finite area variance density before it is projected onto its
two exterior sides. At the original critical point its *entire*
exterior projection has vanishing area variance density as the
buffer grows. The proof uses the same sheet and the same original
weights. In particular this is stronger than a bound only after
subtracting the two [one-sided responses](two-wall-null-magnetic-test.md).

## Two bounds on the visible magnetic prediction

Let \(P=\{x_1=x_2\}\), let \(\eta\) be its spins, let
\(\theta\) swap coordinates 1 and 2, and write \(y_x=x+e_1\) for
\(x\in P\). First use a symmetric finite free box. Let \(A\) be
any chosen positive-side exterior spins whose sites have
\(x_1-x_2\ge H\) and \(B\) their reflected sites on the negative
side. The collection \(A\) may be the full far wall or all
spins on its exterior side. For a given plane configuration put
\[
 m_x^\eta(A)=\mathbb E[\sigma_{y_x}\mid\eta,A],\qquad
 r_x^\eta(A)=m_x^\eta(A)-\mathbb E[\sigma_{y_x}\mid\eta].
\]
Given \(\eta\), the law of \(A\) is associated. The predictor
\(m_x^\eta(A)\) is increasing in those pinned spins, including
when the plane spins produce mixed fields. The conditional
two-point covariance inside the unpinned positive side is
also nonnegative. Total covariance therefore gives
\[
 0\le \mathbb E[r_x^\eta(A)r_z^\eta(A)\mid\eta]
   \le \operatorname{Cov}(\sigma_{y_x},\sigma_{y_z}\mid\eta).
                                                               \tag{1}
\]
This holds for arbitrary finite \(A\) of the specified type;
it is not a claim that the bare signs of the shear
coefficients have positive correlations.

A second bound is uniform over the plane and wall records.
Monotonicity bounds the range of \(m_x^\eta(A)\) by its
all-plus versus all-minus wall contrast. Apply
[Ding–Song–Sun, Theorem 1.1](https://arxiv.org/abs/2107.09243)
in the unpinned positive-side graph. Its arbitrary background
\(g\) consists of the fields from the fixed plane spins.
Its nonnegative field \(b\) consists of all cut couplings to
the wall spins being pinned. Thus the contrast with \(g\pm b\)
is at most the contrast with \(\pm b\) and no background,
which is twice the magnetization with the wall all plus.
Adding missing ferromagnetic sites and bonds and putting a
plus boundary on a cube of radius \(l(H)=\lfloor(H-2)/3\rfloor\)
centered at \(y_x\) bounds that magnetization above by
\[
     m^+_{l(H)}=\langle\sigma_0\rangle_{\Lambda_{l(H)},+}.
\]
Indeed the pinned wall lies outside this cube, since for
lattice distance in the sup norm a variation of size \(l\)
changes \(x_1-x_2\) by at most \(2l\). First pin the exterior
of this cube to plus on the existing graph (monotonicity);
then complete the cube and its plus boundary (GKS with
nonnegative fields). This argument also permits free lateral
boundaries of the original box. It yields
\[
             |r_x^\eta(A)|\le 2m^+_{l(H)}.                  \tag{2}
\]

## The loss estimate with full exterior data

Let
\[
   S_w=\sum_{x\in P}w_x\sigma_x
              (\sigma_{x+e_1}-\sigma_{x+e_2}),\qquad
   V_A=\sum_x w_x\eta_x r_x^\eta(A)
\]
for any real finitely supported \(w\). Conditional on \(\eta\),
\(A,B\) have identical reflected conditional laws and the
same half-side formula defines \(V_B\). Thus
\[
 \mathbb E[S_w\mid \eta,A,B]=V_A-V_B,\qquad
          \|\mathbb E[S_w\mid A,B]\|_2^2\le 2\|V_A\|_2^2,    \tag{3}
\]
where the factor two uses conditional independence and the
zero conditional means of \(V_A,V_B\). In particular (3) does
not discard one-sided components; it bounds the full marginal
score and hence also its simultaneous-null projection.

Use both (1) and (2), and take absolute values of \(w_xw_z\)
only after conditioning on the plane. The averaged right
side of (1) in the symmetric box equals the corresponding
two-point reflection difference. In the prescribed free
exhaustion it tends to the summable, nonnegative kernel
\(M(z-x)=G(z-x)-G(z-x+e_1-e_2)\) of
[the diagonal sheet estimate](diagonal-shear-area-variance.md).
For each fixed scale and fixed finite set of sites the local
moments pass to infinite volume. Applying \(2|w_x w_z|\le
w_x^2+w_z^2\) gives
\[
 \left\|\mathbb E[S_w\mid A,B]\right\|_2^2
     \ \le\ 2\,\tau(H) \sum_x w_x^2,\qquad
 \tau(H)=\sum_{z\in P}\min\!\left\{M(z),4(m^+_{l(H)})^2\right\}.
                                                               \tag{4}
\]
One may take \(A,B\) to consist of all sites with
\(|x_1-x_2|\ge H\) by increasing finite observations and
\(L^2\) martingale convergence; the upper bound is independent
of their size. This order avoids any assumption that the
two infinite halves are independent conditional on the
infinite plane. The same proof works for any symmetric
selection of more distant observed sites. Formula (4)
is for a flat infinite buffer, not for a compact collar
that allows exterior probes next to a lateral return face.

At \(\beta_c\), [continuity of the spontaneous magnetization
for 3D nearest-neighbor Ising](https://arxiv.org/abs/1311.1937)
gives \(m^+_{l}\to0\). Since \(M\) is summable on \(P\),
dominated convergence now proves \(\tau(H)\to0\).
No critical exponent or mixing rate is used. At a fixed
subcritical temperature the usual exponential two-point and
plus-boundary magnetization bounds turn (4) into exponential
decay in \(H\): split the sum over \(|z|\le H\) and its
complement. No rate uniform as \(\beta\uparrow\beta_c\)
is asserted.

## Consequence for the Ward comparison

For a fixed nonzero smooth compact sheet weight at scale \(R\),
the raw variance is \(\asymp R^2\). But for **any**
\(H_R\to\infty\), (4) gives
\[
       \|\mathbb E[S_{w_R}/R\mid A_R,B_R]\|_2\longrightarrow0 .
\]
Thus no bounded multiple of the area-normalized bare sheet
can give a nonzero buffered Ward response, even against
original exterior tests with only a uniform \(L^2\) bound.
The area-order noise is mostly absent from the exterior
marginal; this is a native variance suppression, not an
assumption of magnetic collar inheritance. A smaller
signal could still survive under a different renormalization:
to match an order-one exterior target with \(c_R S_{w_R}\)
the bound requires \(|c_R|R\sqrt{\tau(H_R)}\) not to tend
to zero. The estimate neither supplies the critical rate of
\(\tau\) nor proves that any such amplification has a finite,
correctly normalized closed-surface Ward limit.

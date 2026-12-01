# Free scalar Wick tensor: exact norm, Schmidt tail, and sewing obstruction

## Scope and result

This note is a self-contained free-field calibration of the proposed tensor/crossing bridge. It gives an exact infinite-dimensional tensor whose coefficients occur in the three-dimensional free scalar CFT, computes its Hilbert norm and every Schmidt coefficient, and identifies two explicit ways in which naive sewing fails. It does **not** construct a new constraint on the Ising CFT and does not identify the scalar-power subsector with a closed three-dimensional OPE algebra.

The relevant inspiration in the tensor paper is the factorization of one pairing through two different intermediate-state spaces. Its actual crossing appendix uses a chiral free fermion, formal Laurent coefficients, a central full-contraction identity, and an invertible integral pairing; these are materially stronger structures than ordinary Gaussian Wick factorization. Source: [official crossing appendix](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex). The original proof does not supply bounds on Hilbert norms of the inverse pairing.

**Attribution and status.** Wick/Hermite multiplication, Gaussian-state covariance calculus, the thermal one-mode spectrum, and the Schmidt approximation theorem are standard ingredients. The closed formulas and sewing counterchecks below are derived explicitly for this benchmark; they are not attributed to the tensor paper or claimed as new general Gaussian-state theorems. The cited appendix supplies the chiral factorization inspiration only.

## Exact coefficient tensor

Let $X\sim N(0,1)$, and let $h_n(X)=\operatorname{He}_n(X)/\sqrt{n!}$ be the normalized probabilists' Hermite polynomial. These form an orthonormal basis of $L^2(N(0,1))$. Wick's formula gives the symmetric tensor

\[
C_{abc}=\mathbb E[h_a(X)h_b(X)h_c(X)]
=\frac{\sqrt{a!b!c!}}{r!s!t!},
\qquad
r=\frac{a+b-c}{2},\quad s=\frac{a+c-b}{2},\quad t=\frac{b+c-a}{2},
\]

when $r,s,t$ are nonnegative integers, and $C_{abc}=0$ otherwise. Equivalently,

\[
\sum_{a,b,c\ge0}C_{abc}\frac{x^ay^bz^c}{\sqrt{a!b!c!}}
=\exp(xy+xz+yz).
\]

For the normalized three-dimensional free scalar with $\langle\phi(x)\phi(y)\rangle=|x-y|^{-1}$, the scalar primary $\mathcal O_n=:\!\phi^n\!:/\sqrt{n!}$ has dimension $\Delta_n=n/2$. Its three-point coefficient with $\mathcal O_a,\mathcal O_b$ is exactly $C_{abc}$: the integers $r,s,t$ count contractions between each pair of points. Thus this tensor is genuine CFT three-point data. Derivative operators and descendants appear in the full OPE and are not represented by these three indices.

For $0<q<1$, dress every leg by $q^{N/2}$, where $N|n\rangle=n|n\rangle$:

\[
(T_q)_{abc}=q^{(a+b+c)/2}C_{abc}.
\]

On the scalar-power CFT states this is $e^{-\tau D}$ on each leg with $q=e^{-\tau}$, because $D|n\rangle=(n/2)|n\rangle$.

## Hilbert norm and its threshold

Introduce three oscillator creation operators. The tensor is the Fock vector

\[
|T_q\rangle=\exp\!\left(q(a_1^\dagger a_2^\dagger+a_1^\dagger a_3^\dagger+a_2^\dagger a_3^\dagger)\right)|0\rangle
=\exp\!\left(\tfrac12 a^\dagger A_q a^\dagger\right)|0\rangle,
\]

where $A_q$ has zero diagonal and off-diagonal entries $q$. Its eigenvalues are $2q,-q,-q$. An orthogonal oscillator change of basis diagonalizes this expression. For one oscillator,

\[
\left\|e^{\lambda(a^\dagger)^2/2}|0\rangle\right\|^2
=\sum_{n\ge0}\frac{(2n)!}{2^{2n}(n!)^2}\lambda^{2n}
=(1-\lambda^2)^{-1/2},\qquad |\lambda|<1.
\]

Consequently

\[
Z(q):=\|T_q\|_2^2
=\frac{1}{(1-q^2)\sqrt{1-4q^2}},\qquad 0<q<\tfrac12.
\]

The norm diverges for $q\ge1/2$. Thus the required damping in this particular tensor is $\tau>\log2$, not merely $\tau>0$. This is a threshold for the all-leg scalar-power tensor, not a claimed universal spacetime OPE convergence radius.

## Complete Schmidt spectrum

Normalize the tensor by $Z(q)^{-1/2}$, and split leg 1 from legs 2 and 3. The reduced state of leg 1 is a one-mode Gaussian state. With vacuum quadrature covariance $I/2$, its two diagonal covariance entries are

\[
V_x=\frac{1-q+2q^2}{2(1-q-2q^2)},\qquad
V_p=\frac{1+q+2q^2}{2(1+q-2q^2)}.
\]

For completeness these follow by taking the $11$ entries of

\[
\frac12(I+A_q)(I-A_q)^{-1},\qquad
\frac12(I-A_q)(I+A_q)^{-1}.
\]

A unitary squeeze on leg 1 changes its covariance to $\nu I$, where $\nu=\sqrt{V_xV_p}$; it does not change its eigenvalues. The rotationally invariant Gaussian density matrix is the thermal oscillator density matrix, whose eigenvalues are geometric. Define

\[
\kappa(q)=2\nu
=\sqrt{\frac{1+3q^2+4q^4}{(1-q^2)(1-4q^2)}},\qquad
\zeta(q)=\frac{\kappa(q)-1}{\kappa(q)+1}\in(0,1).
\]

Then every squared Schmidt coefficient of the **unnormalized** tensor is

\[
s_n(T_q)^2=Z(q)(1-\zeta(q))\zeta(q)^n,\qquad n\ge0.
\]

In particular, its best bipartite rank-$R$ approximation has the exact squared relative Hilbert error

\[
\inf_{\operatorname{rank}B\le R}\frac{\|T_q-B\|_2^2}{\|T_q\|_2^2}=\zeta(q)^R.
\]

The Schatten-type quantity suggested by norm-sensitive asymptotic spectra is likewise explicit:

\[
F_\alpha(T_q):=\operatorname{Tr}[(T_qT_q^\dagger)^\alpha]
=Z(q)^\alpha\frac{(1-\zeta(q))^\alpha}{1-\zeta(q)^\alpha},\qquad \alpha>0.
\]

Every $q>0$ has infinite Schmidt rank. At any fixed per-leg cutoff $M$, all positive-$q$ tensors are related by invertible diagonal maps on their three legs. Therefore every invariant that depends only on mutual unrestricted tensor restriction is identical at that fixed cutoff, while $Z(q)$, $F_\alpha(T_q)$, and the approximation tail vary. An infinite-dimensional inverse diagonal map is unbounded; the finite-dimensional equivalence must not be promoted to an unrestricted bounded-Hilbert-space equivalence.

### Independent numerical check

Using exact factorial coefficients and a per-leg cutoff $0\le a,b,c<30$, then computing the singular values of the $30\times900$ flattening, gives:

| $q$ | Exact $Z(q)$ | $\zeta(q)$ | Maximum absolute error of first 8 squared singular values |
|---|---:|---:|---:|
| 0.1 | 1.0309300264238965 | 0.020202102684832163 | $2.3\times10^{-16}$ |
| 0.25 | 1.2316805742712018 | 0.13348433680964056 | $6.7\times10^{-16}$ |
| 0.4 | 1.9841269841269846 | 0.3916409666381097 | $1.9\times10^{-13}$ |

These numerical values check the closed formula; the analytic proof above establishes the infinite tail.

There is also a simple **rigorous coefficient-cutoff bound**, independent of the SVD. Let $P_M$ retain oscillator degrees $0,\ldots,M-1$. For any $q<q'<1/2$, every omitted tensor entry has $a+b+c\ge M$, so positivity of the coefficient squares gives

\[
\|(1-P_M^{\otimes3})T_q\|_2^2
\le (q/q')^M Z(q').
\]

Dividing by $Z(q)$ gives a certified relative squared error. This bound is uniform for $q$ in any compact subinterval of $(0,1/2)$ after fixing $q'$ above that interval. It avoids inferring an infinite-tensor statement solely from the observed stability of a finite SVD.

## Sewing obstruction before any cutoff

The same Hilbert metric cannot be used blindly after all-leg damping. Contracting two dressed tensors inserts a number-operator semigroup in the internal leg:

\[
\sum_k(T_q)_{abk}(T_q)_{cdk}
=q^{(a+b+c+d)/2}\sum_kq^kC_{abk}C_{cdk}
=q^{(a+b+c+d)/2}\langle h_ah_b,q^N(h_ch_d)\rangle.
\]

This is not the original four-point Gaussian moment. For $(a,b,c,d)=(1,1,2,2)$, the two pairings give

\[
S_q=q^3(1+4q^2),\qquad
U_q=q^3(2q+3q^3),
\]

and hence

\[
S_q-U_q=q^3(1-q)(3q^2-q+1)>0\quad(0<q<1).
\]

There is no cutoff in this calculation: the relevant products have finite degree. To recover the original algebraic crossing identity from two $T_q$'s one must contract the internal leg with inverse metric $q^{-N}$, or derive a genuine channel-dependent geometric sewing rule. The inverse metric is unbounded for $q<1$. Thus a regulator that makes the OPE coefficient tensor Hilbert-Schmidt does not automatically preserve crossing with the ordinary Hilbert contraction. This is an exact obstruction to a naive transfer, not a violation of CFT crossing.

## Cutoff obstruction with the correct undamped metric

The Gaussian polynomial algebra satisfies

\[
\mathbb E[h_ah_bh_ch_d]
=\sum_{k\ge0}C_{abk}C_{cdk}
=\sum_{k\ge0}C_{ack}C_{bdk}.
\]

For external degrees at most $M$, internal degree $2M$ suffices. An internal cutoff equal to the external cutoff need not suffice. At $M=L=2$, the external tuple $(1,1,2,2)$ has

\[
\sum_{k=0}^2C_{11k}C_{22k}=5,\qquad
\sum_{k=0}^2C_{12k}^2=2.
\]

The omitted $k=3$ term in the second pairing is $C_{123}^2=3$, restoring equality. Equivalently the projected product $f\star g=P_2(fg)$ has associator

\[
(h_1\star h_1)\star h_2-h_1\star(h_1\star h_2)=3h_2.
\]

For any cutoff $L$, set $Q_L=1-P_L$, $f_{ab}=h_ah_b$, and $\tau_{ab}=\|Q_Lf_{ab}\|$. The exact channel residual obeys

\[
|S_L-U_L|\le\tau_{ab}\tau_{cd}+\tau_{ac}\tau_{bd}.
\]

Indeed the two discarded tails are inner products of the $Q_Lf$'s. Their full matrix is positive semidefinite. This gives an explicit error audit for any truncated free-field crossing test. It is a statement about the finite-mode Gaussian polynomial algebra, not a replacement for the cross-ratio-dependent CFT block expansion.

## Product extension and the actual transfer target

For $m$ independent Gaussian coordinates, the coefficient tensor is a tensor product $\bigotimes_{j=1}^mT_{q_j}$. Its norm and $F_\alpha$ multiply, while its normalized Schmidt law is a product of geometric distributions. Since

\[
\log Z(q)=3q^2+O(q^4),\qquad \zeta(q)=2q^2+O(q^4),
\]

an infinite product with $0<q_j<1/2$ defines a finite-norm vector when $\sum_jq_j^2<\infty$. For $0<\alpha<1$, its normalized $F_\alpha$ is finite precisely when $\sum_jq_j^{2\alpha}<\infty$ (apart from finitely many fixed modes, which cause no issue). Thus Hilbert convergence alone does not supply the Schatten tail needed by norm-sensitive tensor monotones.

The usable lesson is concrete: specify the common sewing pairing and its inverse norm **before** introducing a regulator or a tensor price, then keep both the propagator transformation and the discarded-state tail explicit. The chiral fermion theorem achieves an exact integral factorization using additional locality and pole-order structure. The calculation here shows exactly which parts of an analogous Hilbert-space construction still need to be proved in three dimensions.

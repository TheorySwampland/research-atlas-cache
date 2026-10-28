# An intrinsic smooth SU(2)+1 split with a full cross-block error budget

Date: 2026-10-28. Continuation after `3849a09b2b61bb6bf30c028093dedc8b27f6e213`. This note constructs a configuration-dependent block projector, controls its derivatives without dividing by an internal SU(2) eigenvalue gap, and sharpens the previous absolute approximation to the true cross-block displacement. The companion [quantum tube estimate](su3-intrinsic-quantum-tube.md) uses these bounds in the original physical form. No positive eigenstate or sign of a binding correction is obtained.

## 1. Configuration cone and canonical projector

Use the trace metric on nine traceless Hermitian 3 by 3 matrices. Regard their coefficients as a real 9 by 8 matrix x. Let

\[
C=x^t x,\quad q_1=R^2=\|x\|_{\rm op}^2,\quad
r=\operatorname{Tr}C-q_1.
\tag{1}
\]

On r<q_1/4, the largest eigenvalue of C is simple. Choose a unit eigenvector b locally and put B=sum_a b_a t^a. Thus Tr B=0, Tr B^2=1. Only the sign of b is undetermined. Define the conjugacy-invariant set

\[
\mathcal O=\{\pm U\operatorname{diag}(1,1,-2)U^*/\sqrt6:U\in SU(3)\}
\]

and the open cone

\[
\Omega=\{R>0,\ r< R^2/4,\ \operatorname{dist}_{HS}(B,\mathcal O)<1/8\}.
\tag{2}
\]

The definition is independent of the sign. There is a unique eigenvalue beta of B having largest absolute value; it is the singleton separated from the two eigenvalues near the repeated pair. Weyl's elementary Hermitian eigenvalue bound, applied to a member of O within 1/8, gives

\[
\gamma:=\min_{j\ne *}|\beta-\beta_j|
\ge\sqrt{3/2}-1/4>\sqrt3/2.
\tag{3}
\]

The internal difference beta_2-beta_3 is allowed to vanish. Define P to be the rank-one spectral projector of this singleton. Equivalently P is the top spectral projector of B^2. In fact there is an explicit formula with no internal-gap denominator:

\[
\boxed{
P(X)=\frac{B^2+\beta B+(\beta^2-1/2)I_3}{3\beta^2-1/2}.
}
\tag{4}
\]

The denominator is the product of the two singleton gaps and is positive. Formula (4) follows by evaluating (B-beta_2 I)(B-beta_3 I), using beta_2+beta_3=-beta and beta_2 beta_3=beta^2-1/2. Under B->-B also beta->-beta, so the expression is unchanged. The largest eigenvalue of B^2 is simple even at an exact internal double eigenvalue. Local definitions therefore glue into a globally smooth P on Omega; no choice of a global eigenvector or a global SU(3) frame is required.

For constant gauge g and spatial rotation O,

\[
P(gXg^*)=gP(X)g^*,\qquad P(OX)=P(X).
\tag{5}
\]

Thus the actual color split is intrinsic and preserves the ordinary rotation covariance of scalar functions constructed from it. It is homogeneous of degree zero under positive rescaling of X.

A useful exact formula for the orbit distance is

\[
\operatorname{dist}(B,\mathcal O)^2=2-\sqrt6\|B\|_{\rm op}.
\tag{6}
\]

Indeed a repeated-eigenvalue unit matrix is plus or minus (I-3p)/sqrt(6), where p is rank one. Maximizing its trace pairing with B over p gives sqrt(3/2)||B||_op. Near O the selected absolute eigenvalue is simple, so (6) is smooth as a function of X. In particular neither the internal double eigenvalue nor a repeated lower covariance eigenvalue causes a differentiability problem.

## 2. Uniform first and second derivatives

All tangent norms below are the ambient Euclidean/trace norms of the complete 72-coordinate configuration. For arbitrary variations u,v,

\[
\boxed{
\|DP(X)[u]\|_{HS}\le\frac4R\|u\|,
\qquad
\|D^2P(X)[u,v]\|_{HS}\le\frac{128}{R^2}\|u\|\|v\|.
}
\tag{7}
\]

Only the outer covariance gap and the singleton color gap enter these constants. Here are details sufficient to keep the factors and the degeneracies explicit.

Since q_2<=r, q_1-q_2>=3R^2/4. The perturbation of C obeys

\[
\|DC[u]\|_{\rm op}\le2R\|u\|,\qquad
\|D^2C[u,v]\|_{\rm op}\le2\|u\|\|v\|.
\]

Differentiate Cb=q_1b and b^tb=1 on any local sign patch. The reduced inverse on b-perpendicular gives

\[
\|DB[u]\|_{HS}=\|Db[u]\|\le\frac8{3R}\|u\|.
\tag{8}
\]

For the second derivative, the perpendicular component is bounded by

\[
\frac4{3R^2}\left(\frac{64}{3}+2\right)\|u\|\|v\|
=\frac{280}{9R^2}\|u\|\|v\|.
\]

This uses |Dq_1[u]|<=2R||u|| and differentiates the eigenvector equation twice; the mixed second derivative of q_1 multiplies b and disappears after the perpendicular projection. Normalization gives b^tD^2b[u,v]=-Db[u]^tDb[v], of absolute value at most 64||u||||v||/(9R^2). Consequently

\[
\|D^2B[u,v]\|_{HS}\le\frac{40}{R^2}\|u\|\|v\|.
\tag{9}
\]

For completeness the spectral-projector differentiation needed here is finite dimensional. Differentiate [B,P]=0 and P^2=P. The first derivative is off-diagonal between P and 1-P, and in a B eigenbasis its entries divide the corresponding entries of DB by a singleton gap. Hence ||DP||_HS<=||DB||_HS/gamma. The diagonal part of the second derivative is bounded by 2||DP[u]||||DP[v]||. Its off-diagonal part, obtained by differentiating the commutator again, is at most

\[
\frac4{\gamma^2}\|DB[u]\|\|DB[v]\|+
\frac1\gamma\|D^2B[u,v]\|.
\]

Adding these estimates yields

\[
\|D^2P[u,v]\|\le\frac6{\gamma^2}\|DB[u]\|\|DB[v]\|
+\frac1\gamma\|D^2B[u,v]\|.
\]

Equations (3), (8), (9) imply (7): 16/(3sqrt(3))<4 and 512/9+80/sqrt(3)<128. The derivative of R itself has norm one, by the simple singular-value formula DR[u]=<xb/R,u b>.

These elementary identities are the finite-dimensional isolated-projection calculus. A background account is Antoine Levitt's [time-independent perturbation theory, Theorem 7.1 and its isolated-cluster extension](https://www.imo.universite-paris-saclay.fr/~antoine.levitt/blog/quantum-mechanics/sec_perturbation_indep.html). The BFSS cone, constants and sign-free construction above are established here rather than imported as a black-box estimate.

## 3. Block projection and the genuinely transverse error

Write Q=I_3-P, and define all nine rows of the block part and the remainder by

\[
X_I^{\rm bd}=PX_IP+QX_IQ,\qquad
Y_I=PX_IQ+QX_IP,
\quad d(X)^2=\sum_I\|Y_I\|_{HS}^2.
\tag{10}
\]

The same split is used for every row. Each X_I^bd is traceless and is in one u(2) plus u(1) block inside su(3). Unlike the preceding approximation, no internal row or small block-diagonal covariance direction is discarded. In particular

\[
\|X-X^{\rm bd}\|^2=d(X)^2.
\]

The previous [exact dominant-color identity](su3-dominant-color-defect.md), applied in a covariance basis, says

\[
V_B-\Phi(q)=\frac{R^2-r}{2}\sum_{i>1}q_i\|[B,B_i]\|^2
+\frac32\left\|\sum_{i>1}q_i(B_i^2+B^2-2I/3)\right\|^2.
\tag{11}
\]

The first commutator vanishes on the leading row RB. On each remaining row its off-block entries have eigenvalue gaps at least gamma, and its block-diagonal commutator contributes an additional nonnegative term. Therefore

\[
\sum_{i>1}q_i\|[B,B_i]\|^2
=\sum_I\|[B,X_I]\|^2\ge\gamma^2d(X)^2.
\]

Using r<=R^2/4 and gamma^2>=3/4 in (11) gives the pointwise, full-potential estimate

\[
\boxed{V_B(X)-\Phi(q(X))\ge\frac9{32}R^2d(X)^2
\quad(X\in\Omega).}
\tag{12}
\]

In this cone Phi=sum_{2<=i<j<=8}q_iq_j>=0. Neither angular momentum, Gauss law nor a fast-vacuum assumption is needed for (12).

To connect this with the existing threshold theorem, impose the exact small-excess assumptions (4) of the dominant-color note on either equal-angular ray. That note gives

\[
R^2\ge32q_*,\quad r<5q_*,\quad
\operatorname{dist}(B,\mathcal O)^2\le\frac{12\delta}{R^2q_*},\quad
0\le V_B-\Phi\le\delta.
\tag{13}
\]

Since delta<=(k-1)q_*^2/64 with k=2 or3, its distance bound is at most 3/256<1/64, and r/R^2<5/32<1/4. Thus the whole specified near-threshold set lies inside Omega, not just a selected subfamily. Equation (12) now proves

\[
\boxed{
\|X-X^{\rm bd}\|^2\le\frac{32\delta}{9q_1}
\le\frac{128\delta^2}{9J^2}.
}
\tag{14}
\]

The last step uses the established q_1>=J^2/(4delta). This is a sharper cross-block estimate than 40delta/q_* because the new approximation retains all slow block degrees of freedom. It is not a stronger claim that the retained block equals a fixed internal equilibrium tuple. At fixed J the actual off-block error is O(delta/J), while the internal shape can still move at its previously proved larger scale.

If e=xb/R is the leading unit spatial singular vector, then sum_I e_I X_I=RB and [P,B]=0. Consequently

\[
\sum_I e_IY_I=0.
\tag{15}
\]

This identifies the eight transverse spatial directions and the four real off-block color directions algebraically. It is not a claim that (10) is already a complete quantum coordinate chart with unit Jacobian.

## 4. A regular geometric connection, with the entire fermion fiber

There is no need to diagonalize the two-dimensional internal block. Define the anti-Hermitian traceless one-form

\[
K=[dP,P],\qquad \nabla^P=d-K
\]

on the trivial fundamental color bundle. Since [[dP,P],P]=dP, this connection makes P parallel. Its curvature is

\[
\mathcal F^P(u,v)=[DP[u],DP[v]],
\]

as follows by differentiating K and using P dP P=0. In particular

\[
\boxed{\|K[u]\|_{HS}\le4\|u\|/R,\qquad
\|\mathcal F^P(u,v)\|_{HS}\le32\|u\|\|v\|/R^2.}
\tag{16}
\]

This is the geometric connection of the color split, not a computation of the Berry curvature of an interacting fast ground state. It can have nonzero curvature, so no globally flat gauge has been asserted.

There is also an explicit full-Clifford lift. For an anti-Hermitian trace-zero 3 by 3 K with eigenvalues i kappa_a, the real adjoint action has three rotation frequencies |kappa_a-kappa_b| and two zero directions. There are sixteen copies on the full real Majorana label space. The spin-lift generator sigma_F(K) therefore obeys

\[
\|\sigma_F(K)\|\le8\sum_{a<b}|\kappa_a-\kappa_b|
=16(\kappa_{\max}-\kappa_{\min})
\le16\sqrt2\|K\|_{HS}.
\tag{17}
\]

Both fermion parities and all 128 real Majoranas are retained. Thus the lifted connection A_F=sigma_F(K) satisfies, for a unit direction u, ||A_F[u]||<=64sqrt(2)/R. Summing over all 72 original coordinate derivatives gives

\[
\sum_{a=1}^{72}\|A_{F,a}\|^2\le589824/R^2.
\tag{18}
\]

For a smooth spinor phi supported in Omega, put D_F=d-A_F. For every 0<epsilon<1, the original kinetic form satisfies

\[
\frac12\|d\phi\|^2\ge\frac{1-\epsilon}{2}\|D_F\phi\|^2
-294912(\epsilon^{-1}-1)\int R^{-2}|\phi|^2.
\tag{19}
\]

This is the elementary square inequality applied to dphi=D_F phi+A_F phi. It bounds the cost of this geometric splitting in the actual ambient kinetic form. It does not change coordinates or identify D_F with the final slow-fast differential operator; any coordinate Jacobian and off-block momentum elimination remain separate tasks.

## 5. A Lipschitz normal distance for invariant localization

For fixed P, the off-block map is N_P(A)=(A-SAS)/2, S=I-2P. It is an orthogonal Hilbert--Schmidt projection. Its derivative is

\[
DN_P[\dot P]A=\dot P A S+S A\dot P,
\quad\|DN_P[\dot P]A\|_{HS}\le2\|\dot P\|_{HS}\|A\|_{HS}.
\]

Since |X|<=sqrt(5)R/2 on Omega, (7) implies

\[
\boxed{\|DY(X)[u]\|\le(1+4\sqrt5)\|u\|<10\|u\|,
\qquad |\nabla d|\le10\text{ a.e.}}
\tag{20}
\]

The map Y is smooth; its norm is Lipschitz and need not be differentiated at zero. The companion chooses cutoffs constant near d=0, so their ordinary derivatives are smooth there. All scalars R,d and the orbit distance are gauge- and ordinary-rotation-invariant. The nonlocal physical superspin projector is not claimed to commute with these cutoffs.

## Boundary

The new result removes the internal-eigenvalue-gap singularity from the selected color split, upgrades the classical estimate to the genuine off-block scale, and supplies explicit first/second derivative and full-fermion connection budgets. It uses no sharp quantum threshold theorem or unknown eigenstate moment. The classical use of delta is not transferred silently to a quantum expectation: a supersymmetric quantum state can have large cancelling bosonic and Yukawa contributions. Quantum localization is derived separately in the companion from the full form.

No numerical example, spectrum calculation, independent review or machine verification is included. This is a new analytic deduction using the pinned exact quartic defect and elementary projector differentiation. The original all-rank point-spectrum question and the signed quantum binding correction remain open in this attempt.

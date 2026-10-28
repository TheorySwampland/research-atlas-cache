# A shrinking fast tube with a strong Hamiltonian source

## Result

A single smooth, logarithmically widened fast tube can be inserted into the actual ordered binary frame with a small **strong Hamiltonian source** and every fixed polynomial radius weight. Its transverse width tends to zero at infinity. There is no position-moment premise and no projection onto a fast oscillator level.

Let the original physical BFSS Hamiltonian, or an ordinary canonical product with total rank budget at most N, be

\[
H=-\tfrac12\Delta+V+W\ge0,\qquad
\rho=(1+|X|^2)^{1/2},\qquad t=V/\rho,
\]
\[
P_E=\mathbf1_{[0,E]}(H),\quad
C=4\sqrt{2N(N^2-1)}+E+\tfrac1{32},\quad T=8C/3.
\tag{1}
\]

The radius contains all actual kinetic coordinates, including free centers when present. Set D equal to their dimension. On a nontrivial component D>=9. The preceding global theorem supplies the two bounded maps

\[
\|e^{(t-T)_+/4}P_E\|\le\sqrt2,
\qquad
\|\rho^{-1/2}e^{(t-T)_+/4}\nabla P_E\|\le4\sqrt C.
\tag{2}
\]

Take a smooth scalar frame a_j, allowing its original continuous label measure, supported in actual binary gap charts. Suppose

\[
\sum_j|a_j|^2\le1,\qquad
\sum_j|\nabla a_j|^2\le K^2/\rho^2.
\tag{3}
\]

For the parent ordered-root frame with a smooth exterior cutoff at R>=1, the pinned smooth spectral-cut construction gives K<=c(1+N^{3/2}), with c depending only on the fixed scalar profiles. We keep the full label measure; j is not a new physical coordinate.

Let tau_j be the actual off-block radius. For the parent frame set

\[
A=1024N^3,\qquad x_j=\rho\tau_j^2/A.
\tag{4}
\]

On the support of a_j and its derivatives, t>=x_j. The adapted-child variant, with A depending on the child, is stated below.

Choose once a smooth nonincreasing F, equal to one on (-infinity,1] and zero on [2,infinity), with 0<=F<=1, |F'|<=4 and |F''|<=24. For L>=0 put

\[
\Theta(\rho)=T+L+(\log\rho)^2,\qquad
\chi_j=F(x_j/\Theta).
\tag{5}
\]

The products chi_j a_j are globally smooth on the original configuration space. For every fixed s>=0, the same gate obeys

\[
\boxed{\left\|(\rho^s(1-\chi_j)a_jP_E)_j\right\|
\le\sqrt2 e^{s^2}e^{-L/4}.}
\tag{6}
\]

For every original charge label alpha,

\[
\boxed{\left\|(\rho^s[Q_\alpha,\chi_j]a_jP_E)_j\right\|
\le128e^{(s+1)^2}e^{-L/4},}
\tag{7}
\]
\[
\boxed{\left\|(\rho^s[H,\chi_j]a_jP_E)_j\right\|
\le1024e^{(s+1)^2}(D+K+\sqrt C)e^{-L/4}.}
\tag{8}
\]

The commutator in (8) acts on a_j P_E, so it includes the cross term involving the derivative of a_j. It is not a formal derivative of an earlier first-order residual. The assertions are from the complete spectral subspace to the actual summed copy space, uniformly in its dimension and labels.

The retained support is

\[
\boxed{\tau_j^2<\frac{2A}{\rho}
       \{T+L+(\log\rho)^2\}.}
\tag{9}
\]

For fixed rank and L, its width is O((1+log rho)/sqrt(rho)) at infinity. The square logarithm is deliberate: one and the same gate pays **all fixed polynomial weights**, although the constants in (6)--(8) are not uniform as s grows.

For E=B/(2N), fixed B, D=O(N^2), and the parent smooth frame, choosing

\[
L_N=4(M+2)\log N,
\qquad M>0,
\tag{10}
\]

makes (8) O_{B,s}(N^{-M}), and (6)--(7) O_s(N^{-M-2}). No external lower bound of order N^{9/2} is needed to state these errors: the transverse width itself adapts to the radius. The retained region can still be broad at moderate radius and remains unbounded.

## 1. Exact gap geometry and two derivatives

The ordered-root geometry has a selected-axis matrix X_e, a proper spectral projection P, and an ordered block gap

\[
g\ge r/(16N^{3/2}),\qquad r=|X|\ge1.
\]

The off-block tuple is

\[
Z_i=PX_i(I-P)+(I-P)X_iP,\quad i\ne e,
\qquad \tau^2=\sum_{i\ne e}\|Z_i\|_{HS}^2.
\tag{11}
\]

The selected component itself has no off-block part. Diagonalization of X_e is only used pointwise. The original kinetic operator is not changed. Its scalar potential satisfies

\[
V\ge\tfrac12g^2\tau^2
 \ge r^2\tau^2/(512N^3).
\]

Since r^2/rho^2>=1/2 on r>=1, this proves t>=x in (4).

Here are dimension-free projection derivatives at each open gap. Choose a constant scalar c in the middle of that local gap. Differentiating the vertical resolvent integral for the lower spectral projection gives, for Hermitian directions Y,Z,

\[
\|DP[Y]\|_{op}\le g^{-1}\|Y\|_{HS},
\qquad
\|D^2P[Y,Z]\|_{op}\le4g^{-2}\|Y\|_{HS}\|Z\|_{HS}.
\tag{12}
\]

Indeed the first differentiated integral is bounded by
(2pi)^{-1} integral_R ((g/2)^2+s^2)^{-1} ds=1/g.
The second has two ordered resolvent products and is bounded by
8/(pi g^2)<4/g^2. The original resolvent integral is understood as a symmetric improper integral; both differentiated integrals converge absolutely. The scalar c is fixed while differentiating locally. No eigenvector derivative at an internal degeneracy is used.

For the tuple in (11), the projection derivative and four-term product rule yield

\[
\|DZ\|_{op}\le\ell_N:=\sqrt{1+4096N^3},
\qquad
\|D^2Z\|_{op}\le8192N^3/r.
\tag{13}
\]

For example the second derivative is bounded by 8/g+20r/g^2; substituting the gap proves (13). Let G=tau^2. Since tau<=r,

\[
|\nabla G|\le2\tau\ell_N,
\qquad \|D^2G\|_{op}\le32768N^3.
\tag{14}
\]

The bound for G is smooth even at tau=0. In particular no derivative of the square-root norm is required for the gate.

Using |nabla rho|<=1 and |Delta rho|<=D/rho, equations (13)--(14) give

\[
|\nabla x|^2\le40\rho x+2x^2/\rho^2,
\qquad
|\Delta x|\le40D\rho+6Dx/\rho^2.
\tag{15}
\]

For the Laplacian, the intermediate bound is
32D rho+9 sqrt(x/rho)+Dx/rho^2. Apply
sqrt(x/rho)<= (rho+x/rho^2)/2. The numerical room in (15) is intentional; sharp constants are not needed.

## 2. The radius dependence and the full Laplacian of the gate

Write a=T+L. It is at least eight for N>=2. With ell=log rho,

\[
\frac{|\nabla\Theta|}{\Theta}\le\frac1\rho,
\qquad
\frac{|\Delta\Theta|}{\Theta}\le\frac D{\rho^2}.
\tag{16}
\]

For the first inequality use 2ell/(a+ell^2)<=a^{-1/2}. For the second use
Delta Theta=2|nabla ell|^2+2ell Delta ell,
|nabla ell|<=rho^{-1}, |Delta ell|<=D rho^{-2}, and
2/a+D/sqrt(a)<=D. Thus the free-center and spectator derivatives in Theta are included.

Let q=x/Theta. All derivatives of F(q) are supported where 1<=q<=2. On that region (15)--(16) imply

\[
|\nabla q|\le9\sqrt{\rho/\Theta}+5/\rho,
\qquad
|\nabla q|^2\le256(\rho/\Theta+\rho^{-2}),
\]
\[
|\Delta q|\le64D(\rho/\Theta+\rho^{-2}).
\tag{17}
\]

For clarity, the complete second-derivative identity is

\[
\Delta q=\frac{\Delta x}{\Theta}
 -\frac{2\nabla x\cdot\nabla\Theta}{\Theta^2}
 -q\frac{\Delta\Theta}{\Theta}
 +2q\frac{|\nabla\Theta|^2}{\Theta^2}.
\]

No radial or mixed derivative is discarded. Applying the two bounds on F and D>=9 gives

\[
\boxed{|\nabla\chi|\le64(\sqrt{\rho/\Theta}+\rho^{-1}),
\qquad
|\Delta\chi|\le1024D(\rho/\Theta+\rho^{-2}).}
\tag{18}
\]

Both bounds are zero off the transition set. Smooth extension of chi a through the chart boundary uses the actual smooth spectral-cut frame: near a crossing of its cut, its determinant factor is identically zero. On the support of a or its derivatives the selected gap is open with the stated uniform bound. Multiplication is also zero near the original spatial origin because of the exterior cutoff.

## 3. One tail controls every polynomial weight

Set f(t)=(t-T)_+/4. Wherever 1-chi_j or a derivative of chi_j is nonzero on the frame support,

\[
t\ge x_j\ge\Theta,
\qquad
e^{-f(t)}\le e^{-L/4}e^{-(\log\rho)^2/4}.
\tag{19}
\]

For every real p,

\[
\sup_{\rho\ge1}\rho^p e^{-(\log\rho)^2/4}
 =e^{(p_+)^2}.
\tag{20}
\]

This is the elementary maximization of p y-y^2/4 for y>=0. Equations (2), (3), (19), and (20) prove (6) without summing operator norms separately over the labels.

The exact scalar Clifford symbol is
||[Q_alpha,chi](X)||=|nabla chi(X)|/sqrt(2).
Apply (18), (19), and (20), and use Theta>=a>=8. The two radial powers needed are s+1/2 and s-1. They are at most s+1. This gives (7), with room in its coefficient.

For the strong Hamiltonian commutator, retain all terms:

\[
[H,\chi_j](a_ju)
=-a_j\nabla\chi_j\cdot\nabla u
 -(\nabla\chi_j\cdot\nabla a_j)u
 -\tfrac12a_j(\Delta\chi_j)u.
\tag{21}
\]

The potential and Yukawa terms commute with a scalar gate. In the first term use the second map in (2). Its two remaining scalar powers are rho^{s+1}/sqrt(a) and rho^{s-1/2}. The resulting bound is at most
512 sqrt(C) exp((s+1)^2) exp(-L/4).

For the second term use the square sum of frame gradients in (3). Its bound is at most
256 K exp((s+1)^2) exp(-L/4).

For the final term use the first map in (2) and the Laplacian bound in (18). Its bound is at most
1024 D exp((s+1)^2) exp(-L/4).
The sum proves (8). In particular the proof pays the moving spectral projection twice, as required by H, and not only once as required by Q.

## 4. Original operator domain and ordered source

Use the smooth spectral-cut frame rather than merely Lipschitz ordered eigenvalue factors. Its higher derivative bounds are finite at each fixed rank. After the exterior cutoff they give a finite square-summed bound for Delta a_j of the form c_{N,2}rho^{-2}. Together with (2)--(3), this puts (a_j u)_j in the direct-sum D(H) for u in Ran P_E. This qualitative domain statement does not enter the rank-explicit coefficient of the new error (8).

Local multiplication and the distributional identity (21) show that H(chi_j a_j u) is in the summed L2 space. Gauge invariance is retained. Testing against the original compact physical operator core places the vector in the adjoint domain; essential self-adjointness then gives the original D(H), not another realization. The same argument identifies the commutator with its strong L2 extension. The estimates for s>0 follow by closedness of the radius multiplier. No positive radius moment of u is needed.

Writing A_Ru=(a_ju)_j and G_{R,L}u=(chi_ja_ju)_j, the exact ordered identities are

\[
Q_\alpha^\oplus G_{R,L}-G_{R,L}Q_\alpha
=\chi(Q_\alpha^\oplus A_R-A_RQ_\alpha)
 +([Q_\alpha,\chi_j]a_j)_j,
\]
\[
\boxed{H^\oplus G_{R,L}-G_{R,L}H
=\chi(H^\oplus A_R-A_RH)+([H,\chi_j]a_j)_j.}
\tag{22}
\]

The root localization source remains on the right. Equation (8) pays only the second term. In particular it does not erase a frame derivative, differentiate an unknown raw residual, or assert exact low spectral support for the changed coefficient.

For an exact point input Hu=q^2u, its strong new source is therefore exactly the gated old root source plus (21). For a whole spectral band, (22) is an operator identity on that input band. An exact slice unitary may be applied afterward, with the complete transformed Hamiltonian retained; replacing that Hamiltonian by its slow part is not part of this theorem.

If sum_j |a_j|^2=eta_R^2 is the original exterior cutoff, then

\[
0\le\|\eta_Ru\|^2-\|G_{R,L}u\|^2
\le2e^{-L/2}\|u\|^2.
\tag{23}
\]

The proof bounds 1-chi_j^2 by the same deleted-set indicator used in (6). This captures whatever exterior norm the input has. It supplies no positive lower bound on that exterior norm.

## 5. Spectator-adapted active child

Let the chosen child have rank n and radius r_a, and let z contain all other bosonic coordinates. On the actual active support suppose

\[
r_a^2\ge R_0^2+\delta^2|z|^2,
\qquad R_0\ge1,\qquad0<\delta<=1.
\]

With the full rho^2=1+r_a^2+|z|^2 this gives
r_a^2>=delta^2 rho^2/(1+delta^2). Set

\[
A_j=1024n^3\delta^{-2},\qquad x_j=\rho\tau_j^2/A_j.
\tag{24}
\]

The child's actual gap g>=r_a/(16n^{3/2}) and V_total>=V_child again imply t_total>=x_j. Projection and tuple derivatives are calculated in the child variables; (13)--(14) hold with n and r_a. Since A_j>=1024n^3, the same estimates (15)--(18) hold, with D the full kinetic dimension. All spectator derivatives in rho and Theta remain included.

Thus (6)--(8) apply with the actual frame-gradient budget K, the full parent C, and the width (9) with A_j. No child is assigned the spectral support of its parent: the input must belong to the genuine low spectral subspace of the total product at the moment this operation is used. An arbitrary forced descendant does not satisfy that premise merely by having a small unweighted source.

## Boundary

The proof gives a shrinking spatial tube and a strong original Hamiltonian source together. It does not prove a homogeneous equation after cutoff, fast-ground occupation, independent slow/fast energy smallness, or a source estimate after an unexamined nonlocal projection. The tube remains unbounded and does not distinguish exact spectral atoms from continuum.

The logarithmic enlargement is not cosmetic. A fixed multiple of rho^{-1/2} would give an exponential probability debit independent of rho, while the differentiated gate grows with rho. A fixed unweighted tail estimate would not pay the resulting source without a position moment. The square logarithm is exactly what pays every fixed radial source weight in (19)--(20).

This is a forward analytical derivation, with no matrix example, rank scan, or independent audit stage.

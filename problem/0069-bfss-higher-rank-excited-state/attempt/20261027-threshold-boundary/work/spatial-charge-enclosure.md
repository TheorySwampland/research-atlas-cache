# Spatial localization and a complete finite-ball lower enclosure

Date: 2026-10-28. Cache batch: 008. Status: analytic deductions for the specified undeformed physical BFSS operator. No actual finite-matrix inequality or eigenvalue exclusion is evaluated. Independent review remains outstanding.

## Purpose and input

The preceding [compact charge certificate](compact-charge-certificate.md) bounds the auxiliary form

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+\tau\langle u,\mathcal O u\rangle,
\qquad \mathcal O=-\Delta+|X|^2+1,
\tag{1}
\]

by complete Hermite matrices. Its occupation cutoff pays a noncommuting charge error. This note instead uses scalar **physical position** cutoffs, for which that error has an exact localization identity. A separate bounded-domain argument controls all omitted Laplacian modes. Neither argument assumes a numerical eigenstate moment, a limiting absorption principle, or an exterior inverse bound.

Fix rank \(N\ge2\), \(D=9(N^2-1)\), and the full gauge-singlet Hilbert space with its entire Clifford module. Let Q be one real-unit-spinor undeformed supercharge, with \(Q^2=H_N\) on physical states. The canonical formula and closed realization are the source [charge algebra](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/02-algebra.tex), `eq:deformed-charge` at h=1,m=0 and `lem:domains`. Write

\[
Q=Q_{\rm kin}+V_Q(X),\quad
Q_{\rm kin}(p)^2=|p|^2I/2,\quad
V_Q^2=V_B I,\quad
\|V_Q(X)\|\le |X|^2,
\tag{2}
\]

and retain the full Yukawa bound proved in [batch 007](charge-occupation-localization.md),

\[
\|V_F(X)\|\le c_N|X|,\qquad
c_N=4\sqrt{2N(N^2-1)}.
\tag{3}
\]

Only this algebra/domain input and the directly proved polynomial bounds are used for the enclosure. The stronger research-chain moment premise enters only the [companion point-spectrum application](finite-radius-charge-exclusion.md).

IMS localization and the min--max principle are standard mechanisms; the claim here is the explicit BFSS constants, complete treatment of the first-order off-diagonal term, and combination into a convergent lower enclosure. General spectral computation by finite sections is background, not a novelty claim; compare Colbrook, [Computing Spectral Measures and Spectral Types](https://doi.org/10.1007/s00220-021-04072-4), CMP 384 (2021). No result from that article is needed without proof below.

## Exact scalar localization

For \(R>0\), let \(r=|X|\) and define the Lipschitz angle

\[
\vartheta_R(r)=
\begin{cases}
0,&r\le R,\\
\pi(r-R)/(2R),&R<r<2R,\\
\pi/2,&r\ge2R.
\end{cases}
\qquad \chi_R=\cos\vartheta_R,\quad \xi_R=\sin\vartheta_R.
\tag{4}
\]

Then \(\chi_R^2+\xi_R^2=1\), \(\chi_Ru\) has zero trace on \(\partial B_{2R}\), and \(\xi_Ru\) vanishes in \(B_R\). All multipliers are gauge invariant. Almost everywhere,

\[
|\nabla\chi_R|^2+|\nabla\xi_R|^2
=\frac{\pi^2}{4R^2}\mathbf1_{\{R<r<2R\}}.
\tag{5}
\]

For \(u\in D(Q)\cap D(\mathcal O^{1/2})\) and \(\tau\ge0\), the exact form identity is

\[
\boxed{
\mathfrak f_{a,\tau}[\chi_Ru]+\mathfrak f_{a,\tau}[\xi_Ru]
=\mathfrak f_{a,\tau}[u]
+\frac{\pi^2(1+2\tau)}{8R^2}
\|\mathbf1_{\{R<r<2R\}}u\|^2.
}
\tag{6}
\]

At \(\tau=0\), the same identity holds for every \(u\in D(Q)\), interpreting (1) without the oscillator term. To prove it, use \((Q-a)fu=f(Q-a)u+[Q,f]u\). The constant kinetic symbol gives \(\|[Q,f]u\|^2=\tfrac12\int|\nabla f|^2|u|^2\). The two cross terms cancel because \(\sum_{f=\chi_R,\xi_R}f[Q,f]=0\). The quadratic multiplier commutes with f, as does the scalar shift a. The oscillator form has its usual exact gradient localization, with coefficient one. This proves (6), including the factor \(1/2+\tau\). Approximation by smooth cutoffs, the product rule, and form closure justify the Lipschitz partition. No second derivative of a cutoff is required.

For \(\tau>0\), the annular mass is at most

\[
\|\mathbf1_{\{R<r<2R\}}u\|^2
\le R^{-2}\|r u\|^2
\le\frac{\mathfrak f_{a,\tau}[u]}{\tau R^2}.
\]

Consequently

\[
\boxed{
\mathfrak f[\chi_Ru]+\mathfrak f[\xi_Ru]
\le(1+x_R)\mathfrak f[u],\qquad
x_R=\frac{\pi^2(1+2\tau)}{8\tau R^4}.
}
\tag{7}
\]

The extra inverse-square factor comes from the actual annular mass, not an assumed decay estimate for the trial vector.

## Spatial lower enclosure

Let \(\lambda_k(a,\tau)\) be the full compact-form eigenvalues from (1), for \(\tau>0\). On the ball \(\Omega_R=B_{2R}\), let \(\nu_{R,k}(a,\tau)\) be the min--max values of the same form with domain

\[
H^1_0(\Omega_R;F_N)^{SU(N)}.
\tag{8}
\]

This definition is also valid for \(\tau=0\). The coefficients are bounded on the ball; the form is closed, lower semibounded and has compact resolvent. Zero extension of (8) belongs to the full charge domain, which suffices for (1). It need not belong to \(D(H_N)\); no global Hamiltonian residual of that extension is claimed.

The outer part has the form bound

\[
\mathfrak f[\xi_Ru]\ge\tau(1+R^2)\|\xi_Ru\|^2.
\tag{9}
\]

Equations (7)--(9) give, for every k,

\[
\boxed{
\frac{\min\{\nu_{R,k}(a,\tau),\tau(1+R^2)\}}{1+x_R}
\le\lambda_k(a,\tau)\le\nu_{R,k}(a,\tau).
}
\tag{10}
\]

The upper bound follows by extending the ball trial space by zero. For the lower bound, impose the at most k-1 linear conditions that \(\chi_Ru\) be orthogonal to the first k-1 ball eigenvectors. On that subspace the low form is bounded below by \(\nu_{R,k}\|\chi_Ru\|^2\); combine (7), (9), and the exact norm partition, then apply max--min. There is no assumed commutation of the physical charge with a spectral projector.

At fixed \(a,\tau>0\), ball exhaustion of the full form core gives \(\nu_{R,k}\downarrow\lambda_k\) as R increases; \(x_R\to0\) and the outer threshold diverges. Thus both sides of (10) converge. To make the localization factor at most \(1+\epsilon\), it is sufficient to choose

\[
R^4\ge\frac{\pi^2(1+2\tau)}{8\tau\epsilon}.
\tag{11}
\]

This is a **spatial localization** requirement of order \(\tau^{-1/4}\) in radius at fixed relative error. It is not a claim about the total matrix size or that the small-penalty computation is inexpensive. The bounded-ball frequency cutoff below may be much more costly.

## Finite reference space inside the ball

To make the lower side of (10) genuinely finite, use the full scalar Dirichlet kinetic operator

\[
T_R=-\tfrac12\Delta^D_{\Omega_R},\qquad
P_L=\mathbf1_{[0,L]}(T_R)\otimes I_{F_N}
\quad\hbox{restricted to gauge singlets}.
\tag{12}
\]

Use the complete low spectral space, including every degeneracy and the whole Clifford fiber before gauge projection. A certified lower bound \(L_+\) on \(T_R\) in \(1-P_L\) is required. The next ambient scalar Dirichlet level is a valid lower bound even if the physical restriction removes some states. The reference levels on a radius-2R ball are \(j_{\ell+D/2-1,s}^2/(8R^2)\), where j denotes the corresponding positive Bessel zero. Certified enclosures may be used; no unverified level or guessed basis dimension is substituted.

Let \(\mu_{R,L,k}(a,\tau)\) be the ordered eigenvalues of the **full form matrix** on this finite physical reference space. In an orthonormal basis \(\phi_i\), its entries are

\[
\langle(Q-a)\phi_i,(Q-a)\phi_j\rangle
+\tau\bigl(\langle\nabla\phi_i,\nabla\phi_j\rangle
+\langle\phi_i,(r^2+1)\phi_j\rangle\bigr).
\tag{13}
\]

In particular this is not the square of the compressed matrix \(P_L(Q-a)P_L\). All charge output is included in the inner products. Polynomial coefficient integrals and differentiation of the known reference functions give finite entries; any numerical assembly requires certified integration and frame errors.

## Complete high-frequency block control

The following explicit constants apply for every real a and \(\tau\ge0\):

\[
\begin{gathered}
\beta=1+2\tau,\qquad
C=\frac{2a^2}{\beta}+2c_NR,\\
V=16R^4+2c_NR+8|a|R^2+4\tau R^2,\\
A=\frac{16a^2}{\beta},\qquad
B=AC+2V^2,\qquad
h=\frac{\beta L_+}{2}-C.
\end{gathered}
\tag{14}
\]

Choose the reference cutoff large enough that \(h>2A\). Then

\[
\boxed{
\min\left\{
\left(1-\frac{2A}{h}\right)\mu_{R,L,k}(a,\tau)-\frac{2B}{h},
\frac h2\right\}
\le\nu_{R,k}(a,\tau)\le\mu_{R,L,k}(a,\tau).
}
\tag{15}
\]

The convention beyond the low-space dimension is \(\mu_{R,L,k}=+\infty\). Lower bounds may always be replaced by their maximum with zero. At positive penalty the full oscillator bound \(\tau(D+1)\) is another available lower bound.

### Proof, retaining the first-order coupling

For \(u\in H^1_0(\Omega_R)^{SU(N)}\), the canonical physical charge form gives

\[
\begin{split}
\mathfrak f[u]={}&\beta\,t[u]-2a\langle u,Q_{\rm kin}u\rangle
+\langle u,(V_Q-a)^2u\rangle\\
&+\langle u,V_Fu\rangle+\tau\langle u,(r^2+1)u\rangle,
\qquad t[u]=\langle u,T_Ru\rangle.
\end{split}
\tag{16}
\]

Here \(\|Q_{\rm kin}u\|^2=t[u]\); both facts extend from compactly supported smooth physical fields by the Dirichlet form closure. Young's inequality, positivity of \((V_Q-a)^2\), and (3) give

\[
\mathfrak f[u]\ge\frac\beta2 t[u]-C\|u\|^2,
\qquad t[u]\le\frac2\beta(\mathfrak f[u]+C\|u\|^2).
\tag{17}
\]

Decompose \(u=w+v\), \(w=P_Lu\), \(v=(1-P_L)u\). The kinetic and scalar constant cross terms vanish by the reference spectral projection. All remaining cross terms have the exact form

\[
2\operatorname{Re}\langle v,\mathsf Ku\!\mid_{u=w}\rangle,
\qquad
\mathsf Kw=(-2aQ_{\rm kin}+V_B+V_F-2aV_Q+\tau r^2)w.
\tag{18}
\]

On \(r<2R\), the bounded multiplication part has norm at most V from (14). Thus

\[
\begin{split}
\|\mathsf Kw\|^2
&\le8a^2t[w]+2V^2\|w\|^2\\
&\le A\,\mathfrak f[w]+B\|w\|^2.
\end{split}
\tag{19}
\]

This pays the first-order cross block by the **low-vector form**, not by \(L\|w\|^2\). The latter crude replacement would leave a non-vanishing tail error as the reference cutoff grows.

The high form obeys \(\mathfrak f[v]\ge h\|v\|^2\). Apply

\[
2\|v\|\sqrt{A\mathfrak f[w]+B\|w\|^2}
\le\tfrac h2\|v\|^2+\tfrac2h(A\mathfrak f[w]+B\|w\|^2)
\]

to the cross term. It follows that

\[
\mathfrak f[u]\ge
\left(1-\frac{2A}{h}\right)\mathfrak f[w]
-\frac{2B}{h}\|w\|^2+\frac h2\|v\|^2.
\tag{20}
\]

The coefficient of the low form is positive by the chosen cutoff. Impose orthogonality of w to its first k-1 finite form eigenvectors. Max--min proves the lower side of (15), and variational inclusion proves the upper side. If k exceeds the low-space dimension, impose orthogonality to that entire space; the high term gives the stated convention. No high-frequency inverse or unbounded block norm is hidden in this proof.

At fixed R,a,tau, the finite reference spaces are a form core for (16), hence \(\mu_{R,L,k}\downarrow\nu_{R,k}\). The constants A,B,C,V are then fixed, while \(h\to\infty\). Thus the lower bound in (15) converges to the same limit. This assertion remains valid at \(\tau=0\) on the bounded ball.

## Combined explicit lower bound

Let

\[
b_{R,L,k}=
\min\left\{(1-2A/h)\mu_{R,L,k}-2B/h,\ h/2\right\}.
\]

For \(\tau>0\), equations (10) and (15) yield

\[
\boxed{
\max\left\{\tau(D+1),
\frac{\min\{b_{R,L,k},\tau(1+R^2)\}}{1+x_R}\right\}
\le\lambda_k(a,\tau)\le\mu_{R,L,k}(a,\tau).
}
\tag{21}
\]

Every quantity in the new lower side is either a finite physical form eigenvalue, a reference Dirichlet spectral threshold, or one of the displayed algebraic constants. A certified lower enclosure of \(\mu\) can replace \(\mu\) in the lower side, and an upper enclosure in the upper side. Inexact reference cutoffs or gauge frames require their own certified errors or exact replacements; formula (21) does not excuse that obligation.

For fixed positive tau the bounds converge by first refining the frequency cutoff at a fixed ball, then increasing the ball. No simultaneous small-tau rate for the whole computation is claimed. The factor V contains \(R^4\), and the conservative error B/h can force a very large frequency cutoff. This is an analytic lower enclosure, not a proof of numerical tractability.

The compact-form square roots retain the 1-Lipschitz dependence on a proved in batch 007, and the same stacked-norm argument applies to the ball and finite form values. A finite charge-energy mesh can consequently be converted into a continuous-interval bound with its full mesh error retained.

## Boundary of the result

The spatial partition is exact and scalar, unlike the noncommuting occupation partition. The local Dirichlet condition belongs only to an auxiliary **form comparison**; no Dirichlet-box level is identified with a full BFSS eigenvalue. The lower enclosure retains all physical high modes and all Clifford states. It uses no higher-rank eigenstate decay assumption.

No particular matrix has been evaluated, and no strict inequality deciding BFSS point spectrum is established. The companion note shows a penalty-free fixed-radius implication for actual atoms with a specified first-moment bound. That application, unlike the enclosure itself, must retain the moment premise.

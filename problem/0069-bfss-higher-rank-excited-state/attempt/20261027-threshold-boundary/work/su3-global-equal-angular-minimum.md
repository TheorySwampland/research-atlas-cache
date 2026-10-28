# The global SU(3) classical minimum on two equal-angular rays

Date: 2026-10-28. Batch 017. Status: new analytic deductions in the original normalization. The minimization includes every position rank, every color shape and every momentum satisfying the full angular constraint. No quantum eigenvalue or quantum absence theorem follows from the classical result alone.

## Result and scope

Write nine traceless Hermitian 3 by 3 positions and momenta in a trace-orthonormal color basis as real 9 by 8 matrices x,p. The bosonic energy and spatial angular moment are

\[
H_B(x,p)=\frac12|p|^2+V_B(x),\qquad
V_B=\frac12\sum_{I<J}\|[X_I,X_J]\|_{HS}^2,\qquad
\mathcal L=xp^t-px^t.
\tag{1}
\]

The Gauss constraint is \(\sum_I[X_I,P_I]=0\). Fix m=3 or m=4 and J>0. Let the full skew spectrum of \(\mathcal L\) consist of m positive singular parameters equal to J, with the remaining angular parameters zero. Thus the angular weights are (J,J,J,0) or (J,J,J,J), respectively. Define

\[
e_3=3\,2^{-2/3},\qquad e_4=9\,2^{-4/3}.
\]

**Global minimum theorem.**

\[
\boxed{\inf_{\substack{\mathrm{Gauss}=0\\
\operatorname{skew\,spec}\mathcal L=(J^m,0^{4-m})}}
H_B=e_mJ^{4/3}.}
\tag{2}
\]

Every finite configuration in this constraint set has energy **strictly greater** than the displayed infimum. The infimum is approached by an SU(2)+1 separating sequence and is not attained in the finite phase space. Every minimizing sequence has \(|X|\to\infty\).

The lower bound does not need Gauss law; the attaining sequence does satisfy it. In particular, neither strong covariance anisotropy nor position rank five through eight can lower these two classical angular rays below their breakup energy. This replaces the restricted rank-four obstruction of [batch 016](su3-quartic-core-geometry.md) by an all-configuration result. It does not address arbitrary unequal angular weights, another color rank, or subleading quantum binding.

The proof below is independent of the source's quantum exterior theorem. The constants agree with its classical breakup function, \(F(J,J,0)\) and \(F(J,J,J)\), but that agreement is also realized directly by the final sequence.

## 1. Kinetic minimization with the full angular tensor

Let G=xx^t have eigenvalues \(q_1\ge\cdots\ge q_9\ge0\); in this model q_9=0. For m=3,4 set

\[
r_i=q_i+q_{2m+1-i},\qquad i=1,\ldots,m.
\tag{3}
\]

All r_i are positive if the prescribed angular rank 2m is realizable, because \(\operatorname{rank}\mathcal L\le2\operatorname{rank}x\). The following bound includes arbitrary momentum components and arbitrary orientation of the angular planes:

\[
\boxed{\frac12|p|^2\ge\frac{J^2}{2}\sum_{i=1}^m\frac1{r_i}.}
\tag{4}
\]

Here is a proof, including the orientation optimization. In an eigenbasis of G, the unconstrained minimum over p for a specified compatible skew L is

\[
\phi_G(L)=\frac12\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j}.
\tag{5}
\]

A term with zero denominator must have L_ij=0. Formula (5) follows either by orthogonal least squares or by introducing a skew multiplier B: the minimal p is -Bx, with GB+BG=L. Its norm gives (5). Imposing the color Gauss constraint could only increase this minimum.

For the orientation step first replace G by G+epsilon I, epsilon>0, so the inverse Lyapunov map is everywhere defined. Minimize (5) on the compact orthogonal orbit of L with m equal nonzero skew parameters J. The differential in a tangent direction [W,L] gives the stationary equation

\[
[B,L]=0,\qquad GB+BG=L.
\tag{6}
\]

This paragraph uses the positive regularized G. The kernel of L and its orthogonal complement are B-invariant. On the kernel, the homogeneous Lyapunov equation and positivity of the corresponding G block force B=0. On the range, use a unitary change of the m complex angular coordinates to put

\[
L=\operatorname{diag}(J\Omega_2,\ldots,J\Omega_2),\qquad
B=\operatorname{diag}(k_1\Omega_2,\ldots,k_m\Omega_2),
\quad \Omega_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

The diagonal block equation says \(k_i\operatorname{Tr}G_{ii}=J\), hence every k_i>0. Equation (6) also implies [G,B^2]=0. Thus G splits into the kernel and blocks with one common positive k. In such a block,

\[
G=\frac{J}{2k}I+D,\qquad D\Omega+\Omega D=0.
\]

The symmetric matrix D has orthogonal paired eigenvectors v,Omega v with eigenvalues d,-d. Hence the eigenvalues of G in this block can be paired with sums J/k. It follows that every minimizing orientation is equivalent to pairing 2m eigenvalues of G, leaving the rest on the angular kernel, and its value is

\[
\frac{J^2}{2}\sum_{\text{selected pairs }(i,j)}\frac1{q_i+q_j}.
\tag{7}
\]

Conversely every such pairing is an allowable skew orientation. A minimum uses the largest 2m eigenvalues: replacing a selected smaller eigenvalue by an omitted larger one never increases (7). Among those 2m eigenvalues the opposite pairing minimizes (7). Indeed, for a>=c and b>=d, the pair sums a+d,c+b have the same total and no greater absolute difference than a+b,c+d. Convexity of 1/t therefore permits an exchange pairing the largest remaining number with the smallest. Repeat the exchange.

This proves (4) for positive G. For the original semidefinite G, the regularized expression (5) is no greater than the compatible unregularized expression. Taking epsilon down to zero proves (4), including zero covariance eigenvalues. No assumption of position rank four has entered.

## 2. A color-covariance lower bound stable under merging

After a spatial orthogonal change of basis, the nonzero position rows are \(\sqrt{q_i}B_i\), with trace-orthonormal traceless Hermitian B_i. For any list of such rows, put s=sum q_i. The [batch-016 covariance identity](su3-quartic-core-geometry.md), derived there by polarizing the 3 by 3 Cayley--Hamilton identity, is

\[
V_B=\frac{s^2}{4}-\frac12\sum_iq_i^2+
\frac32\left\|\sum_iq_i(B_i^2-I/3)\right\|_{HS}^2.
\tag{8}
\]

For every trace-unit traceless Hermitian 3 by 3 B,

\[
\|B^2-I/3\|_{HS}^2=\operatorname{Tr}B^4-1/3=1/6.
\]

The reverse triangle inequality therefore gives the orientation-independent estimate

\[
\boxed{V_B\ge\mathcal V(q):=
\frac{s^2}{4}-\frac12\sum_iq_i^2+
\frac14(2\max_iq_i-s)_+^2.}
\tag{9}
\]

The last term is indispensable in highly anisotropic configurations; retaining only the first two terms would lose the global result.

**Merging lemma.** Replacing two nonnegative entries a,b by a+b cannot increase mathcal V. To prove it, the first two terms change by ab in mathcal V(old)-mathcal V(new). The positive-part term changes only if the merged entry becomes the largest and exceeds s/2. If a>=s/2 was already dominant, the full difference is

\[
ab-\big[(a+b-s/2)^2-(a-s/2)^2\big]
=b(s-a-b)\ge0.
\]

If neither entry exceeds s/2, set d=a+b-s/2>0. Then d<=min(a,b), and the difference is ab-d^2>=0. If an unmerged entry was already larger than s/2, no merged entry can cross it and the positive-part term stays fixed. These cases exhaust the possibilities.

For m=4, apply (9) to all eight color rows and merge them in the pairs (3). For m=3, first discard the remaining position rows. This step is used only for a potential lower bound: every term removed from the commutator sum (1) is nonnegative. Apply (9) to the retained six rows, then merge. In either case,

\[
\boxed{V_B(x)\ge\mathcal V(r_1,\ldots,r_m).}
\tag{10}
\]

The sum of these effective radii is at most |X|^2. Dropping rows is not claimed to preserve the full angular tensor of a trial; no such claim is needed in this lower-bound argument. The independent kinetic inequality (4) already uses the original tensor.

## 3. The scalar inequality that closes the optimization

For m=3,4 and positive r_i, define

\[
\mathcal G_m(r)=\left(\sum_i r_i^{-1}\right)^2\mathcal V(r).
\]

The required sharp infima are

\[
\boxed{\mathcal G_3(r)>4,\qquad \mathcal G_4(r)>27.}
\tag{11}
\]

Both constants are approached when one radius diverges and the other m-1 radii are equal. Neither is attained at finite positive radii.

For completeness, order r=(a,b,c) or (a,b,c,d), with a largest. Let R be the sum of the other radii, t the sum of their reciprocals, and v their second elementary symmetric function. Equation (9) becomes

\[
\mathcal V(r)=
\begin{cases}
v,&a\ge R,\\
v-(R-a)^2/4,&b\le a\le R.
\end{cases}
\tag{12}
\]

In the first case, \(\mathcal G_m=(t+1/a)^2v>t^2v\). For two remaining radii, t^2v>=4. For three remaining radii, \(t^2v=v^3/(bcd)^2\ge27\). These are the elementary arithmetic--geometric mean inequalities.

For the balanced case fix the other radii and vary a in [b,R]. Put

\[
g(a)=(t+1/a)^2\big[v-(R-a)^2/4\big].
\]

The sign of its derivative is the sign of

\[
D(a)=ta^2(R-a)-aR+R^2-4v,
\qquad D''(a)=2t(R-3a)\le0.
\tag{13}
\]

The last inequality uses b>=R/(m-1) and m<=4. Moreover D(R)=-4v<0. At the left endpoint,

\[
D(b)=
\begin{cases}
(b-c)^2,&m=3,\\
\displaystyle\frac{b^2(c+d)^2}{cd}-2b(c+d)+(c-d)^2\ge0,&m=4.
\end{cases}
\]

For m=4, use (c+d)^2/(cd)>=4 and c+d<=2b. Concavity implies that the nonnegative set of D is an interval starting at b; thus g has no interior minimum. It suffices to check a=b and a=R. The right endpoint obeys

\[
g(R)=(t+1/R)^2v>\sigma_m,\qquad \sigma_3=4,\quad\sigma_4=27.
\tag{14}
\]

At a=b for m=3, setting x=c/b in (0,1] gives

\[
g(b)=-x^2+3x+15/4+1/x\ge27/4.
\tag{15}
\]

Its derivative is \(-(x-1)^2(2x+1)/x^2\le0\). For m=4 put u=c+d<=2b and w=cd<=u^2/4. Then

\[
g(b)=(2/b+u/w)^2(bu-u^2/4+w).
\]

This decreases as w increases: its derivative has the sign of
\(2/b-u/w-2u(bu-u^2/4)/w^2<0\).
The first two terms already have nonpositive sum, since u/w>=4/u>=2/b. Thus

\[
g(b)\ge4u/b+16+16b/u\ge32.
\tag{16}
\]

Equations (12)--(16) prove (11). They also supply the finite-radius refinement below, rather than just an abstract strict infimum.

## 4. Full phase-space conclusion and an explicit escaping sequence

Combine (4), (10), (11) with
\(T+V\ge3(T^2V/4)^{1/3}\). At every finite compatible phase point,

\[
H_B\ge3\left[\frac{J^4}{16}\mathcal G_m(r)\right]^{1/3}
>3(\sigma_m/16)^{1/3}J^{4/3}=e_mJ^{4/3}.
\tag{17}
\]

This includes all color shapes and all position ranks, not merely an enlarged ansatz.

To attain the infimum as a limit, take the trace-unit color matrices

\[
B_0=\operatorname{diag}(1,1,-2)/\sqrt6,
\qquad B_a=(\sigma_a/\sqrt2)\oplus0\quad(a=1,2,3).
\]

Use B_0 and the first p=m-1 of the B_a. For each selected color direction use the paired position and momentum

\[
X_{2i+1}=\sqrt{q_i}B_i,\quad X_{2i+2}=0,\quad
P_{2i+1}=0,\quad P_{2i+2}=J B_i/\sqrt{q_i},\quad 0\le i<m.
\tag{18}
\]

These have the full prescribed angular tensor and satisfy Gauss law term by term. Set q_0=A^2 and all internal radii to

\[
q=\left[\frac{J^2}{2(p-1)}\right]^{1/3}.
\]

B_0 commutes with the child block, and the child brackets have squared norm 2. Therefore the exact energy is

\[
\boxed{H_B=e_mJ^{4/3}+\frac{J^2}{2A^2}.}
\tag{19}
\]

Let A tend to infinity. This proves sharpness, not existence of a finite minimizing configuration or of a quantum eigenstate.

## 5. A uniform excess on every bounded scaled configuration region

The strictness in (17) has a useful explicit version. Set

\[
\beta_3=(27/16)^{1/3},\qquad \beta_4=(32/27)^{1/3},
\quad
\Delta_m(R)=e_m\left[\min\{\beta_m,(1+1/(8R^2))^{2/3}\}-1\right]>0.
\tag{20}
\]

Then

\[
\boxed{|X|\le R J^{1/3}\quad\Longrightarrow\quad
H_B\ge[e_m+\Delta_m(R)]J^{4/3}.}
\tag{21}
\]

Scale to J=1. If H_B>=4, (21) follows because \(e_3\beta_3=9/4<4\) and \(e_4\beta_4=3\,2^{1/3}<4\). Otherwise (4) gives sum 1/r_i<8. Let s'=sum r_i<=|X|^2<=R^2. In the dominant case of (12), at<=8R^2, so
\(\mathcal G_m\ge\sigma_m(1+1/(8R^2))^2\).
In the balanced case the same estimate applies at the right endpoint, because Rt<=8R^2; the left endpoint has lower bound 27/4 for m=3 or 32 for m=4. The endpoint argument consequently gives

\[
\mathcal G_m\ge
\min\{\sigma_m \beta_m^3,\sigma_m(1+1/(8R^2))^2\}.
\]

Insert this into (17) to obtain (21). In particular, a sequence approaching the global infimum cannot remain in any bounded configuration ball after the natural J^(1/3) scaling.

## Consequence and limitation

The former route of looking for a more anisotropic or higher-position-rank compact core cannot improve the **leading classical energy on these two angular rays**: all such configurations are now included in one exact theorem. The companion [quantum radius-budget obstruction](su3-equal-angular-quantum-escape.md) explains what this implies for genuine physical quantum trial families.

This does not exclude unequal-angular classical binding, a quantum subleading molecular state, or a bound state at a different scale. Fermionic fast-vacuum cancellation at large separation has not been approximated by deleting V_F. The classical theorem and its bounded-region excess use no inherited eigenstate moment or quantum exterior result, and no numerical search or example is part of the proof. Only necessary internal derivation checks were performed; no independent audit or formal verification is claimed.

# SU(3) quartic covariance and the four-plane core energy

Date: 2026-10-28. Batch 016. Status: exact classical identities and variational inequalities in the original normalization. The companion quantum construction is in [four-plane quantum trial](su3-four-plane-quantum-trial.md). No positive-energy BFSS eigenstate is established.

## Scope

For traceless Hermitian 3 by 3 matrices, use the trace metric and ordinary matrix commutator. The bosonic BFSS energy is

\[
H_B(X,P)=\frac12\sum_{I=1}^9\operatorname{Tr}P_I^2+V_B(X),\qquad
V_B=\frac12\sum_{I<J}\|[X_I,X_J]\|_{HS}^2.
\tag{1}
\]

The classical Gauss law is \(\sum_I[X_I,P_I]=0\). All angular comparisons below fix the **entire** spatial angular two-form, not just four commuting angular components. The classical \(2+1\) threshold used for comparison is the pinned source's exact minimization \(F(b,c,d)\), recorded in [anisotropic binding](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/anisotropic-binding.md). Its quantum use has additional hypotheses, identified in the companion note.

## 1. Exact covariance identity for every configuration

For an arbitrary number of traceless Hermitian 3 by 3 matrices, put

\[
s=\sum_I\operatorname{Tr}X_I^2,\quad
G_{IJ}=\operatorname{Tr}(X_IX_J),\quad
S=\sum_I X_I^2,\quad S_0=S-\frac s3I_3.
\]

Then

\[
\boxed{V_B(X)=\frac{s^2}{4}-\frac12\operatorname{Tr}G^2+
\frac32\operatorname{Tr}S_0^2.}
\tag{2}
\]

This is an equality, including the nonnegative last term; dropping it is only a lower estimate. It is not a replacement of the full quartic potential by a radial potential.

Proof: the traceless 3 by 3 Cayley--Hamilton identity implies \(\operatorname{Tr}A^4=\tfrac12(\operatorname{Tr}A^2)^2\). Extracting the quadratic coefficient in \(A+tB\) gives

\[
4\operatorname{Tr}(A^2B^2)+2\operatorname{Tr}(ABAB)
=\operatorname{Tr}A^2\operatorname{Tr}B^2+2(\operatorname{Tr}AB)^2.
\]

Since \(\|[A,B]\|_{HS}^2=2\operatorname{Tr}(A^2B^2-ABAB)\),

\[
\|[A,B]\|_{HS}^2=6\operatorname{Tr}(A^2B^2)
-\operatorname{Tr}A^2\operatorname{Tr}B^2-2(\operatorname{Tr}AB)^2.
\]

Summing over unordered pairs first gives
\(V_B=\tfrac32\operatorname{Tr}S^2-\tfrac14s^2-\tfrac12\operatorname{Tr}G^2\).
Subtracting the scalar part of S proves (2). The proof uses only the actual SU(3) matrix size and normalization, not a selected color subalgebra.

In particular, for any four trace-orthonormal color matrices \(B_i\),

\[
\boxed{\sum_{i<j}\|[B_i,B_j]\|_{HS}^2
=4+3\left\|\sum_{i=1}^4B_i^2-\frac43I_3\right\|_{HS}^2\ge4.}
\tag{3}
\]

Thus the minimum total bracket cost over **all** four-frames, not just root or principal-embedding frames, is controlled by one explicit matrix covariance defect.

## 2. Equality is attained by two orthogonal Cartan planes

Let \(\omega=e^{2\pi i/3}\), \(Z=\operatorname{diag}(1,\omega,\omega^2)\), and let X be the cyclic shift of the three coordinate vectors. Define

\[
B_1=\frac{Z+Z^*}{\sqrt6},\quad B_2=\frac{Z-Z^*}{i\sqrt6},\quad
B_3=\frac{X+X^*}{\sqrt6},\quad B_4=\frac{X-X^*}{i\sqrt6}.
\tag{4}
\]

These are traceless Hermitian, trace-orthonormal, and obey

\[
[B_1,B_2]=[B_3,B_4]=0,\qquad
\|[B_i,B_j]\|_{HS}^2=1\quad(i\le2<j),\qquad
\sum_iB_i^2=\frac43I_3.
\tag{5}
\]

The first pair is diagonal and the second is circulant. For a unit traceless diagonal D, a unit circulant Hermitian member of the second plane has all three off-diagonal squared moduli equal to 1/6. Therefore its commutator with D has squared norm \(\tfrac13\sum_{a<b}(D_{aa}-D_{bb})^2=1\), proving the middle equality without a numerical representation test. The other assertions follow from \(Z^3=X^3=I\), their zero traces, and trace orthogonality of distinct clock/shift monomials.

The clock/shift construction and the relation of orthogonal Cartan subalgebras to mutually unbiased bases are standard; see Boykin--Sitharam--Tiep--Wocjan, [quant-ph/0506089](https://arxiv.org/abs/quant-ph/0506089). No novelty is claimed for that general construction. Its role here is to attain the BFSS lower identity (3).

Both Cartans together have only scalar matrices in their common commutant. Thus this is an irreducible color configuration, not a block-diagonal SU(2) plus a spectator.

## 3. Complete rank-four kinetic minimization at four equal angular weights

View the bosonic positions as a real 9 by 8 matrix x. Suppose rank(x)=4 and its complete angular form is

\[
\mathcal L=xp^t-px^t=J\Omega,\qquad J>0,
\]

where \(\Omega\) has four unit skew blocks and a one-dimensional kernel. Denote the four nonzero eigenvalues of \(xx^t\) by \(q_i>0\).

Then, for every compatible momentum,

\[
\boxed{\frac12|p|^2\ge\frac{J^2}{2}\sum_{i=1}^4q_i^{-1}.}
\tag{6}
\]

Moreover the bound is attained with the Gauss constraint satisfied. This is not an assumption that the original configuration has the paired form.

To prove it, let U be the four-dimensional position image. The restriction of \(\mathcal L\) to \(U^\perp\) vanishes. A five-dimensional isotropic subspace of this rank-eight skew form must contain its kernel; its quotient in the eight-dimensional symplectic space is Lagrangian. Hence U itself is Lagrangian there, and \(\Omega U\) is its Euclidean orthogonal Lagrangian complement. Choose paired orthonormal spatial coordinates in \(U\oplus\Omega U\), with the kernel as the ninth direction. A simultaneous orthogonal change of basis in the two paired spaces diagonalizes the position Gram.

In these coordinates the nonzero position rows are \(C_i=\sqrt{q_i}B_i\), with trace-orthonormal B_i. The angular equations prescribe \(\operatorname{Tr}(C_iP_{2j})=J\delta_{ij}\). The minimal-norm solution is

\[
X_{2i-1}=\sqrt{q_i}B_i,\quad X_{2i}=0,\quad
P_{2i-1}=0,\quad P_{2i}=\frac{J}{\sqrt{q_i}}B_i.
\tag{7}
\]

Every additional momentum component has nonnegative orthogonal kinetic cost. Equation (7) has Gauss law term by term and proves attainability of (6). Thus all rank-four configurations at these full equal angular weights are covered by the lower minimization.

If \(q_1=\cdots=q_4=q\), (2), (3), and (6) imply

\[
H_B\ge\frac{2J^2}{q}+2q^2.
\]

Optimizing q, and using (4) for equality, proves the sharp all-color result

\[
\boxed{\inf_{\substack{\mathrm{rank}(x)=4,\ q_i=q\\
\mathcal L=J\Omega,\ \mathrm{Gauss}=0}}H_B
=3\,2^{1/3}J^{4/3}.}
\tag{8}
\]

The optimum has \(q=2^{-1/3}J^{2/3}\). Its exact classical breakup comparator is

\[
F(J,J,J)=9\,2^{-4/3}J^{4/3}.
\]

Consequently the ratio of the sharp compact core minimum (8) to that threshold is

\[
\boxed{\frac{2^{5/3}}3>1.}
\tag{9}
\]

The strict excess is approximately 5.83 percent. This ratio is derived exactly; the decimal is not used in a proof.

## 4. An entire near-isotropic neighborhood is excluded

Put \(s=\sum_iq_i\) and define the scale-invariant dispersion

\[
v=\frac{\sum_i(q_i-s/4)^2}{s^2}.
\]

By (2),
\(V_B\ge s^2(1/8-v/2)\).
Also, for \(K=\tfrac12\sum_iq_i^{-1}\), the harmonic--arithmetic mean inequality gives \(K\ge8/s\). When \(v<1/4\), therefore,

\[
K^2V_B\ge8-32v.
\]

The elementary scaling inequality \(T+V\ge3(T^2V/4)^{1/3}\), with \(T\ge J^2K\), yields

\[
\boxed{H_B\ge3(2-8v)^{1/3}J^{4/3}.}
\tag{10}
\]

In particular,

\[
\boxed{v<\frac5{128}\quad\Longrightarrow\quad
H_B>F(J,J,J).}
\tag{11}
\]

At equality \(v=5/128\) the displayed lower bound is still the threshold. Thus any **rank-four classical** candidate strictly below the true equal-four-angular breakup minimum must have \(v>5/128\). This condition is independent of the color orientation. It does not cover position rank five or higher and is not a quantum absence theorem.

## 5. The two-Cartan family cannot be rescued by angular anisotropy

Keep the color frame (4), but use (7) with arbitrary positive assigned angular weights \(l_i\) in place of J. Its exact energy is

\[
\frac12\sum_i\frac{l_i^2}{q_i}
+\frac12(q_1+q_2)(q_3+q_4).
\]

At fixed group radii \(Q=q_1+q_2\), \(R=q_3+q_4\), the minimum kinetic terms are \((l_1+l_2)^2/(2Q)\) and \((l_3+l_4)^2/(2R)\), attained by radii proportional to the corresponding angular weights. Optimizing Q,R gives

\[
\inf H_B=\frac32[(l_1+l_2)(l_3+l_4)]^{2/3}.
\]

For sorted complete angular weights \(a\ge b\ge c\ge d>0\), minimization over every assignment pairs the largest two together: \((a+b)(c+d)\) is the smallest pairing product. Thus

\[
\boxed{E_{\rm CC}(a,b,c,d)=\frac32[(a+b)(c+d)]^{2/3}.}
\tag{12}
\]

The minimum is attained at finite radii. The sharp uniform comparison is

\[
\boxed{E_{\rm CC}(a,b,c,d)\ge\frac{2^{5/3}}3F(b,c,d)>F(b,c,d).}
\tag{13}
\]

Here \(F(u,v,w)=\inf_{q_i>0}[\sum u_i^2/(2q_i)+\sum_{i<j}q_iq_j]\), the exact full classical SU(2) minimization, not a selected internal ansatz.

For a proof, set \(s=c+d\). In a balanced minimizing configuration for \(F(b,s/2,s/2)\), replace its equal second and third radii u by \(2cu/s\), \(2du/s\). The kinetic contribution and their coupling to the first radius stay fixed, while their mutual product decreases. Hence
\(F(b,c,d)\le F(b,s/2,s/2)\).
Scaling b to one, write \(t=s/(2b)\in(0,1]\). At the symmetric minimum the second and third radii are equal: subtracting their stationary equations gives \((q_2-q_3)[q_1(q_2+q_3)+q_2q_3]=0\). Eliminating the first radius therefore gives

\[
F(1,t,t)=\inf_{u>0}\{t^2/u+u^2+2\sqrt u\}
=3w^{1/3}(w+1),\qquad 2w^2+w=t^2.
\]

The ratio \(F(1,t,t)/t^{2/3}=3(w+1)/(2w+1)^{1/3}\) increases on \(0<w\le1/2\). Its maximum occurs at t=1. Consequently

\[
F(b,c,d)\le\frac94[b(c+d)]^{2/3}.
\]

Combine this with \(a+b\ge2b\) in (12) to obtain (13). Equality in the ratio requires \(a=b=c=d\). Boundary cases with d=0 follow by limits where the threshold is positive.

## Consequence for the research route

This supplies a compact, irreducible color family not contained in the earlier principal-embedding or mixed-root/Cartan searches, and determines its whole angularly anisotropic energy exactly. It also proves a broader sharp lower result over every isotropic rank-four color frame, together with an excluded neighborhood of that shape.

The family is a better compact coefficient than some previously tested embeddings but is still above the **sharp** breakup coefficient. Failure here is therefore not merely a consequence of the deliberately nonsharp explicit threshold from batch 015. The companion constructs an actual quantum family attaining (8) to leading order and records the same limitation.

A preliminary, targeted classical minimization motivated the covariance identity and the Cartan construction. Its numerical output is not a spectral certificate and is not used in any proof above. No claim of a global minimum over all position ranks or all anisotropies is made. No independent proof audit or quantum numerical diagonalization was performed.

# Covariant transport of the leading dark bundle

Date: 2026-11-28. This note computes the complete first subprincipal defect of the canonical compulsory kernel \(P_{\mathcal D}\), including its base derivative, the actual Cartan Yukawa term, and arbitrary real angular velocities of the center plane. The full kernel bundle is not preserved. Its instantaneous defect nevertheless has a nonzero coherent kernel of exactly the same relative dimension as the frozen Yukawa defect. The algebraic rank statement also survives complex velocities, including the isotropic exceptional case; positivity does not.

The actual source and all normalization signs are established in [actual triangle-band transport source](dark-transport-source.md). The fixed-projector Clifford calculation is [dark Clifford transport](dark-clifford-transport.md). The canonical projector and the complete third-order vertex kernel are from [the regular crest](rotating-well-escape-crest.md), (C.69)--(C.72). No new prepared core data, numerical propagation, or scattering-completeness inference is used here.

## Actual Clifford transport

Fix one circulation and write its positive root lengths as \(a,b,c\), with \(F=a+b+c\). The complete fast triangle space is the irreducible module of twenty-four real Clifford generators
\[
\gamma_f=(\gamma_{r,A})_{r=a,b,c;\ A=1,\ldots,8},
\qquad
\{\gamma_{r,A},\gamma_{s,B}\}=2\delta_{rs}\delta_{AB}.
\tag{T.1}
\]
Each one-quantum root factor has dimension sixteen. The full Cartan module has thirty-two real generators. Set \(\gamma_C=\sqrt2\,\theta_C\), so its CAR also has normalization two. Fast and Cartan generators anticommute.

Let \(S_r:\mathbb R^8\to\mathbb R^{16}\) be the active spinor isometry of the actual one-root supercharge. For positive circulation,
\[
S_rS_r^t=\Pi_+(n_r),\qquad
A=(\sqrt{2r}\,S_r)_r,\qquad AA^t=F I_{16}.
\tag{T.2}
\]
The exact projected Yukawa calculation gives
\[
B=(\alpha_r\otimes S_r/\sqrt{2r})_r:
\mathbb R^{24}\longrightarrow\mathbb R^{32}_C,
\qquad
Y_T=-i\theta_C^tB\gamma_f.
\tag{T.3}
\]
With \(K=\sqrt2\,B\), the same identity, keeping the Clifford order, is
\[
Y_T=\frac i2\,\gamma_f^tK^t\gamma_C.
\tag{T.4}
\]
The opposite circulation has the corresponding active projector and opposite signed coupling from (D.7) of the source note. It has the same ranks and norms below. Its factor is kept as a separate, orthogonal circulation block.

The first-order within-triangle Hamiltonian is exactly its projected Berry connection contracted with the actual principal velocity, plus (T.3), up to the scalar half-density transport. The intrinsic compressed form pays the fixed-slice Gauss and metric terms. A three-root cubic reverses each root occupation parity and has zero triangle-to-triangle compression; density and physical Cartan--Cartan shape terms add no independent first-order multiplier. Thus there is no omitted nonquadratic internal interaction at this order.

The projected one-quantum Berry connection is the Spin(8) connection of its transverse vector and chiral spinor frames. By triality it acts quadratically on the eight generators in (T.1). A Cartan frame rotation is quadratic on \(\gamma_C\); the labeled fixed Cartesian Cartan frame has none. Consequently the complete first transport on one circulation is a quadratic Clifford evolution on the **whole** fifty-six-generator module.

More explicitly, put \(\chi=(\gamma_f,\gamma_C)\) and use the convention
\[
\mathscr G(\Omega)=-\frac14\sum_{I,J}\Omega_{IJ}\chi_I\chi_J,
\qquad
[\mathscr G(\Omega),\chi]=\Omega\chi,
\qquad \Omega^t=-\Omega.
\tag{T.5}
\]
The actual transport operator along a real principal curve is, apart from a scalar focusing term,
\[
\mathcal T_T=\frac d{dt}+\mathscr G(\Omega(t)),
\qquad
\Omega(t)=
\begin{pmatrix}
\Omega_f(t)&K(t)^t\\
-K(t)&\Omega_C(t)
\end{pmatrix}.
\tag{T.6}
\]
Here \(\Omega_f\) is the complete root Berry connection and \(\Omega_C=0\) in the fixed Cartan frame. Its spin lift is determined by the finite orthogonal equation
\[
\dot O(t)=\Omega(t)O(t),\qquad O(t_0)=I_{56}.
\tag{T.7}
\]
This is an exact reduction of the first subprincipal matrix transport; it is not a proposal to integrate a truncated matrix numerically. The full \(2^{28}\)-dimensional spin module of one circulation is retained by the Clifford representation. The reduction applies to the actual unreduced principal phase curve, including its angular directions. It does not by itself complete the finite-\(k\) angular quantization or the global matching reconstruction.

## The moving residual eight-plane

Put
\[
R=A/\sqrt F,\qquad N:\mathbb R^8\longrightarrow\ker A
\]
with \(N^tN=I_8\), \(RN=0\), and \(RR^t=I_{16}\). The leading collective and residual Clifford generators are
\[
\gamma_{\rm col}=R\gamma_f,\qquad
\gamma_{{\rm res},A}=(N^t\gamma_f)_A.
\tag{T.8}
\]
Choose the residual orientation so that the spinor multiplicity killed by the third-order vertex is
\[
P_{\mathcal D}=\frac12(I-\Gamma_N),\qquad
\Gamma_N=\gamma_{{\rm res},1}\cdots\gamma_{{\rm res},8}.
\tag{T.9}
\]
This is the same projector as the superspin-Casimir polynomial (C.72). A different compatible orientation changes the displayed chirality convention together with its identification; it does not change the canonical projector.

Parallelize the actual root connection along the curve. This is a geometric frame choice, not evolution by the Yukawa interaction. In this frame the internal rotation of \(N\) contributes only a residual Spin(8) action, which preserves (T.9). The part relevant to its derivative is
\[
L=R\dot N=-\frac{\dot A\,N}{\sqrt F}:
\mathbb R^8\longrightarrow\mathbb R^{16}.
\tag{T.10}
\]
The equality follows by differentiating \(AN=0\). An infinitesimal spin lift for this moving plane is
\[
G_{\rm mov}
=\frac12\sum_A
(\gamma_{\rm col}^t L_{\cdot A})\gamma_{{\rm res},A},
\qquad
\dot P_{\mathcal D}=[G_{\rm mov},P_{\mathcal D}].
\tag{T.11}
\]
No derivative of \(P_{\mathcal D}\) is being discarded.

Let
\[
C=KN:\mathbb R^8\longrightarrow\mathbb R^{32}_C.
\]
The actual root projection proves
\[
\boxed{
C^tC=2\beta^2 I_8,\qquad
\beta^2=\frac{a^2+b^2+c^2}{2abc}>0.
}
\tag{T.12}
\]
The part of \(Y_T\) involving \(\gamma_{\rm col}\) preserves residual chirality. Combining the remaining part with (T.11), the exact off-diagonal first transport defect is
\[
\boxed{
\begin{aligned}
\mathcal E
&=(1-P_{\mathcal D})
\bigl(\nabla_tP_{\mathcal D}+iY_TP_{\mathcal D}\bigr)\\
&=-\frac12\sum_{A=1}^8
\gamma_{{\rm res},A}Z_A\,P_{\mathcal D},\\
Z_A&=\gamma_{\rm col}^tL_{\cdot A}
+\gamma_C^tC_{\cdot A}.
\end{aligned}
}
\tag{T.13}
\]
The right-hand side already maps into \(1-P_{\mathcal D}\). The two summands in \(Z_A\) lie in independent Clifford spaces. Their interference is retained inside the operator; it has not been replaced by the sum of separate radiation probabilities.

## Arbitrary real angular velocity

For a fixed center plane, the residual frame can be written
\[
N=(h_a,h_b,h_c)^t\otimes I_8,\qquad
h_r^2=\frac{F-2r}{F},\qquad |h|^2=1.
\tag{T.14}
\]
The signs are fixed by \(Ah=0\), with the root spinor phases retained. A planar variation gives \(L^tL=|\dot h|^2I_8\).

The scalar Gram property continues to hold for **all real center velocities**, including motion of the center plane. To see it, fix its orthonormal basis \(e_1,e_2\) at the instant in question and write the real Spin(9) matrices as
\[
\Gamma(e_1)=\sigma_3\otimes I_8,\qquad
\Gamma(e_2)=\sigma_1\otimes I_8,\qquad
\Gamma(w)=J\otimes g(w),\quad w\perp e_1,e_2,
\tag{T.15}
\]
where \(J^t=-J\), \(J^2=-I_2\), and the real Spin(7) matrices satisfy
\[
g(w)^t=-g(w),\qquad
g(w)^2=-|w|^2I_8.
\tag{T.16}
\]
At this instant choose
\[
S_r=s_r\otimes I_8,\qquad
s_r=(\cos(\theta_r/2),\sin(\theta_r/2))^t,
\qquad
n_r=\cos\theta_r\,e_1+\sin\theta_r\,e_2.
\]
The active-projector Kato equation in a root-parallel frame is
\[
\dot S_r=\dot\Pi_+(n_r)S_r
=\frac12\Gamma(\dot n_r)S_r.
\tag{T.17}
\]
Decompose the actual root-direction velocity as
\[
\dot n_r=\dot\theta_r\,n_r^\perp+v_r,
\qquad v_r\perp e_1,e_2.
\]
Equations (T.2), (T.14), and (T.17) give the two \(8\times8\) blocks of \(\dot A\,N\):
\[
\dot A\,N=
\begin{pmatrix}
u_1I_8+g(w_1)\\
u_2I_8+g(w_2)
\end{pmatrix},
\tag{T.18}
\]
where the coefficients are explicitly
\[
\begin{aligned}
u&=\sum_r h_r
\left(
\frac{\dot r}{\sqrt{2r}}\,s_r
+\sqrt{\frac r2}\dot\theta_r\,Js_r
\right),\\
w_i&=\sum_r h_r\sqrt{\frac r2}(Js_r)_i\,v_r,
\qquad i=1,2.
\end{aligned}
\tag{T.19}
\]
Using (T.16), each block has Gram
\((u_i^2+|w_i|^2)I_8\). Hence
\[
\boxed{
L^tL=\kappa^2 I_8,\qquad
\kappa^2=\frac{|u|^2+|w_1|^2+|w_2|^2}{F}\ge0.
}
\tag{T.20}
\]
This calculation includes the angular velocities \(v_r\). Root-parallelization has accounted for the Berry connection through (T.17); it has not assumed that a co-rotating root basis has zero connection.

Together with (T.12), the complete Clifford anticommutators in (T.13) are
\[
\{\gamma_{{\rm res},A},Z_B\}=0,\qquad
\boxed{\{Z_A,Z_B\}=2\omega^2\delta_{AB},\quad
\omega^2=\kappa^2+2\beta^2>0.}
\tag{T.21}
\]
The geometric and Cartan parts cannot cancel as a matrix identity. The full compulsory kernel bundle is therefore not invariant under the actual first transport at any real velocity.

## Complete instantaneous defect kernel

The positivity in (T.21) does not make \(\mathcal E\) injective. Normalize \(\zeta_A=Z_A/\omega\). The sixteen generators \(\gamma_{\rm res},\zeta\) form a complete Clifford algebra. On its \(256\)-dimensional spin module, the eight Hermitian involutions
\[
I_A=i\gamma_{{\rm res},A}\zeta_A
\]
commute. Their sum has eigenvalues \(8-2j\) with multiplicity \(\binom8j\). Residual chirality reverses every \(I_A\), so it exchanges the positive and negative levels. The middle level \(j=4\), of dimension \(70\), splits equally between the two residual chiralities.

Thus on the \(128\)-dimensional active dark domain,
\[
\boxed{
\dim\ker\mathcal E=35,\qquad
\operatorname{rank}\mathcal E=93.
}
\tag{T.22}
\]
Its singular values, with multiplicity, are
\[
4\omega\ (1),\qquad
3\omega\ (8),\qquad
2\omega\ (28),\qquad
\omega\ (56),\qquad
0\ (35).
\tag{T.23}
\]
All other fast and Cartan variables are genuine Clifford spectators. For one circulation the full module has dimension \(2^{28}\); the active sixteen-generator factor has dimension \(2^8\), leaving a factor \(2^{20}\). Therefore the complete instantaneous dark-domain kernel and rank are \(35\cdot2^{20}\) and \(93\cdot2^{20}\), respectively. The second circulation is retained as its corresponding direct-sum block. Restricting a physical \(C\) sign must use that actual equivariant direct sum; no coherent orientation amplitude has been dropped.

The active \(35\) agrees with the frozen Yukawa calculation, but (T.22) now includes the moving projector and arbitrary real angular velocity. Along a fixed-plane curve it can be identified with the Spin(7) type \((1,1,1)\), as in the Clifford note. For a specified out-of-plane velocity the stabilizer is smaller, so the dimension statement is used without assigning that fixed-velocity kernel an unjustified full Spin(7) label.

## Complex velocity and the isotropic case

At a real regular configuration, allow the velocity to be complex. The formulas above continue algebraically with transpose and bilinear squares. In particular
\[
\omega^2=\kappa^2+2\beta^2
\]
need not be positive and can vanish. None of the positive norm conclusions in (T.20)--(T.23) is continued by assertion.

If \(\omega^2\ne0\), complex orthogonal Clifford normalization gives the same rank and kernel dimensions (T.22). It supplies no Hermitian singular-value lower bound.

If \(\omega^2=0\), the eight \(Z_A\) are mutually isotropic. They remain linearly independent: their Cartan components are the columns of \(C\), whose Gram is the strictly positive real \(2\beta^2I_8\). Choose dual isotropic Clifford generators and realize this sixteen-dimensional hyperbolic space by fermionic annihilators \(a_A\) and creators \(a_A^\dagger\). The active space now includes the eight residual generators as well, and has representation
\[
\mathcal S_8\otimes\Lambda^\bullet\mathbb C^8,
\qquad \dim=16\cdot256=4096.
\]
Up to a nonzero scalar, the defect is
\[
D=\sum_A\gamma_{{\rm res},A}a_A.
\tag{T.24}
\]
Let \(E=\sum_A\gamma_{{\rm res},A}a_A^\dagger\) and let \(N\) be exterior degree. The graded tensor signs give
\[
[D,E]=2N-8,\qquad
[2N-8,D]=-2D,\qquad
[2N-8,E]=2E.
\tag{T.25}
\]
Thus \(D,-E,2N-8\) form an \(\mathfrak{sl}_2\) triple. Its weight character is
\[
16(t+t^{-1})^8.
\]
All irreducible highest weights are even. Each irreducible summand has one lowest-weight vector and one zero-weight vector, so
\[
\dim\ker D=16\binom84=1120.
\tag{T.26}
\]
A simultaneous orthogonal reflection of the eight residual and exterior indices preserves their contraction in \(D\) and reverses residual chirality; its Pin lift therefore divides this kernel equally between the two chiralities. The dark half has kernel \(560\) inside a domain of dimension \(2048\).

The remaining thirty-two Clifford generators contribute a spectator factor \(2^{16}\). Consequently
\[
560\cdot2^{16}=35\cdot2^{20},\qquad
1488\cdot2^{16}=93\cdot2^{20}.
\tag{T.27}
\]
The complete defect rank is therefore unchanged even at \(\omega^2=0\). The operator there is nilpotent in the exterior realization, so a real positive-loss interpretation would be incorrect. This exceptional-case calculation is needed for a forbidden characteristic; treating \(\kappa^2\) as a positive real square at complex velocity would miss it.

The argument assumes a real regular configuration, with complex velocity allowed. Analytic continuation of the configuration itself requires retaining the nonzero-rank condition on the continued Cartan map \(C\); no assertion across its possible complex singular set is made.

## Evaluation on the actual rotating well

The equal-rank-four relative equilibrium in the occupied triangle well
has orthonormal Jacobi vectors
\[
x(t)=\rho(\cos\omega_{\rm rot}t\,e_1+\sin\omega_{\rm rot}t\,e_3),
\qquad
y(t)=\rho(\cos\omega_{\rm rot}t\,e_2+\sin\omega_{\rm rot}t\,e_4),
\qquad \rho=s/\sqrt2.
\tag{T.28}
\]
All root lengths equal \(s\). The actual principal equilibrium condition
is
\[
\omega_{\rm rot}^2=\frac3s,\qquad j^2=\frac{3s^3}{4}.
\tag{T.29}
\]
At the normalized occupied well \(s=2/9\), this gives
\(\omega_{\rm rot}=3\sqrt6/2\).

Choose root angles \(0,2\pi/3,4\pi/3\), their positive half-angle
spinors, and the compatible residual coefficients
\[
h=(1,-1,1)/\sqrt3.
\]
Here \(\dot r=\dot\theta_r=0\), whereas
\[
v_r=\omega_{\rm rot}
(\cos\theta_r\,e_3+\sin\theta_r\,e_4).
\]
The two sums in (T.19) have squared lengths
\(3s\omega_{\rm rot}^2/8\) each, while \(u=0\).
Consequently the exact covariant defect scale on this actual orbit is
\[
\boxed{
\kappa^2=\frac{\omega_{\rm rot}^2}{4},
\qquad
2\beta^2=\omega_{\rm rot}^2,
\qquad
\omega^2=\frac54\omega_{\rm rot}^2.
}
\tag{T.30}
\]
Thus the \(35/93\) instantaneous split occurs on the actual high-angular
well motion, with a definite nonzero scale; it is not restricted to a
prepared zero-velocity test.

The full co-moving matrix, including the rotation of the Cartan
Clifford module, is derived in
[rotating-orbit transport](rotating-orbit-transport.md).
The resulting invariant-subspace calculation is in
[rotating-orbit dark kernel](rotating-orbit-dark-kernel.md).
It finds a four-flavor real orbit of the residual eight-plane and a
\(294\)-dimensional negative-chirality invariant factor, tensored with
the complete \(2^{12}\)-dimensional Clifford spectator module, per
circulation. Therefore actual evolution on this orbit leaves a
nontrivial parallel subspace in the leading vertex kernel. This
strengthens, rather than removes, the warning against treating the
instantaneous non-invariance as an injectivity statement.

## The remaining dynamical test

The result is an exact non-invariance and kernel calculation for the complete first transport defect. It does not show that the same matched core field must leave the leading vertex kernel. A nonzero field could lie in the moving \(35\)-dimensional active defect kernel while remaining in \(\operatorname{Ran}P_{\mathcal D}\), provided its subsequent covariant derivatives and the actual evolution preserve the necessary constraints.

The rotating-orbit calculation now resolves this common-invariant-subspace test on that specified principal motion, and its answer is nonempty. The remaining test must include actual transport away from the orbit, the higher canonical vertices, and all outgoing-channel conditions on the same matched field. Neither the pointwise kernel in (T.22) nor the parallel orbit kernel supplies an exact global dark core. The complete core matching kernel, positive eigenstate existence, and an upper bound on SU(3) positive point spectrum remain undecided.

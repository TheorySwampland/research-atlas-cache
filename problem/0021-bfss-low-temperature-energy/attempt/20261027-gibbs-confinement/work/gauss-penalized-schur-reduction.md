# A Gauss-compatible charged Schur reduction

## Result and scope

The local-singlet projection of the tensor-color construction does not commute with the target Gauss projection. Applying a Schur complement and then imposing an ordinary singlet condition on its complement would therefore change the problem. This note avoids that operation. A bounded positive penalty, vanishing exactly on target physical states, first separates all target nonsinglets from the energy window of interest. Schur elimination of the high-energy local-singlet block can then be performed on the ambient finite space without losing the target Gauss law.

The result is a positive, energy-independent operator on the locally charged complement. It retains both the induced self-energy and the induced inner product. Its low eigenvalues, including multiplicities, approximate the actual physical eigenvalues with a quadratic error in energy density. A dressed-graph reconstruction into the exact physical space has a uniformly invertible Gauss Gram matrix on every sufficiently low effective-energy subspace. No small off-diagonal-coupling assumption is made.

This is a same-target-rank construction. It does not identify the effective operator with a sum of smaller-rank BFSS Hamiltonians, supply the required entropy amplification, or establish a planar limit. The target projector remains an explicit input; evaluating it has not become inexpensive.

## Input and convention

Fix integers n,q>=2 and target rank M=qn. On the full ambient finite Fock window with target boson number at most L=ceil(K M^2), K>=1, set
\[
h=M^{-2}\mathsf P_L H_{M,m}^{\rm amb}\mathsf P_L.
\tag{1}
\]
All sixteen real fermion species and the original prescribed interaction are retained. Let Pi be the target SU(M) singlet projector in this window. Then h>=0 and [h,Pi]=0. Let P be the product of the q^2 source-copy singlet projectors under the specified tensor-color coordinate identification, with the auxiliary factor unrestricted, and let Q=I-P. Both P and Pi preserve the Fock window, but [P,Pi]=0 is not assumed.

The eighth- and ninth-batch results, read at cache commit b8533c13a918ae3f9b629ea688f44d1ff957421c, supply
\[
PhP\succeq\kappa P,\qquad \|QhP\|\le\Lambda,
\tag{2}
\]
\[
\kappa=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3},\qquad
\Lambda=144q^2(q^2+1)^4(2K+10)^2+8\sqrt{K+5}.
\]
See [local-singlet tensor gap](local-singlet-tensor-gap.md), [local-singlet off-diagonal estimate](local-singlet-offdiagonal.md), and [charged low-energy Gram](charged-low-energy-gram.md). The gap and off-diagonal estimate hold for m>=0 in the stated finite-window realization. Their existing proof status is inherited, not upgraded by this deduction.

The finite-dimensional theorem below needs only h>=0, [h,Pi]=0, and (2). In particular, it does not use the extensive heat-covering theorem, dilute-block pressure bound, or a limiting pressure. The coupling bound controls the effective metric; the sharper eigenvalue-error estimate itself needs only the compressed gap.

## A penalty that does not change physical low energies

Define, in energy-density units,
\[
h_\sharp=h+\kappa(I-\Pi).
\tag{3}
\]
On the target physical space this is exactly h, with no energy shift. On its orthogonal complement its spectrum lies in [kappa,infinity), because h>=0 and [h,Pi]=0. Therefore, for 0<=x<kappa,
\[
\mathbf1_{[0,x]}(h_\sharp)
=\Pi\mathbf1_{[0,x]}(h),
\tag{4}
\]
where the right side is extended by zero to the ambient space. No limit of an infinite penalty is required. In unnormalized units the added term is kappa M^2(I-Pi). It is an auxiliary ambient operator and is never used to replace the physical canonical trace.

Write its P,Q blocks as
\[
h_\sharp=\begin{pmatrix}A&B^*\\B&C\end{pmatrix}.
\tag{5}
\]
The positive penalty preserves A>=kappa I. Moreover,
\[
\|B\|\le b:=\Lambda+\kappa/2.
\tag{6}
\]
Indeed B=QhP-kappa QPiP. For any two orthogonal projections, putting R=PPiP on P gives
\[
P\Pi Q\Pi P=R-R^2\preceq\tfrac14 I,
\]
so ||QPiP||<=1/2. No commutation of the projections is used.

## Exact elimination and physical reconstruction

For real x<kappa, define
\[
F(x)=C-xI-B(A-xI)^{-1}B^*,\qquad
T(x)=\begin{pmatrix}-(A-xI)^{-1}B^*\\I_Q\end{pmatrix}.
\tag{7}
\]
Direct multiplication gives
\[
(h_\sharp-xI)T(x)=\begin{pmatrix}0\\F(x)\end{pmatrix}.
\tag{8}
\]
Thus v -> T(x)v is a bijection between ker F(x) and ker(h_sharp-xI), with inverse Q. For 0<=x<kappa every reconstructed vector is automatically a target singlet by (4), even though v itself need not transform as a target singlet in Q. Multiplicities are exactly preserved.

For completeness, the triangular matrix
\[
L(x)=\begin{pmatrix}I&-(A-xI)^{-1}B^*\\0&I\end{pmatrix}
\]
satisfies
\[
L(x)^*(h_\sharp-xI)L(x)=\operatorname{diag}(A-xI,F(x)).
\tag{9}
\]
Consequently the physical counting function
\[
\mathcal N_s(x)=\operatorname{Tr}_{\Pi\mathscr E_L}\mathbf1_{[0,x]}(h|_{\Pi\mathscr E_L})
\]
equals the number of nonpositive eigenvalues of F(x) for 0<=x<kappa. Nonpositive includes zero, so this statement also treats eigenvalues exactly at the chosen threshold.

The exact reconstructed norm and spectral derivative are
\[
T(x)^*T(x)=I+B(A-xI)^{-2}B^*=-F'(x).
\tag{10}
\]
This inner product is part of the reduction. It cannot generally be replaced by the identity.

## A positive energy-independent effective Hamiltonian

At zero spectral parameter put
\[
D=C-BA^{-1}B^*,\qquad Z=I+BA^{-2}B^*,
\]
\[
h_{\rm eff}=Z^{-1/2}DZ^{-1/2}.
\tag{11}
\]
Here Z denotes an effective metric, not a partition function. Positivity of h_sharp and (9) at zero give D>=0. The metric obeys
\[
I\preceq Z\preceq[1+b^2/\kappa^2]I.
\tag{12}
\]
Its condition bound is independent of n and m at fixed q,K. It need not tend to one.

In fact the static dressed graph
\[
T_0=\begin{pmatrix}-A^{-1}B^*\\I\end{pmatrix},\qquad
U_0=T_0Z^{-1/2}
\tag{13}
\]
is an isometry from Q into the ambient finite space and satisfies exactly
\[
U_0^*h_\sharp U_0=h_{\rm eff}.
\tag{14}
\]
Thus (11) is a genuine positive Hermitian operator, not just a nonlinear eigenvalue equation. Its eigenvectors on the whole Q space are not all physical target eigenvectors; only the reconstructions and comparisons specified below are asserted.

The self-energy BA^{-1}B^* has norm at most b^2/kappa. Both it and Z-I are of order one in energy-density normalization under the available bounds. Dropping either is unjustified. Retaining Z is what improves a fixed multiplicative eigenvalue distortion to an error quadratic in small energy density.

## Counting and eigenvalue comparison

For 0<=x<kappa, the exact resolvent expansion gives
\[
F(x)=D-xZ-x^2 B A^{-2}(A-xI)^{-1}B^*.
\tag{15}
\]
Since A>=kappa I,
\[
0\preceq x^2 B A^{-2}(A-xI)^{-1}B^*
\preceq\frac{x^2}{\kappa-x}(Z-I)
\preceq\frac{x^2}{\kappa-x}Z.
\tag{16}
\]
Congruence by Z^{-1/2} and (9) therefore prove
\[
\boxed{\mathcal N_{\rm eff}(x)\le\mathcal N_s(x)
\le\mathcal N_{\rm eff}\!\left(\frac{\kappa x}{\kappa-x}\right),
\qquad 0\le x<\kappa.}
\tag{17}
\]
All counting functions use the ordinary multiplicity, without fermion signs or a state-count loss. Equivalently, for 0<=y<kappa,
\[
\mathcal N_s\!\left(\frac{\kappa y}{\kappa+y}\right)
\le\mathcal N_{\rm eff}(y)\le\mathcal N_s(y).
\tag{18}
\]

Let e_j be the physical eigenvalue densities, in nondecreasing order and with multiplicity, and let t_j be those of h_eff. Every physical eigenvalue below kappa has a corresponding effective eigenvalue, and
\[
\boxed{e_j<\kappa\quad\Longrightarrow\quad
 e_j\le t_j\le\frac{\kappa e_j}{\kappa-e_j},\qquad
0\le t_j-e_j\le\frac{e_j^2}{\kappa-e_j}.}
\tag{19}
\]
The upper bound follows from the right inequality in (17) at x=e_j. The lower bound follows either from (17) below e_j or from min--max applied to (14), using (4). No smallness of b/kappa and no spacing between low-energy levels is needed. When e_j=0, the correspondence is exact.

Pairing the ordered eigenbases gives an isometry V from any physical spectral subspace [0,e], e<kappa, into Q such that
\[
h_s|_{[0,e]}\preceq V^*h_{\rm eff}V
\preceq h_s|_{[0,e]}+\frac{e^2}{\kappa-e}I.
\tag{20}
\]
This spectral isometry preserves the entropy of every density on that subspace exactly. In unnormalized units the energy error is at most M^2 e^2/(kappa-e). It is an existence-and-comparison construction, not an efficient way to compute the eigenbases or a map from rank n to rank qn.

## A well-conditioned Gauss Gram on the dressed low-energy graph

There is also an explicit polar reconstruction, unlike the uncontrolled Gram of the undressed product-singlet embedding. Fix 0<=e<kappa and let E=1_[0,e](h_eff). In the following formulas all source operators are restricted to E Q. Define
\[
G_E=E U_0^*\Pi U_0 E,\qquad
A_E=E U_0^*\Pi h\Pi U_0 E,\qquad D_E=h_{\rm eff}|_{EQ}.
\tag{21}
\]
Because h_sharp>=kappa(I-Pi), (14) gives
\[
\boxed{I-G_E\preceq D_E/\kappa\preceq(e/\kappa)I,
\qquad G_E\succeq(1-e/\kappa)I.}
\tag{22}
\]
There is no discarded Gram kernel on this subspace. The exact target-singlet isometry
\[
V_E=\Pi U_0 E G_E^{-1/2}
\tag{23}
\]
satisfies V_E^*V_E=I. It preserves entropy for every density on EQ. This addresses the target Gauss constraint directly, not a separate local constraint on Q.

Since h commutes with Pi, the omitted sector is positive and carries the penalty. Thus
\[
0\preceq A_E\preceq D_E-\kappa(I-G_E)\preceq D_E.
\tag{24}
\]
The transported physical Hamiltonian is exactly G_E^{-1/2}A_EG_E^{-1/2}. If z=e/kappa, then ||G_E^{-1/2}-I||<=(1-z)^{-1/2}-1. Expanding the two factors around I in the upper bound from (24) proves
\[
\boxed{V_E^*hV_E\preceq D_E+\frac{e^2}{\kappa-e}I.}
\tag{25}
\]
This is an upper energy comparison for the actual physical reconstruction, not a bound on an unprojected energy substituted for it. No commutation of G_E and D_E is required.

One obtains a stronger ordered-eigenvalue assertion directly from (24). On the span of the first j eigenvectors of D_E, with eigenvalue bound t_j<=e,
\[
A_E-t_jG_E\preceq D_E-t_jI-(\kappa-t_j)(I-G_E)
\]
is nonpositive as a compressed form. Generalized min--max therefore shows that the j-th eigenvalue of V_E^*hV_E is at most t_j. A spectral relabelling can accordingly give an entropy-preserving physical map whose transported energy is nonincreasing. The directly defined polar map already has the uniform bound (25), so such relabelling is not needed for that statement.

For the explicit polar map and any density sigma on EQ,
\[
S(V_E\sigma V_E^*)=S(\sigma),\qquad
\mathcal F_{M,\beta}(V_E\sigma V_E^*)
\ge S(\sigma)-\beta M^2\operatorname{Tr}(h_{\rm eff}\sigma)
-\beta M^2\frac{e^2}{\kappa-e}.
\tag{26}
\]
The output is a genuine physical trial state of the original Hamiltonian. This does not supply q^2 times a rank-n entropy: sigma is a state of the target-dependent effective operator.

## Relation to the preceding Gram obstruction

The earlier lower constraints concerned J with range in P, the locally singlet product sector. The new dressed graph begins in Q and includes the response -A^{-1}B^*. It is not contained in P. Therefore the lower Gram bound (22) does not contradict or upgrade the old Gram upper bounds, and it does not prove that J^*Pi J for the old product map is invertible.

The construction explicitly admits the local charges that the previous batch showed to be necessary. It avoids both false shortcuts: projecting a locally charged complement as if it carried the original target representation, and assuming a projection success probability suffices to control the transported interaction.

## Source and evidence boundary

The Schur/Feshbach transformation, block congruence and induced norm are standard tools. Primary references checked for context are M. Griesemer and D. Hasler, [On the Smooth Feshbach-Schur Map](https://arxiv.org/abs/0704.3244), introduction and Theorem 1, and G. Dusson, I. M. Sigal and B. Stamm, [The Feshbach-Schur map and perturbation theory](https://arxiv.org/abs/2105.02058), Theorem 1.2 and Corollary 1.3. Their general method is not claimed as new. All finite-matrix identities and inequalities needed here are proved above; no perturbative small-coupling theorem is applied outside its hypotheses.

The contribution of this batch is the stated composition with the BFSS local gap and off-diagonal budget: an exact finite penalty for the noncommuting Gauss constraint, a rank-uniform effective metric, physical low-level counting with quadratic density error, and a controlled physical Gram and energy reconstruction on the dressed graph. The inherited operator estimates have not been independently reaudited here. No numerical example, parameter scan, old-script rerun, independent subagent review, or formal verification was performed.

The construction is finite-window and same rank. Its massless finite-window version does not assert a finite massless full-space heat trace. Full-spectrum transfer at fixed positive mass, higher-order spectral certificates, and the precise state-counting consequence are developed in [charged effective counting](charged-effective-counting.md). The cross-rank energy/entropy comparison and the original ordered energy limits and low-temperature coefficient remain unproved.

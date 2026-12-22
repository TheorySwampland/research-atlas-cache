# Numerical cubic counts and the septic module at a fixed center

Date: 2026-10-28, Asia/Shanghai. Status: new numerical and finite-matrix deductions for the actual full minimum-selector ring. The inherited source inputs retain their pending independent mathematical review. The first result bounds the actual primitive cubic count using the full canonical fixed divisor and all moving base points. The second identifies a finite module controlling which fixed centers retain quartic tangent directions. Neither result produces a nonzero tangent or excludes the remaining non-complete-intersection centers.

## Results and scope

Use the actual nonfibred source with
\[
V=H^3\ge730,\qquad r=\dim R_1,\qquad J=3r-V,
\qquad \tau=V-3r+9=9-J\ne0.
\tag{NB1}
\]
Its full minimal presentation has variable spaces
\[
P=\operatorname{Sym}(U_1\oplus U_2\oplus C\oplus W),
\quad
(\deg U_1,\deg U_2,\deg C,\deg W)=(1,2,3,4),
\]
\[
\dim U_1=r,\qquad
\dim U_2=\eta,\qquad
\dim C=\mu,\qquad
\dim W=w.
\tag{NB2}
\]
Here \(\eta,\mu,w\) are the actual primitive generator counts; in particular
\[
C=R_3/(R_1R_2),\qquad
W=R_4/(R_1R_3+R_2R_2).
\]
No independence of the polynomial products of lower-weight generators is assumed.

On the actual resolved canonical surface \(\Sigma\), write
\[
K=K_\Sigma,\qquad |K|=|M|+Z,\qquad
a=KZ,\quad b=MZ,\quad k_Z=h^1(Z,\mathcal O_Z).
\]
Resolve every isolated moving base point, of successive multiplicity \(m_i\), and put
\[
q_{\rm pt}=\sum_i m_i^2,\qquad
p_{\rm pt}=\sum_i m_i,\qquad
\beta_{\rm mov}=V-d=a+b+q_{\rm pt}.
\tag{NB3}
\]
The canonical moving defect \(\beta_{\rm mov}\) is distinct from the trace form \(\beta_\xi\) below. Set
\[
\Gamma_Z
=2k_Z+\frac{3(\beta_{\rm mov}-a)-p_{\rm pt}}2
=2k_Z+\frac{3b+3q_{\rm pt}-p_{\rm pt}}2.
\tag{NB4}
\]
This is a nonnegative integer: \(b\) is even and \(q_{\rm pt}\equiv p_{\rm pt}\pmod2\).

**Theorem 1 — two bounds for the actual cubic count.**
\[
\boxed{
3w\le\mu\le
\min\{V-r+2+k_Z,\ r-4+\Gamma_Z\}.
}
\tag{NB5}
\]
The lower bound is inherited from weighted Francia restriction. Both upper bounds are proved here, by restricting the actual multiplication to the integral moving curve. The pencil proof retains the fact that the restricted bicanonical space can be incomplete.

For a primary-zero cubic class \(\xi\in K_{\rm tan}:=\ker c_3\), use the centered representatives and put
\[
s_\xi=\dim L_\xi(\ker\rho),\qquad
\rho:E_6\twoheadrightarrow\operatorname{Sym}^2C.
\tag{NB6}
\]
If \(\xi\) integrates, either of the inequalities
\[
\boxed{s_\xi>2r-6+k_Z}
\qquad\text{or}\qquad
\boxed{V-4r+12+s_\xi>\Gamma_Z}
\tag{NB7}
\]
forces a nonzero-index fixed center at which the actual four-dimensional fiber is not a local complete intersection. Its tangent dimension is at least seven. These are new sufficient numerical conditions for the previous local-index obstruction; they do not assert that such a center is impossible.

The source bounds \(k_Z\le a\le3\beta_{\rm mov}/5\) also give the convenient coarser form
\[
\mu\le r-4+\left\lfloor\frac{9\beta_{\rm mov}}5\right\rfloor.
\tag{NB8}
\]
Thus the second inequality of (NB7) can be replaced by
\[
V-4r+12+s_\xi>
\left\lfloor\frac{9\beta_{\rm mov}}5\right\rfloor.
\]
For \(\beta_{\rm mov}=0\), this says \(\mu\le r-4\), and \(V>4r-12-s_\xi\) suffices. That specialization has \(w=0\); it is not asserted to be a genuine quartic branch.

**Theorem 2 — a finite module detects quartic directions.** For every primary-zero candidate, its exact candidate polynomial algebra, after killing all weight-one and weight-two variables, has the form
\[
B_\xi=H_\xi\ltimes\mathcal M_\xi,\qquad
\mathcal M_\xi^2=0,\qquad
\dim_{\mathbb C}\mathcal M_\xi\le w.
\tag{NB9}
\]
Here \(H_\xi\) is the existing finite center algebra. The action on \(\mathcal M_\xi\) is computed from the pure quartic terms in the actual septic first corrections. One need not assume that the preliminary matrices commute: an explicit invariant quotient of the \(w\)-dimensional generator space imposes exactly that compatibility.

If \(B_7(a)\) is the septic Jacobian submatrix on the quartic columns at a center \(a\), then
\[
q_a:=w-\operatorname{rank}B_7(a)
=\dim_{\mathbb C}\bigl(\mathcal M_\xi\otimes_{H_\xi}\mathbb C_a\bigr),
\qquad
\boxed{\sum_{a\in\operatorname{Spec}H_\xi(\mathbb C)}q_a\le w.}
\tag{NB10}
\]
Only at most \(w\) distinct centers can have \(q_a>0\). This number is the quartic contribution after the weight-one and weight-two coordinates have been killed, not the entire character-\(\zeta\) tangent dimension of the ambient fiber.

The three full Jacobian blocks admit the triangular and quotient formulas in Section 5. In addition, every nonzero actual class \(\xi\in K_{\rm tan}\) satisfies
\[
\boxed{A_4(a)\ne0\quad\text{for every }a\in C^*.}
\tag{NB11}
\]
The matrix \(A_4(a)\) is the quartic-row, weight-one-column block. Its nonvanishing follows from the actual quartic tangent detector, rather than from the weights.

## Inputs and direct references

All source-specific statements are pinned to
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [all-Chern ring interface](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md), equations (3), (7)–(11), (18), supplies the resolved canonical surface, the full base identity, \(q(\Sigma)=0\), \(p_g(\Sigma)=r-1\), the defect bounds, and the mixed Artin Hilbert vector.
- The [moving-curve rank lemma and two quadratic parameters](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md) retain the actual injective degree-one restriction and the regular parameters of degrees \((1,1,2,2)\).
- The [canonical quartic cohomology theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/canonical-quartic-cohomology-bound.md), “The actual Artin pairing,” equations (11)–(12), and “Restricting the radical to the moving curve,” equations (17)–(18), supplies the full canonical-curve restriction and the exact defect \(k_Z\) in the bicanonical image. Its theorem includes \(k_Z\le KZ=a\).
- The [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md), equations (2), (5), (24), (49), supplies \(2w\le10-J\), \(\mu\ge3w\), and the exact septic and octic relation counts.
- The [weighted square-zero quotient](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/quintic-weight-linear-integration-kernel.md), equation (17), identifies the pure septic and octic coefficients with \(C\otimes W\) and \(\operatorname{Sym}^2W\).

The local inputs are the [full weighted quartic detector](low-weight-window.md), the [complete cubic obstruction](cubic-obstruction-kernel.md), the [moving-center incidence](cubic-moving-center-incidence.md), the [fixed-section trace calculation](cubic-fixed-section-obstruction.md), the [moment algebra](cubic-moment-algebra-quotient.md), and the [local-complete-intersection index bound](cubic-lci-fixed-center-bound.md).
For the ordinary Riemann–Roch and Serre duality calculation on the smooth moving curve, see [Stacks, Lemma 53.5.2, tag 0BS6](https://stacks.math.columbia.edu/tag/0BS6). The pencil exact sequence and the finite-module statements needed below are proved explicitly.

## 1. The missing multiplication rank, and a first upper bound

For the numerical calculation choose general actual regular parameters \(s_1,s_2,\theta_1,\theta_2\) and write
\[
Q=R/(s_1,s_2,\theta_1,\theta_2).
\]
Their degrees at most two preserve the primitive cubic quotient. If
\[
m_3=\dim\operatorname{im}(Q_1\otimes Q_2\longrightarrow Q_3),
\]
then the exact formula is
\[
\boxed{\mu=2V-2r+4-m_3.}
\tag{NB12}
\]
The Hilbert vector determines \(\dim Q_3\), not the rank \(m_3\).

The number \(\mu\) is intrinsic to \(R\). These general parameters can therefore be chosen for the multiplication estimate without changing the parameter choice previously used to define the centered trace of a candidate. No invariance of the trace form under changing that choice is assumed.

Before the two quadratic parameters, the source identifies
\[
A:=R/(s_1,s_2)=
\bigoplus_{n\ge0}H^0(D,nK|_D),
\qquad D=C_0+Z,\quad C_0\in|M|\text{ general integral}.
\tag{NB13}
\]
Let \(P_C\) and \(W_C\) be the images on \(C_0\) of \(A_1\) and \(A_2\). The actual source restrictions give
\[
\dim P_C=r-2,\qquad
\dim W_C=V+1-k_Z.
\tag{NB14}
\]
The first restriction is injective. For the second, the residual exact sequence
\[
0\longrightarrow\omega_Z\longrightarrow\omega_D
\longrightarrow\omega_D|_{C_0}\longrightarrow0,
\qquad \omega_D=2K|_D,
\]
has global-section kernel \(H^0(Z,\omega_Z)\), of dimension \(k_Z\). Thus the restriction loses exactly \(k_Z\) dimensions from \(A_2\); its image is not replaced by the complete space on \(C_0\) or its normalization.

For two nonzero finite-dimensional section spaces on an integral curve, their product has dimension at least the sum of their dimensions minus one. One direct proof chooses a smooth point and bases with strictly increasing vanishing orders. Products of every first-space basis element with the first second-space element, followed by the last first-space element with each remaining second-space element, have distinct orders. Applying this to (NB14) yields
\[
\dim(P_CW_C)\ge V+r-2-k_Z.
\tag{NB15}
\]

The image of \(A_1A_2\) on \(C_0\) is exactly \(P_CW_C\). In degree three the denominator for \(A\to Q\) is
\[
\theta_1A_1+\theta_2A_1,
\]
of dimension at most \(2(r-2)\), and this denominator is contained in \(A_1A_2\). Consequently
\[
m_3\ge\dim(P_CW_C)-2(r-2)
\ge V-r+2-k_Z.
\tag{NB16}
\]
Combining (NB12) and (NB16) proves \(\mu\le V-r+2+k_Z\). Both the incomplete restriction and the entire quadratic-parameter denominator have been accounted for.

## 2. The stronger free-pencil estimate on the resolved moving curve

Let \(\pi:\Sigma'\to\Sigma\) resolve the isolated base points of \(|M|\), including infinitely near ones. In terms of total transforms of the successive exceptional curves, put
\[
T=\pi^*K,\qquad
M'=\pi^*M-\sum_i m_iE_i^{\rm tot},\qquad
B=T-M'=\pi^*Z+\sum_i m_iE_i^{\rm tot},
\]
\[
E=K_{\Sigma'}-T=\sum_iE_i^{\rm tot}.
\tag{NB17}
\]
Every blowup used here has \(m_i\ge1\). Hence
\[
B-E=\pi^*Z+\sum_i(m_i-1)E_i^{\rm tot}\ge0.
\tag{NB18}
\]
No fixed component or point multiplicity has been discarded.

The complete system \(|M'|\) is free and defines a birational map onto a surface. A general member \(C'\in|M'|\) is therefore smooth and integral. It is the proper transform of the general \(C_0\) in (NB13). Let
\[
L=M'|_{C'},\qquad D_{\rm pen}=(2T-M')|_{C'}.
\]
Since \(q(\Sigma')=q(\Sigma)=0\), the exact sequence for \(C'\in|M'|\) gives
\[
h^0(C',L)=h^0(\Sigma',M')-1=r-2.
\tag{NB19}
\]
The image \(P_C\), pulled back to \(C'\), is the complete space \(H^0(C',L)\) multiplied by the fixed section of \(B|_{C'}\). Indeed multiplication by the fixed divisor identifies the surface sections of \(K\) and \(M'\), and restriction of \(M'\) is surjective by the same exact sequence. Multiplication by that fixed section is injective on the integral curve.

Pullback identifies \(W_C\) with its image in \(H^0(C',2T|_{C'})\), without changing its dimension. Choose a general two-dimensional pencil \(P_0\subset H^0(C',L)\). It has no common zero, so its evaluation sequence is
\[
0\longrightarrow L^{-1}
\longrightarrow P_0\otimes\mathcal O_{C'}
\longrightarrow L\longrightarrow0.
\]
Tensor by \(2T|_{C'}\) and take sections. The kernel of the restricted multiplication map
\[
P_0\otimes W_C\longrightarrow H^0(C',(M'+2T)|_{C'})
\]
is a subspace of \(H^0(C',D_{\rm pen})\). Therefore
\[
\dim(P_CW_C)\ge
2(V+1-k_Z)-h^0(C',D_{\rm pen}).
\tag{NB20}
\]
This is an inequality for the incomplete \(W_C\). Surjectivity onto all sections of \(2T|_{C'}\) has not been used.

Subtracting the same denominator of dimension at most \(2(r-2)\) as in Section 1, and then using (NB12), gives
\[
\boxed{\mu\le h^0(C',D_{\rm pen})+2k_Z-2.}
\tag{NB21}
\]
The term \(2k_Z\) appears because the pencil has two sections and each copy uses the actual image \(W_C\) of dimension \(V+1-k_Z\).

The intersection and genus formulas are
\[
(M')^2=V-\beta_{\rm mov},\qquad
TM'=V-a,\qquad EM'=p_{\rm pt},
\]
\[
g(C')=1+V-\frac{a+\beta_{\rm mov}-p_{\rm pt}}2,
\qquad
\deg D_{\rm pen}=V+\beta_{\rm mov}-2a.
\tag{NB22}
\]
Adjunction also gives
\[
\omega_{C'}\otimes D_{\rm pen}^{-1}
=(M'+E-B)|_{C'}.
\]
By (NB18) this line bundle injects into \(L=M'|_{C'}\). The effective divisor \(B-E\) has no \(C'\) component, so the restriction is a genuine injective map of line bundles. Serre duality and (NB19) imply
\[
h^1(C',D_{\rm pen})\le r-2.
\tag{NB23}
\]
Riemann–Roch now gives
\[
\begin{aligned}
h^0(C',D_{\rm pen})
&=\deg D_{\rm pen}-g(C')+1+h^1(C',D_{\rm pen})\\
&\le r-2+
\frac{3(\beta_{\rm mov}-a)-p_{\rm pt}}2.
\end{aligned}
\tag{NB24}
\]
Equations (NB21) and (NB24) prove the second upper bound in (NB5).

Finally,
\[
\Gamma_Z
\le 2a+\frac{3(\beta_{\rm mov}-a)}2
=\frac{3\beta_{\rm mov}+a}{2}
\le\frac{9\beta_{\rm mov}}5.
\tag{NB25}
\]
Integrality gives (NB8). This uses the actual full fixed-cycle bound \(k_Z\le a\); it does not replace \(k_Z\) by the primitive quartic count \(w\).

## 3. Exactly when the numerical trace test applies

For a primary-zero candidate, the finite center algebra obeys
\[
\operatorname{length}H_\xi\le1+\mu-s_\xi.
\tag{NB26}
\]
If it integrates and every nonzero-index center is a local complete intersection, the preceding local-index theorem gives
\[
|\tau|\le\operatorname{length}H_\xi.
\tag{NB27}
\]
Substituting either upper bound from (NB5) into \(\tau>1+\mu-s_\xi\) proves (NB7). If one of those sufficient inequalities holds, its right-hand comparison is at least one, so \(\tau\) is automatically positive.

The source budget \(2w\le10-J\) implies \(J\le10\). Thus the only negative-trace value is \(\tau=-1\), at \(J=10,w=0\); the excluded zero-trace case is \(J=9,w=0\). At \(J=8\), \(\tau=1\). For a nonempty center algebra neither \(\tau=-1\) nor \(\tau=1\) can violate (NB27) by length alone. The strict length-excess method can start only at \(J\le7\), although a reduced-center parity obstruction can still apply in the other nonzero-trace cases.

On the genuine quartic branch define the nonnegative integers
\[
\delta=10-J-2w,\qquad \epsilon=\mu-3w.
\tag{NB28}
\]
Then the coarse trace-excess condition is exactly
\[
\boxed{
\tau>1+\mu-s_\xi
\quad\Longleftrightarrow\quad
\delta+s_\xi>w+\epsilon+2.
}
\tag{NB29}
\]
Equivalently, using the actual multiplication rank,
\[
\boxed{
\tau>1+\mu-s_\xi
\quad\Longleftrightarrow\quad
m_3+s_\xi>V+r-4.
}
\tag{NB30}
\]
These equalities show why \(\mu\ge3w\) and \(\tau\ge2w-1\) alone do not force the desired inequality. The new upper bounds give additional sufficient subbranches, while leaving the actual multiplication rank and correction rank as meaningful data.

There is a useful way to certify reducedness from the existing moment data. Suppose \(\xi\) is integrated and put \(k_\xi=\operatorname{rank}\beta_\xi\). The number of centers with nonzero index is \(k_\xi+1\). If
\[
k_\xi+s_\xi=\mu,
\tag{NB31}
\]
then (NB26) is squeezed between \(k_\xi+1\) distinct active points and \(k_\xi+1\) total scheme length. Hence \(H_\xi\) is reduced, all of its centers have nonzero index, and its length is \(k_\xi+1\). If all those centers are local complete intersections, the stronger necessary conditions become
\[
|\tau|\le k_\xi+1,\qquad
\tau\equiv k_\xi+1\pmod2.
\tag{NB32}
\]
Failure under (NB31) forces a non-complete-intersection center even when the coarse length test (NB29) does not fail.

## 4. The septic module without a commutativity assumption

Fix a primary-zero \(\xi\), its actual first representatives \(u_i\), and its unique second correction \(v_i\). Write
\[
\mathcal F_i^\xi=F_i+u_i+v_i,\qquad
A_\xi^{\rm cand}=P/(\mathcal F_i^\xi).
\tag{NB33}
\]
This is a candidate polynomial algebra used for a finite test. It is identified with a four-dimensional flat deformation fiber only after integration is assumed.

Use coordinates \(x,y,z,w\) in weights \(1,2,3,4\). The pure-coefficient maps give
\[
E_7\xrightarrow{\sim}C\otimes W,\qquad
E_8\xrightarrow{\sim}\operatorname{Sym}^2W.
\tag{NB34}
\]
Indeed the source square-zero quotient makes these maps surjective, and the source counts give equality of dimensions. Products of lower equations have no pure \(zw\) or \(ww\) term, so these maps descend to the minimal relation spaces.

Choose the septic basis \(F_{ij}^{(7)}\) with pure part \(z_iw_j\), and write
\[
u(F_{ij}^{(7)})\big|_{x=y=0}
=\sum_{\ell=1}^w m^{(i)}_{j\ell}w_\ell,
\qquad M_i=(m^{(i)}_{j\ell}).
\tag{NB35}
\]
Each \(M_i\) depends linearly on \(\xi\) in the fixed gauge. Define an operator on the generator space \(W\), with basis \(e_1,\ldots,e_w\), by
\[
T_i(e_j)=-\sum_\ell m^{(i)}_{j\ell}e_\ell.
\tag{NB36}
\]
Thus its ordinary column matrix is \(T_i=-M_i^{\mathsf T}\).

Let \(q_\alpha(z)\) be all the sextic center polynomials:
\[
q_\alpha(z)=\rho(F_\alpha)(z)+L_\xi(F_\alpha)(z)+v_6(F_\alpha),
\qquad
H_\xi=\mathbb C[z]/(q_\alpha).
\tag{NB37}
\]
They include the linear relations from \(\ker\rho\). Modulo every \(x\) and \(y\), the equations of degrees at most five vanish; the sextics are precisely (NB37); the septics are
\[
z_iw_j+\sum_\ell m^{(i)}_{j\ell}w_\ell;
\]
and the octics are all \(w_jw_\ell\). The octic first corrections have weight five and the second corrections weight two, so both vanish in this quotient. Consequently
\[
A_\xi^{\rm cand}/(x,y)
\simeq H_\xi\ltimes\mathcal M_\xi,
\]
\[
\mathcal M_\xi=
\frac{H_\xi\otimes_{\mathbb C}W}
{\langle z_i e_j-T_i(e_j)\rangle_{i,j}}.
\tag{NB38}
\]
The splitting \(H_\xi\to B_\xi\) is the one induced by the \(z\)-polynomials. Relations containing \(w\) produce no additional pure \(z\) relation. This proves the algebra identification, including its square-zero multiplication.

Repeatedly using \(z_i e_j=T_i(e_j)\) shows that the image of \(W\) linearly spans \(\mathcal M_\xi\), proving \(\dim\mathcal M_\xi\le w\). It also gives a small exact construction. Fix an ordering when evaluating the quadratic polynomials \(q_\alpha\) on potentially noncommuting operators, and let
\[
N_0=
\sum_{i,j}\operatorname{im}[T_i,T_j]
+\sum_\alpha\operatorname{im}q_\alpha(T_1,\ldots,T_\mu),
\]
\[
N_{n+1}=N_n+\sum_iT_iN_n,\qquad N=N_n\text{ once stable}.
\tag{NB39}
\]
Stabilization occurs after at most \(w\) strict dimension increases. Then
\[
\boxed{\mathcal M_\xi\simeq W/N.}
\tag{NB40}
\]
To check this, the operators induced on \(W/N\) commute and satisfy every \(q_\alpha\), so \(W/N\) is an \(H_\xi\)-module with the relations of (NB38). Conversely the actual multiplication by the commuting \(z_i\)'s on (NB38) kills every commutator image and every \(q_\alpha(T)\) image, and its kernel in \(W\) is \(T_i\)-stable. The two quotient maps are inverse. Different evaluation orders in (NB39) give the same stable quotient because their differences are generated by commutators.

Thus commutativity holds on the computed quotient, not necessarily on the original \(w\)-dimensional matrices. No new ambient integration assertion is used in this construction.

At a closed center \(a=(a_i)\), the module fiber is
\[
\mathcal M_\xi\otimes_{H_\xi}\mathbb C_a
=W\big/\sum_i\operatorname{im}(a_iI-T_i).
\tag{NB41}
\]
The septic Jacobian submatrix on the quartic columns is
\[
B_7(a)=
\begin{pmatrix}
a_1I+M_1\\
\vdots\\
a_\mu I+M_\mu
\end{pmatrix}.
\tag{NB42}
\]
Equations (NB36)–(NB42) give the equality in (NB10). In particular \(q_a>0\) precisely when the transposed action has a common eigenvector with eigenvalues \(a_i\). One can either use (NB42) directly or first compute \(W/N\) and decompose its commuting action. The support lies in the finite center scheme; arbitrary independent eigenvalues of the preliminary \(M_i\) are not substituted for simultaneous compatibility.

Finally, decompose the finite \(H_\xi\)-module into its local factors \((\mathcal M_\xi)_a\). Each fiber dimension \(q_a\) is at most \(\dim_{\mathbb C}(\mathcal M_\xi)_a\). Summing proves (NB10), more precisely
\[
\sum_a q_a\le\dim_{\mathbb C}\mathcal M_\xi=w-\dim N.
\tag{NB43}
\]

## 5. The complete tangent formula at each center

The preceding fixed-section note already separates the Jacobian by its three characters. The weight cutoff and (NB34) specify the smaller subblocks exactly. With columns ordered as \(z\), then \((x,w)\), then \(y\), all nonzero rows have the form
\[
J_0(a)=D_a\Psi(\xi,a),\qquad
J_1(a)=
\begin{pmatrix}
A_4(a)&0\\
A_7(a)&B_7(a)
\end{pmatrix},
\qquad
J_2(a)=
\begin{pmatrix}
B_5(a)\\
B_8(a)
\end{pmatrix}.
\tag{NB44}
\]
Their row weights are respectively \(6\), \((4,7)\), and \((5,8)\). All weight-two and weight-three rows are zero by minimality and the condition \(\xi\in\ker c_3\).

The entries of \(A_4,B_5,B_7\) have degree at most one in \(a\); the entries of \(A_7,B_8\) have degree at most two. For example, the possible linear terms in a septic equation at a center come from \(xz^2\) and \(zw\) in \(F_7\), from \(xz\) and \(w\) in \(u_7\), and from \(x\) in \(v_7\). There is no quartic-column entry in a quartic row: minimality excludes a linear quartic variable in \(F_4\), and \(u_4\) has weight one.

To retain the \(x\)-\(w\) coupling, let
\[
\pi_a:E_7^*\longrightarrow\operatorname{coker}B_7(a)
\]
be the vector-space quotient, and define
\[
D_1(a):U_1^*\longrightarrow
E_4^*\oplus\operatorname{coker}B_7(a),
\qquad
v\longmapsto(A_4(a)v,\pi_a A_7(a)v).
\tag{NB45}
\]
Here the stars merely indicate coordinate tangent and equation-value spaces. Put
\[
t_a=\mu-\operatorname{rank}J_0(a),\quad
u_a=r-\operatorname{rank}D_1(a),\quad
v_a=\eta-\operatorname{rank}J_2(a).
\tag{NB46}
\]
Elementary block elimination gives
\[
\operatorname{rank}J_1(a)
=\operatorname{rank}B_7(a)+\operatorname{rank}D_1(a).
\]
Hence the tangent dimension of the candidate algebra at the center is exactly
\[
\boxed{
\operatorname{edim}_a A_\xi^{\rm cand}
=t_a+u_a+q_a+v_a.
}
\tag{NB47}
\]
The formula uses no dimension or flatness assertion about that candidate. After integration, its local dimension is four and it is Gorenstein, so a non-complete-intersection center necessarily has
\[
t_a+u_a+q_a+v_a\ge7.
\tag{NB48}
\]
Outside the support of \(\mathcal M_\xi\), \(q_a=0\). The remaining three terms can then be checked without retaining any quartic tangent column.

For completeness, write a quartic equation as
\[
F_4=\sum_{i=1}^{\mu}z_i\ell_i(x)+F_4^{\rm low}(x,y),
\qquad
u(F_4)=\ell_\xi(x).
\]
Its first-order Jacobian at the center is the coefficient row of
\[
\ell_\xi(x)+\sum_i a_i\ell_i(x).
\tag{NB49}
\]
If \(A_4(a)=0\) for some \(a\), the entire quartic tuple of \(\xi\) is the negative of the cubic-translation tuple \(\sum_i a_i\partial_{z_i}F_4\). The full weighted quartic detector therefore gives \(\xi=0\). This proves (NB11) for every nonzero actual class, even before asking whether \(a\) is a center. In particular
\[
u_a\le r-1
\tag{NB50}
\]
for a nonzero class. This is a genuine lower rank condition, but it is only rank at least one; it does not make \(r-1\) small.

## 6. A smaller finite certificate and the remaining numerical boundary

For a specified primary-zero candidate the following procedure uses only the actual correction matrices and finite algebras.

1. Compute \(H_\xi\), its length, and the moment data \(s_\xi,\operatorname{rank}\beta_\xi\). An empty center algebra already excludes integration.
2. Establish a numerical reason that integration would force a non-complete-intersection center: for example \(|\tau|>\operatorname{length}H_\xi\), either condition (NB7), or the saturated-rank parity/size failure (NB31)–(NB32).
3. Form the operators (NB36), compute the stable quotient (NB39), and determine its support among the centers. At most \(w-\dim N\) centers have \(q_a>0\).
4. At every center calculate the three small blocks and the quotient map (NB45). If \(t_a+u_a+q_a+v_a\le6\) everywhere, the candidate cannot integrate.

The contradiction in the last step assumes integration only when invoking the four-dimensional Gorenstein and local-index theorems. A center point together with these ranks is not by itself an integrated deformation.

There is also a joint bound for the centers requiring extra invariant or quartic tangent directions. If the class integrates and \(k_\xi=\operatorname{rank}\beta_\xi\), at most
\[
\mu-s_\xi-k_\xi
\]
of the active centers can have nonreduced fixed local algebra: each such point consumes at least one length beyond the \(k_\xi+1\) distinct active points in (NB26). Combining with (NB43), at most
\[
\boxed{\mu-s_\xi-k_\xi+\dim\mathcal M_\xi}
\tag{NB51}
\]
active centers can have \(t_a>0\) or \(q_a>0\). At every other active center, the exact tangent dimension is just \(u_a+v_a\). This is a count of exceptional centers for the matrix calculation, not a bound for their local traces.

The source Hilbert vector and the generator weights do not supply sufficiently large lower ranks for \(D_1\) and \(J_2\). The nonzero-class statement (NB11) is the available extra rank input; neither the \(\eta\) quadratic variables nor the quartic variables are presumed independent in a tangent space. The new \(\mu\) bounds likewise require the actual canonical moving data, or the actual multiplication rank in (NB12), to improve the trace comparison.

The zero class has the original cone vertex and zero Jacobian in a minimal presentation. That observation is consistent with all the formulas, but says nothing about a nonzero direction; it is not used as a purported counterexample to an assertion about nonzero classes.

The new conclusions are therefore an actual geometric upper bound for \(\mu\), explicit numerical subbranches forcing a non-complete-intersection fixed center, and a finite module and matrix procedure for testing those centers. No actual candidate with a contradictory certificate, common linear family of integrable directions, absolute selector-volume bound, or unrestricted Calabi–Yau Hodge bound is asserted.



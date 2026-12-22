# Residual certificate for the actual compact-source incidence

Date: 2026-10-28. Status: a new sufficient certificate with a proved residual budget and an eventual-detection statement. No numerical certificate has been completed, and nonzero ground-tail amplitude is not asserted.

The preceding [core-incidence note](core-incidence.md) evaluated
\[
L^{11}\lambda_1(L)=\frac2{11}\|GT\|^2+O_\delta(L^{-\delta})
\]
under the supplied unique-ground-state theorem. The remaining quantity is the actual compact-source overlap \(GT\). This note turns its detection into a strict finite margin whose errors use physical PDE residuals and a certified high-boundary bound. It does not require an exact infinite-dimensional Schur inverse, a presumed global spectral gap, or an unevaluated boundary null vector as numerical input.

The new ingredient is the one-sided identity
\[
\boxed{PMP=\mathsf Q_U-R_i^*E_iR_i-R_e^*E_eR_e.}
\tag{1}
\]
Here \(\mathsf Q_U\) is the finite Gram matrix of all sixteen physical charges of a trial Poisson frame with exact trace, and \(R_i,R_e\) are its actual interior and exterior equation residuals. The omitted correction is nonnegative and quadratic in those residuals. Normal-derivative mismatch remains in this identity.

## Source and inherited hypothesis

All original source links are pinned to TheorySwampland/bfss-matrix-model commit 104716666422a5bb310d009b335baf713fea58a5, in the unit research/bfss-higher-rank-excited-states:

- [Ground tail boundary matrix](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-ground-tail-boundary-matrix.md), (BM1)–(BM4), (BM10): actual Poisson maps, nonnegative matching operator, trace isomorphism, and order-zero elliptic remainder.
- [Ground tail core obstruction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-ground-tail-core-obstruction.md), (CO9), (CO13): the compact physical source \(T\) and \(GT=-(11/2)\mathsf A^*1\).
- [Physical zero resolvent](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-zero-resolvent.md), (14)–(18), and [zero core inversion](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-zero-core-inversion.md), (13)–(16): the complete exterior weighted inverse and local boundary regularity.
- The supplied [threshold manuscript, Theorem 1.1](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/01-introduction.tex), used according to the [input authority rule](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/README.md): the full physical SU(2) kernel is one-dimensional and even Spin(9)-invariant.

The complete earlier construction is not independently reproved here. A successful numerical certificate must certify its constants; existence of an unspecified bound is insufficient.

## An interior observable

Write \(H=H_2\), \(G=\mathbf1_{\{0\}}(H)\), and retain the actual compact source \(T\). Choose the smooth invariant matching interface \(\Sigma\) sufficiently far out that \(\operatorname{supp}T\) lies strictly inside its bounded interior \(\Omega_i\). The exterior \(\Omega_e\) is the whole physical exterior.

Use the actual maps
\[
\mathscr B=L^2_{\mathrm{phys,s}}(\Sigma),\quad
E_j=H_{j,D}^{-1},\quad
\mathcal P b=(P_i b,P_e b),\quad M=N_i+N_e,
\quad \ker M=\gamma\ker H.
\tag{2}
\]
The exterior zero inverse has its inherited weighted meaning. Common-trace Poisson fields glue into the global physical form domain. The matching operator is nonnegative with compact resolvent.

Define
\[
\tau(b)=\langle T,P_i b\rangle_{\Omega_i}.
\tag{3}
\]
Inner products are antilinear in the first entry. On the matched ground space,
\[
\tau(b)=\langle T,\mathcal P b\rangle
=-\frac{11}{2}\mathsf A(\mathcal P b),\qquad b\in\ker M.
\tag{4}
\]
Thus nonzero \(\tau\) on the one-dimensional matching kernel detects the desired amplitude.

This row can be computed from a bounded-domain response:
\[
v_T=E_iT,\qquad
\nu_T=\tfrac12\partial_{n_i}v_T|_\Sigma,\qquad
\boxed{\tau(b)=-\langle\nu_T,b\rangle_\Sigma.}
\tag{5}
\]
Green's identity proves (5), since \(v_T\) has zero trace and \(HP_i b=0\). The conormal is that of a zero-Dirichlet response to a compact source, not that of a growing exterior field. It is smooth by local ellipticity, so \(\tau\) is bounded on \(\mathscr B\).

An arbitrary compact probe cannot replace \(T\) in (4). Detecting the ground state with a different probe would not necessarily detect its scalar tail.

## Exact defect of a finite Poisson frame

Let
\[
\Lambda=(1-\Delta_\Sigma)^{1/2},\qquad
P=\mathbf1_{\{\Lambda\le\mu\}},\qquad Q=1-P,
\tag{6}
\]
on the complete physical even singlet boundary space. Choose an orthonormal basis of \(P\mathscr B\), of dimension \(m\).

Take smooth trial fields \(U_i:\mathbb C^m\to C^\infty(\overline{\Omega_i})\) and \(U_e:\mathbb C^m\to C_c^\infty(\overline{\Omega_e})\) with exactly those boundary traces and all physical symmetries. All Clifford components are retained. Gluing common traces gives \(U:\mathbb C^m\to D(q_H)\). Define
\[
R_j=HU_j,\qquad
\mathsf Q_U[x,y]=\frac1{16}\sum_{\alpha=1}^{16}
\langle Q_\alpha Ux,Q_\alpha Uy\rangle.
\tag{7}
\]
Here \(R_i\in L^2(\Omega_i)\), and compact support makes \(R_e\in L^2_s(\Omega_e)\) for every fixed \(s\). The trial fields need not match normal derivatives. Consequently \(U\in D(H)\), or the global identity \(HU=R_i\oplus R_e\), is not assumed.

The exact zero Poisson fields satisfy \(P_jP=U_j-E_jR_j\). Each correction has zero trace and is form-orthogonal to the zero Poisson field on that side. Expanding the glued physical form gives
\[
\boxed{
\mathsf A_{\partial}:=PMP=\mathsf Q_U-\mathsf C_i-\mathsf C_e,\qquad
\mathsf C_j=R_j^*E_jR_j\ge0.
}
\tag{8}
\]
The interface terms cancel because traces agree. Positivity here concerns the zero-Dirichlet correction, not the individual unrestricted-trace Dirichlet-to-Neumann map.

Suppose certified numerical bounds are available:
\[
H_{i,D}\ge\nu_i>0,\qquad
\|\rho^{-s}E_e\rho^{-s}\|\le C_e,\qquad
1<s<\tfrac54,\quad \rho=\langle X\rangle.
\tag{9}
\]
The second bound concerns the complete positive zero-energy exterior form inverse. Set
\[
\mathsf E_i=\nu_i^{-1}R_i^*R_i,\qquad
\mathsf E_e=C_eR_e^*\rho^{2s}R_e,\qquad
\mathsf E=\mathsf E_i+\mathsf E_e.
\tag{10}
\]
Then
\[
\boxed{0\le\mathsf Q_U-\mathsf A_{\partial}\le\mathsf E.}
\tag{11}
\]
This is a quadratic error in an actual PDE residual. Its finite matrices involve only the support of the selected trial frame. Form residuals can replace the displayed \(L^2\) residuals if their dual Dirichlet-energy norms are certified.

## Simultaneous source-row error

Compute \(t(x)=\langle T,U_ix\rangle\). Since \(T\) is interior,
\[
\tau P-t=-\langle T,E_iR_i\,\cdot\,\rangle.
\]
With \(K_T=\nu_i^{-1}\|T\|^2\), positivity and Cauchy–Schwarz give
\[
\boxed{
(\tau P-t)^*(\tau P-t)\le K_T\mathsf E_i,\qquad
e_\tau=\sqrt{K_T\|\mathsf E_i\|}
}
\tag{12}
\]
as a sufficient row-error bound. The exterior residual does not enter this particular budget.

If \(T\) is approximated by a compact \(\widetilde T\) in the same support region, retain \(\|T-\widetilde T\|\le\epsilon_T\). For \(t(x)=\langle\widetilde T,U_ix\rangle\), any fixed \(\theta>0\) gives
\[
\begin{aligned}
\mathsf E_\tau&=(1+\theta)\epsilon_T^2U_i^*U_i
+(1+\theta^{-1})K_T\mathsf E_i,\\
K_T&=\nu_i^{-1}(\|\widetilde T\|+\epsilon_T)^2,\\
(\tau P-t)^*(\tau P-t)&\le\mathsf E_\tau.
\end{aligned}
\tag{13}
\]
Add any certified source-row integration error to \(\sqrt{\|\mathsf E_\tau\|}\). Detecting \(G\widetilde T\ne0\) without this source error would not prove \(GT\ne0\).

## The complete high-boundary bound

Write the exact blocks as
\[
\mathsf B=QMP,\qquad \mathsf D=QMQ.
\]
The certificate requires numerical bounds
\[
\boxed{
\mathsf D\ge d_0Q>0,\qquad \|\mathsf B\|\le b_0,\qquad
\|\tau Q\|\le t_H.
}
\tag{14}
\]
All high-boundary modes remain in these bounds.

The old qualitative statement \(M=\Lambda+K_0\), \(K_0\) bounded, becomes numerical only after certifying \(\kappa\ge\|K_0\|\). If \(\mu_+\) bounds \(\Lambda\) from below on \(Q\mathscr B\), one may take
\[
d_0=\mu_+-\kappa>0,\qquad b_0=\kappa.
\tag{15}
\]
A separately certified sharper off-diagonal norm is also allowed. Formula (5) gives
\[
t_H=\mu_+^{-p}\Theta_p,\qquad
\Theta_p\ge\|\Lambda^p\nu_T\|,\quad p\ge0.
\tag{16}
\]
For example, a zero-trace approximation \(w_T\), with residual \(s_T=T-Hw_T\), has
\[
\left\|\Lambda^p
\left(\nu_T-\tfrac12\partial_{n_i}w_T\right)\right\|
\le C_{p,\Sigma}
\left(\|s_T\|_{H^p(\Omega_i)}+\nu_i^{-1}\|s_T\|\right)
\tag{17}
\]
whenever the indicated bounded-domain elliptic constant is verified. This bounds \(\Theta_p\) by a computed conormal norm plus a residual error. An \(H^p\) source error is not inferred from an \(L^2\) error. With only an \(L^2\) source-approximation error supported away from \(\Sigma\), use homogeneous elliptic regularity on the intervening collar instead.

## Making the elliptic remainder quantitative

The old assertion that \(K_0\) is bounded supplies no numerical value for (15). A trial-collar construction reduces that value to explicit coefficient and residual estimates.

On each side of the fixed interface take a normal collar and a cutoff. In product boundary measure choose
\[
\mathcal U_jb=\chi_j(t)e^{-t\Lambda}b,
\tag{18}
\]
restoring the exact physical half-density and symmetries. For a zero-trace test \(v\), define the local form residual
\(\mathcal R_j(b)[v]=a_j(\mathcal U_jb,v)\).
An unrestricted high-boundary derivative need not have a bounded \(L^2\) residual, which is why a form residual is used here.

Suppose coefficientwise collar bounds establish
\[
\begin{aligned}
|q_H[\mathcal Ub]-\langle b,\Lambda b\rangle|
&\le q_0\|b\|^2,\\
|\mathcal R_j(b)[v]|
&\le r_j\|b\|\,\|v\|_{H^1(C_j)}.
\end{aligned}
\tag{19}
\]
These estimates involve specified trial fields rather than unknown Poisson solutions.

Let \(\vartheta_j=1\) on \(C_j\) be supported in a slightly larger collar, and bound the negative part of the full matrix potential there by \(V_{-,j}\). Set
\[
h_i=\nu_i^{-1},\qquad
h_e=C_e\left(\sup_{\operatorname{supp}\vartheta_e}\rho\right)^{2s}.
\]
The positive inverse bound (9) gives the corresponding local \(L^2\) control by the Dirichlet energy. Applying the charge product rule to \(\vartheta_jv\), then the local Schrödinger form identity, gives
\[
\|v\|_{H^1(C_j)}^2\le L_j^2q_j[v],\qquad
L_j^2=4+
\left(1+2\|\nabla\vartheta_j\|_\infty^2+2V_{-,j}\right)h_j.
\tag{20}
\]
Larger certified constants are harmless.

Apply the exact residual identity (8) to the infinite trial-collar extension on smooth boundary data. Its nonnegative correction has norm at most \(r_j^2L_j^2\). Consequently
\[
\boxed{
\|M-\Lambda\|\le q_0+r_i^2L_i^2+r_e^2L_e^2
=:\kappa_{\mathrm{col}}.
}
\tag{21}
\]
The bounded form difference extends to all of \(\mathscr B\). This proves (21) without an exact infinite Schur inverse.

The constants in (19) have an explicit coefficient route. The principal normal-collar metric equals the product boundary metric at \(t=0\), and its difference is \(O(t)\). The uncut leading extension solves \((-\partial_t^2+\Lambda^2)e^{-t\Lambda}b=0\). The exact identities
\[
\begin{aligned}
\int_0^\infty\|e^{-t\Lambda}b\|^2\,dt
&=\tfrac12\langle b,\Lambda^{-1}b\rangle,\\
\int_0^\infty t\|\Lambda e^{-t\Lambda}b\|^2\,dt
&=\tfrac14\|b\|^2,\\
\int_0^\infty t^2\|\Lambda e^{-t\Lambda}b\|^2\,dt
&=\tfrac14\langle b,\Lambda^{-1}b\rangle
\end{aligned}
\tag{22}
\]
control respectively the bounded multiplier terms, the principal metric error, and its form residual. Since \(\Lambda\ge1\), the first and third are at most \(\|b\|^2/2\) and \(\|b\|^2/4\). Cutoff errors at \(t\ge a>0\) use the finite suprema \(\sup_{\lambda\ge1}\lambda^k e^{-a\lambda}\). The normal half-density boundary term is a bounded curvature term; the remaining density terms enter the fixed coefficient bounds in (19).

Thus (21) is an effective route once the actual collar coefficient bounds, \(\nu_i\), and \(C_e\) are supplied. Choosing a large cutoff using an unknown \(\|K_0\|\) is not a certificate. No values of \(q_0,r_i,r_e,\kappa_{\mathrm{col}}\) are evaluated here.

Even the interior lower bound can be verified finitely rather than guessed. On the bounded domain write \(H_{i,D}=L_0+V\), \(L_0=-\Delta_D/2\), and certify \(\|V\|\le v_0\). For a certified low spectral projection of \(L_0\), let \(a_0\) bound the smallest compressed \(H_{i,D}\) eigenvalue from below and let \(d_V=\lambda_{\mathrm{high}}(L_0)-v_0>0\). If \(a_0d_V>v_0^2\), the elementary two-block form estimate gives
\[
\boxed{H_{i,D}\ge\nu_i I,\qquad
\nu_i:=\frac{a_0d_V-v_0^2}{a_0+d_V}>0.}
\tag{23}
\]
All reference-eigenvalue and matrix-integration errors must be included. The known strict positivity of \(H_{i,D}\) implies that sufficiently fine certified reference truncations can eventually meet this test; it does not specify their size.

The exterior constant \(C_e\) still needs a numerical free-comparison bound, the actual physical Schur-remainder contraction at the chosen radius, and the complete reconstruction norm. The old source supplies qualitative proofs, not a numerical certificate for these constants. Producing this fixed-exterior budget remains a concrete outstanding calculation.

## The strict finite margin

The exact Schur matrix, used only in the proof, is
\[
\mathsf S=\mathsf A_{\partial}-\mathsf B^*\mathsf D^{-1}\mathsf B\ge0.
\tag{24}
\]
Its kernel is one-dimensional because \(\mathsf D>0\) and \(\dim\ker M=1\). Equations (11) and (14) give
\[
0\le\mathsf Q_U-\mathsf S
\le\left(\|\mathsf E\|+\frac{b_0^2}{d_0}\right)I.
\tag{25}
\]
This pays the entire high-boundary return as well as the PDE residual.

For a computed Hermitian Gram with
\(\|\widehat{\mathsf Q}-\mathsf Q_U\|\le\epsilon_Q\), define
\[
\mathsf Q_+=\widehat{\mathsf Q}+\epsilon_QI,\qquad
\Delta=\|\mathsf E\|+\frac{b_0^2}{d_0}+2\epsilon_Q.
\tag{26}
\]
Then
\[
0\le\mathsf Q_+-\mathsf S\le\Delta I,\qquad \mathsf Q_+\ge0.
\tag{27}
\]
The shift in (26) preserves the necessary one-sided order.

For \(m\ge2\), let \(q_1\le q_2\le\cdots\) be the eigenvalues of this finite matrix, and suppose a certified lower bound gives \(q_2>\Delta\). Let \(e_1\) be its unit lowest eigenvector, with finite eigensolver error included in the scalar bounds below, and put
\[
\eta=\sqrt{\Delta/q_2}<1.
\tag{28}
\]
For a unit \(x\in\ker\mathsf S\), (27) yields
\[
\|(1-e_1e_1^*)x\|\le\eta,\qquad
|\langle e_1,x\rangle|\ge\sqrt{1-\eta^2}.
\tag{29}
\]
Indeed its \(\mathsf Q_+\) expectation is at most \(\Delta\). Necessarily \(q_1\le\Delta<q_2\), so the lowest eigenvector is simple. A claimed bound \(q_1>\Delta\) would contradict the supplied ground existence and these certified budgets, not provide a new amplitude result.

The exact full ground trace associated with \(x\) is
\[
b=x-\mathsf D^{-1}\mathsf Bx,
\qquad
\|Qb\|\le b_0/d_0.
\tag{30}
\]
For the computed row \(t\) with total error \(e_\tau\), equations (14), (29), and (30) prove
\[
\boxed{
|\tau(b)|\ge
\underbrace{\sqrt{1-\eta^2}|te_1|
-\eta\|t(1-e_1e_1^*)\|
-e_\tau-t_H b_0/d_0}_{\displaystyle\mathfrak m}.
}
\tag{31}
\]
The four terms are respectively the observed source signal, the allowed low-space rotation, the source/PDE error, and the complete high-boundary return.

Therefore
\[
\boxed{
q_2>\Delta,\quad \mathfrak m>0
\quad\Longrightarrow\quad GT\ne0
\quad\Longrightarrow\quad\mathsf A\ne0.
}
\tag{32}
\]
For \(m=1\), put \(\eta=0\) and omit the \(q_2\) condition; retain both error terms. The sole low coordinate already spans the Schur kernel.

Only finite eigendata of \(\mathsf Q_+\) occur in this test. The unknown \(\mathsf S\), its null vector, and \(\mathsf D^{-1}\) are not numerical inputs.

If a physical Poisson norm
\(\|\mathcal P:\mathscr B\to L^2_{\mathrm{phys}}\|\le C_P\)
has additionally been certified, then normalizing the actual reconstructed ground vector gives
\[
\boxed{
\|GT\|\ge\frac{\mathfrak m}{C_P\sqrt{1+(b_0/d_0)^2}},
\qquad
\|\mathsf A\|\ge
\frac{2\mathfrak m}{11C_P\sqrt{1+(b_0/d_0)^2}}.
}
\tag{33}
\]
This is the physical norm conversion, including the high boundary component. A unit boundary coordinate is not substituted for a normalized ground vector. A positive margin proves nonvanishing without \(C_P\); the numerical amplitude lower bound needs it.

## Execution and eventual detection

A certificate consists of the finite matrix \(\widehat{\mathsf Q}\), its error, the positive residual matrices, the source row and its error, and the independently certified numbers \(\nu_i,C_e,d_0,b_0,t_H\). Positive-matrix and interval-arithmetic checks of (26), (28), and (31) verify it. A small margin requires an enclosure of finite eigenvector uncertainty.

There is an eventual-detection theorem in the positive case. Assume \(GT\ne0\), the supplied one-dimensional kernel, and that the stated residual and coefficient enclosures can be refined. Increase the boundary cutoff so that \(d_0=\mu_+-\kappa\to\infty\), with \(b_0\le\kappa\) and \(t_H\to0\). For each finite smooth boundary frame, refine the trial Poisson fields in their form and weighted residual norms. Local ellipticity and the inherited zero-energy exterior decay justify such fixed-frame approximations; compact exterior cutoffs are allowed. Then \(\Delta\to0\).

The nonnegative elliptic boundary operator \(M\) has a simple zero and a positive second boundary eigenvalue. Its controlled finite compressions therefore give \(q_2\) bounded away from zero for large cutoffs. The first finite eigenvector approaches the normalized low coordinate of the unique ground trace. Since \(\tau\) does not vanish on that trace, the first term of (31) approaches a positive number and its three errors vanish. A finite positive margin consequently exists.

Conversely, if \(GT=0\), no correctly bounded data can pass (32). This is sound one-sided detection with eventual success when the amplitude is nonzero. It is not a finite stopping rule for zero amplitude and supplies no computational complexity bound. The complete Clifford dimension and boundary mode count may be large.

## Why a finite response extrapolation is insufficient

Uniqueness alone does not imply that a specified observable overlaps the ground state. Nor do finitely many negative-energy or heat-semigroup observations with positive tolerances robustly separate a threshold atom from continuum mass without a quantitative leakage bound.

For example, replace an atom of mass \(m\) at zero in a positive spectral measure by mass \(m\) in \([\varepsilon,2\varepsilon]\). At any fixed \(\eta>0\), the resolvent response changes by at most
\[
\left|\int\frac{d\mu(E)-d\mu_\varepsilon(E)}{E+\eta}\right|
\le 2m\varepsilon/\eta^2.
\tag{34}
\]
At fixed \(t>0\), the heat response changes by at most \(2mt\varepsilon\). An orthogonal unique zero eigenvector can remain in both abstract operator realizations. Thus arbitrarily low continuum mass mimics finitely many such observations within any positive tolerances. This is an information obstruction, not a claim that the actual BFSS source realizes this family.

The physical estimate (25) supplies the extra information: finite boundary separation with a fully bounded return, while the global continuum at zero is retained.

## Current completion boundary

The new completed deductions are (8)–(13), the explicit Schur-tail budget, the strict margin (31), and its eventual-detection property. Formula (21) replaces an unknown elliptic remainder norm by trial-collar and local-energy budgets.

No actual BFSS frame has yet produced a certified positive margin. In particular:

| Quantity | Required content | Numerical status |
| --- | --- | --- |
| \(\nu_i\) | Actual interior Dirichlet lower bound | Not evaluated |
| \(C_e\) | Fixed-radius complete exterior inverse budget | Qualitative inherited result; numerical budget not evaluated |
| \(q_0,r_i,r_e\) | Actual collar coefficient/form-residual bounds | Not evaluated |
| \(d_0,b_0\) | Complete high-boundary estimate | Not evaluated |
| \(\mathsf Q_U,\mathsf E_i,\mathsf E_e\) | Physical full-charge Gram and residual matrices | Not computed |
| \(t,e_\tau,t_H\) | Actual source row with low and high error | Not computed |
| \(C_P\) | Physical norm conversion for (33) | Not evaluated |

Neither nonzero \(GT\) nor a higher-rank positive eigenvalue has been established. The next concrete work is a physical finite frame with these residual matrices and a numerical fixed-exterior budget. Repeating an exact boundary kernel criterion would not produce the missing margin.

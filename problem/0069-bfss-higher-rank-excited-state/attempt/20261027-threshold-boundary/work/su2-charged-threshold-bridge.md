# A sharp-threshold fast gap with every charged child sector retained

Date: 2026-10-28. Named continuation after `8898a329c499c8f92636f2f8083da94c92b058f3`.

**Status:** new analytic deduction from the previously proved local physical form comparison and a charged-child semiclassical argument given below. The result is a gap for the constrained local fast-ground complement, not a reducing part of the global parent Hamiltonian. It does not establish a positive parent eigenvalue or a sign of the ground-channel interaction.

## 1. Result

Use ordinary Spin(9) parent labels

\[
\rho^{(k)}/k\longrightarrow\Lambda=(a,b,c,d),\qquad a\ge b\ge c\ge d\ge0,\quad c>0.
\tag{1}
\]

Let

\[
f_\Lambda=F(b,c,d)>0,
\quad F(u_1,u_2,u_3)=\inf_{q_i>0}\left\{\frac12\sum_i u_i^2/q_i+\sum_{i<j}q_iq_j\right\}.
\tag{2}
\]

Boundary values use the source's natural zero-weight convention. Take any nonnegative scalar energy sequence satisfying

\[
E_k/k^{4/3}\longrightarrow f_\Lambda.
\tag{3}
\]

This can be the **actual ordinary-sector essential threshold**, under the separately identified source theorem, or an actual child eigenenergy sequence having this sharp leading coefficient. It cannot be an arbitrary higher excited sequence with a larger leading coefficient.

There exist radii R_k such that

\[
\boxed{k^{1/3}=o(R_k),\qquad R_k=o(k^{4/3}),}
\tag{4}
\]

and every physical ordinary-type rho^(k) vector in the scalar-normal tube of [the complete child-energy comparison](su3-scalar-normal-kinetic-split.md), supported in R>=R_k and satisfying its fiberwise scalar-fast-ground orthogonality, obeys

\[
\boxed{q_3[\Psi]\ge(E_k+\sqrt{3/2}\,R_k)\|\Psi\|^2.}
\tag{5}
\]

All fast oscillator grades, both fermion parities and every compensating SU(2) child color representation are retained. This improves the preceding result relative to an explicit nonsharp comparison energy: (5) can be centered at the **sharp quantum threshold itself** while the required radius is asymptotically smaller than the child energy.

The radius in (4) is not given an explicit power-law upper bound. Its definition below contains a charged-child spectral deficit, which is proved to be o(k^(4/3)), but not given a quantitative convergence rate. In particular (5) is **not** a claim of a uniform sharp-threshold gap already at R proportional to k^(1/3).

## 2. Exact full-operator input

The previous scalar-normal chart uses

\[
X_I=C_IH_p+B_I+Y_I,\quad C\cdot Y=0,\quad
R=|C|>2^{20},\quad |B|<b_0R,\quad |Y|<1,
\quad b_0=2^{-12}.
\tag{6}
\]

The actual flat-measure pullback phi includes the exact moving-slice density. Write s=sqrt(3/2), omega=sR, A_0=2^15. The proved inequality is

\[
q_3[\Psi]\ge\langle\phi,h_2^{amb}\phi\rangle+
\frac34\langle\phi,sR\mathcal N_f\phi\rangle
-A_0\langle\phi,R^{-2}\phi\rangle.
\tag{7}
\]

The child operator h_2^amb acts on L2(R^27;F_48), not just its gauge singlets. It is nonnegative because its form is the average of all sixteen child charge squares. The averaging is essential: a single child charge squared has additional gauge terms on a charged vector. The scalar fast oscillator has unique neutral vacuum; on its orthogonal complement, central neutrality implies that its total boson-plus-fermion grade j is an even integer at least two.

We use (7) as a precisely stated inherited local theorem. Its metric and density proof is not re-audited here. No quantum exterior-threshold theorem is needed until E_k is identified with the global sector threshold in Section 7.

## 3. Angular and color content of a fast grade

Fix the center direction n and its stabilizer Spin(8). The fast vacuum is a singlet for this group and for the residual SU(2). The latter follows because the vacuum line is unique and the connected semisimple group SU(2) has no nontrivial continuous character.

Each bosonic creator has spatial weight coordinates bounded by one. Each fermionic particle or hole creator has spatial weight coordinates bounded by one-half. Under residual SU(2), every off-block creator is a fundamental doublet or its equivalent conjugate; its color spin is one-half. The complete center Clifford factor has spatial weight-coordinate bound two and trivial residual SU(2) color.

Hence a physical grade-j component with child ordinary type mu and child color spin tau must satisfy

\[
\boxed{\mu_i\ge\rho_{i+1}-j-2\quad(i=1,2,3),\qquad 0\le\tau\le j/2.}
\tag{8}
\]

For the spatial statement, restriction of the parent type to Spin(8) has nu_i>=rho_(i+1); a child constituent has xi_i<=mu_i. Tensoring by the grade-j and center factors can increase each dominant coordinate by at most j+2. This is the same Weyl-numerator and interlacing argument as [the earlier angular gap](su3-angular-fast-gap.md), now retaining all three coordinates.

For color, the grade-j representation is contained in the j-fold tensor power of a doublet with finite spectator multiplicities. Its color spin is at most j/2. A gauge-singlet combined vector pairs the child with a dual fast representation, so the child has the same allowed spin. In the trace-orthonormal su(2) basis t_a=sigma_a/sqrt(2), its exact gauge Casimir is

\[
\sum_aG_a^2=2\tau(\tau+1)\le j(j+2)/2.
\tag{9}
\]

Allowing empty half-integral sectors in the notation does not change the bounds; only nonzero child sectors enter infima. There is no replacement of this charged child by a singlet child at finite k.

## 4. Charged-child sharp lower limit

Let e_2(mu,tau) be the bottom of h_2^amb in a nonzero simultaneous ordinary-rotation and color isotypic sector. Suppose

\[
\mu^{(k)}/k\to u,\qquad u_2>0,\qquad \tau_k/k\to0.
\tag{10}
\]

Then, when the scaled energy remains bounded, u_4=0, and

\[
\boxed{\liminf_k e_2(\mu^{(k)},\tau_k)/k^{4/3}\ge F(u_1,u_2,u_3).}
\tag{11}
\]

This is a new extension of the source's singlet semiclassical lower bound to color representations growing sublinearly in the angular scale. The proof does not assume that the charged energy equals the singlet energy.

The ambient color-averaged coercivity already proved in [the angular gap](su3-angular-fast-gap.md) gives

\[
q_2^{amb}[v]\ge\tfrac14\|\nabla v\|^2+
\beta_\mu\int |B||v|^2,
\qquad \beta_\mu=\sqrt{3/8}\,(\mu_2-16\sqrt2+2)>0.
\tag{12}
\]

It uses spatial type but not child gauge invariance. Its complete fermionic rotation Casimir is bounded by 78; independently,

\[
\|\nabla v\|^2\ge
(\sqrt{C_2(\mu)}-\sqrt{78})_+^2\int |B|^{-2}|v|^2.
\tag{13}
\]

Each sufficiently high-mu_2 ambient sector has compact resolvent by (12), and so does its reducing color sector. Select a lowest eigenvector and a highest-weight vector for the commuting ordinary rotation action. Scale B=k^(1/3)Y, h=1/k. The normalized form is exactly

\[
k^{-4/3}q_2^{amb}=\tfrac12\|h\nabla_Yu\|^2+
\int U(Y)|u|^2+h\int\langle u,V_{F,2}(Y)u\rangle.
\tag{14}
\]

Equation (12) gives uniform first position moment and semiclassical kinetic bounds, because beta_mu/k stays positive. The full Yukawa term is o(1), using its operator bound 8sqrt(3)|Y|. Both position and momentum distributions are tight; a traced semiclassical measure has total mass one. Nonnegative kinetic and quartic terms give lower semicontinuity of the classical energy. This is the usual compactly localized semiclassical-measure argument, not an assertion that a signed matrix potential can simply be discarded.

Highest-weight Cartan and positive-root equations fix the complete spatial angular moment of this measure to u. The finite fermionic rotation matrices are multiplied by h and disappear in these principal symbols. A tuple of three color vectors has angular rank at most six, so u_4=0.

The new color step is the exact estimate

\[
\sum_a\|hG_au\|^2=2\tau_k(\tau_k+1)/k^2\longrightarrow0.
\tag{15}
\]

The finite fermionic part of G also vanishes after multiplication by h. Testing (15) against compactly supported phase-space operators therefore forces the classical color Gauss moment to zero. It is not required that G_a u vanish exactly before the limit. Thus the measure is supported on the full constrained classical SU(2) problem, whose exact minimum is F. This proves (11).

The standard background is semiclassical defect-measure compactness, as used in the source [singlet lower proof](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-lower.md), Sections “Scaling and tightness” through “Exact angular and gauge support”. The classical Gauss-constrained minimum is proved in [the pinned classical note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-classical-minimum.md). The changed hypothesis tau=o(k) is justified by (15), rather than imported from the singlet statement.

## 5. Uniformity over the entire low-grade sector

For k sufficiently large set m_k=floor(sqrt(k))>=2. Define the relaxed low-grade child floor

\[
L_k=\inf\left\{e_2(\mu,\tau):
\mu_i\ge\rho^{(k)}_{i+1}-m_k-2\ (i=1,2,3),\quad
0\le\tau\le m_k/2,\quad\text{the sector is nonzero}\right\}.
\tag{16}
\]

Empty infima are +infinity. This set may include sectors not actually coupled to the parent, which only makes L_k a more conservative lower bound. By (8), h_2^amb>=L_k on every physical grade j<=m_k.

The charged semiclassical theorem gives the uniform statement

\[
\boxed{\liminf_k L_k/k^{4/3}\ge f_\Lambda.}
\tag{17}
\]

To see the necessary uniformity, suppose (17) failed and choose almost-minimizing child sectors with e_2<=C k^(4/3). Their mu_2 is at least ck/2 eventually and their tau is at most sqrt(k)/2. Combining (12) and (13), and minimizing A/r^2+beta r, bounds their mu_1/k uniformly. Pass to a convergent subsequence of all four scaled weights. Its limit has u_i>=Lambda_(i+1) for i=1,2,3. Equation (11), u_4=0 and coordinatewise monotonicity of F contradict the alleged failure. This argument controls unbounded child labels; it is not merely convergence for a few preselected charged sectors.

Put

\[
D_k=(E_k-L_k)_+,\qquad D_k=0\text{ if }L_k=+\infty.
\]

Equations (3) and (17) prove, rather than assume,

\[
\boxed{D_k=o(k^{4/3}).}
\tag{18}
\]

The earlier explicit envelope alone left a deficit of order k^(4/3). The replacement of that deficit by (18) is the key improvement.

## 6. Glue low and high grades without truncating either

Define

\[
\boxed{R_k=\max\left\{2^{20},\frac{4D_k}{s},
\frac{8(E_k+1)}{s\,m_k}\right\},\qquad s=\sqrt{3/2}.}
\tag{19}
\]

Equation (18) and m_k->infinity prove R_k=o(k^(4/3)). Since E_k/k^(4/3)->f_Lambda>0 and m_k~sqrt(k), this construction has R_k at least a positive constant times k^(5/6), hence k^(1/3)=o(R_k). Its upper growth is not evaluated beyond (4).

For a vector supported in R>=R_0>=R_k, use (7) on the original field and decompose **only its right-hand side** into child sectors and fast grades. On 2<=j<=m_k,

\[
h_2^{amb}+\tfrac34sRj-E_k-A_0R^{-2}
\ge-D_k+\tfrac32sR_0-A_0/R_0^2\ge sR_0.
\tag{20}
\]

The last step uses D_k<=sR_0/4 and A_0/R_0^2<=sR_0/4. For j>m_k use the exact ambient nonnegativity, not a singlet substitute:

\[
h_2^{amb}+\tfrac34sRj-E_k-A_0R^{-2}
\ge\tfrac34sR_0(m_k+1)-E_k-A_0/R_0^2\ge sR_0.
\tag{21}
\]

Indeed E_k<=sR_0m_k/8-1 by (19), and m_k>=2. Summing (20)--(21) proves (5), with R_0 in place of R_k if desired. No fast grade is discarded. The purpose of m_k is to divide two valid lower estimates, not to project the physical theory to finitely many oscillators.

Spectral grade or child projections of the flat pullback can have tails outside the original tube. We do not apply the original Hamiltonian or integrate by parts on those projected tails. The original inequality (7) is applied first, and its commuting right-hand forms are then decomposed on the zero-extended coefficient space. This preserves the previous local boundary convention.

## 7. Interpretation and remaining obligation

The source's [sharp ordinary-sector threshold theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md), equation (4), supplies (3) for E_k=inf sigma_ess(H_(3,rho^(k))). Its full exterior comparison remains an explicitly inherited research premise; a channel-model threshold alone would not justify this substitution.

Under that premise, the entire constrained local fast complement lies above the **actual** sector threshold by sR_k at some R_k=o(E_k). This is no longer just the nonsharp explicit-baseline statement. However, the constrained local form is not a reducing global spectral subspace. Ground projection currents, chart boundaries, other shapes and the interacting corrected ground graph still have to be controlled before constructing a global Feshbach inverse.

The companion [mixed-Yukawa transfer theorem](su3-mixed-yukawa-energy-transfer.md) evaluates actual source-specific downward transitions at the finer scale k^(1/3); it does not replace the all-vector argument here. Conversely, the spectral deficit D_k in (19) is not supplied with an explicit rate by that one-vertex theorem.

This continuation is analytic exploration, with no numerical example, new spectral diagonalization, independent audit or machine proof. The all-rank unbounded positive point-spectrum question, the existence of a parent bound state and the signed ground-channel interaction remain unresolved.

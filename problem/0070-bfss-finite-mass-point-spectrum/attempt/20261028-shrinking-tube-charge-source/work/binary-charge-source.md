# A rank-explicit binary charge source at the N^(11/2) radius scale

## Result

Keeping the actual fast coordinate in the slow-derivative remainder, rather than replacing it by a fixed constant, improves the complete binary **first-order charge defect** to O_B(N^5/R). The new bound uses the global quartic moment and original Cartesian derivative from the preceding batch. It retains the full fast differential expression, arbitrary internal block matrices, the relative center, and the exact slice density and spin correction.

This is not a fast-ground-line projection or a comparison of squared Hamiltonians. The fast and slow charges are kept together, and their individual energies need not be small at the new radius scale.

Let u belong to the complete physical spectral range

\[
P_{N,B}=\mathbf1_{[0,B/(2N)]}(H_N),\qquad B>0.
\tag{1}
\]

Use the pinned smooth spectral-cut frame, with a smooth exterior cutoff at R>=1. Write its scalar components a_j. They obey

\[
\sum_j a_j^2=\eta_R^2,\qquad
\eta_R=0\ (r\le R),\quad \eta_R=1\ (r\ge2R),
\]
\[
\sum_j|\nabla a_j|^2\le K_N^2/\rho^2,
\qquad K_N\le c(1+N^{3/2}).
\tag{2}
\]

The label includes the actual continuous cut parameter. Each nonzero row is an ordered binary split with gap at least r/(16N^{3/2}). Set

\[
C=4\sqrt{2N(N^2-1)}+B/(2N)+\tfrac1{32},
\quad T=8C/3,\quad A=1024N^3.
\tag{3}
\]

Use the shrinking gate chi_j of the companion [tube theorem](shrinking-fast-tube.md), at parameter L>=0, and put

\[
\psi_j=\chi_ja_ju,\qquad v_j=U_j\psi_j,
\qquad \mathcal A_{R,L}u=(v_j)_j.
\tag{4}
\]

Here U_j is the original exact flat-measure slice unitary. It includes the actual gauge and fermion representation; no new scalar approximation to its density is made.

For every one of the sixteen original charge labels, let E_{j,alpha}(b) be the full linear fast differential expression in that slice and D^s_{j,alpha} the canonical slow charge, including the relative center. Define the actual expression

\[
\mathcal T^{\mathrm{lin}}_\alpha
 =\bigoplus_j(E_{j,\alpha}(b)+D^s_{j,\alpha}).
\tag{5}
\]

On the mapped physical low spectral range the following is a strong source identity, with the component domain interpretation proved below:

\[
\boxed{\left\|
(\mathcal T^{\mathrm{lin}}_\alpha\mathcal A_{R,L}
 -\mathcal A_{R,L}Q_{N,\alpha})P_{N,B}
\right\|
\le c_B\left\{
\frac{N^5}{R}+\frac{N^{23/4}}{R^{5/2}}
+N^2e^{-L/4}\right\}.}
\tag{6}
\]

The constants depend on B and the fixed scalar profiles, not on rank, the number of cut labels, a selected zero state, or an intrinsic threshold inverse.

The same map captures existing exterior norm:

\[
\boxed{\|
\mathcal A_{R,L}u\|^2
\ge\|\eta_Ru\|^2-2e^{-L/2}\|u\|^2.}
\tag{7}
\]

In particular, with

\[
R_N=N^{11/2}\ell_N,\quad \ell_N\longrightarrow\infty,
\qquad L_N=16\log N,
\tag{8}
\]

its sixteen first-order defects are o_B(N^{-1/2}), and its exterior norm debit is at most 2N^{-8}. The additional strong **original Hamiltonian** source from inserting chi into the root frame is separately O_B(N^{-2}), by the tube theorem. These are two distinct assertions: (6) has not been squared to give a Hamiltonian comparison for (5).

For an actual point multiplet with Q_{N,alpha}u=q_N u Gamma_alpha and q_N^2 in a positive mass window, the canonical slice coefficient satisfies

\[
\mathcal T^{\mathrm{lin}}_\alpha\mathcal A_{R,L}u
=q_N(\mathcal A_{R,L}u)\Gamma_\alpha+e_\alpha,
\]

with (6). A nonzero normalized output still requires actual exterior norm. Neither (7) nor enlargement of R_N forces such norm to exist.

## 1. Actual slice and the remainder that must be estimated

The source is the pinned [first block line projection](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md), equations (13)--(24). In its binary slice X=b+z, z_e=0, the exact identity is

\[
UQ_\alpha U^{-1}=E_\alpha(b)+D^s_\alpha+\mathcal R_\alpha.
\tag{9}
\]

Use tau=|z| for the fast radius, to distinguish it from the scalar t=V/rho. The fast expression retains the missing momentum in its original noncommuting order,

\[
\pi_i=p_{z_i}\ (i\ne e),\qquad
\pi_e=-K_e^{-1}\sum_{i\ne e}K_i p_{z_i}.
\tag{10}
\]

It also retains all mixed linear curvature [b_i,z_j]+[z_i,b_j]. The entire internal curvature [b_i,b_j] remains in D^s. The binary symmetric-pair identity removes the off-block z p_z remainder; it does not remove (10).

After the exact spin-density cancellation, the remainder is

\[
\mathcal R_\alpha
 =-\sum_{i<j}\theta_s(\gamma^{ij}e_\alpha)\cdot[z_i,z_j]
 -\sum_{A,i\ne e}\theta_f^A(\gamma^e e_\alpha)
      \langle[w_A,z_i],p_{b_i}\rangle
 +\mathcal C_\alpha.
\tag{11}
\]

The source proves the actual coefficient bounds

\[
\|\mathcal R_{\mathrm{quad},\alpha}\|\le c\tau^2,
\qquad
|\mathcal R_{\mathrm{der},\alpha}v|
 \le c\frac{\sqrt N\tau}{g}|\nabla_{b_{i\ne e}}v|,
\qquad
\|\mathcal C_\alpha\|\le cN^4/r.
\tag{12}
\]

The important change is to keep tau in the middle bound. The earlier convenient estimate replaced tau by two on a fixed gate. We instead estimate its product with the actual derivative.

Only slow derivatives with i different from e occur there. The exact slice density depends solely on b_e. Consequently these derivatives have no half-density correction, and their integrated squared norms, with any of the scalar weights used below, are bounded by the corresponding ambient Cartesian derivatives of psi_j. This is the specific source identification needed for the calculation; no unrelated canonical derivative is substituted for an ambient derivative.

The formulas are linear in the original spinor label and their bounds are uniform for a unit spinor. Thus they apply separately to all sixteen original labels, even though a frozen fast-line gap may require a specially chosen spinor. No common fast line is assumed here.

## 2. Fast-coordinate moment at its natural radial scale

On every root row with r>=1, the actual geometric inequality is

\[
x_j=\rho\tau_j^2/A\le t=V/\rho.
\tag{13}
\]

For m>=0 it yields, with chi any scalar contraction on the same rows,

\[
\boxed{\left\|(\rho^{m/2}\tau_j^m\chi_ja_jP_{N,B})_j\right\|
\le\sqrt2\{A(T+2m)\}^{m/2}.}
\tag{14}
\]

To prove it, sum the squared norms before taking the operator norm and use sum_j |a_j|^2<=1. The result is bounded by A^m ||t^{m/2}P||^2. The preceding exponential multiplier gives

\[
\|t^{m/2}P\|\le\sqrt2\sup_{x\ge0}
 x^{m/2}e^{-(x-T)_+/4}
\le\sqrt2(T+2m)^{m/2}.
\]

This is an all-state moment, not a Gaussian assumption about a projected oscillator. For m=1 and m=2, T>=4 gives the more convenient exact bounds

\[
\sum_j\int\tau_j^2|\chi_ja_ju|^2
\le2AT R^{-1}\|u\|^2,
\]
\[
\boxed{\left\|(\tau_j^2\chi_ja_ju)_j\right\|
\le\sqrt2 AT R^{-1}\|u\|.}
\tag{15}
\]

The second assertion is the key improvement for the quadratic curvature row: it directly uses a fourth fast moment. It is not obtained by bounding tau^4 by a constant times tau^2 on a fixed-width tube.

## 3. A mixed fast-coordinate/derivative estimate

Write f(t)=(t-T)_+/4. Since r>=1, r>=rho/sqrt(2), so (13) gives

\[
\frac{\tau_j}{r}
\le\sqrt{2A}\,t^{1/2}\rho^{-3/2}.
\tag{16}
\]

The preceding global derivative theorem states
||rho^{-1/2}e^f nabla P||<=4 sqrt(C).
Also sup_{t>=0} sqrt(t)e^{-f(t)}=sqrt(T), since T>=2. Therefore

\[
\left\|(\tfrac{\tau_j}{r}\chi_ja_j\nabla u)_j\right\|
\le\frac{4\sqrt{2ACT}}{R}\|u\|.
\tag{17}
\]

No positive radius weight of u enters this estimate. The exponential derivative multiplier pays the extra t^{1/2}, and the remaining inverse radius is retained.

Expand the derivative of the actual localized vector:

\[
\nabla\psi_j
=\chi_ja_j\nabla u+\chi_j(\nabla a_j)u
  +a_j(\nabla\chi_j)u.
\tag{18}
\]

The frame term uses (2), (16), and ||sqrt(t)P||<=sqrt(2T):

\[
\left\|(\tfrac{\tau_j}{r}\chi_j\nabla a_j\,u)_j\right\|
\le\frac{2K_N\sqrt{AT}}{R^{5/2}}\|u\|.
\tag{19}
\]

For the last term, tau_j<=r pointwise, and the tube theorem's charge-commutator estimate gives

\[
\left\|(\tfrac{\tau_j}{r}a_j\nabla\chi_j\,u)_j\right\|
\le c e^{-L/4}\|u\|.
\tag{20}
\]

Combining (17)--(20),

\[
\boxed{\left\|(\tfrac{\tau_j}{r}\nabla\psi_j)_j\right\|
\le c\left\{
\frac{\sqrt{ACT}}R
+\frac{K_N\sqrt{AT}}{R^{5/2}}
+e^{-L/4}\right\}\|u\|.}
\tag{21}
\]

This is the mixed row needed by (12), not merely an estimate for the gradient on the discarded region.

## 4. Complete first-order remainder and domain

Substitute the true gap g>=r/(16N^{3/2}) into (12). Unitary slice transfer, (15), and (21) give

\[
\boxed{\begin{aligned}
\| (\mathcal R_{j,\alpha}v_j)_j\|
\le c\biggl\{&\frac{AT}{R}
+\frac{N^2\sqrt{ACT}}R
+\frac{N^2K_N\sqrt{AT}}{R^{5/2}}\\
&+\frac{N^4}{R}+N^2e^{-L/4}\biggr\}\|u\|.
\end{aligned}}
\tag{22}
\]

All three rows in (11) appear. In particular the cubic Clifford spin-density term is not discarded because its expectation in a proposed fast line might vanish.

The identity is first calculated on the actual compact chart core. Here is its extension to the stated spectral input. The smooth root localization and tube theorem place psi in the original physical graph. The weighted physical form estimate with inverse radius squared is therefore finite. The first and second fast moments and the fourth fast moment are finite by (14)--(15).

Apply the pinned moving-block energy allocation to this family, retaining its canonical relative center. In that calculation, the mixed Yukawa integral is bounded by cN^{3/2} times the square root of the second fast moment. Its omitted block curvature is bounded in the charge norm by the square root of the fourth fast moment. Both are finite here. The old auxiliary replacement tau^4<=4tau^2 is unnecessary. The same projection-derivative terms are paid by the original inverse-radius physical form estimate. The complementary charge square is nonnegative. This proves finiteness of the canonical slow forms, without asserting they are small at the new scale.

Consequently each D^s_{j,alpha}v_j is in the summed L2 space. Equation (22) and the physical charge graph then put E_{j,alpha}v_j in that space as well, through (9). Radial and chart-core exhaustion extends the identity to these actual closed component domains. This argument does not define a new self-adjoint realization for the sum in (5), or assert that its square is a chosen effective Hamiltonian.

At the mass cutoff in (1), A=O(N^3), C,T=O_B(N^{3/2}), and K_N=O(N^{3/2}). The four algebraic terms in (22) have orders

\[
N^{9/2}/R,\qquad N^5/R,\qquad
N^{23/4}/R^{5/2},\qquad N^4/R.
\tag{23}
\]

Thus (22) has exactly the bound claimed in (6), apart from the scalar root charge source, addressed next.

## 5. The original scalar root source is included

Apply the exact source identity to psi_j=chi_j a_j u:

\[
(E_{j,\alpha}+D^s_{j,\alpha})v_j
-U_j\chi_ja_jQ_{N,\alpha}u
=U_j[Q_{N,\alpha},\chi_ja_j]u
 -\mathcal R_{j,\alpha}v_j.
\tag{24}
\]

The scalar commutator has the actual ordered expansion
[Q,chi a]=chi[Q,a]+[Q,chi]a. Its summed norm is at most

\[
\frac{K_N}{\sqrt2R}\|u\|+c e^{-L/4}\|u\|.
\tag{25}
\]

Both terms are dominated by the right side of (6). Equations (22)--(25) prove (6) on the full input band. They do not assign a parent eigenvalue to a forced child, and they do not need an upper internal diameter relative to the gap.

The construction uses the same left map for all sixteen original labels. Right Clifford multiplication in an exact input multiplet passes through its scalar multipliers and exact slice unitary in the usual original convention. This gives the point-source statement following (8), without choosing a Spin(9) type or a fermion parity.

Equation (7) is the tube theorem's norm observation followed by the unitary slice. Its error at L=16 log N is 2N^{-8}. The strong Hamiltonian error mentioned after (8) is the separate estimate (8) of that theorem on the parent physical copies, evaluated before any linearization of the charge. It is O_B((D+K_N+sqrt(C))N^{-4})=O_B(N^{-2}).

## 6. Quantifier and stopping point

Substitution of (8) into (6) gives the explicit three terms

\[
c_B\{N^{-1/2}\ell_N^{-1}
      +N^{-8}\ell_N^{-5/2}+N^{-2}\}.
\tag{26}
\]

They are o(N^{-1/2}). No unknown rank-dependent ground-state or inverse-threshold constant occurs. The estimate concerns the full binary first-order expression with all fast variables retained.

The original source's sufficient R>>N^{23/2} scale controlled **separate** canonical slow energy and subsequent fast-line concentration. The new R>>N^{11/2} scale is not a replacement for that entire theorem. Smallness of (E+D^s)v does not imply smallness of E v and D^s v separately. Cross terms may still be large. A further coercive or dynamical estimate is required before using a frozen fast-square gap at the new radius.

Likewise the source calculation does not force mass out of the all-stopped root core. A family with vanishing exterior norm satisfies (6)--(7) without producing a nontrivial asymptotic channel. These two issues, and the unexamined squared-reference-Hamiltonian domain, remain explicit.

The practical advance is that the exact binary charge remainder no longer needs to be estimated with the old fixed fast-width substitution. Its nonlinear fast curvature and slow-derivative row now have evaluated, rank-explicit norms on the actual physical spectral input. This is an input for a further fast/slow propagation analysis, not an exclusion of the original positive point spectrum.

The work is analytical. No numerical example, rank scan, or independent proof audit is used.

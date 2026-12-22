# Parity-assisted separation of the actual binary fast and slow charge energies

## Result and status

The fast/slow cancellation left open by the preceding first-order source theorem can be controlled at the level of its actual quadratic form. The key is not a derivative estimate for a moving oscillator projection. The fast/slow anticommutator is a fiberwise operator, odd in the fast fermions. Its compression to one selected even frozen ground line vanishes exactly. The frozen gap then turns its potentially negative contribution into an inverse-square remainder.

On an actual ordered binary slice at parent rank N, write b for the complete block-diagonal tuple, including the relative center, and z for the off-block coordinates, with z_e=0. Put

\[
 s=|b|>0,\qquad g=\operatorname{gap}(b_e),\qquad
 g\ge\frac{s}{16N^{3/2}}.
 \tag{1}
\]

The actual fast and canonical slow charges are E_alpha(b) and D_alpha. They are exactly the expressions in the pinned block-line theorem, including the noncommuting missing momentum. For a field v in the common form core set

\[
 \mathfrak k[v]=\frac1{16}\sum_\alpha\|E_\alpha v\|^2,\qquad
 \mathfrak s[v]=\frac1{16}\sum_\alpha\|D_\alpha v\|^2,
\]
\[
 \mathfrak q_{\rm lin}[v]
 =\frac1{16}\sum_\alpha\|(E_\alpha+D_\alpha)v\|^2.
 \tag{2}
\]

All variables, fermions, and block charges are retained. In particular, the slow form includes both interacting children and the free relative center. No fast-vacuum restriction is imposed on v.

There are absolute constants c_0,C_0, independent of N, the block sizes, and the chart label, such that

\[
 \boxed{
 \mathfrak q_{\rm lin}[v]
 \ge \mathfrak s[v]+\frac12\mathfrak k[v]
       -C_0N^{16}\|s^{-1}v\|^2,
 \qquad \operatorname{supp}_b v\subset\{s\ge c_0N^{7/2}\}.
 }
 \tag{3}
\]

This extends to the closure of the original compact chart core in the joint charge-form norm. It is a statement about that actual form, not a new self-adjoint realization of the linearized sum. The actual mapped spectral vectors of the preceding attempt belong to this closure by its component-domain argument.

The local estimate underlying (3) is more informative. Let k_b[v] denote the fast form at fixed b and let G(b) be the averaged cross operator. Then

\[
 \boxed{
 |\langle v,G(b)v\rangle|
 \le C\frac{N^{21/4}}{s^{3/2}}k_b[v]
       +C\frac{N^8}{s}\,k_b[v]^{1/2}\|v\|.
 }
 \tag{4}
\]

The constants are universal for the fixed nine-matrix, sixteen-charge convention. No intrinsic threshold inverse, whole-kernel moment, or growing-rank calibration from earlier attempts enters them.

This is a new research derivation on the explicitly identified source interfaces, without a separately commissioned independent review. The companion note applies it to the original physical low spectral window. The original point-spectrum question is not claimed solved.

## 1. Source and exact operator order

The original unit remains pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).

The exact binary expressions are [block-line-projection.md, equations (13)--(24)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md). The selected frozen oscillator and its gap are [block-fast-line.md, equations (4)--(21)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-fast-line.md). The precise physical source map and its component domains are in [the preceding binary-charge-source theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source/work/binary-charge-source.md).

Use the real Hermitian bracket. On the off-block color space n, of dimension m<=N^2, define

\[
 K_i=\operatorname{ad}(b_i)|_{\mathfrak n},\qquad
 \pi_i=p_{z_i}\quad(i\ne e),\qquad
 \pi_e=-K_e^{-1}\sum_{i\ne e}K_i p_{z_i},
\]
\[
 F_{ij}=K_i z_j-K_jz_i,\qquad z_e=0.
 \tag{5}
\]

The inverse in (5) is on its displayed side. The ordered gap gives ||K_e^{-1}||<=g^{-1}. No other K_i is assumed to commute with K_e.

For a real unit spinor v, suppress its label and write

\[
 E_v=\theta_f\cdot\left(
        \sum_i\gamma^iv\,\pi_i
       -\sum_{i<j}\gamma^{ij}v\,F_{ij}\right),
\]
\[
 D_v=-i\sum_{i,a}\theta_s^a(\gamma^iv)\partial_{b_i^a}
           +M_v^s(b).
 \tag{6}
\]

Here a runs through an orthonormal basis of the full block-diagonal algebra k_0, including its abelian relative-center color. Fast and slow Clifford generators anticommute. The true sliced charge is E_v+D_v plus the complete remainder estimated in the predecessor. That remainder is not absorbed into (6).

## 2. Trace-norm control of the frozen oscillator

Let L_p and L_z be the real coefficient maps such that E_v=theta_f dot (L_p p+L_z z). All bounds below are uniform for a unit spinor v.

Orthogonality of gamma^i v for distinct i and the adjoint Casimir in trace normalization imply

\[
 \|L_p\|_{\rm HS}^2
 \le 8m+\frac{2N}{g^2}\sum_{i\ne e}\|b_i\|^2,
\qquad
 \|L_z\|_{\rm HS}^2\le C N s^2.
 \tag{7}
\]

For the first bound, the eight ordinary momentum rows are orthogonal and the extra row is K_e^{-1}(K_i)_i. For the second, apply the fixed finite spinor Cauchy--Schwarz bound to the 36 curvature components, and use
||ad(b_i)||_HS^2=2N||b_i||_HS^2 before restriction to n. This is a Hilbert--Schmidt estimate, not the larger bound obtained by multiplying an operator norm by the full color dimension.

The exact square has the form

\[
 E_v^2=\frac12\sum_A(L_pp+L_zz)_A^2+W_v(b).
 \tag{8}
\]

The fermion quadratic term is determined by the real skew matrix
L_p L_z^t-L_z L_p^t. Orthogonal reduction of that skew matrix, and the normalized CAR, give

\[
 \|W_v\|\le\frac14\|L_pL_z^t-L_zL_p^t\|_1
 \le\frac12\|L_p\|_{\rm HS}\|L_z\|_{\rm HS}.
\]

Thus, on (1),

\[
 \boxed{
 \|W_v(b)\|\le C\left(N^{3/2}s+\frac{Ns^2}{g}\right)
                   \le C N^{5/2}s=:\mathcal W(b).
 }
 \tag{9}
\]

There is no exponential fermion-dimension factor.

Average (8) over an orthonormal basis of all sixteen spinors. The mixed scalar momentum/curvature term vanishes because tr(gamma^i gamma^{jk})=0; the pure potential terms reduce by tr((gamma^{ij})^t gamma^{kl}). Consequently, at fixed b,

\[
 \frac1{16}\sum_\alpha E_\alpha^2
 =\frac12\left(\sum_i\pi_i^2+\sum_{i<j}|F_{ij}|^2\right)
       +\overline W(b),\qquad
 \|\overline W(b)\|\le\mathcal W(b).
 \tag{10}
\]

Since F_ej=K_e z_j up to sign,

\[
 \boxed{
 \|\pi w\|^2+g^2\|z w\|^2
 \le 2k_b[w]+2\mathcal W(b)\|w\|^2.
 }
 \tag{11}
\]

The average is essential here. Individual selected charges can have a scalar mixed quadratic term, and (10) is not asserted for one such charge.

## 3. One selected ground line supplies a complementary norm

Fix an axis u perpendicular to e and a real unit spinor v_* satisfying gamma^u v_*=v_*. Let P(b) be the actual one-dimensional frozen ground projection of E_{v_*}. The pinned oscillator theorem gives a ground vector of definite even fast fermion parity, and

\[
 E_{v_*}^2\ge\nu(b)(1-P(b)),\qquad
 \nu(b)=\frac{g}{3+4\beta^2},\quad
 \beta=\|K_u\|/g\le\sqrt2s/g.
 \tag{12}
\]

In particular,

\[
 \nu(b)\ge c s N^{-9/2},\qquad
 \|(1-P)w\|\le C N^{9/4}s^{-1/2}k_b[w]^{1/2}.
 \tag{13}
\]

The second inequality uses ||E_{v_*}w||^2<=sum_alpha||E_alpha w||^2=16k_b[w]. It imposes no spectral premise on the slow variables.

We also need the ground-line momentum and position moments. The actual inverse-symbol proof in the pinned oscillator theorem controls the complete missing-momentum vector, not just the independent momenta. In its notation, after rescaling p by sqrt(g) and z by g^{-1/2}, it proves

\[
 |\pi'|^2+|z'|^2
 \le(3+4\beta^2)|L'(p',z')|^2.
 \tag{14}
\]

Indeed its estimates for the seven transverse positions, the remaining position, the eight-plus-missing momenta, and p_u give
|h|^2+|g_0|^2+2(|f|+beta|h|+beta|g_0|)^2 on the right, which is bounded by (3+4beta^2)(|f|^2+|g_0|^2+|h|^2). This retains pi_e rather than dropping it at the last step.

Quantization preserves this positive quadratic-form inequality: a positive real phase-space matrix is a sum of squares of real linear phase operators. Combining (8), (9), and E_{v_*}P=0 gives

\[
 \boxed{
 \|\pi P w\|^2+g^2\|z P w\|^2
 \le C(1+\beta^2)\mathcal W(b)\|P w\|^2
 \le C N^{11/2}s\|w\|^2.
 }
 \tag{15}
\]

No derivative of P with respect to b appears in (13) or (15).

## 4. A contracted Clifford-Casimir column

The kinetic cross operator can be estimated without a separate norm sum over every color column. We state the finite-dimensional argument explicitly.

For a single normalized color Clifford family eta^A, the adjoint spin generators

\[
 \mathcal G(q)=-\frac i2\eta^t\operatorname{ad}(q)\eta
\]

obey the original algebraic identity

\[
 \sum_{q\text{ orthonormal in }\mathfrak{su}(N)}\mathcal G(q)^2
 =\frac{N(N^2-1)}4 I.
 \tag{16}
\]

This is the one-spin-component identity used in block-line-projection.md, equation (19); its degree-four term is the alternating Jacobi sum. Restricting the sum to the off-block basis only decreases it.

For the binary decomposition su(N)=k_0 direct-sum n, the symmetric-pair relations are
[k_0,k_0] subset k_0, [k_0,n] subset n, and [n,n] subset k_0. Thus for q in n the generator in (16) is entirely mixed: every monomial contains one slow and one fast color Clifford generator.

Let A be any real map on n with ||A||<=g^{-1}, and replace the fast Clifford variable in those mixed monomials by A acting on that variable. If Y_B denotes the transformed generator for an off-block basis element n_B, then

\[
 \boxed{\sum_B Y_B^2\le C g^{-2}N(N^2-1)I.}
 \tag{17}
\]

Here is a proof of the norm point rather than an assumption about transformed CAR. The contraction gA admits a real orthogonal dilation on the fast coefficient space plus an auxiliary Clifford space. Apply its implemented Clifford automorphism, then take the trace-preserving conditional expectation that removes all monomials containing auxiliary generators. The resulting map Phi is unital completely positive, fixes the slow generators, and sends each mixed bilinear exactly to its fast-contracted version. Kadison's inequality gives sum Phi(G_B)^2<=Phi(sum G_B^2). Equation (16), followed by division by g^2, proves (17). No assertion that the contracted fast variables themselves have the original CAR is needed.

The proof works with any fixed unit spinor used in the slow color Clifford variables and any fixed unit spinor in the fast ones. These two sets have orthogonal color supports, hence together form one normalized color Clifford family. Unused spin and physical factors are spectators. Consequently (17) also bounds the operator row (Y_B)_B by C N^{3/2}/g on arbitrary entangled inputs.

## 5. The cross operator has no slow derivative

On the compact flat-slice core, fast Clifford oddness cancels the slow derivatives in the anticommutator:

\[
 \{E_v,D_v\}
 =-i\sum_{i,a}\theta_s^a(\gamma^iv)\,\partial_{b_i^a}E_v
 =:G_v(b).
 \tag{18}
\]

The slow potential M_v^s is independent of z and anticommutes with every fast Clifford linear term, so contributes zero. Every surviving derivative in (18) is a fast derivative. The coefficients are multiplication in b. This exact fact permits the use of the moving P(b) fiberwise without differentiating it.

For the momentum part, differentiate (5) at fixed z. If q_a belongs to k_0, then for every i, including i=e,

\[
 \partial_{b_i^a}\pi_e
 =-K_e^{-1}\operatorname{ad}(q_a)\pi_i.
 \tag{19}
\]

In particular, the i=e identity follows by differentiating K_e^{-1} and then using the original order pi_e=-K_e^{-1}sum K_r p_r. The derivative of no other pi_j contributes.

The coefficient of each pi_i^B in (18) is, up to the fixed sign convention, the mixed color generator in (17) with the fast Clifford variable contracted by K_e^{-t}. Thus (17), Cauchy--Schwarz over the fixed nine spatial indices, and no sum of individual operator norms give

\[
 \|G_v^{\rm kin} w\|\le C\frac{N^{3/2}}g\|\pi w\|.
 \tag{20}
\]

For the curvature part, each derivative of F_ij is a bracket of a slow color basis vector with z_j or z_i. For each fixed pair of spinor factors, the relevant rectangular color map is a restriction of ad(z_j), with Hilbert--Schmidt norm at most sqrt(2N)|z_j| and rank at most N^2. Its Clifford-bilinear norm is bounded by a universal constant times its trace norm, at most C N^{3/2}|z_j|. Summing the fixed spatial pairs proves

\[
 \|G_v^{\rm pot}w\|\le C N^{3/2}\|z w\|.
 \tag{21}
\]

Equations (20)--(21) hold for all unit spinors. Therefore the averaged operator G=16^{-1}sum_alpha G_alpha satisfies

\[
 \|G w\|\le C\frac{N^{3/2}}g
                  (\|\pi w\|+g\|z w\|).
 \tag{22}
\]

Using (1), (9), and (11) gives the whole-fiber bound

\[
 \boxed{
 \|G w\|\le C\frac{N^3}s k_b[w]^{1/2}
                     +C\frac{N^{17/4}}{\sqrt s}\|w\|.
 }
 \tag{23}
\]

Using instead the actual ground moment (15) gives

\[
 \boxed{\|G P w\|\le C\frac{N^{23/4}}{\sqrt s}\|w\|.}
 \tag{24}
\]

The worse ground-line bound in (24) is retained explicitly. It is not replaced by the estimate for the averaged fast energy, because the selected ground vector need not annihilate the other fifteen fast charges.

## 6. Parity removes the diagonal loss

Let Pi_f be fast fermion parity. Every term of G in (18) has one fast Clifford generator and one slow generator. Slow generators commute with Pi_f in the graded tensor realization, whereas fast generators anticommute with it. Fast differentiation and multiplication commute with Pi_f. Hence

\[
 \{G,\Pi_f\}=0,\qquad P\Pi_f=\Pi_f P=P,
 \qquad \boxed{PGP=0.}
 \tag{25}
\]

This is a fermion-parity identity, not an approximate cancellation of an expectation in a trial Gaussian. It holds at every ordered b, with arbitrary internal block matrices and all slow spectators.

Put Q_f=1-P. Since G is symmetric on its fiber core and PGP=0,

\[
 \langle w,Gw\rangle
 =\langle Q_fw,Gw\rangle+\langle GPw,Q_fw\rangle.
 \tag{26}
\]

Both terms are legitimate on the fast oscillator form domain by (11), (15), and (22). Combining (13), (23), and (24) yields

\[
 |\langle w,Gw\rangle|
 \le C N^{21/4}s^{-3/2}k_b[w]
       +C N^8s^{-1}k_b[w]^{1/2}\|w\|,
\]

which is (4). In particular, for any fixed 0<epsilon<1,

\[
 |\langle w,Gw\rangle|
 \le(C N^{21/4}s^{-3/2}+\epsilon)k_b[w]
       +C\epsilon^{-1}N^{16}s^{-2}\|w\|^2.
 \tag{27}
\]

Choose epsilon=1/4 and then s>=c_0 N^{7/2} so the first coefficient preceding epsilon is at most 1/4. Integrate over b. The exact form identity

\[
 \mathfrak q_{\rm lin}[v]
 =\mathfrak k[v]+\mathfrak s[v]
       +\int\langle v(b),G(b)v(b)\rangle\,db
 \tag{28}
\]

now proves (3).

The slow coefficient in (3) is exactly one. The absorption uses fast energy only. This is why the estimate can preserve the leading physical point energy in the slow form, rather than losing a fixed factor on it.

## 7. Domain and direct-sum boundary

Start with compactly supported smooth fields in the ordered slow domain, Schwartz in the fast coordinates, or a common compact chart core with fast exhaustion. All identities in Sections 2--6 are finite-dimensional Clifford and constant-coefficient oscillator calculations at fixed b, followed by the one integration by parts in (18). Ordered gaps are strictly positive on each compact slow support.

The bounds (11), (15), and (22) make the cross form continuous in the joint norm consisting of the L2 norm and the sixteen fast and slow charge norms on s>=c_0N^{7/2}. Therefore (28) and (3) extend to that core closure. The previous binary-source theorem establishes membership of its actual mapped low spectral vectors in these component domains by physical graph estimates and common chart exhaustion. That finiteness input is used here, not its former large-radius small-energy bound. Thus the present energy estimate does not assume the smallness that it proves.

The argument is valid on the ambient slow factors before any separate child Gauss constraint is imposed. It can then be restricted to the actual physical range. Its averaged slow form is the original canonical internal-plus-relative-center form; no child is replaced by an eigenstate. Every estimate is uniform in the split dimensions. Summing branches or integrating continuous frame labels therefore introduces no multiplicity factor.

The auxiliary P(b) is used only in (26) inside a fiberwise pairing. It is not applied to the slow equation. No assertion about D_alpha P, a Berry connection, or the slow graph norm of Pv has been made. In particular the theorem does not yet give an effective Hamiltonian on a moving ground line.

## Meaning for the research program

The preceding source theorem controlled E+D but left cancellation between its terms explicit. Inequality (3) supplies the missing coercivity of that same fast/slow sum, up to an evaluated inverse-square error. Its application in the companion note gives separated slow energy and actual fast-line norm concentration at R>>N^{17/2}, improving the older sufficient R>>N^{23/2} scale for these separate conclusions.

It remains an exterior statement. It neither forces exterior mass nor identifies the slow form after a nonlocal moving projection. Those are distinct remaining issues in the exact finite-mass point-spectrum problem.

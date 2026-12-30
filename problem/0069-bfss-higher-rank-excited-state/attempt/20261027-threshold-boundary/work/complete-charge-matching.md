# A local complete-supercharge residual and its exact alignment gap

Date: 2026-10-28. Cache batch: 009. Status: analytic deduction from the canonical physical supercharge algebra. The spectral decomposition below is proved, but no BFSS trial matrix satisfying the subsequent binding inequality is evaluated. The original higher-rank point-spectrum question remains unresolved.

## Purpose and input

A residual for one chosen charge is local but does not commute with the full spatial rotation group. Exact superspin projectors instead use normalized charges and are nonlocal. This note places the complete charge multiplet in an auxiliary finite factor: the residual stays local, is Spin(9)-covariant, and its unwanted Clifford-alignment sectors have an explicit positive gap. This makes the exact superspin label accessible through a local diagonal rotation action, without numerically applying H^{-1/2}.

Fix the specified physical SU(N) Hamiltonian H=H_N at any fixed rank, with all parities and rotation types. The only model input is its canonical closed charge algebra

\[
Q_\alpha^*=Q_\alpha,\quad Q_\alpha^2=H,\quad
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H,
\qquad \alpha,\beta=1,\ldots,16.
\tag{1}
\]

All charges have common form domain D(H^{1/2}). The normalization and domain are fixed in the read-only [source algebra](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/02-algebra.tex), `eq:deformed-charge`, `prop:square`, and `lem:domains`. The [source superspin construction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/superspin-route.md), its global-action section, supplies the standard bounded normalization and Spin(9) lift. Their required algebraic consequences are restated below. No decay, moment, absence, or ground-state existence premise is used for this note.

Clifford factorization and min--max arguments are standard. The result is an explicit application to a local, symmetry-preserving BFSS residual, not a claim of a new universal representation theorem.

## The auxiliary space is a space of complete multiplet maps

Let F be a fixed 256-dimensional irreducible complex module with Hermitian matrices gamma_alpha satisfying {gamma_alpha,gamma_beta}=2 delta_alpha,beta. Work on

\[
\mathscr X=\operatorname{HS}(F,\mathcal H_N)
\simeq\mathcal H_N\otimes F^*.
\tag{2}
\]

The Hilbert--Schmidt norm sums over the 256 input columns only; no trace over the infinite physical space is taken. Every column is a physical gauge singlet. The extra factor is a bookkeeping space for multiplet maps, not an added BFSS degree of freedom or a modification of its Hamiltonian.

For a>0 define the closed nonnegative form

\[
\mathfrak l_a[U]=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_\alpha U-aU\gamma_\alpha\|_{\rm HS}^2,
\qquad U(F)\subset D(H^{1/2}).
\tag{3}
\]

Closedness follows because the sixteen physical graph norms agree and each right multiplication is bounded. Expanding on the common core gives its associated operator

\[
\boxed{\mathcal L_aU=(H+a^2)U-
\frac a8\sum_{\alpha=1}^{16}Q_\alpha U\gamma_\alpha.}
\tag{4}
\]

The sum in (4) is relatively bounded by H^{1/2}; spectral decomposition below also fixes the closed realization. The factor a/8 follows from the two cross terms and the averaging factor 1/16. Replacing the auxiliary gamma matrices by arbitrary scalar signs would not impose the full supercharge algebra and would invalidate the conclusion.

## Exact simultaneous Clifford decomposition

On the positive spectral space put C_alpha=Q_alpha H^{-1/2}, interpreted as the bounded sign extension rather than an unbounded inverse applied to a vector. Then

\[
\mathcal H_N^+\simeq F\otimes\mathcal M_N,\qquad
H=1_F\otimes h,\qquad
Q_\alpha=\gamma_\alpha\otimes\sqrt h.
\tag{5}
\]

This is the finite matrix-algebra representation of Cl_16(C)=M_256(C); h on the multiplicity space may have arbitrary spectral type. No discreteness is inferred.

On the positive part of (2), define

\[
\mathcal J_\alpha U=C_\alpha U\gamma_\alpha.
\tag{6}
\]

These are commuting self-adjoint involutions. For distinct indices both the physical charges and right gamma factors anticommute, so their two signs cancel. Right multiplication reverses the order of factors under composition; retaining that reversal is essential.

Every nonempty product of the 16 distinct gamma generators has trace zero on F, including the chirality product. Thus on End(F) every joint character of the 16 involutions has dimension one: the trace of its projection 2^{-16} product_alpha(1+epsilon_alpha J_alpha) is 256^2/2^{16}=1. Let P_k project onto the joint characters with k negative signs. The rank on End(F) is binomial(16,k), and

\[
\sum_\alpha\mathcal J_\alpha=16-2k
\quad\hbox{on }P_k\mathscr X^+.
\]

Equations (4)--(6) therefore give the exact operator decomposition

\[
\boxed{\mathcal L_a\big|_{\mathscr X^+}
\simeq\bigoplus_{k=0}^{16}
\left[(\sqrt h-a)^2+\frac{ak}{4}\sqrt h\right]^{\oplus\binom{16}{k}}.}
\tag{7}
\]

On Hom(F,ker H), the operator is a^2 times the identity. Formula (7) includes continuous spectrum, arbitrary energy multiplicities, and all physical charge partners.

The all-plus projection P_match=P_0 has the intrinsic description

\[
P_{\rm match}\mathscr X=
\{U:C_\alpha U=U\gamma_\alpha\ \hbox{for all }\alpha\}.
\tag{8}
\]

Under (5), a unitary identification with the multiplicity space is

\[
\iota(m)v=\frac1{16}\,v\otimes m,
\qquad \|\iota(m)\|_{\rm HS}=\|m\|.
\tag{9}
\]

The matching restriction is exactly (sqrt(h)-a)^2. In particular

\[
\boxed{\ker\mathcal L_a\simeq\ker(h-a^2),\qquad
\dim\ker(H-a^2)=256\dim\ker\mathcal L_a.}
\tag{10}
\]

The equation is understood as an isomorphism of multiplicity spaces if a dimension is infinite. A nonzero element of this kernel becomes an isometric full physical multiplet after normalization: for a unit Hilbert--Schmidt kernel element U, U^*U=I_F/256 and 16U is an isometry.

## An explicit gap on every nonmatching sector

For k>=1, t>=0,

\[
(t-a)^2+\frac{ak}{4}t
\ge t^2-\frac74 at+a^2
=\left(t-\frac{7a}{8}\right)^2+\frac{15a^2}{64}.
\]

The ground contribution a^2 is also above this bound. Hence, defining P_match to be zero on the ground contribution,

\[
\boxed{\mathcal L_a\ge
\frac{15a^2}{64}(1-P_{\rm match}),\qquad a>0.}
\tag{11}
\]

This is a spectral gap for unwanted alignment, not a gap for the full BFSS Hamiltonian. The matching branch can still have zero in its continuous spectrum. The constant is optimal for the scalar family in (7); attainment by any particular BFSS sector is not asserted.

Every normalized trial map consequently obeys

\[
\boxed{\|(1-P_{\rm match})U\|_{\rm HS}^2
\le\frac{64}{15a^2}\mathfrak l_a[U].}
\tag{12}
\]

No numerical construction of P_match is needed to use this a priori error bound. It is generally nonlocal and does not preserve a spatial or Hermite cutoff; it is never commuted through one.

There is a useful finite-rank consequence, although it is not an eigenvalue certificate. Put epsilon=||(1-P_match)U||_HS^2. By (9), the matching part has all 256 singular values equal to sqrt(1-epsilon)/16. The remainder has operator norm at most sqrt(epsilon), so

\[
s_{\min}(U)\ge\frac{\sqrt{1-\epsilon}}{16}-\sqrt\epsilon.
\tag{13}
\]

If mathfrak l_a[U]<15a^2/(64*257), then epsilon<1/257 and all 256 input columns are independent. This rules out encoding a tiny complete-charge residual in only a few nonzero columns. It still permits continuum wavepackets and does not prove an atom.

## Superspin becomes a local diagonal rotation label

Let R_N(g) be the physical Spin(9) action. Let V(g) be its spin lift on F implementing the same real sixteen-dimensional action on gamma_alpha as on Q_alpha. Define

\[
\mathcal R(g)U=R_N(g)UV(g)^*.
\tag{14}
\]

The sixteen defects in (3) rotate by the same orthogonal matrix, so their summed norm is invariant. Therefore mathcal L_a commutes with mathcal R. The physical position action, the physical spin action, and the fixed auxiliary spin action in (14) are local; there is no H^{-1/2} in the trial-space symmetry.

On (5), R_N(g)=V(g) tensor W_M(g), where W_M is the actual superspin action. Substitution into (9) gives

\[
\boxed{\mathcal R(g)\iota(m)=\iota(W_M(g)m).}
\tag{15}
\]

Thus on the matching branch, the diagonal Spin(9) label is exactly the physical superspin label, not an approximate ordinary-rotation surrogate. On other branches it need not be that label; the gap (11) is what prevents these branches from contaminating a sufficiently low residual spectral interval. A finite diagonal-label trial vector by itself is not asserted to lie in an exact physical superspin sector.

Radial spatial cutoffs, full Laplacian reference spaces, and total Hermite cutoffs commute with the diagonal action. One can therefore construct finite trial matrices with this exact symmetry before knowing any physical eigenvector or normalized charge operator. Their finite nonzero levels need not have 256-fold degeneracy. The auxiliary construction has multiplied the unadapted fiber dimension by 256; no net numerical complexity reduction is claimed.

## Full finite residual and localization remain explicit

For total occupation <=m, every charge output lies at occupation <=m+2, by [charge occupation localization](charge-occupation-localization.md). Vectorizing U in complete physical Hermite and auxiliary bases, stack the sixteen exact matrices

\[
\mathsf T_m(a)=\frac14
\begin{pmatrix}
Q_1^{(m+2,m)}\otimes I-a\mathsf J\otimes\gamma_1^t\\
\vdots\\
Q_{16}^{(m+2,m)}\otimes I-a\mathsf J\otimes\gamma_{16}^t
\end{pmatrix}.
\tag{16}
\]

Here mathsf J is the inclusion into the enlarged output space; vectorization conventions may permute tensor factors. Then

\[
\boxed{\mathfrak l_a[U_my]=\|\mathsf T_m(a)y\|^2.}
\tag{17}
\]

The notation U_m here means the orthonormal embedding of the complete extended finite frame. All physical fermions and all auxiliary columns are retained. Squaring a compressed single charge or deleting output rows does not give (17). A finite symmetry subspace of the domain may be used while retaining the full stack output.

For certified assembly error ||T_hat-T||<=epsilon_T, the finite Gram error is at most 2||T_hat||epsilon_T+epsilon_T^2, plus the certified Gram-integration and orthonormal-frame errors. This is an actual full-residual error budget, not a claim that any such matrix has been computed.

For the radial partition chi_R,xi_R of [spatial charge enclosure](spatial-charge-enclosure.md), the exact scalar product rule, summed over all charges and columns, gives

\[
\mathfrak l_a[\chi_RU]+\mathfrak l_a[\xi_RU]
=\mathfrak l_a[U]+\frac{\pi^2}{8R^2}
\|1_{\{R<|X|<2R\}}U\|_{\rm HS}^2.
\tag{18}
\]

The coefficient is unchanged, because of the factor 1/16. Adding tau times the oscillator form produces the same factor pi^2(1+2tau)/(8R^2), the same spatial lower enclosure, and the same occupation-localization constants as batches 007--008, now in the extended physical space and any invariant diagonal rotation sector.

For clarity about the finite-ball frequency bound, the averaged kinetic operator D_kin=(1/16) sum_alpha Q_kin,alpha right-gamma_alpha has ||D_kin U||<=sqrt(t[U]), by the triangle inequality and the common kinetic symbol. The analogous averaged charge multiplier has pointwise norm <=|X|^2. The full residual expansion is

\[
\mathfrak l_a=t+\langle V_B+V_F\rangle+a^2\|U\|^2
-2a\operatorname{Re}\langle U,(D_{\rm kin}+D_{\rm pot})U\rangle.
\]

Thus the first-order cross-block estimates of batch 008 apply with exactly its constants; they require only these two inequalities, not D_kin^2=T. This preserves the complete high-frequency complement. The auxiliary Clifford factor is not an extra unbounded error.

## Completion boundary

Equations (7), (11), and (15) are the substantive deductions: an exact spectral decomposition, an explicit gap excluding all nonmatching branches near zero residual, and a local realization of the exact superspin label on the surviving branch. The companion [finite binding certificate](multiplet-binding-certificate.md) combines them with a separately proved physical sector threshold. No successful finite trial, original-model eigenvalue, or independent audit of the inherited sector-threshold proof is supplied in this batch. No numerical example or physical model simulation was needed.
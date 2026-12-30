# A local polynomial filter for exact physical superspin

Date: 2026-10-28. Cache batch: 010. Status: an analytic construction on the original physical operator core. No BFSS eigenvalue, numerical trial bound, or quantitative sector threshold is produced. The construction removes the alignment error from a class of trial spaces; it does not prove binding.

## Input and scope

Use the undeformed physical SU(N) Hamiltonian H and its sixteen closed supercharges, at any fixed rank, with

\[
Q_\alpha^2=H,\qquad \{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H.
\tag{1}
\]

Every column is gauge invariant and the complete physical Clifford fiber is retained. The canonical algebra and domains are those of the pinned [source algebra](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/02-algebra.tex). The bounded normalized charges and superspin action are those restated in [complete charge matching](complete-charge-matching.md). No bound-state existence, decay, moment, or sector threshold is needed for the filter itself.

Let F be the auxiliary irreducible complex Clifford module of dimension 256, with Hermitian generators gamma_alpha and chirality

\[
\Gamma=\gamma_1\cdots\gamma_{16},\qquad
\Gamma^*=\Gamma,\quad\Gamma^2=1,\quad
\Gamma\gamma_\alpha=-\gamma_\alpha\Gamma.
\tag{2}
\]

Work on X=HS(F,H_phys). Write mathbb H for left action by H on this space, and define the averaged charge

\[
\mathcal A U=\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha U\gamma_\alpha.
\tag{3}
\]

The formulas below are first applied to physical smooth compactly supported maps, or to physical Schwartz maps. These invariant spaces are preserved by every polynomial in the charges and H. In particular a physical finite Hermite map belongs to the domain of every power that occurs below. This is not an assertion about arbitrary Dirichlet form-domain maps.

Clifford averaging and projection by conjugation are standard: see D. S. Shirokov, [Method of averaging in Clifford algebras](https://arxiv.org/abs/1412.0246), especially Theorem 5.1 and the surrounding projection construction. The additional step here is to clear all inverse-energy factors by a homogeneous polynomial in the actual BFSS charges, and to track the resulting exact superspin and finite-output properties. The required finite-dimensional algebra is proved explicitly below.

## The operator to be constructed

On the positive spectral space, the canonical factorization is

\[
\mathcal H_N^+\simeq F\otimes\mathcal M_N,\qquad
H=1\otimes h,\qquad Q_\alpha=\gamma_\alpha\otimes\sqrt h.
\tag{4}
\]

It is only a Clifford-module decomposition; h can have any spectral type. Set C_alpha=Q_alpha H^{-1/2}, understood as bounded normalized charges on H_N^+. Then J_alpha U=C_alpha U gamma_alpha are commuting self-adjoint involutions. Their character with k negative signs gives

\[
\mathcal A=\left(1-\frac{k}{8}\right)\sqrt{\mathbb H},
\qquad k=0,\ldots,16.
\tag{5}
\]

This also specifies a self-adjoint realization of A strongly commuting with mathbb H. Let E denote the sum of the all-plus and all-minus character projections, and set E=0 on maps into ker H. In the End(F) factor, these two characters are respectively the scalar matrix I and the chirality matrix Gamma. Thus

\[
\mathcal E\mathscr X\simeq
\operatorname{span}\{I,\Gamma\}\otimes\mathcal M_N.
\tag{6}
\]

Unlike the preceding batch, both extreme characters are retained. They have the same diagonal Spin(9) transformation law and therefore the same physical superspin interpretation. The intermediate characters, not the second extreme character, are the unwanted pieces for the new construction.

Define the positive number

\[
c_8=\prod_{j=0}^{7}\left(1-\frac{j^2}{64}\right)
\]

and the local polynomial on the common core

\[
\boxed{\mathcal Z=
\frac1{c_8}\prod_{j=0}^{7}
\left(\mathcal A^2-\frac{j^2}{64}\mathbb H\right).}
\tag{7}
\]

Its factors commute on that core. No square root, inverse, spectral cutoff, or normalized physical charge is used to apply (7).

**Exact identity.** On the common core,

\[
\boxed{\mathcal Z=\mathbb H^8\mathcal E.}
\tag{8}
\]

Indeed, on a positive-energy character, the squared ratio in (5) is one of j^2/64 for j=0,...,8. Each intermediate character has j<=7 and is annihilated by one factor of (7). Both extreme characters have squared ratio one, so (7) equals mathbb H^8 there. On the physical ground contribution every factor vanishes. This proves (8) on all spectral types.

The self-adjoint spectral operator mathbb H^8 E has domain {U:E U belongs to D(mathbb H^8)}. Equation (7) realizes its action on the stated polynomial core. No claim that this core is an essential-self-adjointness core for that higher-order operator is needed or made. In particular, (8) is sufficient for every finite trial construction here.

Z is unbounded and is not a projection. On appropriate core vectors Z^2=mathbb H^8 Z, not Z^2=Z. The bounded projection E remains nonlocal; multiplication by the positive energy power is what permits its local realization.

## A second derivation: homogeneous even Clifford averaging

For an increasing multi-index I, set Q_I=Q_i1...Q_il and gamma_I=gamma_i1...gamma_il. The empty products are identities. There are 2^15 even subsets of {1,...,16}. The same filter has the independent formula

\[
\boxed{\mathcal ZU=
2^{-15}\sum_{|I|\ {\rm even}}
H^{\,8-|I|/2}Q_IU\gamma_I^*.}
\tag{9}
\]

Every power of H in this expression is a nonnegative integer. The adjoint on gamma_I reverses the order; dropping it would give incorrect signs.

On the positive spectral space, Q_I=H^{|I|/2}C_I. After extracting H^8, the remaining average is

\[
2^{-15}\sum_{|I|\ {\rm even}} C_IU\gamma_I^*
=2^{-15}\sum_{|I|\ {\rm even}}\prod_{\alpha\in I}J_\alpha U.
\tag{10}
\]

A character epsilon=(epsilon_1,...,epsilon_16) restricts trivially to the even-subset group exactly when all its entries are equal. The character average in (10) is consequently one on the two extreme characters and zero on every other character. The two corresponding End(F) matrices are I and Gamma. On the physical ground space, the empty-index term contains H^8 and every other term contains a charge, so (9) is zero there too. This proves (8) and agreement with (7), without using a numerical Clifford representation.

Within the restricted class of homogeneous scalar filters H^d p(A^2/H) that are polynomial with no negative H powers, eight is the smallest possible degree d for eliminating all intermediate squared character values while retaining the value at one: p must vanish at the eight distinct numbers j^2/64, j=0,...,7. This does not establish minimality among all possible local operator constructions or on specially restricted sectors.

## One multiplicity copy rather than two

Right multiplication by Gamma commutes with Z, mathbb H, and the diagonal Spin(9) action. Fix epsilon=+1 or -1 and restrict seeds by

\[
U\Gamma=\epsilon U,\qquad
p_\epsilon=\tfrac12(I+\epsilon\Gamma).
\tag{11}
\]

This is only an auxiliary-column condition, not deletion of any physical Clifford component. The resulting extremal range is one copy of the physical multiplicity space. Its explicit unitary identification is

\[
\iota_\epsilon(m)v=\frac1{\sqrt{128}}\,p_\epsilon v\otimes m,
\qquad \|\iota_\epsilon(m)\|_{\rm HS}=\|m\|.
\tag{12}
\]

Every filtered seed satisfying (11) is of this form. The 128 nonzero auxiliary columns do not themselves give an energy eigenspace: m can still be a continuous spectral wavepacket. At an actual positive eigenvalue, the remaining charge partners recover the full physical 256-dimensional Clifford factor.

A itself anticommutes with right Gamma, although A^2 and Z commute with it. Therefore an implementation of each A^2 factor must retain the opposite auxiliary chirality at its intermediate A step. Projecting both A steps to the same auxiliary chirality would erase the required matrix elements.

## The diagonal label becomes the exact physical superspin label

Let R_N(g) be physical Spin(9), and let V(g) be its fixed spin lift on F. The local diagonal action is

\[
\mathcal R(g)U=R_N(g)UV(g)^*.
\tag{13}
\]

The spinor-index contraction in (3) makes A commute with this action; H and Z do so as well. In (4), R_N(g)=V(g) tensor W_M(g), where W_M is physical superspin. Since V(g) commutes with Gamma,

\[
\mathcal R(g)\iota_\epsilon(m)=
\iota_\epsilon(W_M(g)m).
\tag{14}
\]

Thus if a seed has diagonal isotypic label lambda, its filtered image has every physical column in the actual superspin isotypic component lambda. This is exact, not a low-residual approximation. One can impose the seed label in a finite local Hermite representation before applying Z.

Equivalently, for Phi=ZU the even normalized charges obey

\[
C_\alpha C_\beta\Phi=\Phi\gamma_\alpha\gamma_\beta.
\tag{15}
\]

On the polynomial core, the corresponding entirely local equation is

\[
Q_\alpha Q_\beta\Phi=H\Phi\gamma_\alpha\gamma_\beta.
\tag{16}
\]

Even Clifford matching suffices here because spatial spin is implemented by even Clifford products. Full odd-charge matching has not been asserted for (12), and is not needed to identify superspin. Confusing these two matching conditions would lose the second extreme character and the auxiliary-chirality construction.

The filter annihilates every physical zero mode exactly. It therefore never needs an independent claim that the physical kernel is a singlet, unique, or nonzero.

## Exact finite support and non-invisibility

For the complete physical Hermite occupation cutoff P_m, every Q_alpha raises occupation by at most two and H by at most four, as proved in [charge localization](charge-occupation-localization.md). Each factor of (7) raises it by at most four. Hence

\[
\boxed{\mathcal Z(P_m\mathcal H_N\otimes F^*)
\subset P_{m+32}\mathcal H_N\otimes F^*.}
\tag{17}
\]

The full charge outputs used to evaluate the energy form of this image lie in occupation <=m+34. A full Hamiltonian operator residual of the image would instead require <=m+36. These are upper support bounds, not claims of sharpness or manageable total matrix size.

The image can be zero. A positive normalization Gram must therefore be checked before using any variational quotient. Nontriviality is not assumed from a seed's symmetry label.

Nevertheless no actual positive eigenmultiplet in the selected label is invisible to all filtered finite Hermite seeds. If m_e is a nonzero h eigenvector of energy e>0 and Psi=iota_epsilon(m_e), then for every such seed U,

\[
\langle\Psi,\mathcal ZU\rangle=e^8\langle\Psi,U\rangle.
\tag{18}
\]

Finite Hermite maps with the exact diagonal label and auxiliary chirality are Hilbert-norm dense in that extended isotypic component, because their oscillator cutoffs commute with both compact symmetries. Some seed therefore has a nonzero pairing in (18). This is an overlap statement only. It does not prove that filtered finite seeds approximate an eigenvector in energy form norm, or that one attains a subthreshold Rayleigh quotient.

## Evidence boundary

The two derivations, (7) and (9), check the sign, normalization, both extreme characters, and the zero-energy contribution separately. Domain claims are confined to explicit polynomial-core trials and the specified spectral realization. The physical-superspin identification uses the exact canonical Clifford factorization, not a guessed angular label. These are internal analytic checks, not independent review or machine verification.

The [companion form construction](filtered-binding-form.md) turns (17) into finite, full-output generalized Rayleigh matrices. Unlike the previous residual criterion, it does not pay an alignment gap. It still needs a genuinely successful energy bound below a valid physical sector threshold. Moreover the H^8 factor can increase high-energy weight severely. No numerical example or BFSS diagonalization was performed.

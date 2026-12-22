# Relative-entropy control of the dilation identity

## Result and scope

At fixed positive scalar mass, an approximate Gibbs variational maximizer of the prescribed full-singlet BFSS problem satisfies a quantitative dilation identity. The bound is in terms of its **specific relative entropy**, not its trace distance. This controls an unbounded virial observable even when the approximate state lives in a finite Fock window that is not invariant under dilation.

For the exponentially accurate finite-Fock Gibbs state from the preceding batch, the normalized virial defect is stretched-exponentially small. Bosonic inversion is different: it preserves that cutoff, so the sign of the Yukawa expectation remains exact. These two facts will be used in [tensor amplification gap](tensor-amplification-gap.md) to test an actual rank-amplification construction on the actual Gibbs state and its finite-window replacement.

No planar limit, mass removal, or factorization assumption is used below. The constants deteriorate as the scalar mass tends to zero.

## Convention and elementary energy budget

Keep the original physical Hilbert space, Hamiltonian, coupling, and ordinary trace. At source rank `n >= 2`, put
\[
d=n^2-1,\qquad H=T+V+F+M,\qquad
M=m^2W,\quad W=n|X|^2/2,\quad m>0.
\tag{1}
\]
Here `T,V,M` are nonnegative, and `F` is the complete Yukawa multiplication operator. Let `rho=exp(-beta H)/Z` with `beta>0`. Let `sigma` be a physical density matrix with finite entropy and energy, and write
\[
E=\langle H\rangle_\sigma,\qquad
\mathfrak d=D(\sigma\|\rho)
=\log Z-S(\sigma)+\beta E,\qquad
\mathcal B=E+32d/m^2.
\tag{2}
\]
The relative entropy is unnormalized; its specific version is `mathfrak d/n^2`.

The full-fermion pointwise estimate from [occupation bulk transfer](occupation-bulk-transfer.md), equation (6), gives
\[
\|F(X)\|^2\le64dW(X),\qquad
\|F(X)\|\le\frac12M(X)+32d/m^2.
\tag{3}
\]
The second inequality is scalar square completion. Consequently, at the level of closed forms,
\[
T+V+\frac12M\preceq H+32d/m^2.
\]
Physical positivity of `H` implies `E>=0`, and hence
\[
\langle T+V+M\rangle_\sigma\le2\mathcal B,
\qquad |\langle F\rangle_\sigma|
\le\langle|F|\rangle_\sigma\le2\mathcal B.
\tag{4}
\]
In particular all the separate expectations in the following identities are finite. The positive-mass form domain is preserved by every fixed scalar dilation. No assertion that an operator power preserves a form inequality is made.

## Dilation as a Gibbs variational direction

For real `z`, define the unitary acting on all `9d` bosonic coordinates by
\[
(U_z\psi)(X)=e^{9dz/2}\psi(e^zX).
\]
It acts trivially on the fermions and commutes with the gauge action. Put `sigma_z=U_z sigma U_z^*`. Homogeneity gives the exact finite-energy identity
\[
\mathcal E(z):=\langle H\rangle_{\sigma_z}
=e^{2z}\langle T\rangle_\sigma
+e^{-4z}\langle V\rangle_\sigma
+e^{-z}\langle F\rangle_\sigma
+e^{-2z}\langle M\rangle_\sigma.
\tag{5}
\]
Entropy is invariant under this unitary. The Gibbs variational principle therefore gives
\[
0\le D(\sigma_z\|\rho)
=\mathfrak d+\beta[\mathcal E(z)-\mathcal E(0)].
\tag{6}
\]
Define the virial defect
\[
\mathcal V_\sigma=\mathcal E'(0)
=2\langle T\rangle_\sigma-4\langle V\rangle_\sigma
-\langle F\rangle_\sigma-2\langle M\rangle_\sigma.
\tag{7}
\]
For `|z|<=1/4`, (4)--(5) imply
\[
|\mathcal E''(z)|
\le4e^{1/2}\langle T+M\rangle_\sigma
+16e\langle V\rangle_\sigma+e^{1/4}|\langle F\rangle_\sigma|
\le128\mathcal B.
\tag{8}
\]
For example, the last constant follows from `32e+2e^(1/4)<128`. This is a bound on a scalar expectation along a unitary orbit, not an operator-norm bound for the dilation generator.

Choose `z=-h sign(mathcal V_sigma)` in (6), with `0<h<=1/4`, and use Taylor's upper bound from (8). Then
\[
\boxed{\quad
|\mathcal V_\sigma|
\le\frac{\mathfrak d}{\beta h}+64\mathcal B h,
\qquad 0<h\le\frac14.
\quad}
\tag{9}
\]
If `mathfrak d <= 4 beta mathcal B`, optimization gives
\[
\boxed{|\mathcal V_\sigma|
\le16\sqrt{\mathcal B\mathfrak d/\beta}.}
\tag{10}
\]
For zero relative entropy use `h downarrow 0` directly; for positive relative entropy the optimizing value is `h=sqrt(mathfrak d/(64 beta mathcal B))`. At equality in the smallness condition it is `1/4`.

In particular the original Gibbs state obeys the exact thermal virial identity
\[
\boxed{2\langle T\rangle_\rho
=4\langle V\rangle_\rho+\langle F\rangle_\rho
+2\langle M\rangle_\rho.}
\tag{11}
\]
This proof avoids taking the trace of a formal unbounded commutator. It only differentiates the explicit scalar function (5), after its terms have been proved finite.

For later use let
\[
e_\sigma=E/n^2,\qquad
\delta_\sigma=\mathfrak d/n^2,\qquad
\zeta_\sigma=|\mathcal V_\sigma|/n^2.
\]
Equation (10) implies
\[
\boxed{\zeta_\sigma\le
16\sqrt{(e_\sigma+32/m^2)\delta_\sigma/\beta}.}
\tag{12}
\]
Thus bounded energy density and `D(sigma_n||rho_n)=o(n^2)` imply normalized virial defect tending to zero, at each fixed positive mass and temperature. The smallness condition in (10) is automatic eventually in this regime. This does not imply convergence of the separate energy components or select a common planar state.

## Inversion and the sign of the interaction

Let `J` be simultaneous bosonic inversion, `(J psi)(X)=psi(-X)`. It preserves the physical space, and
\[
J^*HJ=T+V-F+M.
\]
Its entropy invariance and the Gibbs variational principle give
\[
0\le D(J\sigma J^*\|\rho)
=\mathfrak d-2\beta\langle F\rangle_\sigma.
\]
Therefore
\[
\boxed{\langle F\rangle_\sigma\le\frac{\mathfrak d}{2\beta},
\qquad \langle F\rangle_\rho\le0.}
\tag{13}
\]
Neither a fermionic particle-hole symmetry nor a pointwise sign of `F(X)` is assumed. The reflection reverses all bosons and changes only the sign of the linear Yukawa term.

## Finite-Fock Gibbs state

Let `P=P_floor(K n^2)` be one sufficient fixed cutoff from [finite Fock rank reduction](finite-fock-rank-reduction.md), and let
\[
C=PHP|_{P\mathcal H_{\rm phys}},\qquad
\sigma=\rho_C=Z_C^{-1}e^{-\beta C},
\]
extended by zero outside the cutoff. The exact relative-entropy identity is
\[
\mathfrak d=\log Z_H-\log Z_C.
\tag{14}
\]
The preceding batch gives, on any chosen compact positive inverse-temperature interval and at fixed positive mass,
\[
\delta_\sigma\le A e^{-a n^{3/2}},\qquad e_\sigma\le B,
\]
with constants independent of rank; the cited cutoff result is used for `0<m<=1`. It follows from (12) that
\[
\boxed{\zeta_{\rho_C}\le A' e^{-a n^{3/2}/2}.}
\tag{15}
\]
Enlarging the cutoff coefficient once if needed supplies the same cutoff on a surrounding temperature interval. No limit of `K` is needed in (15).

The cutoff does not commute with the dilation, so (11) is **not** asserted exactly for `rho_C`. It does commute with `J`, because bosonic inversion is `(-1)^mathcal N`. Applying the finite-dimensional Gibbs variational principle inside `P mathcal H_phys` gives the stronger exact statement
\[
\boxed{\langle F\rangle_{\rho_C}\le0.}
\tag{16}
\]
Equations (15)--(16), rather than a false exact cutoff virial theorem, are the finite-window inputs for the next note.

## Source and boundary

The pointwise force bound and the elementary positive-mass form estimate are the prescribed Hamiltonian calculations already recorded in this attempt and in the pinned source [operator audit](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/operator-audit.md). The finite-window application uses the sixth-batch result, published at [c6b75e1](https://github.com/TheorySwampland/research-atlas-cache/commit/c6b75e17f8fc2613af5aac3cb0ea822529b9864a). It does not use the long global heat-covering chain or dilute-block lower bound.

The virial mechanism is standard, not a new general identity. For an earlier supersymmetric matrix-quantum-mechanics application in a different dimension and gauge group see J. Kotanski, [hep-th/0610091](https://arxiv.org/abs/hep-th/0610091). For the finite-temperature free-energy variational principle see T. Shi, E. Demler and J. I. Cirac, [arXiv:1912.11907](https://arxiv.org/abs/1912.11907). The present contribution is the stated relative-entropy stability estimate with the BFSS positive-mass budget and its use for a cutoff that breaks dilation invariance. All steps needed here are given above; no numerical result from those papers is an input.

The new deduction has not received independent review or formal verification. Its calibration uses small matrix Gibbs states, not interacting BFSS thermal data. In particular there is no massless Gibbs statement and no implication that trace-norm approximation alone controls an unbounded virial observable.

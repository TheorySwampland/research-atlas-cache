# An explicit N^(3/2) damped graph budget on the actual spectral window

## Result

The global quartic observation improves the complete physical damped graph budget from the previous O(N^2) bound to O(N^(3/2)) on a genuine mass-scale spectral window. The gain is uniform over all canonical child patterns and does not depend on intrinsic fixed-rank primitive or threshold constants.

Use the original physical or canonical product Hamiltonian

\[
 H=-\tfrac12\Delta+V+W\ge0,\qquad
 \rho=(1+r^2)^{1/2},\qquad P_E=\mathbf1_{[0,E]}(H),
\]
\[
 \kappa_N=4\sqrt{2N(N^2-1)},\qquad C=\kappa_N+E+\tfrac1{32}.
 \tag{1}
\]

For every N>=2,

\[
 \boxed{\quad
 \|(V/\rho)P_E\|\le\tfrac{19}{6}C<4C,
 \qquad
 \|\Delta(\rho^{-1}P_E)\|\le12C.
 \quad}
 \tag{2}
\]

Here Delta(rho^{-1}P_E) means the distributional Laplacian after multiplication by rho^{-1}, with its closed L2 realization, not the multiplication operator Delta(rho^{-1}). In particular,

\[
 \boxed{\quad
 \|\Delta(\rho^{-1}u)\|^2+4\|(V/\rho)u\|^2
 \le(16C)^2\|u\|^2,\qquad u\in\operatorname{Ran}P_E.
 \quad}
 \tag{3}
\]

At E=B/(2N), C=O_B(N^(3/2)). The estimate contains no position moment premise. It applies before and after the physical gauge restriction whenever the specified nonnegative physical/canonical realization and scalar localization identity hold; no positivity of the unconstrained BFSS operator is asserted as an extra premise.

The original all-domain graph theorem remains in force. Equation (3) is its stronger replacement on the specified spectral range, not an all-domain estimate of order N^(3/2) in the original graph norm.

## 1. The quartic moment

Put T=8C/3. The companion [global quartic theorem](global-quartic-observation.md) gives

\[
 \|e^{(V/\rho-T)_+/4}P_E\|\le\sqrt2.
\]

Since sup_{x>=0} x exp(-x/4)=4/e, it follows that

\[
 \|(V/\rho-T)_+P_E\|\le4\sqrt2/e\le4.
\]

For a unit vector u in Ran P_E, the pointwise inequality V/rho<=T+(V/rho-T)_+ and the L2 triangle inequality yield

\[
 \|(V/\rho)u\|\le8C/3+4\le19C/6,
 \tag{4}
\]

where C>=8 for N>=2. This proves the first part of (2). No square-integrable positive-radius weight of u was used.

## 2. Damped first derivative and the dimension debit

Set m_0=rho^{-1/2}. The original scalar localization identity, W>=-kappa_N r, and the derivative bound |nabla m_0|^2<=1/16 give

\[
 \|\nabla(m_0u)\|^2\le2C\|u\|^2,
 \qquad u\in\operatorname{Ran}P_E.
 \tag{5}
\]

This is also the zero-phase case of the companion weighted proof. Its domain justification uses compact exhaustion and the bounded negative Yukawa integral after damping.

Let D be the actual number of canonical kinetic coordinates of a component. Every nontrivial component here has D>=9; a zero-coordinate component is trivial. The Euclidean Hardy inequality applied to the Hilbert-valued vector m_0u gives

\[
 \|\rho^{-3/2}u\|\le\|r^{-1}m_0u\|
 \le\frac{2\sqrt{2C}}{D-2}\|u\|.
 \tag{6}
\]

The inequality follows directly by expanding the nonnegative square of
nabla v+(D-2)Xv/(2r^2) on compact tests and closing in H1. No angular or fermionic restriction enters it.

Expanding the derivative of m_0 and using r/rho^2<=1/2 gives

\[
 \|\rho^{-1/2}\nabla u\|
 \le(\sqrt{2C}+\tfrac14)\|u\|.
 \tag{7}
\]

Now put m=rho^{-1}. Its exact derivatives satisfy

\[
 |\nabla m|\le\rho^{-2},\qquad
 \Delta m=-D\rho^{-3}+3r^2\rho^{-5},\qquad
 |\Delta m|\le D\rho^{-3}.
 \tag{8}
\]

Although D can be O(N^2), it is not necessary to pay that factor by the unweighted norm of u. Since rho>=1, (6) gives

\[
 \|(\Delta m)u\|\le\frac{2D}{D-2}\sqrt{2C}\|u\|.
 \tag{9}
\]

This is the dimension cancellation in the graph bound. It replaces the previous coarse treatment of the differentiated radial damping by D||u||.

## 3. The original Hamiltonian equation supplies the full Laplacian

For u in Ran P_E, Hu is in L2 and ||Hu||<=E||u||. Local ellipticity and the original differential expression give, distributionally,

\[
 \Delta(mu)=-2mHu+2m(V+W)u
             +2\nabla m\cdot\nabla u+(\Delta m)u.
 \tag{10}
\]

Every right-side term is now in L2: the quartic term is (4), mW is bounded by kappa_N, the first derivative is (7), and the last term is (9). Hence mu is in the ordinary H2 domain by the Fourier characterization of the Laplacian on the full Euclidean space. This identifies the claimed closed product, rather than formally differentiating an uncontrolled source.

For a unit u, equations (4), (7), and (9) give

\[
 \|\Delta(mu)\|
 \le2(E+\kappa_N)+\frac{19}{3}C
    +\left(2+\frac{2D}{D-2}\right)\sqrt{2C}+\frac12.
 \tag{11}
\]

Since D>=9, the coefficient in parentheses is at most 32/7. Since C>=8, sqrt(2C)<=C/2 and 1/2<=C/16. Thus the right side is at most

\[
 \left(\frac{25}{3}+\frac{16}{7}+\frac1{16}\right)C<12C.
\]

This proves the second part of (2). The two bounds in (2) imply (3), since 12^2+4*4^2=208<16^2. Uniform component constants extend through the actual direct sum and continuous labels without their multiplicity appearing.

## 4. Stronger payment for the existing common-radius quartic gate

Use exactly the scalar product gate Phi_epsilon in the preceding [common-radius quartic theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/f4eea43370f764c70505b60d86083188e0aaf8bd/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-radial-ward-equivariant-source/work/common-radius-quartic-source-gate.md). Its parameters and order are not changed. That proof uses the damped Laplacian and potential budget, the transverse reciprocal-potential estimates, and the original form budget. Therefore, for an input u in Ran P_E, every occurrence of its graph budget can be replaced by 16C||u|| in the same derivation.

The resulting explicit operator bounds are

\[
 \boxed{\begin{aligned}
 \|\rho[H,\Phi_\epsilon]P_E\|&\le\tfrac83\epsilon C,\\
 \|\rho^2(1-\Phi_\epsilon)P_E\|&\le2^{-11}\epsilon^2 C/N^2,\\
 \|\rho^{3/2}[T_\alpha,\Phi_\epsilon]P_E\|
 &\le\frac\epsilon{16}(E+4\sqrt2N^{3/2}+1)^{1/2}.
 \end{aligned}}
 \tag{12}
\]

The third line retains the previous form estimate. At E=O(N^-1), the new graph-source term is O(epsilon N^(3/2)), and the two-radius norm loss is O(epsilon^2 N^-1/2). Previously the corresponding graph budget yielded O(epsilon N^2) and O(epsilon^2).

The total unprojected curvature has M_tot,alpha^2=V. The prior gate's absolute deleted-current proof therefore gives, on unit spectral vectors,

\[
 \boxed{\quad
 \int(1-\Phi_\epsilon^2)
 |\langle u\Gamma_\alpha,M_{{\rm tot},\alpha}u\rangle|
 \le\frac{2^{-8}}{\sqrt2}\frac{\epsilon^2 C^{3/2}}{N^2}.
 \quad}
 \tag{13}
\]

This is O_B(epsilon^2 N^(1/4)) in a mass window. The improvement concerns an actual local difference, which is absolutely integrable even when the uncut signed curvature form is not represented by an absolutely convergent integral. It is not a claim for a reordered nonlocal hard projection.

For an actual graph source (H-q^2)u=h, retain the exact new source

\[
 (H-q^2)\Phi_\epsilon u
 =\Phi_\epsilon h+[H,\Phi_\epsilon]u.
 \tag{14}
\]

Whenever the original total-radial primitive pairing has been constructed in the stated weighted duality, its change is bounded by

\[
 \left|\langle Y\Phi_\epsilon u,\,
       \Phi_\epsilon h+[H,\Phi_\epsilon]u\rangle_{\rm dual}
       -\langle Yu,h\rangle_{\rm dual}\right|
 \le2^{-10}\frac{\epsilon^2 C}{N^2}\|u\|\|h\|
      +\frac{8}{3\sqrt2}\epsilon C\|u\|^2.
 \tag{15}
\]

This is the earlier ordered pairing identity with its graph payment replaced by (3). It does not presume that Y u belongs to unweighted L2.

As one analytic parameter calibration, epsilon_N=zeta_N N^-7 with 0<zeta_N<=1 gives a weighted Hamiltonian gate error O_B(zeta_N N^-11/2), a charge gate error O_B(zeta_N N^-25/4), and a two-radius norm loss O_B(zeta_N^2 N^-29/2). These are asymptotic operator estimates, not computed examples.

## Scope and next use

The bounds require actual total spectral support. They apply, for example, to a canonical coefficient with a known compact output energy filter, at that filter's upper endpoint. They must not be applied to a forced descendant solely because its parent is low energy. A high-energy component that is small only in norm may still have an unpaid weighted graph cost.

Applying Phi changes spectral support. Equation (12) is evaluated on the input spectral range and (14) retains the resulting source; the changed vector is not declared to remain in that range. Additional polar or spectral operations retain their separate domain and support requirements.

The result supplies a rank-explicit improvement in an actual source budget and complements the exponential fast-tail theorem. It does not bound the remaining good-channel hard current, control root-core mass, or exclude positive point eigenvalues in the shrinking mass window.

The proof is analytical, with no rank scan, matrix example, routine certificate, or independent audit commissioned in this batch.

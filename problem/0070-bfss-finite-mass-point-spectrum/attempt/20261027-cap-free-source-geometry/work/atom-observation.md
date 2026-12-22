# A faithful return observable and the order of the mass-window limit

## Status

This is an auxiliary exact reformulation and a finite-resolution obstruction. It does not determine the BFSS positive point spectrum. It introduces no hypothesis about a zero mode, finite position moment, a preferred eigenvector, a common Hilbert space across ranks, or a nonvanishing probe residue. The operator under investigation remains the canonical relative operator in the original problem.

The source snapshot is `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`, unit `research/bfss-finite-mass-point-spectrum`. Its [batch 100](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/output/batch-100.md) excludes one full family of geometric neighborhoods but leaves the point-spectrum existence question open. The accepted [primitive descent](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-point-mass-reduction.md) and [quadratic Ward source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/point-quadratic-ward-resonance.md) impose substantial actual-state constraints. The argument below uses only the prescribed self-adjoint realization and the spectral theorem, and is independent of those more specialized conclusions.

## A single faithful scalar observation at each rank

Put $D_N=9(N^2-1)$ and introduce the auxiliary harmonic oscillator

$$
G_N=\frac12(-\Delta+|x|^2)\otimes I_{F_N}
$$

on the same full coordinate and fermion space. It commutes with the gauge action and therefore restricts to the physical Hilbert space. Fix any $s>0$ and set

$$
\rho_N=\frac{e^{-sG_N}}{\operatorname{Tr}_{\mathcal H_N}e^{-sG_N}}.
$$

The denominator is positive and finite. Finiteness follows by restriction from the full oscillator trace,

$$
\operatorname{Tr}_{\mathcal H_N}e^{-sG_N}
\le 2^{8(N^2-1)}\left(2\sinh(s/2)\right)^{-D_N}.
$$

The operator $\rho_N$ is positive, trace class, and has zero kernel. It is only an observer; it is not a deformation or confinement of $h_N$. In particular $h_N$ itself is not replaced by $G_N$ or by a compressed Hamiltonian. The observation includes all physical Spin(9) types and both fermion parities.

Use the mass variable $A_N=2Nh_N$ and the probability measure

$$
\mu_N(B)=\operatorname{Tr}\bigl(\rho_N\mathbf1_B(A_N)\bigr).
$$

Then, for every real $a$,

$$
\boxed{\mu_N(\{a\})>0\quad\Longleftrightarrow\quad
\mathbf1_{\{a\}}(A_N)\ne0.}
\tag{1}
$$

Proof: if $\rho_N=\sum_jr_j|e_j\rangle\langle e_j|$, every $r_j$ is strictly positive and the $e_j$ form a basis. Thus $\operatorname{Tr}(\rho_NP)=\sum_jr_j\|Pe_j\|^2$ vanishes for an orthogonal projection $P$ exactly when $P=0$. This covers infinite-multiplicity atoms as well. No quantitative lower bound for the nonzero number in (1) is asserted.

## A monotone return formula that separates every exact atom

Fix $I=[a,b]\subset(0,\infty)$ and let $\nu_{N,I}=\mathbf1_I\mu_N$. Define

$$
R_{N,I}(t)=\operatorname{Tr}\bigl(\rho_Ne^{-itA_N}\mathbf1_I(A_N)\bigr)
=\int_Ie^{-itx}\,d\mu_N(x)
$$

and, for $\eta>0$,

$$
\mathcal D_{N,I}(\eta)
=\frac\eta2\int_{\mathbb R}e^{-\eta|t|}|R_{N,I}(t)|^2\,dt.
$$

All integrals are absolutely bounded by one. Fubini and the elementary Fourier transform of the exponential give the exact formula

$$
\boxed{
\mathcal D_{N,I}(\eta)
=\iint_{I\times I}\frac{\eta^2}{\eta^2+(x-y)^2}
\,d\mu_N(x)d\mu_N(y).
}
\tag{2}
$$

The integrand decreases pointwise as $\eta\downarrow0$, and its limit is the indicator of $x=y$. Consequently

$$
\boxed{
\mathfrak d_N(I):=\lim_{\eta\downarrow0}\mathcal D_{N,I}(\eta)
=\sum_{x\in I}\mu_N(\{x\})^2.
}
\tag{3}
$$

The countable sum is bounded by one. By (1), $\mathfrak d_N(I)>0$ precisely when the actual mass window contains positive point spectrum. This is independent of whether that point spectrum is embedded in a continuum, and requires no spectral density or limiting absorption theorem.

Thus the original affirmative question is equivalent to the following exact statement:

$$
\boxed{\text{There exist rational }0<a<b\text{ for which }
\mathfrak d_N([a,b])>0\text{ for infinitely many }N.}
\tag{4}
$$

There is deliberately no positive lower bound on $\mathfrak d_N$. The rational-window restriction follows by enclosing any positive finite accumulation value in the interior of one rational compact interval; the converse uses compactness of $[a,b]$.

In physical time, $e^{-itA_N}=e^{-i(2Nt)h_N}$. Resolving the mass variable on a scale $\eta$ therefore requires the ordinary Hamiltonian time scale $N/\eta$, up to the fixed factor two.

## An explicit continuous-measure bound

The same formula supplies a rigorous way to use a proved spectral concentration estimate. Suppose, for this fixed $N$ and $I$, that

$$
\sup_x\nu_{N,I}([x-r,x+r])\le C_Nr^\alpha
\quad(r>0),\qquad 0<\alpha\le1.
$$

Writing the kernel in (2) as the integral of its radial derivative gives

$$
\boxed{
\mathcal D_{N,I}(\eta)
\le \nu_{N,I}(\mathbb R)C_N\eta^\alpha
\Gamma(1+\alpha/2)\Gamma(1-\alpha/2).
}
\tag{5}
$$

Indeed, the inner integral in (2) is at most

$$
\int_0^\infty
\frac{2\eta^2r}{(\eta^2+r^2)^2}C_Nr^\alpha\,dr
=C_N\eta^\alpha\int_0^\infty\frac{u^{\alpha/2}}{(1+u)^2}\,du,
$$

and the last integral is the displayed beta integral. If $\nu_{N,I}$ has a density bounded by $L_N$, the sharper direct bound is

$$
\mathcal D_{N,I}(\eta)\le\pi L_N\eta\,\nu_{N,I}(\mathbb R).
$$

For exact absence at each rank, the constants $C_N$ or $L_N$ need not be uniform in rank. What must cover the intended mass window is the validity of the spectral estimate itself. Neither bound has been proved here for the BFSS operator; using the reduced resolvent with its atoms deleted would not supply it.

## Two sharp failures of taking the rank limit first

The following measures are diagnostic counterexamples, not BFSS models. They show what information is lost by a return or spectral scan without an independent atom-residue estimate.

First choose a smooth probability density $\nu$ on one fixed positive mass interval and a point $m$ in that interval. For any sequence $w_N\downarrow0$, define

$$
\mu_N=(1-w_N)\nu+w_N\delta_m.
$$

Every rank contains an exact mass atom at $m$, but (3) gives $\mathfrak d_N=w_N^2\to0$ and $\mu_N$ converges in total variation to the atomless measure $\nu$. The choice $w_N=e^{-N^2}$ defeats every fixed polynomial residue threshold. A positive limiting return is therefore a stronger, additional requirement than the parent spectral question.

Second, let $\mu_N$ be the uniform measure on $[m-\delta_N,m+\delta_N]$. Every $\mu_N$ is atomless. Nevertheless, if $\delta_N/\eta_N\to0$, equation (2) yields

$$
\mathcal D_N(\eta_N)
\ge\frac{\eta_N^2}{\eta_N^2+4\delta_N^2}\longrightarrow1.
\tag{6}
$$

Thus even a return tending to its maximal value along a rank-dependent finite observation time can be entirely continuous. The limits $\eta\downarrow0$ at fixed $N$ and $N\to\infty$ are not interchangeable without an additional uniform spectral estimate.

There is a quantitative finite-resolution version. Replace an atom $w\delta_m$ in any measure by an atomless measure $w\sigma$ supported in $[m-\delta,m+\delta]$. The two return functions obey

$$
\sup_{|t|\le T}|R_{\rm atom}(t)-R_{\rm cont}(t)|\le wT\delta.
\tag{7}
$$

For the scalar Stieltjes transforms $S(z)=\int(x-z)^{-1}d\mu(x)$,

$$
|S_{\rm atom}(x+i\eta)-S_{\rm cont}(x+i\eta)|
\le\frac{w\delta}{\eta^2}.
\tag{8}
$$

Both inequalities follow by the mean-value bound for their respective kernels. For any finite $T$, positive resolution $\eta$, and positive tolerance, an exact atom and an atomless peak can therefore be made indistinguishable at that tolerance. The atom weight can even be fixed; choosing the peak width sufficiently small suffices.

These measure examples are realized by nonnegative multiplication operators on cyclic spectral Hilbert spaces. Tensoring each with a 256-dimensional Clifford module and setting $Q_\alpha=\sqrt H\,\Gamma_\alpha$ gives exact sixteen-charge supersymmetry in both examples. Thus spectral positivity, the algebraic supersymmetry relation, and a qualitative fixed-rank positive point gap alone do not remove this information loss. This construction does not preserve the BFSS differential expression and is not a counterexample to any asserted BFSS theorem.

## Use in the continuing attempt

The faithful observer provides an exact residue-independent target for a distinct dynamical route. A useful next result would be an actual BFSS estimate of type (5), or a full localized resolvent estimate growing strictly slower than a pole throughout the shrinking energy window. A finite-time scan, weak convergence of mass spectral measures, or a vanishing rank-limit return does not provide that result. The geometric depletion theorem from source batch 100 remains complementary: atoms excluded from a family can still occupy its complement and give a nonzero value in (3).

# Full physical localization in an intrinsic SU(3) quantum tube

Date: 2026-10-28. Companion to [the smooth intrinsic block split](su3-intrinsic-block-projector.md). The estimates act on the original, undeformed, gauge-singlet SU(3) Hamiltonian, including its entire fermionic fiber. This is not a Born--Oppenheimer compression or a new eigenvalue certificate.

## 1. Pointwise input on a geometric cone

Retain the notation of the companion: R^2=q_1 is the largest position covariance eigenvalue, r=sum_{i>1}q_i, B is its trace-unit color eigenvector up to sign, and P is the canonical singleton color projector. Let

\[
\Omega=\{R>0,\ r<R^2/4,\ \operatorname{dist}(B,\mathcal O)<1/8\},
\quad Y_I=PX_I(1-P)+(1-P)X_IP,\quad d=|Y|.
\]

On this cone the new full-potential estimate and derivative bounds are

\[
V_B\ge\Phi+\frac9{32}R^2d^2,\qquad \Phi\ge0,
\quad |\nabla R|=1,\quad |\nabla d|\le10\text{ a.e.}
\tag{1}
\]

The [full Yukawa bound](charge-occupation-localization.md), equation (5), gives ||V_F||<=16sqrt(3)|X|. Since |X|^2=R^2+r<=5R^2/4, the actual matrix potential obeys

\[
\boxed{V_B I+V_F\ge
\left(\Phi+\frac9{32}R^2d^2-8\sqrt{15}R\right)I.}
\tag{2}
\]

This is a pointwise ambient-Clifford operator inequality, and hence applies to physical fields with every fast occupation and both fermion parities retained. No sign of a selected fermion expectation is assumed. Its derivation uses no angular eigenvalue, energy-window moment hypothesis or quantum exterior-threshold theorem.

## 2. Scalar IMS with the moving color split paid explicitly

Let K>0. Choose a smooth angle theta(t) that is zero for t<=1, pi/2 for t>=2 and has |theta'|<=2. Define

\[
\tau(X)=\frac{\sqrt R\,d(X)}K,\qquad
\chi_-(X)=\cos\theta(\tau),\quad
\chi_+(X)=\sin\theta(\tau).
\tag{3}
\]

Both cutoffs are smooth on Omega: near d=0 they are constant, so the nondifferentiability of |Y| at zero is harmless. They are invariant under constant SU(3) gauge transformations and ordinary Spin(9) rotations. They preserve gauge singlets, both parities, and every ordinary rotation isotypic subspace. They need not commute with the nonlocal superspin projector; no such statement is used.

On the transition 1<tau<2, (1) gives

\[
|\nabla\tau|\le\frac{10\sqrt R}{K}+\frac1R.
\]

Consequently the entire localization cost, including differentiation of the configuration-dependent block projector, is

\[
\boxed{
\frac12\bigl(|\nabla\chi_-|^2+|\nabla\chi_+|^2\bigr)
\le\frac{400R}{K^2}+\frac4{R^2}.
}
\tag{4}
\]

For the exact physical form q_3 and a smooth compactly supported physical field in Omega,

\[
\boxed{q_3[\psi]=q_3[\chi_-\psi]+q_3[\chi_+\psi]
-\frac12\int\bigl(|\nabla\chi_-|^2+|\nabla\chi_+|^2\bigr)|\psi|^2.}
\tag{5}
\]

For a direct proof expand the original kinetic term -Delta/2, use chi_-^2+chi_+^2=1 and sum the cross terms. Both scalar and matrix multiplication potentials commute with the cutoffs, so neither is approximated. Alternatively the exact charge commutator has principal-symbol square |grad chi|^2/2 and gives the same form identity. The standard vector-bundle version is recorded in Klein--Rosenberger, [The tunneling effect for Schrödinger operators on a vector bundle, equation (2.3)](https://doi.org/10.1007/s13324-021-00485-5); only the localization identity, not that paper's well hypotheses or spectral conclusion, is relevant here.

On a compact radial shell the Yukawa multiplier is bounded. Thus the physical form controls the local H1 norm, and approximation extends (5) to the closed physical form domain with the indicated support. No difference of divergent bosonic and fermionic integrals is taken. We keep the original ambient Lebesgue measure and do not perform a nonlinear coordinate change. There is therefore no missing gauge-slice density term hidden in (5).

## 3. An actual exterior-tube energy bound

On the support of chi_+, d>=K/sqrt(R). Equation (2) therefore proves

\[
\boxed{
q_3[\chi_+\psi]\ge\frac12\|\nabla(\chi_+\psi)\|^2
+c_K\int R|\chi_+\psi|^2,
\quad c_K=\frac9{32}K^2-8\sqrt{15}.
}
\tag{6}
\]

In particular K>=16 implies c_K>=5K^2/32>0. This is a full physical estimate, not just a free-Cartan or diagonal-fast estimate. The scalar Phi could also be retained on the right; dropping it weakens the result.

The exponent in (3) is the natural oscillator thickness R^(-1/2): the true quartic defect has strength R^2d^2, while the full possible negative fermion energy is only of order R. The geometric projector derivative contributes the explicitly bounded IMS error, not an uncontrolled singularity from an internal near-degeneracy. At larger K the IMS term is O(R/K^2), whereas the exterior positive coefficient is O(K^2R).

For a normalized physical form vector supported in Omega and in R_0<=R<=2R_0, with q_3[psi]<=E, nonnegativity of the original physical form gives q_3[chi_-psi]>=0. Combining (4)--(6), for K>=16,

\[
\boxed{
\int_{d\ge2K/\sqrt R}|\psi|^2
\le\frac{E/R_0+800/K^2+4/R_0^3}{c_K}.
}
\tag{7}
\]

The left side is bounded by ||chi_+psi||^2, and (6) uses R>=R_0. No eigenvalue equation is needed. Thus when E=o(R_0), the shell probability outside a sufficiently wide fixed multiple of the natural tube is uniformly small; the asymptotic right side is at most 5120/K^4. The order of these limits matters: K is fixed first, then the scale limit is taken, and K can subsequently be enlarged.

Equation (7) is an absolute-energy estimate. It does not subtract the energy of an excited SU(2) child. In a high-angular binding problem with E much larger than R_0, it need not be small at fixed K. It must not be presented as the missing energy-shifted adiabatic gap.

## 4. Entering the cone also has a controlled full kinetic cost

The support restriction in (7) is not free. Here is an explicit ordinary-symmetry-preserving partition that pays it and gives a version for arbitrary physical states in a radial shell.

On the region of simple top covariance eigenvalue set

\[
a(X)=r/R^2=|X|^2/R^2-1,\qquad
b(X)=\operatorname{dist}(B,\mathcal O)^2
=2-\sqrt6\|B\|_{\rm op}.
\]

Choose smooth nondecreasing angle functions f and g with

\[
\begin{array}{lll}
f(a)=0&\text{for }a\le5/32,&f(a)=\pi/2\text{ for }a\ge1/4,\quad |f'|\le64/3,\\
g(b)=0&\text{for }b\le3/256,&g(b)=\pi/2\text{ for }b\ge1/64,\quad |g'|\le512.
\end{array}
\tag{8}
\]

The functions can be chosen flat at their constant endpoints. Put

\[
\xi_0=\cos f\cos g,\qquad
\xi_1=\sin f,\qquad
\xi_2=\cos f\sin g.
\tag{9}
\]

Their squared sum is one. For a>=1/4 set xi_1=1 and xi_0=xi_2=0, so a possibly multiple top covariance eigenvalue outside this cone is never differentiated. The absolute color eigenvalue can fail to be simple only away from the small-b support; g is already constant there. These definitions consequently extend smoothly on the punctured configuration space. The origin is excluded here by the radial shell and has no role in the estimate.

The good cutoff xi_0 is supported in the closure of Omega and is one on the inner cone

\[
\Omega_{\rm in}=\{a\le5/32,\ b\le3/256,\ R>0\}.
\tag{10}
\]

In particular all classical near-threshold configurations covered by (13) of the companion lie in this inner cone. This inclusion is a classical statement only; no quantum state is assumed to satisfy it pointwise.

On the transition supports one has

\[
|\nabla a|\le(\sqrt5+5/2)/R<5/R,\qquad
|\nabla b|\le8\sqrt6/(3R)<7/R.
\]

The first bound differentiates |X|^2/R^2 using |grad R|=1. The second follows from the simple eigenvalue derivative and the companion's bound on DB; the eigenvalue crossing inside the two-dimensional block is irrelevant. The exact spherical-coordinate identity for (9) gives

\[
\sum_{j=0}^2|\nabla\xi_j|^2
=|\nabla f|^2+\cos^2 f\,|\nabla g|^2.
\]

Thus the shape-localization cost obeys the explicit bound

\[
\boxed{\frac12\sum_{j=0}^2|\nabla\xi_j|^2
\le\frac{2^{23}}{R^2}.}
\tag{11}
\]

The constant is deliberately coarse: half of (320/3)^2+3584^2 is smaller than 2^23. All three cutoffs are invariant under gauge and ordinary spatial rotations and therefore preserve the full physical Hilbert space. Their IMS identity has the same original coefficient 1/2 as (5).

For an arbitrary normalized physical form vector supported only in the shell R_0<=R<=2R_0 and satisfying q_3[psi]<=E, the other two localized forms are nonnegative. Hence

\[
q_3[\xi_0\psi]\le E+2^{23}/R_0^2.
\]

Apply the tube partition to xi_0 psi, with its norm at most one. The result is the support-free-in-angle version of (7):

\[
\boxed{
\int_{\Omega_{\rm in}\cap\{d\ge2K/\sqrt R\}}|\psi|^2
\le\frac{E/R_0+800/K^2+(2^{23}+4)/R_0^3}{c_K},
\qquad K\ge16.
}
\tag{12}
\]

This includes the cost of entering the cone, not only the cost after assuming a favorable shape. It does not control the probability in the other two shape regions. Any future all-configuration argument must address them separately rather than silently omitting them.

## 5. What has and has not been eliminated

The old dominant-color identity was classical and pointwise. Equations (2)--(12) turn it into an explicit full quantum tube localization with all 72 coordinate derivatives, all 128 Majoranas, the original matrix potential and the physical gauge constraint kept. The companion separately bounds the geometric color connection and its curvature at orders R^(-1) and R^(-2). Neither construction uses an internal SU(2) spectral gap or diagonalizes its possibly degenerate block.

The exterior-tube bound is not an estimate on the orthogonal complement of an interacting fast-ground-state projection. A position-support cutoff and a fast spectral projection are different operators. Accordingly (6) is not substituted for the complementary inverse in a Feshbach map. Virtual excitations, the normalized fast line, actual slow-fast derivative coupling and the energy-shifted comparison with an excited child remain to be controlled before deciding the binding sign.

The localization uses scalar invariant multipliers, so it preserves ordinary Spin(9) type, not necessarily the energy-dependent superspin decomposition. A gauge-fixed coordinate description would additionally require its exact metric and measure; the ambient-coordinate proof avoids rather than asserts those missing formulas.

No new eigenvalue, eigenvalue-free physical interval, all-rank spectral conclusion or completed Born--Oppenheimer effective Hamiltonian is asserted. The new contribution is a quantitative removal of the moving-color derivative obstruction for this intrinsic cone and a true quantum control of its large off-block region. There is no numerical example, new diagonalization, independent audit or machine verification in this continuation. Only the new algebra and derivative allocations were checked internally.

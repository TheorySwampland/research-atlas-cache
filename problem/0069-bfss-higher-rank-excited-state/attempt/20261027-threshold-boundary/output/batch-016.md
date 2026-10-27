# Batch 016: an evaluated compact-core trial and an all-color obstruction

Date: 2026-10-28. Continue the existing attempt after batch 015, published at `f2b037e6f26491be99ae112e5ee0ff2c10e00bcd`. The initial current-main snapshot was `4b924fac5da773c8acbb316e1d97616898276211`. Source BFSS main was rechecked and remains `104716666422a5bb310d009b335baf713fea58a5`. All publication changes are confined to this attempt.

**The original all-rank positive point-spectrum assertion remains unresolved. No new positive SU(3) eigenvalue or actual exclusion interval is obtained.** Unlike another unevaluated detection criterion, this batch constructs a nonzero full quantum trial family, evaluates its leading energy, and determines precisely why the resulting compact core still fails the binding comparison.

## 1. A structural identity for the entire SU(3) quartic potential

The [new color-geometry proof](../work/su3-quartic-core-geometry.md) derives, for all physical bosonic configurations,

\[
\boxed{V_B(X)=\frac{s^2}{4}-\frac12\operatorname{Tr}G^2+
\frac32\operatorname{Tr}\left(S-\frac s3I_3\right)^2,\quad
s=\sum_I\operatorname{Tr}X_I^2,\quad G_{IJ}=\operatorname{Tr}X_IX_J,\quad S=\sum_I X_I^2.}
\]

The equality follows from polarizing the traceless 3 by 3 Cayley--Hamilton identity. It retains all colors and separates spatial covariance from a nonnegative color covariance defect.

For **every** trace-orthonormal four-frame in su(3), it yields the sharp total bracket bound

\[
\sum_{i<j}\|[B_i,B_j]\|^2\ge4.
\]

Equality is attained by the Hermitian clock/shift quadratures spanning two orthogonal Cartan subalgebras. Their joint commutant is scalar, so the minimizing color shape is irreducible, not the escaping SU(2)+1 block.

After minimizing the exact full-angular-momentum kinetic constraint, the best isotropic position-rank-four core with angular weights (J,J,J,J) has energy

\[
\boxed{E_{\mathrm{iso},4}=3\,2^{1/3}J^{4/3}.}
\]

This lower bound covers every isotropic rank-four color shape, not just one rotator ansatz. Its sharp breakup comparator is \(9\,2^{-4/3}J^{4/3}\); the ratio is \(2^{5/3}/3>1\).

The argument also excludes an entire neighborhood. If q_i are the four nonzero position covariance eigenvalues and
\(v=\sum_i(q_i-\sum_jq_j/4)^2/(\sum_iq_i)^2\),
then every classical rank-four candidate below the equal-four-angular breakup threshold must satisfy

\[
\boxed{v>5/128.}
\]

This is a necessary shape condition, not a quantum absence statement or a bound for higher position rank.

## 2. All angular anisotropy of the new two-Cartan family is solved

For sorted complete angular weights a>=b>=c>=d>0, the same color family has an exact finite-radius minimum, including every weight assignment and all four radii:

\[
\boxed{E_{\mathrm{CC}}(a,b,c,d)=\frac32[(a+b)(c+d)]^{2/3}
\ge\frac{2^{5/3}}3F(b,c,d).}
\]

Here F is the full classical SU(2) constrained minimum from the source. The constant is sharp at a=b=c=d. Angular anisotropy cannot turn this family into a successful binding trial. This extends the explored compact color geometry beyond the source's principal embedding and mixed-root/Cartan family, rather than rerunning them.

## 3. The sharp compact coefficient is attained by actual quantum trials

The [quantum construction](../work/su3-four-plane-quantum-trial.md) uses the gauge-invariant harmonic highest polynomial

\[
P(X)=\det[\operatorname{Tr}(Z_iZ_j)]_{i,j=1}^4,\qquad Z_i=X_{2i-1}+iX_{2i}.
\]

For J=2k, multiply P^k by a radial Gaussian and the explicit rotation/gauge-invariant angular envelope \(\exp[-\sqrt k\,\operatorname{Tr}(S/r^2-I_3/3)^2]\). Tensor with a genuine gauge-invariant vector in the full fermion fiber. The result is nonzero and in the original physical charge-form domain; no unknown spectral state or nonlocal superspin projection is used.

The proof identifies the maximum locus of |P| on the sphere and bounds the angular normalization from below. It establishes concentration at isotropic rank-four covariance with vanishing color defect. Harmonic integration by parts computes the full kinetic form, retaining the angular-envelope derivative. The complete Yukawa expectation vanishes by position parity, not by removing fermion couplings from H. Consequently

\[
\boxed{q_3[\Psi_J]=3\,2^{1/3}J^{4/3}(1+o(1)).}
\]

The bosonic orbit is one exact ordinary Spin(9) representation. Tensoring the fixed fermion orbit gives only labels rho=J(1,1,1,1)+O(1). The full form compression on this trial space is scalar, so **every nonzero ordinary-label component has the same energy**, despite the fermionic vacuum not being a rotation singlet.

Using the source's sharp full-operator ordinary-sector threshold asymptotic, every such component has trial/threshold ratio tending to \(2^{5/3}/3\), approximately 1.0583. Thus the failure persists even against the true leading threshold, not merely against the weaker explicit lower number from batch 015. This comparison inherits the source exterior/semiclassical theorem; the trial construction itself does not depend on that theorem.

## Research decision and evidence boundary

This batch evaluates both sides of a concrete leading comparison and obtains a structural explanation for its failure. The sharp all-color identity prevents repairing the isotropic rank-four core by changing only its color frame. The complete two-Cartan optimization prevents repairing that family by changing only its angular weights. Future compact-core work must leave this excluded geometry, for example through strongly anisotropic covariance or higher position rank; subleading binding near an escape-degenerate classical minimum is a different possibility. None is claimed successful here.

A limited classical variational search was used to locate a promising color structure; the published inequalities and quantum asymptotic are analytic proofs and do not use its floating-point values. No toy spectral model, new quantum diagonalization, independent audit, or numerical eigenstate certificate was added. Necessary internal checks concerned the physical kinetic/quartic factors, full angular constraint, harmonic cross term, actual gauge invariance, ordinary-versus-superspin distinction, and the fermionic parity expectation.

The source's prior bounds and reports are preserved. Provenance is recorded in [source-batch-016.json](../input/source-batch-016.json). Publication is through a leased main update, without a new temporary branch. No remote branch deletion occurred; the earlier cleanup inventory remains pending.

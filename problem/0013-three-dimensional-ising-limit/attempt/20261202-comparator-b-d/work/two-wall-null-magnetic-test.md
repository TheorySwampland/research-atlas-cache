# A smooth magnetic test after the two same-side nulls

The [two-boundary marginal score](checkerboard-exterior-filter.md)
has the same buffered readouts as the original lattice score. Its
one-sided changes can nevertheless give a false amplitude when
compared with a relative translation. Here is an exact subtraction
and a finite smooth magnetic test for the remaining interaction.

## Project out changes of either boundary marginal

Work in a finite reflection-symmetric cylinder with the two walls
identified by reflection. Identify their spin configurations as
\(A,B\), with exchangeable joint law \(p(a,b)\), common marginal
\(\pi\), and reversible conditional kernel
\(T f(a)=\mathbb E[f(B)\mid A=a]\). The finite graph has positive
weight at every spin configuration. For an antisymmetric score
\(Z(A,B)\) set \(z=\mathbb E[Z\mid A]\). On centered functions solve
\[
          (I-T)f=z,\qquad Z_{\rm int}=Z-f(A)+f(B).             \tag{1}
\]
The kernel is irreducible, so the inverse on constants' complement
exists. Both conditional means of \(Z_{\rm int}\) are zero.
For one-sided differences the energy identity is
\[
 \|f(A)-f(B)\|_2^2=2\langle f,(I-T)f\rangle_\pi.
\]
Orthogonality to all such differences characterizes the two-null
subspace among antisymmetric functions. The exact removed variance
is therefore \(2\langle z,(I-T)^{-1}z\rangle_\pi\). A small
unweighted norm of \(z\) is not sufficient when \(T\) has an
almost invariant mode.

For the [native diagonal sheet](diagonal-shear-area-variance.md)
write \(S=F_+-\theta F_+\) and let \(\eta\) be the middle
plane spins. Conditional on \(\eta\) the halves are independent
reflected copies. For \(u_\eta(a)=\mathbb E[F_+\mid\eta,A=a]\)
one has exactly
\[
 Z_*(A,B)=\mathbb E[u_\eta(A)-u_\eta(B)\mid A,B].
\]
Modulo one-sided differences its interaction is the
antisymmetrization of the posterior increment
\(\mathbb E[u_\eta(A)\mid A,B]-\mathbb E[u_\eta(A)\mid A]\).
One can replace \(u_\eta(a)\) by \(u_\eta(a)-v(\eta)\) for
any \(v\), since the pure middle-plane term cancels.
Writing \(\Pi_{\rm int}\) for (1) yields
\[
 \|(Z_*)_{\rm int}\|_2
 \le 2\inf_v
 \left\|\mathbb E[u_\eta(A)-v(\eta)\mid A,B]
            -\mathbb E[u_\eta(A)-v(\eta)\mid A]\right\|_2.     \tag{2}
\]
This is an original-weight bound, not a replacement by two
independent boundary laws. Estimating it when the walls are
macroscopically separated remains open.

## Test the interaction with a derivative of the same magnetic source

Let \(U\) be the unitary tangential lattice translation on the
wall configurations of the original cylinder, with periodic
tangential directions. It commutes with \(T\).
For physical mesh \(a\), put \(D=(U-U^{-1})/(2a)\). It is
skew-adjoint on \(L^2(\pi)\). The two endpoint shifts are the
laws obtained by translating only the \(B\) side by one step in
either direction; their centered response is the difference of
the two expectations divided by \(2a\). Fix the orientation so
that on a product it is
\[
       {\mathcal R}(f(A)g(B))=\langle f,T Dg\rangle_\pi.      \tag{3}
\]
Changing the orientation just changes the sign of all responses.
The two endpoint laws have the same individual boundary marginals.
Thus their density-difference score \(Z_{\rm end}\) has both
conditional means zero exactly, and is antisymmetric by reflection.

Start with a fixed smooth magnetic probe \(F\) supported beyond
one wall, with a fixed positive buffer. Use the reflected probe
on the other side. Its conditional prediction on its own
wall is \(f\). For \(G=DF\) realized by taking the centered
physical translation difference of the same magnetic probe,
the prediction is \(g=Df\), by tangential translation invariance
of the conditional law. The two sources remain on their original
sides. Fixed smooth profiles and their difference quotients
have uniformly bounded amplitudes in the original magnetic
normalization. When replacing the actual bulk products by wall
predictions, exact exterior conditional independence given the
two walls applies because the two exterior components are
separated by the collar.

Use the antisymmetric product
\(Y=f(A)g(B)-g(A)f(B)\); it is the boundary prediction of the
literal antisymmetric two-probe magnetic product. Its individual
conditional means need not vanish. Define
\(Y_{\rm int}=\Pi_{\rm int}Y\) by the same Poisson subtraction
(1). The subtraction is invisible to the physical endpoint,
and \(\|Y_{\rm int}\|_2\le\|Y\|_2\), which is bounded by the
original fourth moments of the two bulk probes. Equations (1)
and (3) now give the exact identity
\[
 \langle Z_{\rm end}, Y_{\rm int}\rangle
   = \langle f,TDg\rangle_\pi-\langle g,TDf\rangle_\pi
   = -2\langle g,Tg\rangle_\pi
   = -2\,\mathbb E[G_+ G_-].                                 \tag{4}
\]
The last probes are the reflected magnetic difference
quotients, and their cross covariance is in the original
stationary geometry. No transfer eigenvector is needed.

The earlier [equal-target Gaussian test](flat-shear-identical-ward-test.md)
used the same tangential derivative at the comparator level.
Here (4) holds in the exact finite shift law after subtracting both
wall-marginal effects. For example, on a nonzero rotationally invariant SQ covariance
with positive Yukawa spectral measure, a compact separable
probe with a nonnegative temporal profile supported strictly
on its side has nonzero reflected covariance after a
tangential derivative. For each mass \(m\) the reflected norm
integrand is
\[
  \frac{|p_e|^2}{2\sqrt{|p|^2+m^2}}\,
  |\widehat F_{\rm tan}(p)|^2\,
  \left|\int_{0}^{\infty}F_{\rm nor}(t)
         e^{-t\sqrt{|p|^2+m^2}}dt\right|^2
\]
in tangential momentum; the integral is positive for a
nonzero such profile. A contact covariance contributes
nothing across the buffer. The finite score projection itself
does not need to converge to use (4): the endpoint benchmark
is just the finite separated two-point quantity and can be
passed through moment convergence of the actual probes.
Likewise, the required native response can be evaluated as
\(\langle (Z_*)_{\rm int},Y\rangle
 =\langle (Z_*)_{\rm int},Y_{\rm int}\rangle\), since the
native score, not the original bulk test, can be projected first.

Thus (4) gives a concrete signed target after both marginal
nulls in the flat geometry. Estimate the original sheet
interaction against the same magnetic test, or rule out a
matching normalization using (2). The compact closed Ward
identity and the actual value of this native interaction
remain open. The finite projection and posterior reduction
were checked from an independent follow-up calculation;
(4) is a smooth-source extension of the matched-eigenmode
test. For the original shift comparison see
[the transfer endpoint calculation](flat-shear-transfer-current.md).

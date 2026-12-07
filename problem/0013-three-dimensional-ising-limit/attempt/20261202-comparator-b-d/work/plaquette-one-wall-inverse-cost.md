# Inverse-form cost of removing the two wall marginals

The [two-wall Ward test](two-wall-null-magnetic-test.md) uses
the inverse of \(I-T\) to discard one-sided boundary changes.
A small ordinary marginal defect would not control this cost
if the boundary kernel had eigenvalues near one. For an actual
coordinate plaquette layer in the original stationary cylinder
there is a uniform estimate on the inverse form, without a
spectral-gap assumption. It concerns the part removed from the
native score, not the two-wall interaction that must pay the Ward
target.

## The actual one-step wall profile

Use the stationary Ising cylinder at \(\beta_c\), with finite
periodic tangential directions and infinite axis time. Denote
the spin configurations of successive coordinate slices by
\(\xi_j\). The slice kernel \(P\) is the reversible Markov
kernel obtained by the Perron transform of the ordinary transfer
matrix, as in the
[original shift calculation](flat-shear-transfer-current.md).
It is a positive self-adjoint contraction: before the
transform the interslice matrix is a tensor product of the
two-spin matrix with entries \(e^{\beta_c st}\) and is
positive definite; the half in-slice weights are diagonal on
each side. Write \(\pi\) for the one-slice marginal.

Let \(X_j(f)\) be the actual compact-tangential plaquette contrast
between slices \(j,j+1\), with real tangential profile \(f\).
Its swap of the two slice spin arguments is its negative. Define
\[
 u_f(\xi_0)=\mathbb E[X_0(f)\mid\xi_0],\qquad
       \mathbb E[X_0(f)\mid\xi_1]=-u_f(\xi_1).
\]
Reversibility gives the second equality. For \(h\ge1\), the
stationary Markov property gives the exact separated-layer form
\[
        \operatorname{Cov}(X_0(f),X_h(f))
                 =-\langle u_f,P^{h-1}u_f\rangle_\pi .
                                                               \tag{1}
\]
No new model is substituted for the original shifted cylinder.

The raw sheet variance is at most \(C\|f\|_{\ell^2}^2\),
uniformly in the transverse size. One can see this directly
on finite periodic boxes of even axis length before taking
that length to infinity. Decorate the two opposite bond
midplanes to condition on independent identical halves, as
in the [bond-plane estimate](compact-exterior-variance-loss.md).
For the one-spin oscillation envelopes, the sum over the
tangential torus selects zero tangential momentum in the
periodic infrared bound; the numerator
\(1-\cos(h k_i)\) of the reflected diagonal kernels cancels
the infrared singularity. The remaining normalized
one-dimensional momentum sum is uniformly bounded for each
fixed microscopic displacement \(h\). Cross terms use
Cauchy–Schwarz; the finite torus zero mode cancels. This is the
periodic version of the reflected kernel estimate, not a
finite critical mass estimate.

Since \(P\ge0\), all terms on the right of (1) have the same
sign. Apply positivity of the variance of \(N\) repeated
sheets divided by \(N\), then let \(N\to\infty\). It follows
on the actual cylinder that
\[
   2\big\|(I-P)^{-1/2}u_f\big\|^2_\pi
         \le \operatorname{Var}(X_0(f))
         \le C\|f\|_{\ell^2}^2.                             \tag{2}
\]
The inverse on the centered subspace is harmless at finite
width, and the bound is uniform without using its spectral gap.

## A single sheet

Place the two walls at slices \(-H\) and \(1+H\). Their
joint conditional kernel is \(T=P^{2H+1}\). The one-wall
conditional mean of the original score is \(z=P^H u_f\).
If \(Z_*\) is its prediction on both walls and \(Z_{\rm int}\)
is the simultaneous-null projection, then
\[
 \|Z_*-Z_{\rm int}\|_2^2
     = 2\langle z,(I-P^{2H+1})^{-1}z\rangle_\pi
     \le \frac{\operatorname{Var}(X_0(f))}{2H+1}
     \le \frac{C}{2H+1}\|f\|_{\ell^2}^2.                    \tag{3}
\]
The middle inequality uses (2) and, for \(0\le\lambda<1\),
\((1-\lambda)\lambda^{2H}/(1-\lambda^{2H+1})
 =\lambda^{2H}/\sum_{j=0}^{2H}\lambda^j\le1/(2H+1)\).
Thus even the inverse norm needed to remove the almost
invariant one-wall modes gains a power of the buffer.

## A stack of varying profiles

Put the score on \(L\) consecutive bond sheets and the walls
\(H\) steps from its first and last slices. For reflection-odd
total scores, e.g. \(f_j=f_{L-1-j}\) with
\(S=\sum_{j=0}^{L-1}X_j(f_j)\), the wall distance is
\(N=2H+L\) and \(z=\sum_{j=0}^{L-1}P^{H+j}u_{f_j}\).
The linear map \(f\mapsto (I-P)^{-1/2}u_f\) is bounded by
(2). Dualize the inverse-form norm of this sum, apply
Cauchy–Schwarz in \(j\), and use the spectral estimate
\[
 \frac{(1-\lambda)\lambda^{2H}
                  \sum_{j=0}^{L-1}\lambda^{2j}}
      {1-\lambda^{2H+L}}
 \le \frac{\sum_{j=0}^{L-1}\lambda^{2H+j}}
           {\sum_{j=0}^{2H+L-1}\lambda^j}
 \le \frac{L}{2H+L}.
\]
The last fraction compares the mean of the last \(L\) terms
of a decreasing sequence to the overall mean. Thus
\[
      \|Z_*-Z_{\rm int}\|_2^2
         \le C\frac{L}{2H+L}\sum_{j=0}^{L-1}\|f_j\|_{\ell^2}^2.
                                                               \tag{4}
\]
All weights here are those of the real plaquette score.

Equations (3)–(4) control a specific nuisance of the flat
test without requiring an estimate of the near-one gap,
even uniformly in cylinder width. They do **not** bound
the remaining interaction by the one-wall covariance:
conditioning on both walls can bring new dependence about
the middle spins. In particular this is not a bound for the
full compact return geometry, a lower bound for the signed
native interaction, or a proof of Ward. The next test is of
the interaction alone against the smooth magnetic wedge
with the fixed physical endpoint value.

# All-strength sign of the reflected cross-precision excess

The [cubic excess](closed-collar-weak-seam-cubic.md) has a definite sign not only at the decoupled endpoint. For equal reflected slabs and any nonnegative matched seam couplings, the off-diagonal block, with the reflection used to identify the two coordinate spaces, satisfies
\[
 -K^{UL}_t \succeq tB
\]
in quadratic-form order on arbitrary signed tests. There is an exact positive residual formula for the excess. This is a statement about the unshifted reflected seam; the tangential shear inserts its separate odd Fourier multiplier.

## Common Gaussian boundary field

Let \(\mu\) be the isolated zero-field law of one finite slab. The joint law of \(s,z\) has density proportional to \(\exp(s^{\mathsf T}LL^{\mathsf T}z)\) relative to \(\mu\otimes\mu\), where \(L\) embeds independent port fields with strengths \(\sqrt{t\lambda_i}\) and \(LL^{\mathsf T}=tB\). Introducing a standard Gaussian port vector \(y\) gives the equivalent joint density proportional to
\[
 e^{-|y|^2/2} e^{(s+z)^{\mathsf T}Ly}\,d\mu(s)d\mu(z)\,dy.
\]
The two diagonal self-energies from integrating \(y\) are constant because \(\sigma_i^2=1\) and the contact is a matching. Conditional on \(y\), the slabs are independent and share the same one-slab law in field \(Ly\). Write \(m(y)=\mathbb E[s\mid y]\), \(C(y)=\operatorname{Cov}(s\mid y)\), \(S=\mathbb E C(y)\), and \(D=\operatorname{Cov}(m(y))\). The spin covariance has diagonal blocks \(S+D\) and cross block \(D\); in even and odd coordinates it has blocks \(S+2D\) and \(S\), respectively. Both are positive definite by finite energy of the joint Ising law. Hence
\[
 -K^{UL}_t=\tfrac12[S^{-1}-(S+2D)^{-1}].
\]

## Project out the boundary score

The density of \(y\) is proportional to \(e^{-|y|^2/2}Z(Ly)^2\). Its score is \(b(y)=-y+2L^{\mathsf T}m(y)\), and \(\nabla_y m=C(y)L\). Integration by parts in \(y\) therefore gives
\[
 I:=\mathbb E[b b^{\mathsf T}]=I_{\rm ports}-2L^{\mathsf T}SL,\qquad
 \operatorname{Cov}(m,b)=-SL.
\]
The score has mean zero, the Gaussian tails justify integration by parts, and \(I\) is positive definite. If \(a\cdot b\) vanished for a nonzero \(a\), the term \(-a\cdot y\) would be unbounded along \(a\) while \(m(y)\) is bounded. Define the exact covariance residual
\[
 Q=\operatorname{Cov}(m+SL I^{-1}b)
   =D-SL I^{-1}L^{\mathsf T}S\succeq0,\qquad
 M=S+2SL I^{-1}L^{\mathsf T}S .
\]
Woodbury gives \(M^{-1}=S^{-1}-2LL^{\mathsf T}\). Thus the connected cross-precision excess is
\[
 -K^{UL}_t-tB
 =\tfrac12[M^{-1}-(M+2Q)^{-1}]
 =M^{-1} Q^{1/2}(I_{\rm slab}+2Q^{1/2}M^{-1}Q^{1/2})^{-1}Q^{1/2}M^{-1}.
\]
The bound holds at the full seam, with no Taylor remainder and no requirement that the Gaussian marginal be pointwise log concave. The norm of the excess is bounded uniformly on bounded-degree physical slabs with bounded couplings: the odd covariance \(S\) is bounded below by the raw two-slab finite-energy coloring estimate, and the excess is at most \(M^{-1}/2\preceq S^{-1}/2\).

## Which readouts can be null?

For an isolated slab let \(P\) be its ports with strictly positive seam strength. A vector \(f\) lies in \(\ker Q\) exactly when
\[
 \mathbb E_{\mu}[\,f\cdot s\mid s_P\,]=0 .
\]
In fact if \(f^{\mathsf T}Qf=0\), continuity and symmetry give \(f\cdot m(y)=-a\cdot b(y)\) for every \(y\), with \(a=I^{-1}L^{\mathsf T}Sf\); boundedness of \(m\) forces \(a=0\), so \(f\cdot m(y)=0\). In the field numerator each port configuration has a distinct exponential \(e^{s_P^{\mathsf T}L_P y}\); their linear independence gives the displayed conditional-mean criterion. Conversely if the conditional means vanish then \(f\cdot m(y)=0\), hence its covariance with \(b\) is zero and \(f^{\mathsf T}Qf=0\). The precision-excess kernel is \(M(\ker Q)\), not directly \(\ker Q\).

The residual is computed entirely from a one-slab magnetic response to a common boundary field and removes exactly its linear score prediction. This gives a signed comparison at every strength in the identical reflected geometry. It provides no uniform spatial localization of \(M^{-1}Q^{1/2}\); positivity alone neither pays the Euclidean rim nor identifies the full-strength response with a local lattice stress insertion. A next test is whether the residual can be approximated by a strip near the seam in the buffered magnetic norm, while controlling the same error at all tangential momenta of order \(R^{-1}\).

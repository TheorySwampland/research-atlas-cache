# Mixed crossing as a central identity-pairing factorization

## Result

The \(\sigma,\epsilon\) mixed crossing equation contains a more direct
analogue of the tensor paper's central full-contraction identity than
the identical-scalar crossing equation. In the \((\sigma\sigma)
|(\epsilon\epsilon)\) OPE channel, the identity exchange is nonzero.
In the crossed \((\sigma\epsilon)|(\sigma\epsilon)\) channel, it is
exactly absent because \(\langle\sigma\epsilon\rangle=0\). After applying
arbitrary finite external descendant probes, the identity term becomes
the tensor product of the two external Shapovalov pairings:
\[
C_{\rm id}=S_\sigma\otimes S_\epsilon.
\]
Crossing therefore writes this known central pairing as the difference
between an odd-channel positive factorization and the mixed off-diagonal
block of the even-channel positive factorization.

On the \(\sigma\) trace ideal, \(S_\sigma\) is small but nondegenerate
for \(\Delta_\sigma>1/2\):
\[
S_{\sigma,\mathcal N,N}(\tfrac12+\varepsilon)
=\varepsilon S_{\sigma,\mathcal N,N}^{(1)}
+O(\varepsilon^2)
\]
at every fixed descendant cutoff. This gives a finite-dimensional,
well-conditioned-after-rescaling central tensor to which the
tensor-paper two-cut/rank argument could be applied.

The remaining issue is quantitative rather than algebraic: the two
OPE factorizations are infinite. A finite-rank conclusion requires
crossing-compatible energy cutoffs and a tail error smaller than the
least singular value of \(S_\sigma\otimes S_\epsilon\), which is
\(O(\varepsilon)\). No such Ising tail certificate has yet been built.

## Exact mixed identity-pairing equation

Normalize
\[
\langle\sigma(x)\sigma(0)\rangle=|x|^{-2\Delta_\sigma},
\qquad
\langle\epsilon(x)\epsilon(0)\rangle=|x|^{-2\Delta_\epsilon},
\qquad
\langle\sigma(x)\epsilon(0)\rangle=0.
\]
In the reduced-correlator convention used in the preceding crossing
notes, the exact permutation is
\[
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u,v)
=u^{(\Delta_\sigma+\Delta_\epsilon)/2}
\mathcal G_{\sigma\epsilon\sigma\epsilon}(u^{-1},v/u).
\]
The two OPE decompositions are
\[
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u,v)
=1+\sum_{\mathcal O^+\ne\mathbf1}
\lambda_{\sigma\sigma\mathcal O}
\lambda_{\epsilon\epsilon\mathcal O}
g_{\Delta,\ell}^{0,0}(u,v),
\tag{1}
\]
and
\[
\mathcal G_{\sigma\epsilon\sigma\epsilon}(u,v)
=\sum_{\mathcal O^-}
\lambda_{\sigma\epsilon\mathcal O}^{\,2}
g_{\Delta,\ell}^{\delta,-\delta}(u,v),
\qquad
\delta=\Delta_\sigma-\Delta_\epsilon.
\tag{2}
\]
There is no identity in (2): its coefficient would be
\(\langle\sigma\epsilon\rangle^2=0\). Combining (1)–(2),
\[
\boxed{
1+\mathcal F_{\rm even}^{\rm nonid}
=\mathcal F_{\rm odd}.
}
\tag{3}
\]
The even nonidentity coefficient is signed, but it is the off-diagonal
entry of the positive OPE matrix
\[
M_{\mathcal O}=
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix}\succeq0.
\]
The odd channel is a sum of positive \(\lambda_{\sigma\epsilon\mathcal O}^2\)
contributions. Thus the right way to use positivity is to retain the
whole even \(2\times2\) block, not to declare its mixed entry positive.

## External descendants turn the identity into a Shapovalov tensor

Let \(u_\alpha\) be a finite family of descendants of \(\sigma\), and
\(v_\beta\) a finite family of descendants of \(\epsilon\). Apply their
Ward differential operators to the four external slots of the mixed
correlator. The identity contribution in the \((12)|(34)\) channel is
\[
\langle u_\alpha(x_1)u_\gamma(x_2)\rangle
\langle v_\beta(x_3)v_\delta(x_4)\rangle.
\]
After removing the known distance powers and radial normalization, this
is precisely
\[
\boxed{
(C_{\rm id})_{(\alpha,\beta),(\gamma,\delta)}
=(S_\sigma)_{\alpha\gamma}(S_\epsilon)_{\beta\delta},
\qquad
C_{\rm id}=S_\sigma\otimes S_\epsilon.
}
\tag{4}
\]
In the crossed \((13)|(24)\) channel the pairings are
\(\sigma\epsilon\) and \(\sigma\epsilon\), so the identity term vanishes.
The differentiated crossing equation therefore has the finite-probe
form
\[
\boxed{
S_\sigma\otimes S_\epsilon
=F_{\rm odd}-F_{\rm even}^{\rm off}.
}
\tag{5}
\]
Here \(F_{\rm odd}=B^\dagger B\) factors through odd
\(\sigma\times\epsilon\) intermediate states. The mixed even term is
\[
F_{\rm even}^{\rm off}=A_\sigma^\dagger A_\epsilon,
\]
the off-diagonal block of the full positive even-sector factorization
\[
\begin{pmatrix}
A_\sigma^\dagger A_\sigma&A_\sigma^\dagger A_\epsilon\\
A_\epsilon^\dagger A_\sigma&A_\epsilon^\dagger A_\epsilon
\end{pmatrix}\succeq0.
\]
All crossing Jacobians and external-dimension prefactors are absorbed
into the transported probe maps \(A_\sigma,A_\epsilon,B\). Equation
(5) is an exact identity of the full, untruncated OPE sums.

This is the desired two-factorization structure: one factorization
through the odd channel, another through the even channel, with the
known external identity pairing between them. It is closer to the
tensor paper's central pairing identity than a single identical-scalar
crossing equation.

## Restriction to the external null ideal

For \(\Delta_\sigma=\tfrac12+\varepsilon\), the scalar-module trace
basis \(v_{k,j,m}=(P^2)^kH_{j,m}\), \(k\ge1\), is orthogonal and has
\[
\|v_{k,j,m}\|^2
=2^j j!(\Delta_\sigma)_j16^k
(\Delta_\sigma+j)_k k!
(j+\tfrac32)_k(\Delta_\sigma-\tfrac12)_k.
\]
At fixed \(k,j\),
\[
\begin{aligned}
\lim_{\varepsilon\downarrow0}
\frac{\|v_{k,j,m}\|^2}{\varepsilon}
={}&2^j j!(\tfrac12)_j16^k
(j+\tfrac12)_k k!(j+\tfrac32)_k(k-1)!\\
={}&:n_{k,j}^{(1)}>0.
\end{aligned}
\tag{6}
\]
For a cutoff \(N\), the number of trace descendants is
\[
d_{\mathcal N}(N)
=\binom{N+3}{3}-(N+1)^2.
\tag{7}
\]
The full scalar Verma module has \(\binom{N+3}{3}\) descendants through
level \(N\), while the harmonic quotient has
\(\sum_{n=0}^N(2n+1)=(N+1)^2\).

If \(\Delta_\epsilon>1/2\), its finite Shapovalov matrix through level
\(M\) is positive definite. Hence the central matrix restricted to
\(\mathcal N_{\sigma,N}\otimes\mathcal V_{\epsilon,M}\) obeys
\[
\boxed{
C_{N,M}(\varepsilon)
=\varepsilon C_{N,M}^{(1)}+O(\varepsilon^2),
\qquad C_{N,M}^{(1)}\succ0,
}
\tag{8}
\]
and has rank
\[
d_{\mathcal N}(N)\binom{M+3}{3}
\]
for every \(\varepsilon>0\). The inverse central metric has norm
\(O(\varepsilon^{-1})\) at fixed cutoffs. This is the exact conditioning
cost of approaching the free scalar representation.

## Finite-rank consequence with a controlled OPE tail

Suppose the two factorizations in (5) are cut at compatible intermediate
energy bounds \(E_-\) and \(E_+\), producing finite-rank matrices
\(F_{\rm odd}^{\le E_-}\) and \(F_{\rm even}^{\le E_+}\), and suppose
\[
\left\|C_{N,M}-
\left(F_{\rm odd}^{\le E_-}
-F_{\rm even}^{\le E_+}\right)\right\|
< s_{\min}(C_{N,M}).
\tag{9}
\]
Then the truncated difference has full rank. Since
\[
\operatorname{rank}(F_{\rm odd}^{\le E_-}
-F_{\rm even}^{\le E_+})
\le r_{\rm odd}(E_-)+r_{\rm even}(E_+),
\]
we obtain the exact finite lower bound
\[
\boxed{
r_{\rm odd}(E_-)+r_{\rm even}(E_+)
\ge d_{\mathcal N}(N)\binom{M+3}{3}.
}
\tag{10}
\]
For the null ideal, the required tail accuracy in (9) is \(O(\varepsilon)\)
at fixed external cutoffs. This is where a tensor-paper two-cut estimate
would enter: derive the correct shift between \(E_-\) and \(E_+\), and
bound both OPE tails in the same external Shapovalov metric.

Equation (10) is conditional on the explicit tail inequality (9). The
full OPE sums are infinite, and no finite-rank conclusion follows from
crossing alone without that tail control.

## What remains

1. Derive the exact radial energy shifts for the two mixed OPE
   factorizations after inserting the finite external descendant basis.
2. Obtain candidate-uniform OPE tail bounds at the two shifted energy
   cutoffs, with error below \(s_{\min}(C_{N,M})\sim\varepsilon\).
3. Apply the tensor paper's Euclidean-price/rank argument to the two
   intermediate spaces, retaining the full even PSD block and the odd
   positive channel.
4. Compare the resulting required intermediate-state count with
   available conformal-module state counts in the 3D Ising spectrum.

This is a structural bridge, not yet an Ising exclusion or
non-Gaussianity theorem.

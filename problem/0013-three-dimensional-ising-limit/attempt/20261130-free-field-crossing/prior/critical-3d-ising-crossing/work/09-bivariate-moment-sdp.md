# Bivariate moment-SDP for a spin-2 OPE atom

## 1. Joint spectral moment matrix

Fix a finite configuration set \(p_i=(r_i,\hat n_i)\) and pair species \(a,b\in\{\sigma\sigma,\epsilon\epsilon\}\). The commuting positive operators are \(D\) and \(A_2\). For multi-indices \(\alpha=(m,n)\), define
\[
P_\alpha=D^mA_2^n.
\]
The generator-enlarged Gram matrix has entries
\[
\boxed{
\mathbb M_{(a,i,\alpha),(b,j,\beta)}
=\langle P_\alpha\Psi_{aa}(p_i)\mid
P_\beta\Psi_{bb}(p_j)\rangle
=\langle\Psi_{aa}(p_i)|
D^{m+m'}A_2^{n+n'}|\Psi_{bb}(p_j)\rangle
}
\]
for \(\beta=(m',n')\). It is PSD by construction. It is a block-Hankel moment matrix in the two commuting spectral variables \((D,A_2)\), with additional species and configuration indices.

The entries are finite conformal-generator moments. Ward identities express them as differential operators on the reduced correlators at \((u_{ij},v_{ij})\). The exact crossing permutation from 06-mixed-crossing-equations.md supplies linear relations between the even-pair mixed block and the odd \(\sigma\epsilon\) channel.

## 2. Spectral measure and support geometry

For each species/configuration pair, let
\[
d\mu_{ab}^{ij}(E,q)
=\langle\Psi_{aa}(p_i)|
P_{D,A_2}(dE,dq)
|\Psi_{bb}(p_j)\rangle .
\]
Then
\[
\mathbb M_{(a,i,m,n),(b,j,m',n')}
=\int E^{m+m'}q^{n+n'}\,d\mu_{ab}^{ij}(E,q).
\]
The spin-2 primary sector lies on the spectral slice \(q=0\). Every other state in the even pair-state sector has \(q\ge4\). Thus the target isolated spin-2 primary at dimension \(\Delta_*\) is the atom
\[
M_{ab}^{ij}(\Delta_*)
=\mu_{ab}^{ij}(\{\Delta_*\}\times\{0\}).
\]
For a single configuration \(p_i\), the species matrix is PSD. A channel-specific decoupling is
\[
M_{\sigma\sigma,\sigma\sigma}^{ii}(\Delta_*)=0,
\qquad
M_{\epsilon\epsilon,\epsilon\epsilon}^{ii}(\Delta_*)>0,
\]
which forces the mixed atom to vanish by PSD while allowing the \(\epsilon\epsilon\) coupling to remain nonzero.

## 3. Polynomial filter as an SDP objective

Assume \(\Delta_*\) is isolated in the spin-2 primary spectrum by a gap \(\delta>0\). Set
\[
h_{\eta,s}(E,q)
=\exp\!\left[-\frac{\eta}{2}(E-\Delta_*)^2-\frac{s}{2}q\right].
\]
Then \(h_{\eta,s}^2=1\) on the target atom and is nonnegative everywhere. Therefore
\[
M_{\sigma\sigma,\sigma\sigma}^{ii}(\Delta_*)
\le
\langle\Psi_{\sigma\sigma}(p_i)|
h_{\eta,s}(D,A_2)^2
|\Psi_{\sigma\sigma}(p_i)\rangle.
\]
The right-hand side is the quadratic form of the moment matrix associated with the function \(h_{\eta,s}\).

By the polynomial-probe density theorem, approximate \(h_{\eta,s}\) in the pair-state spectral \(L^2\) norm by a real polynomial \(p_L(E,q)\). Then
\[
\langle p_L(D,A_2)\Psi_{\sigma\sigma}(p_i)
\mid p_L(D,A_2)\Psi_{\sigma\sigma}(p_i)\rangle
\]
is a finite linear combination of entries of \(\mathbb M\), and is manifestly nonnegative. With explicit approximation error, it gives a finite-degree upper bound on the target atom.

This suggests a finite SDP:
- variables: truncated moments \(\mathbb M_{\alpha,\beta}\) for \(|\alpha|,|\beta|\le L\), across species and configurations;
- constraints: \(\mathbb M\succeq0\), crossing linear equations, Ward identities, and any rigorously established spectral/OPE tail bounds;
- objective: maximize the polynomial-filtered \(\sigma\sigma\) diagonal mass.

If the certified optimum tends to zero as the probe degree and configuration set are enlarged, with all truncation errors controlled, the candidate primary decouples from the \(\sigma\sigma\) channel.

## 4. What is not automatic

The moment PSD constraints alone are reflection positivity; they do not prove decoupling. The essential additional input is crossing, together with quantitative control of:
1. polynomial-filter approximation error;
2. the high-\(D\) OPE tail;
3. the finite configuration approximation to the continuous Euclidean domain;
4. the crossing/functional constraints needed to force the filtered \(\sigma\sigma\) norm to zero.

The SDP is therefore a concrete formulation of the next certificate search, not a certificate already obtained.

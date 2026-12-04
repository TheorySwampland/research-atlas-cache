# An alternating subspace forces a large crossed rank

The two creation processes “put mode \(i\) on the external leg and \(j\)
on the physical leg” and “exchange \(i,j\)” produce the same output.
This remains true after every linear map on that output. In a positive
crossed identity, the lost alternating combination has to be supplied
by the other cut. This gives a rank obstruction even for output weights
that mix energies or grow arbitrarily with the cutoff.

## Two equal-energy modes

Use the [shell notation](energy-shell-rank.md). Choose two distinct
modes \(i,j\) of common energy \(\omega=3/2\). On each leg omit just
these two modes and use the passive space
\[
 K=U^\circ_{h-\omega}\otimes W^\circ_{E-\omega},\qquad
 M=d^\circ(h-\omega)D^\circ(E-\omega).
\]
Let \(V_{st}:K\to U_h\otimes W_E\) add one particle in mode \(s\)
on the external leg and one in \(t\) on the physical leg, for
\(s,t\in\{i,j\}\). These are real product isometries with mutually
orthogonal ranges. Their span is a four-dimensional tag space tensored
with \(K\), up to reordering tensor factors. Write \(V_u\) for their
linear combination with tag coefficients \(u\), and \(X_u=V_u^\dagger X V_u\).
Define the normalized tags
\[
 \psi_\pm=(|ij\rangle\pm|ji\rangle)/\sqrt2,\qquad
 \phi_\pm=(|ii\rangle\pm|jj\rangle)/\sqrt2 .
\]
Normalized bosonic multiplication has coefficient
\(\sqrt{(\alpha+n)!/(\alpha!\,n!)}\) into the row \(\alpha+n\)
(factorials are multi-index factorials). Hence \(C V_{ij}=C V_{ji}\)
and \(C V_{\psi_-}=0\).

Consider any candidate central identity
\[
 A'-\Gamma Z=I+H,\qquad \|H\|_{\rm op}\le\eta .
 \tag{1}
\]
Let \(B=A'_{\psi_-}\). For every \(A'=C^\dagger W C\), \(B=0\)
regardless of the output operator \(W\). On the tag space,
\((|\psi_-\rangle\langle\psi_-|)^{\Gamma_{\rm tag}}
=\tfrac12(I-2|\phi_+\rangle\langle\phi_+|)\).
Compress (1) to \(\psi_-\) and transpose the passive external indices.
With \(\Gamma_K\) that partial transpose, the exact identity is
\[
 \boxed{\tfrac12 Z_{\phi_+}
 =I_K+\tfrac12(Z_{\phi_-}+Z_{\psi_+}+Z_{\psi_-})
     +\Gamma_K(H_{\psi_-}-B).}                         \tag{2}
\]
This derivation only uses a principal compression of (1). In particular,
the marked copy need not be an invariant subspace of any proposed Gram.

## Spectrum, approximation, and the error threshold

Assume \(Z\succeq0\) and \(B=0\). At zero error (2) gives
\(Z_{\phi_+}\succeq2 I_K\). The full native Gram has at least \(M\)
eigenvalues at least two. For general \(H\), the last term has Frobenius
norm at most \(\eta\sqrt M\). This uses the Frobenius isometry of
partial transpose **after** the compression to \(K\).
On the kernel of \(Z_{\phi_+}\), the sum of the first two terms on
the right of (2) is at least the identity as a quadratic form.
Thus, writing \(r=\operatorname{rank}Z\),
\[
 \boxed{r\ \ge\ M(1-\eta^2)_+.}                        \tag{3}
\]
More generally, for \(0\le t<2\), at least
\(M[1-\eta^2/(1-t/2)^2]_+\) eigenvalues of \(Z\) are strictly
greater than \(t\). Indeed, apply the same compression to the
spectral subspace of \(Z_{\phi_+}\) at most \(t\), then use interlacing.

Even for a signed or non-Hermitian \(Z\), (2) with \(B=0\) expresses
a matrix within Frobenius distance \(\eta\sqrt M\) of \(I_K\) as
a sum of four matrices of rank at most \(r\). Singular-value
approximation gives \(4r\ge M(1-\eta^2)_+\). For exact output
reweighting and zero error, the off-diagonal \((ii,jj)\) block gives
the sharper signed bound \(2r\ge M\): undo the passive transpose on
the equality \((V_{ji}^\dagger A' V_{ij})=(V_{ji}^\dagger A' V_{ji})\)
to get \(V_{ii}^\dagger ZV_{jj}=I_K+Z_{ji}\), with
\(Z_{ji}=V_{ji}^\dagger ZV_{ji}\).

The passive dimensions keep the full leading entropy. In doubled
energy units, erase the two marked occupations from every state of
energy at most \(N-3\). Also erase the ground occupation. Record the
three counts, with at most \((N+1)^3\) choices, and put enough ground
quanta back to reach exact energy \(N-3\). The recorded counts and
the padded state recover the original. Hence
\(d^\circ((N-3)/2)\ge D((N-3)/2)/(N+1)^3\).
The same estimate bounds the passive cumulative count from below.
The earlier free-field state count therefore gives
\[
 \log M=c_3(h^{2/3}+E^{2/3})+o(h^{2/3}+E^{2/3}),
 \qquad c_3=3(\zeta(3)/2)^{1/3}
\]
as both energies grow. On \(h=E=L\), this exponent is \(2c_3 L^{2/3}\)
while \(\log D(2L)\sim 2^{2/3}c_3 L^{2/3}\).
At crossed rank \(\operatorname{poly}(L)D(2L)\), the residual satisfies
\(\eta\ge\sqrt{1-r/M}=1-o(1)\) in the positive case once \(r<M\).
The optimal limiting error is exactly one for the variable-weight
problem. For instance \(Z=0\) and \(W=\varepsilon I>0\) attain error
one whenever \(0<\varepsilon\|C^\dagger C\|\le2\) and \(C\) has this
nontrivial alternating kernel. The creation rank is preserved.
The much larger error in the [fixed-creation theorem](energy-shell-rank.md)
pertains to \(W=I\).

For exact positive identities, allowing the marked modes also in the
passive inputs raises the rank fraction to \(1-o(1)\). The additional
commutator calculation and partition ratio theorem are in
[shifted-rank.md](shifted-rank.md).

## A necessary change of the creation map

For a general \(A'\), the same kernel argument in (2) gives
\[
 \|B\|_F\ge
 \left[\sqrt{(M-r)_+}-\eta\sqrt M\right]_+,\qquad
 B=V_{\psi_-}^\dagger A' V_{\psi_-}.                  \tag{4}
\]
If \(A'=T^\dagger T\) and \(B\) has rank \(s>0\), then
\[
 \|T V_{\psi_-}\|_{\rm op}^2=\|B\|_{\rm op}\ge
 \frac{[\sqrt{(M-r)_+}-\eta\sqrt M]_+}{\sqrt s}.
\]
Thus any two-cut construction with both ranks bounded by
\(\operatorname{poly}(L)D(2L)\) and a fixed \(\eta<1\) must act on
this particular alternating input. Its operator norm on that input
has logarithm at least \(\tfrac14(2-2^{2/3})c_3 L^{2/3}+o(L^{2/3})\).
This pinpoints a specific part of the creation map that has to change.

### Scalar exchange phases

This test also covers multiplication with a scalar bicharacter
\(\chi(\alpha,n)\in U(1)\) multiplying each original matrix column.
Here \(\chi\) is multiplicative separately in each occupation argument.
For passive occupations \(x,y\), the two mixed-column phases have ratio
\[
 \frac{\chi(x+e_i,y+e_j)}{\chi(x+e_j,y+e_i)}
 =\frac{\chi(x,e_j)}{\chi(x,e_i)}
  \frac{\chi(e_i,y)}{\chi(e_j,y)}
  \frac{\chi(e_i,e_j)}{\chi(e_j,e_i)} .
\]
It factors into an external phase and a physical phase. Rephase the
external \(i\) and physical \(j\) input sectors by their respective
inverses, assigning the constant to either leg. The mixed maps then
agree. This is a local unitary change of basis on the marked product
space. Conjugating the external unitary on the crossed side preserves
rank, positivity and the measured central norm. Formula (3) applies
verbatim. This includes order-dependent scalar signs. It relies on
the bosonic occupation domain and the specified difference identity.

## Larger marker spaces

More generally, use \(m\ge2\) mutually orthogonal, normalized marker
occupations at one energy, supported on modes excluded from \(K\).
Bosonic multiplication kills every alternating tag, including when the
two marker occupations share some modes. The common factorial
coefficient is symmetric under exchanging the two markers.
With \(F\) the tag swap, let \(\Phi=m^{-1/2}\sum_a|aa\rangle\).
Average (1) over an orthonormal basis of the alternating tags.
The tag partial transpose of their projector is
\((I-m|\Phi\rangle\langle\Phi|)/2\). For \(A'=C^\dagger W C\) this gives
\[
 \frac{Z_\Phi}{m}=I_K+
 \frac{1}{m(m-1)}\sum_{u\perp\Phi}Z_u
 +\Gamma_K(\overline H_{\rm alt}),
\]
where the sum is over an orthonormal basis of \(\Phi^\perp\) and
\(\overline H_{\rm alt}\) is the average of the alternating tag
compressions of \(H\). Its operator norm is at most \(\eta\).
In particular, \(Z\succeq0,H=0\) forces \(M\) eigenvalues at least \(m\).
On the balanced top shell one may devote **all** modes to the markers,
take \(m=d(L)\), and choose passive vacuum on each leg. This also gives
\(\|Z\|_{\rm op}\ge (1-\eta)d(L)\) for \(0\le\eta<1\);
here the passive transpose is scalar.

The [finite verifier](../script/verify_antisymmetric_crossing.py)
checks the tag compressions, including complex output mixing, a
nonzero residual, a change to the alternating input, and a complex
bicharacter. Its [record](../output/antisymmetric-crossing-verification.json)
uses exact arithmetic.

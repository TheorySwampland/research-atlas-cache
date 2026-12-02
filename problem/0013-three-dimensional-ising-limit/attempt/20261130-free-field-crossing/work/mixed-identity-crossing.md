# Mixed identity pairing with the correct tensor cut

## Result and correction

The previous version at commit `6ffda95f91f4458f7bcd9827c4ee906319555e9f`
claimed a conditional unweighted sum of even and odd intermediate
ranks. That conclusion is withdrawn: the two factorizations have
different matrix cuts. The mistake persists even when every tail is
zero. Adding a more accurate tail cannot repair it.

The corrected finite identity retains the index rearrangement:
\[
\boxed{G_{\rm odd}=S_\sigma\otimes S_\epsilon+
                  \mathcal R(E_{\rm even}),\qquad
[\mathcal R(E)]_{\alpha\beta,\gamma\delta}
=E_{\alpha\gamma,\beta\delta}.}                         \tag{1}
\]
Realignment preserves the Frobenius norm, but not rank, operator norm,
or positivity. A valid quantitative replacement uses the negative
spectrum of the realigned even block, or an upper bound obtained from
the full positive even Gram.

An exact four-mode Gaussian fixture has central rank \(40\), odd
intermediate rank \(24\), and even mixed rank \(10\), with no mixed
tail. Thus \(24+10<40\). The corrected negative-spectrum witness gives
the rigorous lower bound \(r_{\rm odd}\ge23\), against the exact \(24\).

For a closer match to the source paper's two genuinely crossed cuts,
the free bosonic CCR construction in
[bosonic-crossing.md](bosonic-crossing.md) supplies a separate exact
identity and explicit intermediate-energy shifts.

## Four-index identity and actual pair metric

Work with real external scalar probes and reflection-compatible real
bases. Choose a radial reflection frame in which the mixed pair
preparations have a positive Gram. Denote the two \(\sigma\) indices
by \(\alpha,\gamma\), and the two \(\epsilon\) indices by
\(\beta,\delta\). The disconnected identity contribution is
\[
C_{\alpha\beta,\gamma\delta}
=(S_\sigma)_{\alpha\gamma}(S_\epsilon)_{\beta\delta}.
\]
Here \(S_\sigma,S_\epsilon\) are the **actual two-point pairing
matrices of the transported probes**. At finite points, a scalar
distance factor alone does not turn arbitrary descendants into a
bare Shapovalov matrix. Local coordinates, radial adjoints, and
derivative transport must be included.

Keep the raw four-point tensor; no unverified reduced-correlator
prefactor or mixed-block sign convention is required. In the even
channel the nonidentity mixed tensor is
\[
(E_{\rm even})_{(\alpha,\gamma),(\beta,\delta)}
=(X_\sigma^*X_\epsilon)_{(\alpha,\gamma),(\beta,\delta)}.
\]
The full even completion is positive:
\[
\begin{pmatrix}
X_\sigma^*X_\sigma & X_\sigma^*X_\epsilon\\
X_\epsilon^*X_\sigma & X_\epsilon^*X_\epsilon
\end{pmatrix}\succeq0.                                 \tag{2}
\]
The mixed off-diagonal block need not be positive. In the odd
reflection frame,
\[
(G_{\rm odd})_{(\alpha,\beta),(\gamma,\delta)}
=(B^*B)_{(\alpha,\beta),(\gamma,\delta)}\succeq0.
\]
All operators include the stated conformal transport. This positivity
is a statement about a prepared reflection Gram, not about every
mixed conformal block at an arbitrary Euclidean configuration.

Crossing is exactly (1). The native even cut is
\((\alpha\gamma)|(\beta\delta)\); the odd cut is
\((\alpha\beta)|(\gamma\delta)\). A rank-one even term
\(\operatorname{vec}(A)\operatorname{vec}(B)^T\) becomes \(A\otimes B\)
in the odd cut and can have full rank.

## Product whitening and null scaling

Assume both finite pairings are positive definite, after removing
any exact null directions. Apply \(S_\sigma^{-1/2}\) and
\(S_\epsilon^{-1/2}\) to all four tensor slots. With bars denoting the
transformed tensors,
\[
\overline G=I_d+\mathcal R(\overline E),\qquad
d=(\dim V_\sigma)(\dim V_\epsilon),\qquad
\|\mathcal R(\overline E)\|_F=\|\overline E\|_F.           \tag{3}
\]
The same slot maps must be applied to the diagonal even blocks in (2).

The trace-basis norm in a scalar module is
\[
\|(P^2)^kH_j|\delta\rangle\|^2
=2^j j!(\delta)_j16^k(\delta+j)_k k!
 (j+\tfrac32)_k(\delta-\tfrac12)_k.
\]
For \(k\ge1\), at \(\delta=1/2+\varepsilon\), its leading coefficient is
\[
\lim_{\varepsilon\downarrow0}\frac{\|(P^2)^kH_j|\delta\rangle\|^2}
{\varepsilon}
=2^j j!(\tfrac12)_j16^k(j+\tfrac12)_k k!
 (j+\tfrac32)_k(k-1)!>0.                               \tag{4}
\]
Thus at fixed cutoff \(N\), in these coordinates,
\(S_{\sigma,\mathcal N,N}=\varepsilon S_1+O(\varepsilon^2)\),
\(S_1\succ0\), and
\[
d_{\mathcal N}(N)
=\binom{N+3}{3}-(N+1)^2=\binom{N+1}{3}.
\]
A nondegenerate finite \(\epsilon\) module gives a central metric of
order \(\varepsilon\). These algebraic statements remain valid.
Their physical application requires the actual transported metric.

Whitening an even mixed block divides its two \(\sigma\) slots by a
combined factor of order \(\varepsilon\). Its small **raw** entries do
not by themselves bound the whitened tensor or its tails. For the
specific composite GFF preparation, this cost and the order of the
two limits are computed in
[composite-sewing.md](composite-sewing.md).

## Tail-stable spectral witness

All matrices in this section use the whitened coordinates of (3).
Let \(G_L\succeq0\) be an odd-channel truncation of rank \(r\), and let
\(E_K\) be an even mixed truncation. Suppose
\[
G_L=I_d+\mathcal R(E_K)+H,\qquad \|H\|_{\rm op}\le\eta<1.
\]
Set \(F=\operatorname{Herm}\mathcal R(E_K)\) and
\(F_-=(-F)_+\). Then
\[
\boxed{(d-r)(1-\eta)^2\le\|F_-\|_F^2
                              \le\|E_K\|_F^2.}         \tag{5}
\]

**Proof.** On the kernel of \(G_L\), the quadratic form of \(F\) is
at most \(-(1-\eta)I\). The min–max principle gives at least \(d-r\)
eigenvalues of \(F\) no larger than \(-(1-\eta)\). Squaring and summing
these eigenvalues proves the first inequality. Hermitian projection
is a Frobenius contraction, and realignment is a Frobenius isometry,
which proves the second. No positivity of \(\mathcal R(E_K)\) is used.

More generally, for \(0\le t<1-\eta\),
\[
\boxed{\#\{\lambda(G_L)\le t\}(1-\eta-t)^2
       \le\|F_-\|_F^2.}                                \tag{6}
\]
This controls the number of poorly conditioned directions. Since
\(r\le\dim\mathcal H_{\rm odd}^{\le L}\), it also gives an intermediate
state-count lower bound. It counts states, not conformal primaries.

## The positive even block supplies the norm cost

Suppose the retained even block factors through \(k\) intermediate
states:
\[
A=X^*X,\qquad B=Y^*Y,\qquad E_K=X^*Y.
\]
Order the eigenvalues of \(A,B\) decreasingly, padding with zeros.
Then
\[
\boxed{\|E_K\|_F^2
=\operatorname{tr}(XX^*YY^*)
\le\Omega(A,B):=\sum_{i=1}^{k}\lambda_i(A)\lambda_i(B).} \tag{7}
\]
The last step is the trace rearrangement inequality for positive
matrices; the nonzero spectra of \(XX^*\) and \(X^*X\) agree.
This proof also covers singular pair Grams on their supported spaces.

Combining (5) and (7),
\[
\boxed{r+\frac{\Omega(A,B)}{(1-\eta)^2}\ge d.}            \tag{8}
\]
If \(\|A\|_{\rm op}\le a\) and \(\|B\|_{\rm op}\le b\), the weaker
but simpler form is
\[
\boxed{r+\frac{kab}{(1-\eta)^2}\ge d.}                   \tag{9}
\]
The product \(ab\) is essential. It cannot be replaced by one without
a norm estimate. Keeping \(F_-\) can be much sharper than (7).

## A tail certificate compatible with realignment

Write the exact odd tail as \(T_o=G-G_L\succeq0\) and the even mixed
tail as \(T_e=E-E_K\). The discrepancy is
\[
H=\mathcal R(T_e)-T_o,\qquad
\|H\|_{\rm op}\le\|T_o\|_{\rm op}+\|T_e\|_F.            \tag{10}
\]
Choose \(\eta\) to be a certified upper bound on the right-hand side.
For a common even intermediate projection \(P_{>K}\),
\[
T_e=X_\sigma^*P_{>K}X_\epsilon,\qquad
A_>=X_\sigma^*P_{>K}X_\sigma,\quad
B_>=X_\epsilon^*P_{>K}X_\epsilon,
\]
and
\[
\boxed{\|T_e\|_F\le
\sqrt{\operatorname{tr}A_>\operatorname{tr}B_>}.}        \tag{11}
\]
This follows by Hilbert–Schmidt Cauchy–Schwarz; after realignment it
still bounds operator norm.

If concrete radial preparations give
\[
A_>\preceq q_\sigma^{2K}A(R_\sigma),\qquad
B_>\preceq q_\epsilon^{2K}B(R_\epsilon),
\]
then
\[
\|T_e\|_F\le(q_\sigma q_\epsilon)^K
\sqrt{\operatorname{tr}A(R_\sigma)\operatorname{tr}B(R_\epsilon)}.
\]
Similarly the odd tail is at most
\(q_o^{2L}\|G(R_o)\|_{\rm op}\).
All outer matrices must be expressed in the **same frozen whitened
external coordinates**. The theorem does not supply candidate-uniform
outer bounds for an interacting CFT; those are explicit inputs.

## Sharp finite counterexample

Take \(S_\sigma=I_m,S_\epsilon=I_n\), and let \(Q\) be a rank-\(s\)
orthogonal projection on \(\mathbb R^n\). Define
\[
E=-\operatorname{vec}(I_m)\operatorname{vec}(Q)^T.
\]
It has even rank one and a rank-one positive block completion from
the vector \((\operatorname{vec}I_m,-\operatorname{vec}Q)\). But
\[
\mathcal R(E)=-I_m\otimes Q,\qquad
G=I_m\otimes(I_n-Q)\succeq0.
\]
There are no tails, and
\[
r=m(n-s),\qquad \|F_-\|_F^2=\|E\|_F^2=ms.
\]
Equation (5) is sharp. For \(m=n=2,s=1\), the old rank sum would assert
\(2+1\ge4\), which is false. Rescaling the central metric by
\(\varepsilon\) does not change this obstruction.
This is a finite positive-block tensor countermodel, not a local CFT.

## An exact Gaussian Wick fixture

Let \(X_1,\ldots,X_m\) be independent real standard Gaussians. Choose
odd probes \(\sigma_i=X_i\) and the orthonormal quadratic Hermite probes
\[
e_{ij}=X_iX_j\quad(i<j),\qquad
e_{ii}=(X_i^2-1)/\sqrt2.
\]
Their two-point metrics are identities. With \(n=m(m+1)/2\), the
central pairing is \(I_{mn}\). The odd multiplication map
\[
\mathbb R^m\otimes\operatorname{Sym}^2\mathbb R^m
\longrightarrow\operatorname{Sym}^1\mathbb R^m
                 \oplus\operatorname{Sym}^3\mathbb R^m
\]
has exact rank \(\binom{m+2}{3}+m\) for \(m\ge2\).
The common nonidentity even mixed block lies in second chaos and has
rank \(n\). The fourth-chaos part of the even \(e e\) diagonal does
not contribute to this mixed block. Keeping its truncation is a
positive compression, not an assertion that the whole diagonal tail
vanishes.

At \(m=4\),
\[
\operatorname{rank}C=40,\qquad r_{\rm odd}=24,\qquad
r_{\rm even}=10,
\]
so the unweighted bound fails with zero mixed tails in an actual
Gaussian moment model.

The nonzero odd eigenvalues are
\[
3\quad\left[\binom{m+2}{3}-m\right],\qquad
\lambda_\pm=\frac{m+4\pm\sqrt{m^2+4m+20}}2
\quad[m\text{ each}].
\]
One derivation splits \(B\) into its three-particle and one-particle
output components \(B_3,B_1\):
\(B_3B_3^*=3I\), \(B_1B_1^*=(m+1)I\), and the off-diagonal block has
squared singular value \(2m+4\) on the vector representation.
Its two-dimensional block has trace \(m+4\) and determinant \(m-1\).

For \(m=4\), the full spectrum is
\[
0^{[16]},\quad3^{[16]},\quad(4-\sqrt{13})^{[4]},
\quad(4+\sqrt{13})^{[4]}.
\]
Thus
\[
\|\mathcal R(E)\|_F^2=256,\qquad
\|[\mathcal R(E)]_-\|_F^2=104-24\sqrt{13}.
\]
The latter is strictly between \(17\) and \(18\), so (5) certifies
\(r_{\rm odd}\ge23\); the Frobenius budget alone is too coarse here.
The fixture is a finite Gaussian mode model, not a claim that all
quadratic probes form a specified local \(\epsilon\) conformal family.

## Relation to the tensor paper and next step

In the source paper, both factorization cuts separate the two endpoints
of **each** central wire:
\[
(X^+Y^+)|(X^-Y^-),\qquad (X^+Y^-)|(X^-Y^+).
\]
Our native even cut \((\sigma\sigma)|(\epsilon\epsilon)\) instead
contains both endpoints of a central wire on one side. Its central
tensor is already rank one in that cut. It is therefore not the
source paper's two-crossed-cut setup.

The CCR construction in [bosonic-crossing.md](bosonic-crossing.md)
does have the two correct cuts and exact \(E+h,E-h\) energy shifts.
For physical mixed-correlator work, equations (5)–(11) provide the
valid finite interface. An interacting application must still control
the realigned even spectrum or its norm cost and the whitened tails.
No Ising gap, decoupling, or non-Gaussianity theorem follows here.

## Reproduction

The earlier dimension/trace-norm checks remain in
[verify_mixed_identity_pairing.py](../script/verify_mixed_identity_pairing.py).
Its structural SymPy equality has been corrected; its regenerated
output now explicitly excludes the withdrawn rank claim.
[verify_crossing_realignment.py](../script/verify_crossing_realignment.py)
checks the countermodels, positive completions, exact Gaussian ranks
and spectra, and the negative-spectrum budget. Generated records are
[mixed-identity-pairing-verification.json](../output/mixed-identity-pairing-verification.json)
and [crossing-realignment-verification.json](../output/crossing-realignment-verification.json).

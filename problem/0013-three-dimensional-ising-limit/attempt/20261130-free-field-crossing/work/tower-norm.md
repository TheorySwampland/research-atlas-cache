# Native Hilbert norms of the ordered tower cuts

Use the exact external shell and the orthonormal oscillator metric of
[tower-crossing.md](tower-crossing.md). The two ordered cuts there,
including their symmetrically whitened Hermitian parts, satisfy
\[
 \max(\|A_s\|,\|B_s\|)\le \exp[O(1+h+E+|s|)] .
\]
On balanced shells \(h=E=L\), \(s=0\), **each** norm has logarithm
of order \(L\). The explicit lower bound is
\[
 \liminf_{L\to\infty}\frac1L\log\min(\|A_0\|,\|B_0\|)
 \ \ge\ 4\log(1+\sqrt8).                                             \tag{1}
\]
Thus the signed rank saving comes with exponential matrix entries
in a normalized sector, even though external whitening is contractive.

## A single diagonal entry

Take \(p\) external ground particles and \(n\) physical ground particles.
All lie in the unique tower of starting energy \(1/2\).
The external label of energy \(h=p/2\) is alone in its particle
sector on that shell; its central pairing and row sign are one.
For the forward diagonal introduce formal source parameters \(u,v\)
for the two normal-ordered fields. Set the first formal position
to one and the other to \(y\), after using homogeneity. The diagonal
generating function is
\[
 e^{uv/(1-y)}
 \sum_{k=0}^n \frac{\binom nk}{k!}
       [(u+v)(u-v/y)]^k .
\]
Indeed the exponential sums contractions between the two field blocks.
In the remaining normal product only the occupied ground mode
contributes to its diagonal, with
\(\langle n|(b^\dagger)^k b^k|n\rangle=k!\binom nk\).
Extract \(p![u^p v^p]\), multiply by \((1-y)^{p-1}\) and take
the constant Laurent coefficient in the forward expansion. The result is
\[
 a(p,n)=1+\sum_{k=1}^{\min(p,n)}
   \binom pk\binom nk\, t_k,\qquad
 t_k=\sum_{j=0}^{k-1}\binom{k-1}{j}\binom kj^2.                     \tag{2}
\]
The alternating coefficients of the multiplier cancel the signs of
\((-y^{-1})^j\) in exactly this diagonal. The reverse entry is
\(a(p,n)-1\) by the central identity.

For all \(k\ge1\), \(8^k/\operatorname{poly}(k+1)\le t_k\le8^k\).
The lower bound follows from the middle term and the elementary
bound \(\binom{k}{\lfloor k/2\rfloor}\ge2^k/(k+1)\).
For \(p=n\), the sum \(\sum_k\binom pk^2 8^k\) is between
\((1+\sqrt8)^{2p}/(p+1)\) and \((1+\sqrt8)^{2p}\), by
Cauchy–Schwarz and positivity. Consequently
\[
 \log a(p,p)=2p\log(1+\sqrt8)+O(\log(p+1)).
\]
Put \(p=2L\) to obtain (1). A Hermitian part retains the same real
diagonal. The lower bound concerns these cuts; it is not an
inequality for all linear factorizations of the identity.

## An energy-damped bound on each ordered factor

Let the three sets of Bargmann variables \(x,y,z\) label the external
occupation, physical input and physical output of a single normal
block. Each set uses monomials divided by square roots of factorials.
An entry has only one Laurent exponent, fixed by the three energies.
Its absolute value is bounded by the corresponding coefficient of
\[
 \exp\!\left(\sum_n y_n z_n+
  \sum_{i,n}x_i[K^+_{in}z_n+K^-_{in}y_n]\right).                    \tag{3}
\]
Here the labels include the tower, the mixed entries vanish across
towers, and inside one tower with \(a=2\lambda\) they are
\[
 K^+_{in}=\frac{f_n}{f_i}\binom ni,\qquad
 K^-_{in}=\frac{f_n}{f_i}\left|\binom{-a-n}{i}\right|.
\]
The three terms in (3) transport spectator particles, create from
an external insertion, or delete a physical input particle.
Expansion in the normalized monomials supplies precisely the
occupation factors of Wick ordering, with signs replaced by absolute
values.

Multiply each variable of energy \(\omega\) by \(e^{-\tau\omega}\).
Write the damped polynomial in the exponent as \(\tfrac12 X^TM X\).
The bounds \(f_n/f_i\le2^{(a+n)/2}\) and
\(\left|\binom{-a-n}{i}\right|\le2^{a+n+i}\) imply that both
undamped mixed entries are at most \(2^{2[(\lambda+i)+(\lambda+n)]}\).
Since the one-particle spectrum has polynomial multiplicities, the
damped real symmetric \(M\) is Hilbert–Schmidt for all sufficiently
large \(\tau\), and its Hilbert–Schmidt norm tends to zero.
Fix \(\tau\) with that norm below one. By diagonalizing finite
truncations, the squared Fock norm of the damped exponential is
\(\prod_j(1-\lambda_j(M)^2)^{-1/2}\), uniformly bounded since
\(\sum_j\lambda_j(M)^2<1\). Exhaustion by finite mode sets bounds
the full sum of squared damped coefficients by a constant \(K^2\).

On external energy \(h\), physical energy at most \(E\) and
intermediate energy at most \(T=E+h+|s|\), any of the single
field factors, in either matrix organization, has Frobenius norm
at most \(K e^{\tau(h+E+T)}\). Thus its composition with a second
factor has operator norm at most the square of this bound.
The absolute sum of the multiplier coefficients is \(2^{2h-1}\);
there are at most \(2h\) particle sectors. The row sign, exact-shell
whitening and passage to Hermitian parts do not increase the bound.
This proves the upper estimate in the stated Hilbert metric.

The [exact check](../script/verify_tower_norm.py) computes (2)
independently by oscillator action at finite energies and checks
individual Gaussian vertex coefficients. Its
[record](../output/tower-norm-verification.json) includes six balanced
diagonal entries.

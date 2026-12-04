# No scalar average of nearby shifts restores positivity

The [ordered tower identity](tower-crossing.md) supplies one exact
decomposition \(I=A_s-\Gamma B_s\) per integer shift. The native
matrices can be replaced by their Hermitian parts. Consider real
coefficients \(w_s\), of either sign, with \(\sum_s w_s=1\), supported
on \(|s|\le S\). The resulting cuts \(A_w,B_w\) still give exact
crossing. The following obstruction holds even if the coefficients
are chosen separately for each external and physical energy block.

**Theorem.** Fix \(0\le\theta<1/3\), and use the balanced exact
external and physical shells \(h=e=L\). For every sufficiently large
half-integer \(L\), if \(S\le\theta L\), some normalized product
occupation on these shells satisfies
\[
 \langle B_w\rangle\le -\tfrac12 .                                     \tag{1}
\]
In particular no such scalar average gives two positive native Grams.
This lower bound on the distance to the positive cone is in the
occupation Hilbert metric, after the external normalization of the
tower identity. The theorem applies to its coefficient extractions.
Other choices of ordered maps are a separate problem.

## Diagonal coefficient calculation

Take two distinct towers starting at the same positive energy \(d/2\),
where \(d\) is odd and \(d\ge3\). Put one undifferentiated external
field from each in the external label. Extra undifferentiated
external fields on disjoint spectator towers will be allowed below.
Every jet in this label has derivative zero. Its tower
multiplicities specify a single minimum-energy label in its sector,
so its row sign is \(+1\), its central pairing is exactly one, and
whitening fixes it. In the physical state the external spectator
towers are in their vacuum.

In one active tower, the diagonal matrix element of the forward
ordered product, after factoring out its overall \(z\)-degree and
putting \(y=w/z\) for the two formal variables, is
\[
 (1-y)^{-d}+b_n(y^n-y^{-d-n}),\qquad
 b_n=\binom{n+d-1}{d-1} .                                             \tag{2}
\]
This is for a single particle at oscillator index \(n\). The
creation-then-deletion contribution is \(b_n(N_n+1)y^n\);
deletion-then-creation gives \(-b_n N_n y^{-d-n}\).
All modes together supply the vacuum series \((1-y)^{-d}\).
Distinct towers factor on occupation vectors. A spectator tower
with \(p\) external copies at starting energy \(a/2\) contributes
\((1-y)^{-ap}\), since the \(p!\) complete pairings cancel the two
external normalizations. These factors cancel the corresponding
extra powers in the multiplier \((1-y)^{2h-1}\).

With physical excitation indices \(u,v\) in the two active towers,
the forward diagonal at shift \(s\) is consequently the \(y^s\)
coefficient in
\[
 (1-y)^{2d-1}\big[(1-y)^{-d}+b_u(y^u-y^{-d-u})\big]
                  \big[(1-y)^{-d}+b_v(y^v-y^{-d-v})\big].             \tag{3}
\]
Dropping both excitation terms gives \((1-y)^{-1}\), expanded in
nonnegative powers. For a product occupation the crossed transpose
preserves the diagonal, so the reverse diagonal always equals the
forward one minus one. All of these matrix elements are real and
are unchanged by taking Hermitian parts.

## A finite test of every choice of coefficients

Extend \(w_s\) by zero and set \(p=\sum_{s\ge0}w_s,\ J=2d-1\). For
\(k\ge0\) define
\[
 g_k=\sum_{a=0}^{J}(-1)^a\binom Ja w_{k+a},\qquad
 D_k=g_k+g_{-k-2d},
\]
where the same expression defines \(g\) at negative indices.
Choose \(v>S\) and \(u=v+d+k\) with \(0\le k\le S\). The single
excitation terms of (3) have no coefficients inside the shift
window. The two equal-sign quadratic monomials are outside it as
well. Only the two mixed monomials contribute. The two reverse
expectations, for the active vacuum and for this excited state, are
\[
 p-1,\qquad p-1-b_u b_v D_k.                                         \tag{4}
\]

Let \(q_s=w_s-w_{-1-s}\). Reversing the summation index shows that
\(D_k=(1-\mathsf E)^J q_k\), where \(\mathsf E q_k=q_{k+1}\);
this uses that \(J\) is odd. Inverting this finite difference from
the right endpoint and then summing over \(s\ge0\) gives
\[
 2p-1=\sum_{s\ge0}q_s
     =\sum_{k=0}^S\binom{k+J}{J}D_k,\qquad
 \sum_{k=0}^S\binom{k+J}{J}=\binom{S+2d}{2d}.                       \tag{5}
\]
If \(p\le1/2\) the vacuum already gives (1). Otherwise a \(k\)
has \(D_k\ge (2p-1)/\binom{S+2d}{2d}\). Thus (1) follows whenever
\[
 R=\frac{\min_{0\le k\le S} b_{v+d+k}b_v}{\binom{S+2d}{2d}}
 \ \ge\ \tfrac12 .
 \tag{6}
\]
In particular no bound on the sizes or total variation of \(w_s\)
is required.

## Putting all witnesses on the same shells

Let \(S\) be integer and \(S\le\theta L\). Choose \(d\) odd within two
of \(3\log(L+1)\), and put \(v=\lfloor(L-S-2d)/2\rfloor\). Uniformly
over these windows \(v>S\) for large \(L\). The physical energy of the
two active particles is \(d+u+v=2d+2v+k\le L\).
Reserve the unrelated ground mode as a physical spectator and add
ground particles to bring both the vacuum test and every excited
test to exact physical energy \(L\). For the external label fill
\(L-d\) using only undifferentiated modes of starting energies
\(3/2,5/2\). The doubled deficit is a sufficiently large integer
and has the form \(3a+5b\) with \(a,b\ge0\). These towers, the unique
ground tower and the two active towers are all distinct for large
\(L\). Padding therefore leaves (3) unchanged for every \(k\).

Finally,
\[
 R\ge
 \frac{d^2}{(2d+1)v^2}
 \left(\frac{2v}{S+2d}\right)^{2d}.
\]
Use \(b_v\ge v^{d-1}/(d-1)!\),
\(\binom{S+2d}{2d}\le (S+2d)^{2d}/(2d)!\) and
\(\binom{2d}{d}\ge4^d/(2d+1)\).
The base \(2v/(S+2d)\) is eventually at least two uniformly for
\(\theta<1/3\). With the stated \(d\), the right side tends to
infinity. Equations (4)–(6) prove (1).

For a small example at shift zero, take the two active starting energies
to be \(1/2,3/2\), with physical occupation indices \(0,1\), respectively.
At \(h=2,e=3\) the unweighted forward contributions before multiplication
by the coefficients \(1,-3,3,-1\) are \((-7,-4,-3,-3)\); the reverse
contributions are \((-6,-3,-3,-4)\). The two native diagonal entries are
\(-1,-2\), and their difference is one. The example uses two particles
and requires no antisymmetric projection.

The [verifier](../script/verify_shift_positivity.py) checks the
finite-difference identities on the whole coefficient space, the
two-particle example against the oscillator operators, and rational
instances of (6). Its [record](../output/shift-positivity-verification.json)
distinguishes these finite tests from the asymptotic proof.

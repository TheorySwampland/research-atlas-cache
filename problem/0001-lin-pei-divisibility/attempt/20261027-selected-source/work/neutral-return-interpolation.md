# Integral interpolation of actual neutral returns

Research date: 2026-10-27 (UTC). This is a continuation of the [contracted neutral reconstruction](contracted-neutral-return.md) and [complete weight-two return](current-fusion-return.md). The source is pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. The new statement concerns actual neutral mode returns on the physical lowest line. It does not project the complete charged source onto an independent low-weight sector.

## Actual modes and the zero-height distinction

Let \(a,b\) be fixed homogeneous neutral states of weights \(u,v\ge1\), with their original coefficients and clearing scalars already included. On the physical vacuum deck let \(e\) span its one-dimensional lowest space, and let \(\ell_0\) denote its zero-mode scalar. Set

\[
J_{ab}(\ell)=
\langle e^*,a_{u-1+\ell}b_{v-1-\ell}e\rangle,
\qquad \ell\ge1.
\tag{1}
\]

The rightmost field raises the actual grade by \(\ell\), and the leftmost field returns it. The positive mode kills the lowest space, so this return is the commutator scalar

\[
\boxed{
P_{ab}(x)=
\sum_{i=0}^{u+v-1}\binom{u-1+x}{i}\ell_0(a_i b),
\qquad J_{ab}(\ell)=P_{ab}(\ell).}
\tag{2}
\]

Here \(\ell_0\) is applied componentwise. The summand \(a_i b\) has weight \(u+v-i-1\), and its mode in the commutator is exactly its zero mode. Grading makes every higher singular output zero. Thus \(P_{ab}\) is a polynomial of degree at most \(u+v-1\).

At height zero the **commutator** is zero, because the two zero modes act as scalars:

\[
P_{ab}(0)=0.
\]

The actual zero-height path is instead

\[
\boxed{J_{ab}(0)=\ell_0(a)\ell_0(b).}
\tag{3}
\]

It is not obtained by substituting zero in the positive-return polynomial. A complete compiled source with a zero middle grade must retain (3) separately.

Swapping the two actual modes gives

\[
\boxed{P_{ba}(x)=-P_{ab}(-x).}
\tag{4}
\]

This is an identity of the commutator polynomials, not a symmetry assumption about the full source.

## Self-return theorem without a primary hypothesis

Take \(a=b\) of weight \(w\). Equation (4) makes \(P_{aa}\) odd, of degree at most \(2w-1\). For \(0\le r<w\), define

\[
f_r(x)=\binom{x+r}{2r+1}.
\tag{5}
\]

Each \(f_r\) is odd: its numerator is
\(x\prod_{j=1}^{r}(x^2-j^2)\). Their distinct degrees show that they form a basis of this polynomial space. At integer heights \(1\le j\le w\),

\[
f_r(j)=0\quad(j\le r),\qquad f_r(r+1)=1.
\]

Thus their evaluation matrix is lower triangular with diagonal one over the integers. Define the actual source scalars recursively by

\[
\boxed{
A_0=J_{aa}(1),\qquad
A_r=J_{aa}(r+1)
-\sum_{s=0}^{r-1}\binom{r+1+s}{2s+1}A_s.}
\tag{6}
\]

Then the universal exact interpolation is

\[
\boxed{
J_{aa}(\ell)=
\sum_{r=0}^{w-1}\binom{\ell+r}{2r+1}A_r
\quad(\ell\ge1).}
\tag{7}
\]

There is no division in either conversion between actual returns and the coefficients \(A_r\). In particular, for any DVR fractional ideal \(I\),

\[
\boxed{
J_{aa}(\ell)\in I\text{ for every }\ell\ge1
\iff J_{aa}(1),\ldots,J_{aa}(w)\in I.}
\tag{8}
\]

The assertion requires no quasiprimary condition. All state coefficients, including the original scalar in each insertion, remain in the actual samples on the right.

The first coefficients illustrate the integral conversion:

\[
\begin{aligned}
A_0&=J_1,\\
A_1&=J_2-2J_1,\\
A_2&=J_3-4J_2+5J_1,\\
A_3&=J_4-6J_3+14J_2-14J_1.
\end{aligned}
\tag{9}
\]

For the preceding quasiprimary weight-two Casimir, \(A_0=\mathcal A\) and \(A_1=\mathcal B\) recover the previous result. For a general weight-two state, \(A_1\) is its actual vacuum product \(a_3a\), which need not equal its invariant norm. For weight three the first three actual self-returns suffice, even when \(L_1a\ne0\); no incorrect primary replacement is needed.

### A fixed finite source window

Suppose only heights \(1\le\ell\le L\) occur in the supplied complete source. Terms with \(r\ge\ell\) vanish in (7), so its self-return block requires only the first \(\min(w,L)\) actual returns. This does not enlarge the module window.

For original coefficients \(z_\ell\), the entire weighted block is

\[
\boxed{
\sum_{\ell=1}^{L}z_\ell J_{aa}(\ell)
=\sum_{r=0}^{\min(w,L)-1}
\left(\sum_{\ell=1}^{L}
z_\ell\binom{\ell+r}{2r+1}\right)A_r.}
\tag{10}
\]

Collect these moments before taking a valuation. If the original coefficients are tame integral, the displayed change of presentation adds no scalar denominator. It does not prove that the individual actual observations are integral.

If the zero-height path occurs, append its original coefficient times \(\ell_0(a)^2\). It is not removed by (10).

## Both mixed orientations by integer Newton interpolation

Put \(N=u+v-1\). Since \(P_{ab}(0)=0\), its ordinary forward differences at zero are

\[
\boxed{
B_k=\sum_{j=1}^{k}(-1)^{k-j}\binom{k}{j}J_{ab}(j),
\qquad 1\le k\le N.}
\tag{11}
\]

The polynomial identity and its opposite orientation are

\[
\boxed{
\begin{aligned}
J_{ab}(\ell)&=\sum_{k=1}^{N}\binom{\ell}{k}B_k,\\
J_{ba}(\ell)&=-\sum_{k=1}^{N}\binom{-\ell}{k}B_k.
\end{aligned}}
\tag{12}
\]

All generalized binomial coefficients at integer arguments are integers. Consequently both positive-height families lie in a specified fractional ideal exactly when the first \(N\) samples of one orientation do. This statement uses the actual opposite return (4), not a division of symmetric and antisymmetric combinations by two.

For a full original weighted combination, the coefficient of \(B_k\) is

\[
\sum_{\ell}
\left[z^{ab}_\ell\binom{\ell}{k}
-z^{ba}_\ell\binom{-\ell}{k}\right].
\tag{13}
\]

The zero-grade contribution remains
\((z^{ab}_0+z^{ba}_0)\ell_0(a)\ell_0(b)\).

The \(N\) sample heights in (11) must fit the supplied physical window if this compression is used without changing that window. If they do not, apply Newton interpolation separately to each orientation's consecutive prefix \(1,\ldots,L\), using differences through order \(\min(N,L)\), or retain the original rows. Do not truncate the common opposite-orientation formula at order \(L<N\): its negative-height binomial coefficients need not vanish. Arbitrary gapped sample sets do not give the same integral conversion. There is no automatic authorization to adjoin larger physical grades. For the actual weight-two/weight-three Casimir pair, additional reflection and descendant identities reduce the mixed samples further; those identities are separate input to this general theorem.

## Insertions and higher target spaces

The proof uses the physical lowest-space condition to kill the reverse product in (2). On a higher seed grade, a return is not automatically its commutator, and the reverse path must remain. On a multidimensional lowest space, the mixed constant is the actual operator
\([o(a),o(b)]\); with an insertion \(K\), its trace
\(\operatorname{Tr}(K[o(a),o(b)])\) need not vanish. Such a presentation needs this additional constant sample.

The self-commutator remains odd for any linear observation, but this fact alone does not remove a nonzero reverse path or an insertion commutator. No mark is moved in (1)–(13).

## What this does and does not canonically compress

For specified actual neutral states \(a,b\), the sampled observations and the interpolation identities are intrinsic. In contrast, the coefficient assigned to a chosen low-weight pair after expressing the *complete charged source* through collision rows can depend on the selected finite compiler. Locality relations mix those rows. The interpolation theorem keeps every row of whichever complete presentation is used; it does not construct a quotient in which all higher Casimirs may be discarded.

Thus (10) and (13) give exact finite moments once the actual complete source coefficients are supplied. They complement the complete compiler and its boundary/source records. They do not prove a universal valuation bound for those moments or solve the Lin–Pei divisibility problem.

## Reproducible verification

The retained [neutral-return verifier](../script/check-neutral-return.py) derives an independent family of observations from actual Hasse derivatives of the stress field. It uses the physical lowest weight \(h-n/m\), central charge \(24h\), and the Virasoro commutator, including nonquasiprimary derivative inputs and fractional input scalars. The [record](../output/neutral-return-check.json) checks 96 self-return families, 300 mixed families, 192 fixed-window prefixes, and fractional-ideal equivalence at both arithmetic primes. The written proof above supplies the all-weight theorem; these finite tests verify its indexing, inverse conversion and normalization.

The [actual source moment calculation](actual-weight-two-moments.md) shows explicitly why the distinct issue of selecting a low-neutral block must retain its companion rows. The [weight-three calculation](neutral-odd-source.md) gives the stronger six-observation specialization for the original \(C_2,C_3\) pair, using only sample heights one through three.

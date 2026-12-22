# An absolute vertical budget for an irreducible boundary pencil

Date: 2026-10-28, Asia/Shanghai. Status: proved new allocation/discriminant budget and terminal topology; the whole-path Hodge consequence uses the source unit's stated MMP and semistable-path topology lemmas. No universal Calabi–Yau degeneration theorem is asserted.

## Hypothesis and conclusion

Use the smooth projective semistable K3-path setting from the source, with rationally connected caps and strict projective Calabi–Yau general fiber. The two ordinary cap MMPs are selected by one actual ample rational divisor on the central path. Assume:

1. Both terminal Mori contractions \(f_i:W_i\to B_i\) are conic fibrations and both actual boundary maps \(h_i:S\to B_i\) are finite.
2. Their deck involutions preserve one primitive nef genus-one fiber class \(F\) on the common K3.
3. Both involutions act nontrivially on the base of its pencil \(p:S\to\mathbb P^1\).
4. Every fiber of \(p\) is irreducible.

Then the total original cap/link occurrence mass and weighted normalization genus satisfy
\[
\boxed{M\le8,\qquad G\le8.} \tag{IP1}
\]
This includes every repeated occurrence and all whole-fiber multiplicities. More precisely, if
\[
R_i\equiv\ell_iF,\qquad h_i^*\Delta_i\equiv\theta_iF
\]
are the complete ramification and discriminant pullback classes, then
\[
\boxed{2M+\theta_1+\theta_2\le4(\ell_1+\ell_2)\le16,\qquad
\ell_i\in\{1,2\},\quad\theta_i\ge0.} \tag{IP2}
\]
The terminal models have
\[
\boxed{\rho(B_i)=10,\qquad \rho(W_i)=11,\qquad b_3(W_i)=0.} \tag{IP3}
\]
Thus the source MMP/link topology argument gives a uniform bound for the Hodge numbers of every smoothing in this subclass. The involutions need not commute or generate a finite group.

The hypotheses concerning finite boundary maps, both nontrivial base actions, and irreducibility of every K3 fiber are all used. In particular this is not a bound for arbitrary reducible-fiber pencils.

## Source input

The source snapshot remains commit \(8fd695b4692cba500887221f9a827c61d0c0cb93\) of TheorySwampland/calabi-yau-threefold. The needed source formulas are:

* [Polarized cap MMP, (KPM4), (KPM19)–(KPM22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md): actual base terms, effective increments, and complementary allocation.
* [Conic base, (CB6) and (CB19)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md): discriminant identity and smoothness off the Du Val boundary.
* [Fano-terminal path, (FT23)–(FT41)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md): fixed index, MMP topology, source-depth estimate, and smoothing formula.

The new [common-pencil surface-fiber theorem](common-pencil-cap-fiber.md) gives, under hypotheses 1–3,
\[
F n_i=0,\qquad \Delta_i\cdot G_i=0,
\]
and shows that every cap/link occurrence is vertical for \(p\). Here \(G_i\) is a general fiber of the descended genus-one fibration \(g_i:B_i\to\mathbb P^1\), with \(h_i^*G_i\sim2F\).

## All vertical primes, including whole fibers

A vertical prime on \(S\) is an irreducible component of a fiber of \(p\). Under hypothesis 4 it is the whole reduced fiber. There are no multiple fibers: a fiber \(mC\) would give \(F=m[C]\), contrary to primitivity if \(m>1\). Consequently every vertical prime is numerically and linearly equivalent to \(F\).

The two actual effective allocations can therefore be written numerically as
\[
A_1=n_1+b_1-b_2\equiv\alpha_1F,\qquad
A_2=n_2+b_2-b_1\equiv\alpha_2F,
\quad \alpha_i\ge0. \tag{IP4}
\]
The coefficients are the full sums of the allocated occurrences, so
\[
\alpha_1+\alpha_2=M. \tag{IP5}
\]
There is no passage from multiplicity to support size.

Likewise \(\Delta_i\) is vertical for \(g_i\). Its pullback is an effective vertical divisor on \(S\), so
\[
h_i^*\Delta_i\equiv\theta_iF,\qquad \theta_i\ge0. \tag{IP6}
\]
This retains its complete divisor coefficient, including ramified or multiple-fiber contributions.

The ramification divisor \(R_i\) is a union of fixed curves of the involution. Since the action on the pencil base is nontrivial, a fixed curve is contained in one of the two fibers over its fixed base points. Under irreducibility, such a fixed curve must be an entire fiber. Fixed curves of an involution of a smooth K3 are smooth, so these are smooth elliptic fibers. Each has ramification coefficient one. Thus
\[
R_i\equiv\ell_iF,\qquad \ell_i\in\{0,1,2\}.
\]
The case \(\ell_i=0\) is impossible: an étale finite quotient of \(S\) has torsion canonical class, whereas \(B_i\) is rational. Hence
\[
\ell_i\in\{1,2\}. \tag{IP7}
\]

## Strict positivity supplied by the actual polarization

The actual normalized base terms satisfy \(\sigma_i^*b_i=b_i\) and are nef. Intersecting (IP4) with \(F\), using \(F n_i=0\), gives
\[
F b_1=F b_2=:u. \tag{IP8}
\]

For the argument below it is essential that \(u>0\); nefness alone would not establish this. The source polarized MMP gives
\[
H_i=t_i n_i+B_i-E_i,
\]
where \(H_i\) is the restriction of the actual initial ample cap divisor, \(E_i\) is effective, and \(b_i=B_i/\Theta\) for the same positive joint normalization \(\Theta\). Therefore
\[
B_iF=H_iF+E_iF>0.
\]
Here \(H_iF>0\) by ampleness and \(E_iF\ge0\) by nefness; in this all-vertical branch the latter intersection actually vanishes. Thus
\[
u>0. \tag{IP9}
\]

This step is why an arbitrary pair of unrelated nef classes would not suffice for the theorem.

## Exact energy identity

The finite-cover full discriminant identity from [the preceding note](full-discriminant-allocation.md) is
\[
n_i+\sigma_i^*n_i
=4R_i-h_i^*\Delta_i
\equiv(4\ell_i-\theta_i)F. \tag{IP10}
\]
Pair it with the invariant base term \(b_i\):
\[
2b_i n_i=(4\ell_i-\theta_i)u. \tag{IP11}
\]

Now sum the two allocations paired with their own base terms. By (IP4)–(IP5),
\[
\begin{aligned}
uM
&=b_1A_1+b_2A_2\\
&=b_1n_1+b_2n_2+(b_1-b_2)^2\\
&=u\left(2(\ell_1+\ell_2)-\frac{\theta_1+\theta_2}{2}\right)
 +(b_1-b_2)^2.
\end{aligned} \tag{IP12}
\]
The difference \(b_1-b_2\) is orthogonal to \(F\) by (IP8). The intersection form on the orthogonal complement of a nonzero nef isotropic class is negative semidefinite, so
\[
(b_1-b_2)^2\le0.
\]
Dividing (IP12) by the strictly positive \(u\) gives the sharper exact identity
\[
2M+\theta_1+\theta_2
=4(\ell_1+\ell_2)
 +\frac{2(b_1-b_2)^2}{u}
\le4(\ell_1+\ell_2)\le16. \tag{IP13}
\]
This proves (IP2) and \(M\le8\).

Every vertical prime is an irreducible fiber of arithmetic genus one, so its normalization has genus at most one. The full weighted genus therefore satisfies \(G\le M\le8\). This proves (IP1), including contributions from smooth elliptic fibers repeated arbitrarily many times in the original list.

## Discriminant degree

The finite ramification formula is
\[
h_i^*(-K_{B_i})=R_i\equiv\ell_iF.
\]
Together with (IP6), injectivity of numerical pullback under a finite morphism gives
\[
\Delta_i\equiv-\frac{\theta_i}{\ell_i}K_{B_i}. \tag{IP14}
\]
Hence for a bounded very ample base divisor \(H_{B_i}\) supplied by the source bounded-base theorem,
\[
H_{B_i}\Delta_i
=-\frac{\theta_i}{\ell_i}H_{B_i}K_{B_i}
\le16(-H_{B_i}K_{B_i}). \tag{IP15}
\]
The right side is uniformly bounded by the source base theorem and hyperplane adjunction. This already supplies bounded discriminant topology and the needed terminal Betti bound. It does not discard the whole-fiber coefficient \(\theta_i\).

In this subclass the terminal Betti number can actually be computed exactly, as follows.

## Terminal topology

The branch locus of \(h_i\) is the disjoint union of the one or two smooth elliptic images of the fixed fibers. Its Euler characteristic is zero. The finite double-cover Euler formula gives
\[
24=e(S)=2e(B_i)-e(\operatorname{Branch}(h_i))=2e(B_i).
\]
Thus \(e(B_i)=12\). Smooth rationality gives
\[
\rho(B_i)=b_2(B_i)=e(B_i)-2=10. \tag{IP16}
\]

Every fiber support of \(g_i\) is irreducible. Indeed its inverse image on \(S\) is either one irreducible pencil fiber or two such fibers exchanged by \(\sigma_i\). Their quotient has one irreducible support. Therefore distinct vertical prime curves on \(B_i\) are supported in distinct fibers and are disjoint.

For any such prime \(C\), its finite pullback is numerically a positive multiple of \(F\). Hence
\[
C^2=0,\qquad K_{B_i}C=0,
\]
by finite pullback and \(h_i^*(-K_{B_i})=\ell_iF\). Adjunction gives \(p_a(C)=1\).

The discriminant of a conic bundle with smooth total space and smooth surface base is nodal. Here is the local point used. A rank-two conic gives a smooth discriminant point. At a rank-one conic, smoothness of the total space requires the two first-order binary quadrics in the base directions to have no common zero; their determinant is then a nondegenerate quadratic form in those two base directions. Thus a rank-one conic corresponds to an ordinary node. Rank zero is excluded by the one-dimensional-fiber condition. This also follows from the local conic presentation in [Mori–Prokhorov, Corollary 2.4.2](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-13.pdf).

Each component of the reduced \(\Delta_i\) is consequently either a smooth elliptic curve or a rational curve with one node: its arithmetic genus is one, and its only allowed singularities are nodes. Since different components are disjoint, if \(\nu_i\) is the number of discriminant nodes,
\[
e(\Delta_i)=\nu_i. \tag{IP17}
\]

A smooth conic has Euler characteristic two, a rank-two conic has Euler characteristic three, and the reduced rank-one conic has Euler characteristic two. Stratification by these fiber types gives
\[
e(W_i)=2e(B_i)+e(\Delta_i)-\nu_i=24. \tag{IP18}
\]
The Mori property gives \(\rho(W_i)=\rho(B_i)+1=11\). Since \(W_i\) is smooth and rationally connected, \(b_1=b_5=0\) and \(b_2=b_4=\rho(W_i)\). Hence
\[
b_3(W_i)=2+2\rho(W_i)-e(W_i)=0.
\]
This proves (IP3). The exact topology calculation is consistent with, but stronger than, the bounded-discriminant-degree argument.

## Whole-path consequence

The source terminal-MMP transport needs only a coefficient budget, a weighted genus budget, and bounds on terminal Betti numbers. These are now
\[
M\le8,\quad G\le8,\quad b_2(W_i)=11,\quad b_3(W_i)=0.
\]
Every divisorial MMP step consumes at least \(1/r\) of the original mass, so there are at most \(8r\) such steps in both cap programs together. The source-depth bound therefore also has the fixed ceiling \(8r\).

For example define
\[
Q_*=\max_{0\le d\le8r}D'_d+2+19\cdot119,
\]
using precisely the source's point-contraction constants \(D'_d\). The source cohomological transport and smooth-link formula then give the deliberately coarse uniform bounds
\[
h^{1,1}(X_t)\le29+8r,\qquad
h^{2,1}(X_t)\le29+4rQ_*. \tag{IP19}
\]
For the first inequality, the cap second Betti sum is at most \(22+8r\), and the link defect contributes at most eight before the usual subtraction of one. For the second, terminal third Betti numbers vanish, total genus contributes at most eight to \(h^{2,1}\), point steps contribute at most \(4rQ_*\), and the K3 restriction formula contributes at most 21. Repeated roots and the unrestricted number of zero-defect links are handled exactly as in the source formula.

No explicit numerical value of \(D'_d\), and no independent reproof of the source terminal-MMP topology lemma, is claimed. The new input closing this subclass is the absolute inequality (IP13).

## Scope and remaining case

This is a uniform whole-path result for an irreducible common boundary pencil with two nontrivial deck actions on its base. It works with an infinite generated involution group as well as with a finite one. It neither assumes nor produces a fibration of the Calabi–Yau smoothing.

For a reducible pencil fiber, vertical primes are individual components rather than multiples of \(F\); the replacement \(A_i=\alpha_iF\) fails, and the left side of (IP12) no longer equals \(uM\). This is a concrete remaining obstruction. The full trace still retains root-component terms, and none may be suppressed. The present result does not bound that general reducible-fiber case or produce a suitable degeneration for an arbitrary strict projective Calabi–Yau threefold.


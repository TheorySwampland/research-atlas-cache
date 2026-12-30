# A weighted root budget for reducible common K3 pencils

Date: 2026-10-28 (Asia/Shanghai). Result: unconditional *weighted* occurrence budget, absolute normalization-genus budget, and complete reduced-discriminant-pullback mass budget for reducible fibres under the two-nontrivial-base-action finite-boundary hypotheses. Absolute mass of actual root occurrences remains unproved.

## Setting and notation

Use the actual common genus-one K3 pencil \(p:S\to\mathbf P^1\), smooth conic endpoint maps \(h_i:S\to B_i\) of degree two, nonsymplectic involutions \(\sigma_i\), and *both* nontrivial actions on the pencil base, as in [common-pencil-cap-fiber.md](common-pencil-cap-fiber.md). The two cap MMPs are selected from the **same actual central ample polarization**. The source's complementary effective allocations, including every repeated cap/link occurrence, are
\[
A_1\equiv n_1+b_1-b_2\ge0,\qquad
A_2\equiv n_2+b_2-b_1\ge0,\qquad
A_1+A_2\equiv n_1+n_2.
\tag{RW1}
\]
Here the \(A_i\) denote the actual effective occurrence divisors and the congruences are numerical; \(b_i\) are nef, \(\sigma_i\)-invariant normalized base classes, and \(n_i\) are normal classes. Define the mass \(M(A)=\sum c_C\) and weighted normalization genus \(G(A)=\sum c_Cg(C^\nu)\) using **each occurrence**, not just reduced support.

From the paired [cap-fibre theorem](common-pencil-cap-fiber.md), \(F n_i=0\), \(F A_1=F A_2=0\), and both discriminants \(\Delta_i\subset B_i\) are vertical. Nefness of \(F\) and actual effectiveness of the \(A_i\) imply every prime in each allocation is vertical. Set
\[
U_i:=h_i^*\Delta_i\ge0,\qquad
R_i:=\operatorname{Fix}(\sigma_i)_{\rm div}\ge0.
\tag{RW2}
\]
Here \(U_i\) is the **whole pullback**, not a strict transform. It is effective and vertical; \(R_i\) is reduced and vertical.

The actual central polarization implies, exactly as in [irreducible-pencil-vertical-budget.md](irreducible-pencil-vertical-budget.md),
\[
F b_1=F b_2=:u>0.
\tag{RW3}
\]
The argument uses \(H_i=t_i n_i+B_i-E_i\) with \(H_i\) ample and \(E_i\) effective: \(B_iF=H_iF+E_iF>0\) and the same positive joint normalization for \(b_i\). Positivity is not inferred from nefness alone.

## A signed-free energy identity

The complete finite double-cover trace formula reads
\[
n_i+\sigma_i^*n_i=4R_i-U_i.
\tag{RW4}
\]
Pair with the \(\sigma_i\)-invariant \(b_i\), and put \(D=b_1-b_2\). This gives
\[
2b_i n_i=4b_iR_i-b_iU_i,\qquad
b_1A_1+b_2A_2=\sum_i b_in_i+D^2.
\]
Because \(DF=0\), Hodge index makes \(D^2\le0\). Therefore the following is an **exact** equality of nonnegative terms:
\[
\boxed{
\frac{b_1A_1+b_2A_2}{u}
+\frac{b_1U_1+b_2U_2}{2u}
+\frac{-D^2}{u}
=\frac{2(b_1R_1+b_2R_2)}{u}.
}
\tag{RW5}
\]
Each nontrivial involution of the pencil base has exactly two fixed points. The fixed divisors of \(\sigma_i\) lie over them, and their reduced coefficients are at most the corresponding full-fibre multiplicities. Coefficientwise,
\[
R_i\le p^{-1}(t_i^+)+p^{-1}(t_i^-).
\]
Consequently \(b_iR_i\le2u\). The useful universal inequality is
\[
\boxed{
\frac{b_1A_1+b_2A_2}{u}
+\frac{b_1U_1+b_2U_2}{2u}
+\frac{-D^2}{u}\le8.
}
\tag{RW6}
\]
No finite deck-group, equal fibre-component profile, or componentwise ample lower bound is used. The quadratic penalty \(-D^2/u\) must **not** be dropped when asserting an equality.

## The finite affine-root locus

Let \(\mathscr R\) be the set of all irreducible components of *reducible* fibres of \(p\); its members are smooth rational \((-2)\)-curves. If \(m_t\ge2\) is the number of reduced components of the fibre over \(t\), the vertical intersection matrices have one radical direction \(F\) per fibre. Their finite root lattices are independent in \(F^\perp/\mathbf RF\), while an ample class has positive intersection with \(F\). Thus
\[
\sum_{t:\,m_t\ge2}(m_t-1)\le \rho(S)-2\le18,\qquad
\boxed{\#\mathscr R=\sum_{m_t\ge2}m_t\le36.}
\tag{RW7}
\]
This is the lattice/negative-fibre lemma, not an assumption that the whole affine union is negative definite. Every vertical prime **outside** \(\mathscr R\) is an irreducible whole fibre (possibly nodal or cuspidal) and is linearly equivalent to \(F\). Its normalization genus is at most one. Each root in \(\mathscr R\) has normalization genus zero.

Write \(A_{\rm irr}\) for the occurrence sublist supported on irreducible whole fibres, and \(A_{\rm root}\) for occurrences on \(\mathscr R\). Since \(b_iF=u\), the first term of (RW6) contains the entire \(M(A_{\rm irr})\). Hence
\[
\boxed{M(A_{\rm irr})\le8,\qquad G(A_1+A_2)\le8.}
\tag{RW8}
\]
The *full weighted normalization genus* of the cap/link list is therefore uniformly bounded even in the reducible-fibre case. The possible divergence of the **coefficient mass** is entirely confined to repeated appearances of at most 36 specific rational root curves. This distinction prevents counting infinitely many smooth fibres as a source of genus blowup.

## The complete discriminant pullback

The second term of (RW6) gives
\[
\frac{b_1U_1+b_2U_2}{u}\le16.
\tag{RW9}
\]
Every nonroot prime in \(U_i\) is the whole irreducible fibre \(F\), so its *total coefficient mass* in \(U_1+U_2\) is at most 16. Every root \(C\in\mathscr R\) occurs in each full \(U_i=h_i^*\Delta_i\) with coefficient at most two: \(\Delta_i\) is reduced on the smooth \(B_i\), while \(h_i\) is a finite double cover of smooth surfaces, and the generic ramification index along a prime is 1 or 2. A single \(C\) cannot map generically to two different base components. Hence
\[
\boxed{\sum_i M(U_i)\le16+2\cdot2\cdot36=160,\qquad
\sum_i G(U_i)\le16.}
\tag{RW10}
\]
These bounds retain **every** component and coefficient of the total discriminant pullback, including fibres exchanged by an involution. They are not degree bounds for an arbitrary ambient polarization, and they do not bound the root coefficients of \(A_i\).

As a separate topological improvement, [reducible-pencil-topology.md](reducible-pencil-topology.md) proves \(b_3(W_i)\le48\), independently of (RW10), using node lifting and the 24-point singular-fibre budget. Thus in this broader common-pencil class the ingredients still missing from the source whole-path Hodge argument have been reduced to \(M(A_{\rm root})\), not normalization genus or terminal \(b_3\).

## A precise sufficient separation condition

For any fixed \(\varepsilon\in(0,1]\), assume the actual nef normalized base classes satisfy
\[
b_i C\ge\varepsilon u
\quad\text{for every }C\in\mathscr R
\text{ that occurs with positive coefficient in }A_i.
\tag{RW11}
\]
It suffices to impose this on every root for both \(i\), whether or not it occurs. For nonroot occurrences the ratio \(b_iC/u\) is exactly one. Hence (RW6) yields
\[
\boxed{M(A_1+A_2)\le8/\varepsilon,\quad
G(A_1+A_2)\le8,\quad b_3(W_i)\le48.}
\tag{RW12}
\]
Together with the source's stated terminal-MMP and semistable-path transport lemmas, this gives a uniform whole-path Hodge bound **for any subfamily with a fixed positive \(\varepsilon\)** and the stated actual degeneration. Its bound depends on \(\varepsilon\), not on the chosen K3 or pair of involutions.

It is **not** established that (RW11) holds with a universal \(\varepsilon\) for the actual MMP base classes. Finiteness of \(h_i\), or nefness of \(b_i\), by itself gives no uniform positive lower bound for the ratios \(b_iC/u\). In particular, replacing \(b_i\) by an unrelated specially balanced ample divisor would invalidate (RW5), because the effective allocations in (RW1) are linked to the *actual* joint polarization. The unresolved mass issue is a genuine componentwise affine-root problem.

## Imported input and scope

The full trace, effective allocations, and central polarization relation come from [the pinned conic-base note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) and [the pinned polarized cap note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md), at their stated source hypotheses. The Kodaira root and fibre facts are in [Huybrechts, Chapter 11, §§1--2](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The conditional whole-path consequence uses the [pinned terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md). These imported inputs have not been independently re-proved; no unrestricted CY Hodge bound or universal K3 degeneration is claimed.

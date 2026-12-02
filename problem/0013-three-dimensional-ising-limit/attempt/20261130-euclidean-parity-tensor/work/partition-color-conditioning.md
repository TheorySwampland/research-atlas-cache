# Conditioning of the partition-to-color encoding

**Status.** Exact finite combinatorics. Fewer than \(n\) colors cannot encode all partitions of an \(n\)-point interface, while \(q\ge n\) makes the raw equality-color tensor injective. For unrestricted partition laws, however, the marked two-terminal connection functional has a factorial worst-case Lipschitz constant in uniform color-coordinate error. This is an obstruction to a uniform linear stability bound in that norm; it is not an impossibility theorem for structured laws, other error norms, or fixed-tolerance nonlinear recovery. No critical Ising lower bound is proved.

## 1. The partition zeta transform

Let \(\Pi_n\) be the lattice of set partitions of \([n]\), ordered by refinement: \(\rho\le\pi\) means every block of \(\rho\) is contained in a block of \(\pi\). For a partition \(\pi\) and a coloring \(c\in[q]^n\), define
\[
P_\pi(q)(c)=\mathbf1_{\{c\text{ is constant on every block of }\pi\}}.
\]
Write \(\operatorname{Eq}(c)\) for the equality partition of the coloring. The raw color embedding of a probability law \(\mu\) on \(\Pi_n\) is
\[
R_q(\mu)(c)=\sum_{\pi\in\Pi_n}\mu(\pi)P_\pi(q)(c)
            =g_\mu(\operatorname{Eq}(c)),
\qquad
g_\mu(\rho)=\sum_{\pi\le\rho}\mu(\pi).
\tag{1}
\]
Thus \(R_q\) is exactly the zeta transform of the partition law, evaluated only at equality patterns realized by \(q\) colors.

If \(q<n\), no coloring has \(n\) distinct colors. The number of observable equality patterns is
\(\sum_{j=1}^{q}S(n,j)<|\Pi_n|\), so \(R_q\) is not injective on partition laws.

If \(q\ge n\), every partition is realized by a coloring, and Möbius inversion gives
\[
\mu(\pi)=\sum_{\rho\le\pi}\mathfrak m(\rho,\pi)g_\mu(\rho),
\qquad
\mathfrak m(\rho,\pi)
=\prod_{B\in\pi}(-1)^{k_B-1}(k_B-1)!,
\tag{2}
\]
where \(k_B\) is the number of \(\rho\)-blocks contained in \(B\). Hence high color count restores algebraic injectivity.

## 2. Exact condition number for the marked connection event

Fix two distinguished terminals \(a,b\). The event of interest is
\[
J_{ab}(\pi)=\mathbf1_{\{a,b\text{ belong to the same block of }\pi\}}.
\]
Combining (1) and (2),
\[
\mathbb E_\mu J_{ab}
=\sum_{\rho\in\Pi_n}\widehat J_{ab}(\rho)g_\mu(\rho),
\qquad
\widehat J_{ab}(\rho)
=\sum_{\pi\ge\rho}\mathfrak m(\rho,\pi)J_{ab}(\pi).
\tag{3}
\]

**Lemma.** If \(a,b\) are already in the same block of \(\rho\), then
\[
\widehat J_{ab}(\rho)=\mathbf1_{\{\rho=\hat1\}},
\]
where \(\hat1\) is the one-block partition. If they are in different blocks and \(m=|\rho|\), then
\[
\boxed{\widehat J_{ab}(\rho)=(-1)^{m-1}(m-2)!.}
\tag{4}
\]

*Proof.* In the first case every coarsening of \(\rho\) already joins \(a,b\), so the Möbius sum over the interval \([\rho,\hat1]\) is zero unless the interval is a singleton. In the second case the interval is the partition lattice on the \(m\) blocks of \(\rho\), with two distinguished elements. The Möbius value of a partition is the signed sum of permutations having that partition as their cycle partition. Therefore (4) is the signed sum of permutations in \(S_m\) in which the two distinguished elements lie in the same cycle. If that cycle uses \(k\) additional elements, its sign is \((-1)^{k+1}\), and there are \((k+1)!\) cyclic orders. The remaining permutation has signed sum zero unless zero or one elements remain. The two surviving terms, for \(k=m-2,m-3\), sum to \((-1)^{m-1}(m-2)!\). \(\square\)

Let \(S(n,m)\) denote a Stirling number of the second kind. There are
\(S(n,m)-S(n-1,m)\) partitions with \(m\) blocks in which \(a,b\) are separate. It follows that the exact \(\ell^1\)-norm of the decoder coefficients is
\[
\boxed{
K_n:=\sum_{\rho}|\widehat J_{ab}(\rho)|
=1+\sum_{m=2}^{n}
  [S(n,m)-S(n-1,m)](m-2)! .
}
\tag{5}
\]

For probability laws \(\mu,\nu\), the top coordinate satisfies
\(g_\mu(\hat1)=g_\nu(\hat1)=1\). Thus its decoder coefficient drops out of their difference, and
\[
\boxed{
|\mathbb E_\mu J_{ab}-\mathbb E_\nu J_{ab}|
\le (K_n-1)\,
\|R_q(\mu)-R_q(\nu)\|_\infty,
\qquad q\ge n .
}
\tag{6}
\]
The constant \(K_n-1\) is sharp: choose the signs of the non-top coordinates \(g_\mu-g_\nu\) to match the signs in (4), invert the zeta transform, and scale the resulting zero-mass signed measure around a strictly positive probability law. Therefore (6) is the exact local Lipschitz condition number of the marked connection functional in the raw color coordinates.

In particular,
\[
K_n-1\ge(n-2)!,
\qquad
\log(K_n-1)\ge(n-2)\log(n-2)-O(n).
\tag{7}
\]
The full asymptotic can also be read from the exponential generating function. Put
\(A_n=\sum_{m=2}^{n}S(n,m)(m-2)!\), so \(K_n-1=A_n-A_{n-1}\). Then
\[
\sum_{n\ge0}A_n\frac{x^n}{n!}
=(2-e^x)\log(2-e^x)+e^x-1.
\]
Its nearest singularity is at \(x=\log2\), giving
\[
\boxed{
K_n-1\sim
\frac{2n!}{n(n-1)(\log2)^{n-1}}.
}
\tag{8}
\]
The first exact values are \(K_2-1=1\), \(K_3-1=3\), \(K_4-1=11\), \(K_5-1=51\), \(K_6-1=299\), and \(K_7-1=2163\).

## 3. What this says about the tensor-paper transfer

For \(q\ge n\), the tensor \(R_q(\mu)\) is a faithful algebraic encoding of the complete partition law. But any approximation to it in uniform coordinate error \(\varepsilon\) controls the marked connection probability only to error
\[
\varepsilon_{\mathrm{conn}}\le(K_n-1)\varepsilon.
\]
Thus the linear guarantee (6), with the top coordinate kept at one, requires \(\varepsilon\le\delta/(K_n-1)\) to certify event error at most \(\delta\). The sharp local condition number does not by itself establish a necessary precision for every fixed-tolerance recovery problem: positivity can restrict the size of a direction that realizes the local worst case. The direct decoder is a signed sum of \(K_n\) product-coordinate evaluations; its coefficient mass is not a stochastic normalization.

The Euclidean spectral theorem evaluates a shared \(q\)-valued label on a placed set \(S\) at price
\[
H(\Delta_S(q))=W(S)\log_2q,
\]
with \(W(S)\) the mean width. This is an algebraic price statement. It does not provide the coordinate error \(\varepsilon\) required above. In particular, for an effective interface with \(n\asymp R^2\) background classes, the worst-case linear guarantee demands accuracy exponentially small in \(R^2\log R\), even though the common-label price grows only like \(W(S)\log R\). No contradiction with the tensor theorem is involved: the missing quantity is the stability of the marked decoder, not the price of the encoded tensor.

This gives a sharp dichotomy for the generic color route:

* If \(q<n\), the encoding loses partition information exactly.
* If \(q\ge n\), it is injective but its marked connection readout has factorial condition number.

A known background can be contracted first. If that leaves only \(k\) distinct classes incident to the piece, the same theorem applies with \(k\) in place of \(n\). This is the useful exception: bounded effective interface size has a fixed decoder constant. It is consistent with the current attempt's source-quotient strategy, but it does not show that critical source records typically admit such an interface.

## 4. Consequence for problem 0013

The binary examples in [stochastic-partition-sewing.md](stochastic-partition-sewing.md) establish non-injectivity at small color count. The present result shows that increasing the color count is not a stable generic repair. The tensor-inspired route should therefore keep the partition basis and the marked join functional, or prove a source-weighted bound on the number of background classes after a legitimate reveal. It should not replace a large partition interface by a high-color tensor and assume that Euclidean price controls the recovered probability.

This is a finite exact obstruction and a refinement of the route diagnosis. It does not bound the original critical source-weighted average from below, does not establish a continuum limit, and does not prove non-Gaussianity.

## Verification

The Möbius coefficient formula, event-specific decoder, Stirling-number expression, and exact values through \(n=7\) are reproduced by [verify_partition_conditioning.py](../script/verify_partition_conditioning.py). The proof uses only the partition-lattice Möbius function and the cycle decomposition of permutations.

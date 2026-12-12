# A threefold estimate for every big nef polarization

**Status.** Proof below, pending independent review. This argument uses ordinary threefold results, with no numerical semiampleness conjecture and no rank theorem. Its purpose is to obtain the local positivity needed in the diagonal argument directly. It adapts the two-link argument in the [earlier minimum-volume note](https://github.com/ACACIA0047/calabi-yau-threefold/blob/6c94ae85aed1347994052877bfdab9eee6f09a1c/research/calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md) and the fibre thickening in [OpenAI, Uniform Pluricanonical Iitaka Fibrations, §6](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026/build/sections/scalar.tex). The two bounds are applied to the **same arbitrary covering family**, without taking its chain quotient. There is no claim of priority for the general principle of normalized positivity.

## Statement

Let $X$ satisfy [the question](../../problem.md). Suppose no smooth projective flop model has a morphism with connected fibres onto a normal projective curve or surface. Put

$$
d=\min\{\operatorname{vol}(M)^{1/3}: M\text{ integral, }|M|\text{ movable of positive dimension}\}.
$$

Here movable means no fixed prime. Given any big nef Cartier divisor $H$, put $q=(H^3)^{1/3}$ and $h=H/q$. Write $\gamma$ for the supremum of $\operatorname{ord}_x(s)/(kq)$ over $k\ge1$ and $0\ne s\in H^0(X,kH)$ at a very general $x$. This is finite by intersection with a sufficiently general complete intersection curve through $x$ of fixed ample multidegree. The countable collection of jet ranks has its generic values there.

For every algebraic covering family of integral curves of general $h$-degree $e$,

$$
\boxed{1\le\gamma\le 2e+d^{-1},\qquad 3e\gamma^2\ge1,\qquad d\ge1.}
\tag{1}
$$

In particular, $e>1/6$. For a very general point $x$,

$$
\boxed{\epsilon(h;x)\ge1/6.}
\tag{2}
$$

If $d\ge3$, (1) gives $e\ge1/3$ and (2) improves to $1/3$. The same statements hold for a big nef rational polarization by clearing denominators.

## Divisor degree

For a nonzero effective integral divisor $M$ with no fixed prime, an MMP of $(X,\eta M)$ with $\eta>0$ sufficiently small and rational is a sequence of flops. A negative divisorial step would force its prime into the fixed part, and sections are preserved through small maps. We use threefold termination and log abundance, smoothness of flops from smooth threefolds, and preservation of the canonical trivialization. On the final smooth model $M'$ is semiample. Its image has positive dimension, and the no-fibration hypothesis makes it three-dimensional. Thus $\operatorname{vol}(M)=(M')^3$ is a positive integer. A very ample system supplies an example. This proves existence of $d\ge1$. Only actual linear systems are used.

Concavity of $\operatorname{vol}^{1/3}$ and its differential at $H$ ([Boucksom–Favre–Jonsson, Theorem A](https://arxiv.org/abs/math/0608260)) give

$$
h^2M\ge \operatorname{vol}(M)^{1/3}\ge d.
$$

Every moving prime satisfies this estimate since $\operatorname{Pic}^0(X)=0$ makes all the members of a connected algebraic family linearly equivalent. In particular $h^2S\ge d$ for every integral surface $S$ through a very general point, by countability of Hilbert components. Consequently the locus

$$
\{z\in X:\operatorname{ord}_z(s)>kq/d\}
\tag{3}
$$

cannot contain a surface through such a point. Indeed a surface of generic order $a$ contributes $a h^2S$ to $h^2\operatorname{div}(s)=kq$, and all other contributions are nonnegative.

## Two successive curves

Choose a two-dimensional family of distinct curves of degree $e$ with dominant generically finite evaluation. To do this, take the image in the Hilbert scheme on a flat open. If necessary cut its projective closure by general very ample hypersurfaces until a generic evaluation fibre is cut to dimension zero. The boundary over the generic point has smaller dimension, so a dominating component with general parameter in the open remains. Normalize the incidence and shrink the parameter base $T$. In characteristic zero this yields

$$
X\xleftarrow{p}Y\xrightarrow{f}T
$$

with $T$ smooth, $f$ smooth proper with integral curve fibres $F_t$, and $p|_{F_t}$ the normalization of $C_t$. We may ensure $p$ is étale at the generic point of every remaining $F_t$, by generic étaleness and openness of $f$.

If $s$ is nonzero as above and has order $a$ at any point of $C_t$, its pullback has order at least $a$ at a preimage in $F_t$. Let $r$ be the generic order of $p^*s$ along $F_t$. Its initial normal coefficient is a nonzero section of

$$
(p^*kH)|_{F_t}\otimes\operatorname{Sym}^r(T_t^*T).
$$

Indeed the conormal is trivial, and the lower coefficients vanish identically by local freeness. One component is nonzero and vanishes to order at least $a-r$ at the chosen preimage. Its degree is $kqe$. This proves $r\ge a-kqe$, hence $\operatorname{ord}_w(s)\ge a-kqe$ at every $w\in C_t$ by generic étaleness and closedness. This step allows special points of the curve and positive-dimensional evaluation fibres.

Suppose $a/(kq)>2e+1/d$ at a very general $x$. Take a general $C_t$ with $x$ on it, using the generic point convention. Every good curve meeting $C_t$ is contained in (3), by the preceding argument twice. The family of such curves can have no positive-dimensional irreducible subfamily whose closure contains the parameter $t$, since the union would have dimension at least two and its closure would contain $C_t$ and $x$. Nor can there be a nonconstant family of curves meeting $C_t$ at a dense set of its points, for the same reason.

It follows that $p$ is quasi-finite at all points of a general $F_t$. Otherwise a positive-dimensional component of a point fibre through one of them gives the first forbidden subfamily, since a single normalization map is finite. Also $p$ has generic degree one. If its degree were greater, a general point of $C_t$ would lie on another member, since the normalization is generically one-to-one and the family parametrizes distinct curves. Varying this point gives the second forbidden family by constructibility and the finite intersection of two distinct curves. These arguments use general $t$ and $x$ simultaneously. If a jet order occurs very generally, it occurs on a dense open by the jet matrix, so one can choose them from the incidence in that order as well.

By Zariski's main theorem the quasi-finite open of the birational morphism $p$ embeds as an open subset of $X$. It contains the full general normalization fibre. Thus the rational map to a projective compactification of $T$ is regular along $C_t$ and constant there. Pull back a very ample system from that compactification on the domain of the rational map, taking closures of general members. This gives a nonzero movable system whose degree on $C_t$ is zero. It is big by the divisor argument, whereas a big divisor has positive degree on a general covering curve by Kodaira's lemma. The contradiction gives the upper bound for $\gamma$.

## A lower bound from the same curve

For $u\ge1$ let $uF_t$ denote the thickening by $I_{F_t}^u$ in $Y$. The conormal layers have ranks $1,\ldots,u$ because the base is a smooth surface. Hence

$$
h^0(uF_t,p^*kH)\le\binom{u+1}2(kqe+1).
$$

Given any real $b>\gamma$, take $u=\lceil bkq\rceil$. The restriction of ambient sections after pullback to this thickening is injective for very general $t$. Otherwise a nonzero section has order at least $u$ all along $C_t$ by generic étaleness. A general fibre meets the locus of generic jet rank at this fixed $(k,u)$, where such a section cannot exist. One may take different general parameters for different $k$.

The leading ambient section count is $k^3q^3/6+o(k^3)$. Comparison gives $1\le3b^2e$. Let $b\downarrow\gamma$. Counting ordinary jets at a point also gives $\gamma\ge1$. This completes (1). If $e\le1/6$ then $3e(2e+1)^2\le8/9$, impossible.

## From degrees to Seshadri constants

The bounds on covering families apply simultaneously outside a countable union of proper closed subsets by the Hilbert scheme. The degrees of all curves, surfaces and $X$ meeting its complement satisfy $h^i Z\ge(i/6)^i$ for $i=\dim Z\ge1$. Apply [Ein–Küchle–Lazarsfeld, Theorem 3.1, p. 208](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-42/issue-2/Local-positivity-of-ample-line-bundles/10.4310/jdg/1214457231.pdf#page=16) to $H$, rescaling the parameter by $q$. The stricter estimate when $d\ge3$ works identically. The result is at very general points. No lower bound at arbitrary points of a rigid divisor or an isolated rational curve has been used or obtained.

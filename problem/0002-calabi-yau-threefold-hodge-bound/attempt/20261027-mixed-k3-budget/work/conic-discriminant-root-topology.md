# Discriminant topology through unequal K3 contractions

Date: 2026-10-28 (Asia/Shanghai). Status: direct curve-topology argument, completing the finite-group, negative-orbit-root extension of the preceding endpoint budget. The terminal-MMP and semistable-smoothing statements retain their pinned source hypotheses and pending independent-review status. No universal degeneration theorem is asserted.

## Result and input

Use the actual semistable K3-path and conic endpoints of [orbit-root-discriminant-budget.md](orbit-root-discriminant-budget.md). In particular, the two deck involutions generate a finite group, and the union of the complete group orbits of their actual exceptional curves is negative definite. The two exceptional configurations may differ.

The budget note constructs a common integral nef and big divisor $q$ on the smooth K3 $S$, whose null curves form an ADE configuration $\mathcal E$ with at most $19$ components. It proves, for each reduced conic discriminant $\Delta_i$,

$$
q\cdot h_i^*\Delta_i\le 2T,
\qquad T=4|G|C_Z\le64C_Z.
\tag{DT1}
$$

Here $h_i^*\Delta_i$ is the effective $\mathbb Q$-Cartier total pullback. It includes components that disappear after contraction to the common quotient. The same note bounds the full occurrence mass and weighted genus.

The following result supplies the missing terminal topology.

**Theorem.** Under these hypotheses, the Euler characteristics and singular-point counts of the actual discriminants $\Delta_i\subset B_i$ are uniformly bounded. Consequently the terminal third Betti numbers, and then the smoothing Hodge numbers in the specified semistable-path class, are uniformly bounded.

The proof does not require the induced maps from $B_i$ to the common contracted quotient $Z$ to be finite, or the common nef divisor to be ample on either original base. Instead it keeps the strict transform of each discriminant on the smooth involution quotient and measures its contacts with the curves contracted to the actual base.

The imported conic and MMP facts are precisely the discriminant identity, terminal singularity/index bounds, conic-fiber topology and terminal Betti identities in the pinned [conic-base note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) and [terminal path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md). Curve normalization and quotient calculations are proved below.

## A reduced-curve estimate on the K3

Let $q$ be any integral nef and big divisor on a smooth projective K3 surface, with $q^2\ge2$. Its null primes are rational $(-2)$-curves in a negative-definite configuration of rank at most $19$.

Fix an integer $L\ge0$ and define

$$
K_L=L+19,
\qquad Q_L=\left\lceil\frac{L^2}{4}\right\rceil+K_L.
\tag{DT2}
$$

For a reduced curve $C=\bigcup_{j=1}^k C_j$, let $g_\nu(C)$ be the sum of the genera of its normalization components, and let

$$
\delta(C)=\dim_{\mathbb C}H^0\bigl(C,\nu_*\mathcal O_{C^\nu}/\mathcal O_C\bigr)
\tag{DT3}
$$

be its total normalization defect. If $q\cdot C\le L$, then

$$
k\le K_L,
\qquad g_\nu(C)\le Q_L,
\qquad \delta(C)\le Q_L.
\tag{DT4}
$$

Indeed, each non-null prime has positive integral $q$-degree, so there are at most $L$ of them; there are at most $19$ null primes. Hodge index and adjunction give

$$
C^2\le\frac{(q\cdot C)^2}{q^2}\le\frac{L^2}{2},
\qquad p_a(C)=1+\frac{C^2}{2}.
\tag{DT5}
$$

The normalization exact sequence, valid also for a disconnected reduced curve, yields

$$
\delta(C)=p_a(C)-1+k-g_\nu(C)
=\frac{C^2}{2}+k-g_\nu(C)
\le\frac{L^2}{4}+K_L.
\tag{DT6}
$$

For the genus bound apply adjunction to each prime. Negative primes have genus zero. For the remaining primes, summing the individual Hodge-index inequalities gives

$$
g_\nu(C)\le k+\frac{1}{2q^2}\sum_j(q\cdot C_j)^2
\le K_L+\frac{L^2}{4}.
\tag{DT7}
$$

Every singular point of a reduced curve contributes at least one to $\delta$, and if the normalization has $r_x$ points above $x$, then $r_x-1\le\delta_x$. Thus (DT4) controls both singular points and the branch-identification cost in Euler characteristic.

There is a useful contact version. If $\mathcal E_0\subset\mathcal E$ is reduced and has no component in common with $C$, the same bound applies to $C\cup\mathcal E_0$, because its $q$-degree is still at most $L$. The union formula gives

$$
\delta(C\cup\mathcal E_0)
=\delta(C)+\delta(\mathcal E_0)+C\cdot\mathcal E_0.
$$

Consequently

$$
\#(C\cap\mathcal E_0)
\le C\cdot\mathcal E_0\le Q_L.
\tag{DT8}
$$

This includes tangencies and intersections at singular points; local intersection multiplicities are retained.

## Finite quotient of the strict transform

Fix one endpoint and omit its subscript. The deck involution $\sigma$ is nonsymplectic. At a fixed point its linearization has eigenvalues $1,-1$, since its action on the holomorphic two-form is $-1$. It has no isolated fixed points, and its quotient

$$
\pi:S\longrightarrow\overline B=S/\langle\sigma\rangle
\tag{DT9}
$$

is smooth. The invariant morphism $h:S\to B$ factors as

$$
h=g\circ\pi,
\qquad g:\overline B\longrightarrow B
\tag{DT10}
$$

with $g$ birational. The surface $\overline B$ is rational, since $B$ is rational. Write $\mathcal E_h=\operatorname{Exc}(h)\subset\mathcal E$ and $F_g=\operatorname{Exc}(g)_{\mathrm{red}}$. The reduced inverse image of $F_g$ is exactly $\mathcal E_h$.

Let $\overline\Delta$ be the strict transform of $\Delta$ on $\overline B$, and put

$$
D=(\pi^{-1}\overline\Delta)_{\mathrm{red}}.
\tag{DT11}
$$

No component of $D$ belongs to $\mathcal E_h$. Every nonexceptional pullback coefficient of a reduced base divisor is at least one. Since $h^*\Delta$ is effective,

$$
q\cdot D\le q\cdot h^*\Delta\le 2T.
\tag{DT12}
$$

Take $L=\lceil2T\rceil$ in (DT2). The curve $D$ may contain roots in $\mathcal E\setminus\mathcal E_h$; those are counted in the allowance of $19$ null primes. They must not be discarded.

The reduced curve $\overline\Delta$ is the finite quotient $D/\langle\sigma\rangle$. Normalization commutes with this quotient. One can see this affine-locally: the invariant ring of the normalization is normal, finite over the invariant ring of the original curve, and has the same total fraction ring. It is therefore its normalization.

Apply finite pushforward and take invariants in

$$
0\longrightarrow\mathcal O_D
\longrightarrow\nu_*\mathcal O_{D^\nu}
\longrightarrow\mathcal Q_D\longrightarrow0.
\tag{DT13}
$$

In characteristic zero taking invariants is exact, by the averaging idempotent. Hence the normalization-defect sheaf of $\overline\Delta$ is $(\pi_*\mathcal Q_D)^\sigma$, and

$$
\delta(\overline\Delta)\le\delta(D)\le Q_L.
\tag{DT14}
$$

These invariant-ring facts can also be read in [Stacks, Group actions and integral closure](https://stacks.math.columbia.edu/tag/0BRE); the exactness argument here uses that $2$ is invertible. No equality of the two defects is asserted.

For each orbit of normalization components, the quotient is either a component isomorphic to one representative or a degree-two quotient of a smooth curve. Riemann–Hurwitz shows that its genus does not exceed the genus of that representative. Therefore

$$
\#\operatorname{Irr}(\overline\Delta)\le K_L,
\quad g_\nu(\overline\Delta)\le Q_L,
\quad \#\operatorname{Sing}\overline\Delta\le Q_L.
\tag{DT15}
$$

Using normalization to compute topological Euler characteristic gives the convenient bound

$$
|e(\overline\Delta)|\le2K_L+3Q_L.
\tag{DT16}
$$

## Return to the actual base

Let $P=g(F_g)$. Its cardinality is at most $19$: every component of $F_g$ is the image of a curve in $\mathcal E_h$, and $g$ contracts its connected configurations to points. It is an isomorphism away from $F_g$ and $P$.

Every point of $\overline\Delta\cap F_g$ has a preimage in $D\cap\mathcal E_h$. Formula (DT8) therefore gives

$$
\#(\overline\Delta\cap F_g)\le Q_L.
\tag{DT17}
$$

The map $\overline\Delta\to\Delta$ is proper and has finite fibers, since it has no contracted component. Thus it is finite and birational on every component, and their normalizations agree. Outside $P$ it is an isomorphism. Consequently

$$
\begin{gathered}
\#\operatorname{Irr}(\Delta)\le K_L,
\qquad g_\nu(\Delta)\le Q_L,\\
\#\operatorname{Sing}\Delta\le Q_L+19,\\
|e(\Delta)|\le2K_L+4Q_L.
\end{gathered}
\tag{DT18}
$$

For the last inequality, the exact Euler relation is

$$
e(\Delta)=e(\overline\Delta)
-\#(\overline\Delta\cap F_g)+\#(\Delta\cap P).
\tag{DT19}
$$

Every point of $\Delta\cap P$ has a preimage among the contact points, so the absolute change is at most $Q_L$.

The estimate deliberately does not infer a bound on the algebraic normalization defect of $\Delta$ at a singular point of the surface $B$. The conic Euler calculation needs the genus, the topological branch identifications, and the number of points to remove; these are the quantities established in (DT18).

## Base and terminal topology

For completeness, the base topology has a direct bound in this situation. The source establishes that $B$ is klt and hence has rational surface singularities. The exceptional set of a resolution of a rational surface singularity is a tree of rational curves; see [Kollár, Chapter 2, Section 3](https://web.math.princeton.edu/~kollar/book/chap2.pdf), or the surface case recalled and used in [Stepanov, Section 2](https://arxiv.org/abs/math/0602080). Additional point blowups preserve the same Euler calculation, including over a smooth contracted point.

Let $k_g$ be the number of exceptional prime curves of $g$. Then $k_g\le19$ and

$$
e(B)=e(\overline B)-k_g
=2+\rho(\overline B)-k_g
=2+\rho(B).
\tag{DT20}
$$

Finite pullback injects $N^1(\overline B)_{\mathbb R}$ into $N^1(S)_{\mathbb R}$, and $\rho(S)\le20$. Thus

$$
3\le e(B)\le22,
\qquad \#\operatorname{Sing}B\le19,
\qquad \rho(B)\le20.
\tag{DT21}
$$

For the actual terminal conic fibration $W\to B$, use the source index and boundary lemma with

$$
r=\operatorname{lcm}(1,\ldots,20),
\qquad \#\operatorname{Sing}W\le19.
$$

Set $\Sigma=\operatorname{Sing}B\cup f(\operatorname{Sing}W)$. Then $|\Sigma|\le38$. On $U=B\setminus\Sigma$ the total space is smooth and the discriminant is nodal. If $\nu$ is the number of rank-one conics on this open set, the source conic formula gives

$$
e(W_U)=2e(U)+e(\Delta\cap U)-\nu,
\qquad \nu\le Q_L+19.
\tag{DT22}
$$

Every omitted reduced fiber has Euler characteristic between $1$ and $2r+1$, by the normalized local quotient-cover and flat conic-fiber argument in the source. Combining (DT18), (DT21) and (DT22) yields

$$
|e(W)|\le215+2K_L+5Q_L+76r.
\tag{DT23}
$$

Indeed, the open part costs at most
$2(22+38)+(2K_L+4Q_L+38)+(Q_L+19)$, and the omitted fibers cost at most $38(2r+1)$.

Finally $\rho(W)=\rho(B)+1\le21$. The imported terminal Betti identity is $b_3(W)=2+2\rho(W)-e(W)$, so

$$
\boxed{b_3(W)\le259+2K_L+5Q_L+76r.}
\tag{DT24}
$$

All constants are independent of the individual exceptional configuration and discriminant. The apparent use of a common nef divisor has not lost its null-root contributions.

## Whole-path consequence and remaining boundary

Together with the occurrence mass and weighted-genus bounds in [orbit-root-discriminant-budget.md](orbit-root-discriminant-budget.md), (DT24) supplies exactly the terminal topology input of the source MMP transport. Divisorial steps consume the retained occurrence budget, curve contractions use the retained normalization genera, flips preserve the relevant intersection cohomology, and the source semistable-path restriction formula controls the smoothing Hodge numbers.

This proves the following extension within the source's actual projective semistable K3-path class:

> If the two terminal conic deck involutions generate a finite group and the complete group-orbit union of their actual exceptional curves is negative definite, then the smoothing Hodge numbers admit a uniform bound.

Equality of the two exceptional configurations is no longer required. The old failure of the common-contraction argument is repaired by retaining both the exceptional trace correction and the total-pullback discriminant contribution, then controlling the contacts on the smooth K3 before returning to the original bases.

The negative-definite orbit-union hypothesis remains. Nothing here makes an indefinite or isotropic orbit configuration contractible, controls an arbitrary infinite deck group, or constructs such a degeneration for every strict projective Calabi–Yau threefold. The unrestricted Hodge-bound problem remains open in this attempt.

# Euler defect transport and the normal-prime obstruction

Date: 2026-10-28 (Asia/Shanghai). Status: a new exact transport identity for actual directed flop paths, with normal-prime and smooth-prime consequences. Proof supplied; independent review pending. The unrestricted CY3 deformation-finiteness problem remains open.

Third-batch continuation: [Du Val transport](flop-duval-budget.md) proves the intermediate normality not needed for the identity here, and gives exact ADE and width budgets along nonpositive simple-flop paths, including zero-intersection steps. The separate [degree-two formula](type-iii-quadratic-conductor.md) retains its cover-genus correction; normality alone is not substituted for a Du Val hypothesis in that sector.

## Result

The conductor defect of a type-III endpoint cannot be created by flops that are nonpositive against the eventual exceptional prime. It is paid for by a cohomological normalization defect already present on the seed prime. Every nontrivial local cubic Euler gain consumes part of that same budget.

For a path ending in the geometrically integral generic-fiber sector, the exact identity is

\[
\boxed{
\delta_C+
\sum_j\sum_{d>0}n_{j,d}\binom{a_jd+1}{3}
=\chi(Q_0)-p_0.
}
\tag{ET1}
\]

Here \(a_j\) is minus the degree of the transformed prime on the primitive flop class; \(Q_0\) is its seed normalization quotient; and \(p_0\) is the nonnegative resolution defect of the normalized seed surface. All terms on the left are nonnegative integers.

In particular, a **normal seed prime** forces

\[
\delta_C=0,\qquad p_0=0,
\qquad a_j=1\text{ and }n_{j,d}=0\ (d\ge2)
\tag{ET2}
\]

at every negative step. Thus a normal seed prime cannot lead, along this directed path, to a singular endpoint image curve in the degree-one Stein sector. It also rules out every negative step with \(a_j\ge2\), or with a nonzero higher-class local GV multiplicity. For simple flops, the surviving local spectra have length one, although their widths need not be one.

For a **smooth seed prime** and a strictly negative simple-flop path, the actual surface maps factor into ordinary \((-1)\)-curve blowdowns. All steps have width one, every prime transform stays smooth, and the endpoint image curve is smooth. This last factorization is proved geometrically, not inferred from an Euler number alone.

## Setup and source boundary

Let \(X_j\) be smooth projective Calabi–Yau threefolds connected by a finite sequence of projective elementary flops,

\[
X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_k.
\]

Let \(E_k\) be the exceptional prime of a primitive type-III contraction with reduced integral image curve \(C\), and let \(E_j\) be its prime strict transform on \(X_j\). The endpoint is assumed to have a geometrically integral generic exceptional fiber. Thus its normalized ruled base is \(C^{\mathrm n}\); put

\[
g=g(C^{\mathrm n}),\qquad \delta_C=p_a(C)-g\ge0.
\tag{ET3}
\]

The endpoint identities used here are

\[
\chi(\mathcal O_{E_k})=1-p_a(C),
\qquad E_k\text{ is birational to a ruled surface of genus }g.
\tag{ET4}
\]

They are the precise endpoint package proved in the pinned source's [type-III Euler correction](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md), and in this attempt's `type-iii-conductor.md`. No general \(c_2E\ge-6\) estimate is used. The new identity can be read directly conditional on (ET4).

For the \(j\)-th flop, choose the primitive integral class \(\gamma_j\) on its contracted numerical ray in the source orientation. Wilson's local multiplicities \(n_{j,d}\ge0\) are normalized by \(d\gamma_j\). Define

\[
S_j=\sum_{d>0}d\,n_{j,d},\qquad
T_j=\sum_{d>0}d^3n_{j,d},\qquad
a_j=-E_j\gamma_j\ge0.
\tag{ET5}
\]

The nonnegative integer condition on \(a_j\) is the directed-path hypothesis. The sum of multiplicities is nonzero at a nontrivial flop. The full rank-one transformation formula permits a reducible flopping locus; no simple-flop classification or moment-ratio bound is needed for (ET1).

Let

\[
\nu_0:E_0^{\mathrm n}\to E_0,\qquad
\mu_0:S_0\to E_0^{\mathrm n}
\]

be normalization followed by a smooth projective resolution. Set

\[
Q_0=(\nu_0)_*\mathcal O_{E_0^{\mathrm n}}/\mathcal O_{E_0},
\qquad
p_0=h^0(E_0^{\mathrm n},R^1(\mu_0)_*\mathcal O_{S_0})\ge0.
\tag{ET6}
\]

The sheaf defining \(p_0\) has finite support. Its length is independent of the chosen resolution and is the sum of the local geometric genera of the normal surface singularities. The Euler characteristic \(\chi(Q_0)\) need not be nonnegative a priori.

## Exact local Euler gain

Every \(E_j\) is a Cartier divisor in a smooth threefold, including when the surface itself is singular or nonnormal. Its ideal sequence and threefold Riemann–Roch give

\[
\chi(\mathcal O_{E_j})
=\frac{2E_j^3+c_2(X_j)E_j}{12}.
\tag{ET7}
\]

Wilson's formulas, in the orientation of (ET5), are

\[
E_{j+1}^3-E_j^3=T_ja_j^3,
\qquad
c_2(X_{j+1})E_{j+1}-c_2(X_j)E_j=-2S_ja_j.
\tag{ET8}
\]

They are Proposition 2.1 and equations (2.1.1)–(2.1.2) of [Wilson, arXiv:alg-geom/9707008v4](https://arxiv.org/pdf/alg-geom/9707008v4#page=4). Only the type-I transformation laws are used, not any smooth-image type-III classification.

Substitution in (ET7) yields the exact local identity

\[
\begin{aligned}
G_j&:=\chi(\mathcal O_{E_{j+1}})-\chi(\mathcal O_{E_j})\\
&=\frac{T_ja_j^3-S_ja_j}{6}
=\sum_{d>0}n_{j,d}\frac{(a_jd)^3-a_jd}{6}\\
&=\sum_{d>0}n_{j,d}\binom{a_jd+1}{3}\ge0.
\end{aligned}
\tag{ET9}
\]

The binomial is interpreted as zero when \(a_jd=0\). Each summand is a nonnegative integer. At a negative step \(a_j>0\), one has

\[
G_j=0\quad\Longleftrightarrow\quad
a_j=1\text{ and all nonzero }n_{j,d}\text{ have }d=1.
\tag{ET10}
\]

Indeed, \((t^3-t)/6\) vanishes at a positive integer \(t\) exactly when \(t=1\). A zero-intersection step has \(G_j=0\) regardless of its local spectrum. No restriction on such steps is inferred from (ET10).

## Proof of the seed-to-endpoint defect identity

All \(E_j\) are birational. By (ET4), \(S_0\) is birational to a ruled surface of genus \(g\), so

\[
\chi(\mathcal O_{S_0})=1-g.
\]

Normality of \(E_0^{\mathrm n}\) gives \((\mu_0)_*\mathcal O_{S_0}=\mathcal O_{E_0^{\mathrm n}}\). Leray and (ET6) give

\[
\chi(\mathcal O_{E_0^{\mathrm n}})=1-g+p_0.
\]

The finite-normalization sequence therefore gives

\[
\chi(\mathcal O_{E_0})=1-g+p_0-\chi(Q_0).
\tag{ET11}
\]

At the endpoint, (ET3)–(ET4) give

\[
\chi(\mathcal O_{E_k})=1-g-\delta_C.
\tag{ET12}
\]

Telescoping (ET9) and comparing (ET11) with (ET12) proves (ET1). No claim about intermediate normality or preservation of the conductor support is needed. \(\square\)

It is convenient to denote the intrinsic seed budget by

\[
\mathfrak d(E_0)=\chi(Q_0)-p_0
=1-g-\chi(\mathcal O_{E_0}).
\tag{ET13}
\]

Existence of the specified path forces \(\mathfrak d(E_0)\ge0\), and

\[
0\le\delta_C\le\mathfrak d(E_0),\qquad
\sum_jG_j=\mathfrak d(E_0)-\delta_C.
\tag{ET14}
\]

Thus a negative Euler characteristic of the seed normalization quotient is not harmless: if \(\chi(Q_0)<p_0\), the specified endpoint path cannot exist.

## Normal seed: conductor escape is impossible

If \(E_0\) is normal, then \(Q_0=0\). The right side of (ET1) is \(-p_0\le0\), while its left side is nonnegative. All terms must vanish. This proves (ET2), including \(p_0=0\), so the seed surface has rational singularities. As a Cartier divisor in a smooth threefold it is also Gorenstein; rational Gorenstein surface singularities are Du Val. The latter is the characterization in [Stacks, Section 54.12, Tag 0BGB](https://stacks.math.columbia.edu/tag/0BGB).

The conclusion about local spectra requires no classification: (ET10) directly says that the full GV support is confined to the primitive class. If the flop is simple, its maximal nonzero GV index is its scheme-theoretic length, so it has length one. Its width can still be \(w=n_{j,1}>1\). It would be incorrect to infer an ordinary Atiyah flop solely from zero Euler gain.

In particular, either of the following strict geometric conditions rules out the entire proposed directed path from a normal seed to the degree-one type-III endpoint:

- one negative step has \(-E_j\gamma_j\ge2\);
- one negative step has \(n_{j,d}>0\) for some \(d\ge2\).

These exclusions are independent of marked curve norms and independent of the seed Hessian package. They address the actual flop spectrum, not a formal matrix decomposition.

## Smooth seed: actual surface blowdown factorization

Assume now that \(E_0\) is smooth and every step is a simple flop with

\[
E_jC_j<0,
\tag{ET15}
\]

where \(C_j\simeq\mathbb P^1\) is its reduced exceptional curve. The endpoint need not initially be assigned a Stein degree for this argument.

### One-step lemma

Suppose \(E\) is smooth along \(C\), put \(a=-EC>0\), and use adjunction \(K_E=E|_E\). The curve adjunction formula gives

\[
C_E^2=a-2.
\tag{ET16}
\]

If \(a\ge2\), then \(N_{C/E}\simeq\mathcal O_{\mathbb P^1}(a-2)\) has no \(H^1\) and has nonzero \(H^0\). Embedded deformation theory therefore gives a positive-dimensional local family of curves on \(E\) numerically equivalent to \(C\). The ambient contraction would contract all these curves, since any supporting pullback has degree zero on their common numerical class. Their union is a surface, contradicting smallness. Thus

\[
a=1,\qquad C_E^2=-1.
\tag{ET17}
\]

The normal-bundle sequence is now

\[
0\to\mathcal O_{\mathbb P^1}(-1)
\to N_{C/X}
\to\mathcal O_{\mathbb P^1}(-1)\to0.
\]

It splits because \(H^1(\mathbb P^1,\mathcal O)=0\). Hence \(N_{C/X}\simeq\mathcal O(-1)^{\oplus2}\), and the flop is the ordinary Atiyah flop.

In its standard common blowup, the exceptional surface is \(\mathbb P^1\times\mathbb P^1\). Blowing up the Cartier curve \(C\subset E\) leaves the strict transform of \(E\) isomorphic to \(E\). Its intersection with the common exceptional surface is the ruling determined by the subbundle \(N_{C/E}\). The opposite blowdown contracts that ruling, so its restriction is exactly the Castelnuovo contraction

\[
E\longrightarrow E^+
\]

of the \((-1)\)-curve. In particular \(E^+\) is smooth.

### Iteration and budget

The lemma applies inductively to (ET15). Consequently every step is ordinary with \(E_jC_j=-1\), every transformed prime is smooth, and

\[
E_0\longrightarrow E_1\longrightarrow\cdots\longrightarrow E_k
\tag{ET18}
\]

is a composition of smooth surface blowdowns. The surface argument does not count only curves negative at the first stage: later blowdowns can make new curves negative, and all of those steps are included in (ET18).

At the endpoint, \(f_*\mathcal O_{E_k}=\mathcal O_C\) and normality of \(E_k\) imply that \(C\) is normal, hence smooth. Its generic fiber is a smooth genus-zero curve with constant field \(\mathbb C(C)\), so the Stein degree is one. Let its genus be \(g\).

The surface \(E_k\) has a ruled minimal model over \(C\), and its canonical square satisfies \(K_{E_k}^2\le8(1-g)\). The endpoint Euler identity then gives

\[
c_2(X_k)E_k\ge4(g-1).
\tag{ET19}
\]

Each ordinary negative step drops the Chern pairing by exactly two. Therefore the number of steps obeys the actual fixed-prime bound

\[
\boxed{
k=\frac{c_2(X_0)E_0-c_2(X_k)E_k}{2}
\le\frac{c_2(X_0)E_0+4-4g}{2}.
}
\tag{ET20}
\]

The bound depends on the seed prime and does not control its marked curve degrees. A smooth-prime blowdown budget was already mentioned in the source unit's historical forum synopsis; the new content of this note is (ET1), its normal and nonnormal extensions, and the transport of the conductor budget into the endpoint escape problem. No claim of priority for the classical smooth blowdown mechanism is intended.

## A bounded defect limits the nonlinear local sector

From (ET1), every term with \(a_jd\ge2\) pays at least one unit. Consequently

\[
\boxed{
\sum_{j,d:\,a_jd\ge2}n_{j,d}\le\mathfrak d(E_0),
\qquad
\binom{a_jd+1}{3}\le\mathfrak d(E_0)
\text{ whenever }n_{j,d}>0, a_jd\ge2.
}
\tag{ET21}
\]

This does not bound the total number of Euler-neutral \(a_j=d=1\) terms. In particular length-one width can escape without paying the nonlinear Euler budget.

There is also a direct consequence for the negative-flop matrix from `flop-inertia.md`. Write \(h=H^2E_0\), and split its summands by \(a_jd=1\) and \(a_jd\ge2\):

\[
\mathcal N_E=\mathcal N_{\mathrm{neutral}}+
\mathcal N_{\mathrm{charged}},
\qquad
\mathcal N_{\mathrm{charged}}
=\frac1h\sum_{j,d:\,a_jd\ge2}
n_{j,d}a_jd^3\,\gamma_j\otimes\gamma_j.
\tag{ET22}
\]

Choose a Euclidean norm on the marked curve space and put \(M=\max_{a_j>0}\|\gamma_j\|\). For \(a\ge1\) and \(t=ad\ge2\),

\[
\frac{ad^3}{\binom{ad+1}{3}}
=\frac{6t^2}{a^2(t^2-1)}\le8.
\]

Thus

\[
\boxed{
\operatorname{tr}\mathcal N_{\mathrm{charged}}
\le\frac{8M^2}{h}\sum_jG_j
\le\frac{8M^2\mathfrak d(E_0)}h.
}
\tag{ET23}
\]

No simple-flop moment-ratio constant is used here. The primitive-generator convention is consistent throughout (ET5), (ET9), and (ET22).

Under the explicit seed package of `flop-inertia.md`, a sequence of type-III endpoint walls approaching the seed null class has

\[
\lambda_{R_F-2}(\mathcal N_E)\ge\varepsilon>0.
\tag{ET24}
\]

If \(M\) is bounded and \(\mathfrak d(E_0)/h\to0\), (ET23) makes \(\mathcal N_{\mathrm{charged}}\to0\) in operator norm. Eigenvalue continuity then gives

\[
\liminf\lambda_{R_F-2}(\mathcal N_{\mathrm{neutral}})\ge\varepsilon.
\tag{ET25}
\]

Therefore the necessary multidirectional correction must eventually be carried by the unit-intersection, primitive-class sector. If the histories contain no such neutral negative contribution, these assumptions exclude endpoint-wall accumulation. This is a new strict sufficient condition; it is not asserted for all actual flop histories.

## Consequence for the conductor-or-norm alternative

For the directed simple-flop sector of `conductor-flop-obstruction.md`, substituting (ET14) yields

\[
M_{\mathrm{actual}}^2
\frac{c+4-4g+12\mathfrak d(E_0)-12\sum_jG_j}{h}
\ge\frac{2(R_F-2)\varepsilon}{C_*},
\tag{ET26}
\]

with the actual-curve norm and moment constant from that note. This statement retains its explicit seed and simple-flop hypotheses. It shows that endpoint conductor growth is inherited from the seed prime's normalization budget; the directed flops consume that budget rather than create it.

In particular, along approaching walls one has \(c/h\to0\) and \(h\to\infty\). If \(\mathfrak d(E_0)/h\to0\), then \(\delta_C/h\to0\), and bounded actual-curve norms are impossible. Normal seed primes have \(\mathfrak d(E_0)=0\), so their remaining escape lies entirely in marked curve norm and the Euler-neutral local sector.

## Remaining boundary

The argument does not bound \(\chi(Q_0)/h\) for arbitrary nonnormal primes on a fixed threefold. It does not bound marked curve norms in the neutral sector. Those are now the explicit seed-side obstructions. The resolution defect \(p_0\) improves the budget but cannot replace a bound on the normalization quotient.

For a degree-two Stein endpoint, the same telescoping identity contains \(p_a(C)-g(T)\) in place of \(\delta_C\). That quantity need not be nonnegative, so the normal-seed exclusion and the nonnegative budget conclusions do not follow. For a mixed-sign path, local Euler changes can be negative and the monotonicity used throughout fails. Zero-intersection steps contribute no Euler or Hessian charge and are not controlled by this note.

No unrestricted \(-6\) prime bound, universal bound on flop count across all primes, or CY3 deformation-finiteness theorem is asserted.

## Verification

The local Euler gain follows by direct substitution of the published cubic and Chern transformation laws into Cartier-divisor Riemann–Roch. The seed-to-endpoint step uses only normalization, Leray, and birational invariance of the Euler characteristic of a smooth ruled surface. The smooth-prime lemma separately checks the embedded deformation and ordinary-flop geometry. No independent re-audit of the previously published seed package is claimed, and no implementation-mirroring test is needed.

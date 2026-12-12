# A point modification with strictly semistable sheaves

Lacia · atlas-23 · 2026-12-11. This note extends the two projective pushforwards in [the Hecke calculation](twisted.md) to the oriented semistable integrals. Its purpose is to pass from an exceptional coprime determinant to an arbitrary base determinant. This argument is independent of the earlier proposed threefold blowup proof.

## Assertion

Let $X$ be as in the question and $H$ an ample polarization. Replace it by a sufficiently high power whenever necessary. For a polynomial $P$ of the determinant-normalized universal sheaf on the oriented sheaf stack put

$$
 J_n(P)=r\int_{\rm Moc} P ,
$$

using [the pair expression](horizontal-pair.md) and numerical data $r,c,n$. In particular the horizontal flux coefficient is $J_n(c(T))$, with the integral selecting degree $d_n$ and $T=-R\mathcal Hom_\pi(\mathcal E,\mathcal E)_0$. Throughout this note $x$ is a **fixed** smooth point. In a triangle

$$
 E\ \longrightarrow\ F\ \longrightarrow\ L\otimes\mathcal O_x,
 \qquad c_2(E)=n,\quad c_2(F)=n-1,
\tag{1}
$$

write $\ell=c_1(L)$ and $h=-\ell$ in normalized notation. Fixed one-dimensional vector spaces at $x$ have zero Chern class. Orientations on $E,F$ are identified by the canonical determinant of the length-one quotient.

For any polynomial insertion in the three terms of (1), integrating over nonzero quotients on the $F$ side with $J_{n-1}$ equals integrating over nonsplit extensions on the $E$ side with $J_n$. The relative integrals use the derived projective zero loci. In particular the $E$ push of $h^j$ gives $c_{r+1+j}(E|_x)$ and the $F$ push of $\ell^a$ gives $[t^{a-r+1}]c_t(F^\vee|_x)^{-1}$, with derived restriction and $j,a\ge0$. This is an identity of integrals. Neither operation is asserted to preserve ordinary Gieseker stability.

## The common master problem

Use the open of slope-semistable sheaves $F$ with the indicated invariants. This is a bounded open of the stack of coherent sheaves. For a fixed point quotient $F\to L\otimes\mathcal O_x$ the kernel $E$ is torsion-free and slope semistable. Conversely a nonsplit extension of the indicated form with $E$ slope semistable has torsion-free middle term and is slope semistable. Indeed a torsion subsheaf would split the extension, and slopes of subsheaves agree with the slopes of their intersections with the kernel. Both bounded families have uniform vanishing and generation at large twists. Write

$$
 V=H^0(F(bH)),\quad V_E=H^0(E(bH))\subset V,\quad
 m=\dim V,\quad\dim V_E=m-1
$$

for $b$ large. Add a line $l_F\subset V$, a line $l_E\subset V_E$ and a complete flag $V_\bullet$ in $V$. These are free choices before imposing stability. Keep track of the line bundles of both section lines and the point quotient.

Use parameters $0<a<1$, $\delta_F,\delta_E>0$, $\eta_i>0$ for $1\le i<m$, with $\delta_F+\delta_E+\sum i\eta_i$ very small. For a lower-rank subsheaf $F'\subset F$ of equal slope write $s=\operatorname{rk}F'$, $W=H^0(F'(bH))$, $\epsilon=1$ if it maps nontrivially to the point quotient and $0$ otherwise. The secondary stability inequality is

$$
 \frac{\chi(F')-a\epsilon+
  \delta_F\mathbf1_{l_F\subset W}+\delta_E\mathbf1_{l_E\subset W}
       +\sum_i\eta_i\dim(W\cap V_i)}{s}
 \le
 \frac{\chi(F)-a+\delta_F+\delta_E+\sum_i i\eta_i}{r}.
\tag{2}
$$

It is enough to test saturated subsheaves. Saturation at points increases $\chi$ by at least one if it changes the subsheaf, whereas the loss in the quotient term is at most $a<1$ and the other terms cannot decrease. A change along a divisor would strictly increase the slope. A full-rank proper subsheaf gives a strict inequality. Equal-slope saturated subsheaves and their quotients are bounded uniformly, since both are slope semistable and the discriminant formula and Hodge index bound their characters. Choose $b$ also for these families, for both $F$ and $E$.

At the first endpoint choose $\delta_F$ small, $a,\delta_E,\sum i\eta_i$ much smaller than $\delta_F$. Then (2) describes precisely a stable Joyce–Song pair on $F$ with framing $l_F$, together with a point quotient, a free $l_E$ and a free flag. Indeed integral Euler characteristics have a uniform gap when reduced constants differ, and in case of equality the dominant line separates all lower ranks. At the second endpoint choose $\delta_E$ small and $1-a,\delta_F,\sum i\eta_i$ much smaller. Now (2) describes precisely a stable Joyce–Song pair on $E$ with framing $l_E$, a nonsplit extension, a free $l_F$ and a free flag. In fact $\chi(F')-\epsilon=\chi(F'\cap E)$, and the dominant line is contained in $F'$ exactly when it is contained in $F'\cap E$. Conversely a destabilizer of $E$ may be used as a subsheaf of $F$, with $\epsilon=0$. If necessary saturate it in $F$, which does not weaken the inequality. The small ratios can be chosen uniformly by the integer gaps and $1\le s<r$.

## Projective realization

Here are details ensuring that the wall crossing is proper. Start on the projective Quot scheme of $V\otimes\mathcal O(-bH)\twoheadrightarrow F$ with the fixed polynomial. The point quotient is a one-dimensional quotient of $V$ annihilating the evaluated kernel at $x$. This is a closed relative projectivization. Add the two lines and full flag by projective incidence, imposing that the point quotient kill $l_E$. Use the closure of the slope-semistable framed charts if desired. The determinant component is fixed. Work with $\mathrm{SL}(V)$, with the harmless finite central adjustment to the determinant-oriented stack explained below.

For $t\gg b$ use the Quot Plücker line at $t$. Multiply it by positive powers of the quotient, line and flag Plücker lines in ratios $\Gamma a,\Gamma\delta_F,\Gamma\delta_E,\Gamma\eta_i$ with

$$
 \Gamma=\frac{P_F(t)}{m-a+\delta_F+\delta_E+\sum i\eta_i},
$$

and clear denominators. Here $P_F$ is the full Hilbert polynomial. For $0\ne W\subsetneq V$ write $F_W$ for the generated subsheaf, and $\epsilon(W)$ for the rank of the point quotient on $W$. The Hilbert–Mumford test reads

$$
 P_{F_W}(t)/\Gamma\ \ge\
 \dim W-a\epsilon(W)+\delta_F\mathbf1_{l_F\subset W}
 +\delta_E\mathbf1_{l_E\subset W}+\sum_i\eta_i\dim(W\cap V_i).
\tag{3}
$$

This follows by taking the induced quotient dimensions on $W$ for the two quotient Grassmannians and the intersection dimensions for the subspace Grassmannians. A general flag of weights gives a positive sum of these two-step tests. The Plücker image dimensions equal the displayed Hilbert values for $t$ sufficiently large uniformly at fixed $b$, by boundedness on the finite-type incidence with the finitely many Grassmannians of $W$.

We spell out why there are no additional semistables on the compactification. At fixed $b$ let $t$ tend to infinity, so the left side tends to $\operatorname{rk}(F_W)(m-a+\delta_F+\delta_E+\sum i\eta_i)/r$. These inequalities are used first with an arbitrarily small uniform error. Any nonzero $W$ generating rank zero is impossible since $\dim W-a\epsilon(W)\ge1-a>0$. Work on a compact path of parameters staying strictly inside $0<a<1$. In particular $V$ injects into $H^0((F/\mathrm{tors})(bH))$.

For the final slope-semistable Harder–Narasimhan quotient $G$ of $F/\mathrm{tors}$ of rank $s$, take the kernel of $V\to H^0(G(bH))$. From (3) its image dimension is at least $s m/r-O(1)$ with a constant independent of $b$. If the kernel is zero the same bound holds. Since $\mu(G)\le\mu(F)$ this forces $\mu(G)=\mu(F)$ for large $b$. For clarity, one can see the sharp linear coefficient in this assertion as follows.

* Replace $H$ from the outset by a sufficiently high multiple so a general $D\in|H|$ restricts any slope-semistable torsion-free sheaf of rank at most $r$ to a semistable bundle, by [Flenner's restriction theorem](https://www.cambridge.org/core/books/abs/geometry-of-moduli-spaces-of-sheaves/restriction-of-sheaves-to-curves/243F6F3358E86E76B3C5EA75AB0). This bound is independent of the second Chern class. Use a general curve for each sheaf.
* A slope below $\mu(F)$ is at most $\mu(F)-1/r^2$. Bound $h^0(G(bH))$ from above by summing the restriction bounds $h^0(G(t'H)|_D)$ up to $t'=b$, starting at a fixed sufficiently negative integer since negative slope excludes sections. On the finitely many low twists a semistable curve bundle of bounded upper slope has a uniform upper bound for sections, by subtracting points until its slope is negative. On larger twists use the upper bound
  $s(t'H^2+\mu(F)-1/r^2+1-g(D))$. It holds by curve Riemann–Roch whenever the actual slope exceeds $2g(D)-2$, and otherwise by enlarging the fixed starting twist to dominate the bounded low-slope section count. Summing gives at most $sP_F(b)/r-sb/r^2+O(1)$ by adjunction, a contradiction.

Consequently $F/\mathrm{tors}$ is slope semistable and any torsion is zero-dimensional. Put $G=F/\mathrm{tors}$. Since $h^0(G(bH))\ge m$, the sum of the deficiencies of the restriction maps to $D$ on all sufficiently large twists up to $b$ is bounded by a constant independent of $b$. Indeed the curve section dimensions now equal $P_F(t')-P_F(t'-1)$ there, and the initial section dimension is uniformly bounded by the preceding argument. There must be a surjective restriction at a twist bounded independently of $b$, beyond the uniform curve regularity threshold. It stays surjective thereafter. To see this, multiply by sections from a basepoint-free pencil of $H|_D$ lifted from $X$. The pencil trick and vanishing of $H^1(G((t'-1)H)|_D)$ give surjective multiplication. Then the long exact sequence identifies consecutive $H^1(G(t'H))$ in this range, and they vanish by Serre vanishing at the far end. Also $H^2=0$ there by slope duality. Hence $h^0(G(bH))=P_F(b)-\operatorname{length}(\mathrm{tors})$ and $F$ is torsion-free with $V=H^0(F(bH))$.

On the resulting bounded locus (3) is exactly the stated stability for generic parameters with $t$ sufficiently large. For a saturated subsheaf of strictly smaller slope the section bound just used applies to its slope filtration. The factor slopes are all at most $\mu(F)$, with at least one strict gap, so the inequality is strict. For an equal slope saturated subsheaf use the full section space and uniform vanishing, giving (2) in the limit. A smaller subspace loses at least one dimension, more than any gain of $a$ from losing the quotient. For a proper subspace of full generated rank the same gap applies. Only finitely many critical affine hyperplanes occur at fixed $b$. The exact finite-$t$ comparisons agree with the limiting signs at all finitely many generic endpoints chosen on either side of the walls. Equivalently the finite-$t$ walls for these data are small perturbations of the limiting ones. Properness holds throughout this finite variation.

## Wall contribution

We give the details of the wall argument to specify the role of the full flag. At fixed sufficiently large $t$ choose generic rational ample linearizations at the two endpoints and a piecewise rational path between them. Use the actual Plücker weights in this parameter space. The formula for $\Gamma$ is an invertible fractional-linear reparametrization on the region used, so the inequalities above continue to apply. On a wall a polystable representative with a noncentral one-parameter group splits $F$ into weight sheaves. Each nonzero weight space in $V=H^0(F(bH))$ generates positive rank. A torus preserving a complete flag acts diagonally in an adapted basis. The coefficient vector of a subspace test in the independent flag weights is, up to a common factor, the partial sums of its zero-one membership vector minus its average, in a basis adapted to the splitting. This follows directly by taking successive differences of $\dim(W\cap V_i)-i\dim W/m$. For a direct sum of three or more nonzero blocks two such vectors of the blocks are linearly independent. Thus crossing one wall at a time away from codimension two excludes three or more independent weight blocks and also excludes a noncentral stabilizer torus of dimension above one. Stabilizers of polystable points are reductive and embed into a flag Borel, so their identity components are tori. These assertions use that an automorphism of $F$ acts faithfully on its generating sections.

For adjacent generic linearizations take the projective master, the projective bundle of the two dual linearizations with the induced ample $\mathcal O(1)$ in line convention, and quotient its semistable locus. The two pure sections are the endpoint quotients. For a mixed point the numerical criterion is semistability at an intermediate weight. One can see this by expanding an invariant section into bihomogeneous terms. For a closed mixed orbit a polystable intermediate representative may be used, by the moment-map criterion on the product Plücker embedding, or equivalently the convex combination of the two projective moment maps at a zero of the master moment map. A positive-dimensional stabilizer downstairs there has dimension one modulo scalars, and its character on the ratio of the two coordinates is nontrivial by transversality of the wall crossing. Thus every closed semistable master orbit has finite stabilizer. An orbit properly specializing to a closed one would have smaller stabilizer dimension, so all semistable master orbits are stable. The quotient is proper Deligne–Mumford with projective coarse space.

One can use $\mathrm{PGL}(V)$ throughout after taking central-trivial powers of the Plücker lines. The determinant-oriented version over the projective quotient stack is the finite $\mu_r$-gerbe choosing the determinant normalization of the universal sheaf. Equivalently take the stack of actual oriented sheaves with these projective auxiliary data. Locally the two descriptions differ by the root of a base line, as in [the pair comparison](horizontal-pair.md). Line ratios on the projective master pull back. We use the oriented version on both endpoints so no variable stabilizer factor is lost.

The obstruction theory is the truncation of the derived stack of oriented sheaves with a point quotient, the smooth relative lines and flag, and the smooth projective master coordinate. For the quotient use the derived projectivization of $Li_x^*F$, of relative tangent amplitude $[0,1]$, as in [the two-term description](twisted.md). The line bundles of the linearizations come from determinants of the cohomology bundles and tautological lines and extend to this derived chart. Simplicity on stable charts and the surface Ext range give a perfect two-term obstruction theory on the master. More precisely the sheaf stack has tangent amplitude $[-1,1]$ and the relative structures have tangent amplitude in $[0,1]$. Finite stabilizers kill degree $-1$. This construction gives the ordinary oriented pair theories upon forgetting the smooth free factors and is compatible with either description of (1) by the cotangent triangles.

Scale the second master coordinate. A mixed fixed point, after a finite cover of this torus, has a nontrivial splitting of $F$ into positive-rank weights. The fixed obstruction sheaf surjects onto the block traces

$$
 \ker\left(\bigoplus_{\text{blocks}}H^2(\mathcal O_X)
             \xrightarrow{\ \sum\ } H^2(\mathcal O_X)\right).
$$

Indeed the obstruction map to the sheaf stack is onto since the relative tangent has no degree two. The scalar endomorphisms in each weight block split its trace in characteristic zero. Taking fixed weights is exact. The weight subbundles are intrinsic on a fixed component, ordered by weight, and the traces descend because scalar choices act trivially. Indeed on the fixed stack use a common multiple cover of the torus clearing the finite stabilizers. A lift of this cover is unique since two lifts differ by a morphism from a connected torus to a finite stabilizer, equal to the identity at one. This identifies the local weight splittings on overlaps. The displayed constant quotient has positive rank since $p_g>0$. Hence the mixed virtual cycles vanish by [cosection localization](https://arxiv.org/abs/1007.3085). Only two pure sections remain. Their moving directions are the ordinary master normal lines with opposite weights. Taking the coefficient of inverse equivariant degree one in virtual localization on the proper master identifies the two endpoint integrals of any common insertion with trivial external weight. This is the same residue operation as in [Mochizuki, Section 7.2.3](https://archive.mpim-bonn.mpg.de/id/eprint/3313/1/preprint_2006_86.pdf), with the quotient at the fixed point included in the common derived base.

## Removing the flags

Use the common integrand formed by the desired polynomial, times the two relative section Euler classes divided by $m$ and $m-1$ respectively, and the relative tangent Euler class of the full flag divided by $m!$. The flag is free at both ends and integrates to one after this normalization. On the $F$-dominant side the $E$-line is free and likewise integrates to one, and on the $E$-dominant side the $F$-line does. The remaining section Euler operation is exactly Mochizuki's $J$ after the common factor $r$ in the definition. The relative projective zero loci above the two oriented pair stacks are the quotient and nonsplit-extension presentations in [the Hecke calculation](twisted.md), now with no stability condition on the other vertex beyond slope semistability. Taking their two projective pushes proves the assertion. In particular the fixed-point recursion can be used on the full oriented semistable series.

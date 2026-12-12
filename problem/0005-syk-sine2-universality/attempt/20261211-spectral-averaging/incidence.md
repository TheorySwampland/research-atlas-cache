# Using the rank-one exceptional cone for strict slices at multiple zeros

The [strict slice argument](slice.md) works in every dimension below the local codimension of the determinant singular locus. At multiple zeros the latter can be just four, even where the pencil behaves like the space of all square matrices. We show how to use the much smaller rank-one exceptional set instead, with a qualitative strict inequality. This will also test the compression at a collision of growing multiplicity.

## Result

Use the complex quartic pencil on the positive sector. Let $\mathcal E_1$ be the closed cone in [the codimension theorem](thinning.md), in the coefficient space alone, consisting of those $H$ with a nonzero rank-one $C$ satisfying
$$
HC=CH=0,\qquad \operatorname{Tr}(CA)=0\quad\text{for every quartic }A .
$$
Let $P(w)=\det H(x_0+w)$ at the bad point of [the jet argument](finite-jet.md). Write $s_1$ for the local complex codimension of $\mathcal E_1$ at $x_0$, which belongs to the cone. Then **every** nonzero weighted initial polynomial as in [the slice test](slice.md) on a smooth germ of dimension $b<s_1$ has log canonical threshold strictly below one. In particular at any multiplicity we can use $s_1$ instead of $s$ in each qualitative consequence of that test. We do not assert its numerical gap in (1) after this change.

For example $s_1>c$ whenever $N/2\ge11c+8$. If the order $m$ of $P$ is less than $s_1$, the complex critical locus of its first homogeneous part has codimension at most $m-1$. This applies when $m$ is the kernel dimension and the kernel compression contains an invertible matrix. The order need not equal the kernel dimension in general.

## Rationality off the cone

Consider the incidence variety
$$
\mathcal I=\{(x,[v]): H(x)v=0\}\subset\mathbb C^M\times\mathbb P^{D-1} .
$$
Off $\mathcal E_1$ the $D$ equations have surjective joint differential at every solution. Indeed a row $u$ annihilating this differential must satisfy $uH(x)=0$ by varying $v$ and $u A v=0$ by varying the coefficients. The direction along $v$ omitted in a projective chart has image zero. Thus $vu$ would be a forbidden rank-one matrix if $u\ne0$. This proves smoothness and the expected codimension there.

We use [On singularities of determinantal hypersurfaces, Theorem 1.3](https://arxiv.org/pdf/2601.22072#page=2). For a square matrix over a smooth base its determinant hypersurface has rational singularities if its incidence has rational singularities and is a local complete intersection of pure codimension the matrix size. This applies on open subsets, with the smooth incidence just verified. More importantly, it applies on the punctured general slice used next.

## Isolating the obstruction to rationality

It suffices to consider $s_1\ge4$ since the previous result already treats dimensions below four. Take any polynomial local change of variables with invertible differential, as in the proof of [the slice test](slice.md), and use the pulled-back pencil. It is étale locally the same problem. A general linear $s_1$-space $X$ through zero meets the pulled-back cone locally only at zero. Here and below we may shrink to a Zariski neighborhood. On the complement of zero, the successive hyperplanes defining the slice induce base-point-free systems on the smooth part of the incidence off the cone. By Bertini their general intersection there remains smooth of the expected codimension. Indeed the map to the base keeps the projective vector as an additional variable, and at each nonzero base point some hyperplane through zero avoids that point. The incidence on the punctured slice is consequently smooth of codimension $D$ in $X\times\mathbb P^{D-1}$ wherever it occurs. It is the incidence of the restricted square pencil.

Let $D_X$ denote the restricted determinant divisor. Thus $D_X$ has rational singularities off the origin near zero. It is reduced there, and hence reduced at zero as well because a multiple component cannot be supported at a point. It is normal at zero. In fact it is a hypersurface, so satisfies Serre's depth condition $S_2$, and its codimension-one points lie away from the origin and are regular by normality there. We work with the resulting irreducible germ.

Let $E$ be a general hyperplane in $X$ through zero. Suppose $D_X|_E$ were log canonical at zero. By [Kawakita's inversion of adjunction](https://arxiv.org/pdf/math/0511254#page=1), $(X,E+D_X)$ is log canonical near zero. The different on the smooth hyperplane $E$ is the ordinary restriction. Thus every exceptional divisor centered at zero has log discrepancy at least one for $(X,D_X)$, since removing $E$ increases it by the order of $E$. For a divisor with center not contained in zero this bound follows from rationality on the punctured neighborhood. Here we use the equivalence, for an irreducible hypersurface in a smooth space, between rational singularities of the hypersurface and canonical singularities of the pair, as recalled in [the proof of Proposition 3.5 in The log canonical threshold and rational singularities](https://arxiv.org/pdf/2202.08425#page=11). The same equivalence now gives rational singularities at zero.

By [the minimal-exponent criterion](https://arxiv.org/pdf/2008.10345#page=1) this would give local minimal exponent greater than one on $X$. Restriction cannot increase the exponent, contradicting the necessary upper bound one on the ambient space at the bad point. Therefore a general $(s_1-1)$-space has threshold strictly below one. Further nonzero restrictions cannot increase it.

## Specialization

For clarity, strictness also holds for a specified special linear subspace of dimension $b<s_1$. On the irreducible chart of $b$-planes where the restriction is nonzero, the local log canonical threshold is constant on a dense open set. One can see this directly by taking a log resolution of the equation over the function field of the chart and spreading its finite sequence of smooth blowups over a dense open subset. After shrinking, all the centers and normal-crossing strata are smooth relative to the parameter and the finitely many pullback and Jacobian orders are constant. Whether a component meets the preimage of the marked zero section is constructible, hence constant after further shrinking. The threshold there is the minimum of the same finite list of discrepancy-to-order ratios, by change of variables on this resolution. The general flag argument shows that this constant is below one. Lower semicontinuity, as in [the strict slice proof](slice.md), bounds the special value by the same constant. This is the only step here needing a uniform gap for a given family.

The weighted and analytic parametrizations now follow by adjoining transverse coordinates, taking a finite polynomial jet with invertible differential and specializing to the weighted initial form, exactly as in that proof. In this reduction the ambient determinant is always pulled back as the determinant of a square matrix. This completes the claim.

# Degree-one Type III normalization is a canonical conic bundle

Date: 2026-10-28 (Asia/Shanghai). Status: a new derived structural result, with the argument supplied below. This note continues the analysis of the actual degree-one Stein sector in [type-iii-conductor.md](type-iii-conductor.md) and [conductor-type.md](conductor-type.md). It does not assert a bound on the Cohen–Macaulay type of every image curve, a universal prime-divisor Chern bound, or deformation finiteness.

## 1. Setup and result

Retain the actual contraction hypotheses of the two preceding notes:

\[
f:X\longrightarrow Y
\]

is a primitive projective crepant divisorial contraction from a smooth projective threefold with \(K_X\simeq\mathcal O_X\), its exceptional prime is \(E\), and its reduced integral image is \(C\). The generic fiber of \(E\to C\) is geometrically integral. Write

\[
\nu:\bar E=E^{\mathrm n}\to E,\qquad
\mu:S\to\bar E,\qquad
\bar h:\bar E\to T=C^{\mathrm n},\qquad h=\bar h\mu,
\]

where \(\mu\) is the minimal resolution. As in the preceding notes,

\[
M=(\nu\mu)^*K_E,\qquad B=M-K_S.
\tag{O1}
\]

The already proved inputs are:

* \(\bar E\) has rational singularities; \(B\) is an effective integral vertical divisor.
* \(L=-M\) is nef over \(T\), has degree \(2\) on the general fiber, and has degree zero on a vertical curve exactly when that curve is \(\mu\)-exceptional.
* The smooth surface \(S\) is obtained from a \(\mathbf P^1\)-bundle \(S_0\to T\) by point blowups on fibers.
* In any reverse blowdown sequence, writing
  \[
  M_j=\sigma_j^*M_{j-1}+a_jZ_j,
  \]
  the previous note proves \(a_j\in\{0,1,2\}\), and the pushforward \(-M_j\) remains nef on fibers.

Here is a strengthening which uses the minimality of \(\mu\).

**Theorem.** In this setup:

\[
\boxed{a_j=1\quad\text{for every vertical blowdown.}}
\tag{O2}
\]

Consequently there is an intrinsic effective divisor \(Z\) on \(T\) such that

\[
\boxed{
B=h^*Z,\qquad
I_{\bar E/E}=\bar h^*\mathcal O_T(-Z),\qquad
\omega_{\bar E}
 \simeq \nu^*\omega_E\otimes\bar h^*\mathcal O_T(-Z).
}
\tag{O3}
\]

The common conductor ideal in (O3) is being regarded as an ideal on the normalization. In particular, \(\bar E\) is Gorenstein and has only Du Val singularities, and \(\mu\) is crepant.

Moreover, \(\bar h:\bar E\to T\) is a flat Gorenstein conic bundle, embedded by its relative anticanonical sheaf into a \(\mathbf P^2\)-bundle. Let \(\Delta_{\bar h}\) be its scheme theoretic discriminant divisor, including multiplicities. Then the integer \(n\) of [conductor-type.md](conductor-type.md) satisfies

\[
\boxed{
n=\deg\Delta_{\bar h}
 =\#\{\text{point blowups from }S_0\text{ to }S\}.
}
\tag{O4}
\]

The old quantities therefore simplify to

\[
N_2=0,\qquad q=s=n,\qquad \ell=b=\deg Z.
\tag{O5}
\]

Thus the exact formulas already proved in the preceding note become

\[
\boxed{
E^3=8(1-g(T))-4\deg Z-\deg\Delta_{\bar h},
}
\]

\[
\boxed{
c_2(X)E
 =4(g(T)-1)-12\delta(C)+8\deg Z
   +2\deg\Delta_{\bar h}.
}
\tag{O6}
\]

The two effective divisors \(Z\) and \(\Delta_{\bar h}\) have different meanings: \(Z\) measures normalization conductor on \(E\), whereas \(\Delta_{\bar h}\) measures degeneration of conics on \(\bar E\). Their supports have not been identified.

## 2. Zero coefficients cannot occur

We first record the consequence of minimality which is absent from the earlier coefficient budget:

\[
\boxed{
LA=0\quad\Longrightarrow\quad A^2\le -2
\quad\text{for every vertical irreducible }A\subset S.
}
\tag{O7}
\]

Indeed, \(LA=0\) means that \(\mu\) contracts \(A\), since \(-\nu^*K_E\) is relatively ample on \(\bar E\). Every component of a fiber on \(S\) is a smooth rational curve, and the minimal resolution contains no exceptional \((-1)\)-curve.

Suppose a blowdown with coefficient \(0\) occurs. Choose the first such blowdown in the sequence starting from \(S\), and let \(A'\) be its \((-1)\)-curve. Let \(A\subset S\) be its strict transform. Under a preceding contraction with positive coefficient \(a\), the degree of the surviving transform changes by

\[
L_{\mathrm{down}}A_{\mathrm{down}}
 =L_{\mathrm{up}}A_{\mathrm{up}}
  +a(Z_{\mathrm{exc}}\cdot A_{\mathrm{up}}).
\tag{O8}
\]

All terms on the right are nonnegative. Since the final degree of \(A'\) is zero, its degree was zero initially, and it was disjoint from every previously contracted curve. Its self-intersection therefore did not change. Hence \(A^2=(A')^2=-1\), contradicting (O7).

It follows that every coefficient is positive:

\[
a_j\in\{1,2\}.
\tag{O9}
\]

This argument is insensitive to the order of the vertical contractions.

## 3. Coefficients equal to two cannot occur

Now read the same sequence in the blowup direction, beginning with \(S_0\). If a point on one vertical component is blown up with coefficient \(a>0\), the degree of its strict transform drops by \(a\), while the new exceptional curve has degree \(a\). If the point is an intersection of two components, both old degrees drop by \(a\). Nefness therefore has two useful consequences:

1. A degree zero component can never meet a later blowup center.
2. Once all positive component degrees are \(1\), no coefficient \(2\) blowup is possible.

Fix a fiber. Before the first blowup on it, there is one component, of degree \(2\) and self-intersection \(0\). If its first blowup had coefficient \(2\), its strict transform would have degree zero and self-intersection \(-1\). By consequence 1, this curve would never be touched again, so it would survive as a degree zero \((-1)\)-curve on \(S\), contradicting (O7).

The first blowup on this fiber therefore has coefficient \(1\), and produces two positive components, each of degree \(1\). Consequence 2 excludes every later coefficient \(2\) over the same base point. Apply this independently to every modified fiber. This proves (O2).

For clarity, zero coefficient blowups have already been excluded in §2. Without that exclusion, the persistence argument for the degree zero \((-1)\)-curve would not be valid.

## 4. The conductor descends and the normalization is canonical

At each step,

\[
B_j=\sigma_j^*B_{j-1}+(a_j-1)Z_j.
\tag{O10}
\]

By (O2), these are exact pullbacks. On the ruled model,

\[
B_0=\sum_{t\in T} b_tF_t
\]

with \(b_t\ge0\). Hence \(B=h^*Z\) for \(Z=\sum b_tt\).

The normalization duality statement established in the preceding note is

\[
R\mu_*\mathcal O_S(-B)=I_{\bar E/E}.
\tag{O11}
\]

Since \(\bar E\) has rational singularities, \(R\mu_*\mathcal O_S=\mathcal O_{\bar E}\). The projection formula applied to \(B=h^*Z\) proves the conductor equality in (O3).

Equivalently,

\[
K_S=\mu^*\bigl(\nu^*K_E-\bar h^*Z\bigr).
\tag{O12}
\]

Pushing the compatible canonical divisors down gives

\[
K_{\bar E}=\nu^*K_E-\bar h^*Z.
\tag{O13}
\]

Thus \(K_{\bar E}\) is Cartier and \(\mu\) is crepant. A rational Gorenstein surface singularity is a rational double point, equivalently Du Val; see the Stacks Project, §54.12, and the standard canonical surface classification. One can also read the conclusion directly from the resolution: every \(\mu\)-exceptional component \(A\) satisfies \(K_SA=0\), hence \(A^2=-2\), and the exceptional intersection matrix is negative definite.

Finally,

\[
h_*\mathcal O_S(-B)=\mathcal O_T(-Z).
\]

This identifies \(Z\) intrinsically with the divisor of the pushed conductor ideal \(J\) of [conductor-type.md](conductor-type.md), rather than only with a divisor depending on \(S_0\). In particular,

\[
J=\mathcal O_T(-Z)\subseteq\mathfrak c_C,\qquad \ell=\deg Z.
\tag{O14}
\]

Equation (O14) does **not** assert \(J=\mathfrak c_C\). The new pullback theorem concerns the intrinsic ideal \(J\), not an identification with the base curve conductor.

## 5. Fiber structure and the relative conic embedding

The morphism \(\bar h\) is flat: the normal surface \(\bar E\) is Cohen–Macaulay, the base is a smooth curve, and a nonzero base parameter is a nonzerodivisor. Since \(\bar E\) is now Gorenstein, every scheme theoretic fiber \(G_t\) is a Gorenstein curve.

The preceding normalization calculation gives

\[
\bar h_*\mathcal O_{\bar E}=\mathcal O_T,\qquad
R^1\bar h_*\mathcal O_{\bar E}=0.
\]

Flatness and cohomology and base change give, for every \(t\),

\[
H^0(G_t,\mathcal O_{G_t})=\mathbb C,\qquad
H^1(G_t,\mathcal O_{G_t})=0.
\tag{O15}
\]

The bundle \(-K_{\bar E}\) is relatively ample, because (O13) differs from \(-\nu^*K_E\) only by a base pullback. Its degree on every whole fiber is \(2\).

Here is an explicit check which includes nonreduced fibers and avoids applying the integral-curve genus zero theorem outside its scope.

### 5.1 The possible resolution fibers

Because every blowup coefficient is \(1\), no blowup center meets a component of degree zero. On any vertical component of a resolution fiber,

\[
-MA=-K_SA=2+A^2.
\tag{O16}
\]

After the first blowup, the positive components have degree \(1\) and self-intersection \(-1\); all degree zero components are \((-2)\)-curves.

At a smooth point of one positive component, another blowup replaces that positive end by a new positive end and makes the old component a degree zero \((-2)\)-curve. Blowing up the intersection of the two positive components changes both to degree zero \((-2)\)-curves and introduces one positive component of fiber multiplicity \(2\). This intersection operation can happen only while the two positive components are adjacent. Thereafter no blowup center meets a degree zero component.

It follows that the fiber on \(\bar E\), after the degree zero curves are contracted, has one of these cycle types:

\[
G_t=G,\qquad G_t=G_1+G_2,\qquad G_t=2G.
\tag{O17}
\]

In the first case there were no blowups on that fiber and \(G\simeq\mathbf P^1\). In the second case both components have relative anticanonical degree \(1\); in the third the reduced component has degree \(1\).

### 5.2 The fiber schemes are plane conics

Every reduced irreducible curve \(A\) contracted by \(\bar h\) has \(H^1(A,\mathcal O_A)=0\). Indeed, apply the quotient sequence of \(A\) to \(R^1\bar h_*\mathcal O_{\bar E}=0\), using the cohomological dimension bound \(R^2\bar h_*\mathcal I_A=0\). Since \(A\) is integral, its arithmetic genus is the sum of the genus of its normalization and its normalization defect. Both vanish. Thus \(A\) is a smooth \(\mathbf P^1\).

If \(G_t=G_1+G_2\), then it is generically reduced and Cohen–Macaulay, hence reduced everywhere. Its two components are smooth rational curves. Connectedness and (O15), or the normalization exact sequence, show that they meet in precisely one ordinary node. Thus \(G_t\) is a reduced plane conic.

If \(G_t=2G\), write \(\mathcal N\) for the nilradical of \(\mathcal O_{G_t}\). At the generic point of \(G\), the normal surface has a discrete valuation ring and \(G_t\) has length \(2\). Hence \(\mathcal N^2\) vanishes generically. It is therefore supported at finitely many points, and must vanish everywhere because \(\mathcal O_{G_t}\) is Cohen–Macaulay of pure dimension one. Also \(\mathcal N\), as an \(\mathcal O_G\)-module, is torsion free of rank one. Consequently

\[
\mathcal N\simeq\mathcal O_{\mathbf P^1}(d).
\]

Taking Euler characteristics in

\[
0\longrightarrow\mathcal N
\longrightarrow\mathcal O_{G_t}
\longrightarrow\mathcal O_G\longrightarrow0
\]

and using (O15) gives \(d=-1\). Such a ribbon is the double line: its square zero algebra extensions are classified by

\[
\operatorname{Ext}^1_{\mathbf P^1}
  (\Omega_{\mathbf P^1},\mathcal O_{\mathbf P^1}(-1))
=H^1(\mathbf P^1,\mathcal O_{\mathbf P^1}(1))=0.
\]

This last vanishing can be checked directly by choosing local retractions to the smooth reduced line; differences on overlaps are derivations into \(\mathcal O(-1)\). Thus there is one isomorphism class, realized by a double line in \(\mathbf P^2\).

All fibers are therefore plane conics, including the double line. The relative anticanonical sheaf restricts to \(\mathcal O_{\mathrm{conic}}(1)\); its pushforward has rank \(3\), its higher direct image vanishes, and evaluation embeds \(\bar E\) into the associated \(\mathbf P^2\)-bundle. These assertions also follow directly from Tanaka, Proposition 2.7, whose conic-bundle hypotheses have now been checked.

## 6. The integer n is exactly the discriminant degree

Let \(n_t\) be the number of point blowups over \(t\) in a ruled presentation of the minimal resolution. Each point blowup adds one irreducible component to that fiber, so

\[
n_t=\#\operatorname{Irr}(h^{-1}(t))-1.
\tag{O18}
\]

Since \(\mu\) is the intrinsic minimal resolution, the right hand side is independent of the ruled presentation. Thus \(n_t\), as well as its sum \(n\), is intrinsic.

For a canonical surface conic bundle over a smooth curve, Tanaka, Theorem 6.3, identifies (O18) with the local order of the discriminant. The complete list is:

| Fiber of \(\bar h\) | \(n_t=\operatorname{ord}_t\Delta_{\bar h}\) | Singularities of \(\bar E\) on the fiber |
|---|---:|---|
| Smooth conic | \(0\) | None |
| Two reduced lines | \(n_t\ge1\) | One \(A_{n_t-1}\); \(A_0\) means the surface is smooth |
| Double line | \(2\) | Two \(A_1\) points |
| Double line | \(n_t\ge3\) | One \(D_{n_t}\), with \(D_3=A_3\) |

In particular, only the \(A\) and \(D\) series occur on \(\bar E\); no exceptional \(E_6,E_7,E_8\) surface configuration occurs in this relative degree two setting.

For a direct local description, over \(\mathbb C[[t]]\) the two singular-fiber equations can be taken to be

\[
xy+t^{n_t}z^2=0\quad(n_t\ge1),
\tag{O19}
\]

and

\[
x^2+t y^2+t^{n_t-1}z^2=0\quad(n_t\ge2).
\tag{O20}
\]

The determinant orders are respectively \(n_t\) and \(n_t\). In the second case, normality excludes a common power \(t^a\), \(a\ge2\), in the last two terms, since that would make the total surface singular along the whole reduced central line. These are precisely Tanaka, Propositions 6.4–6.5. The resolution graphs also follow from the allowed blowups in §5.1: the reduced case is a chain with two \((-1)\) ends; the nonreduced case has either two disjoint exceptional \((-2)\)-curves or a \(D_{n_t}\) exceptional configuration attached to the remaining \((-1)\)-curve.

This proves (O4) and (O5), and substitution into the previously established identities gives (O6).

## 7. Actual cycles in the smooth threefold

It is useful to distinguish the conic on \(\bar E\) from its image in \(X\). Every reduced irreducible curve \(F\) contracted by \(f\) is a smooth \(\mathbf P^1\): apply the quotient sequence of \(F\), the retained \(R^1f_*\mathcal O_X=0\), and \(R^2f_*\mathcal I_F=0\), then use the arithmetic genus formula as in §5.2.

For a component \(G_i\) of \(G_t\), let

\[
m_i=\operatorname{mult}_{G_i}G_t,\quad
d_i=\deg(G_i\to\nu(G_i)),\quad
\lambda_i=-E\cdot\nu(G_i).
\]

The numbers \(d_i,\lambda_i\) are positive integers and

\[
\boxed{\sum_i m_id_i\lambda_i=2.}
\tag{O21}
\]

The following table retains every possibility in this degree count:

| Conic on \(\bar E\) | Map of reduced components to \(X\) | Pushforward cycle | Minimum \(n_t\) |
|---|---|---|---:|
| Smooth conic | Isomorphism to \(F\), \(-EF=2\) | \(F\) | \(0\) |
| Smooth conic | Degree \(2\) to \(F\), \(-EF=1\) | \(2F\) | \(0\) |
| Two lines | Isomorphisms to distinct \(F_1,F_2\), each of degree \(1\) | \(F_1+F_2\) | \(1\) |
| Two lines | Both map isomorphically to the same \(F\), of degree \(1\) | \(2F\) | \(1\) |
| Double line | Its reduced line maps isomorphically to \(F\), of degree \(1\) | \(2F\) | \(2\) |

In the third row, the reduced image is again an ordinary nodal union: it is connected, its components are smooth rational curves, and \(H^1\) of its structure sheaf vanishes by the same quotient argument. The fourth row is a possible identification under normalization and has not been excluded here. The second row is a finite degree two map from a smooth conic; it is not a multiple fiber of \(\bar h\).

The table is a list of necessary possibilities, not a claim that each is realized by a compact contraction. In particular, the degree count alone leaves a degeneration to \(2F\) with no discriminant payment when a smooth normalized fiber maps two to one.

## 8. What this changes in the remaining conductor problem

Let

\[
Z=\sum b_tt,\qquad
\ell_p=\sum_{t\mapsto p}b_t,\qquad
n_p=\sum_{t\mapsto p}n_t.
\]

Include nonsingular base points in these sums when they support conductor or singular conic fibers. The exact local contributions to the Chern formula are now

\[
c_2(X)E
 =4(g(T)-1)+
  \sum_{p\in C}\bigl(8\ell_p-12\delta_p+2n_p\bigr).
\tag{O22}
\]

The original quantities have acquired geometric meanings: \(\ell_p\) is a whole-fiber conductor order on the canonical conic bundle, while \(n_p\) is its discriminant multiplicity over the analytic branches at \(p\).

For the curve conductor colength \(c_p\), put

\[
\mathcal D_p=(3\delta_p-2c_p)_+.
\]

One precise sufficient local compensation statement would be

\[
\boxed{
n_p+4(\ell_p-c_p)\ \ge\ 2\mathcal D_p.
}
\tag{O23}
\]

Indeed, \(\ell_p\ge c_p\) is already known. If \(3\delta_p-2c_p>0\), (O23) is exactly what makes the summand in (O22) nonnegative; if that expression is nonpositive, the summand is nonnegative without any further condition. Thus (O23) at every point would imply \(c_2E\ge4(g(T)-1)\).

This note does not prove (O23). It makes explicit why merely counting non-smooth fibers is insufficient: the second row of the table in §7 still permits a degree two image cycle over a point with \(n_t=0\). Also, the finite gluing of the conductor schemes has not been recovered from the canonical conic bundle or its discriminant.

The existing canonical-module argument still proves zero deficit at every center point of Cohen–Macaulay type at most two. A restriction on the remaining higher-type gluing, or an estimate such as (O23), is still required for an unrestricted degree-one Chern lower bound.

## 9. References and scope

1. [type-iii-conductor.md](type-iii-conductor.md) and [conductor-type.md](conductor-type.md) in the current attempt: rationality of \(\bar E\), effective vertical \(B\), the common conductor duality, relative nefness, and the original exact cube/Chern identities. The new input in §§2–4 is the use of the **minimal** normalized resolution to eliminate coefficients \(0\) and \(2\).
2. [The Stacks Project, §54.12, Rational double points](https://stacks.math.columbia.edu/tag/0BGB): rational Gorenstein surface singularities are rational double points. The complex algebraic setting here satisfies the excellence and normal-completion requirements.
3. [H. Tanaka, *Discriminant divisors for conic bundles*, arXiv:2308.08119v2](https://arxiv.org/html/2308.08119v2), Proposition 2.7, Theorem 6.3, and Propositions 6.4–6.5: relative anticanonical embedding, local discriminant multiplicities, and the \(A/D\) classification for canonical surface conic bundles. These are applied only after flatness, canonical singularities, and every fiber's conic structure have been established.
4. [The Stacks Project, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T): higher direct images of coherent sheaves vanish above the fiber dimension; used for the reduced contracted curves.

No Brown–Wemyss classification, local contraction-algebra identification, or smoothness assumption on \(C\) is needed for the structural theorem. The theorem concerns the normalization and its fibers; it does not identify the finite conductor gluing and therefore does not yet bound the local type of \(C\).

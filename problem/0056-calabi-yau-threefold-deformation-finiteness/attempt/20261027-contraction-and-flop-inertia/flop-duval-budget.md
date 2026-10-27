# Du Val transport and the exact width budget for directed simple flops

Date: 2026-10-28 (Asia/Shanghai). Status: continuation of the Euler-defect and flop-inertia notes. Proofs supplied; independent review pending. This is a geometric refinement of the Euler-neutral sector, not a proof of unrestricted CY3 deformation finiteness.

Fourth-batch continuation: [finite marking](flop-finite-marking.md) controls all negative-step marked covectors for a fixed Du Val seed with positive cube or with irrational ruled resolution. In the smooth irrational ruled case they come from at most \(2(\rho(E_0)-2)\) seed-effective classes, bounded by the ruling fiber. The bounds remain dependent on the seed and do not control every varying prime.

## 1. Result and relation to the preceding attempt

The preceding Euler identity leaves a normal seed prime in the local sector

\[
-E_j\gamma_j=1,\qquad n_{j,d}=0\quad(d\ge2).
\]

For a simple flop, its width \(w_j=n_{j,1}\) can still exceed one. The new observation is that such excess width is paid for by **Du Val exceptional curves already present on the seed surface resolution**. A nonpositive path cannot replenish their total number, even if it contains arbitrarily many zero-intersection flops.

Let \(E_0\) be a prime Du Val Cartier divisor in a smooth projective CY3. Let

\[
X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_k
\tag{DT1}
\]

be a finite sequence of projective elementary simple flops between smooth threefolds, with reduced exceptional curves \(C_j\simeq\mathbb P^1\), such that

\[
E_jC_j\le0
\tag{DT2}
\]

for the prime strict transforms \(E_j\). Here “simple” means that the reduced exceptional locus of each contraction is one smooth rational curve; it does not mean ordinary \((-1,-1)\).

Let \(\pi_j:S_j\to E_j\) denote the minimal surface resolution, let

\[
r(E_j)=\#\{\pi_j\text{-exceptional irreducible curves}\}
\tag{DT3}
\]

be the sum of its ADE ranks, and let \(\rho(E_j)\) be its numerical divisor rank. Put \(J_-=\{j:E_jC_j<0\}\) and \(k_-=|J_-|\).

**Theorem.** Every \(E_j\) is Du Val. At a negative step, \(E_jC_j=-1\), the actual curve class \([C_j]\) is primitive in the numerical lattice, and the full local spectrum has \(n_{j,1}=w_j>0\), \(n_{j,d}=0\) for \(d\ge2\). The surface transformation is a morphism \(E_j\to E_{j+1}\); on minimal resolutions it is a composition of exactly \(w_j\) smooth point blowdowns. Consequently

\[
\boxed{
\begin{aligned}
\sum_{j\in J_-}w_j
 &=\rho(S_0)-\rho(S_k),\\
k_-&=\rho(E_0)-\rho(E_k),\\
\sum_{j\in J_-}(w_j-1)
 &=r(E_0)-r(E_k)\le r(E_0).
\end{aligned}}
\tag{DT4}
\]

A zero-intersection step leaves the minimal resolution unchanged up to isomorphism and preserves both \(\rho(E_j)\) and \(r(E_j)\). It can nevertheless change the restrictions of the marked ambient divisor classes.

In particular,

\[
\#\{j\in J_-:w_j>1\}\le r(E_0),
\qquad
w_j\le r(E_0)+1.
\tag{DT5}
\]

If \(E_0\) is smooth, all its transforms remain smooth and every negative step is ordinary of width one, **also when zero-intersection flops are interspersed**. The earlier smooth-prime argument required every step to be strictly negative.

The normal-seed application is conditional on the endpoint package used in [Euler transport](flop-defect-transport.md). Its identity (ET1) implies that a normal seed reaching the degree-one type-III sector has rational Gorenstein, hence Du Val, singularities. Once that implication is available, the theorem above supplies the previously missing intermediate normality and exact resolution transport. The theorem stated directly for a Du Val seed requires neither that endpoint package nor the seed Hessian assumptions.

## 2. Literature inputs and conventions

The proof uses the following established inputs with the indicated scope.

- Characteristic-zero inversion of adjunction: for a reduced prime Cartier divisor \(E\) in a smooth variety, \(E\) klt is equivalent to \((X,E)\) plt near \(E\). A plt boundary component is normal. See Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Theorem 5.50; the characteristic-zero statement is also recorded in the introduction of [Das, arXiv:1310.8252v4](https://arxiv.org/pdf/1310.8252).
- The negativity lemma for an exceptional divisor of a projective birational morphism, and relative Kawamata–Viehweg vanishing. The latter is used only on a smooth variety, with boundary zero and a relatively nef divisor; the morphism is birational, so relative bigness is automatic. An explicit relative formulation is [Fujino, *Canonical bundle formula and vanishing theorem*, Theorem 3.3](https://www.math.kyoto-u.ac.jp/~fujino/cano-vani-bessatsu.pdf#page=8).
- Du Val surfaces have crepant minimal resolutions by ADE configurations of \((-2)\)-curves; canonical Gorenstein surface singularities are Du Val. The elementary resolution facts are recalled in [Reid, *The Du Val singularities*, §2 and Theorem 2.1](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf#page=6). The graph argument for negative contractions below is supplied rather than imported from a classification. Compare [Kollár, arXiv:math/9802053, Theorem 9.6 and its proof](https://arxiv.org/pdf/math/9802053#page=32), whose statement is formulated over the reals.
- For a rank-one smooth threefold flop, Wilson's nonnegative local multiplicities give the cubic and Chern transformation laws. We use [Wilson, Proposition 2.1, equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4#page=4), in the primitive numerical class convention.

The nonnegative integer \(r(E)\) in (DT3) is not the dimension \(r_-(E)\) of the span of marked negative flop directions in [flop inertia](flop-inertia.md). They measure different things. For a Du Val surface,

\[
\rho(S)=\rho(E)+r(E).
\tag{DT6}
\]

Indeed, the exceptional intersection matrix is negative definite, and rational double points are \(\mathbb Q\)-factorial. Over \(\mathbb R\), pullback identifies \(N^1(E)\) with the subspace orthogonal to the exceptional curves.

## 3. Du Val singularities persist under nonpositive flops

This step permits arbitrary elementary flopping loci; simplicity is only needed later.

Consider one flop \(X\dashrightarrow X^+\) over \(Z\), and a common smooth resolution

\[
p:W\to X,\qquad q:W\to X^+.
\]

Let \(E\) be Du Val and assume that \(E\) is nonpositive on the contracted ray. Its strict transform is \(E^+\). Since the flop is an isomorphism in codimension one,

\[
B=p^*E-q^*E^+
\tag{DT7}
\]

is exceptional for both \(p\) and \(q\). If a curve \(A\) is contracted by \(q\), then \(p_*A\) is zero or an effective curve contracted by \(X\to Z\). Therefore

\[
B A=(p^*E)A\le0.
\]

Thus \(-B\) is \(q\)-nef and exceptional, and the negativity lemma gives

\[
B\ge0.
\tag{DT8}
\]

When \(E\) is trivial on the contracted ray, the same argument applies to both signs and gives \(B=0\).

Inversion of adjunction makes \((X,E)\) plt. The flop is crepant for the ambient canonical divisor. For every exceptional divisorial valuation, comparison on a sufficiently high common resolution gives

\[
a(F;X^+,E^+)=a(F;X,E)+\operatorname{mult}_F B
\ge a(F;X,E)>-1.
\tag{DT9}
\]

Consequently \((X^+,E^+)\) remains plt. Its boundary \(E^+\) is normal and klt. It is Cartier in a smooth threefold, so \(K_{E^+}\) is Cartier. Klt discrepancies are then integers greater than \(-1\), hence nonnegative. Thus \(E^+\) is canonical, equivalently Du Val. Induction proves the first assertion of the theorem.

This argument does not infer normality from equality of Euler characteristics. It establishes normality through the actual discrepancy comparison.

## 4. The surface image is normal

Write \(f:X\to Z\) for one simple flopping contraction, and let \(D=f(E)\) be the scheme-theoretic image. Since \(-E\) is \(f\)-nef and \(f\) is birational, relative vanishing gives

\[
R^if_*\mathcal O_X(-E)=R^if_*\mathcal O_X=0\qquad(i>0).
\tag{DT10}
\]

Here \(K_X\sim0\), and the second equality uses the zero divisor, which is relatively nef and big for a birational morphism.

Pushing forward the ideal sequence of \(E\) gives

\[
f_*\mathcal O_E=\mathcal O_D,\qquad
R^if_*\mathcal O_E=0\quad(i>0).
\tag{DT11}
\]

As \(E\) is integral and normal, the equality of structure sheaves implies that \(D\) is integral and normal. In particular \(h=f|_E:E\to D\) is a proper birational morphism with connected fibers. Its exceptional locus is either empty or the single curve \(C\).

For example, normality can be checked on an affine open \(U\subset D\): its coordinate ring equals the ring of regular functions on the normal variety \(h^{-1}U\), which is integrally closed in their common function field. Because \(E\) has rational singularities and (DT11) has no higher direct images, a resolution of \(E\) also has no higher structure-sheaf direct images over \(D\).

## 5. Negative step: a chain ending in one \((-1)\)-curve

Suppose \(EC<0\). Effectivity forces \(C\subset E\). Let \(\pi:S\to E\) be its minimal resolution and let \(\widetilde C\) be the strict transform of \(C\).

The map \(\widetilde C\to C\) is proper, quasi-finite and birational, hence an isomorphism because \(C\simeq\mathbb P^1\) is normal. Thus \(\widetilde C\) is a smooth rational curve. Put \(a=-EC>0\), using the **actual** reduced curve class. Crepancy and adjunction give

\[
K_S\widetilde C=K_EC=EC=-a,\qquad
\widetilde C^2=a-2.
\tag{DT12}
\]

The curve is exceptional for \(h\pi:S\to D\). Negative definiteness of the exceptional intersection matrix forces \(\widetilde C^2<0\). Since \(a\) is a positive integer,

\[
a=1,\qquad \widetilde C^2=-1.
\tag{DT13}
\]

All other exceptional curves over the point \(f(C)\) are the \((-2)\)-curves resolving the Du Val points of \(E\) on \(C\). The fiber is connected.

### Why only a chain is possible

Contract the \((-1)\)-curve \(\widetilde C\) on the smooth surface \(S\). If it met another exceptional curve with intersection multiplicity at least two, that curve's new self-intersection would be at least \(-2+2^2>0\), contradicting negative definiteness of the residual exceptional intersection form. If it met two distinct \((-2)\)-curves, their transforms would be two intersecting \((-1)\)-curves; the resulting \(2\times2\) principal matrix would have nonpositive determinant, again contradicting negative definiteness.

Therefore the \((-1)\)-curve has at most one neighbor, with intersection one. If the connected fiber has another component, this unique neighbor becomes the next \((-1)\)-curve after contraction. The same argument applies repeatedly. Connectedness rules out a separate residual component once the chain has ended.

Thus the entire connected exceptional fiber consists of one \((-1)\)-curve at an end and \(m-1\) successive \((-2)\)-curves, for some \(m\ge1\). It contracts through exactly \(m\) smooth point blowdowns. After those contractions the map to the normal surface \(D\) is finite and birational near the image point, hence an isomorphism there. In particular \(D\) is smooth at that point.

For \(m>1\), \(E\) has exactly one singular point along \(C\), of type \(A_{m-1}\), and \(\widetilde C\) meets an end of its resolution chain. For \(m=1\), \(E\) is smooth along \(C\). This is the usual inverse \((1,m)\)-blowup geometry, derived here from the exceptional intersection matrix.

### The opposite surface is this contraction

By §3, \(E^+\) is Du Val, and its image under \(f^+:X^+\to Z\) is the same surface \(D\). Away from \(f(C)\), the surface map \(h^+:E^+\to D\) is an isomorphism.

If \(h^+\) had an exceptional curve, that curve would be \(C^+\), and

\[
K_{E^+}C^+=E^+C^+>0.
\]

But \(D\) is smooth near its image. Since \(E^+\) is canonical, the relative canonical divisor

\[
K_{E^+}-(h^+)^*K_D
\]

is effective and exceptional. It would also be \(h^+\)-nef, because the only contracted ray has positive canonical degree. The negativity lemma forces it to be nonpositive, a contradiction. Hence \(h^+\) has no exceptional curve and is an isomorphism.

We have proved that the surface map \(E\dashrightarrow E^+\) is exactly the morphism \(h:E\to D=E^+\). On global minimal resolutions, this induces a morphism \(S\to S^+\) consisting of \(m\) point blowdowns; the resolutions of all other singular points agree.

### Identification of \(m\) with the flop width

Equation (DT13) also fixes the numerical normalization. If \([C]=b\gamma\) for a primitive integral ray generator \(\gamma\), then

\[
1=-EC=b(-E\gamma).
\]

Both factors are positive integers, so \(b=1\) and \(-E\gamma=1\). There is no hidden divisibility factor.

Both surfaces have rational singularities and birational resolutions, so their structure-sheaf Euler characteristics agree. Wilson's transformation formulas and

\[
\chi(\mathcal O_E)=\frac{2E^3+c_2(X)E}{12}
\]

therefore give

\[
0=\frac{T-S}{6},\qquad
S=\sum d\,n_d,\quad T=\sum d^3n_d.
\tag{DT14}
\]

Positivity of the \(n_d\) yields \(n_d=0\) for \(d\ge2\). For a simple smooth flop, every local GV index from \(1\) through the scheme-theoretic length \(\ell\) has positive multiplicity. Thus \(\ell=1\), and \(n_1\) is precisely Reid's width; see [Toda, arXiv:1411.1505, Example 1.2, Remark 1.4 and Definition 2.4](https://arxiv.org/pdf/1411.1505). Put \(w=n_1=S=T\). Since \(K_S^2=E^3\) and \(m\) smooth blowdowns increase the canonical square by \(m\),

\[
m=K_{S^+}^2-K_S^2=(E^+)^3-E^3=T=w.
\tag{DT15}
\]

Thus this step removes \(w\) resolution Picard classes, one surface Picard class, and \(w-1\) ADE exceptional curves:

\[
\rho(S)-\rho(S^+)=w,\quad
\rho(E)-\rho(E^+)=1,\quad
r(E)-r(E^+)=w-1.
\tag{DT16}
\]

## 6. Zero step: common minimal resolution and no ADE replenishment

Suppose now that \(EC=0\). If \(C\not\subset E\), effectivity and degree zero imply \(C\cap E=\varnothing\). The surfaces are then unchanged.

If \(C\subset E\), the normal surface image \(D\) is available from §4. On the minimal resolution,

\[
K_S\widetilde C=0,\qquad \widetilde C^2=-2.
\]

All exceptional curves of \(S\to D\) are therefore smooth rational \((-2)\)-curves with negative definite intersection matrix. They form an ADE configuration. Together with the rationality conclusion following (DT11), this is the standard resolution characterization of a Du Val singularity. Consequently \(D\) is Du Val and \(S\to D\) is its minimal crepant resolution.

On the other side, \(E^+C^+=0\). Its image contains \(f(C)\). If \(C^+\) were not contained in \(E^+\), the effective degree-zero restriction would imply \(E^+\cap C^+=\varnothing\), so the image could not contain that point. Thus \(C^+\subset E^+\), and the same argument shows that \(S^+\to D\) is the minimal crepant resolution.

Uniqueness of the minimal resolution gives \(S\simeq S^+\) over \(D\). Locally over the contraction point, each partial resolution retains precisely one of the exceptional curves of this common resolution. Accordingly

\[
r(E)=r(D)-1=r(E^+),\qquad
\rho(E)=\rho(E^+).
\tag{DT17}
\]

This proves that zero-intersection steps cannot increase the total ADE rank. They may alter which partial resolution and which singularity decomposition occurs; individual singularity types are not asserted to persist.

Summing (DT16) and (DT17) proves (DT4).

## 7. Sharp local model: width greater than one is real

The budget is attained by the usual pagoda local geometry. Consider the affine hypersurface

\[
Z_w:\quad xy=(z-t^w)(z+t^w),\qquad w\ge1,
\tag{DT18}
\]

and the small resolution described using \([u:v]\in\mathbb P^1\) by

\[
xu=(z-t^w)v,\qquad (z+t^w)u=yv.
\tag{DT19}
\]

The charts \(u=1\) and \(v=1\) have coordinates \((y,t,v)\) and \((x,t,u)\), respectively, and are smooth. Let \(E\) be the strict transform of the smooth Weil plane branch \(x=z-t^w=0\) in \(Z_w\).

On the first chart its equation is

\[
yv=2t^w,
\tag{DT20}
\]

while on the second it is \(x=0\). Hence \(E\) has exactly an \(A_{w-1}\) point on its exceptional curve if \(w>1\). Its surface contraction is the inverse \((1,w)\)-blowup of the smooth \((y,t)\)-plane; the opposite strict transform is that smooth plane.

On the overlap the threefold transition is

\[
u=v^{-1},\qquad x=v^2y-2vt^w,\qquad t=t.
\tag{DT21}
\]

For \(w\ge2\), its linear normal transition gives \(N_{C/X}\simeq\mathcal O\oplus\mathcal O(-2)\). These are genuine higher-width local flops. The pagoda has width \(w\), as computed in [Donovan–Wemyss, arXiv:1309.0698v5, Examples 3.10 and 3.12](https://arxiv.org/pdf/1309.0698#page=19). Equations (DT20)–(DT21) explicitly display the surface singularity that pays the \(w-1\) budget.

This is a local smooth threefold model, not a claimed compact CY3 realization for every \(w\). It does show why replacing “Euler-neutral” by “ordinary Atiyah” would be false. In contrast, width one in our negative-step theorem means the surface is smooth along \(C\); the normal sequence is then \(\mathcal O(-1)\to N_{C/X}\to\mathcal O(-1)\), so that particular step is ordinary.

## 8. Endpoint budget and the improved Hessian obstruction

Suppose the path ends at a primitive type-III exceptional prime. If \(E_0\) is Du Val, the preceding theorem makes \(E_k\) normal. The endpoint structure-sheaf identity \(f_*\mathcal O_{E_k}=\mathcal O_C\) then forces the image curve to be normal, hence smooth. In characteristic zero the generic exceptional fiber is smooth; its algebra of constants is \(\mathbb C(C)\), so it is geometrically connected and the Stein degree is one.

Let \(g=g(C)\). The minimal resolution \(S_k\) retains the actual morphism to \(C\). Contracting vertical \((-1)\)-curves therefore gives a \(\mathbf P^1\)-bundle over \(C\), including when \(g=0\); the relatively minimal model here cannot be \(\mathbf P^2\). Hence

\[
K_{S_k}^2\le8(1-g),\qquad
\chi(\mathcal O_{E_k})=1-g.
\]

Thus

\[
c_k:=c_2(X_k)E_k\ge4(g-1).
\tag{DT22}
\]

This lower bound has been proved here only in the propagated Du Val sector. It is not a universal \(-6\) assertion for arbitrary type-III primes.

Each negative step drops the Chern pairing by \(2w_j\), and zero steps leave it unchanged. Therefore, with \(c_0=c_2(X_0)E_0\),

\[
\boxed{
\sum_{j\in J_-}w_j
=\frac{c_0-c_k}{2}
\le\frac{c_0+4-4g}{2}.
}
\tag{DT23}
\]

Together with (DT4), this gives the more detailed exact count

\[
\boxed{
k_-=\frac{c_0-c_k}{2}-r(E_0)+r(E_k).
}
\tag{DT24}
\]

Excess width is thus not a new way to acquire more independent negative directions: it consumes Chern drop and ADE rank while contributing only one step. The dimension of the span of marked negative directions is at most \(k_-\).

For the Hessian theorem of [flop inertia](flop-inertia.md), retain its explicit inherited seed package (ND1)–(ND3). Write \(h=H^2E_0\), and let \(m=R_F-2\) and \(\varepsilon>0\) be its type-III spectral constants. At negative steps the primitive marked curve class is the actual \(C_j\), and the accumulated correction is exactly

\[
\mathcal N_E=\frac1h\sum_{j\in J_-}w_j\gamma_j^{\otimes2}.
\tag{DT25}
\]

Consequently an endpoint wall sufficiently close to the seed null wall requires

\[
\begin{aligned}
k_-&\ge m,\\
c_0-c_k&\ge2\bigl(m+r(E_0)-r(E_k)\bigr),\\
\frac{M^2(c_0-c_k)}h&\ge2m\varepsilon,
\qquad M=\max_{j\in J_-}\|\gamma_j\|.
\end{aligned}
\tag{DT26}
\]

The last inequality now has moment ratio exactly one, replacing the general simple-flop factor \(410/29\). The first two follow from the actual surface factorization, and the last follows by taking the trace in the spectral lower bound. Their geometric application is conditional on the same unreviewed source seed package as the earlier Hessian note.

For example, a uniformly bounded ADE rank permits only uniformly many higher-width negative steps. When \(r(E_0)=0\), all the negative charge is carried by width-one ordinary flops. This closes local-width escape for a fixed Du Val seed; it does not itself close the remaining marked-norm escape as the seed prime varies.

## 9. The precise remaining marking issue

It is tempting to infer bounded marked curve norms from the preservation of the minimal surface resolution during zero steps. Even for an ordinary flop this inference is unjustified.

Suppose \(E\) is smooth, \(C\subset E\), \(EC=0\), and the ambient flop is ordinary. Then \(C_E^2=-2\), and §6 identifies \(E^+\) with \(E\) over their common \(A_1\) surface contraction. In the common threefold blowup \(p:W\to X\), \(q:W\to X^+\), with exceptional divisor \(F\), one has

\[
q^*D^+=p^*D+(DC)F
\tag{DT27}
\]

for every marked divisor class \(D\). The strict transform \(\widetilde E\) is isomorphic to \(E\), and \(F|_{\widetilde E}=C\). Restriction therefore gives, under the intrinsic surface identification,

\[
\boxed{
D^+|_{E^+}=D|_E+(DC)C.
}
\tag{DT28}
\]

This is the reflection \(s_C(x)=x+(xC)C\) in the \((-2)\)-class. It preserves the surface intersection form and canonical class, but need not preserve a chosen Euclidean norm or ample chamber. Thus “the same smooth surface” does not mean “the same restriction map from the marked ambient divisor space.”

Repeated zero flops would act by products of such reflections whenever the corresponding ambient contractions are actually available. Reflection groups of indefinite or semidefinite surface root configurations need not be bounded. This is a description of the missing control, not a claim that an arbitrary reflection word is realizable by projective CY3 flops, nor a counterexample to finiteness.

The next geometric input would have to control the realized reflection words, the marked restriction maps, or the norms of the negative curves after those words. Bounding the intrinsic Picard number, total ADE rank, or local width alone does not supply that control.

## 10. Scope left open

The result resolves intermediate normality and gives an exact geometric payment for the Euler-neutral widths in the Du Val sector. It does not bound \(\chi(Q_0)-p_0\) for nonnormal seed primes. It does not show that every prime arriving at a degree-two Stein endpoint starts Du Val. It does not remove positive-intersection steps from an arbitrary flop history. The detailed width and graph bookkeeping assumes a simple reduced exceptional curve at each step; reducible rank-one flops require a separate exceptional-graph analysis.

Even for normal seeds in the degree-one endpoint sector, the marked curve norms may still escape through changing restriction maps. No all-class boundedness or deformation-finiteness conclusion is claimed.

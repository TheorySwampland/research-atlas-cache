# Conductor growth or curve escape along directed flop paths

Date: 2026-10-27. Status: new synthesis of the two explicit arguments in this attempt; conditional on the seed package and the simple-flop path specified below. Independent mathematical review remains pending.

Continuation on 2026-10-28 (Asia/Shanghai): the section “Sharper conductor and seed budget” below replaces arbitrary normalization defect by the higher-type conductor deficit and then transports the endpoint cost back to the seed prime. The original estimates remain valid.

Fourth-batch refinement: [finite marking](flop-finite-marking.md) closes the fixed-prime marked-norm problem in two Du Val sectors. For smooth irrational ruled seeds, the remaining norm is bounded by the seed degree of the ruling fiber. The resulting fiber-degree escape uses positive uniform spectral charge and the explicit null-wall limit; it is not a uniform bound over varying primes.

Fifth-batch refinement: the [normalization differential](type-iii-normalization-differential.md) supplies a degree-two lower bound through image-branch multiplicity, with no free section term. Its spectral consequence is proved below. The [compact Schoen example](flop-schoen-obstruction.md) also shows that unrestricted fixed-seed marking finiteness fails for rational \(K^2=0\) seeds; it has a nef Chern-zero fiber and lies outside the no-selector hypotheses used here.

## Result

The normalization formula supplies a Chern lower bound in a singular-image sector where the earlier universal bound is unavailable. Combining it with the signed-inertia theorem gives a quantitative alternative: divisorial endpoint walls approaching the seed null class require either unbounded marked flop-curve norm or growing singularity defect of the endpoint image curve.

This statement concerns actual paths and actual endpoint contractions. It does not assume the unrestricted inequality c₂E ≥ −6 and does not establish finiteness of all flop paths.

## Hypothesis

Use the seed notation and explicit input package (ND1)–(ND3) of [flop inertia](flop-inertia.md). Fix its Euclidean norm on the marked numerical curve space. Consider a finite path of simple flops, each with one reduced exceptional curve C_j, from X to X_k. Let E_k be the exceptional prime of a primitive type-III contraction on X_k, and E_j its strict transforms. Require

\[
E_j C_j\le0\quad\text{at every step}.
\tag{CF1}
\]

Assume the generic exceptional fiber of E_k over its reduced image curve C is geometrically integral. In the notation of [the conductor formula](type-iii-conductor.md), this is the degree-one Stein sector. Set

\[
h=H^2E_0,\qquad c=c_2(X)E_0,\qquad
g=g(C^{\mathrm n}),\qquad
\delta_C=p_a(C)-g,\qquad
M=\max_j\|[C_j]\|.
\tag{CF2}
\]

The norm is taken after transport to the seed marking. It is not automatically the ample degree on the seed. Retain the actual-curve local moment ratio C_* = 410/29 used in (ND19); alternatively take any fixed positive C_* for which the same moment-ratio bound is known on the chosen paths.

For endpoint covering functionals sufficiently close to the seed null ray, there is a seed-dependent constant ε>0, independent of the endpoint and the path, such that

\[
\boxed{
M^2\,\frac{c+4-4g+12\delta_C}{h}
\ge\frac{2(R_F-2)\varepsilon}{C_*}.
}
\tag{CF3}
\]

In particular, the numerator in (CF3) must be positive. If the collection of image defects δ_C is bounded, every sequence of such endpoint walls approaching α must have M→∞. Conversely, if M≤M₀ uniformly, then

\[
\boxed{
\delta_C\ge
\frac{(R_F-2)\varepsilon}{6C_*M_0^2}\,h
-\frac{c+4}{12}
+\frac g3.
}
\tag{CF4}
\]

Thus bounded curve norm forces a linear lower bound on the arithmetic normalization defect in terms of the seed degree of the eventual exceptional prime.

## Proof

Write c_k=c₂(X_k)E_k. The degree-one conductor formula (N4) gives

\[
c_k=4(g-1)-12\delta_C+8b+2q
\ge4(g-1)-12\delta_C,
\qquad b,q\ge0.
\tag{CF5}
\]

The path is nonpositive with respect to E, so its net Chern drop is its total negative Chern variation:

\[
\Delta_E=c-c_k=2\sum_j S_j(-E_jC_j)\ge0.
\tag{CF6}
\]

The spectral estimate (ND21), with m=R_F−2 for a type-III endpoint, gives

\[
M^2\frac{\Delta_E}{h}\ge
\frac{2(R_F-2)\varepsilon}{C_*}.
\tag{CF7}
\]

Combine (CF5) and (CF6):

\[
0\le\Delta_E\le c+4-4g+12\delta_C.
\]

Equation (CF3) follows, and elementary rearrangement with M≤M₀ proves (CF4).

For a sequence of endpoint walls approaching α, the compactness argument in the flop note proves

\[
\frac{c_i}{h_i}\longrightarrow0.
\tag{CF8}
\]

Since c_i is a positive integer under the seed prime-positivity hypothesis, h_i→∞. If δ_{C_i}≤D, then (CF5) supplies the independent uniform lower bound c_{k_i}≥−4−12D. Hence

\[
0\le\frac{\Delta_{E_i}}{h_i}
\le\frac{c_i+4+12D}{h_i}\longrightarrow0.
\]

Equation (CF7) forces M_i→∞. If instead M_i≤M₀, divide (CF4) by h_i and use (CF8) to obtain

\[
\liminf_i\frac{\delta_{C_i}}{h_i}
\ge\frac{(R_F-2)\varepsilon}{6C_*M_0^2}>0.
\tag{CF9}
\]

This proves the stated alternative. ∎

## Sharper conductor and seed budget

The [conductor-type continuation](conductor-type.md) gives, in the same degree-one endpoint sector,

\[
c_k\ge4(g-1)-4\mathcal D(C)+2n,
\qquad
\mathcal D(C)=\sum_{p\in\operatorname{Sing}C}(3\delta_p-2c_p)_+,
\tag{CF10}
\]

where \(c_p\) is the normalized curve-conductor colength and \(n\ge0\) is the unit-coefficient count in its ruled resolution. It is unrelated to the flop multiplicities.

Substitution into (CF6)–(CF7) sharpens (CF3) to

\[
\boxed{
M^2\frac{c+4-4g+4\mathcal D(C)-2n}{h}
\ge\frac{2(R_F-2)\varepsilon}{C_*}.
}
\tag{CF11}
\]

If \(M\le M_0\), this gives

\[
\boxed{
\mathcal D(C)\ge
\frac{(R_F-2)\varepsilon}{2C_*M_0^2}h
-\frac{c+4}{4}+g+\frac n2.
}
\tag{CF12}
\]

Every singular point of local Cohen–Macaulay type at most two contributes zero to \(\mathcal D(C)\). In particular, paths whose endpoints all have such low-type centers require \(M\to\infty\) as their walls approach the seed null wall, even if the total \(\delta_C\) is unbounded. More generally, \(\mathcal D(C)=o(h)\) suffices for that conclusion.

The [Euler transport identity](flop-defect-transport.md) additionally gives

\[
\delta_C+\sum_jG_j=\mathfrak d(E_0),
\qquad
\mathfrak d(E_0)=\chi(Q_0)-p_0,\qquad G_j\ge0.
\tag{CF13}
\]

For a reduced curve, \(c_p\ge\delta_p\), so

\[
0\le\mathcal D(C)\le\delta_C
=\mathfrak d(E_0)-\sum_jG_j.
\tag{CF14}
\]

Consequently bounded curve norms along an accumulating sequence force not only a linear higher-type endpoint deficit but also a linear seed normalization budget:

\[
\liminf\frac{\mathfrak d(E_0)}h
\ge\frac{(R_F-2)\varepsilon}{2C_*M_0^2}>0.
\tag{CF15}
\]

If the seed prime is normal, (CF13) makes \(\delta_C=p_0=G_j=0\); its image curve is smooth. The separate matrix estimate in the transport note then identifies the only surviving negative local spectrum as unit intersection in the primitive class. Its marked curve norms remain unbounded by these arguments.

The third-batch [Du Val refinement](flop-duval-budget.md) proves that every prime transform in this normal-seed sector remains Du Val, and gives the exact simple-flop identities Σw=ρ(S₀)−ρ(Sₖ) and Σ(w−1)=r(E₀)−r(Eₖ). The spectral moment ratio is then exactly one. Zero-intersection steps preserve the intrinsic resolution but can reflect marked divisor restrictions, which is the remaining norm mechanism not controlled by those budgets.

## Degree-two endpoints and branch multiplicity

For this section replace the degree-one endpoint assumption by degree-two Stein type, while retaining the actual nonpositive simple-flop path, marked norm and full seed spectral package. In particular \(R_F>2\) and the positive uniform spectral constant are retained. Put
\[
\eta(C)=\sum_{p,i}(m_{p,i}-1).
\]
The [Hilbert-degeneration refinement](type-iii-hilbert-degeneration.md) proves that the image is analytically unibranch. Let \(g\) be its normalization genus, \(r\) the double-cover ramification degree, and \(u\) the number of singular image branches over which that cover is unramified. Then
\[
\boxed{c_k\ge8(g-1)+3r-4\eta(C)+6u
\ge-2-4\eta(C).}
\tag{CF16}
\]
Consequently (CF6)--(CF7) give
\[
\boxed{
M^2\frac{c+8-8g-3r+4\eta(C)-6u}{h}
\ge\frac{2(R_F-2)\varepsilon}{C_*}.}
\tag{CF17}
\]
The weaker, simpler numerator \(c+2+4\eta(C)\) is therefore also valid. If \(M\le M_0\), the stronger form rearranges to
\[
\boxed{
\eta(C)\ge
\frac{(R_F-2)\varepsilon}{2C_*M_0^2}h
-\frac{c+8}{4}+2g+\frac{3r}{4}+\frac{3u}{2}
\ge
\frac{(R_F-2)\varepsilon}{2C_*M_0^2}h
-\frac{c+2}{4}.}
\tag{CF18}
\]
For the last inequality, a connected double cover has \(r\ge2\) when \(g=0\), while \(2g\ge2\) when \(g\ge1\).

Thus along an accumulating sequence with \(c/h\to0\), bounded marked norms force linear image-branch multiplicity growth:
\[
\liminf\frac{\eta(C)}h
\ge\frac{(R_F-2)\varepsilon}{2C_*M_0^2}>0.
\tag{CF19}
\]
Conversely \(\eta(C)=o(h)\) forces \(M\to\infty\). The new image theorem says \(\eta(C)=0\) actually forces a smooth image; the earlier suggestion that this sector might retain arbitrarily large intersection defect is now excluded. Bounded positive \(\eta\) can still leave unbounded normalization defect, and also yields marked-norm escape under the displayed hypotheses.

The proof is the same signed Chern-drop calculation, with the strengthened actual endpoint bound. It does not replace the degree-one deficit \(\mathcal D(C)\) by \(\eta(C)\) in (CF10), and does not transfer (CF13) to degree two: that Euler identity has an extra cover-genus term. Du Val seeds cannot reach a degree-two endpoint along these nonpositive paths.

## Boundary

The proof does not control the higher-type conductor deficit across all terminal image curves or the seed quotient Euler characteristic across all nonnormal primes. It also does not bound transported curve norms in the Euler-neutral sector. These are the remaining quantities to estimate.

The degree-two formula contains a section self-intersection, but the new differential calculation removes it from (CF16). Its unresolved quantity is now \(\eta(C)\), or the divisorial nonimmersion of the actual normalization map. The sixth-batch geometry identifies its vertical support exactly and gives \(c_2E\ge-2-4\eta(C)\). The case \(\eta=0\) is precisely the smooth-image sector, with \(c_2E\ge-2\) and no vertical conductor. For mixed-sign paths the net endpoint Chern drop no longer bounds total negative variation, so the same conclusion cannot be inferred by dropping (CF1). A general reducible rank-one flop does not automatically inherit the simple-flop constant \(C_*\).

The Schoen note constructs unbounded marked negative curves on a compact CY3, but fails the present no-selector seed hypotheses and does not realize the accumulating endpoint scenario proved here. Its markings are all in one automorphism orbit. The conclusion narrows a remaining route to finiteness under the explicit hypotheses; it does not settle the original deformation-class proposition.

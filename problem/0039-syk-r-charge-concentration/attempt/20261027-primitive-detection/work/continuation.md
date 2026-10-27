# Continuation after the sixth batch

Updated: 2026-10-28 (Asia/Shanghai). The full all-odd-$q$, all-$N$ RC proposition remains unresolved. No new complete RC parameter range is claimed. This handoff identifies the actual maps remaining after complete common-constant detection, full noncritical elimination, subdiscriminant-monomial independence, and an exact all-order collision reduction.

## 1. Actual four-coefficient levelness

For $q=2s+3\ge7$, keep the inherited top-injection open and the notation of [two-layer reduction](two-layer-reduction.md). All lower Cartan layers are eliminated; the remaining penultimate socle is exactly the degree-one section space of the actual kernel sheaf.

The [symplectic-line reduction](symplectic-line-pencil.md) and the [proved base injection](symplectic-line-base.md) leave, after quotienting by the same actual image $CZ$,

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
\quad\Longrightarrow\quad u_0=u_1=0.
$$

The layers $A,B$ are constrained exterior multiplication maps. Their target quotient depends on those actual base coefficients. Treating them as general rectangular matrices does not settle this statement.

Write

$$
P=P_0\oplus P_1,\qquad
P_0=\Lambda^{2s}W/\mathbb CL^s,\qquad
P_1=Y_b\oplus Y_c\oplus E
=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W.
$$

The [sixth-batch ordered-Gram theorem](pencil-ordered-gram.md) proves both of the following on a common nonempty open of the actual triple coefficient space:

$$
\ker A\cap\ker B=0\quad\text{on all of }P,
$$

$$
\ker(\lambda A+\mu B)\cap P_1=0
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
$$

There is a nonempty open of fixed base values over which generic actual first-layer pairs satisfy both conclusions. The same base is retained in all directions. The first theorem's bad-locus codimension, within the base-injection open, is strictly larger than $3\mathcal R_s/22+1$, where $\mathcal R_s=4^{s-1}\operatorname{Cat}_{s+2}/s$.

The new ordered rank-stratum bound is

$$
\dim Y_\rho\le
\max\{\alpha_1+\beta_1,\alpha_2+\beta_1+\beta_2\}\rho.
$$

It comes from the exact projected coefficient-kernel codimension $\rho-r_2$ in a source fiber. The actual common-kernel tensor has this maximum below $41/44$. The actual joint tensor on $Z\oplus P_1$ has both thresholds below one, with bad codimension greater than one to cover the projective pencil parameter.

The preceding [common-source rank profiles](pencil-rank-profile.md) and [common-source border-rank exclusions](pencil-source-border.md) are superseded by complete vanishing. Their evaluation-rank floors and independent-plane whole-pencil restrictions remain available. The former three-coordinate noncritical theorem is now subsumed by the entire $P_1$ statement.

### The exact remaining actual-pencil target

Set $\bar T=T/CZ$, $r=\dim\bar T$, $p_1=\dim P_1$, and $k=\dim P_0$. The second theorem gives

$$
0\longrightarrow P_1\mathcal O
\longrightarrow\bar T\mathcal O(1)
\longrightarrow\mathcal Q\longrightarrow0,
\qquad
\operatorname{rk}\mathcal Q=r-p_1,\quad\deg\mathcal Q=r.
$$

The full pencil kernel sheaf is canonically the kernel of the actual induced map $P_0\mathcal O\to\mathcal Q$. The next required theorem is

$$
\boxed{
P_0\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q(1))
\text{ is injective}.
}
$$

Its source and target dimensions are $2k$ and $3r-2p_1$. The known positive margin is $3r-2\dim P$. Any nonzero kernel must have two linearly independent critical-even source coefficients. There is no remaining common-constant branch, and no polynomial kernel can have all coefficients in $P_1$.

The bundle $\mathcal Q$ is determined by the actual base and noncritical first layers. The critical first-layer slots remain independent parameters, but their multiplication map into $\mathcal Q$ has not been shown general or injective. Neither a semistability assumption nor an arbitrary-matrix substitution is justified. The [scalar Gram obstruction](line-pencil-gram-obstruction.md) for the degree-one critical channel remains valid.

The separate global bundle route still requires no divisorial rank failure and actual slope semistability. Even four-coefficient levelness would retain the inherited primitive-separation and further global coefficient, incidence, normal-variation and propagation obligations before implying full RC.

## 2. Projected powers: exact factors now available

Keep

$$
M(a):P_p(T)\to T_{2p},\qquad
T=\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2),\qquad
M(a)k=\pi_p\!\left((\sum a_iz_i)^p\right)k.
$$

The inherited determinant identity is

$$
\det M(a)=c_p\Delta(a)^{\kappa_p}.
$$

The full scalar target remains $c_p\ne0$ for every $p\ge2$.

The [generic weighted-power theorem](weighted-lowering-generic.md) now determines every generic factor rank

$$
f_w^k:P_j(T_N)\longrightarrow P_{j-k}(T_N),
\qquad 1\le k\le j\le N/2.
$$

Its kernel dimension is the number of length-$N$ walks from $0$ to $N-2j$ confined to $[0,N-2j+k-1]$. The note gives a finite reflection sum, the exact generic cokernel, the stronger sufficient range $N\ge3j-k$, and the one-dimensional defect at $N=3j-k-1\ge2j$.

The proof explicitly identifies the kernel dual with $(T_N/(L,W^k))_j$, normalizes the resulting general linear forms, and imports the final published Sturmfels–Xu Cox–Nagata theorem. This closes the earlier generic-rank question outside the direct two-valued range. It is not an all-distinct rank assertion.

For the original odd split $p+(2p-1)$, the [actual second-normal block theorem](projected-power-second-normal.md) retains its source correction:

$$
Q_w=[M_2-M_1R],\qquad M_0R=M_1|_{\ker M_0}.
$$

With

$$
\kappa_{p,i}=B_{2p-1,p-i,2},\qquad
\widehat K_p=\sum_{i=1}^{(p-1)/2}\mu_p(i)\kappa_{p,i},
$$

the complete generic B-direction rank is $K_p-\widehat K_p$, and

$$
\operatorname{rank}M_{\rm gen}\ge d-\widehat K_p.
$$

For every odd $p\ge5$, this is strictly stronger than the fourth-batch second-order witness. Every $\kappa_{p,i}>0$, so its generic residual is not eliminated.

### A necessary change in the higher-order strategy

A B-only curve retains all equal A weights and therefore lies in the determinant-zero collision locus. It can improve lower bounds, but cannot by itself give full rank at any later order.

More strongly, the [new Smith-order obstruction](projected-power-normal-order.md) applies even when both clusters move. A hypothetical invertible formal deformation from the original split has $K_p$ positive Smith exponents with sum at least

$$
\nu_p=\kappa_p\left[\binom p2+\binom{2p-1}{2}\right].
$$

Thus its largest exponent is at least $\lceil\nu_p/K_p\rceil$. Since $K_p<2d/3$, full elimination is impossible through all orders

$$
h\le
\left\lfloor
\frac{3p(p-1)(5p-2)}{2(3p-1)(3p-2)}
\right\rfloor.
$$

This grows linearly in $p$; for every $p\ge3$, even complete second-order elimination is impossible.

A mixed-cluster second-normal computation remains useful for stronger ranks, but cannot close the uniform determinant problem at this split. For a two-parameter deformation with first derivatives $M_A,M_B$ and lifts $M_0R_A=M_A|_K$, $M_0R_B=M_B|_K$, the actual cross coefficient to study is

$$
[M_{AB}-M_AR_B-M_BR_A].
$$

Here $M_{AB}$ is the coefficient of the product of the two parameters. The formula presupposes the vanishing first normal maps, as holds at the original odd-odd split; source-lift terms must be retained. No rank claim for this mixed map is made.

The decisive choices are therefore an all-order mechanism controlling the residual formal exponents, or a different analytic full-rank witness that avoids this high-order collision. The source's separate pair-collision map has a different order calculation and is not covered by this obstruction.

### New all-order blocks and the double-collision target

The [all-order collision note](projected-power-all-order-cluster.md) now gives a finite exact kernel system for an arbitrary equal-weight A cluster, with all B weights free. Its constant A-degree coefficient is the explicit filter

$$
h_0=S_{a,p}(W_B^p),\qquad
S_{a,p}|_{L_B^tP_{p-t}(B)}
=\frac{a_{\underline t}}{(p+1)_t}\,\mathrm{id}.
$$

The note specifies every source $E_i$, target $F_i$, primitive lift and product row. For $a=p$, the filter is invertible and positive, but maximal rank of the resulting multiplication blocks remains unknown. No equality between their full kernels and the fifth-batch second-normal residual is asserted.

A separate theorem now proves generic projected-power multiplication injection for $P_q(T_N)\to(T_N)_{2q}$ whenever $N\ge3q$, by a uniform two-cluster same-sign argument. The critical case $N=3q-1$ is the unresolved determinant problem.

For a single pair collision, the entire splitting family with weights $\pm\varepsilon$ is quadratic:

$$
h(\varepsilon)=h^{(0)}+\varepsilon p(z_1-z_2)G+\varepsilon^2h^{(2)},
\qquad G=\pi_{p-1}^B(W_B^{p-1}),\quad |B|=3p-3.
$$

All three terms and both cross blocks are explicit. The supercritical theorem proves the unquotiented cross multiplication by $G$ injective for generic B weights. The precise next test is: at the generic collision, prove the even diagonal block $M_+$ injective, the odd block $M_-$ surjective, and

$$
\ker M_-\longrightarrow\operatorname{coker}M_+,
\qquad\beta\longmapsto[-pL_A^2G\beta]
$$

an isomorphism. Under the inherited Vandermonde determinant identity, these three statements together are equivalent to $c_p\ne0$. The quotient after the old even image is essential and remains unproved. A quadratic original matrix may still have a higher-order Schur expansion; this route does not bypass that issue merely by truncating the original entries.

## 3. The fixed rectangle operator

The [resultant reduction](projected-power-rectangle-operator.md) identifies the actual rectangle kernel on every distinct-weight configuration with the kernel of

$$
\Psi_pP(Y)=\sum_{r=0}^{p-1}
\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}[x^r]P(Y,x).
$$

Both evaluation maps are injective. A nonzero fixed-operator kernel would force $c_p=0$ for that parameter. Full rectangle injectivity would still concern only a proper subspace of the complete primitive source.

Put $n=p-1$, $D=n(n+1)$ and $b=\lceil p/2\rceil$. The [degree-band theorem](projected-power-degree-band.md) proves injection in total degree at most $b$. The [new string lemma](projected-power-string-injection.md) extends it to the complete SL2 submodule generated by those highest spaces and to the reflected degree band $D-b\le d\le D$.

The [centered witness families](projected-power-centered-witnesses.md) give nonzero highest lines, including degrees of order $p^2$. The [same-degree theorem](projected-power-same-degree.md) and its [subdiscriminant-algebra extension](projected-power-subdiscriminant-algebra.md) now prove joint independence of all specified monomials

$$
H^\ell\prod_{j\ge3}\mathfrak D_j^{a_j},\qquad
H=C_2,\quad\sum a_j>0,
$$

at each fixed even degree, whenever the sum of their separate-degree costs is at most $n$. This is actual image independence, not merely independence of source polynomials. The proof combines distinct-value strata, exact collision coefficients, lexicographic leading monomials and Bernstein capacity triangles.

The exact count $S_{n,d}$ is given by a two-variable generating function. At $d=2\lfloor n/2\rfloor$, it has the explicit bound $S_{n,d}+1\ge2^{(3n)^{1/3}-4}$. At a higher single degree

$$
d_K=2\left[\frac{K(K+1)(K+2)}3+K-10\right],
\quad
K=\left\lfloor\sqrt{\lfloor n/2\rfloor+9}\right\rfloor-1
\quad(n\ge14),
$$

an equal-degree exchange construction gives $S_{n,d_K}\ge2^{K-2}$. Thus an explicit same-degree independent family grows exponentially in $\sqrt n$. All its full source strings are detected by derivative covariance.

At every degree above the complete low band, combine the old line and the new monomial space using the larger known multiplicity. Do not add their dimensions without further independence. The new algebra theorem does not include the pure $H$ power.

### Next fixed-operator target

Any nonzero kernel contains a translation-invariant highest vector. The unresolved maps are now the portions of the highest-weight spaces outside the proved monomial spans, together with the unproved joint relation of the pure $H$ line to those spans. The new monomial theorem is substantial same-degree progress, but does not certify an entire highest-weight space or the entire rectangle source.

A further structural extension could control more highest-weight generators, or identify a genuine kernel. The symbolic collision and capacity method is available as an exact polynomial tool; finite physical parameter enumeration remains outside the research direction. Source-string propagation can be used once any further highest-space injection is established.

The [ordinary-symmetrization obstruction](rectangle-symmetrization-obstruction.md) remains a real limitation: the complete actual covariant family does not factor through ordinary symmetric multiplication. A faithful centered restriction exists, but no invertible comparison with the actual moment contraction is established. No abstract Hermite isomorphism or unproved Jack diagonalization substitutes for that missing map.

## Validation boundary

Continue with general arguments and keep the original quantifiers. No finite $(q,N)$ enumeration, finite physical rank certificate, or numerical parameter table is part of this attempt.

The fifth batch used explicit polynomial identities, positive scalar inequalities, SL2 strings, affine rank-stratum dimensions, actual-map duality and a checked published Hilbert-function theorem. The sixth batch adds direct ordered-fiber, quotient-bundle, symbolic triangular-independence, all-order Lefschetz and supercritical witness proofs. The [source manifest](../source.md) records the exact adopted theorem and the later conjecture-label overlap. Existing symbolic checks are retained; unchanged claims were not rechecked without a concrete reason.

The RC proposition, full levelness, full pencil theorem and full projected-power determinant remain distinct unresolved claims.

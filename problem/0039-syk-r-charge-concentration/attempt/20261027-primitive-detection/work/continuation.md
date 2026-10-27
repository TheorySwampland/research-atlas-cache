# Continuation after the fifth batch

Updated: 2026-10-28 (Asia/Shanghai). The full all-odd-$q$, all-$N$ RC proposition remains unresolved. No new complete RC parameter range is claimed. This handoff identifies the remaining actual maps after the fifth batch, including a new restriction on the order of any collision-based determinant proof.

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

The [fifth-batch rank-profile theorem](pencil-rank-profile.md) now gives the following restrictions on a common source $u=(a,v)$.

- If $r_0,r_1$ are the two coefficient-evaluation ranks and $\rho$ the rank of their combined image, every surviving nonzero common kernel has $r_1<\rho/4$ and $r_1<r_0/3$.
- The entire $P_1$ contains no common kernel. Its border rank is unrestricted.
- For a critical closed cone $X\subset P_0$, the actual common-kernel bad locus for $X\oplus P_1$ has codimension at least $\varepsilon_s\mathcal R_s-\dim X+1$, where $\varepsilon_s>5/6$.
- In particular, the critical atom cone of border rank up to $J_s=\lfloor5\mathcal R_s/(6g_s)\rfloor$ is excluded with arbitrary $P_1$ components. Here $\mathcal R_s=4^{s-1}\operatorname{Cat}_{s+2}/s$ and $g_s=6s^2+5s+1$.

The [preceding whole-source border-rank exclusions](pencil-source-border.md) still apply and are complementary to these cylinder exclusions.

For every member of the same generic actual pencil, the new theorem also proves injection on each of

$$
Y_b\oplus Y_c,\qquad Y_b\oplus E,\qquad Y_c\oplus E.
$$

Thus an independent degree-one kernel source plane $H$ must avoid all three subspaces. If $H\subset P_1$, its projections to the three individual slots must all have rank two. These are restrictions on the complete source plane, not only on one chosen basis.

### Next actual-pencil target

The remaining sources are now more specific: common kernels must be critical-dominated in evaluation rank and avoid the proved critical secant cones; independent source planes must obey the coordinate and whole-pencil border-rank exclusions.

The new affine-fiber argument is useful beyond its present constants. For fixed noncritical component, projection of the full coefficient kernel to the critical coefficient space has exact codimension $\rho-r_1$; with the critical component fixed, the converse codimension is $\rho-r_0$. Any stronger critical rank-stratum estimate can be combined with these formulas while keeping the actual shared base.

A next successful argument must exclude the remaining critical-dominated strata, or control the independent-plane equation rank $2e-h$ from the original line note on these reduced source classes. The current results do not prove that every remaining plane intersects a detected cone or coordinate subspace.

The full-source [scalar Gram obstruction](line-pencil-gram-obstruction.md) remains valid. The new positive Gram bounds apply to specified restricted or joint tensors and do not contradict it.

The separate bundle route still requires no divisorial rank failure and actual slope semistability; neither hypothesis is proved. Even local four-coefficient levelness would need the inherited primitive-separation and remaining global coefficient, incidence, normal-variation and propagation obligations before it could be promoted to full RC.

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

## 3. The fixed rectangle operator

The [resultant reduction](projected-power-rectangle-operator.md) identifies the actual rectangle kernel on every distinct-weight configuration with the kernel of

$$
\Psi_pP(Y)=\sum_{r=0}^{p-1}
\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}[x^r]P(Y,x).
$$

Both evaluation maps are injective. A nonzero fixed-operator kernel would force $c_p=0$ for that parameter. Full rectangle injectivity would still concern only a proper subspace of the complete primitive source.

Put $n=p-1$, $D=n(n+1)$ and $b=\lceil p/2\rceil$. The [degree-band theorem](projected-power-degree-band.md) proves injection in total degree at most $b$. The [new string lemma](projected-power-string-injection.md) extends it to the complete SL2 submodule generated by those highest spaces and to the reflected degree band $D-b\le d\le D$.

The [new symbolic witness families](projected-power-centered-witnesses.md) detect centered power sums, subdiscriminant powers, and specified mixed products. They supply additional highest lines, including degrees of order $p^2$. The string lemma turns each detected line into a whole injective irreducible source submodule. Only one chosen line at any new degree is counted unless image independence is proved.

### Next fixed-operator target

Any kernel is derivative-invariant and therefore contains a translation-invariant highest vector. The unresolved objects are the actual maps on the remaining highest-weight multiplicities. Some of those multiplicities occur at degrees already containing a detected line; the new witness families do not imply full-degree injectivity there.

A useful next advance would prove image independence for a sufficiently large family inside one highest multiplicity space, or identify a structural kernel. The explicit symbolic specializations now provide nonzero entries for proposed multiplicity calculations, and the source string lemma propagates any such injection.

The [ordinary-symmetrization obstruction](rectangle-symmetrization-obstruction.md) remains a real limitation: the complete actual covariant family does not factor through ordinary symmetric multiplication. A faithful centered restriction exists, but no invertible comparison with the actual moment contraction is established. No abstract Hermite isomorphism or unproved Jack diagonalization substitutes for that missing map.

## Validation boundary

Continue with general arguments and keep the original quantifiers. No finite $(q,N)$ enumeration, finite physical rank certificate, or numerical parameter table is part of this attempt.

The fifth batch used explicit polynomial identities, positive scalar inequalities, SL2 strings, affine rank-stratum dimensions, actual-map duality and a checked published Hilbert-function theorem. The [source manifest](../source.md) records the exact adopted theorem and the later conjecture-label overlap. Existing symbolic checks are retained; unchanged claims were not rechecked without a concrete reason.

The RC proposition, full levelness, full pencil theorem and full projected-power determinant remain distinct unresolved claims.

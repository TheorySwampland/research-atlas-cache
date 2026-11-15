# Exact source-volume recovery after moving the source class to a nef chamber

Date: 2026-10-28. Research note for the new research-atlas-cache attempt. Status: complete derivations of a resolution-independent recovery parameter, its sharpness, and its monotonicity under the actual point cleanup. No lower bound with exponent less than 1/12 is proved.

## 1. Actual data and notation

Use the actual general-type quartic normal closure from `normal-closure-source-transfer.md`, with its optional point cleanup from `transfer-threshold-production.md` and `quartic-threshold-ray.md`:

\[
q:Z\longrightarrow W=Z/H,\qquad g:W\longrightarrow X,
\qquad h=|H|\le6,
\]

where $Z$ is smooth, $X$ is the original smooth strict projective CY threefold, $g$ is birational, and $W$ is a projective quotient with a Cartier nef-big divisor $D_W$. The actual complete canonical moving divisor $M$ is nef and big, possibly with finite base locus, and

\[
q^*D_W\sim hM,\qquad m_3K_Z=M+F_{\rm fix},\quad F_{\rm fix}\ge0.
\tag{1.1}
\]

The source trace $D_X=g_*D_W$ is integral, movable and big. Its complete system is birational. Put

\[
b=\frac{\operatorname{vol}(K_Z)}h.
\]

In the retained actual quartic branch, the inherited global branch theorem gives

\[
b<5740V^{3/4},\qquad V=\mu_{\rm mov}(X).
\tag{1.2}
\]

The inequalities in this note apply to the actual $D_X$. They never apply minimum volume to $D_W^3$ or to a blowup's moving cube.

Perform $D_X$-directed flops to a smooth CY model $X_+$ on which its integral transform $L$ is nef and big. Smoothness is preserved by the Cartier threefold flops in Kollár, *Flops*, Theorem 2.4; termination of effective-divisor-directed flops is Theorem 3.5. Ordinary base-point-freeness makes a fixed positive multiple $q_0L$ generated. No uniform bound for this particular $q_0$ is used below. Small birational equivalence identifies the complete section rings, so

\[
\operatorname{vol}_{X_+}(L)=\operatorname{vol}_X(D_X)\ge V.
\tag{1.3}
\]

Choose a smooth common resolution

\[
T\xrightarrow{r}W,\qquad T\xrightarrow{p}X_+,
\]

and set

\[
A=r^*D_W,\qquad P=p^*L,\qquad C=P-A.
\tag{1.4}
\]

Both $A$ and $P$ are nef-big integral Cartier divisors. Their traces on $X_+$ agree, so $C$ is $p$-exceptional. Since $-C=A-P$ is $p$-nef, the negativity lemma gives

\[
\boxed{C\ge0.}
\tag{1.5}
\]

Define the canonical divisor on $T$ with the common CY volume form. Thus

\[
K_T=E\ge0,
\]

and $E$ is $p$-exceptional, with coefficient $e_Q=a_{X_+}(Q)=A_{X_+}(Q)-1\ge1$ at every exceptional prime $Q$. Here $a$ is discrepancy and $A$ is log discrepancy. The distinction is important.

## 2. A sharp smooth recovery threshold

Define

\[
\sigma_{\rm sm}=
\begin{cases}
\displaystyle\min_{c_Q>0}\frac{e_Q}{c_Q},&C\ne0,\\
+\infty,&C=0,
\end{cases}
\qquad c_Q=\operatorname{coeff}_Q C.
\tag{2.1}
\]

This is a positive rational number or infinity. It is independent of a further choice of smooth common resolution. Indeed, for a smooth birational refinement $u:T'\to T$,

\[
C'=u^*C,\qquad E'=u^*E+K_{T'/T}.
\]

If $E-tC\ge0$, then $E'-tC'\ge0$; conversely the strict transforms of the old components preserve their old coefficient ratios. Thus the minimum remains exactly the same.

The key identity is

\[
K_T+tA=tP+(E-tC).
\tag{2.2}
\]

For every rational $0<t\le\sigma_{\rm sm}$ and all sufficiently divisible $n$, the divisor $n(E-tC)$ is effective and exceptional. Therefore

\[
\boxed{
H^0(T,n(K_T+tA))
=H^0(X_+,ntL),
\qquad
\operatorname{vol}_T(K_T+tA)
=t^3\operatorname{vol}_{X_+}(L).
}
\tag{2.3}
\]

The equality is a genuine complete-ring equality. It follows from

\[
p_*\mathcal O_T(n(E-tC))=\mathcal O_{X_+}
\]

and projection formula. No vanishing condition has been erased without an effective exceptional remainder.

### Exactness for complete section rings

If $t>\sigma_{\rm sm}$, some prime $Q$ has

\[
\epsilon=c_Q-e_Q/t>0.
\tag{2.4}
\]

Every section of

\[
n(A+t^{-1}E)=nP+n(t^{-1}E-C)
\]

must correspond to a source section of $nL$ with order at least $n\epsilon$ at $Q$. A sufficiently divisible generated multiple of $L$ has a section nonvanishing at the centre of $Q$; it has order zero at $Q$ and is omitted. Consequently (2.3) fails as a section equality in every sufficiently divisible degree once $t>\sigma_{\rm sm}$.

### Exactness for full volume, with an elementary strictness proof

Failure of equality in each degree alone would not imply a volume drop. Here one can prove a positive asymptotic drop directly.

Fix a very ample divisor $J$ on $T$, and put

\[
K_Q^{\rm max}=\frac{P\cdot J^2}{Q\cdot J^2}>0.
\tag{2.5}
\]

Every nonzero section $s\in H^0(X_+,kL)$ determines an effective pullback divisor linearly equivalent to $kP$. Its $Q$-coefficient therefore satisfies

\[
\operatorname{ord}_Q(s)\le K_Q^{\rm max}k.
\tag{2.6}
\]

This is just intersection of that effective divisor with $J^2$, retaining its $Q$-component.

Choose

\[
0<\delta<\min\{1,\epsilon/K_Q^{\rm max}\},
\]

and a section $s_0\in H^0(X_+,q_0L)$ of order zero at $Q$. For sufficiently divisible $n$, choose $k_n\equiv n\pmod {q_0}$ with $k_n/n\to\delta$. Multiplication by $s_0^{(n-k_n)/q_0}$ gives an injective linear map

\[
H^0(X_+,k_nL)\hookrightarrow H^0(X_+,nL).
\]

Every nonzero vector in its image has $Q$-order at most $K_Q^{\rm max}k_n<n\epsilon$. Hence this whole subspace intersects the extra-vanishing subspace in zero. It follows that

\[
h^0(T,n(A+t^{-1}E))
\le h^0(X_+,nL)-h^0(X_+,k_nL).
\tag{2.7}
\]

Nef-big asymptotic Riemann–Roch now gives

\[
\boxed{
\operatorname{vol}_T(K_T+tA)
\le t^3(1-\delta^3)\operatorname{vol}_{X_+}(L)
<t^3\operatorname{vol}_{X_+}(L).
}
\tag{2.8}
\]

This is stated first for rational $t$. For real $t>\sigma_{\rm sm}$, use a rational number between the threshold and $t$, together with the fact that $\operatorname{vol}(A+E/t)$ is nonincreasing in $t$. Equality below the threshold follows by continuity. Thus (2.1) is exactly the full-volume recovery endpoint for this smooth adjoint construction.

## 3. The actual normal-closure comparison survives on the smooth graph

Take a smooth projective common cover $\widetilde Z$ dominating $Z$ and mapping to $T$:

\[
f:\widetilde Z\longrightarrow T,
\qquad \lambda:\widetilde Z\longrightarrow Z.
\]

The first map is generically finite of degree $h$; the second is birational. Then

\[
f^*A\sim h\lambda^*M,
\]

and

\[
m_3K_{\widetilde Z}-\lambda^*M
=\lambda^*F_{\rm fix}+m_3K_{\widetilde Z/Z}\ge0.
\tag{3.1}
\]

Because both $\widetilde Z$ and $T$ are smooth, the differential determinant gives an effective ramification divisor

\[
K_{\widetilde Z}-f^*K_T=\operatorname{Ram}(f)\ge0.
\]

For every $t\ge0$, therefore,

\[
\begin{aligned}
(1+thm_3)K_{\widetilde Z}-f^*(K_T+tA)
&=\operatorname{Ram}(f)
+th\bigl(m_3K_{\widetilde Z}-\lambda^*M\bigr)\\
&\ge0.
\end{aligned}
\tag{3.2}
\]

Volume monotonicity and generically finite pullback give

\[
\operatorname{vol}_T(K_T+tA)
\le(1+thm_3)^3b.
\tag{3.3}
\]

Combining (2.3) and (3.3), and taking $t\uparrow\sigma_{\rm sm}$, gives the actual source bound

\[
\boxed{
V\le\operatorname{vol}_X(D_X)
\le\bigl(\sigma_{\rm sm}^{-1}+hm_3\bigr)^3b.
}
\tag{3.4}
\]

Use $\sigma^{-1}=0$ if $\sigma=+\infty$; that case follows by taking $t\to\infty$. There is no artificial cap $t\le1$, because no klt-pair interpretation is needed in (2.2) or (3.2).

This is independent of any chosen relative $K_W$-MMP. It is not asserted that $\sigma_{\rm sm}\ge\tau$, because $W$ may be noncanonical and pulling its canonical divisor to $T$ is not the same as using $K_T$.

## 4. What the parameter measures, including finite base locus

Let

\[
S_k=H^0(T,kA)\subseteq H^0(X_+,kL)
\]

be the actual complete graded source series carried by the nef norm divisor. At any divisorial valuation $v$, its asymptotic order relative to $L$ is

\[
\lim_{k\to\infty}\frac{\min_{0\ne s\in S_k}\operatorname{ord}_v(s)}k=v(C).
\tag{4.1}
\]

Indeed, after pulling to a model representing $v$, the source divisor of such a section is its divisor in $kA$ plus $kC$. The asymptotic vanishing of the nef-big divisor $A$ at every divisorial valuation is zero. This standard fact is Theorem B and the nef case of the non-nef-locus description in Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, *Asymptotic invariants of base loci*.

Thus $\sigma_{\rm sm}$ is the asymptotic canonical threshold of this **complete graded subseries**, after the complete source divisor has been moved to a nef chamber:

\[
\sigma_{\rm sm}
=\inf_{v(C)>0}\frac{a_{X_+}(v)}{v(C)}.
\tag{4.2}
\]

If the downstairs source series is generated by an ordinary resolved base ideal, this specializes to the canonical threshold of that ideal. In the post-cleanup situation one must retain the graded formulation: resolving the finite base locus of the degree-one subsystem and replacing $A$ by its smaller moving divisor would reintroduce precisely the point overhead already removed. The present construction pulls back $D_W$ itself and does not do that.

For the corresponding asymptotic log threshold

\[
\ell=\inf_{v(C)>0}\frac{A_{X_+}(v)}{v(C)},
\]

all relevant valuations are exceptional over a smooth source and have $a\ge1$. Consequently

\[
\boxed{\frac12\ell\le\sigma_{\rm sm}\le\ell.}
\tag{4.3}
\]

No generic branch divisor has been substituted for the actual source series in this definition.

### Monotonicity under the actual point cleanup

The point-plane procedure preserves $D_X$, hence preserves $L$, $P$, and the source canonical divisor $E$ on a common smooth diagram. Its exact formula on the common cover is

\[
p_Z^*M^{\rm pt}=M+\sum b_jP_j,\qquad b_j>0.
\]

Finite norm descent then implies, on a common graph,

\[
A^{\rm pt}\ge A,
\qquad C^{\rm pt}=P-A^{\rm pt}\le C.
\]

Both $C$'s are effective by (1.5). Therefore

\[
\boxed{\sigma_{\rm sm}^{\rm pt}\ge\sigma_{\rm sm}.}
\tag{4.4}
\]

Equivalently the actual complete graded source series grows under the cleanup. This is a genuine monotonicity statement for recovery, whereas the earlier file correctly did not claim monotonicity for two arbitrarily chosen MMP numbers  $\tau_{\rm pt}$ and  $\tau$.

The same argument applies to another actually constructed source-preserving operation whenever it increases the pulled-back nef transfer divisor and retains the canonical comparison. It does not assert that every suggested curve blowdown has those properties.

## 5. A necessary valuative concentration in a hypothetical unbounded branch

Using (1.2) in (3.4) yields

\[
\boxed{
\sigma_{\rm sm}^{-1}
>\frac{V^{1/12}}{5740^{1/3}}-hm_3.
}
\tag{5.1}
\]

Whenever the right side is positive, some actual exceptional prime $Q$ on the finite common diagram satisfies

\[
\boxed{
\frac{c_Q}{a_{X_+}(Q)}
>\frac{V^{1/12}}{5740^{1/3}}-hm_3.
}
\tag{5.2}
\]

Thus an unbounded sequence in the actual general-type quartic branch must have growing excess asymptotic vanishing **even after** the new integral source class is moved to a nef chamber, and even after every applicable monotone cleanup. The conclusion is not merely that a chosen MMP program has a small ray ratio. It identifies actual complete-series loss relative to its saturated source ring and proves that crossing its threshold loses positive volume.

Since $a_{X_+}(Q)\ge1$, the coefficient $c_Q$ itself must grow at least on the indicated scale. This is a valuation coefficient, not automatically the ordinary multiplicity at a point of the original source. No claim about the type of its centre is made without additional geometric input.

As before, a uniform estimate $\sigma_{\rm sm}\ge aV^{-\gamma}$ with $\gamma<1/12$, or equivalently a sufficiently strong lower bound for $\ell$, would close this branch. The derivations above do not prove such an estimate. They isolate the complete-series obstruction on which a useful minimum-volume argument must act.

## 6. Separate supplement: the exact endpoint for the original quotient adjoint series

There is a related but different invariant which directly dominates every MMP compatibility number for the fixed quotient model.

Retain the same $P,A,C$, but now put

\[
\widehat E=r^*K_W\ge0
\]

instead of $K_T$. Define

\[
\sigma_{\rm q}=\inf_{c_Q>0}\frac{\widehat e_Q}{c_Q}.
\tag{6.1}
\]

Further smooth resolutions simply pull back both $\widehat E$ and $C$, so this infimum is computed on the fixed finite diagram and is unchanged by further resolution. Its positivity in the actual transfer situation follows, for instance, from the already proved positive MMP compatibility interval and the sharpness argument below.

For sufficiently divisible degrees, birational pullback preserves sections of the rational Cartier divisor $K_W+tD_W$, and

\[
r^*(K_W+tD_W)=tP+(\widehat E-tC).
\tag{6.2}
\]

The proofs of Section 2 apply verbatim. Hence $\sigma_{\rm q}$ is exactly the complete-ring and complete-volume recovery endpoint for the **original quotient adjoint family**. In particular, for every actual MMP used in the source-transfer theorem,

\[
\boxed{\tau\le\sigma_{\rm q}.}
\tag{6.3}
\]

The original cover comparison then gives (3.4) with $\sigma_{\rm q}$ replacing $\sigma_{\rm sm}$.

One must keep the two numerators distinct. At a higher valuation,

\[
\widehat e_v=a_{X_+}(v)-a_W(v),
\]

whereas the smooth construction uses $e_v=a_{X_+}(v)$. The quotient may be noncanonical, so $a_W(v)$ may be negative. No general ordering between $\sigma_{\rm q}$ and $\sigma_{\rm sm}$ is asserted. If $W$ is canonical, then $\widehat E\le E$, giving $\sigma_{\rm q}\le\sigma_{\rm sm}$; this extra canonicality is not available automatically.

Also, point cleanup changes $K_W$. Consequently the monotonicity (4.4) for $\sigma_{\rm sm}$ cannot be transferred to $\sigma_{\rm q}$ merely from the decrease of $C$. This is why the smooth source-discrepancy parameter is preferable for comparing successive actual cleanups, while the quotient parameter precisely removes the choice of relative MMP for a fixed quotient.

## 7. Scope and next step

Proved here:

1. A resolution-independent smooth source-recovery parameter with exact complete-ring and full-volume endpoint.
2. The same genuine normal-closure source-volume estimate with that parameter, allowing the cleaned finite-base situation.
3. Monotonicity of this parameter under the actual source-preserving point cleanup.
4. A necessary $V^{1/12}$-scale concentration in actual excess asymptotic source vanishing along every hypothetical unbounded quartic sequence.
5. Separately, an exact quotient recovery endpoint which bounds every chosen MMP compatibility number from above.

Not proved: a minimum-specific lower bound of exponent less than $1/12$, an actual new source class of sublinear complete volume, elimination of all remaining quartic branches, unrestricted Hodge or birational boundedness, or deformation finiteness of all smooth models.

The next genuinely new input must constrain the coefficients $c_Q/a_{X_+}(Q)$ of the actual graded source series, or replace that series by another whose complete source trace has smaller volume. Bounds on the small model cube alone do not control them. The fixed-source blowup counterexamples in the reference notes are not counterexamples to such a minimum-specific estimate.

## Sources checked

- Reference repository, commit `535f63be490220aa2c32d32dcb444323f30d7892`: `normal-closure-source-transfer.md`, `crepant-volume-recovery.md`, `ruled-height-repair.md`, `transfer-threshold-production.md`, `quartic-threshold-ray.md`, and `orbifold-tensor-descent.md`, all under `research/calabi-yau-threefold-hodge-bounds-2/work/`.
- J. Kollár, *Flops*, Nagoya Math. J. 113 (1989), 15–36, Theorems 2.4 and 3.5: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf . Theorem 2.4 states that Cartier flops preserve analytic singularities; Theorem 3.5 gives effective-divisor-directed termination.
- L. Ein, R. Lazarsfeld, M. Mustaţă, M. Nakamaye and M. Popa, *Asymptotic invariants of base loci*, Ann. Inst. Fourier 56 (2006), 1701–1734, Theorem B and the nef/non-nef-locus discussion: https://www.numdam.org/item/10.5802/aif.2225.pdf .

No result about deformation finiteness is used or inferred.

## Reference resolution

All inherited-note filenames above refer to the immutable reference snapshot recorded in [SOURCES.md](../SOURCES.md). The new deductions of this attempt are distinguished from the inherited research proofs; both remain subject to mathematical review.

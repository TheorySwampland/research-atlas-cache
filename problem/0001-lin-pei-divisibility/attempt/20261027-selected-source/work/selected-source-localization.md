# Selected formal source and exact conductor

Research continuation, 2026-10-27. Source unit: `TheorySwampland/lin-pei-divisibility`, pinned commit `adaae4f7dae63e75d0921576afbdae399a83a47b`, `research/lin-pei-divisibility-2/`. The original objective remains the universal statement \(12\mid n\dim V_n\) for strongly rational holomorphic complex VOAs of central charge \(24n\), without a unitarity assumption. No universal proof or counterexample is supplied here.

## Result

For a supplied finite carrier of actual whole-series state and source relations, the original selected source has a uniformly integral formal witness if and only if its class vanishes in a finite local cokernel. This gives an exact source-specific replacement for the earlier sufficient whole-carrier unit-minor test. The precise uniform clearing exponent is computed by a scalar saturation of the annihilator of the selected class. A stabilized saturated ideal contained in the parameter-origin maximal ideal is a finite algebraic certificate that no uniform scalar exists.

This is a theorem about the actual finite presentation once supplied. It neither constructs that presentation for every target VOA nor proves its selected class vanishes. Its benefit is that failed unit minors, including a factor \(\pi+t\) in every maximal minor, need not obstruct the complete original correlated source.

## Inherited interface

The interrupted batch-46 notes give the following usable statements and remaining premises.

| Source note | Usable conclusion | Premise still missing universally |
| --- | --- | --- |
| [model-finite-source-cut.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/model-finite-source-cut.md) | A fixed integral complete source tensor controls every coefficient-finite composition of actual integral, correctly typed coupons using it once. Arbitrary intermediate height creates no additional cost. | That tensor membership in the same chosen model, and integrality of each primal/dual coupon. |
| [model-source-joint-feasibility.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/model-source-joint-feasibility.md) | Fixed-grade hull columns and finite original-source constraints can be imposed together with model constraints in one finite polyhedral system. | Nonemptiness of that system and a genuine uniform carrier; separate models for separate cutoffs are insufficient. |
| [model-retained-channel-unit-certificate.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/model-retained-channel-unit-certificate.md) | A unit maximal minor of the literal PBW/nonconformal/source-augmented matrix gives a uniform formal witness. | Such a minor is only a sufficient whole-carrier criterion; selected cancellation can evade its failure. |
| [finite-root-adjunction-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/finite-root-adjunction-source.md) | The explicit bad lattice model is repaired by 48 depth-one root adjunctions. The old dual input \(u_n\) has exact return module \(\varpi^{-\min(r,n)}R\) after at most \(r\) added-root uses, whereas the unchanged coupled coevaluation is integral in the good self-dual model. | A universal repair and comparison preserving the prescribed original source; individual old dual legs cannot be transported freely. |
| [native-repair-period-compensation.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/native-repair-period-compensation.md) | Endpoint-preserving repair differs by a closed relative chain, so its exact degree-two transgression retains the old \(-\mu\) period. | A comparison beyond that scalar degree-one correction, or a proof that the original \(\mu\) vanishes. |

No unchanged family calculation was repeated. The new argument below addresses the third row while keeping the first two rows' actual-source requirements.

## Finite presentation

Let \(R\) be a DVR, with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Completeness of \(R\) is not assumed. Put

\[
B=R[t,D(t)^{-1}],\qquad D(t)\in R[t],\quad D(0)\in R^\times,
\]
\[
\mathfrak m=(\pi,t)B,\qquad A=B_{\mathfrak m}=R[t]_{(\pi,t)}.
\tag{1}
\]

Supply a finite exact actual carrier, an integral relation matrix, and its complete original target tuple:

\[
C(t):B^m\longrightarrow B^r,\qquad h(t)\in B^r.
\tag{2}
\]

The matrix must include every retained state, original-label, source, contact, and correction row. Source records modulo fixed original powers of \(\pi\) are represented by explicit modulus columns, exactly as in the source note:

\[
C=\begin{pmatrix}B_{\rm rel}&A_{\rm rel}&0\\S_B&S_A&\Pi\end{pmatrix},
\qquad h=\binom{h_{\rm state}}{\sigma},
\qquad \Pi=\operatorname{diag}(\pi^{d_1},\ldots,\pi^{d_c}).
\tag{3}
\]

There are no modulus columns for exact free source rows. All columns evaluate to actual whole-series relations, and their coefficient witnesses are finite. An arbitrary rational dependence of state families is not an allowed column.

Let

\[
Q=B^r/\operatorname{im}C,\qquad q=[h]\in Q,
\qquad I_h=\operatorname{Ann}_B(q)=\{f\in B:fh\in\operatorname{im}C\}.
\tag{4}
\]

The ideal \(I_h\) is the ideal of the selected full tuple. It is not the maximal-minor ideal of the complete carrier.

## Exact selected criterion

**Theorem.** For every integer \(a\ge0\), the following conditions are equivalent.

1. There is \(w(t)\in R[[t]]^m\) with
   \[
   C(t)w(t)=\pi^a h(t).
   \tag{5}
   \]
2. \(\pi^a q=0\) in the finite local module \(Q_{\mathfrak m}\).
3. There are \(u(t)\in B^m\) and \(g(t)\in B\), with \(g(0)\in R^\times\), satisfying the finite exact identity
   \[
   \boxed{C(t)u(t)=g(t)\pi^a h(t).}
   \tag{6}
   \]
4. The colon ideal satisfies
   \[
   \boxed{(I_h:\pi^a)\not\subseteq\mathfrak m.}
   \tag{7}
   \]

The witness furnished by (6) is \(w=u/g\). Since both \(D(0)\) and \(g(0)\) are units, it has integral coefficients at every order. It introduces no new scalar denominator.

**Proof.** Conditions 2, 3, and 4 are equivalent by localization and the definition of the annihilator. A localized solution uses finitely many denominators outside \(\mathfrak m\); their product supplies \(g\). Conversely, an element of \(B\) lies outside \(\mathfrak m\) exactly when its value at zero is a unit. Thus 3 implies 1 by formal inversion.

For 1 implies 2, truncate the given formal solution modulo \(t^N\), obtaining \(w_{<N}\in R[t]^m\). The difference \(\pi^a h-Cw_{<N}\) lies both in \(B^r\) and in \(t^N R[[t]]^r\). Since \(D(0)\) is a unit,

\[
B\cap t^N R[[t]]=t^N B.
\tag{8}
\]

Indeed, for \(f=P/D^s\), divisibility of its formal expansion by \(t^N\) is equivalent to divisibility of \(P\) by \(t^N\). Therefore \(\pi^a q\in t^NQ_{\mathfrak m}\) for every \(N\). The ring \(A\) is Noetherian local, \(Q_{\mathfrak m}\) is finite over \(A\), and \(tA\) is proper. Krull intersection gives

\[
\bigcap_{N\ge0}t^NQ_{\mathfrak m}=0,
\]

which proves 2. This uses no \(\pi\)-adic completion of states and works for a noncomplete DVR. The commutative-algebra input is [Stacks Project, Lemma 10.51.4, tag 00IP](https://stacks.math.columbia.edu/tag/00IP), read on 2026-10-27. \(\square\)

The proof also extends to finitely many formal parameters \(t_1,\ldots,t_s\), using the ideal generated by those parameters and total-degree truncation.

## Minimal scalar and finite negative certificate

Define the exact nonnegative uniform exponent

\[
\kappa(C,h)=\min\{a\ge0:\text{(5) has an integral formal solution}\},
\tag{9}
\]

with value \(\infty\) if the set is empty. The theorem gives

\[
\boxed{\kappa(C,h)=\min\{a\ge0:(I_h:\pi^a)\not\subseteq\mathfrak m\}.}
\tag{10}
\]

Equivalently, \(\kappa<\infty\) exactly when \(q\) belongs to the \(\pi\)-power torsion of \(Q_{\mathfrak m}\). This is a selected class condition, not a demand that all of \(Q_{\mathfrak m}\) be \(\pi\)-torsion.

Because \(B\) is Noetherian, the ascending colon chain

\[
I_h\subseteq(I_h:\pi)\subseteq(I_h:\pi^2)\subseteq\cdots
\tag{11}
\]

stabilizes. Write its stable value as \(J=I_h:\pi^\infty\). Then

\[
\boxed{\kappa(C,h)=\infty\quad\Longleftrightarrow\quad J\subseteq\mathfrak m.}
\tag{12}
\]

A finite negative certificate therefore consists of a correct finite presentation of \(I_h\), an index \(a_*\) and a proved ideal equality

\[
I_h:\pi^{a_*}=I_h:\pi^{a_*+1},
\tag{13}
\]

plus generators of that ideal all lying in \(\mathfrak m\). Equality at one step forces equality at every later step by taking another colon. The annihilator itself is obtained by the projection to the last coordinate of the syzygy module of \([C\mid-h]\): a vector \((u,f)\) there records \(Cu=fh\). Hence, over an effective coefficient DVR, the saturation criterion is a finite exact module computation. A few found syzygies do not constitute a complete negative certificate.

For an exact finite positive value \(a>0\), one may supply (6) at \(a\) and a proof that \((I_h:\pi^{a-1})\subseteq\mathfrak m\). A claimed positive witness needs only the displayed polynomial/localized-polynomial identity and the unit constant coefficient, not a general ideal solver.

## Fixed model and finite jet

For the same matrix and the same original target, let \(\kappa_N\) be the least exponent permitting an integral solution modulo \(t^N\), again allowing \(\infty\). The finite matrix for this test is the block Toeplitz matrix of the coefficients of \(C\) through order \(N-1\); every augmented source row and modulus column is retained.

The exact relation is

\[
\boxed{\kappa(C,h)=\sup_{N\ge1}\kappa_N.}
\tag{14}
\]

The sequence is nondecreasing. If it has a finite bound \(a\), each truncation puts \(\pi^a q\) in \(t^NQ_{\mathfrak m}\). The proof above gives a rational integral witness at all orders. Compatibility of the separate truncation solutions need not be assumed. Conversely, an all-order witness works at every truncation.

In particular, failure at a fixed proposed exponent is detected at some finite jet. There is no universal jet bound here. Nor does (14) apply if a different model, carrier, source normalization, or scalar bound is chosen at each cutoff. A finite negative saturation certificate for *all* exponents need not be a single finite-jet obstruction for all exponents.

## Exact example

All examples in this section are finite algebraic interface models, not asserted VOA realizations or counterexamples to Lin–Pei.

### Cancellation of a bad minor

Let \(f=\pi+t\), \(a\ge1\), and

\[
C=\begin{pmatrix}f&0\\0&\pi^a\end{pmatrix},
\qquad h=\binom f1.
\tag{15}
\]

Then

\[
I_h=(\pi^a),\qquad \kappa(C,h)=a,
\qquad C\binom{\pi^a}{1}=\pi^a h.
\tag{16}
\]

Every maximal minor contains the factor \(\pi+t\), and the determinant is not \(\pi^b\) times a polynomial with unit constant term for any \(b\). Nevertheless the original selected source has a uniform clearing, because its first component cancels that factor exactly.

For the target \(h'=\binom f{\pi^a}\), one instead has \(I_{h'}=B\), \(\kappa(C,h')=0\), and \(C(1,1)^T=h'\). Thus the same carrier with a completely failed whole-carrier unit-minor test can have a selected integral all-order source.

### Two original dual coefficients

To make the correlated-source point explicit, let a rank-two source lattice have Gram matrix \(\pi^\delta I_2\), \(\delta\ge1\). Two unchanged coevaluations have the common original coefficient \(\pi^{-2\delta}\). Write \(x=\pi^{2\delta}\), retain \(C\) from (15), and define an integral symmetric contraction to the complete two-row carrier by its four coevaluation-block outputs:

\[
U_{11}=\binom11,\quad U_{12}=U_{21}=\binom{-1}{0},\quad
U_{22}=\binom{1+xf}{x\pi^a-1}.
\tag{17}
\]

The unchanged two-dual source is exactly

\[
h_{\rm orig}=\pi^{-2\delta}\sum_{i,j=1}^2U_{ij}
=\binom f{\pi^a}=h'.
\tag{18}
\]

The individual displayed contributions have poles of depth \(2\delta\), while their full correlated tuple has the integral witness \((1,1)^T\). Formula (18) does not replace either original inverse-Gram coefficient; it sums the complete source before valuation. It illustrates why a verifier should use the full target vector.

If the actual construction requires an additional free source row recording the uncontracted tensor itself, that row must also be included. Then (17)–(18) do not authorize forgetting its poles; the enlarged matrix may have a different conductor. The example proves the selected-contraction phenomenon only for its specified complete two-row interface.

### Every finite cutoff can hide unbounded cost

For \(C=(\pi+t)\) and \(h=1\),

\[
I_h=(\pi+t),\qquad (I_h:\pi^\infty)=I_h\subseteq(\pi,t).
\tag{19}
\]

To see saturation, the quotient by \(\pi+t\) is \(R\) via \(t=-\pi\); every allowed denominator still evaluates to a unit. Multiplication by \(\pi\) is injective there. Hence \(\kappa=\infty\), although the exact finite-jet exponents are

\[
\kappa_N=N,
\tag{20}
\]

from \((\pi+t)^{-1}=\sum_{j\ge0}(-1)^jt^j/\pi^{j+1}\). More generally, \(C=(\pi+t^b)\), \(h=1\), has \(\kappa_N=\lceil N/b\rceil\). A long finite plateau therefore does not prove a uniform bound.

### A retained source row changes the answer

Take

\[
C=\begin{pmatrix}1&0\\1&\pi\end{pmatrix},\qquad
h=\binom10.
\tag{21}
\]

The second column is a legitimate original source-modulus column. The first row alone has a unit witness. With the complete source row, \(I_h=(\pi)\) and \(\kappa=1\): the exact witness at exponent one is \(u=(\pi,-1)^T\). Dropping the source row changes the arithmetic statement.

## Fractional original source

The theorem is stated for an integral target vector only to make its algebra notation short. Suppose the actual original source is

\[
h_{\rm orig}=\pi^{-b}h_0,\qquad h_0\in B^r,
\tag{22}
\]

where \(b\) is a prescribed original common clearing. The desired assertion is \(Cw=\pi^a h_{\rm orig}\), so the exact integral system is

\[
\boxed{(\pi^b C)u=g\pi^a h_0,\qquad g(0)\in R^\times.}
\tag{23}
\]

The theorem and annihilator apply to \(\pi^b C\) and \(h_0\). Multiplying the *entire equation*, including all relation and source-modulus columns, is legitimate. Replacing (23) by \(Cu=g\pi^a h_0\) changes the original normalization and is invalid.

For two original dual clearings \(c^2=\pi^{2\delta}\), the desired exponent may be \(a=2\delta\), or a smaller explicitly proposed value after a genuine gain. The verifier must check

\[
(\pi^bC)u=g\pi^{2\delta}h_0
\]

at the stated target cost, not a target with one original denominator silently omitted. In (17)–(18), for example, one may retain the uncombined numerator \(h_0=\sum U_{ij}\) and \(b=2\delta\); the integral all-order original target is certified by \(\pi^{2\delta}C(1,1)^T=h_0\), at extra exponent zero.

## Ramification check

A scalar extension of the fixed presentation does not improve its normalized exact conductor. Suppose \(S/R\) is a finite free extension of DVRs with ramification index \(e\), and \(\pi\) is a unit times \(\varpi^e\). Then

\[
\boxed{\kappa_S(C,h)=e\,\kappa_R(C,h),}
\tag{24}
\]

with \(e\infty=\infty\). Indeed, the kernel of \(R\to R[[t]]^r/\operatorname{im}C\), sending \(1\) to \([h]\), is either \(\pi^\kappa R\), \(R\), or zero. Flat base change preserves that kernel, and finite freeness identifies \(S\otimes_R R[[t]]\) with \(S[[t]]\). The scalar annihilator becomes \(\pi^\kappa S\). This proof applies to the complete source-augmented matrix, including fixed fractional normalization via (23).

Reoptimization of the actual model changes the presentation and is a different operation. It may change the exact conductor, but its actual state/source comparison must be supplied.

## Verification and next step

The new proof is the finite-cokernel argument (5)–(8); its only non-elementary input is Krull intersection in its stated Noetherian-local scope. The example ideals and their exact exponents are proved directly above. A small exact rational calculation checked the truncated reciprocal coefficients for \(\pi=3\), \(b=1,2,4\), and \(1\le N\le12\); it verified \(\kappa_N=\lceil N/b\rceil\). No VOA family scan or unchanged certificate was rerun.

The most useful next application is to form a genuine finite whole-series carrier for the complete correlated charged or ternary source, retain its original two-dual coefficient and torsion rows, and produce one finite identity (6) or (23). A failed unit maximal minor is no reason to discard that source before computing its own annihilator. Conversely, generic full rank over \(F(t)\), many successful finite jets with growing clearings, or a different feasible model for each cutoff do not satisfy the theorem.

The universal Lin–Pei proposition remains unresolved. This continuation sharpens a concrete sufficient arithmetic interface into a necessary-and-sufficient one once the actual finite carrier is available.

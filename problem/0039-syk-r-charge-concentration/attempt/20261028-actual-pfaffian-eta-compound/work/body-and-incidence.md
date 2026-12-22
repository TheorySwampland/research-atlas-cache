# Radial detection and a complete low-type eta incidence exclusion

Date: 2026-10-28. Status: the radial detection lemma, the compressed coefficient-rank incidence criterion, and the low-type exclusion below have complete proofs. They do not prove injectivity of the full second compound or first-wall vanishing. In particular, the new range $q\ge171$ in the main theorem is a range for a specified source subspace, not a new RC range.

## 1. Main result and exact scope

Put $q=2h+1\ge5$, $r=h+1$, let $U$ have dimension $q$, let $E$ be symplectic of dimension $2r=q+1$, and set

\[
Z=E\otimes H,\quad H=\mathbb C^2,\qquad W=Z\oplus\mathbb Cz.
\]

The three quaternionic body forms are fixed. Write

\[
S=\mathbb C[x_1,x_2,x_3],\qquad
\Omega(x)=\sum_{i=1}^3x_i\Omega_i,\qquad T_\Omega=\Lambda^2\Omega,
\]

where the $\Omega_i$ are actual alternating matrices on the same $U$. Let $A=\Lambda^2U$, $a=\dim A=\binom q2$, and retain the full raw source

\[
X_\Omega=\ker\left[T_\Omega(B):
A\otimes\Lambda^{q-1}Z\longrightarrow
A^*\otimes\Lambda^{q+3}Z\right].
\tag{1.1}
\]

Let $X_\Omega^{\mathrm{low}}$ be its intersection with the sum of the two complete $\operatorname{Sp}(E)$ isotypic components with highest weights

\[
\varnothing,\qquad (2).
\tag{1.2}
\]

Thus the first summand is the invariant component and the second is the full symmetric-square representation $V_{(2)}=\operatorname{Sym}^2E$, including its entire body multiplicity. All mixtures of these two summands are included in $X_\Omega^{\mathrm{low}}$.

**Theorem.** For every odd $q\ge171$, a nonempty open of actual pairs $(\Omega,\eta)$, with $\eta\in\Lambda^qW$ unrestricted, satisfies

\[
\boxed{X_\Omega^{\mathrm{low}}\cap\ker(\eta\wedge-)=0.}
\tag{1.3}
\]

The statement allows every coefficient-flattening rank, including every rank at least two. The proof uses the actual compound equation to compress its source before estimating the incidence. The entries of $T_\Omega$, the source correction, and the coefficient-span map all come from the same net.

The theorem does not say that the projection of an arbitrary eta-closed element of $X_\Omega$ to (1.2) vanishes: eta need not preserve the isotypic decomposition, and cancellations against other body types remain possible. It excludes sources *supported entirely in the indicated two-type sum*. The full higher-type and mixed-type problem is open.

**Actual-cohomology corollary.** Let $B_{\mathrm{low}}\subset\Lambda^{q-1}Z$ be the body sum (1.2). On a common nonempty pair open and for every odd $q\ge171$, the actual second compound is injective on

\[
A\otimes\bigl(B_{\mathrm{low}}\cap\ker(\eta\wedge-)\bigr)
\longrightarrow A^*\otimes H_\eta^{q+3}(W).
\tag{1.4}
\]

Indeed a kernel has $T_\Omega x=\eta\gamma$ with the full cubic primitive $\gamma\in A^*\otimes\Lambda^3W$. The inherited [cubic-primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md), valid already for odd $q\ge9$ and every actual matrix in the fixed body three-space, forces $\gamma=0$. Equation (1.3) then forces $x=0$. The source has no incoming eta boundary because $q-1<q$; the complete target incoming image is precisely the retained $\eta\Lambda^3W$. This is a partial injection on actual eta cohomology, with its target boundary explicitly accounted for.

## 2. Source audit and what is inherited

The reference is fixed at commit `41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`. The following are inputs, not new claims in this note:

1. [The full body decomposition and presentation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md) and [its minimal resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).
2. [The ordinary scalar compound resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-cokernel.md), whose proof uses only the grade-three Pfaffian hypothesis and therefore applies to the actual general ternary nets used here.
3. [The actual coefficient-span incidence](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md), including the spectator, and [the numerical fourth/third-shadow bounds](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md).

The already proved [isotropic Pell resonance](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-spin-resonance.md) includes promotion to actual $H_C^{q+1}\ne0$ for every eta in that restricted family. This is not a new obstruction here. The [relative-module note](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-relative-module.md) already retains the scalar torsion, the higher factor, and the persistent relative-spin critical classes. None of those results is promoted to a generic-net or generic-RC obstruction.

The new part begins with radial detection for the *ordinary* compound on scalar body channels. It is distinct from the pure-factor moment forms in the [middle-moment note](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-middle-moment.md).

## 3. Radial detection on every scalar body channel

For $0\le j\le h$, take body type $(2^j)$, so the notation of the body resolution is

\[
(a_{\mathrm{body}},b,s)=(j,0,r-j).
\]

Its multiplicity module is the scalar apolar algebra of the $s$th power of a nondegenerate quadratic. Choose complex linear coefficient coordinates in which the quadratic and its dual are both

\[
\rho=x_1^2+x_2^2+x_3^2.
\]

At physical degree $2h=q-1$, this module is freely $S_{s-1}$; its first relation is at degree $s+1$. Its complementary target is degree $s+1$, and the Frobenius pairing with $S_{s-1}$ is given by the functional dual to $\rho^s$.

Let $K_{j,\Omega}$ be the multiplicity kernel of the actual ordinary compound on this channel. For every real alternating net with height-three Pfaffian ideal,

\[
\boxed{K_{j,\Omega}\cap
\bigl(A\otimes\rho S_{s-3}\bigr)=0.}
\tag{3.1}
\]

Negative graded pieces mean zero. Thus the assertion is automatic when $s<3$.

**Proof.** Choose a real orthonormal basis of $U$. Each $\Omega_i$ is real skew, hence

\[
T_\Omega(x)^{\mathsf T}=T_\Omega(x)
\tag{3.2}
\]

on the induced Euclidean space $A=\Lambda^2U$: the two minus signs from exterior squaring cancel. Suppose $X=\rho Y\in K_{j,\Omega}$, with $\deg Y=s-3$.

For a homogeneous polynomial $F$ of degree $2s$, the apolar functional for $\rho^s$ is a fixed positive nonzero multiple of

\[
\int_{\mathbb S^2}F(x)\,d\sigma(x).
\tag{3.3}
\]

This follows, for example, by evaluating both orthogonally invariant functionals on $x_1^{2s}$; the positive constant is irrelevant below. Since $T_\Omega X$ is zero in the actual body quotient, its Frobenius pairing with every auxiliary-vector polynomial $Z\in A\otimes S_{s-1}$ is zero.

Take the permitted test polynomial

\[
Z=T_\Omega\overline Y.
\tag{3.4}
\]

Its degree is exactly $s-1$. Equations (3.2)--(3.4), and $\rho=1$ on the real sphere, give

\[
0=\int_{\mathbb S^2}X^{\mathsf T}T_\Omega Z\,d\sigma
=\int_{\mathbb S^2}\|T_\Omega Y\|^2\,d\sigma.
\tag{3.5}
\]

Thus $T_\Omega Y$ is zero on the sphere and, by homogeneity, is the zero polynomial. The scalar compound resolution says that $\ker T_\Omega$ is generated by $P\wedge U$ in coefficient degree $h$. Here

\[
\deg Y=s-3\le h-2<h.
\]

Consequently $Y=0$, proving (3.1). No positivity of the original compound form on its full source is asserted; the nonnegative square appears only for the specially allowed radial source and the degree-matched test (3.4). $\square$

Let

\[
\mathcal H_{s-1}=S_{s-1}/\rho S_{s-3},\qquad
\dim\mathcal H_{s-1}=2s-1.
\tag{3.6}
\]

This quotient can be identified with the highest harmonic summand. Equation (3.1) says that its coefficientwise projection is injective on the actual kernel. In particular,

\[
\boxed{\dim K_{j,\Omega}\le a(2s-1).}
\tag{3.7}
\]

This is a bound on a multiplicity kernel. The full channel has the additional factor $V_{(2^j)}^{\operatorname{Sp}(E)}$; it must not be omitted from any full-kernel dimension count.

### Passage to general complex nets

The condition in (3.1) is full column rank of the actual restriction of $T_\Omega$ to a fixed radial source space, into the fixed body quotient. It is a Zariski-open condition in the entries of the three real/complex alternating matrices. Real height-three nets exist: the compact real spin representation supplies one, and height three is an established actual-net open. Therefore each condition (3.1) holds on a nonempty complex net open. For a fixed $q$, intersect the finitely many such opens over $j$.

The proof does not assert (3.1) for every complex net. It establishes a common nonempty open of general actual nets, which can be intersected with the existing spectator, primitive, and rank-one opens.

## 4. A compression criterion retaining the original coefficient rank

The following elementary incidence lemma is useful beyond this example.

Let $X\subset A\otimes B$ be a linear subspace and let $\pi:B\to B'$ be a *coefficientwise* linear map such that

\[
(1_A\otimes\pi)|_X\text{ is injective}.
\tag{4.1}
\]

Put $b'=\dim B'$ and suppose $b'\ge a=\dim A$. If $X_t$ is the locally closed set of nonzero tensors of original coefficient rank $t$, then

\[
\boxed{\dim\mathbb P X_t
\le t(a+b'-t)-1,\qquad1\le t\le a.}
\tag{4.2}
\]

Indeed applying $\pi$ to the body factor cannot increase coefficient-flattening rank. The linear embedding (4.1) carries $X_t$ into the determinantal variety of matrices in $A\otimes B'$ with rank at most $t$. Its affine dimension is $t(a+b'-t)$, proving (4.2).

The original body coefficient span, and hence its original eta evaluation, are retained in (4.2). We do not replace an original span by its harmonic image. The image under $\pi$ is used only as an injective parameterization for the dimension bound.

In particular, if original rank-$t$ sources have eta evaluation rank at least $tL$, and

\[
L\ge a+b',
\tag{4.3}
\]

then no such source survives generic eta. In fact

\[
t(a+b'-t)-1<tL
\]

for every $t\ge1$. Incidence over these finitely many projective source strata has dimension smaller than eta space. Alternatively, the coefficient-span image has no larger dimension than the corresponding projective source stratum, so the exact coefficient-span criterion applies directly. For a family of nets, the same estimate on its generic fibers gives the generic-pair conclusion; no extra net-dimension penalty is added to (4.3).

## 5. A uniform linear lower bound for the full spectator shadow

Let $S_0\subset\Lambda^{q-1}Z$ have dimension $t$, with $1\le t\le a=\binom q2$, and put $e=q+3$. The retained full eta rank is

\[
R(S_0)=\dim(S_0\wedge\Lambda^4W)
=\dim\partial^4 L+\dim\partial^3 L,
\tag{5.1}
\]

where $L\subset\Lambda^eZ^*$ is its Hodge image. Both summands are necessary.

The sharp Kruskal--Katona minimum is attained by the colex $t$-space on at most $e+2$ coordinate directions, since

\[
t\le\binom q2<\binom{e+2}{e}.
\]

For any family of $t$ distinct $e$-subsets of an $(e+2)$-set, count incidences with their $(e-j)$-subsets. There are $t\binom ej$ such incidences. Each lower face occurs in at most $\binom{j+2}2$ members. Therefore its $j$th shadow has size at least

\[
\frac{t\binom ej}{\binom{j+2}2}.
\]

Apply this to the colex minimizer, for $j=4,3$, and then use its minimality for arbitrary $L$. We obtain

\[
\boxed{R(S_0)\ge tL_q,
\qquad
L_q=\frac1{15}\binom{q+3}{4}
+\frac1{10}\binom{q+3}{3}
=\frac{(q+3)(q+2)(q+1)(q+6)}{360}.}
\tag{5.2}
\]

This is a deliberately coarser closed-form consequence of the exact spectator budget $B_q(t)$, sufficient for the application below. It does not require decomposable-coefficient pruning, and does not assert that the minimizing coefficient spaces occur in the actual kernel.

## 6. Proof of the low-type exclusion

For the invariant type $j=0$, one has $s=r=h+1$ and harmonic quotient dimension $2s-1=q$. For type $(2)$, one has $j=1$, $s=h$, and harmonic quotient dimension $q-2$.

The latter symplectic representation is $\operatorname{Sym}^2E$, of dimension

\[
\dim V_{(2)}=\frac{(q+1)(q+2)}2.
\]

Combine the two body-linear harmonic projections. The radial lemma gives an actual injection

\[
X_\Omega^{\mathrm{low}}\hookrightarrow A\otimes B',
\quad
B'=\mathcal H_h\oplus
\bigl(V_{(2)}\otimes\mathcal H_{h-1}\bigr),
\tag{6.1}
\]

with

\[
b'=q+\frac{(q+1)(q+2)(q-2)}2.
\tag{6.2}
\]

This direct-sum map remains coefficientwise on the body factor and injective on the whole indicated raw kernel. Consequently it also covers actual sources mixing these two body types.

For every $q\ge170$,

\[
\begin{aligned}
360\bigl(L_q-a-b'\bigr)
&=q^4-168q^3-313q^2+612q+756\\
&=q^2\bigl((q-170)(q+2)+27\bigr)+612q+756>0.
\end{aligned}
\tag{6.3}
\]

Thus the compression criterion (4.3) and the actual rank bound (5.2) apply for every odd $q\ge171$. For each original coefficient rank $t$, the bad incidence has dimension at most

\[
\dim\Lambda^qW+t(a+b'-t)-1-tL_q
<\dim\Lambda^qW.
\]

The finite union over $1\le t\le a$ is still proper. This proves (1.3), first for each net on the common open and then for a generic pair by the relative fiber argument.

The number $171$ is a sufficient uniform threshold from the coarser estimate (5.2). No optimality is claimed. We have not used a finite list of $q$ values or a physical matrix rank certificate.

## 7. A same-net Cartan compression of every remaining even body type

The following records a useful exact reduction of the unclosed higher types. The scalar compound resolution is inherited; its application to the completed body resolution gives the explicit square below.

Use $Q_\Omega=\operatorname{coker}[T_\Omega:S(-2)\otimes A\to S\otimes A^*]$. The grade-three scalar resolution gives

\[
0\to S(-2h-2)\to S(-h-2)\otimes U
\to S(-2)\otimes A\to S\otimes A^*\to Q_\Omega\to0.
\tag{7.1}
\]

In particular,

\[
\dim(Q_\Omega)_n=a(2n+1),\qquad0\le n\le h+1.
\tag{7.2}
\]

Fix a nontrivial even body type $(2^j,1^{2c})$, with $j+2c\le r$, and put

\[
s=r-j-2c,\quad k=j+c\ge1,\quad
d=s+c-1=h-k\ge0.
\]

The actual critical multiplicity source is $(M_{j,2c})_d$. Its complete first body relation is the Cartan map

\[
\mathcal C_{s,c}:S(-s-1)\otimes\operatorname{Sym}^{2s+2c+2}H
\longrightarrow S\otimes\operatorname{Sym}^{2c}H.
\tag{7.3}
\]

Then its raw compound kernel is canonically isomorphic to

\[
\boxed{
\ker\left[
(Q_\Omega)_c\otimes\operatorname{Sym}^{2s+2c+2}H
\xrightarrow{\ \mathcal C_{s,c}\ }
(Q_\Omega)_{s+c+1}\otimes\operatorname{Sym}^{2c}H
\right].}
\tag{7.4}
\]

Both vector spaces have the same dimension

\[
\boxed{a(2c+1)(2s+2c+3).}
\tag{7.5}
\]

To prove (7.4), the actual raw kernel modulo the scalar kernel is $\operatorname{Tor}_1^S(Q_\Omega,M_{j,2c})_{d+2}$. Here $d<h$, so no scalar Pfaffian kernel generator contributes. Compute this Tor by tensoring the actual body resolution with $Q_\Omega$. Its first term has coefficient degree $c$. Its second term has coefficient degree

\[
d+2-(s+2c+2)=-c-1<0,
\]

so there is no incoming term. The resulting kernel is exactly (7.4). Formula (7.2) applies to both coefficients, since $s+c+1=h+2-k\le h+1$, and gives (7.5).

The map has a direct actual lift. Represent a source class in (7.4) by $Y$ with free polynomial coefficients. Its Cartan image is zero modulo $Q_\Omega$, so it is $T_\Omega X$ for an actual polynomial $X$ in coefficient degree $d$. This $X$ is unique because $d<h$. Its class in the actual body quotient is the raw kernel vector. Changing the lift $Y$ by a compound image changes $X$ by the actual body Cartan relation, exactly the required quotient. Thus neither body relations nor coefficient correlations are discarded.

The invariant type $j=c=0$ is different: its scalar kernel $P\wedge U$ is present. Its analogous Cartan source has dimension $a(2h+5)$ and its target has dimension $a(2h+5)+q$; the raw invariant kernel is an extension of the resulting Cartan kernel by the full $q$-dimensional Pfaffian image. It must not be incorrectly treated as one of the square maps (7.4).

Equations (7.4)--(7.5) do not evaluate any determinant. They are a compressed, same-net description of the remaining actual ordinary-compound source, including all low-degree body relations. The separate pure-factor/connecting-map decomposition in the reference remains valid and is not replaced by this presentation.

## 8. What still prevents full closure

The radial argument gives a useful body-linear detector for scalar channels. Its new incidence application clears the entire invariant-plus-$(2)$ source for all odd $q\ge171$, including mixtures and all original coefficient ranks. It does not provide a detector of the required size for all body types.

The factors $\dim V_{(2^j,1^{2c})}$ must be retained in any full count. High types can be much larger than the eta target, so a polynomial multiplicity bound alone cannot imply raw eta injection. Moreover generic eta can mix the types. A complete theorem must either bound the total actual source-span image, produce a joint body-linear compression across every surviving type with a sufficient budget, or prove the unclosed Cartan maps injective where incidence lacks dimension room.

Finally, this note concerns literal eta-closed raw compound sources. To translate a result on the *full* raw kernel to second-compound injection on $H_\eta$, the reference cubic primitive theorem must still eliminate $T_\Omega x=\eta\gamma$ with the complete three-form incoming primitive. To reach $H_C^{q+1}=0$, all other Gaussian blocks and their eta repairs remain necessary. No truncation of that corrected differential is made here.

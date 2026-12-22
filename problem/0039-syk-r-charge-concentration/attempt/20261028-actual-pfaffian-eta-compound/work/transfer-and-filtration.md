# From all actual compounds to the complete first-wall differential

Date: 2026-10-28. Status: the scalar-dilation bridge, exact two-term transferred complex, and Schur residual below are proved under the stated actual-cohomology hypotheses. They do not establish second-compound injectivity or any new RC parameter range.

This note uses the Gaussian normal form in the pinned reference repository, commit `41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`, and retains its complete differential. The source is [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md). The scalar parameter introduced here multiplies the whole Pfaffian part, so every entry and every compound still comes from the same actual skew matrix.

## 1. Scope of the accepted first-compound input

Write

\[
q=2h+1,\qquad \dim U=q,\qquad \dim W=2q+3,\qquad
M=H_\eta^\bullet(\Lambda W).
\]

The proof in [pfaffian-spin-eta.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-spin-eta.md) establishes

\[
\beta:U\otimes M^q\hookrightarrow U^*\otimes M^{q+2}
\tag{1.1}
\]

for every odd \(q\ge7\), first for its fixed matched spin matrix and generic unrestricted \(\eta\), then on a nonempty open of full independent two-form entries and full \(\eta\). Its proof includes the two-form target primitive, the complete body detector, and the incoming boundary \(\eta U\). It does not obtain (1.1) by checking the raw exterior kernel alone.

The [lower-range note](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-matrix-lower-range.md) extends the same statement to \(U\otimes M^b\) for every \(b\le q\). Its mechanism is the absence of a low-degree socle: a lower kernel could be multiplied up to degree \(q\), and a last nonzero product would otherwise give a forbidden socle vector. This is not a theorem that arbitrary products of these matrix factors remain injective after leaving the degree range.

For the second compound, [pfaffian-second-primitive.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md) proves, for odd \(q\ge9\), that the actual cubic primitive vanishes for generic full \(\eta\). This holds simultaneously for every alternating matrix whose entries belong to the fixed quaternionic body three-space. Thus the equation

\[
\eta x=0,\qquad (\Lambda^2\beta)x=\eta\gamma,
\qquad \deg_W x=q-1,\quad \deg_W\gamma=3
\]

reduces to the literal raw-kernel intersection for this family. There is no incoming \(\eta\)-boundary in source degree \(q-1\). The rank-one coefficient theorem for a generic actual ternary net, also for odd \(q\ge9\), removes only coefficient rank one from this intersection. None of these inputs proves the rank-at-least-two residual empty.

## 2. Scalar dilation of the exact Gaussian model

Let \(\beta=(\beta_{ij})\) be any fixed alternating matrix with actual entries in \(\Lambda^2W\). With a volume \(\omega_U\), set

\[
B=\sum_{i<j}\beta_{ij}\iota_j\iota_i,
\qquad \Psi(\beta)=e^B\omega_U,
\qquad C_\lambda=\eta+\lambda\Psi(\beta).
\tag{2.1}
\]

Every summand of \(\Psi\) has total exterior degree \(q\). Let

\[
K=\bigoplus_{k=1}^{q-1}\Lambda^kU.
\]

The polynomial Gaussian change and the triangular volume subtraction of the reference give, for \(\lambda\ne0\), an exact homotopy equivalence

\[
(\Lambda(U\oplus W),C_\lambda\wedge-)
\simeq
(K\otimes\Lambda W,d_\eta+\lambda N_\beta).
\tag{2.2}
\]

Indeed, those changes commute with \(d_\eta\) and conjugate \(\Psi\wedge-\) into the direct sum of \(1\mapsto\omega_U\) and \(N_\beta\). Multiplying the whole operator by \(\lambda\) therefore gives a volume pair \(1\mapsto\lambda\omega_U\). Its tensor product with the actual \(\eta\)-complex is contractible using \(\lambda^{-1}\) times the volume-pair homotopy, with the graded tensor sign. The interior differential is exactly that in (2.2).

This volume cancellation is **not** claimed at \(\lambda=0\). The interior complex itself does extend polynomially to zero; its zero fiber will be used only to analyze the nonzero generic fibers of (2.2). In particular, setting the original volume pivot to zero and then canceling it would be invalid.

The complete matrix \(N_\beta\) satisfies

\[
N_{\ell k}=0\quad\hbox{unless}\quad
k+\ell\ge q,\quad k+\ell\equiv q\pmod2,
\tag{2.3}
\]

and its antidiagonal block is

\[
N_{q-k,k}=(-1)^{k(k+1)/2}\Lambda^k\beta,
\tag{2.4}
\]

under the fixed volume identification. Every other block of the actual Gaussian formula remains in \(N_\beta\).

## 3. The entire first-wall strand after eta transfer

Assume the accepted support bound for the chosen \(\eta\):

\[
M^b=0\quad\hbox{unless}\quad h+2\le b\le3h+3.
\tag{3.1}
\]

This holds on the generic full-\(\eta\) open used in the reference. It implies that the \(\eta\)-cohomology of the interior complex in physical degree \(q+1\) is exactly

\[
E=\bigoplus_{k=1}^{h}E_k,
\qquad E_k=\Lambda^kU\otimes M^{q+1-k}.
\tag{3.2}
\]

In physical degree \(2q+1\) it is exactly

\[
F=\bigoplus_{\ell=h}^{q-1}F_\ell,
\qquad F_\ell=\Lambda^\ell U\otimes M^{2q+1-\ell}.
\tag{3.3}
\]

The summand \(F_h\) is retained. It has no first-order Gaussian input from (3.2), since \(k+h<q\) for every \(k\le h\), but higher primitive corrections can map to it.

There is no incoming \(\eta\)-cohomology at physical degree one: the only possible interior term is \(U\otimes M^0=0\). There is no \(\eta\)-cohomology at physical degree \(3q+1\), either: its smallest possible \(W\)-degree is \(3q+1-(q-1)=2q+2>3h+3\). Thus the whole physical strand congruent to one modulo \(q\), after eta transfer, has only the two terms (3.2) and (3.3).

Choose a homogeneous linear contraction of the finite-dimensional actual \(\eta\)-complex,

\[
d_\eta s+s d_\eta=1-\iota\pi,\qquad
\pi\iota=1,\qquad s^2=s\iota=\pi s=0,
\]

with \(s\) lowering physical degree by \(q\) and preserving \(U\)-degree. Over \(\mathbb C[[\lambda]]\), elimination of these contractible pairs transfers (2.2) to

\[
\boxed{\displaystyle
\delta(\lambda)=
\sum_{m\ge1}(-1)^{m-1}\lambda^m
\pi N_\beta(sN_\beta)^{m-1}\iota:E[[\lambda]]\longrightarrow F[[\lambda]].}
\tag{3.4}
\]

For completeness, the corrected inclusion is
\((1+\lambda sN_\beta)^{-1}\iota\); substituting it into the perturbed cycle equation and projecting by \(\pi\) gives (3.4). The standard contraction identities then give inverse maps up to homotopy. Equivalently one may eliminate the invertible blocks \(1+\lambda sN_\beta\) of the finite matrix. Consequently every entry in (3.4) is a rational function regular at zero. There is no claim that the displayed series terminates.

The terms with \(m\ge2\) are precisely the repeated actual \(\eta\)-primitive repairs. They are not discarded. Because the incoming transferred term is zero, one has the exact identification over the Laurent-series field

\[
\boxed{
H_{C_\lambda}^{q+1}\otimes\mathbb C((\lambda))
\cong\ker\bigl(\delta(\lambda):E((\lambda))\to F((\lambda))\bigr).}
\tag{3.5}
\]

The original incoming image \(C_\lambda\wedge V\) is already accounted for by this chain-homotopy equivalence. A zero incoming term in the transferred complex does not mean the original incoming image has been deleted.

## 4. A sufficient all-compound theorem, including every higher repair

Put \(T=\pi N_\beta\iota\), so \(\delta(\lambda)=\lambda T+O(\lambda^2)\). Choose the target row \(F_{q-k}\) for each \(1\le k\le h\). Equations (2.3)--(2.4) give

\[
T_{q-k,j}=0\quad\hbox{unless}\quad j\ge k,
\quad j\equiv k\pmod2,
\qquad
T_{q-k,k}=(-1)^{k(k+1)/2}\Lambda^k\beta.
\tag{4.1}
\]

Thus the relevant matrix is triangular separately in the two parities; no independent replacement of its off-diagonal entries is made.

**Theorem.** If, for one and the same actual pair \((\eta,\beta)\) satisfying (3.1), every map

\[
\boxed{
\Lambda^k\beta:
\Lambda^kU\otimes M^{q+1-k}
\longrightarrow
\Lambda^{q-k}U\otimes M^{q+1+k}
\quad(1\le k\le h)
}
\tag{4.2}
\]

is injective, then \(H_{C_\lambda}^{q+1}=0\) for generic nonzero \(\lambda\). Hence the first-wall kernel equality holds for generic \(C\in\Lambda^q(U\oplus W)\).

**Proof.** If \(Tx=0\) and \(j\) is the largest index with \(x_j\ne0\), its row \(F_{q-j}\) is just the injective diagonal map in (4.2) applied to \(x_j\), by (4.1). This is impossible. Therefore \(T\) is injective.

Now suppose a nonzero Laurent-series vector lies in \(\ker\delta(\lambda)\). Multiply it by a power of \(\lambda\) so its lowest nonzero coefficient is \(x_0\). The lowest coefficient of its image is \(Tx_0\), contradicting injectivity. Thus (3.5) is zero. Since the exact finite-dimensional matrices are rational in \(\lambda\), a maximal minor is nonzero and the vanishing holds on a nonempty Zariski open of scalar parameters. On that open (2.2) gives the original exterior-complex exactness, namely

\[
\ker(C_\lambda\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)
=C_\lambda\wedge V.
\]

Exactness in a fixed degree of a finite algebraic family of complexes is open: it is the maximal-rank condition on the sum of the incoming and outgoing ranks, whose composition is zero. The existence of one such \(C_\lambda\) therefore proves the generic assertion in the full \(\Lambda^qV\) parameter space. \(\square\)

This theorem resolves the **conditional** higher-repair implication: once every required actual compound is injective simultaneously, no additional uniform vanishing theorem for the higher terms in (3.4) is needed. Those higher terms may be nonzero, but cannot destroy generic injectivity of the already injective first coefficient. The premise for \(k\ge2\) is still unproved.

Scalar dilation adds no artificial coefficient freedom. If \(g_s\) scales \(U\) by \(s\) and fixes \(W\), then

\[
g_s\bigl(\eta+\Psi(s^2\beta)\bigr)
=\eta+s^q\Psi(\beta).
\tag{4.3}
\]

Thus generic nonzero \(\lambda\) is realized, over \(\mathbb C\), by rescaling the same actual entries and making a linear change of variables. All matrix correlations remain intact.

## 5. What closing only the second compound would leave

Suppose only the \(k=1,2\) maps in (4.2) are known injective. This is a conditional discussion for \(k=2\), not a claim that its remaining strata have been removed.

Let

\[
E_{\le2}=E_1\oplus E_2,\qquad
E_{\ge3}=\bigoplus_{k=3}^{h}E_k,\qquad
F_0=T(E_{\le2})\subset F.
\]

For \(k=1,2\), the Gaussian formula has only its antidiagonal term. Hence \(T(E_1)\subset F_{q-1}\), \(T(E_2)\subset F_{q-2}\), and \(T:E_{\le2}\to F_0\) is an isomorphism. Choose any vector-space splitting \(F=F_0\oplus F_{\rm rem}\), retaining every target summand and actual image. Relative to these decompositions, write

\[
\lambda^{-1}\delta(\lambda)=
\begin{pmatrix}
A(\lambda)&B(\lambda)\\
C(\lambda)&D(\lambda)
\end{pmatrix},
\qquad A(0)=1,\quad C(0)=0.
\tag{5.1}
\]

The exact remaining operator is

\[
\boxed{
R(\lambda)=D(\lambda)-C(\lambda)A(\lambda)^{-1}B(\lambda):
E_{\ge3}((\lambda))\longrightarrow F_{\rm rem}((\lambda)).}
\tag{5.2}
\]

Solving the top equation gives \(x_{\le2}=-A^{-1}B x_{\ge3}\), and the bottom equation becomes (5.2). Therefore

\[
\ker\delta(\lambda)\cong\ker R(\lambda).
\tag{5.3}
\]

In particular, no first-wall class can be supported entirely in \(E_1\oplus E_2\); any remaining class has a nonzero higher-source component. Its lower-source components can nevertheless be essential repairs. The target of (5.2) is the full target modulo the actual lower-compound image, and its correction \(CA^{-1}B\) is retained. It must not be replaced by a bare \(k=3\) compound or by an arbitrary matrix of the same dimensions.

At \(\lambda=0\), this residual is the projection of the full first coefficient \(T|_{E_{\ge3}}\) modulo \(F_0\). All Gaussian off-diagonal blocks remain. The extra row \(F_h\) from (3.3) is still present in \(F_{\rm rem}\), with zero first coefficient but possible higher coefficients.

## 6. A raw second-compound class is already a full family class

There is a useful necessity statement specific to the second compound. For every odd \(q\ge5\), define the literal actual intersection

\[
X_{2,\eta}=\{x\in\Lambda^2U\otimes\Lambda^{q-1}W:
\eta x=0,\ (\Lambda^2\beta)x=0\}.
\tag{6.1}
\]

For every nonzero \(\lambda\), the fixed Gaussian comparison induces an injection

\[
\boxed{X_{2,\eta}\hookrightarrow H_{C_\lambda}^{q+1}.}
\tag{6.2}
\]

To prove it, apply the full Gaussian formula on an input of \(U\)-degree two. Its only allowed cross-contraction order is two, so its only interior block is \(N_{q-2,2}=\pm\Lambda^2\beta\). Thus each element of (6.1) is a literal cycle of \(d_\eta+\lambda N_\beta\), with no primitive correction required.

The entire reduced incoming space in physical degree one is \(U\otimes1\). Its image has only \(U\)-degrees one (the eta term) and \(q-1\) (the first compound). For \(q\ge5\), neither degree is two. Consequently no nonzero vector in (6.1) can be a reduced boundary. The exact homotopy equivalence (2.2) proves (6.2), with the complete original incoming image retained.

On the strong cubic-primitive open for the fixed body three-space and odd \(q\ge9\), every actual cohomological second-compound kernel has a unique literal representative in (6.1). Hence in this family

\[
\ker\bigl(\Lambda^2\beta:\Lambda^2U\otimes M^{q-1}
\to\Lambda^{q-2}U\otimes M^{q+3}\bigr)
\hookrightarrow H_{C_\lambda}^{q+1}.
\tag{6.3}
\]

In particular, a proof that this actual intersection persists generically in the entire ternary-net Pfaffian family would prove failure of that family as a first-wall witness. Higher Gaussian blocks cannot remove such a literal degree-two cycle. This is a statement about the specified family, and would still not refute the generic assertion on the full \(\Lambda^qV\) coefficient space.

No corresponding claim is made for an isolated higher \(k\)-compound kernel: when \(k\ge3\), the Gaussian differential also has higher-output blocks on that input. Likewise, (6.2) alone does not assert the existence of any nonzero element of (6.1).

## 7. Remaining obligations

For the user's range \(q\ge11\), the accepted \(k=1\) theorem applies, and the accepted cubic-primitive/rank-one theorems apply to the actual ternary-net strategy for \(k=2\). The coefficient-rank-at-least-two eta-cycle intersection remains the first unresolved premise. Even after that premise is proved, \(k=3,\ldots,h\) or the exact joint residual (5.2) remain.

The new implication above is uniform in \(q\), uses the full incoming image and every primitive correction, and establishes a precise sufficient route from simultaneous actual compound injections to the original first-wall kernel equality. It proves neither those remaining injections nor the larger-\(N\) induction, and it does not infer a generic counterexample from any failed specialization.

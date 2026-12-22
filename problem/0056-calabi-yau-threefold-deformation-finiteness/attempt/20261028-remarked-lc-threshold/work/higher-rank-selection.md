# Finite matrix and nef-model certificates for marking selection

Date: 2026-10-29. Status: finite sufficient certificates in arbitrary Picard rank, with actual re-marking procedures and explicit member bounds. The degree certificate is equivalent in existence to an appropriate polyhedral-type cone action; that scope is made explicit below. The second certificate gives a quantitative refinement when the dual generators are Chern covectors of actual supplied models. No realization of a new higher-rank Calabi–Yau class is asserted from formal matrices alone.

The fifth-batch [wehler-marking-descent.md](wehler-marking-descent.md) supplies a concrete rank-four realization in established Wehler geometry: four actual deck maps, a rational outer cone justified by nef intersections, and terminal rays already nef on the seed. This is a constructive application of Cantat–Oguiso's known reduction, not a new cone theorem inferred from matrices.

Fix the smooth strict projective seed \((Z,H)\). Put

\[
\Lambda=N^1(Z)_{\mathbb Z}/\text{torsion},\qquad
V=\Lambda\otimes\mathbb R,\qquad
C=\overline{\operatorname{Mov}}(Z),\qquad
c_0=c_2(Z),\quad b=c_0(H).
\tag{1}
\]

All birational selfmaps below are actual selfmaps of \(Z\), and their matrices are their strict-transform pullbacks on \(\Lambda\). The cone \(C\) is full dimensional and pointed. The inherited movable Chern positivity, strict comparison at a marked ample class, rational negative descent, and actual-wall formulas are used in the same corrected scope as [dual-selection.md](dual-selection.md). The actual-member estimate is the theorem of [local-refinement.md](local-refinement.md).

## 1. A finite degree-reduction certificate

The fixed certificate consists of the following data.

* A pointed rational polyhedral outer cone
  \[
  P_0=\{A:\eta_a(A)\ge0\text{ for }1\le a\le m\}\supset C,
  \tag{2}
  \]
  with each inclusion \(\eta_a\in C^*\) geometrically justified.
* An integral covector \(\nu\in\Lambda^*\) that is strictly positive on \(P_0\setminus\{0\}\).
* Finitely many actual birational selfmaps \(g_1,\ldots,g_s\), with matrices \(G_j=g_j^*\).
* Nef-model witnesses for the primitive integral ray generators \(E_1,\ldots,E_r\) of the explicitly computed cone
  \[
  Q=P_0\cap
  \bigcap_{j=1}^s
  \{A:\nu((G_j-I)A)\ge0\}.
  \tag{3}
  \]

A nef-model witness is a finite small birational history from \(Z\) to a smooth model on which the indicated class is proved nef. It proves \(E_i\in C\): perturb the nef transform by a small rational ample class, use the resulting big nef movable classes, and take their strict transforms and limit. No semiampleness assertion for \(E_i\) itself is required. Such witnesses therefore establish the finite inclusion

\[
Q=\operatorname{Cone}(E_1,\ldots,E_r)\subset C.
\tag{4}
\]

Both (3) and its integral rays are obtained by rational polyhedral computations. Positivity of \(\nu\) on \(P_0\) is checked on its finite ray set. The geometric content is the actual selfmaps and the verified memberships in (2) and (4), not arbitrary lattice matrices.

One source of the outer covectors is complete-intersection curve classes of actual ample divisors on \(Z\). Their evaluations on pseudoeffective divisors are nonnegative, hence so are their evaluations on \(C\). A finite full-rank list gives a pointed cone (2); the sum of that list is strictly positive on the resulting nonzero cone. Full rank and all numerical intersections are finite matrix checks. More economical outer cones can instead use other individually proved members of \(C^*\).

### Actual re-marking and termination

Given a smooth model \(X\) and an initial marking \(\phi:X\dashrightarrow Z\), choose any ample integral divisor \(A_X\) on \(X\), and transport it as

\[
A=\phi_*A_X\in C\cap\Lambda.
\]

If \(\nu(G_jA)<\nu(A)\), replace

\[
\boxed{\phi\longleftarrow g_j^{-1}\circ\phi,
\qquad A\longleftarrow G_jA.}
\tag{5}
\]

This is the required marking convention: the transported ample class changes by pullback \(g_j^*\) when the marking changes by postcomposition with \(g_j^{-1}\). The source \(X\) and its ample divisor \(A_X\) remain fixed.

Every current class is integral, nonzero and in \(C\subset P_0\). Thus \(\nu(A)\) is a positive integer. Every step decreases it by at least one, so after at most \(\nu(A_{\mathrm{initial}})-1\) steps the process stops. Its terminal class belongs to \(Q\) by (3), and is ample on the terminal marked model. Hence every ordinary smooth model receives an actual marking whose ample chamber meets this one fixed rational closed-movable sector.

No minimum over the entire birational group is used. The auxiliary \(A_X\) is used to choose the marking; the final member below is still in the transform of the fixed seed system \(|H|\).

### Fixed auxiliary histories give the coefficient and count

For each generator \(E_i\) in (4), run the inherited strictly \(E_i\)-negative program from \(Z\) to a nef endpoint \(Z_i\). It terminates after at most

\[
\left\lfloor c_0(E_i)/2\right\rfloor
\]

steps. These histories can be fixed once for the certificate. Let \(H_i\) be the strict transform of \(H\), and set

\[
B_i=\frac{c_2(Z_i)H_i-c_2(Z)H}{2},\qquad
B=\sum_iB_i,\qquad
N=\sum_i\left\lfloor\frac{c_0(E_i)}2\right\rfloor.
\tag{6}
\]

The finite-wall theorem in [dual-selection.md, §2](dual-selection.md#2-a-finite-wall-certificate-and-an-actual-coefficient) now applies to \(Q\). Its finite actual-wall union contains every inversion set of a terminal marking, so

\[
S_\phi\le B,\qquad
\#\{\text{terminal marked chambers meeting }Q\}\le2^N.
\tag{7}
\]

Consequently the procedure (5) gives, on every \(X\), an actual marking and member with

\[
\boxed{
T\in|\phi^*H|,\qquad
(X,\varepsilon T)\text{ lc},\qquad
\varepsilon=
\begin{cases}
1,&B=0,\\[1mm]
\min\{1,5/(16B)\},&B>0.
\end{cases}}
\tag{8}
\]

There are at most \(2^N\) ordinary smooth model types. Repeated markings only enlarge the intermediate marked count. The coefficient in (8) is computed from the fixed histories (6); it is not inferred from the cardinality bound alone. A general member of the transported complete system realizes the discrepancy bound, and no normality of that member is required.

This gives a finite verification task: compute the terminal cone, prove nef realizations for its finitely many rays, and record the auxiliary histories' Chern differences. It is a sufficient certificate, not a promise that an unsuccessful search for those witnesses will terminate.

## 2. Exact relation to polyhedral-type cone actions

The degree certificate must not be presented as a proof of the unrestricted movable cone conjecture. Its existence is closely tied to that conjecture's cone-coverage conclusion.

Let \(\Gamma\) be the subgroup of the divisor-lattice action generated by the listed matrices. The certificate implies

\[
\Gamma Q\supset\operatorname{int}C.
\tag{9}
\]

Here is why even a real interior class has finite descent. Fix \(A\in\operatorname{int}C\), and choose a lattice basis \(e_i\) and \(\epsilon>0\) with \(A\pm\epsilon e_i\in C\). If \(\nu(\gamma A)\le M\), then

\[
\gamma A\pm\epsilon\gamma e_i\in C,
\qquad
0\le\nu(\gamma A\pm\epsilon\gamma e_i)\le2M.
\]

The section \(C\cap\{\nu\le2M\}\) is compact because \(\nu\) is strictly positive on the pointed outer cone. Therefore all \(\gamma e_i\) lie in a bounded set. Integral matrices in that bounded set are finite in number. In particular the orbit of \(A\) below its initial degree is finite. Repeated strict reductions cannot continue indefinitely, and their endpoint lies in \(Q\). This proves (9).

By Looijenga, *Discrete automorphism groups of convex cones of finite type*, [arXiv:0908.0165, Proposition–Definition 4.1](https://arxiv.org/pdf/0908.0165), (9) is the polyhedral-type condition; the rational hull \(C_+\) then has the corresponding rational polyhedral group cover. Thus the new output of §1 is an explicit finite integer marking procedure and its finite flop-budget coefficient once the finite certificate is supplied.

### Extracting a finite menu when a cone cover is known

Conversely, suppose the action of a subgroup \(\Gamma\subset\operatorname{Bir}(Z)^*\) is already proved to be of polyhedral type on \(\operatorname{int}C\). Choose an integral \(\nu\in\operatorname{int}C^*\). Looijenga's **Application 4.14** in the same primary source constructs a rational polyhedral Dirichlet cone

\[
\sigma_\nu=
\{A\in C_+:\nu(\gamma A)\ge\nu(A)
\text{ for all }\gamma\in\Gamma\},
\qquad \Gamma\sigma_\nu=C_+.
\tag{10}
\]

The finite facet description gives a finite menu. A facet whose relative interior meets \(\operatorname{int}C\) separates this normal-fan chamber from a neighboring chamber labelled by another orbit form. Its inward inequality is therefore \(\nu(\gamma_j A)-\nu(A)\ge0\) for one actual \(\gamma_j\). A facet contained in \(\partial C\) has a rational supporting covector in \(C^*\). Take these boundary inequalities as part of \(P_0\), and add finitely many rational members of \(C^*\) making \(P_0\) pointed with \(\nu>0\) on \(P_0\setminus\{0\}\). Such extra inequalities can be chosen because \(\nu\in\operatorname{int}C^*\); they do not remove any point of \(C\).

The resulting finite intersection (3) is exactly \(\sigma_\nu\). Its integral rays lie in \(C\), and their finite nef histories exist by the inherited rational movable descent. This extracts the data of §1 from a proved polyhedral-type action. When the Dirichlet facets and their neighboring maps are explicit, the extraction consists of finite cone computations followed by those ray histories.

This is an existence and extraction statement conditional on a known cone cover. It is not an algorithm that decides the cone conjecture from a presentation of an arbitrary birational group. Boundary supporting inequalities and the actual nef witnesses remain part of the geometric data.

## 3. A quantitative dual certificate using actual model covectors

There is a different finite certificate that improves the coefficient step of [reduced-envelope.md](reduced-envelope.md) when its dual generators come from actual models. It does not use the degree Dirichlet cone above.

Choose finitely many actual selfmaps, and use the Chern-height descent of that note to reach terminal markings satisfying

\[
c_\phi(\delta_j)\ge0,
\qquad \delta_j=g_j^*H-H.
\]

Choose finitely many integral classes \(M_\ell\in C\), each with a proved movable or nef-model witness, and form the finite rational cone

\[
K=\operatorname{Cone}(M_\ell,\delta_j).
\tag{11}
\]

Every terminal covector belongs to \(K^*\). Supply also finitely many actual smooth marked models \(Y_i\dashrightarrow Z\), with their integral Chern covectors \(c_i\). Assume the following **finite cone inclusion has been verified**:

\[
\boxed{K^*\subseteq\operatorname{Cone}(c_1,\ldots,c_k).}
\tag{12}
\]

Both sides of (12) are rational polyhedral and are specified by the finite matrices and actual-model data. Checking the inclusion does not require a description of the full movable cone. The anchor models themselves need not be terminal.

**Theorem 3.** Every terminal actual Chern covector lies in

\[
\boxed{c_\phi\in\operatorname{Conv}(0,c_1,\ldots,c_k).}
\tag{13}
\]

In particular, with \(T_0=\max_i c_i(H)\),

\[
b\le c_\phi(H)\le T_0.
\tag{14}
\]

**Proof.** The zero-Chern case is the seed-only case already treated in [dual-selection.md](dual-selection.md). Otherwise all actual Chern covectors are nonzero and are positive on every class interior to \(C\). Write \(c_\phi=\sum_i\alpha_ic_i\), with \(\alpha_i\ge0\), using (12). If \(c_\phi\) equals an anchor, (13) is immediate. Otherwise choose \(A\) ample on the marked \(X\). Strict directed Chern comparison gives

\[
c_i(A)>c_\phi(A)>0\qquad\text{for every }i.
\]

Therefore

\[
c_\phi(A)=\sum_i\alpha_ic_i(A)
>\left(\sum_i\alpha_i\right)c_\phi(A),
\]

so \(\sum_i\alpha_i<1\). This is precisely (13), and (14) follows by evaluation at \(H\). \(\square\)

Thus actual-model generators provide more than a polyhedral cone envelope: the strict ample comparison bounds the coefficients of every conic presentation by a simplex. The resulting member coefficient is explicit:

\[
\boxed{
\varepsilon=
\begin{cases}
1,&T_0=b,\\[1mm]
\min\{1,5/(8(T_0-b))\},&T_0>b.
\end{cases}}
\tag{15}
\]

Apply the actual-member construction to the terminal marking. This avoids enumerating a finite unknown atlas before obtaining a coefficient.

The number of ordinary smooth models is at most the finite lattice count

\[
\#\left(\operatorname{Conv}(0,c_1,\ldots,c_k)\cap\Lambda^*\right).
\tag{16}
\]

For an immediate coarser computable bound, take a lattice basis \(D_a\), put
\(m_a=\min(0,c_i(D_a))\), \(M_a=\max(0,c_i(D_a))\), and use
\(\prod_a(M_a-m_a+1)\). Injectivity of marked-model Chern covectors justifies the count; it is not a count of repeated markings as different underlying varieties.

Condition (12) is restrictive and is not asserted to follow from finite generation of the birational group or from a polyhedral cone of arbitrary rational covectors. The fact that each generator is the Chern covector of an actual marked smooth model is essential to the strict inequality in the proof.

## 4. A linear-algebra application with separately stated realization scope

The degree certificate has a useful automatic matrix case. Suppose

\[
V=\bigoplus_{i=1}^kV_i
\tag{17}
\]

is a rational direct sum of two-dimensional spaces. Suppose actual selfmaps induce \(G_i\) acting as the identity on \(V_j\) for \(j\ne i\), and hyperbolically on \(V_i\), with positive eigenvalues \(\lambda_i,\lambda_i^{-1}\), \(\lambda_i>1\). This section is a conditional implication about such actual geometric data. It does not assert that a strict CY3 realizing every such formal block system exists.

Normalize the eigenvectors using the decomposition of \(H\):

\[
H=\sum_i(e_{i,+}+e_{i,-}).
\]

None of these components is zero. Otherwise interiority of \(H\), followed by the appropriate normalized powers of \(G_i\), would put both signs of an eigenray in \(C\), contradicting pointedness. The limits

\[
\lambda_i^{-n}G_i^nH\longrightarrow e_{i,+},
\qquad
\lambda_i^{-n}G_i^{-n}H\longrightarrow e_{i,-}
\]

put every positive eigenray in \(C\). Conversely, a class in \(C\) with a negative eigen-coordinate would give its opposite ray by the same limit. Hence invariance and pointedness force

\[
C=\bigoplus_i\operatorname{Cone}(e_{i,+},e_{i,-}).
\tag{18}
\]

Choose an integral \(\nu\) positive on these finitely many rays. For the actual menu \(g_i^{\pm1}\), the terminal inequalities in the \(i\)-th block are

\[
\lambda_i^{-1}\nu(e_{i,-})y
\le\nu(e_{i,+})x
\le\lambda_i\nu(e_{i,-})y.
\tag{19}
\]

They force \(x,y\ge0\), and define a rational two-ray cone strictly inside that block wedge away from the origin: the defining covectors are \(\nu(G_i^{\pm1}-I)\), hence rational. Their direct sum is a rational \(2k\)-ray terminal cone \(Q\subset C\). The degree descent and finite generator histories of §1 apply, giving (8) and the finite count (7) in any rank where these actual block data occur.

The point of this calculation is a verifiable matrix pattern which forces the required cone geometry. It is not evidence that the remaining arbitrary higher-rank CY3 cases have that pattern.

## 5. Scope and inherited deformation consequence

Both certificates make a finite re-marking procedure concrete and attach a numerical actual-member bound to it. The degree version uses a terminal rational closed-movable sector and its finite flop histories; the actual-Chern version uses the finite containment (12) and the convex-hull estimate (13). Failure to verify either certificate is not a counterexample to the target selector.

Whenever either certificate covers the seed's whole smooth birational orbit, the inherited [closure theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-model-realization.md#proof-of-the-closure-theorem) makes its entire alternating deformation/birational component algebraically bounded, with at most the resulting ordinary-model bound many specified smooth deformation classes. This does not supply a finite collection of components or bounded representatives covering every strict CY3, and it does not prove that every seed admits one of the certificates.


## Sixth-batch finite regularity certificate

[maximal-null-normalizer.md](maximal-null-normalizer.md) gives a separate finite certificate for a supplied actual generating menu: enumerate the finite mod-3 image and test the Schreier generators of the congruence kernel by exact ample Chern equalities. This decides whether the supplied group is virtually regular. The test is complementary to the terminal-cone and Chern-convex-hull certificates above; passing it does not by itself prove either geometric coverage hypothesis.

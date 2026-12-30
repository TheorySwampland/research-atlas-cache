# Natural correction cycles force a finite deck group

Date: 2026-10-28, Asia/Shanghai. Status: a new necessary condition from an actual common ample polarization, with a separate source-relative topology corollary. The proof allows different rational quotients, different ramification divisors, zero or several ordinary nodes at either cap, and arbitrary smooth boundary-curve blowups. Its additional hypothesis is equality of the actual effective correction cycle with the natural ramification cycle, not merely their numerical equivalence. The inherited source link-transport and semistable-smoothing statements retain their recorded external independent-review boundary.

## 1. Statement and scope

Let
\[
\pi_i:S\longrightarrow Y_i,\qquad i\in\{-,+\},
\]
be smooth canonical double covers of smooth projective rational surfaces by the same projective K3 surface. These are the actual transported endpoint markings. Write \(\sigma_i\) for the deck involution and \(R_i\) for its reduced ramification divisor. The branch is smooth, possibly disconnected, and belongs to \(|-2K_{Y_i}|\). No equality between \(R_-\) and \(R_+\), or between their numerical classes, is assumed.

Construct the initial caps \(V_i^0\) from the split canonical bundle as in Section 2. One may first contract any collection of pairwise disjoint branch-transverse \((-1)\)-curves, and resolve the resulting ambient nodes. The empty collection is allowed. Make any finite sequence of smooth connected boundary-curve blowups on either cap. Let \(Z_i\) be the effective integral sum of its center curves on the transported \(S\), counting repetitions. Let \(E\) be the sum of the actual internal link defects. Initial normals are \(2R_i\), so actual inverse-normal matching gives
\[
D:=Z_-+Z_++E\equiv D_0:=2R_-+2R_+.
\tag{MP1}
\]
The extra hypothesis of the theorem is the stronger equality
\[
\boxed{D=D_0\quad\text{as effective divisors on the marked }S.}
\tag{MP2}
\]

**Actual-polarization theorem.** Suppose (MP2) holds and one ample rational divisor on the whole normally matched path induces the endpoint and link polarizations. Then
\[
\boxed{G=\langle\sigma_-,\sigma_+\rangle\text{ is finite},\qquad |G|\le16.}
\tag{MP3}
\]
More precisely, either the involutions coincide, or
\[
\boxed{
R_-\text{ and }R_+\text{ share no component, meet transversely, and }
R_-R_+\le8.
}
\tag{MP4}
\]
The finite-group assertion does not require the existence of a smoothing. In particular, an infinite-order product of the two deck involutions is incompatible with a common ample polarization under (MP2).

There is also a separate, smaller topology bound. If the path has a source-class semistable smoothing with smooth total space and strict smooth projective Calabi–Yau general fiber \(X_t\), then already the exact-cycle hypothesis gives
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)
\le70-|\,\rho(Y_-)-\rho(Y_+)\,|\le70.
}
\tag{MP5}
\]
This bound uses (MP2) directly; it is not obtained by substituting into the larger finite-product estimate. The companion [finite-product theorem](finite-product-ramification-topology.md) allows all effective integral representatives numerically equivalent to \(D_0\), including new support, and therefore addresses a larger class.

The new ingredient is a rational **big** class fixed by both involutions, constructed from the actual endpoint restrictions and the actual transport inequalities. It need not itself be ample or replace either endpoint polarization.

### Inputs

All inherited source files are pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [source link transport, (20)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md) supplies the effective integral link defects and actual polarized path identity.
- The [source link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md) and [source topology note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md) enter only the smoothing corollaries.
- The local cap tests extend [PO7–13](coble-common-polarization-ordering.md), and the repeated-center tests extend [RP16–18](ramification-profile-polarization-reduction.md). The argument below includes the extensions to arbitrary center curves and to zero or several nodes.
- The negative-support uniqueness lemma is [NM6–9](negative-support-normal-matching-budget.md). The initial cap topology and one-sided restriction-rank estimate are [NC3–12](canonical-double-cover-cap-topology-bound.md) and [FP6–9](finite-product-ramification-topology.md).
- Mukai, [*Lecture notes on K3 and Enriques surfaces*, Basic Observation 3.4](https://www.impan.pl/~pragacz/mukai.pdf), printed p. 4, supplies the finite-order symplectic fixed-point formula and the bound on its order.
- Artebani–Sarti–Taki, [*K3 surfaces with non-symplectic automorphisms of prime order*, Theorem 3.1](https://arxiv.org/pdf/0903.3481), printed p. 10, supplies the fixed-locus count used only in the explicit topology estimate.

No bounded-family theorem, general Zariski decomposition, prescribed MMP sequence, or nefness of \(-K_{B_i}\) is assumed.

## 2. The actual restriction cone of a cap

Suppress \(i\). Choose pairwise disjoint \((-1)\)-curves \(E_1,\ldots,E_t\subset Y\), each meeting the branch transversely at two distinct points, and let \(b:Y\to B\) contract them. Put
\[
\mathscr L=-K_B,\qquad
f:W=\mathbb P_B(\mathcal O_B\oplus\mathscr L)\longrightarrow B,
\qquad \xi=\mathcal O_W(1).
\]
The projective bundle uses the quotient convention. Its anticanonical surface is
\[
T=\{u^2=s v^2\}\in|2\xi|=|-K_W|.
\]
It has precisely \(t\) ordinary double points. Blow up these distinct ambient points by \(\beta:V^0\to W\), with exceptional planes \(Q_j\). The strict surface is the original smooth \(S\). Set \(C_j=\pi^*E_j\). These are disjoint smooth rational curves, and
\[
\boxed{
\xi|_S=R+\sum_jC_j,\qquad
Q_j|_S=C_j,\qquad
N_{S/V^0}=2R.
}
\tag{MP6}
\]
The identity follows either from \(K_Y=b^*K_B+\sum E_j\), or by resolving \(z^2=xy\). A smooth threefold point blowup has discrepancy two, which equals the multiplicity of the nodal boundary. Thus the resolved boundary remains anticanonical.

Let \(\alpha:V'\to V^0\) be an arbitrary finite sequence of smooth connected boundary-curve blowups, and let \(P'\) be the actual ample rational divisor on \(V'\). Its pushed-down class has a unique decomposition
\[
P^0\equiv
a\beta^*\xi+(f\beta)^*A_B-\sum_j\varepsilon_jQ_j.
\tag{MP7}
\]
There is no assumption that \(P^0\) is ample. Let \(\Gamma\) range over the distinct transported center curves on \(S\), and list its occurrences in chronological order. In the total-transform exceptional-divisor basis, write
\[
P'\equiv\alpha^*P^0-
\sum_\Gamma\sum_{\ell=1}^{b_\Gamma}
d_{\Gamma,\ell}\,\mathcal E_{\Gamma,\ell}^{\mathrm{tot}},
\qquad
\Lambda=\sum_\Gamma\lambda_\Gamma\Gamma,\quad
\lambda_\Gamma=\sum_{\ell=1}^{b_\Gamma}d_{\Gamma,\ell}.
\tag{MP8}
\]
Each total exceptional transform restricts to \(\Gamma\) on the final strict K3 boundary. Hence
\[
H:=P'|_S=\Xi-\Lambda,\qquad \Xi:=P^0|_S.
\tag{MP9}
\]

### 2.1 Every repeated-center coefficient is positive

Choose a general point of \(\Gamma\) outside the finitely many intersections with all other distinct center curves. The exceptional fiber created at its \(\ell\)-th blowup meets the strict boundary once. At the next occurrence of the same center its strict transform is hit once, becomes disjoint from the strict boundary, and is unaffected by all later boundary blowups. The degrees of the actual ample divisor on these final strict fibers are
\[
d_{\Gamma,\ell}-d_{\Gamma,\ell+1}>0\quad(\ell<b_\Gamma),
\qquad d_{\Gamma,b_\Gamma}>0.
\]
Thus
\[
\boxed{
d_{\Gamma,1}>\cdots>d_{\Gamma,b_\Gamma}>0,
\qquad\Lambda\ge0.
}
\tag{MP10}
\]
The use of a general point makes this argument valid even when distinct center curves intersect. Disjointness of the various ramification components is not needed here.

### 2.2 Ambient tests remain valid under all such repairs

The section \(T_\infty=\{v=0\}\simeq B\) is disjoint from the entire original boundary \(T\), and from all its nodes. It remains disjoint from every boundary center at every stage. On this section \(\xi\) is trivial and all \(Q_j\) vanish, so
\[
P'|_{T_\infty}=A_B.
\]
Consequently \(A_B\) is ample. A general projective-bundle fiber over a base point outside the images of all center curves also avoids the repairs and gives \(a>0\).

For each original node, let \(\ell_j\) be the strict transform of the projective-bundle fiber through it. Its boundary intersection is \(2-2=0\), and it is not contained in the boundary. Hence it is disjoint from \(S\) and from all subsequent centers. Locally, its direction \([z:x:y]=[1:0:0]\) is off the exceptional conic \(z^2=xy\). Therefore
\[
P'\ell_j=a-\varepsilon_j>0.
\tag{MP11}
\]

It remains to test \(\varepsilon_j\), since an arbitrary later center might equal \(C_j\). Choose a line \(\ell\) in the original plane \(Q_j\) which meets its conic \(C_j\) transversely in two general points and avoids the finite set of intersections of \(C_j\) with all other distinct center curves. Before any occurrence of the center \(C_j\), all repairs avoid this line. If \(C_j\) never occurs, its final degree is \(\varepsilon_j\). If it does occur, the first such blowup meets the line twice; its strict transform then has boundary degree zero and is disjoint from all later centers. Its actual degree is
\[
\varepsilon_j-2d_{C_j,1}>0.
\]
In either case \(\varepsilon_j>0\), by (MP10). Thus
\[
\boxed{
A_B\text{ ample},\qquad a>0,\qquad
0<\varepsilon_j<a,\qquad x_j:=a-\varepsilon_j>0.
}
\tag{MP12}
\]
For \(t=0\), the conditions involving \(\varepsilon_j,x_j\) are empty.

Restricting (MP7) and using (MP6) gives
\[
\boxed{
\Xi=aR+\sum_jx_jC_j+\mathcal B,\qquad
\mathcal B=\pi^*b^*A_B\text{ nef and big}.
}
\tag{MP13}
\]
The class \(\Xi\), every \(C_j\), and \(\mathcal B\) are invariant under the cap's own involution. In particular this useful invariant restriction cone is forced by actual ampleness even though \(P^0\) need not be ample.

## 3. An own-ramification coefficient with at most two occurrences

Let \(Q\) be a prime component of the cap's own \(R\). Choose a general point of \(Q\), avoiding all original nodes and all other distinct center curves. The projective-bundle fiber over its branch image has total boundary contact two at that point. In local coordinates, the boundary and fiber have equations
\[
S:\ y=z^2,\qquad Q:\ y=z=0,\qquad
\ell:\ y=0.
\tag{MP14}
\]
After the first blowup along \(Q\), the strict fiber has boundary contact one. After the second, it is disjoint from the boundary and avoids every later center. Thus its actual ample degree gives
\[
d_{Q,1}<a\quad(b_Q=1),\qquad
d_{Q,1}+d_{Q,2}<a\quad(b_Q\ge2).
\tag{MP15}
\]
Combining this with positivity, the case needed below is
\[
\boxed{
b_Q\le2\quad\Longrightarrow\quad 0\le\lambda_Q<a.
}
\tag{MP16}
\]
There is no claim that \(\lambda_Q<a\) if \(Q\) occurs three or more times. Shared ramification components can have four occurrences under (MP2), and will be handled separately.

## 4. Actual transport constructs one common invariant big class

Return to both endpoints. Let \(H_i=\Xi_i-\Lambda_i\) be (MP9) and write \(\lambda_i(Q)\) for the coefficient of \(Q\) in \(\Lambda_i\), using zero when it is absent. The source polarized path identity gives
\[
\boxed{
H_+-H_-=L(2R_--Z_-)-W,\qquad
L\ge0,\qquad 0\le W\le LE.
}
\tag{MP17}
\]
Here \(L\) is the sum of the actual generic link degrees and \(W\) the actual weighted effective defect. For no internal links, \(L=W=E=0\). In particular the individual initial normal term \(2LR_-\) has not been dropped.

Substituting \(H_i=\Xi_i-\Lambda_i\),
\[
\Xi_+-\Xi_-
 =2LR_--LZ_--W+\Lambda_+-\Lambda_-.
\tag{MP18}
\]
By (MP2), every term on the right is supported on the union of the two ramification divisors. Partition its distinct primes as
\[
\mathscr R_-=\operatorname{Supp}(R_-)\setminus\operatorname{Supp}(R_+),
\quad
\mathscr R_+=\operatorname{Supp}(R_+)\setminus\operatorname{Supp}(R_-),
\quad
\mathscr R_0=\operatorname{Supp}(R_-)\cap\operatorname{Supp}(R_+).
\]
Let \(f_Q\) be the coefficient of \(Q\) in the actual signed divisor on the right of (MP18). No linear independence of these prime classes is required.

For \(Q\in\mathscr R_-\), put \(z_i=z_i(Q)\), \(e=e(Q)\), \(w=w(Q)\). Exact cycle equality gives
\[
z_-+z_++e=2,\qquad 0\le w\le Le.
\]
Thus
\[
\begin{aligned}
f_Q
&=2L-Lz_--w+\lambda_+(Q)-\lambda_-(Q)\\
&\ge Lz_++\lambda_+(Q)-\lambda_-(Q)
>-a_-.
\end{aligned}
\tag{MP19}
\]
The final strict inequality is (MP16) on the minus cap: its own component occurs at most twice. Positivity of the plus-cap costs is furnished by (MP10), even though \(Q\) need not be a plus ramification component.

For \(Q\in\mathscr R_+\), the \(2LR_-\) term is absent, and similarly
\[
f_Q=-Lz_--w+\lambda_+(Q)-\lambda_-(Q)
\le\lambda_+(Q)<a_+.
\tag{MP20}
\]
This uses the own-component bound on the plus cap.

For each shared prime \(Q\in\mathscr R_0\), choose a rational \(c_Q\ge\max\{0,f_Q\}\). Define the rational class
\[
\begin{aligned}
K
&=\Xi_-+\sum_{Q\in\mathscr R_-}f_QQ
       +\sum_{Q\in\mathscr R_0}c_QQ\\
&=\Xi_+-\sum_{Q\in\mathscr R_+}f_QQ
       +\sum_{Q\in\mathscr R_0}(c_Q-f_Q)Q.
\end{aligned}
\tag{MP21}
\]
The equality is exactly (MP18). The first expression is invariant under \(\sigma_-\), since every added prime is a component of its own fixed divisor. The second is invariant under \(\sigma_+\).

Moreover (MP13), (MP19) and (MP20) show, on either side, that \(K\) is its nef and big \(\mathcal B_i\) plus an effective rational divisor. The exclusive coefficients are \(a_-+f_Q>0\) and \(a_+-f_Q>0\); all shared coefficients are positive by the choice of \(c_Q\), and all node-curve coefficients \(x_{ij}\) are positive. Therefore
\[
\boxed{
K\in\operatorname{NS}(S)_{\mathbb Q}\text{ is big},\qquad
\sigma_-^*K=K=\sigma_+^*K.
}
\tag{MP22}
\]
This construction is the step that uses the actual common polarization. Normal matching alone does not furnish the inequalities (MP19)–(MP20).

## 5. The stabilizer of this big class is finite

Here is an elementary proof sufficient for (MP22). Write \(K=\mathcal B+F\), with \(\mathcal B\) rational nef and big and \(F\) effective rational. Choose an integral ample class \(A\). For a sufficiently large integer \(m\) clearing denominators,
\[
(m\mathcal B-A)^2>0,\qquad A(m\mathcal B-A)>0.
\]
K3 Riemann–Roch implies that \(m\mathcal B-A\) is effective: its negative has negative \(A\)-degree, while its Euler characteristic is positive. Thus
\[
mK=A+F'\qquad\text{for an effective integral divisor }F'.
\tag{MP23}
\]

If \(g\in\operatorname{Aut}(S)\) fixes \(K\), then
\[
mK=g^*A+g^*F',\qquad
0<A(g^*A)\le mAK,\qquad (g^*A)^2=A^2.
\tag{MP24}
\]
These conditions allow only finitely many integral classes \(g^*A\). Indeed write \(g^*A=tA+v\), with \(Av=0\). The upper bound on \(A(g^*A)\) bounds \(t>0\), and the fixed square bounds \(-v^2\). Hodge index makes \(A^\perp\) negative definite, so this is a bounded subset of the Néron–Severi lattice.

The stabilizer of an ample class is finite on a K3 surface. A sufficiently high power embeds \(S\) projectively; since \(\operatorname{Pic}^0(S)=0\), preserving the class preserves the line bundle, so this stabilizer is a finite-type projective linear stabilizer. Its Lie algebra injects into \(H^0(S,T_S)=0\), using the K3 symplectic form and \(H^0(S,\Omega_S^1)=0\). It is therefore zero-dimensional and finite. Combining its finiteness with the finite orbit in (MP24), we obtain
\[
\boxed{\operatorname{Stab}_{\operatorname{Aut}(S)}(K)\text{ is finite}.}
\tag{MP25}
\]
This proves the finiteness in (MP3) without replacing \(K\) by an unverified common ample class.

## 6. Mixed intersection and the direct topology bound

Each \(\sigma_i\) is nonsymplectic because its quotient is rational. If \(\sigma_-\ne\sigma_+\), their product \(\tau\) is a nonidentity finite-order symplectic automorphism. Mukai's formula gives
\[
2\le n:=\operatorname{ord}(\tau)\le8,\qquad
\#\operatorname{Fix}(\tau)
=\frac{24}{n\prod_{p\mid n}(1+1/p)}\le8.
\tag{MP26}
\]
The group generated by two involutions with product of order \(n\) is dihedral of order \(2n\), giving \(|G|\le16\). The equal-involution case gives order two.

A shared ramification component would be fixed pointwise by \(\tau\), contrary to its finite fixed locus. At a point common to the two ramification divisors, the finite group simultaneously linearizes. Average a Hermitian form on its tangent representation. Each involution is then the orthogonal reflection with eigenvalues \(1,-1\), and the fixed tangent line is its \(1\)-eigenline. If the two fixed curves were tangent, the reflections would agree, the product would have identity derivative, and finite-order linearization would make \(\tau\) locally, hence globally, the identity. They therefore meet transversely. This proves (MP4), including intersection multiplicities, not just the number of intersection points.

For the topology consequence, put \(r_i=\rho(Y_i)\). With any permitted number of disjoint original nodes, the initial cap data remain
\[
b_2(V_i^0)=r_i+1,\qquad b_3(V_i^0)=0,\qquad
\operatorname{im}H^2(V_i^0)|_S=\pi_i^*H^2(Y_i),\qquad
r_i=10-\frac{R_i^2}{2}.
\tag{MP27}
\]
The point blowups restore exactly the base classes lost in the node contractions. The one-sided restriction-rank bound and the source curve/link formulas give, as in NC12 and FP9,
\[
h^{1,1}(X_t)+h^{2,1}(X_t)
\le22-|r_--r_+|+M(D)+G(D).
\tag{MP28}
\]
Here \(M\) is coefficient mass and \(G\) is coefficient-weighted normalization genus.

For either ramification divisor the fixed-locus theorem says it is two disjoint elliptic curves, or one smooth genus-\(g\) curve and \(q\) disjoint rational curves with \(g+q\le11\). In the entirely rational case there are at most ten components, by \(r_i\le20\). Hence in every case
\[
M(R_i)+G(R_i)\le12.
\]
Coefficient mass and weighted genus are additive even when the same prime belongs to both ramification divisors. Under (MP2),
\[
M(D)+G(D)
=2\bigl(M(R_-)+G(R_-)+M(R_+)+G(R_+)\bigr)
\le48.
\tag{MP29}
\]
Equations (MP28)–(MP29) prove (MP5). This direct \(70\) bound needs the exact cycle and the source smoothing hypotheses; the finite-group proof separately explains why its actual polarized realizations cannot have infinite deck product.

## 7. Cases where the exact cycle is forced, and the remaining boundary

**Negative-definite ramification support.** If the intersection matrix of the distinct primes in \(R_-\cup R_+\) is negative definite, the effective representative of \(D_0\) is unique by NM6–9. Thus the numerical matching in (MP1) automatically implies (MP2). Every actual commonly polarized path in this subclass has finite deck group and satisfies (MP4) unless its two involutions coincide.

**The same entirely rational ramification divisor.** Suppose
\[
R_-=R_+=R=\sum_{j=1}^qR_j,
\qquad R_j^2=-2,\quad R_jR_k=0\ (j\ne k).
\tag{MP30}
\]
The natural cycle \(4R\) is forced by negative-support uniqueness. Since \(R\ne0\), the shared-component conclusion forces
\[
\boxed{\sigma_-=\sigma_+.}
\tag{MP31}
\]
This strengthens the topological formulation that had permitted two quotient descriptions with the same rational ramification support: actual common ampleness now forces the deck involution itself to agree. Both initial restriction images are consequently the same \(\pi^*H^2(Y)\). All cap corrections and link defects lie in the span of the \(R_j\), so the existing exact restriction-rank argument NR24–29 applies. Conditional on the source smoothing,
\[
\boxed{h^{2,1}=11-q,\qquad h^{1,1}\le11+5q.}
\tag{MP32}
\]
For \(q=1\) these are \(h^{2,1}=10\) and \(h^{1,1}\le16\). Different allowable node configurations are still permitted; (MP31) does not assert equality of those configurations.

**Support confinement with independent classes.** If the classes of the distinct ramification primes are linearly independent in \(\operatorname{NS}(S)_{\mathbb Q}\), and every actual cap center and link defect is supported in their union, numerical matching also forces (MP2). Thus an infinite deck product in this subclass requires at least one actual correction curve outside the ramification union. Linear independence is essential to this particular deduction from support to coefficients.

**General numerical matching.** Without (MP2), an effective divisor numerically equivalent to \(D_0\) can have new components or changed coefficients. The right side of (MP18) need not be supported on the ramification union; even if it is, the exclusive count two needed for (MP16), (MP19) and (MP20) is not automatic. The present proof therefore does not establish finite order for arbitrary normally matched canonical-cap paths.

The exact-cycle condition is sufficient for the new structural restriction, not a claimed universal property of a degeneration. The result constructs neither a common polarization nor a smoothing. It leaves open how an infinite deck product and a different actual effective representative of \(D_0\) can interact under the full two-end geometry.

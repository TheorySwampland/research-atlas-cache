# A primitive Frobenius form and a reduced double-collision criterion

Date: 2026-10-28.

This note continues the [exact all-order cluster reduction](projected-power-all-order-cluster.md). It proves a new intersection theorem for the actual cross multiplier and reduces the remaining double-collision criterion to a smaller square map.

**Status.** The primitive cubic nondegeneracy theorem, its exact intersection corollary, and the reduction of the actual double-collision criterion to the smaller square operator below are proved uniformly. They use the original projected powers and the original even source lift. No finite-parameter enumeration or numerical ranks are used. Invertibility of the smaller square operator, and hence the original determinant constant, remains unproved.

All products are products in the commutative Boolean algebra

\[
T_N=\mathbb C[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2).
\]

Write \(L=\sum z_i\), let \(f\) be linear deletion, and put \(P_j=\ker f|_{(T_N)_j}\). Deletion is not a derivation of Boolean multiplication. Write

\[
\mathcal F_N(x)=[z_1\cdots z_N]x,
\qquad
\mu_N(j)=\binom Nj-\binom N{j-1}.
\]

The squarefree monomials have the standard orthonormal real inner product. All arguments extend to the bilinear complexification.

## 1. A cubic form that is generically nondegenerate

**Theorem 1.** Let \(q\ge1\), \(N=3q\), and

\[
G(w)=\pi_q\left(\left(\sum_{t=1}^{3q}w_tz_t\right)^q\right)\in P_q(T_{3q}).
\]

Then the symmetric bilinear form

\[
\boxed{\mathcal C_G(\beta,\gamma)=\mathcal F_{3q}(G\beta\gamma),
\qquad \beta,\gamma\in P_q(T_{3q})}
\tag{1}
\]

is nondegenerate for generic \(w\). Equivalently, the Hessian at \(G\) of the cubic \(x\mapsto\mathcal F_{3q}(x^3)/6\), restricted to \(P_q\), is nondegenerate for generic projected-power points \(G\).

This strengthens raw multiplication injectivity \(G:P_q\to T_{2q}\): the primitive Frobenius component of the product is already injective.

### Proof by a uniform two-cluster witness

Split the \(3q\) sites into \(C,D\) of sizes \(q,2q\), and take \(W=L_C\). The unique invariant degree-\(q\) primitive, normalized by its \(L_D^q\) coefficient, is

\[
H=\sum_{u=0}^q c_u L_C^uL_D^{q-u},\qquad c_0=1,
\]

\[
c_{u+1}=-\frac{q+u+1}{u+1}c_u,
\qquad
c_u=(-1)^u\binom{q+u}{u}.
\tag{2}
\]

This follows by applying \(f_C+f_D\). The actual projected power is

\[
G=\lambda_qH,\qquad
\lambda_q=\frac{(-1)^q q!}{(q+2)_q}\ne0.
\tag{3}
\]

For example, the \(C\)-degree-zero coefficient follows directly from the degree-\(q\) primitive projector

\[
\pi_q=\sum_{s=0}^q\frac{(-1)^sL^sf^s}{s!(q+2)_s}:
\]

only \(s=q\) contributes to that coefficient of \(\pi_q L_C^q\), and \(f_C^qL_C^q=(q!)^2\). This proves (3) without changing the actual projector.

Fix a separate primitive pair

\[
\alpha\in P_i(T_C),\qquad \beta\in P_j(T_D),
\]

and set

\[
A=q-2i,\qquad B=2q-2j,\qquad t=q-i-j.
\]

The pair contributes to global \(P_q\) exactly when

\[
0\le t\le\min(A,B).
\tag{4}
\]

Its global primitive lift is

\[
K(\alpha,\beta)=\sum_{v=0}^t d_v L_C^vL_D^{t-v}\alpha\beta,
\quad d_0=1,
\]

\[
d_{v+1}=-\frac{(t-v)(B-t+v+1)}{(v+1)(A-v)}d_v.
\tag{5}
\]

All displayed factors in the admissible recurrence are positive. Thus \((-1)^v d_v>0\). The [two-string primitive decomposition](projected-power-two-cluster.md), equivalently the recurrence together with a primitive-dimension count, gives the direct sum of these lifted pair spaces as all of \(P_q(T_{3q})\).

The form (1) is invariant under \(S_C\times S_D\). Distinct pairs \((i,j)\) are distinct irreducible types under this group and are orthogonal for (1). It remains to prove its scalar on each pair type is nonzero.

Take \(\alpha',\beta'\) in the same primitive spaces. In

\[
\mathcal F_{3q}\bigl(HK(\alpha,\beta)K(\alpha',\beta')\bigr),
\]

the total \(C\)-raising exponent must be \(A=q-2i\). The total \(D\)-raising exponent is then automatically \(B\), since \(q+2t=A+B\). Consequently the scalar coefficient before the two primitive Frobenius pairings is

\[
\boxed{s_{i,j}=\sum_{\substack{0\le u\le q,\ 0\le v,w\le t\\u+v+w=A}}
c_ud_vd_w.}
\tag{6}
\]

Every summand has the same sign \((-1)^A\). There is at least one summand: choose \(u=A\), \(v=w=0\), which is admissible because \(0\le A\le q\). Hence \(s_{i,j}\ne0\).

For a primitive \(\alpha\) of degree \(i\) on \(q\) sites, Boolean complementation satisfies

\[
\star_C\alpha=\frac{(-1)^i}{A!}L_C^A\alpha,
\]

and therefore

\[
\mathcal F_q(L_C^A\alpha\alpha')=(-1)^i A!\langle\alpha,\alpha'\rangle.
\tag{7}
\]

The analogous formula on \(D\) has scalar \((-1)^j B!\). Thus the restriction of (1) to this pair type is precisely

\[
\lambda_qs_{i,j}(-1)^{i+j}A!B!
\langle\alpha,\alpha'\rangle\langle\beta,\beta'\rangle,
\tag{8}
\]

which is nondegenerate. Every pair type is nondegenerate, proving the theorem at this witness. The determinant of (1) is polynomial in \(w\), so its nonvanishing defines a nonempty Zariski-open set. This open set intersects the locus where all weights are distinct and nonzero. No assertion is made that (1) is nondegenerate at every distinct-weight point. \(\square\)

The form is not claimed positive definite: at the witness its primitive pair blocks may have different signs. The proof uses noncancellation separately within each block.

## 2. An exact intersection theorem and canonical splitting

Set

\[
V=P_q(T_{3q}),\qquad Q=(T_{3q})_{2q+1}.
\]

Linear deletion is self-adjoint for the Frobenius pairing:

\[
\mathcal F_{3q}((fx)y)=\mathcal F_{3q}(x(fy))
\tag{9}
\]

whenever the homogeneous degrees permit the pairing. This can be checked separately at each Boolean variable; it does not use a derivation rule.

Consequently \(fQ\) is the Frobenius annihilator of \(V=\ker f|_{T_q}\) in \(T_{2q}\). To see equality, not only containment, \(f:Q\to T_{2q}\) is injective by the Lefschetz strings and

\[
\dim fQ=\binom{3q}{q-1}
=\dim T_{2q}-\dim V.
\]

Theorem 1 therefore proves the exact generic intersection statement

\[
\boxed{G V\cap fQ=0,\qquad
(T_{3q})_{2q}=GV\oplus fQ.}
\tag{10}
\]

This is a new intersection theorem for the actual multiplier \(G\), independent of the still-open intersection with the old even image.

On the nondegeneracy open set, define \(P_G:T_{2q}\to V\) by

\[
\mathcal C_G(P_Gx,\gamma)=\mathcal F_{3q}(x\gamma)
\quad\text{for all }\gamma\in V.
\tag{11}
\]

Then \(P_G(G\beta)=\beta\) and \(\ker P_G=fQ\). There is a unique linear \(R_G:T_{2q}\to Q\) such that

\[
\boxed{x=G P_Gx+f R_Gx.}
\tag{12}
\]

Both maps are rational in the weights, with denominator controlled by the independently nonzero determinant of \(\mathcal C_G\). They do not assume any rank property of the critical even or odd block.

These maps can be written with fixed elementary operations. If

\[
\mathsf B_G:V\to V,\qquad
\mathsf B_G\beta=\pi_q\star(G\beta),
\]

then \(P_Gx=\mathsf B_G^{-1}\pi_q\star x\). The inverse of \(f:Q\to fQ\) used in \(R_G\) is fixed and explicit: on a B-primitive string of index \(\ell\le q-1\),

\[
f\bigl(L^{2q+1-\ell}\gamma_\ell\bigr)
=(2q+1-\ell)(q-\ell)L^{2q-\ell}\gamma_\ell.
\tag{13}
\]

The scalar is never zero in the indicated range.

## 3. Preserve the actual double-collision even block

Now return to the critical projected-power problem with \(p=q+1\). The colliding pair is \(A=\{1,2\}\), and \(|B|=3q\). Put \(L_A=z_1+z_2\), give both A sites weight zero, and put \(W=\sum_{t\in B}w_tz_t\).

The [actual double-collision calculation](projected-power-all-order-cluster.md) gives the collision multiplier in the form

\[
h^{(0)}=H-\frac{L_A}{2}fH+\frac{L_A^2}{4}f^2H,
\qquad
H=S_{2,p}(W^p),
\]

\[
S_{2,p}=\sum_{r=0}^{p}\frac{(-1)^rL_B^rf_B^r}{r!(p+1)_r}.
\tag{14}
\]

Here \(f=f_B\). No replacement of the projection is made. The source is

\[
E=\ker f^3|_{(T_B)_{q+1}},\qquad
K_2\phi=\phi-\frac{L_A}{2}f\phi+\frac{L_A^2}{4}f^2\phi.
\]

Writing \(M_+\phi=a_0+L_Aa_1+L_A^2a_2\), the exact three coefficients are

\[
a_0=H\phi,
\]

\[
a_1=-\frac12\bigl(Hf\phi+(fH)\phi\bigr),
\]

\[
\boxed{a_2=\frac14\bigl(Hf^2\phi+(fH)(f\phi)+(f^2H)\phi\bigr).}
\tag{15}
\]

Their respective degrees are \(2q+2,2q+1,2q\). The odd collision block is

\[
D=M_-:V\to Q,\qquad D\beta=H\beta.
\tag{16}
\]

Splitting the two A weights as \(\varepsilon,-\varepsilon\) gives the actual first odd-to-even coefficient \(-pL_A^2G\beta\), where \(G=\pi_q^B(W^q)\) is exactly the multiplier in Theorem 1. Rescaling this coefficient by its nonzero scalar does not change its kernel or quotient-isomorphism question. Define the corresponding quotient map as

\[
N:\ker D\longrightarrow\operatorname{coker}M_+,
\qquad \beta\longmapsto[(0,0,G\beta)].
\tag{17}
\]

No surjectivity of \(D\) or injectivity of \(M_+\) is assumed in this definition.

## 4. A smaller explicit square obstruction

Use the independent splitting (12) on the bottom row of (15). Define

\[
\boxed{
\mathcal T_H:E\longrightarrow (T_B)_{2q+2}\oplus Q\oplus Q\oplus Q,
\qquad
\mathcal T_H(\phi)=
\bigl(a_0,a_1,R_Ga_2,H P_Ga_2\bigr).
}
\tag{18}
\]

This is a square map. With binomial coefficients outside their range interpreted as zero,

\[
\dim E=\binom{3q}{q+1}-\binom{3q}{q-2}
=\binom{3q}{q-2}+3\binom{3q}{q-1}.
\tag{19}
\]

The first equality follows from the primitive-string range (equivalently, \(f^3\) is surjective onto degree \(q-2\)); the second is the elementary identity

\[
\binom{3q}{q+1}=3\binom{3q}{q-1}+2\binom{3q}{q-2}.
\]

It is valid also at \(q=1\) using the indicated zero convention.

**Theorem 2.** On the generic nondegeneracy open set of Theorem 1, there are exact sequences

\[
\boxed{0\longrightarrow\ker M_+\longrightarrow\ker\mathcal T_H
\xrightarrow{\ \phi\mapsto P_Ga_2\ }\ker N\longrightarrow0,}
\tag{20}
\]

\[
\boxed{0\longrightarrow\operatorname{coker}N\longrightarrow
\operatorname{coker}\mathcal T_H\longrightarrow\operatorname{coker}D
\longrightarrow0.}
\tag{21}
\]

In particular the three original double-collision requirements

\[
M_+\text{ injective},\qquad
D\text{ surjective},\qquad
N\text{ an isomorphism}
\]

are equivalent to the single condition that \(\mathcal T_H\) is invertible.

**Proof.** If \(\phi\in\ker\mathcal T_H\), then \(a_0=a_1=0\), and (12) implies

\[
a_2=G\beta,\qquad \beta=P_Ga_2,\qquad D\beta=0.
\]

Thus \(M_+\phi=(0,0,G\beta)\), so \(\beta\in\ker N\). Its kernel in this construction is exactly \(\ker M_+\). Conversely, every \(\beta\in\ker N\) has a preimage \(\phi\) with \(M_+\phi=(0,0,G\beta)\), and that \(\phi\) lies in \(\ker\mathcal T_H\). This proves (20).

For a simultaneous kernel/cokernel argument, consider the square augmented map

\[
\mathcal A:E\oplus V\longrightarrow F_+\oplus Q,
\qquad
\mathcal A(\phi,\beta)=
\bigl(M_+\phi-(0,0,G\beta),D\beta\bigr),
\]

\[
F_+=(T_B)_{2q+2}\oplus Q\oplus(T_B)_{2q}.
\tag{22}
\]

Decompose its bottom even target using (12). The V-coordinate of its first component is \(P_Ga_2-\beta\). Eliminate \(\beta\) by this coordinate. The remaining map is exactly (18), while the eliminated part is an identity map on \(V\). Hence \(\mathcal A\) is equivalent, by invertible source and target operations, to \(\mathrm{id}_V\oplus\mathcal T_H\).

The projection of \(\operatorname{coker}\mathcal A\) to \(Q/\operatorname{im}D\) is surjective. Its kernel is

\[
F_+/\bigl(\operatorname{im}M_++(0,0,G\ker D)\bigr)
=\operatorname{coker}N.
\]

This proves (21). If \(\mathcal T_H\) is invertible, (20) gives injectivity of \(M_+\) and \(N\), and (21) gives surjectivity of \(D\) and \(N\). The converse follows from the same exact sequences. \(\square\)

The square map \(\mathcal T_H\) has eliminated the entire odd primitive source \(V\). It has dimension smaller than the original full matrix by \(\dim V=\mu_{3q}(q)\). Its coefficients use a single inverse with a separately proved nonzero generic determinant, namely the primitive cubic form (1).

There is also an exact defect identity, without assuming any of the three desired rank properties:

\[
\boxed{\dim\ker\mathcal T_H
=\dim\ker M_++\dim\ker N
=\dim\operatorname{coker}D+\dim\operatorname{coker}N.}
\tag{23}
\]

Together with the [inherited double-collision determinant criterion](projected-power-all-order-cluster.md), (18) is a necessary and sufficient new reduced test for the nonvanishing of the original constant \(c_p\).

## 5. What this proves, and the remaining obstruction

The new unconditional rank statement is the full rank of the primitive cubic form (1) at a uniform two-cluster projected-power witness. It proves the generic actual intersection theorem (10), not merely raw multiplication injectivity. The smaller square operator (18) and the defect identity (23) then isolate the remaining old-image obstruction without assuming diagonal maximal ranks.

It is not valid to replace the old even image by \(fQ\), or to infer that its bottom coefficient lies in \(fQ\) whenever its first two coefficients vanish. Equation (15) contains Boolean products, and deletion cannot be distributed over them as a derivation. Such a replacement would improperly turn (10) into a proof of the desired old-image transversality.

No proof of generic invertibility of (18) is supplied here. Consequently this note proves neither the full critical double-collision rank nor \(c_p\ne0\). The reduction is exact at all weights in the independently established open set and uses no truncation of a Schur-complement series.

## 6. General primitive Frobenius forms of projected-power powers

The same sign argument has a useful broader scope. This statement is independent of any ambient strong Lefschetz claim.

**Theorem 3.** Let \(a,k\ge1\), \(N\ge2a\), and suppose

\[
N-ka=2r\ge0.
\]

Set \(g=\pi_a(W^a)\in P_a(T_N)\). Then the symmetric form

\[
\boxed{(x,y)\longmapsto\mathcal F_N(g^kxy)
\quad\text{on }P_r(T_N)}
\tag{24}
\]

is generically nondegenerate in the weights of \(W\).

**Proof.** Use two clusters \(C,D\) of sizes \(a,N-a\) and \(W=L_C\). Put \(M=N-2a+1\ge1\). The normalized invariant primitive and actual nonzero scalar are

\[
h=\sum_{u=0}^a(-1)^u\binom{M+u-1}{u}L_C^uL_D^{a-u},
\qquad
g=\frac{(-1)^aa!}{(M+1)_a}h.
\tag{25}
\]

The recurrence verifying primitivity is the same as (2), with numerator \(M+u\) in place of \(q+u+1\). The scalar follows from the C-degree-zero coefficient of the actual projector as in (3).

For every \(0\le u\le a\), the formal coefficient of \(L_C^uL_D^{ka-u}\) in \(h^k\) is

\[
(-1)^u\binom{kM+u-1}{u}.
\tag{26}
\]

Indeed the first \(a+1\) coefficients of the generating series are those of \((1+x)^{-M}\); taking the kth power gives \((1+x)^{-kM}\) in that prefix. Terms whose B degree is too large are zero in the Boolean algebra, but this will not affect the witness term below.

On a separate primitive pair of degrees \((i,j)\), put

\[
A=a-2i,\quad B=N-a-2j,\quad t=r-i-j.
\]

The source exists when \(0\le t\le\min(A,B)\). Its primitive lift has alternating coefficients \(d_v\) given by (5) with these \(A,B,t\). In the pairing of two such lifts with \(h^k\), the total C-raising index is \(A\). Every term therefore has sign \((-1)^A\). A nonzero term is obtained by choosing C-raising index \(u=A\) in \(h^k\) and index zero in both source lifts. Here \(0\le A\le a\), and the B degree of this term of \(h^k\) is permitted because

\[
ka-A\le N-a
\quad\Longleftrightarrow\quad i\le r,
\]

which holds for every admissible source pair. After multiplying the two source lifts, the B-raising exponent is exactly \(B\), since \(ka+2t=A+B\).

Thus the scalar coefficient on each separate primitive pair is nonzero. The primitive Frobenius factors are nondegenerate by (7), and different pair types are orthogonal. This proves (24) at the uniform witness, hence generically. \(\square\)

In particular, in the original critical ambient dimension \(N=3p-1\), take \(a=p-1\), \(k=1\), \(r=p\). Then

\[
\mathcal F_{3p-1}\bigl(\pi_{p-1}(W^{p-1})xy\bigr),
\qquad x,y\in P_p(T_{3p-1}),
\tag{27}
\]

is generically nondegenerate. This supplies a canonical nondegenerate auxiliary form on the original source space. It does not identify the original degree-p multiplier with the degree-\((p-1)\) multiplier in (27), and therefore does not by itself prove the original projected-power determinant nonzero.


## Ninth-batch follow-up

The [balanced-form theorem](projected-power-balanced-frobenius.md) extends (24) to every balanced $L^cg^k$ multiplier, with the exact universal zero case, signatures and canonical target decompositions. For the first power, every nonzero real primitive multiplier gives a trace-free indefinite form.

The [further collision reduction](projected-power-collision-reduction.md) proves the actual same-weight intersection $L^2J P_{q-1}\cap GP_q=0$ with joint injectivity. It uses coherent translation to prove injection of $R_Ga_2$ on the entire lowest even source $L^2P_{q-1}$, then exactly eliminates that source. The smaller square $\mathcal S_H$ has source $P_{q+1}\oplus LP_q$ and dimension $2[\binom{3q}{q-2}+\binom{3q}{q-1}]$. All source corrections are retained. Its generic invertibility, equivalent to the original determinant target under the inherited criterion, remains open.

# An actual cluster coefficient and coherent weight translation

Date: 2026-10-28.

This note continues the [all-order cluster calculation](projected-power-all-order-cluster.md) and the [primitive Frobenius reduction](projected-power-primitive-frobenius.md). It proves ambient rank statements for the actual cluster coefficient, records its exact same-weight relations, and describes the L-divisible branch of the original critical annihilator.

**Status.** The ambient strong Lefschetz theorem for the actual cluster coefficient, the coherent weight-raising identities, the corresponding theorem for its second Boolean lowering, and the exact one-dimensional kernel of multiplication by \(Lh\) in the original critical dimension are established below. The generic invertibility of the smaller double-collision operator \(\mathcal T_H\) remains open. The old even image is never replaced by \(fQ\), and \(H,G,J\) always come from the same weights.

Throughout, \(T_N=\mathbb C[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2)\), \(L=\sum z_i\), \(f\) is linear Boolean deletion, and \(P_j=\ker f|_{(T_N)_j}\). In particular \(f\) is not a derivation of Boolean products. Primitive projection is the actual orthogonal projection for the squarefree-monomial inner product.

## 1. The actual constant coefficient of a nonempty cluster is strong Lefschetz

Fix \(p\ge2\), let the total number of sites be \(3p-1\), and give a cluster \(A\), of size \(a\ge1\), weight zero. Put

\[
n=|B|=3p-1-a,\qquad W=\sum_{i\in B}w_i z_i,
\]

\[
H=S_{a,p}(W^p),\qquad
S_{a,p}=\sum_{j=0}^p\frac{(-1)^jL_B^jf_B^j}{j!(p+1)_j}.
\tag{1}
\]

Thus \(H\) is exactly the A-degree-zero coefficient of \(\pi_p^{A\sqcup B}(W^p)\). It is not being replaced by a B-primitive power.

**Theorem 1.** If \(1\le a\le2p-1\), so \(n\ge p\), then for generic B weights every multiplication map

\[
\boxed{H^k:(T_B)_r\longrightarrow(T_B)_{r+kp}}
\tag{2}
\]

has maximal rank, simultaneously for all \(k\ge1\) and all degrees. For \(n<p\), every indicated target is zero and the rank statement is vacuous.

### One witness for all powers and degrees

Inside B, take a cluster \(C\) of size \(p\), with weight one, and let the other \(n-p\) sites, denoted D, have weight zero. In the full ambient algebra the two weight clusters have sizes \(p,2p-1\). The actual invariant primitive is

\[
\pi_p(L_C^p)=\lambda_p\sum_{u=0}^p
(-1)^u h_u(1^p)L_C^uL_{A\sqcup D}^{p-u},
\qquad
\lambda_p=\frac{(-1)^pp!}{(p+1)_p}\ne0.
\tag{3}
\]

Here \(h_u(1^m)=\binom{m+u-1}{u}\), with \(h_u=0\) for \(u<0\). The primitive recurrence is

\[
c_{u+1}=-\frac{p+u}{u+1}c_u,\qquad c_0=1;
\]

the scalar follows by taking C-degree zero in the actual projector. Extracting A-degree zero gives the exact witness

\[
\boxed{H=\lambda_p\sum_{u=0}^p(-1)^uh_u(1^p)L_C^uL_D^{p-u}.}
\tag{4}
\]

Terms whose D degree exceeds \(|D|\) vanish in the Boolean algebra. No different multiplier is introduced.

Since \(L_C^{p+1}=0\), the coefficient prefix relevant to every multiplication block of \(H^k\) is

\[
[L_C^uL_D^{kp-u}]H^k
=\lambda_p^k(-1)^uh_u(1^{kp}),\qquad0\le u\le p.
\tag{5}
\]

This follows from the generating series \((1+x)^{-p}\), raised to the kth power. If the final D degree is allowed, none of its intermediate nonnegative D degrees exceeds the final degree, so Boolean truncation does not invalidate the coefficient.

### A positive minor in every injection-range block

It suffices to prove injectivity when \(2r+kp\le n\); Frobenius duality gives surjectivity in the opposite range. Fix a separate primitive pair of degrees \((i,j)\), with string lengths

\[
A_0=p-2i,\qquad B_0=n-p-2j,\qquad t=r-i-j.
\]

The source is nonzero only if \(t\ge0\). In the injection range,

\[
t\le r-j\le\frac{n-p}{2}-j\le B_0,
\]

so its C-raising positions are \(0,1,\ldots,u\), where \(u=\min(A_0,t)\). Set

\[
d=\max(0,kp+t-B_0),\qquad\ell=u+1.
\]

The target contains the \(\ell\) consecutive positions \(d,d+1,\ldots,d+u\). Indeed \(kp+2t\le A_0+B_0\), so when \(d>0\),

\[
d+u\le kp+t-B_0+t\le A_0;
\]

also \(u\le t\le B_0\) gives \(d+u\le kp+t\). If \(d=0\) both bounds are immediate.

Using (5), removing nonzero global scalars and row/column signs, the selected minor is

\[
\det\bigl[h_{d+s-t}(1^{kp})\bigr]_{s,t=0}^{\ell-1}
=s_{(d^\ell)}(1^{kp}).
\tag{6}
\]

The identity is the rectangular Jacobi–Trudi determinant. When \(d=0\) the determinant is one. When \(d>0\), it is strictly positive if \(\ell\le kp\), since the rectangular shape then has a semistandard filling using \(kp\) symbols.

For \(k=1\),

\[
r\le\left\lfloor\frac{2p-1-a}{2}\right\rfloor\le p-1,
\qquad \ell\le r+1\le p.
\]

For \(k\ge2\), \(\ell\le A_0+1\le p+1\le kp\). Thus every separate primitive block is injective. Their images remain in independent tensor-string summands, proving injection of (2). Duality proves the remaining surjections. One and the same witness works for every relevant power and degree; only finitely many have nonzero targets. The simultaneous generic statement follows. \(\square\)

For the actual double collision, \(a=2\), so the k=1 injection range is the stronger \(r\le p-2\). In particular, with \(q=p-1\),

\[
H:T_{q-1}\to T_{2q}\text{ is injective},\quad
H:T_q\to T_{2q+1}\text{ is surjective},\quad
H:T_{q+1}\to T_{2q+2}\text{ is surjective}.
\tag{7}
\]

These are full ambient maps. Their restrictions to \(P_q\) and \(\ker f^3\), which enter \(\mathcal T_H\), are not asserted to have maximal rank.

## 2. The same-weight relation between H, G and J

Now take \(a=2\), \(n=3q\), \(p=q+1\). On the weight variables define

\[
\mathscr D=\sum_{i=1}^{3q}\partial_{w_i},\qquad
\mathscr R=\sum_{i=1}^{3q}w_i-\sum_{i=1}^{3q}w_i^2\partial_{w_i}.
\tag{8}
\]

These act on the weight coefficients of Boolean-algebra-valued polynomials. For a multi-affine polynomial \(v(w)\), \(\mathscr Rv\) is the evaluation at w of Boolean multiplication by \(L\) on its coefficient vector. In particular it remains multi-affine; no ordinary derivation rule for Boolean deletion is invoked.

Let

\[
U=\pi_{q+1}^B(W^{q+1}),\quad
G=\pi_q^B(W^q),\quad
J=\pi_{q-1}^B(W^{q-1}).
\tag{9}
\]

At \(q=1\), interpret \(U=0\), since the corresponding B-primitive space is zero. All three use exactly the same weights as H.

For every allowed primitive degree j and t, orthogonality and evaluation give

\[
\boxed{\pi_j f^t W^{j+t}=\frac{(j+t)!}{j!}\mathscr R^t\bigl(\pi_jW^j\bigr).}
\tag{10}
\]

Indeed pairing the left side with \(v\in P_j\) gives \((j+t)!(L^tv)(w)\), while pairing the right side gives the same expression by the definition of \(\mathscr R\).

The three B-Lefschetz components surviving the filter \(S_{2,p}\) give

\[
\boxed{
H=U+\frac{2(q+1)}{q(q+2)}L\mathscr RG
+\frac{q}{(q+2)^2(q+3)}L^2\mathscr R^2J.
}
\tag{11}
\]

For completeness, the degree-\(q\) primitive coefficient of \(W^{q+1}\) is \((q+1)\mathscr RG/q\), since \(f(LP_q)=qP_q\). The degree-\((q-1)\) coefficient is \(q\mathscr R^2J/[2(q+2)]\), since

\[
f^2(L^2J)=2(q+1)(q+2)J.
\]

Multiplying these two coefficients by the filter eigenvalues \(2/(q+2)\) and \(2/[(q+2)(q+3)]\), respectively, proves (11).

It follows in particular that

\[
\boxed{f^2H=\frac{2q(q+1)}{(q+2)(q+3)}\mathscr R^2J.}
\tag{12}
\]

The identity \(\mathscr D\pi_jW^j=0\) expresses translation invariance of the actual primitive projected power. On multi-affine weight polynomials,

\[
[\mathscr D,\mathscr R]=3q-2\deg_w.
\]

Therefore translating all B weights by the same scalar t leaves \(G,J,U\) fixed, while

\[
\mathscr RG(w+t)=\mathscr RG(w)+qtG,
\]

\[
\mathscr R^2J(w+t)=\mathscr R^2J(w)
+2(q+1)t\mathscr RJ+(q+1)(q+2)t^2J.
\tag{13}
\]

Thus the exact same-weight family is

\[
\boxed{
H(w+t)=H(w)
+t\left[\frac{2(q+1)}{q+2}LG+
\frac{2q(q+1)}{(q+2)^2(q+3)}L^2\mathscr RJ\right]
+\frac{q(q+1)}{(q+2)(q+3)}t^2L^2J.
}
\tag{14}
\]

In the smaller operator \(\mathcal T_H\), the previously proved maps \(P_G,R_G\) are consequently constant along this entire translation family, since G itself is unchanged. The first three rows of \(\mathcal T_H\) have degree at most two in t and its last row has degree at most four. This is an exact polynomial statement, not a claim that a Schur complement terminates at any fixed order.

### The actual second lowering is also strong Lefschetz

For \(q\ge2\), the leading translation coefficient in (12) is

\[
f^2H(w+t)=\frac{2q(q+1)^2}{q+3}t^2J+O(t).
\tag{15}
\]

The [strong Lefschetz theorem](projected-power-strong-lefschetz.md) applies to the actual \(J=\pi_{q-1}(W^{q-1})\) in dimension \(3q\). Choose base weights for which all relevant J-power minors are nonzero. Every such minor for \((f^2H(w+t))^k\) has as its leading coefficient the corresponding nonzero minor for J^k, multiplied by a nonzero scalar. Hence it is not the zero polynomial in t. There are finitely many relevant maps, so all are simultaneously maximal rank for generic t and consequently for generic full weights.

Thus every \((f^2H)^k:T_r\to T_{r+k(q-1)}\) has generic maximal rank. The same leading-coefficient argument imports the [primitive Frobenius nondegeneracy theorem](projected-power-primitive-frobenius.md) for J powers into every permitted primitive Frobenius form of \((f^2H)^k\). At \(q=1\), \(f^2H\) is a scalar with a nonzero quadratic leading translation coefficient, and all these claims reduce to generic multiplication by a nonzero scalar.

The argument keeps G and J fixed along translation. It does not vary H independently or vary the inverse primitive Frobenius form independently.

## 3. An exact one-dimensional kernel in the original critical ambient algebra

Return to \(N=3p-1\), and put

\[
h=\pi_p(W^p)\in P_p(T_N),\qquad
d=\dim(T_N)_{p-1}=\binom{3p-1}{p-1}.
\]

**Theorem 2.** For generic weights,

\[
\boxed{\ker\bigl(Lh:(T_N)_{p-1}\to(T_N)_{2p}\bigr)
=\mathbb C L^{p-1}.}
\tag{16}
\]

In particular this square ambient map has rank exactly \(d-1\). The kernel vector is independent of the weights.

**Proof.** Apply the [forced-kernel theorem](projected-power-forced-kernel.md) with

\[
N=3p-1,\qquad a=p,\qquad c=1,\qquad r=p-1.
\]

Its parameters are \(M=N-2a+1=p\) and \(\alpha=M-c=p-1\), while

\[
2r+a+c=3p-1=N.
\]

The theorem therefore identifies the generic kernel as
\(L^{\alpha}T_{r-\alpha}=\mathbb C L^{p-1}\). The kernel vector is also directly forced for every primitive h: its Lefschetz string has length \(p-1\), so \(L^ph=0\). This proves (16), including the claimed exact rank. \(\square\)

This theorem concerns the ambient complement map, not the original restriction \(h:P_p\to T_{2p}\). In the orthogonal decomposition \(T_p=P_p\oplus LT_{p-1}\), it says that the restriction of h to the second summand has precisely the fixed kernel line \(\mathbb C L^p\). It does not determine the intersection of \(\ker h\) with the first summand.

### Fixed image and every L-divisible branch

Let \(\mathcal F\) be the top Boolean coefficient in \(T_{3p-1}\). The matrix in (16), under Frobenius duality, represents the symmetric form

\[
\mathcal B_h(u,v)=\mathcal F(Lhuv),\qquad u,v\in T_{p-1}.
\tag{17}
\]

Its generic radical is exactly \(\mathbb C L^{p-1}\). Consequently its image is the fixed hyperplane

\[
\boxed{\operatorname{im}(Lh)=\mathcal H_0
:=\{x\in T_{2p}:\mathcal F(xL^{p-1})=0\}.}
\tag{18}
\]

This hyperplane is independent of W. Equivalently, \(\mathcal B_h\) induces a nondegenerate symmetric bilinear form on the fixed quotient \(T_{p-1}/\mathbb C L^{p-1}\).

For each \(1\le j\le p-1\), ordinary Lefschetz injectivity gives an embedding

\[
L^{j-1}:T_{p-j}\hookrightarrow T_{p-1}.
\]

Composing this embedding with (16), and observing that \(L^{j-1}L^{p-j}=L^{p-1}\), proves simultaneously

\[
\boxed{\ker\bigl(hL^j:T_{p-j}\to T_{2p}\bigr)=\mathbb C L^{p-j},
\qquad
\operatorname{rank}(hL^j)=\binom{3p-1}{p-j}-1.}
\tag{19}
\]

These statements hold on the same generic open set as (16); no new independent choice of weights is required.

### The exact primitive projection of the ambient annihilator

Let \(\operatorname{Ann}_p(h)=\ker(h:T_p\to T_{2p})\). The [ambient strong Lefschetz theorem](projected-power-strong-lefschetz.md) gives \(\dim\operatorname{Ann}_p(h)=d\). Theorem 2 gives

\[
\operatorname{Ann}_p(h)\cap LT_{p-1}=\mathbb C L^p.
\tag{20}
\]

For primitive \(h,k\in P_p\), the primitive Frobenius identity is

\[
\mathcal F(L^{p-1}hk)=(-1)^p(p-1)!\langle h,k\rangle,
\tag{21}
\]

where the monomial inner product is bilinearly complexified. If \(x=k+Lu\in\operatorname{Ann}_p(h)\), then multiplying by \(L^{p-1}\) and using \(L^ph=0\) gives \(\langle h,k\rangle=0\). The kernel of \(\pi_p\) on this annihilator is the line (20), so its image has dimension \(d-1\). It is therefore exactly \(h^\perp\subset P_p\), and there is a short exact sequence

\[
\boxed{0\longrightarrow\mathbb C L^p\longrightarrow
\operatorname{Ann}_p(h)\xrightarrow{\ \pi_p\ }h^\perp\longrightarrow0.}
\tag{22}
\]

This determines both the L-divisible branch and the image of the ambient kernel under the actual primitive projector.

More explicitly, (18) and (21) give a unique linear map

\[
\Theta_h:h^\perp\longrightarrow T_{p-1}/\mathbb C L^{p-1},
\qquad Lh\,\Theta_h(k)=hk.
\tag{23}
\]

The ambient annihilator is the inverse image, under
\(P_p\oplus LT_{p-1}\to P_p\oplus L(T_{p-1}/\mathbb C L^{p-1})\), of the graph \(k\mapsto-L\Theta_h(k)\). Its intersection with \(P_p\) is precisely \(\ker\Theta_h\). Thus the remaining original determinant question is equivalent to invertibility of this slope map between two \((d-1)\)-dimensional spaces. Its definition uses the proved nondegenerate reduced form (17), not an unproved inverse of the original critical map.

Equation (23) is an exact structural description; no proof of its invertibility is inferred from this change of coordinates.

## 4. Boundary of the two-cluster method for the odd block

Theorem 1 does not imply surjectivity of \(M_-=H|_{P_{p-1}(T_B)}\). At the witness (4), each separate primitive type contributes to the source primitive space with multiplicity at most one, whereas the target \(T_{2p-1}\), dual to \(T_{p-2}\), can have larger multiplicity. In particular, for \(p\ge3\), its invariant type has dimension \(p-1\), while the source invariant type has dimension one. The odd block therefore has cokernel dimension at least \(p-2\) at this witness.

More precisely, let \(q=p-1\), \(|C|=q+1\), \(|D|=2q-1\). For a source primitive pair \((i,j)\), set \(t=q-i-j\). Multiplication by H has alternating-sign coefficients on both the invariant multiplier and source lift. Hence the product is nonzero exactly when the string can accommodate it:

\[
q+1+t\le A_0+B_0=q+2t,
\quad\text{equivalently }t\ge1.
\]

Thus at this witness

\[
\boxed{\ker M_-=
\bigoplus_{i+j=q}P_i(T_C)\otimes P_j(T_D),}
\tag{24}
\]

and its rank is

\[
\mu_{3q}(q)-\sum_{i+j=q}\mu_{q+1}(i)\mu_{2q-1}(j),
\tag{25}
\]

where only admissible primitive degrees are included. This is a uniform symbolic formula, not a finite enumeration. It identifies the exact special-witness loss; generic lifting of that loss is still required.

## 5. Remaining work on the smaller operator

The new results provide full ambient ranks for the actual H and \(f^2H\), an exact same-weight translation family with fixed \(P_G,R_G\), and the one-dimensional complementary kernel (16). They do not supply the missing transversality of the critical primitive restrictions.

In particular, although the top row \(H:T_{q+1}\to T_{2q+2}\) is generically surjective in the full ambient space, its restriction to \(E=\ker f^3\) remains a separate condition. A dimension estimate alone gives no positive surjectivity conclusion, because \(\operatorname{codim}_{T_{q+1}}E=\dim T_{2q+2}\). No independent choices of H, G, or the primitive Frobenius inverse are used to bypass this issue.

The exact leading translation term of H is a scalar multiple of \(L^2J\); leading terms of \(\mathcal T_H\) may therefore be singular. A determinant conclusion would require controlling the resulting coupled lower coefficients, including their actual elimination terms. No such conclusion is claimed here.

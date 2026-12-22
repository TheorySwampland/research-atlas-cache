# Actual adjunction and the complete physical top return

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 8. The read-only source remains pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note continues [the complete physical Casimir reduction](complete-physical-casimir.md). It uses the actual invariant bilinear form to impose a constraint stronger than the reflection identities alone. The resulting cross traces are symmetric, even though the individual Casimir coordinates need not commute with reflection.

The second result factors the entire grade-\(2h\) physical square through the original opposite charged top. One of its two maps is then an explicit positive neutral singular return through weight \(2h-1\), plus its retained vacuum term. The other keeps the original intermediate neutral reflection. No charged reflection is assumed integral, no new coevaluation is supplied, and the original source normalization remains \(c^2\).

These are actual ordinary-grade results. They do not evaluate the permutation-twisted seed-vacuum functional or assert the universal divisibility target.

## 1. The adjunction constraint on every actual Casimir

Use the preceding conventions

\[
h=nm,\quad \epsilon=(-1)^h,\quad
C_d=\sum_i(cv^i)_{2h-d-1}u_i,\quad C_0=\epsilon cD\mathbf1,\quad C_1=0.
\tag{1}
\]

The two original charged top states are primary of weight \(h\). Their actual Virasoro commutator gives

\[
L_1C_d=(d-1)C_{d-1},\qquad
L_1^{[k]}C_d=\binom{d-1}{k}C_{d-k}
\quad(0\le k\le d-1).
\tag{2}
\]

For homogeneous \(x\), the invariant-form adjunction of its zero mode is

\[
o(x)^\dagger=o\!\left(e^{L_1}(-1)^{L_0}x\right).
\]

Consequently, writing \(A_d=o(C_d)\) on any ordinary grade,

\[
\boxed{
A_d^\dagger=(-1)^d\sum_{e=1}^{d}\binom{d-1}{e-1}A_e
=rA_dr,\qquad d\ge1.}
\tag{3}
\]

The last equality is the already proved full reflection formula; \(A_0\) is scalar and satisfies the same adjunction statement separately. This proof uses the original top coevaluation only once. It neither introduces an inverse neutral Gram nor requires an integral adjoint operation on an arbitrary lattice.

Every coordinate \(E_j=o(\mathsf E_j)\), \(O_j=o(\mathsf O_j)\) is an integer linear combination of the \(A_d\). Thus

\[
\boxed{
E_j^\dagger=rE_jr=E_j+O_{j-1},\qquad
O_j^\dagger=-O_j.}
\tag{4}
\]

The involution \(r\) preserves the invariant form, so \(r^\dagger=r\). It follows that \(rE_j\) is self-adjoint, although \(E_j\) need not commute with \(r\). Positivity, unitarity and a self-dual integral lattice are not used.

## 2. Exact symmetric cross traces

Let \(E,F\) be any two actual operators on the same ordinary grade satisfying \(E^\dagger=rEr\), \(F^\dagger=rFr\). Invariance of trace under adjunction gives

\[
\begin{aligned}
\operatorname{Tr}(rEF)
&=\operatorname{Tr}\bigl((rEF)^\dagger\bigr)\\
&=\operatorname{Tr}\bigl((rFr)(rEr)r\bigr)
=\operatorname{Tr}(rFE).
\end{aligned}
\]

In particular,

\[
\boxed{t_{jk}^{(a)}:=\operatorname{Tr}_{U_a}(rE_jE_k)
=t_{kj}^{(a)}.}
\tag{5}
\]

This is stronger than cyclicity or the all-weight reflection algebra alone. The noncommuting rational matrices in the preceding complete-physical checker intentionally checked only that weaker reflection algebra. Their unequal ordered cross traces were not asserted to be VOA realizations. They do not refute (5); actual VOA Casimirs obey the additional adjunction constraint (3).

The complete physical formula therefore has the exact form

\[
\boxed{
\begin{aligned}
c^2\mathcal P
={}&\sum_{j=0}^{h}K_{2j}t_{jj}^{(h)}
+2\sum_{0\le j<k\le h}K_{j+k}t_{jk}^{(h)}
-t_{2h,2h}^{(2h)},\\
K_s={}&\binom{4h-s-1}{s},\qquad K_{2h}=0.
\end{aligned}}
\tag{6}
\]

Both original physical placements and all original input weights remain. The new factor two in the off-diagonal part is an equality of actual observed scalars, not a division of a native state relation. The original finite state comparison from the preceding note, its two undivided square residues and its zero first/secondary records remain unchanged.

### A direct original-cost improvement

Suppose \(\pi^{a_j}E_j\) is integral on the canonical \(U_h\) lattice, and \(\pi^bE_{2h}\) is integral on \(U_{2h}\). The exponents may be signed whenever the specified inclusions make sense. Reflection preserves these actual lattices. Put \(\rho_2=v_\pi(2)\), with the valuation of a zero coefficient understood as infinity. Then

\[
\boxed{
v_\pi(c^2\mathcal P)\ge
\min\left\{
\min_{0\le j\le h}\bigl(v_\pi(K_{2j})-2a_j\bigr),
\min_{j<k}\bigl(\rho_2+v_\pi(K_{j+k})-a_j-a_k\bigr),
-2b
\right\}.}
\tag{7}
\]

The off-diagonal gain \(\rho_2\) was unavailable from arbitrary reflected matrices. Formula (7) preserves the actual supplied operator costs; it is not a claim that those costs are zero or bounded by the magnetic clearing universally. The diagonal coefficient \(K_4\) remains a dyadic unit for odd \(h\), and the second-placement coefficient remains minus one.

Adjunction does not extend the earlier commuting-operator square congruence automatically. For the integral matrices
\[
r=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix},\qquad
E=\begin{pmatrix}1&0&0\\0&0&0\\0&1&0\end{pmatrix}
\]
and the identity bilinear form, \(E^\dagger=rEr\), but
\(\operatorname{Tr}(rE^2)=1\) and \((\operatorname{Tr}(rE))^2=4\).
Thus their difference is odd. This one algebraic negative control identifies the missing commutation hypothesis; it is not a claimed VOA example.

## 3. A complete mod-four coordinate reduction

For all admissible indices,

\[
\boxed{K_{4r+1}\equiv2K_{4r}\pmod4.}
\tag{8}
\]

To prove it, put \(a=h-r\). The left coefficient is
\([x^{4r+1}](1+x)^{4a-2}\). Modulo four,

\[
(1+x)^{4a-2}
=\bigl((1+x^2)+2x\bigr)^{2a-1}
\equiv(1+x^2)^{2a-1}
+2(2a-1)x(1+x^2)^{2a-2}.
\]

Its indicated odd coefficient is \(2\binom{2a-2}{2r}\), congruent to \(2\binom{a-1}{r}\) modulo four by the binary binomial identity. Meanwhile \(K_{4r}\equiv\binom{a-1}{r}\pmod2\), proving (8). Boundary coefficients beyond the polynomial degree are zero; the assertion is used only in its actual range.

When \(h\) is odd, the preceding two-carry argument gives
\(K_{4r+2},K_{4r+3}\in4\mathbb Z\). Together with (8), the whole coefficient polynomial has the exact congruence

\[
\sum_{s=0}^{2h-1}K_sx^s
\equiv(1+2x)\sum_{4r<2h}K_{4r}x^{4r}\pmod4.
\tag{9}
\]

Take a common actual exponent \(a\) clearing all \(E_j|_{U_h}\) and \(E_{2h}|_{U_{2h}}\), and put \(M_j=\pi^aE_j\), with the grade understood. Equations (5), (8), and (9) prove

\[
\boxed{
\pi^{2a}c^2\mathcal P
\equiv
\sum_{\substack{0\le j,k\le h\\j+k\equiv0\ (4)}}
K_{j+k}\operatorname{Tr}_{U_h}(rM_jM_k)
-\operatorname{Tr}_{U_{2h}}(rM_{2h}^2)
\pmod{4R},\qquad h\text{ odd}.}
\tag{10}
\]

For \(j+k\equiv1\pmod4\), only off-diagonal pairs occur. Their two equal observed traces supply the second factor two; this is the use of actual adjunction missing from a coefficient-only argument. The classes two and three already have coefficient in \(4R\). The remaining first-placement sum consists of the \(j,k\equiv0\pmod4\) block, the \(j,k\equiv2\pmod4\) block, and twice the \((1,3)\) cross block. There is no claim that these remaining blocks vanish.

Without the common clearing premise, (10) must be retained as a congruence at the displayed scale. It does not authorize deleting a coefficient-divisible term whose actual trace has a negative valuation.

The exact integer remainders make that caution concrete. For odd \(h\), define
\[
\begin{aligned}
\mathcal R_2={}&\sum_{j\ \mathrm{odd}}\frac{K_{2j}}2t_{jj}^{(h)}
+\sum_{j<k}K_{j+k}t_{jk}^{(h)},\\
\mathcal R_4={}&\sum_{j\ \mathrm{odd}}\frac{K_{2j}}4t_{jj}^{(h)}
+\sum_{\substack{j<k\\j+k\not\equiv0\ (4)}}\frac{K_{j+k}}2t_{jk}^{(h)}.
\end{aligned}
\tag{10a}
\]
Every displayed quotient of an integer coefficient is an integer proved by the preceding coefficient identities. Then the complete actual source has both exact scalar decompositions
\[
\boxed{
\begin{aligned}
c^2\mathcal P
={}&\sum_{j\ \mathrm{even}}K_{2j}t_{jj}^{(h)}
-t_{2h,2h}^{(2h)}+2\mathcal R_2\\
={}&\sum_{j\ \mathrm{even}}K_{2j}t_{jj}^{(h)}
+2\sum_{\substack{j<k\\j+k\equiv0\ (4)}}K_{j+k}t_{jk}^{(h)}
-t_{2h,2h}^{(2h)}+4\mathcal R_4.
\end{aligned}}
\tag{10b}
\]
These hold before any integrality premise. After a specified common clearing, they give the stated modulo-two and modulo-four reductions. Before it, \(\mathcal R_2,\mathcal R_4\) retain their actual possible negative valuations. In particular the entire second placement survives both reductions. The equalities concern the observed physical scalar; no new native-circle state identity is claimed.

## 4. The exact opposite-top compression of the second placement

Let \(H^-=P^-_h\) and retain the original top basis and dual basis. Put

\[
L=H\otimes_KH^-.
\]

Define the following two actual maps, with exactly one original dual in the first:

\[
\begin{aligned}
\mathsf A:U_{2h}&\longrightarrow L,
&\mathsf A z&=\sum_i u_i\otimes(cv^i)_{2h-1}z,\\
\mathsf B:L&\longrightarrow U_{2h},
&\mathsf B(x\otimes y)&=x_{-1}y.
\end{aligned}
\tag{11}
\]

The reflection invariance of the original opposite-top coevaluation gives
\(\sum_i\sigma v^i\otimes\sigma u_i=\sum_i u_i\otimes v^i\). Hence the preceding cross-level boundary identity yields

\[
\boxed{
E_{2h}^{(2h)}
=\sum_i(u_i)_{-1}(cv^i)_{2h-1}
=\mathsf B\mathsf A.}
\tag{12}
\]

There is no \(\epsilon\) in (12): it belongs to the original relation \(cs_{2h,0}=\epsilon\mathfrak D_{2h,h}\), and disappears from the physical square. Formula (12) uses \(r\) only on the neutral space in deriving it. It does not require \(\sigma\) to preserve either charged lattice.

Set

\[
\mathsf X=\mathsf A r\mathsf B,\qquad
\mathsf Y=\mathsf A\mathsf B
\quad\text{on }L.
\tag{13}
\]

Rectangular trace cyclicity, with the reflection kept at its actual intermediate location, gives

\[
\boxed{
\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)
=\operatorname{Tr}_{L}(\mathsf X\mathsf Y),\qquad
\operatorname{Tr}_{U_{2h}}(rE_{2h})
=\operatorname{Tr}_L\mathsf X.}
\tag{14}
\]

This factors the observation through a space of dimension \(D^2\), using the two original top factors. There is no inserted resolution of the neutral identity and hence no inverse Gram matrix of \(U_{2h}\).

### One factor is the complete low neutral singular return

In the original \(H\)-basis, the \((i,j)\) block of \(\mathsf Y\) is

\[
\mathsf Y_{ij}
=(cv^i)_{2h-1}(u_j)_{-1}\big|_{H^-}.
\]

The reverse product is zero: its rightmost mode sends \(H^-\) to the charge \(-2\) space of weight zero. Since \(m>3\), that charge is nonzero, and its weight-zero space vanishes by the actual charged gap. Thus the full VOA commutator, including its vacuum end, is exactly

\[
\boxed{
\mathsf Y_{ij}
=\sum_{\ell=0}^{2h-1}\binom{2h-1}{\ell}
o\bigl((cv^i)_\ell u_j\bigr)\big|_{H^-}
=\epsilon c\delta_{ij}I_{H^-}+\mathsf Z_{ij},}
\tag{15}
\]

where

\[
\boxed{
\mathsf Z_{ij}
=\sum_{\ell=0}^{2h-2}\binom{2h-1}{\ell}
o\bigl((cv^i)_\ell u_j\bigr)\big|_{H^-}.}
\tag{16}
\]

Every state in (16) has actual neutral weight between one and \(2h-1\). These are the complete matrix-valued singular products. In particular the uncontracted weight-one entries need not vanish; the contracted identity \(C_1=0\) is not applied entrywise.

Combining (14)–(16) proves the exact whole second-placement formula

\[
\boxed{
-\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)
=-\epsilon c\operatorname{Tr}_{U_{2h}}(rE_{2h})
-\operatorname{Tr}_{L}(\mathsf X\mathsf Z).}
\tag{17}
\]

Both terms retain the two original dual factors: \(\mathsf X\) and \(\mathsf Z\) each contain one original \(c v^i\), while the first term has \(c\) times the original one-dual trace. The vacuum identity has consumed one original contraction, rather than introduced or erased a coevaluation.

The identity changes a high ordinary square to one exact linear trace and a mixed top return with a fully specified low neutral second factor. It does not assert that either resulting scalar is integral or that this is an ordinary native-circle relation.

The linear term is also an already specified selected-top observation. Retain the original opposite block
\[
(T_{\rm sel})_-
=I_{H^-}-\epsilon\sum_i(v^i)_{2h-1}\,r\circ(u_i)_{-1},
\]
as in [the actual selected source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-selected-square-state.md#complete-selected-source). Rectangular cyclicity on the same marked path gives
\[
\operatorname{Tr}_L\mathsf X
=\epsilon c\left(D-\operatorname{Tr}_{H^-}(T_{\rm sel})_-\right).
\tag{17a}
\]
Thus the first term of (17) equals
\(-c^2D+c^2\operatorname{Tr}_{H^-}(T_{\rm sel})_-\).
If the original separate selected-top premise makes \(c(T_{\rm sel})_-\) integral, this term belongs to \(cR\) for \(c\in R\), independently of a worst entrywise cost for \(\mathsf X\). That premise is not inferred from a neutral state conductor.

## 5. The reflected factor and its nonvanishing reverse branch

It is essential to keep \(\mathsf X=\mathsf A r\mathsf B\) as marked in (13). For clarity, moving \(r\) formally to the charged fields over the coefficient field gives

\[
\begin{aligned}
\mathsf X_{ij}y
={}&\sum_{\ell=0}^{2h-1}\binom{2h-1}{\ell}
\bigl((cv^i)_\ell\sigma u_j\bigr)_{2h-\ell-2}\sigma y\\
&+\epsilon c\,B(v^i,\sigma y)\,\sigma u_j,
\qquad y\in H^-.
\end{aligned}
\tag{18}
\]

The reverse high mode in this orientation lands in the neutral vacuum, so the second line survives as the displayed rank-one map. The first line contains charge \(-2\) singular states, acting from \(H\) to \(H^-\); only their weights at least \(h\) can survive. The formula is finite, but it is not another all-neutral version of (16). The original source's full reflected matrix identity already retains this distinction between the transposed partner and commutator; see [the complete exterior norm return, equation (33)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-exterior-norm-return.md#relation-to-actual-singular-return).

No integral charged reflection is needed for (14)–(17), which use the original neutral mark. Equation (18) explains why attempting to remove that mark would add a same-charge path and an explicit nonzero vacuum branch. Omitting either would change the second physical placement.

The retained vacuum branch has a useful exact tensor description. Define
\[
\Sigma_\sigma(x\otimes y)=\sigma y\otimes\sigma x
\quad\text{on }L=H\otimes H^-.
\]
It satisfies \(\Sigma_\sigma^2=I\) and \(\operatorname{Tr}\Sigma_\sigma=D\): identify the second tensor factor with \(H\) by \(\sigma\), under which it becomes the ordinary interchange. This is a field-level identification, not an assertion that \(\Sigma_\sigma\) preserves the supplied lattice. Let \(\mathsf X_{\rm same}\) be the first line of (18); charged support truncates it at \(\ell=h-1\). Then
\[
\mathsf X=\epsilon c\Sigma_\sigma+\mathsf X_{\rm same},
\qquad
\operatorname{Tr}\mathsf X=\epsilon cD+\operatorname{Tr}\mathsf X_{\rm same}.
\tag{18a}
\]
The entire second placement is consequently
\[
\boxed{
-\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)
=-c^2D
-\epsilon c\operatorname{Tr}_L(\Sigma_\sigma\mathsf Z)
-\epsilon c\operatorname{Tr}_L\mathsf X_{\rm same}
-\operatorname{Tr}_L(\mathsf X_{\rm same}\mathsf Z).}
\tag{18b}
\]
The scalar vacuum constant is linear in \(D\). All three remaining returns and their actual costs are retained. In particular (18b) does not erase the cost of the reflected top form by treating \(\Sigma_\sigma\) as an integral permutation in an unspecified charged basis.

### A signed estimate using the low return

Choose a supplied lattice on \(L\). Let \(d_X,d_Z\) be actual signed bounds such that \(\pi^{d_X}\mathsf X\) and \(\pi^{d_Z}\mathsf Z\) preserve it. Put \(\delta=v_\pi(c)\). Then (17) gives

\[
\boxed{
v_\pi\!\left(\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)\right)
\ge\min\{\delta-d_X,\ -d_X-d_Z\}.}
\tag{19}
\]

The first entry may be sharpened to \(\delta+v_\pi(\operatorname{Tr}\mathsf X)\) using the actual linear observation. The low return \(\mathsf Z\) is fixed by (16), so its bound can be obtained from those actual neutral state matrices on the original charged top. This can improve a twice-worst bound for \(E_{2h}\) when the low singular return has better cost. There is no assertion of a universal improvement without that extra actual information; (19) is an application of the new exact mixed-return identity, not a replacement of its maps by freely assigned matrices.

The lattice on \(L\), the original magnetic clearing and the canonical neutral tensor order remain distinct data. A finite three-sector map package can supply the required actions. The existence of some abstract charged order alone does not identify its costs with the canonical ones.

## 6. The same finite low-return pencil on every higher ordinary grade

There is a useful all-grade extension of the top calculation. For every integer \(a>h\), the actual gap theorem and the original cross-level kernel with \(s=a-h\) give
\[
E_a^{(a)}=\mathsf B_a\mathsf A_a,
\qquad
\mathsf A_a z=\sum_i u_i\otimes(cv^i)_{a-1}z,
\qquad
\mathsf B_a(x\otimes y)=x_{2h-a-1}y.
\tag{20}
\]
The reversed word in \(\mathsf A_a\mathsf B_a\) lands in charge \(-2\) and weight \(2h-a<h\), so it vanishes. The same actual low neutral matrices therefore give the entire family
\[
\boxed{
\begin{aligned}
\mathsf Y_a:=\mathsf A_a\mathsf B_a
={}&\epsilon c\binom{a-1}{2h-1}I_L+\mathsf Z_a,\\
(\mathsf Z_a)_{ij}
={}&\sum_{\ell=0}^{2h-2}\binom{a-1}{\ell}
o\bigl((cv^i)_\ell u_j\bigr)\big|_{H^-}.
\end{aligned}}
\tag{21}
\]
All dependence on the ordinary grade in \(\mathsf Y_a\) is in the displayed integer-valued binomial polynomials. Its matrix inputs are fixed once and for all in the original top space and have neutral weights at most \(2h-1\). At \(a=2h\), (21) is precisely (15)–(16). At \(a=h\), the reversed path reaches the charge \(-2\) top of weight \(h\) and need not vanish; that boundary case is deliberately excluded.

Let \(\mathsf X_a=\mathsf A_a r\mathsf B_a\). Rectangular factorization gives, as exact finite-dimensional identities over the coefficient field,
\[
\boxed{
\begin{aligned}
\det_{U_a}(I-tE_a^{(a)})&=\det_L(I-t\mathsf Y_a),\\
\operatorname{Tr}_{U_a}\!\left(r(E_a^{(a)})^k\right)
&=\operatorname{Tr}_L(\mathsf X_a\mathsf Y_a^{k-1}),\qquad k\ge1,\\
\operatorname{Tr}_{U_a}\!\left(rE_a^{(a)}(I-tE_a^{(a)})^{-1}\right)
&=\operatorname{Tr}_L\!\left(\mathsf X_a(I-t\mathsf Y_a)^{-1}\right).
\end{aligned}}
\tag{22}
\]
The determinant identity is Sylvester's rectangular determinant identity, which also follows by eliminating either block in \(\begin{pmatrix}I&t\mathsf B_a\\\mathsf A_a&I\end{pmatrix}\). The power identity follows from \((\mathsf B_a\mathsf A_a)^k=\mathsf B_a\mathsf Y_a^{k-1}\mathsf A_a\); summing it proves the formal resolvent identity. Both denominators have constant coefficient one, so no scalar inverse is introduced by the formal series.

Consequently all unmarked characteristic coefficients of these highest ordinary Casimir coordinates, and a recurrence of order at most \(D^2\) for their marked powers, are controlled by the single explicit low neutral pencil (21). The reflected numerators still use the actual \(\mathsf X_a\); their reflection cannot be replaced by a free top mark. This supplies a fixed finite family of top matrices for the higher-grade arithmetic, rather than a new independent neutral Gram problem at each \(a\).

### Exact polynomial returns above the vacuum boundary

For \(a>2h\), the reverse word in the reflected factor also vanishes: its rightmost opposite-charge mode lands at the negative neutral weight \(2h-a\). Define the following fixed actual maps on \(L\):
\[
\begin{aligned}
(\mathsf V_\ell)_{ij}y
&=\bigl((cv^i)_\ell\sigma u_j\bigr)_{2h-\ell-2}\sigma y,
&&0\le\ell\le h-1,\\
(\mathsf W_s)_{ij}
&=o\bigl((cv^i)_s u_j\bigr)\big|_{H^-},
&&0\le s\le2h-1.
\end{aligned}
\tag{23}
\]
Here \(\mathsf W_{2h-1}=\epsilon cI_L\). The actual charged gap makes the omitted same-charge states zero, so the complete reflected and unreflected factors are
\[
\boxed{
\mathsf X_a=\sum_{\ell=0}^{h-1}\binom{a-1}{\ell}\mathsf V_\ell,
\qquad
\mathsf Y_a=\sum_{s=0}^{2h-1}\binom{a-1}{s}\mathsf W_s,
\qquad a>2h.}
\tag{24}
\]
Thus the actual reflected highest-coordinate return
\(R_k(a)=\operatorname{Tr}_{U_a}(r(E_a^{(a)})^k)\)
is a polynomial in \(a\) of degree at most
\(h-1+(k-1)(2h-1)\). This follows from (22), (24), not from freely assigning values to a locality sequence. Each factor keeps its one original dual, so \(k=2\) is still exactly the original two-dual normalization.

For the physical square family there is an explicit integer Newton formula. Set
\[
\lambda_{\ell,s,t}
=\frac{t!}{(t-\ell)!(t-s)!(\ell+s-t)!}
\quad\bigl(\max(\ell,s)\le t\le\ell+s\bigr),
\]
and zero otherwise. These are integer multinomial coefficients. Counting two chosen subsets of a \(t\)-element union proves
\(\binom{x}{\ell}\binom{x}{s}=\sum_t\lambda_{\ell,s,t}\binom{x}{t}\).
Consequently
\[
\boxed{
R_2(a)=\sum_{t=0}^{3h-2}\binom{a-1}{t}\mathcal N_t,
\qquad
\mathcal N_t=\sum_{\ell=0}^{h-1}\sum_{s=0}^{2h-1}
\lambda_{\ell,s,t}\operatorname{Tr}_L(\mathsf V_\ell\mathsf W_s),
\qquad a>2h.}
\tag{25}
\]
There is no factorial division of an integral relation: the quotient notation for \(\lambda\) names an integer coefficient. The whole observed numerator is collected before valuation.

For odd \(h\), there is a stronger matrix-valued vanishing. Write \(\overline M=\operatorname{Tr}_{H^-}M\), so \(\overline M\) is the matrix of actual block traces on \(H\). Every same-charge state \(x=(cv^i)_{h-1}\sigma u_j\) belongs to the charge \(-2\) top and is primary by the gap. On \(H^-\), the reflected form \(F_-(y,z)=B(y,\sigma z)\) is symmetric and nondegenerate. For \(T_x=x_{h-1}\sigma\), primary adjunction gives
\[
\begin{aligned}
F_-(T_xy,z)
&=B(x_{h-1}\sigma y,\sigma z)
=\epsilon B(\sigma y,x_{h-1}\sigma z)\\
&=\epsilon B(y,(\sigma x)_{h-1}z)
=\epsilon F_-(y,T_xz).
\end{aligned}
\]
Thus \(T_x\) is skew-adjoint when \(h\) is odd, so its trace is zero. Entry by entry this proves
\[
\boxed{\overline{\mathsf V}_{h-1}=0,
\qquad \operatorname{Tr}_L\mathsf V_{h-1}=0,
\qquad h\text{ odd}.}
\tag{26}
\]
No integrality of \(F_-\) or its adjoint is used. There is also the compatible state identity \(\sum_i(cv^i)_{h-1}\sigma u_i=0\): its reflected coevaluation is symmetric and the same-charge top product is alternating. The stronger block-trace statement shows that \(\overline{\mathsf X}_a\) has binomial degree at most \(h-2\) for \(a>2h\).
The only term of maximal degree in \(R_2\) uses \(\mathsf V_{h-1}\mathsf W_{2h-1}=\epsilon c\mathsf V_{h-1}\), so \(\mathcal N_{3h-2}=0\). More generally the maximal-degree term of \(R_k\) uses \(\mathsf V_{h-1}\mathsf W_{2h-1}^{k-1}\) and vanishes for the same reason. In particular the actual sequence has
\[
\boxed{
\Delta^{3h-1}R_2(a)=0\quad\text{for all }a\ge2h+1,
\qquad
\Delta^{3h-2}R_2(a)=0\quad\text{when }h\text{ is odd}.}
\tag{27}
\]
The second statement has degree at most \(3h-3\). Equation (26) does not say that every \(\mathsf V_{h-1}\) block is the zero operator. Its product with a non-scalar \(\mathsf W_s\) cannot be deleted on the strength of the partial trace alone.

At \(a=2h\), the polynomial part in (25) remains \(\operatorname{Tr}(\mathsf X_{\rm same}\mathsf Y_{2h})\), but the additional vacuum boundary is exactly
\[
\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)
-\sum_t\binom{2h-1}{t}\mathcal N_t
=c^2D+\epsilon c\operatorname{Tr}_L(\Sigma_\sigma\mathsf Z).
\tag{28}
\]
This explicit endpoint correction cannot be suppressed by extrapolating the higher-grade polynomial. Equations (25)–(28) concern the actual scalar family. They do not append higher physical grades to the original marked source tuple or replace its canonical comparison costs.

### Exact integral spans inside the existing finite grade window

The fixed pencils also supply two-way integral reconstructions, rather than merely rational polynomial interpolation. For a polynomial with values in the actual map space,
\[
F(x)=\sum_{s=0}^{d}\binom xs A_s,
\]
and an integer \(b\), Newton expansion at \(b\), followed by Vandermonde, gives
\[
\boxed{
A_s=\sum_{j=s}^{d}\binom{-b}{j-s}
\sum_{q=0}^{j}(-1)^{j-q}\binom jqF(b+q).}
\tag{29}
\]
All coefficients are integers, including the generalized negative-upper binomial. The forward evaluation also uses integers. Apply (29) first with \((b,d)=(h,2h-1)\) to \(\mathsf Y_a\), and then with \((b,d)=(2h,h-1)\) to the higher \(\mathsf X_a\). This proves
\[
\boxed{
\begin{aligned}
\operatorname{span}_R\{\mathsf Y_a:a>h\}
&=\operatorname{span}_R\{\mathsf W_s:0\le s\le2h-1\}\\
&=\operatorname{span}_R\{\mathsf Y_{h+1},\ldots,\mathsf Y_{3h}\},\\
\operatorname{span}_R\{\mathsf X_a:a>2h\}
&=\operatorname{span}_R\{\mathsf V_\ell:0\le\ell\le h-1\}\\
&=\operatorname{span}_R\{\mathsf X_{2h+1},\ldots,\mathsf X_{3h}\}.
\end{aligned}}
\tag{30}
\]

These are lattices of the actual compressed maps on one fixed \(L\). Every anchor grade is at most \(3h\), inside the source's existing ordinary external window \(a\le4h\). A high ordinary-grade inverse Gram matrix is not introduced by the reconstruction.

The vacuum boundary is equally explicit:
\[
\boxed{
\operatorname{span}_R\{\mathsf X_a:a\ge2h\}
=\operatorname{span}_R\{\epsilon c\Sigma_\sigma,
\mathsf V_0,\ldots,\mathsf V_{h-1}\}
=\operatorname{span}_R\{\mathsf X_{2h},\ldots,\mathsf X_{3h}\}.}
\tag{31}
\]
Indeed \(\epsilon c\Sigma_\sigma=\mathsf X_{2h}-\sum_\ell\binom{2h-1}{\ell}\mathsf V_\ell\). Thus an actual integral bound for these compressed anchor maps controls the vacuum reflection tensor at its original factor \(c\), without asserting that either charged \(\sigma\) or \(\Sigma_\sigma\) separately preserves a lattice.

On any supplied fixed lattice in \(L\), the best signed uniform cost of the entire \(\mathsf Y_a\) family is exactly the maximum cost of its \(2h\) displayed anchors, and similarly for \(\mathsf X_a\) with its \(h\) or \(h+1\) displayed anchors. This follows in both directions from (30)–(31). If \(d_X,d_Y\) bound the higher \(\mathsf X\) and \(\mathsf Y\) anchors, then every original two-dual Newton numerator \(\mathcal N_t\), and every actual \(R_2(a)\) for \(a>2h\), has valuation at least \(-d_X-d_Y\). No additional degree-dependent or factorial cost appears.

The statement uses the compressed maps \(\mathsf A_a r\mathsf B_a\) and \(\mathsf A_a\mathsf B_a\). Integrality of the source's neutral matrices \(cK_{a,i}\) alone is not silently identified with integrality of these maps on the charged top tensor lattice. Their actual finite three-sector realization, or the compressed anchor conditions themselves, must be supplied.

## 7. Scope, records and verification

The new actual constraints are (3)–(5), their whole-physical arithmetic consequences (6)–(10), and the exact second-placement compression (14)–(17). The full physical-plus-exterior identity still has its original \(c^2\mathcal O+2c^2\Psi\) contribution. These scalar rewrites change neither exterior source labels nor first/secondary records, and they do not lower the preceding state's canonical comparison bounds \(10h\) and \(16h\).

The [checker](../script/check-physical-adjunction-top-return.py) and [record](../output/physical-adjunction-top-return-check.json) independently verify the finite adjunction/reflection coefficient arrays, cross-trace symmetry on noncommuting matrices with the actual adjunction type, the coefficient congruence and the cleared complete mod-four reduction, and the marked rectangular trace with its retained vacuum summand. The complete binomial bases verify both integer inverses in (30), the full Newton product coefficients, and the unique highest-degree pair removed by the actual trace theorem (26). Negative controls exhibit why reflection alone does not imply symmetric cross traces, why adjunction alone does not imply the commuting square congruence, and why deleting the vacuum summand changes the top-return identity.

These checks are normalization checks of the proved algebraic formulas. They do not assert that the matrices are a VOA realization, substitute them for actual source observations, or scan holomorphic VOA families. The charged gap and the commutator proof (15) use the actual magnetic extension. The remaining universal arithmetic is the actual valuation of the retained traces and coupled source rows at the original clearing.

# Cubic fixed indices and the excess of noninvariant tangent directions

Date: 2026-10-28, Asia/Shanghai. Status: new necessary conditions for the actual integrated cubic family, with finite computations defined on candidates. The proofs are general; no numerical example is used. All source-specific assumptions and their pending external mathematical review remain unchanged.

## Main results and standing assumptions

Retain the full minimum-selector ring, the center gauge, and
\[
\xi\in K=\ker c_3,\qquad
\operatorname{ob}_2(\xi)=0,\qquad
\tau=V-3r+9\ne0.
\tag{EK1}
\]
Until integration is explicitly assumed, the exact polynomial algebra of the candidate is only a test object.

For an already integrated class, at a fixed center let
\[
A=\widehat{\mathcal O}_{X_\xi,a},\qquad
H_a=A/(g(b)-b:b\in A),\qquad
\ell_a=\dim_{\mathbb C}H_a,
\]
\[
Q_a=A/(p_1,p_2,p_3,p_4),\qquad
\iota_a=\operatorname{Tr}(g\mid Q_a)\in\mathbb Z.
\tag{EK2}
\]
The previous fixed-section and LCI notes prove that \(A\) is four-dimensional and Gorenstein, the four parameters are regular with characters \((\zeta,\zeta,\zeta^2,\zeta^2)\), and \(Q_a\) has a perfect invariant multiplication pairing. In particular its socle has character one. The notation \(\iota_a\) here denotes the same integer denoted by \(c_a\) in those notes.

Choose a minimal equivariant presentation with \(t\) invariant variables, \(v_1\) variables of character \(\zeta\), and \(v_2\) of character \(\zeta^2\). Set
\[
e=t+v_1+v_2,\qquad c=e-4,\qquad
d=c-t=v_1+v_2-4,\qquad
\delta\equiv v_1+2v_2\pmod3.
\tag{EK3}
\]
Here \(t=\dim T_aH_\xi\), \(c\) is the embedding codimension, and \(d\ge0\). The quantity that governs the finite Tor calculation is \(d\), rather than \(c\) alone.

**Theorem 1 — the length bound is independent of total embedding dimension in the first three excess cases.**
\[
\boxed{
d\le2\quad\Longrightarrow\quad |\iota_a|\le\ell_a.
}
\tag{EK4}
\]
For \(d=0\), \(\iota_a=\ell_a\); for \(d=1\), \(\iota_a\in\{0,\ell_a,-\ell_a\}\). Thus every center of embedding dimension eight with invariant tangent dimension at least two satisfies the length bound. More generally the bound holds whenever \(t\ge c-2\).

Let
\[
P=\mathbb C[[z_1,\ldots,z_t,x_1,\ldots,x_{v_1},y_1,\ldots,y_{v_2}]],
\qquad A=P/I,\quad I\subset\mathfrak m_P^2,
\]
\[
S=P/(x,y)=\mathbb C[[z_1,\ldots,z_t]],\qquad
T_i=\operatorname{Tor}_i^P(A,S),\qquad h_i=\dim_{\mathbb C}T_i.
\tag{EK5}
\]
These Tor groups have finite length. They are modules over \(H_a\).

**Theorem 2 — exact middle-homology formulas control the next two excess cases.** Sections 3–4 give the complete character formulas, and in particular
\[
\boxed{
\begin{aligned}
d=3&\quad\Longrightarrow\quad
|\iota_a|\le\left\lfloor\frac{\ell_a+h_1}{3}\right\rfloor,\\
d=4&\quad\Longrightarrow\quad
|\iota_a|\le\left\lfloor\frac{h_1}{3}\right\rfloor.
\end{aligned}}
\tag{EK6}
\]
Consequently a local index larger in magnitude than its fixed length requires
\[
\boxed{
\begin{aligned}
d=3,\ |\iota_a|>\ell_a&\quad\Longrightarrow\quad h_1\ge2\ell_a+3,\\
d=4,\ |\iota_a|>\ell_a&\quad\Longrightarrow\quad h_1\ge3\ell_a+3.
\end{aligned}}
\tag{EK7}
\]
No bound on the Gorenstein Betti numbers is assumed.

For the first new nonreduced case, \(e=8,t=1,d=3\), the required \(T_1\) can be computed from a finite truncation of the actual relation module. Writing \(J=(x,y)\), \(H_a=S/(z^{\ell_a})\), and \(N=I/JI\), one has
\[
\boxed{
N\simeq S\oplus T_1,\qquad
\overline N=N/z^{\ell_a+1}N,
}
\]
\[
\boxed{
\dim(T_1)_0=\dim\overline N_0-(\ell_a+1),\qquad
\dim(T_1)_j=\dim\overline N_j\quad(j=1,2).
}
\tag{EK8}
\]
The splitting and truncated computation themselves hold for any candidate with this finite one-dimensional-tangent fixed algebra. Integration is needed when those dimensions are inserted into the local-index formula.

The existing exact Jacobian formula identifies the noninvariant tangent dimension as \(u_a+q_a+v_a\). Hence a genuine global trace excess forces
\[
\boxed{
|\tau|>\operatorname{length}H_\xi
\quad\Longrightarrow\quad
u_a+q_a+v_a\ge7
\ \text{at some nonzero-index center}.
}
\tag{EK9}
\]
This strengthens the earlier total-tangent-dimension condition: arbitrary invariant tangent directions no longer create an exception to the length bound.

## Inputs and references

The source remains pinned to
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
The source [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md) and [all-Chern ring interface](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md) retain the actual parameter and Artin-ring inputs; no new source-specific geometric hypothesis is substituted.

The [fixed-section note](cubic-fixed-section-obstruction.md), [LCI note](cubic-lci-fixed-center-bound.md), and [moment note](cubic-moment-algebra-quotient.md) supply the actual invariant pairing, integer local indices, finite center algebra, and active-center count. The [numerical fixed-center note](cubic-numerical-fixed-center-budget.md), (NB44)–(NB47), supplies the full Jacobian and its \(x\)-\(w\) coupling. The immediately preceding [codimension-three note](cubic-codimension-three-fixed-index.md), (PF12)–(PF21), proves the finite Tor method for \(c=3\). The argument below proves the extension in arbitrary embedding codimension.

The ordinary self-duality of a minimal Gorenstein resolution is the general statement of Buchsbaum–Eisenbud, *Algebra Structures for Finite Free Resolutions, and Some Structure Theorems for Ideals of Codimension 3* (1977), Theorem 1.5, printed p. 455:
[original author-hosted PDF](https://eisenbud.github.io/papers/pdfs/1977-002.pdf),
[DOI](https://doi.org/10.2307/2373926).
Only that general self-duality is used in higher codimension; the height-three Pfaffian theorem is not extended to height four.

For the one-variable module computation, [Stacks, Section 15.126, tag 0ASL](https://stacks.math.columbia.edu/tag/0ASL), Lemmas 15.126.3 and 15.126.8, gives the cyclic decomposition of finite modules over a valuation ring and the freeness of finite submodules of free modules over a PID. The needed decomposition of a finite minimal complex is also explained below. Regular Koszul resolutions and the dimension bound use the already recorded [tag 062D](https://stacks.math.columbia.edu/tag/062D) and [tag 00KD](https://stacks.math.columbia.edu/tag/00KD).

## 1. General finite Tor duality

Assume integration throughout this section. A minimal equivariant power-series presentation exists by choosing eigenvector lifts of the cotangent space. The fixed algebra is \(H_a=S/\overline I\). Since the noninvariant variables generate a primary ideal of the four-dimensional local ring \(A\), their number is at least four. This proves \(d\ge0\) and \(t\le c\).

Let \(F_\bullet\) be the minimal equivariant \(P\)-free resolution of \(A\). Its length is \(c\) and its final free rank is one. As in the preceding note, tensor with the Koszul complex on equivariant lifts of the four actual parameters. The result is a minimal resolution of \(Q_a\). The parameter determinant character is one. Independently the top ambient-variable Koszul homology of \(Q_a\) is its socle tensored with the ambient determinant. The socle character is trivial, so the character of \(F_c/\mathfrak m_PF_c\) is \(\chi^\delta\).

The residue generator of \(\operatorname{Ext}_P^c(A,P)\) therefore has character \(\chi^{-\delta}\). Averaging gives an eigenvector lift, which is a generator by Nakayama. Thus the canonical module has an invariant generator, and comparison of the equivariant minimal resolutions gives
\[
F_i\simeq\operatorname{Hom}_P(F_{c-i},P)\otimes\chi^\delta.
\tag{EK10}
\]
This argument determines the character; it does not assume an equivariant Pfaffian presentation.

Restriction to \(S\) gives a finite free complex \(C_\bullet=F_\bullet\otimes_PS\). Its homology has support in the finite fixed scheme. In addition, the ideal \(I\) acts by zero on \(\operatorname{Tor}^P(A,S)\), while each generator of \(J=(x,y)\) acts null-homotopically on the Koszul complex computing this Tor. Therefore every \(T_i\) is an \(H_a=P/(I+J)\)-module.

For a finite-length \(S\)-module \(M\), the only nonzero \(\operatorname{Ext}_S^j(M,S)\) occurs at \(j=t\). Its character is the dual character of \(M\), because the group acts trivially on every variable of \(S\). An invariant-variable Koszul resolution of the residue field and an equivariant composition series prove both assertions. The homology-to-Ext spectral sequence for the dual of \(C_\bullet\) has just this one nonzero row. Combining it with (EK10) gives
\[
\boxed{
T_i\simeq\operatorname{Ext}_S^t(T_{d-i},S)\otimes\chi^\delta,
\qquad T_i=0\quad(i>d).
}
\tag{EK11}
\]
In particular \(T_0=H_a\), while \(T_d\) has dimension \(\ell_a\) and the single character \(\chi^\delta\). The fixed algebra need not be Gorenstein.

The same two finite Euler computations as before give
\[
\boxed{
\iota_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}
=9\Xi_a,\qquad
\Xi_a=\sum_{i=0}^d(-1)^i\operatorname{Tr}(g\mid T_i).
}
\tag{EK12}
\]
One computation uses the Koszul complex on the noninvariant variables with coefficients in the finite algebra \(Q_a\). The other resolves \(A\), tensors with the parameter Koszul complex, and restricts to \(S\); the four parameters become zero, contributing the finite exterior Euler factor \(9\). No trace is taken on an infinite-dimensional power-series free module.

For \(d>0\), there is also the ordinary length identity
\[
\boxed{\sum_{i=0}^d(-1)^ih_i=0.}
\tag{EK13}
\]
Indeed take four general constant linear combinations of the \(4+d\) noninvariant variables forming a system of parameters of \(A\). They are regular by Cohen–Macaulayness. The remaining \(d\) Koszul factors are a finite complex over the resulting Artin quotient, with alternating total dimension equal to its length times \((1-1)^d=0\). This change of generators is used only for ordinary dimensions, not for the separate characters.

## 2. A single Euler coefficient and the length range

Write \(h_{i,j}=\dim(T_i)_{\zeta^j}\), and form the three integers
\[
E_j=\sum_{i=0}^d(-1)^ih_{i,j}.
\tag{EK14}
\]
For \(d>0\), equations (EK11) and (EK13) yield
\[
E_j=(-1)^dE_{\delta-j},\qquad E_0+E_1+E_2=0.
\tag{EK15}
\]
All subscripts in character formulas are taken modulo three. Put \(q=E_1\) when \(\delta=0\), and \(q=E_0\) when \(\delta\ne0\). The complete coefficient patterns are
\[
\begin{array}{c|ccc}
 &\delta=0&\delta=1&\delta=2\\ \hline
d\ \mathrm{odd}&(0,q,-q)&(q,-q,0)&(q,0,-q)\\
d\ \mathrm{even},\ d>0&(-2q,q,q)&(q,q,-2q)&(q,-2q,q).
\end{array}
\tag{EK16}
\]
For odd \(d\), the corresponding \(\Xi_a\) is \(q\) times respectively \(\zeta-\zeta^2\), \(1-\zeta\), or \(1-\zeta^2\). For positive even \(d\), it is respectively \(-3q\), \(-3q\zeta^2\), or \(-3q\zeta\). Since \(v_1+v_2=4+d\), (EK12) gives the exact magnitude formula
\[
\boxed{
|\iota_a|
=\frac{|q|}{3^{\lfloor(d-1)/2\rfloor}}\qquad(d\ge1).
}
\tag{EK17}
\]
The full complex formula (EK12) retains the sign. In particular integrality imposes divisibility of \(q\) by \(3^{\lfloor(d-1)/2\rfloor}\). These are necessary arithmetic conditions on the actual finite homology, with no assumption on the size of the minimal resolution.

For \(d=0\), the four noninvariant variables are a regular parameter sequence of \(A\), so only \(T_0=H_a\) survives. Duality forces \(\delta=0\); \(v_1+v_2=4\) then forces \(v_1=v_2=2\). Equation (EK12) gives \(\iota_a=\ell_a\).

For \(d=1\), only \(T_0\) and \(T_1\) survive, with characters \(\ell_a\) and \(\ell_a\chi^\delta\). If \(\delta=0\), the index is zero; otherwise \(|\Xi_a|=\sqrt3\ell_a\), and (EK12) gives \(|\iota_a|=\ell_a\).

For \(d=2\), let the character multiplicities of \(T_1\) be \(b_0,b_1,b_2\). They satisfy
\[
b_j=b_{\delta-j},\qquad b_0+b_1+b_2=2\ell_a.
\tag{EK18}
\]
At \(\delta=0\), the pattern is \((b_0,b_1,b_1)\) with \(0\le b_1\le\ell_a\). At \(\delta=1\) it is \((b_0,b_0,b_2)\), and at \(\delta=2\) it is \((b_0,b_1,b_0)\), with \(0\le b_0\le\ell_a\) in both cases. Substitution in (EK12) gives the bound (EK4). This proves Theorem 1 in every embedding codimension.

## 3. Seven noninvariant directions: the exact first correction

Suppose \(d=3\), so \(v_1+v_2=7\). Put
\[
B=b_0+b_1\zeta+b_2\zeta^2,\qquad
b_j=\dim(T_1)_{\zeta^j},\qquad h_1=b_0+b_1+b_2.
\]
Duality gives \(T_2\) the character \(\chi^\delta\overline B\), and \(T_3\) the character \(\ell_a\chi^\delta\). Thus
\[
\boxed{
\iota_a=
\frac{9\bigl[\ell_a(1-\zeta^\delta)-B+\zeta^\delta\overline B\bigr]}
{(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}}.
}
\tag{EK19}
\]
Equivalently,
\[
\boxed{
3|\iota_a|=
\begin{cases}
|b_2-b_1|,&\delta=0,\\
|\ell_a-b_0+b_1|,&\delta=1,\\
|\ell_a-b_0+b_2|,&\delta=2.
\end{cases}}
\tag{EK20}
\]
Every numerator must be divisible by three. The expression in square brackets in (EK19) is a sum of \(\ell_a+h_1\) differences of third roots of unity, each of magnitude at most \(\sqrt3\). Its denominator has magnitude \(3^{7/2}\). This proves the first bound in (EK6), including the integral rounding.

The ordinary Euler identity now gives no upper bound on \(h_1\): it reads
\(\ell_a-h_1+h_1-\ell_a=0\).
Consequently duality by itself has not restored \(|\iota_a|\le\ell_a\) in this branch. Formula (EK20) identifies the exact character imbalance that must instead be controlled.

For \(t=0\), \(H_a=\mathbb C\), and \(T_1=I/\mathfrak m_PI\). This recovers the reduced embedding-dimension-seven formula of the preceding note. For \(t=1\), the new one-variable procedure in Section 5 computes the dimensions \(b_j\) from a finite relation module.

## 4. Eight noninvariant directions: the middle Tor term

Suppose \(d=4\). Keep \(B=\operatorname{char}T_1\), and write
\[
M=m_0+m_1\zeta+m_2\zeta^2=\operatorname{char}T_2.
\]
Duality and ordinary Euler length give
\[
m_j=m_{\delta-j},\qquad
m_0+m_1+m_2=2h_1-2\ell_a.
\tag{EK21}
\]
In particular \(h_1\ge\ell_a\). The exact formula is
\[
\boxed{
\iota_a=
\frac{9\bigl[\ell_a(1+\zeta^\delta)-B-\zeta^\delta\overline B+M\bigr]}
{(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}}.
}
\tag{EK22}
\]
The single Euler coefficient in (EK17) is
\[
q=
\begin{cases}
m_1-b_1-b_2,&\delta=0,\\
\ell_a-b_0-b_1+m_0,&\delta=1,\\
\ell_a-b_0-b_2+m_0,&\delta=2,
\end{cases}
\qquad 3|\iota_a|=|q|.
\tag{EK23}
\]
Again \(3\mid q\).

For \(\delta=0\), equation (EK21) gives \(m_1\le h_1-\ell_a\), whence
\[
-(b_1+b_2)\le q\le b_0-\ell_a.
\]
For \(\delta=1\), \(m_0\le h_1-\ell_a\), so
\[
\ell_a-b_0-b_1\le q\le b_2.
\]
The \(\delta=2\) interval is obtained by exchanging \(b_1,b_2\). Each interval lies in \([-h_1,h_1]\). This proves the second bound in (EK6), and the integer thresholds (EK7) follow at once.

In particular, at a reduced center of embedding dimension eight, \(h_1\) is the minimal local equation number \(n\), and \(M\) is the character of the second free term \(F_2\), which records the first syzygies among those equations. Hence
\[
\boxed{
e=8,\ t=0:\quad
\operatorname{rank}F_2=2n-2,\qquad
|\iota_a|\le\lfloor n/3\rfloor.
}
\tag{EK24}
\]
The full character formula (EK22) is sharper than this rank bound. There is no odd-generator or Pfaffian-order assertion here: the defining ideal has height four.

## 5. The first nonreduced height-four case over a DVR

Assume \(e=8,t=1\), so \(d=3\), and abbreviate \(\ell=\ell_a\). In a minimal presentation,
\[
S=\mathbb C[[z]],\qquad J=(x,y),\qquad
H_a=S/(z^\ell),\qquad \ell\ge2.
\tag{EK25}
\]
The last inequality follows from \(I\subset\mathfrak m_P^2\). The calculations through (EK30) below use only this finite fixed algebra; they apply to a candidate as well.

Tensoring \(0\to I\to P\to A\to0\) with \(S\) gives
\[
0\longrightarrow T_1
\longrightarrow N:=I/JI
\longrightarrow S
\longrightarrow H_a
\longrightarrow0.
\tag{EK26}
\]
The image of \(N\to S\) is \((z^\ell)\), a free rank-one \(S\)-module with trivial character. An invariant lift of its generator splits the resulting short exact sequence. Thus
\[
N\simeq S\oplus T_1.
\tag{EK27}
\]
The summand is noncanonical, but its character and the torsion submodule \(T_1\) are intrinsic. The \(H_a\)-module property proves \(z^\ell T_1=0\).

Let
\[
n_j=\dim_{\mathbb C}(I/\mathfrak m_PI)_{\zeta^j},
\qquad q_j=n_j-\mathbf1_{\{j=0\}}.
\]
Reducing (EK27) modulo \(z\) shows that \(q_j\) is precisely the minimal number of \(S\)-generators of \((T_1)_j\). Applying the cyclic decomposition separately to the three characters gives
\[
\boxed{
(T_1)_j\simeq
\bigoplus_{\alpha=1}^{q_j}
\bigl(S/(z^{h_{j,\alpha}})\bigr)\otimes\chi^j,
\qquad 1\le h_{j,\alpha}\le\ell.
}
\tag{EK28}
\]
In particular \(n_0\ge1\), \(q_j\ge0\), and
\[
\boxed{
q_j\le b_j:=\dim_{\mathbb C}(T_1)_j\le\ell q_j.
}
\tag{EK29}
\]
These are bounds for the lengths of actual torsion modules, not a presumed bound on the number of minimal equations.

The torsion lengths can be recovered exactly without computing the full Gorenstein resolution. Indeed
\[
\overline N
=N/z^{\ell+1}N
\simeq S/(z^{\ell+1})\oplus T_1.
\tag{EK30}
\]
The free summand has character one and length \(\ell+1\), strictly longer than any cyclic summand in (EK28). This proves (EK8).

A finite presentation of \(N\) is obtained by restricting a presentation of the **actual** ideal \(I\) to the fixed formal axis. Truncating its coefficient matrices modulo \(z^{\ell+1}\) then computes \(\overline N\) by finite complex linear algebra, character by character. The relations among the candidate equations must be their actual syzygies. Unmodified central syzygies cannot be used without checking that they remain syzygies of the candidate. If the presentation began with additional variables eliminated by linear equations, that equivariant local elimination precedes the computation. This procedure never requires specializing an unintegrated nilpotent deformation as a flat family.

There is also a finite interval test using only \(\ell,n_0,n_1,n_2\). Define
\[
r_0=b_2-b_1,\qquad
r_\delta=\ell-b_0+b_\delta\quad(\delta=1,2).
\]
Equation (EK29) gives
\[
\boxed{
\begin{aligned}
\mathscr I_0&=[q_2-\ell q_1,\ \ell q_2-q_1],\\
\mathscr I_\delta&=[\ell-\ell q_0+q_\delta,\ \ell-q_0+\ell q_\delta]\quad(\delta=1,2),\\
r_\delta&\in\mathscr I_\delta\cap3\mathbb Z.
\end{aligned}}
\tag{EK31}
\]
The divisibility in the last line is imposed only under the integration hypothesis. Put
\[
R_0=\zeta-\zeta^2,\qquad
R_1=1-\zeta,\qquad R_2=1-\zeta^2,
\]
\[
\varepsilon_a=
\frac{27R_\delta}
{(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}}\in\{1,-1\}.
\tag{EK32}
\]
To check the asserted sign, use \(v_1+v_2=7\),
\(1-\zeta^2=-\zeta^2(1-\zeta)\), and
\((1-\zeta)^6=-27\); the congruence
\(\delta\equiv v_1+2v_2\) cancels the remaining third-root factor.
Then integration requires
\[
\boxed{
\iota_a=\varepsilon_a r_\delta/3\in\mathscr C_a:=
\{\varepsilon_a r/3:r\in\mathscr I_\delta\cap3\mathbb Z\}.
}
\tag{EK33}
\]
This is a finite enclosure for the signed local index. It does not assert that every allowed integer is geometrically realizable. If every integer in \(\mathscr I_\delta\cap3\mathbb Z\) has magnitude at most \(3\ell\), it already certifies the length bound at this center; exact computation of (EK30) replaces the enclosure by the actual necessary value.

### A further resolution-character constraint

Return to the integration hypothesis. The minimal \(P\)-free resolution has length four. After restriction to \(S\), its differential entries still lie in \((z)\), so \(C_\bullet=F_\bullet\otimes_PS\) is a minimal complex over this DVR. Every finite-length \(S\)-module has a free resolution of length one. More explicitly, one can diagonalize the first nonzero differential in each character block; the next differential has zero component into each nonzero diagonal entry because their product is zero and \(S\) is a domain. Removing those two-term pieces and continuing decomposes the complex into the cyclic two-term resolutions of its homology modules. All exponents are positive by minimality.

Write \(U=q_0+q_1\chi+q_2\chi^2\). The cyclic generators of \(T_2=\operatorname{Ext}_S^1(T_1,S)\otimes\chi^\delta\) have character \(\chi^\delta\overline U\), with the same exponents in matched character blocks. The first and last homology modules are \(S/(z^\ell)\) and \(S/(z^\ell)\otimes\chi^\delta\). Thus
\[
\boxed{
\begin{aligned}
\operatorname{char}(F_1/\mathfrak m_PF_1)&=1+U,\\
\operatorname{char}(F_2/\mathfrak m_PF_2)&=U+\chi^\delta\overline U,\\
\operatorname{char}(F_3/\mathfrak m_PF_3)&=\chi^\delta+\chi^\delta\overline U.
\end{aligned}}
\tag{EK34}
\]
In particular the character-\(j\) multiplicity of the middle free module is exactly \(q_j+q_{\delta-j}\); it is even in the self-paired character. This is stronger than just its ordinary rank \(2(n-1)\), but still does not bound \(n\) or the torsion lengths.

The unchanged low equations can also be retained here. Their quadratic restrictions from (PF30) have characters \(1\) and \(\zeta^2\). The actual unchanged weight-three rows vanish identically on the fixed formal axis, so their classes lie in the torsion summand \(T_1\), not in the free summand of (EK27). Independence of their quadratic initial forms implies independence modulo \(\mathfrak m_PI\). The same reasoning applies to the weight-two rows. Hence, with the dimensions defined in the preceding note,
\[
\boxed{\lambda_{a,0}\le q_0=n_0-1,\qquad
       \lambda_{a,2}\le q_2=n_2.}
\tag{EK35}
\]
This gives genuine extra entries in the finite character calculation. It does not imply that those torsion summands have exponent \(\ell\), nor that the low quadratic rows force a universal upper bound on the index in height four.

## 6. Global certificates in terms of the noninvariant directions

The following consequences concern the same actual source ring and the same center algebra as (EK1). For a candidate, the numerical fixed-center note defines
\[
t_a=\mu-\operatorname{rank}J_0(a),\qquad
u_a=r-\operatorname{rank}D_1(a),\qquad
q_a=w-\operatorname{rank}B_7(a),\qquad
v_a=\dim U_2-\operatorname{rank}J_2(a),
\]
with the exact decomposition
\[
e_a=t_a+u_a+q_a+v_a.
\]
Here the scalar \(q_a\) is the septic-module fiber dimension; it is distinct from the three integers \(q_j\) in Section 5. The noninvariant count and its excess are
\[
\boxed{
N_a=u_a+q_a+v_a,\qquad d_a=N_a-4.
}
\tag{EK36}
\]
No invariant tangent term occurs in \(N_a\). Integration requires \(N_a\ge4\) at every center, because the fixed scheme is finite in a four-dimensional local ring.

If \(N_a\le6\) at every center, Theorem 1 gives
\[
\boxed{
|\tau|
\le\operatorname{length}H_\xi
\le1+\mu-s_\xi.
}
\tag{EK37}
\]
This proves (EK9). In particular, when trace excess has already been established by the actual numerical bounds, it suffices to rule out \(N_a\ge7\); one no longer has to rule out every large invariant tangent space. The exact quotient map \(D_1\) continues to retain the \(x\)-\(w\) coupling.

A more quantitative bound is available if \(N_a\le8\), equivalently \(d_a\le4\), at every center. Put
\[
\epsilon_a=
\begin{cases}
0,&d_a\le2,\\
\max\{0,\lfloor(h_1(a)-2\ell_a)/3\rfloor\},&d_a=3,\\
\max\{0,\lfloor(h_1(a)-3\ell_a)/3\rfloor\},&d_a=4.
\end{cases}
\tag{EK38}
\]
Then
\[
\boxed{
|\tau|\le\operatorname{length}H_\xi+
\sum_{\iota_a\ne0}\epsilon_a
\le\operatorname{length}H_\xi+\sum_a\epsilon_a.
}
\tag{EK39}
\]
Only the \(1+\operatorname{rank}\beta_\xi\) active centers can contribute to the first sum. If the finite bounds on each \(\epsilon_a\) are known but the active set is not, the sum of the largest at most \(1+\operatorname{rank}\beta_\xi\) such bounds is sufficient.

There is a sharper signed form. Let
\[
\mathcal D=\{a:d_a=3\text{ or }4\},
\]
and compute \(\widehat\iota_a\) by (EK19) or (EK22) from the corresponding finite Tor characters. Under the same hypothesis \(d_a\le4\) for all centers, integration requires
\[
\boxed{
\left|\tau-\sum_{a\in\mathcal D}\widehat\iota_a\right|
\le
\operatorname{length}H_\xi-\sum_{a\in\mathcal D}\ell_a.
}
\tag{EK40}
\]
All other centers satisfy the length bound. This generalizes (PF38), now removing the full lengths of the exceptional factors, which may themselves be nonreduced.

In particular, if every center has embedding dimension at most eight, all the remaining factors needed in (EK40) belong to exactly three types:
\[
\begin{array}{c|c|c}
(e_a,t_a)&d_a&\text{finite data for the exact index}\\ \hline
(7,0)&3&\text{minimal local relation characters, as in (PF7)}\\
(8,1)&3&\overline N\text{ from (EK30)}\\
(8,0)&4&\text{minimal equations and their first syzygies}.
\end{array}
\tag{EK41}
\]
All other centers of embedding dimension at most eight satisfy (EK4). Thus this range has a finite signed necessary certificate without a conjectural upper bound on height-four Gorenstein Betti numbers. The middle-character identities, nonintegral local-index output, or failure of the signed global inequality each exclude integration. For the \((8,1)\) factors, one may first use the less expensive finite enclosures \(\mathscr C_a\) of (EK33); a necessary condition is that some choice from those enclosures can satisfy the remaining signed length budget.

## Remaining boundary

The result extends the length theorem from selected total embedding dimensions to the condition \(v_1+v_2\le6\), in arbitrary embedding codimension. It also identifies and computes the exact first middle-homology corrections, including a one-variable finite relation-module calculation for the new nonreduced embedding-dimension-eight case.

Neither equivariant duality nor the DVR decomposition bounds the number \(q_0+q_1+q_2\) of torsion generators or forces \(h_1\le2\ell_a+2\). In the reduced height-four case no bound \(n\le5\) has been proved. The source's low weighted equation cutoff cannot be substituted for either missing local statement after formal elimination. The low quadratic restrictions in (EK35) are useful additional data, but they alone have not forced the signed intervals into the length range.

For more than eight noninvariant tangent directions, (EK12) and (EK17) remain exact, but further middle homology must be controlled. None of these necessary computations supplies a nonzero integrated class or a sufficient integration criterion. The full third obstruction, the fixed source hypotheses, and the missing absolute selector-volume or unrestricted Calabi–Yau Hodge bound all remain.



# Kummer branch and original source certificate

Research continuation, 2026-10-27. Source unit pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`, `TheorySwampland/lin-pei-divisibility/research/lin-pei-divisibility-2/`. This note applies the selected-source criterion to the actual lower-deck fractional carrier, while retaining the source normalization and the chosen Kummer branch.

## Result

The apparent \(x^{-K}\) pole of the known complete lower-deck source can be removed by an explicit finite algebraic formula whose only new denominator has value \(m\) at the selected origin. This is a unit at two and three. The resulting original tuple admits an exact source-specific annihilator test in a finite étale algebra localized at the chosen branch. Restriction of scalars turns that test into a finite polynomial syzygy problem with a specified branch-unit functional.

Using a norm to replace the branch denominator by a base-ring denominator is wrong for this purpose: the exact new denominator has norm divisible by \(x^{K(m-1)}\). This factor comes from the other Kummer branches, although the denominator is an integral formal unit on the actual branch. The finite syzygy test below avoids that loss.

This is not a new finite coefficient-span theorem. The pinned [joint fractional source note](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/joint-fractional-source-carrier.md) already proves integral, torsion-compatible coefficient extraction for the compiled lower-deck family. The new contribution is the explicit pole-removal formula and branch-preserving finite certificate presentation, including parameter-dependent relation columns. No finite span of the uncompiled shifted state family is asserted.

## Actual source

Fix the source note's data

\[
c(V)=24n,\qquad m>\max(2n,3)\text{ prime},\qquad h=nm,
\]
\[
0\le s<n,\qquad t=n-s,\qquad d=-t,\qquad
f(x)=(1+x)^{d/m}.
\tag{1}
\]

The original prescribed four-input tensor is

\[
\mathfrak t=\sum_{i,j}v^i\otimes u_i\otimes v^j\otimes u_j.
\tag{2}
\]

Both original coevaluations, all regular products, all actual singular-state outputs, and the rational Taylor-subtraction row have already been summed in the known source. The [contracted fractional carrier](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-contracted-fractional-carrier.md), equations (21)–(22), gives its lower-deck tuple as

\[
\mathscr X_s(x)=x^{-K}u(x)^{-1}N(x,f(x)),\qquad K\le10h,
\tag{3}
\]
\[
u(x)=(1+x)f(x)^2,\qquad
N(x,y)=C_0(x)+C_1(x)y+C_2(x)y^2+C_3(x)y^3.
\tag{4}
\]

The degrees satisfy \(\deg C_0,\deg C_1\le K-1\), \(\deg C_2,\deg C_3\le K\). The coefficient vectors live in a finite sum of actual state and cutoff-operator spaces. In particular,

\[
C_0=P_{s,-2},\quad C_1=P_{s,-1},\quad
C_2=(1+x)P_{s,\mathrm{rat}},\quad C_3=(1+x)P_{s,+1}.
\tag{5}
\]

The \(C_2\) row is not disposable. It is the combined Taylor subtraction of the charged-circle source, not a neutral-labelled circle already removed.

The primitive source here is \(F_h-X_h-Y_h\), with its specified common-shift extension. It is not the full physical defect \(E_0/m\). The joint source note's appended constant tuple retains the actual physical placements, canonical numerator rows, positive partners, exterior term, first record and secondary record. If that tuple is denoted by \(T\), its numerator is

\[
N^{\mathrm{aug}}(x,y)=\bigl(N(x,y),\ x^K(1+x)y^2 T\bigr).
\tag{6}
\]

This appends the existing constant source rows and does not invent a shifted physical-square family. The [complete fractional star return](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-contracted-fractional-star-return.md), especially equations (27) and (39), supplies a separate finite action formula retaining quartic paths and all singular-state terms. None of those paths is assumed integral solely because the scalar carrier below is integral.

## Selected étale algebra

Let \(R\) be a mixed-characteristic DVR of residue characteristic two or three, with uniformizer \(\pi\). It need not be complete. The scalar coefficients \(\binom{d/m}{r}\) belong to \(\mathbb Z[1/m]\subset R\). This also follows recursively from the equation \(f^m=(1+x)^d\), since the coefficient of the next unknown term is the unit \(m\).

Set

\[
B=R[x,(1+x)^{-1}],\qquad a(x)=(1+x)^d,
\]
\[
E=B[y]/(y^m-a(x)),\qquad
\mathfrak p=(\pi,x,y-1),\qquad A=E_{\mathfrak p}.
\tag{7}
\]

The algebra \(E\) is finite free of rank \(m\) over \(B\), with basis \(1,y,\ldots,y^{m-1}\). The element \(y\) is a unit, and the derivative \(my^{m-1}\) is a unit; thus \(E/B\) is étale. The actual condition \(0<t<m\) with \(m\) prime implies \(\gcd(d,m)=1\). The valuation at \(x=-1\) then shows that \(y\) has degree \(m\) over \(F(x)\). This fact is useful for the norm calculation, but the local criterion below needs only the displayed finite étale presentation.

Evaluation on the chosen branch gives

\[
\iota:A\longrightarrow R[[x]],\qquad y\longmapsto f(x).
\tag{8}
\]

An element \(g\in E\) is a unit in \(A\) exactly when

\[
\boxed{g(0,1)\in R^\times.}
\tag{9}
\]

The value in (9) is well defined on \(E\), since the defining relation vanishes at \((x,y)=(0,1)\). It is not a norm condition.

For every \(N\ge1\), let \(f_N=\sum_{r=0}^{N-1}\binom{d/m}{r}x^r\). Modulo \(x^N\), this is a root of \(Y^m-a(x)\). The factorization

\[
Y^m-a(x)=(Y-f_N)\sum_{i=0}^{m-1}Y^{m-1-i}f_N^i
\quad\bmod x^N
\]

has its second factor invertible in the selected local ring, since its value at the origin is \(m\). Hence

\[
\boxed{A/x^N A\cong R[x]/x^N,\qquad \widehat A_{(x)}\cong R[[x]].}
\tag{10}
\]

All denominators outside \(\mathfrak p\) evaluate to units modulo \(x^N\). This proves (10) without completing at \(\pi\), and identifies exactly the branch used by the actual fractional powers.

## Finite removal of the apparent pole

Assume first that the original complete numerator has integral coefficients in a finite free actual row carrier, after its prescribed original common scalar clearing. Regularity in (3) gives

\[
N(x,f(x))\in x^K R[[x]]^r.
\tag{11}
\]

For \(K\ge1\), write

\[
f_K(x)=\sum_{j=0}^{K-1}\binom{d/m}{j}x^j,
\qquad
S_K(x,y)=\sum_{i=0}^{m-1}y^{m-1-i}f_K(x)^i,
\tag{12}
\]
\[
r_K(x)=\frac{a(x)-f_K(x)^m}{x^K}\in B.
\tag{13}
\]

Because \(f-f_K\in x^K R[[x]]\), the finite vector \(N(x,f_K)\) is divisible by \(x^K\) in \(R[x]^r\). Define

\[
N_0(x)=\frac{N(x,f_K(x))}{x^K},
\]
\[
H(x,y)=\frac{N(x,y)-N(x,f_K(x))}{y-f_K(x)}.
\tag{14}
\]

The latter is a literal finite polynomial vector. For the actual cubic numerator,

\[
\boxed{H=C_1+C_2(y+f_K)+C_3(y^2+yf_K+f_K^2).}
\tag{15}
\]

The defining equation of \(E\) yields

\[
(y-f_K)S_K=a-f_K^m=x^K r_K.
\tag{16}
\]

Since \(S_K(0,1)=m\in R^\times\), it is invertible in \(A\). Equations (14)–(16) give the finite exact identity

\[
\boxed{
\frac{N(x,y)}{x^K}=N_0(x)+\frac{r_K(x)H(x,y)}{S_K(x,y)}
\quad\text{in }A^r.
}
\tag{17}
\]

In particular, with

\[
u_E=(1+x)y^2\in E^\times,
\quad V=S_K N_0+r_KH,
\quad D=u_E S_K,
\tag{18}
\]

the original regular source is represented exactly by

\[
\boxed{\mathscr X_s=\iota(V/D),\qquad D(0,1)=m.}
\tag{19}
\]

There is no \(\pi\)-division in this compiler. All scalar coefficients remain in \(\mathbb Z[1/m]\), apart from the original actual coefficient data. At \(K=0\), simply use \(V=N\), \(D=u_E\).

The vector \(V\) has degree at most \(m-1\) in \(y\): \(S_K\) has that degree and \(H\) has degree at most two. The denominator \(D\), and later relation entries, are reduced modulo \(y^m=a(x)\) when desired. This reduction only uses the fixed unit \(a(x)\).

### Constant source row is preserved exactly

For an appended source row \(x^K u_E T\) as in (6), the compiler gives

\[
N_0=(1+x)f_K^2T,\qquad
H=x^K(1+x)(y+f_K)T.
\]

Using (16), its compiled numerator is exactly

\[
\begin{aligned}
V_T&=(1+x)S_Kf_K^2T+x^Kr_K(1+x)(y+f_K)T\\
&=(1+x)S_K\bigl[f_K^2+(y-f_K)(y+f_K)\bigr]T\\
&=DT.
\end{aligned}
\tag{20}
\]

Therefore \(V_T/D=T\), as required. The compiler does not modify either original physical placement, first record, secondary record, or torsion modulus.

If a source row is specified only modulo a fixed modulus, choose its stated free representative and retain its modulus column. If regularity (11) holds only after some other state/source relation, the free-vector compiler does not yet apply. Actual finite witnesses for the negative Laurent coefficients must be retained, and an explicit comparison must justify a regular lift with the same original source. Dividing those witnesses by \(x^K\) is not an integral formal operation. For example, \(C=(\pi)\), \(N=\pi\), and \(K=1\) give a zero class modulo \(C\), but \(\pi/x\) has no witness \(\pi w=\pi/x\) with \(w\in R[[x]]\). Rational saturation, deletion of a source row, or the mere existence of the negative-coefficient witnesses is therefore insufficient. For the appended constants (6), (20) supplies exact free regularity directly.

## Exact branch-local source criterion

Let \(C(x,y):E^q\to E^r\) be a supplied finite matrix of actual whole-series state and source relations, and retain \(V,D\) from (18). Entries which already have branch-unit denominators can first be cleared by multiplying the entire equation by their common denominator.

Suppose the actual source, including its fixed original common clearing, is

\[
h_{\rm orig}=\pi^{-b}V/D.
\tag{21}
\]

To test the proposed extra scalar \(\pi^a\), including \(a=2\delta\) when the original two-dual clearing is \(c^2=\pi^{2\delta}\), form

\[
\widehat C=\pi^b D C,\qquad Q=\operatorname{coker}_E\widehat C,
\qquad v=[V]\in Q,
\]
\[
I_V=\operatorname{Ann}_E(v).
\tag{22}
\]

All original relation and source-modulus columns are multiplied by \(\pi^bD\) together. The target is not rescaled alone.

More generally, if the original relation matrix is \(C=C_0/D_C\), where \(C_0\) has entries in \(E\) and \(D_C(0,1)\) is a unit, use

\[
\widehat C=\pi^bD C_0,\qquad \widehat V=D_CV.
\tag{22a}
\]

All the statements below then use \(\widehat V\) in place of \(V\). This is multiplication of the complete original equation by \(\pi^b D D_C\); no source row or modulus is treated separately.

**Theorem.** The following conditions are equivalent:

1. \(\iota(C)w=\pi^a\iota(h_{\rm orig})\) for some \(w\in R[[x]]^q\).
2. \(\pi^a v=0\) in the finite local module \(Q_{\mathfrak p}\).
3. There are \(U\in E^q\) and \(g\in E\), with \(g(0,1)\in R^\times\), satisfying
   \[
   \boxed{\widehat C U=g\pi^a V.}
   \tag{23}
   \]
4. \((I_V:\pi^a)\not\subseteq\mathfrak p\).

**Proof.** The implication from (23) is the explicit integral formal witness \(w=\iota(U/g)\). Localization gives the equivalence with conditions 2 and 4. For condition 1 implies 2, truncate \(w\) modulo every \(x^N\), and use (10). This puts \(\pi^av\) in \(x^N Q_{\mathfrak p}\) for every \(N\). The ring \(A\) is Noetherian local and the module is finite. Krull intersection gives zero. The precise standard input is [Stacks Project, Lemma 10.51.4, tag 00IP](https://stacks.math.columbia.edu/tag/00IP). \(\square\)

The exact nonnegative uniform exponent is consequently

\[
\boxed{\kappa=\min\{a\ge0:(I_V:\pi^a)\not\subseteq\mathfrak p\}.}
\tag{24}
\]

It is infinite precisely when the stabilized saturation satisfies

\[
I_V:\pi^\infty\subseteq\mathfrak p.
\tag{25}
\]

The colon chain is finite because \(E\) is Noetherian. A finite negative certificate must supply the complete annihilator presentation, a stable colon equality, and generators whose evaluations at \((0,1)\) lie in \(\pi R\). A few failed candidate denominators or a bad norm determinant do not establish (25).

## Polynomial restriction of scalars

The theorem has a finite matrix implementation that retains the chosen branch rather than combining it with every other branch.

In the basis \(1,y,\ldots,y^{m-1}\), let \(T\in\operatorname{Mat}_m(B)\) be multiplication by \(y\):

\[
T e_j=e_{j+1}\ (0\le j<m-1),\qquad
T e_{m-1}=a(x)e_0.
\tag{26}
\]

For \(z=\sum_{j=0}^{m-1}z_j(x)y^j\in E\), define

\[
M(z)=\sum_{j=0}^{m-1}z_j(x)T^j.
\tag{27}
\]

Replace each entry of \(\widehat C\) by its multiplication block to obtain

\[
\mathcal C=\operatorname{Res}_{E/B}(\widehat C)
\in\operatorname{Mat}_{rm\times qm}(B).
\tag{28}
\]

The target must be treated as multiplication by an unknown branch denominator, not as a scalar base-ring denominator. Let

\[
\mathcal M_V=
\begin{pmatrix}M(V_1)\\\vdots\\M(V_r)\end{pmatrix}
\in\operatorname{Mat}_{rm\times m}(B).
\tag{29}
\]

Then (23) is exactly the finite syzygy problem

\[
\boxed{
\mathcal L_a
\binom{\mathbf U}{\mathbf g}=0,
\qquad
\mathcal L_a=[\,\mathcal C\mid-\pi^a\mathcal M_V\,].
}
\tag{30}
\]

Its denominator vector \(\mathbf g=(g_0,\ldots,g_{m-1})\) must obey

\[
\boxed{\varepsilon(\mathbf g):=\sum_{j=0}^{m-1}g_j(0)\in R^\times.}
\tag{31}
\]

This is the exact branch-unit test. The projection of the full syzygy module to its last \(m\) coordinates is the ideal \((I_V:\pi^a)\), viewed as a finite \(B\)-module. Given any complete finite generating set of those syzygies, a valid witness exists exactly when one of their denominator vectors has nonzero \(\varepsilon\) modulo \(\pi\). If all such values vanish, every integral linear combination also vanishes. Computing merely the kernel of the reduced matrix can create nonliftable syzygies; the actual integral syzygy module must be used.

For example, \([\pi\mid-x]\) reduces to the zero matrix at \((\pi,x)\), but its exact kernel is generated by \((x,\pi)\). No unit denominator is present, and the actual equation \(\pi w=x\) has no integral formal solution. The reduction alone would give a false certificate.

All entries of (30) have denominators only powers of \(1+x\) and already retained units in \(R\). Multiplying the *entire matrix* by a sufficiently large power of \(1+x\) gives a finite polynomial matrix over \(R[x]\). Any solution with denominators powers of \(1+x\) can also be multiplied by one common such power to make \(\mathbf U,\mathbf g\) polynomial, without changing (31). Thus a positive certificate can be checked using finitely many polynomial identities. Equivalently, check (23) by reduction modulo \(y^m-(1+x)^d\), clearing powers of \(1+x\) on the whole identity.

For two or more relation/source rows, the block construction does not mix their meanings: every original row produces its own \(m\)-row block, and every original torsion modulus column is sent through the same multiplication representation. The original prescribed scalar \(\pi^b\), two-dual factor, and all physical placement marks remain in (22) and (28).

## Why a norm is the wrong denominator

The explicit Taylor denominator (12) exhibits the problem on the actual scalar algebra. Since \(m\) is odd,

\[
\boxed{\operatorname{Norm}_{E/B}(S_K)
=(a-f_K^m)^{m-1}
=x^{K(m-1)}r_K^{m-1}.}
\tag{32}
\]

Indeed, (16) implies the norm identity after using
\(\operatorname{Norm}(y-f_K)=a-f_K^m\). The polynomial identity follows without inverting the right side. On the selected branch \(S_K(0,1)=m\) is a unit. At the other roots of \(y^m=1\) over \(x=0\), it vanishes. Norm replacement therefore introduces an \(x\)-factor coming from those other branches.

Already

\[
S_1=1+y+\cdots+y^{m-1},\qquad
\operatorname{Norm}(S_1)=(a-1)^{m-1}
\tag{33}
\]

shows the distinction. The selected equation \(S_1w=1\) has the integral formal solution \(1/S_1\). If one instead asks for a base-ring unit \(q(x)\) and a global identity \(S_1 U=q(x)\), no such unit exists. Evaluating at \(x=0\) in the nonzero free \(R\)-algebra \(R[y]/S_1\) forces \(q(0)=0\). Multiplying the target by any power of \(\pi\) does not fix this false all-branch demand, since that algebra is \(R\)-torsion-free.

Thus the rank-\(m\) matrix in (28) is a computational representation, not an instruction to discard the last \(m\)-component denominator and replace it by a scalar. The evaluation functional (31) is indispensable.

## Exact scalar check

Take \(m=5\), \(d=-1\), \(K=2\), and the source-shaped numerator

\[
N=y-1+x/5,\qquad u_E=(1+x)y^2.
\tag{34}
\]

This is an algebraic compiler example with the same scalar form, not an asserted VOA coefficient choice. Here

\[
f_2=1-x/5,\qquad N(x,f_2)=0,\qquad H=1,
\]
\[
r_2=\frac{\frac35-\frac8{25}x+\frac9{125}x^2-\frac{24}{3125}x^3+\frac1{3125}x^4}{1+x}.
\tag{35}
\]

The compiler gives

\[
\frac{f-1+x/5}{x^2(1+x)f^2}
=\iota\!\left(\frac{r_2}{u_ES_2}\right),
\qquad (u_ES_2)(0,1)=5.
\tag{36}
\]

Its constant coefficient is \(3/25\), integral at both relevant primes. Meanwhile \(\operatorname{Norm}(S_2)=x^8r_2^4\). Exact rational polynomial multiplication checked (35), the origin denominator, and the absence of denominators divisible by two or three. This verifies the new scalar compiler, not a divisibility test on a VOA family.

The reproducible [batch checker](../script/check-source-identity.py) extends this to six actual-phase parameter choices, both linear and cubic algebraic numerator fixtures, the exact augmented constant row, independent formal substitution, and multiplication-matrix norm checks. Its [record](../output/source-identity-check.json) also confirms rejection after changing the compiled numerator. Formal coefficient comparisons are additional sign and indexing checks; the all-order assertion is the exact finite identity (16)–(19).

## Scope and next step

The scalar branch and apparent pole are now handled by explicit finite identities (17)–(20). Given a finite actual family of phase-dependent physical relations, its whole-series original-source test is exactly the finite polynomial syzygy criterion (30)–(31), with the conductor fixed by (24). This allows the branch denominator arising naturally from the actual fractional source, even when norm-based or whole-carrier determinant tests fail.

The unresolved input is still an actual coupled relation matrix with the required selected certificate at the original normalization. The known fractional-star formulas retain operator paths through nontrivial charged sectors; no bound for these paths follows from the unit scalar denominator. A neutral contraction of the two original dual sources, if supplied, must be entered with its actual mode maps and source rows, not declared integral from this scalar argument.

For constant relation modules, the inherited unit coefficient extractor already gives the finite boundary equivalence. This note adds no stronger span assertion in that case. Its new use is an exact algebraic certificate on the chosen branch for the complete phase-dependent state/source presentation. The original uncompiled shifted state family may have infinite span, and the primitive magnetic source remains distinct from the complete physical defect. The universal Lin–Pei proposition is still unresolved.

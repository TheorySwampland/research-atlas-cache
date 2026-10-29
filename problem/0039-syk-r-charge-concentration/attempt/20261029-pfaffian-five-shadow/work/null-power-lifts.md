# Exact second and third singular-power lifts in the critical b=2 module

Date: 2026-10-29. Status: the full polynomial parametrizations below
are proved uniformly in depth. They preserve the actual Cartan
relation module. No actual compound-source exclusion follows from
their dimensions alone.

## 1. The literal lift problem

Keep \(M=M_{a,2}\), \(n=s+1\ge2\), \(S=\mathbb C[x,y,z]\),
and \(G=\operatorname{Sym}^2H\). The critical space is free:

\[
M_{n-1}=S_{n-1}\otimes G.
\tag{1.1}
\]

Write the complete relation map as

\[
\mathcal C:S(-n)\otimes F\longrightarrow S\otimes G,
\qquad
F=\operatorname{Sym}^{2n+2}H,
\qquad\mathcal C\epsilon_j=R_j,
\tag{1.2}
\]

where

\[
(x+2ty+t^2z)^n(e+tf)^2=\sum_{j=0}^{2n+2}t^jR_j.
\tag{1.3}
\]

The first relation syzygy occurs at degree \(n+3\). Hence
\(\mathcal C\) is injective in all output degrees at most
\(n+2\). All statements use the complete relation space \(F\).

For \(m=1,2,3\), a critical vector \(\beta\) satisfies
\(x^m\beta=0\) in \(M\) if and only if there is a unique

\[
u\in S_{m-1}\otimes F,
\qquad x^m\beta=\mathcal C u
\quad\text{in the free polynomial presentation}.
\tag{1.4}
\]

Thus \(\ker x^m\) is identified exactly with those relation
vectors \(u\) for which \(\mathcal C u\) is divisible by
\(x^m\), and its actual representative is

\[
\boxed{\beta=\mathcal C u/x^m.}
\tag{1.5}
\]

Division in (1.5) is polynomial division of a proven divisible
expression. It does not invert an exterior multiplication map.

Put \(R=\mathbb C[y,z]\), expand
\(\mathcal C=\sum_{j\ge0}x^j\mathcal C_j\), and write

\[
u=u_0+xu_1+\cdots+x^{m-1}u_{m-1},
\qquad u_i\in R_{m-1-i}\otimes F.
\tag{1.6}
\]

The exact divisibility equations are

\[
\sum_{i=0}^{t}\mathcal C_{t-i}u_i=0,
\qquad 0\le t<m.
\tag{1.7}
\]

Their solutions for \(m=2,3\) are given explicitly below.

## 2. Two small but complete specialized-Cartan facts

The first \(n\) columns of \(\mathcal C_0\), indexed
\(0,\ldots,n-1\), vanish. Its other columns are the
coefficients of

\[
(2y+tz)^n(e+tf)^2.
\tag{2.1}
\]

The complete null-window proof gives no active-column syzygy
of coefficient degree at most two; its first possible degree
is three. It follows that

\[
\mathcal C_0u=0,\quad\deg u\le2
\quad\Longrightarrow\quad
u\in\bigoplus_{j=0}^{n-1}R\epsilon_j.
\tag{2.2}
\]

We also need the following more specific assertion.

**Lemma 2.1.** If an active-column vector has coefficient
degree one and its image under \(\mathcal C_0\) contains
only the generator \(e^2\), then it is supported only in
column \(\epsilon_n\). At coefficient degree zero, an image
containing only \(e^2,ef\) is supported only in
\(\epsilon_n,\epsilon_{n+1}\).

**Proof.** Set \(v=2y\) temporarily. Number the active
columns by \(k=0,\ldots,n+2\), and write their degree-one
coefficients as \(a_kv+b_kz\). The vanishing \(f^2\)
and \(ef\) rows gives, respectively,

\[
\binom nm a_{m+2}+\binom n{m-1}b_{m+1}=0,
\qquad
\binom nm a_{m+1}+\binom n{m-1}b_m=0,
\tag{2.3}
\]

with out-of-range terms zero. The endpoint equations give
\(a_1=a_2=b_{n+1}=b_{n+2}=0\). For \(1\le m\le n-1\),
the two formulas for \(a_{m+2}\) have respective ratios
\(-m/(n-m+1)\) and \(-(m+1)/(n-m)\). They are unequal,
so \(b_{m+1}=0\). The remaining endpoint and recurrence
equations then force all \(a_k,b_k\) with \(k\ge1\) to
vanish. Only \(a_0,b_0\) remain.

At degree zero, the \(f^2\) entries of columns \(k\ge2\)
are nonzero multiples of distinct monomials, so no such
column can occur if that row is zero. This proves the
second assertion. The same observation shows that a
constant-column image containing only \(e^2\) uses only
\(\epsilon_n\). \(\square\)

## 3. Complete second-power parametrization

**Theorem 3.1.** Every vector in
\(\ker[x^2:M_{n-1}\to M_{n+1}]\) has the unique form
\(\beta=\mathcal C(u_0+xu_1)/x^2\), where

\[
u_0=\sum_{j=0}^{n-2}\ell_j(y,z)\epsilon_j
       +a y\epsilon_{n-1},
\qquad \ell_j\in R_1,
\tag{3.1}
\]

\[
u_1=\sum_{j=0}^{n-1}c_j\epsilon_j
       -\frac{na}{2}\epsilon_n.
\tag{3.2}
\]

The \(\ell_j,a,c_j\) are arbitrary. In particular,

\[
\boxed{\dim\ker[x^2:M_{n-1}\to M_{n+1}]=3n-1.}
\tag{3.3}
\]

**Proof.** Equation \(\mathcal C_0u_0=0\) and (2.2)
put \(u_0\) in the first \(n\) columns. Among these
columns only the last contributes to \(\mathcal C_1\):

\[
\mathcal C_1\epsilon_{n-1}=n(2y)^{n-1}e^2.
\tag{3.4}
\]

Thus \(\mathcal C_0u_1+\mathcal C_1u_0=0\) asks for a
constant-column image containing only \(e^2\). Lemma 2.1
forces the coefficient of \(\epsilon_{n-1}\) in \(u_0\)
to be \(ay\), and its active cancellation is exactly
\(-na\epsilon_n/2\). Every vanishing column in \(u_1\)
is free. This gives (3.1)--(3.2).

Conversely those equations make both Taylor coefficients
in (1.7) vanish. Uniqueness is supplied by (1.4).
Counting parameters gives \(2(n-1)+1+n=3n-1\).
\(\square\)

Equivalently the whole kernel is spanned by the independent
polynomial vectors

\[
\frac{R_j}{x}\ (0\le j<n),\qquad
\frac{yR_j}{x^2},\frac{zR_j}{x^2}\ (0\le j<n-1),
\qquad
\frac{yR_{n-1}-(n/2)xR_n}{x^2}.
\tag{3.5}
\]

The divisibility and independence of the last vector are
part of the theorem, rather than a formal use of a body
inverse.

## 4. Complete third-power parametrization

**Theorem 4.1.** Every vector in
\(\ker[x^3:M_{n-1}\to M_{n+2}]\) has the unique form
\(\beta=\mathcal C(u_0+xu_1+x^2u_2)/x^3\), where

\[
u_0=\sum_{j=0}^{n-3}P_j(y,z)\epsilon_j
       +(Ay^2+Byz)\epsilon_{n-2}
       +ay^2\epsilon_{n-1},
\qquad P_j\in R_2,
\tag{4.1}
\]

\[
\begin{split}
u_1={}&\sum_{j=0}^{n-2}\ell_j(y,z)\epsilon_j
 +\left(uy-\frac{(n-1)B+a}{4}z\right)\epsilon_{n-1}
 -\frac{na}{2}y\epsilon_n,
\qquad\ell_j\in R_1,
\end{split}
\tag{4.2}
\]

\[
u_2=\sum_{j=0}^{n-1}c_j\epsilon_j
 -\frac n4\left(2u+\frac{n-1}{2}A\right)\epsilon_n
 +\frac{n(n+1)}8a\epsilon_{n+1}.
\tag{4.3}
\]

Every displayed parameter is arbitrary. At \(n=2\), the
sum of \(P_j\)'s is empty. Consequently

\[
\boxed{\dim\ker[x^3:M_{n-1}\to M_{n+2}]=6n-4.}
\tag{4.4}
\]

**Proof.** The first Taylor equation and (2.2) give
\(u_0=\sum_{j<n}p_j\epsilon_j\) with \(p_j\in R_2\).
The second Taylor equation has an image containing only
\(e^2\). Lemma 2.1 therefore gives

\[
p_{n-1}=y\ell,\qquad
u_1=\sum_{j<n}r_j\epsilon_j-\frac n2\ell\epsilon_n,
\qquad \ell,r_j\in R_1.
\tag{4.5}
\]

Set \(p=p_{n-2}\), \(r=r_{n-1}\). The needed relation
Taylor coefficients are read literally from (1.3):

\[
\begin{split}
\mathcal C_1\epsilon_n
 &=n\left((n-1)(2y)^{n-2}ze^2+2(2y)^{n-1}ef\right),\\
\mathcal C_2\epsilon_{n-2}
 &=\binom n2(2y)^{n-2}e^2,\\
\mathcal C_2\epsilon_{n-1}
 &=\binom n2\left((n-2)(2y)^{n-3}ze^2
                         +2(2y)^{n-2}ef\right).
\end{split}
\tag{4.6}
\]

The term with factor \(n-2\) is zero at \(n=2\), with
no negative power used. Substituting (4.5)--(4.6), the
third Taylor equation becomes \(\mathcal C_0u_2=-T\),
where

\[
\begin{split}
T=n(2y)^{n-2}\biggl[
&\left(2yr+\frac{n-1}{2}p
       -\frac{(n-1)(n+2)}4\ell z\right)e^2\\
&-(n+1)y\ell\,ef\biggr].
\end{split}
\tag{4.7}
\]

By the constant-column part of Lemma 2.1, this must be a
combination of

\[
\mathcal C_0\epsilon_n=(2y)^ne^2,\qquad
\mathcal C_0\epsilon_{n+1}
=n(2y)^{n-1}ze^2+2(2y)^nef.
\tag{4.8}
\]

The \(ef\) coefficient forces \(\ell=ay\), with
coefficient \(-n(n+1)a/8\) of the second vector in
\(T\). Subtracting this contribution leaves the
\(e^2\) coefficient

\[
n(2y)^{n-2}
\left(2yr+\frac{n-1}{2}p+\frac a2yz\right).
\tag{4.9}
\]

For (4.9) to be a constant multiple of \((2y)^n\), one
must have exactly

\[
p=Ay^2+Byz,\qquad
r=uy-\frac{(n-1)B+a}{4}z.
\tag{4.10}
\]

The remaining constant multiple in \(T\) is
\(\frac n4(2u+(n-1)A/2)\). Its negative and the
negative of the previous \(ef\) coefficient are precisely
the active terms in (4.3). All the vanishing columns of
\(u_2\), and all lower untouched columns in \(u_0,u_1\),
remain free. This proves (4.1)--(4.3), including the
converse by direct substitution in (1.7).

The parameter count is

\[
3(n-2)+2+1+2(n-1)+1+n=6n-4,
\]

and uniqueness again follows from (1.4). \(\square\)

## 5. What this gives for actual residual equations

The full singular-divisibility classification in
[middle-divisibility.md](middle-divisibility.md) shows that
an allowed transverse tangent can give \(\phi=x\beta\)
with \(x^2\beta\ne0\), \(x^3\beta=0\). Theorem 4.1
parametrizes all these possible critical lifts without
discarding their second iterate. Theorem 3.1 supplies the
shorter lift space for the permitted reduced secants and
the tangent directions contained in \(x=0\).

For a literal raw source
\(A\otimes\alpha+B\otimes\beta\), its coefficients at
critical degree have no presentation ambiguity. After
substituting either parametrization, the entire raw
equation is exactly

\[
(\Lambda^2\Omega)A\,\alpha+
(\Lambda^2\Omega)B\,\beta=\mathcal C v,
\qquad
v\in\Lambda^2U^*\otimes S_1\otimes F.
\tag{5.1}
\]

The relation vector \(v\) is unique, because the output
degree is \(n+1<n+3\). Thus these coordinates retain the
full actual target relations and can be used in a source
or incidence argument without replacing them by a
dimension-matched independent matrix.

One cannot multiply (5.1) by extra powers of \(x\) and
then cancel \(\mathcal C\) without checking its new
degree: at degree \(n+3\) its actual first syzygies begin.
The proofs above exploit only the verified injective
degrees and make no cancellation beyond them.

Full symplectic multiplicities tensor with the spaces and
maps above. None of the dimension formulas, by itself,
proves an actual raw kernel empty or gives the dimension
of a full eta coefficient-span stratum. Eta boundaries,
spectator terms, incoming images and higher corrected
differentials are untouched. All arguments are uniform
symbolic identities, with no finite physical-parameter
rank tests.

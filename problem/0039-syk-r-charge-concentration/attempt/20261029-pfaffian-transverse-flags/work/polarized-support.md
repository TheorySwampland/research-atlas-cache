# Low-rank polarized kernels and their endpoint support flags

Date: 2026-10-29. Status: the Hankel classification, endpoint
strata, and support-hyperplane formulas below are proved uniformly.
They describe necessary auxiliary conditions; the complete actual
five-equation system and eta incidence are separate requirements.

## 1. The exact Hankel matrix, with no coefficient independence assumption

Use the actual constant-corank-one binary pencil and Pfaffian basis
from [the preceding polarized-kernel proof](../../20261029-pfaffian-five-shadow/work/polarized-binary-kernel.md).
Its kernel consists of

\[
C=\sum_{j=0}^{h-1}a_j C_j,\qquad
C_j=\sum_{i=\max(0,2j+1-h)}^j
(-1)^i f_i\wedge f_{2j+1-i}.
\tag{1.1}
\]

Put \(e_i=f_{2i}\), \(o_j=f_{2j+1}\), and write
\(F=E\oplus O\) for their two spans. Reversing the order of
an odd-even pair in (1.1) cancels its minus sign. Consequently

\[
\boxed{C=\sum_{i,j}a_{i+j}e_i\wedge o_j,\qquad
[C]_{E\oplus O}=\begin{pmatrix}0&H\\-H^{\mathsf T}&0\end{pmatrix},
\quad H_{ij}=a_{i+j}.}
\tag{1.2}
\]

The sizes and degree are

\[
\begin{array}{c|c|c|c}
h&\dim E&\dim O&N:=h-1\\\hline
2d&d+1&d&2d-1\\
2d+1&d+1&d+1&2d.
\end{array}
\tag{1.3}
\]

In particular

\[
\operatorname{rank}C=2\operatorname{rank}H,\qquad
\operatorname{supp}C=\operatorname{col}H\oplus
\operatorname{row}H.
\tag{1.4}
\]

The even-odd decomposition is attached to the two endpoints of
the polarized pencil. A change of those endpoints changes this
basis and the other coefficients of the same actual net together.

## 2. An elementary binary apolar lemma

Let \(R=\mathbb C[s,t]\), and let
\(0\ne\lambda\in R_N^*\). Its annihilator in degree \(k\)
is

\[
I_k=\{g\in R_k:\lambda(gR_{N-k})=0\}\quad(0\le k\le N),
\qquad I_k=R_k\quad(k>N).
\tag{2.1}
\]

These spaces form a homogeneous ideal. Let \(t_0\) be its
first nonzero degree and choose \(0\ne g\in I_{t_0}\).

**Lemma 2.1.** If \(t_0\le (N+1)/2\), then

\[
I_k=gR_{k-t_0}\qquad
t_0\le k\le N+1-t_0.
\tag{2.2}
\]

In particular \(I_{t_0}=\mathbb Cg\).

**Proof.** Suppose \(f\in I_k\) is not divisible by \(g\),
where \(k\le N+1-t_0\). Let
\(d_0=\gcd(g,f)\) have degree \(e<t_0\). The coprime
forms \(g/d_0,f/d_0\), of degrees \(t_0-e,k-e\), generate
all forms in degrees at least \(t_0+k-2e-1\).

Here is a direct verification of that elementary assertion. For
coprime binary forms of degrees \(a,b\), the map

\[
R_{b-1}\oplus R_{a-1}\longrightarrow R_{a+b-1},
\qquad(v,w)\longmapsto vg+wf
\tag{2.3}
\]

has zero kernel: a relation forces the first multiplier to be
divisible by the degree-\(b\) form \(f\), which is impossible
in degree \(b-1\). The two sides have the same dimension,
so the map is onto. Multiplication gives every higher degree.

It follows that \((g,f)_N=d_0R_{N-e}\), since
\(t_0+k-e-1\le N\). As \((g,f)\subset I\), this puts
\(d_0\) in \(I_e\), contradicting minimality of \(t_0\).
Thus every \(f\) is divisible by \(g\), which proves (2.2).
\(\square\)

The argument is entirely at the level of the fixed actual
Hankel coefficient vector. It invokes no approximation by a
generic sequence and no numerical Hankel-rank experiment.

## 3. Unique support schemes for every deficient middle rank

Define the moment functional by

\[
\lambda(s^{N-k}t^k)=a_k.
\tag{3.1}
\]

Then \(H\) is precisely the pairing matrix for
\(R_A\times R_B\to\mathbb C\), where

\[
(A,B)=(d,d-1)\quad(h=2d),\qquad
(A,B)=(d,d)\quad(h=2d+1).
\tag{3.2}
\]

**Theorem 3.1.** Suppose

\[
\begin{cases}
\operatorname{rank}H=r\le d-1,&h=2d,\\
\operatorname{rank}H=r\le d,&h=2d+1.
\end{cases}
\tag{3.3}
\]

There is a unique nonzero binary form \(g\) of degree \(r\),
up to scale, with

\[
I_k=gR_{k-r}\quad(r\le k\le N+1-r).
\tag{3.4}
\]

Let \(\Gamma=V(g)\subset\mathbb P^1\), with its full
length-\(r\) scheme structure. The support of \(C\) is

\[
\boxed{S_\Gamma:=\operatorname{supp}C
=\langle\nu_A(\Gamma)\rangle_E
\oplus\langle\nu_B(\Gamma)\rangle_O.}
\tag{3.5}
\]

Both summands have dimension \(r\). In particular the support
depends only on \(\Gamma\), not on the nondegenerate weights
of \(\lambda\) on that scheme.

**Proof.** A deficient middle matrix gives a nonzero kernel in
degree \(B\), so the first annihilator degree \(t_0\) is at
most \(B\). Lemma 2.1 applies. At degree \(B\), it says
\(\dim R_B/I_B=t_0\). This quotient dimension is exactly
\(\operatorname{rank}H=r\), proving \(t_0=r\) and (3.4).
The row and column kernels are \(I_B,I_A\). Their annihilators
in the respective dual spaces are the scheme spans in (3.5).
This proves the support formula and uniqueness. \(\square\)

For each length-\(r\) scheme, the functionals annihilating
\(gR_{N-r}\) form an \(r\)-dimensional vector space. Those
having rank \(r\) form a nonempty open subset. To verify
nonemptiness even for nonreduced schemes, choose an affine chart
containing the scheme and let \(g\) be monic there. On
\(\mathbb C[t]/(g)\), take the functional extracting the
coefficient of \(t^{r-1}\) in the remainder. Its multiplication
pairing is nondegenerate: if a nonzero representative has degree
\(j<r\), multiplication by \(t^{r-1-j}\) detects its leading
coefficient without reduction. The two middle evaluation maps
surject onto this algebra, so the corresponding matrix has rank
\(r\).

Thus the exact projective rank-\(2r\) stratum in (3.3) has
dimension

\[
r+(r-1)=2r-1.
\tag{3.6}
\]

Its support family has dimension \(r\). These statements
describe the rank stratum and its support family; no stronger
scheme-theoretic identification of a determinantal ideal is needed.

## 4. Endpoint support is exactly a root of the annihilator

Let \(u=f_h\), the Pfaffian endpoint which is the radical of
the actual endpoint matrix \(Z\). It is \(e_d\) when
\(h=2d\), and \(o_d\) when \(h=2d+1\). In the binary
dual description it is evaluation at \(\infty=[0:1]\).

**Corollary 4.1.** Under (3.3),

\[
\boxed{u\in\operatorname{supp}C
\quad\Longleftrightarrow\quad\infty\in\Gamma.}
\tag{4.1}
\]

Indeed, evaluation at infinity annihilates
\(gR_{d-r}\) exactly when \(g(\infty)=0\); here
\(d\ge r\). Therefore the endpoint-containing projective
rank-\(2r\) stratum has dimension \(2r-2\), and its support
family has dimension \(r-1\).

For the actual response-seven restrictions proved previously,
this gives

\[
\begin{array}{c|c|c|c}
\text{range}&\operatorname{rank}C&
\dim\{[C]:u\in\operatorname{supp}C\}&
\dim\{\operatorname{supp}C:u\in\operatorname{supp}C\}\\\hline
h\text{ even},\ h\ge6&4&2&1\\
h\text{ odd},\ h\ge7&6&4&2.
\end{array}
\tag{4.2}
\]

The second row uses the following consequence of the old sandwich
identity. If the transverse radical \(R\) has dimension two,
\(\operatorname{rank}C=6\), and the image of \(C\) on
\(F/R\) has rank at most two, then \(R\subset S=\operatorname{supp}C\).
Otherwise quotienting by \(R\cap S\), of dimension at most
one, could lower rank by at most two. The quotient bivector is
nonzero since rank six cannot drop to zero under a two-dimensional
quotient. If its support contains the image of \(u\), as the
actual sandwich identity requires when \(Mu\ne0\), then
\(u\in S+R=S\). This establishes the endpoint hypothesis.

For \(h=5\), the rank-six Hankel matrix is the full-rank
three-by-three matrix. Theorem 3.1 does not apply to that stratum:
there is no unique cubic support scheme. This exceptional case
must be retained explicitly.

## 5. Complete rank-four endpoint formulas

Assume that rank four lies in (3.3), so in particular this applies
to every \(h\ge5\). Put \(N=h-1\). If
\(\Gamma=\{\infty,\tau\}\), where \(\tau\in\mathbb A^1\)
is finite and the points are distinct, the exact coefficients are

\[
a_k=A\tau^k+B\,\mathbf 1_{k=N},\qquad AB\ne0.
\tag{5.1}
\]

Write

\[
E(\tau)=\sum_{i=0}^{A_0}\tau^i e_i,\qquad
O(\tau)=\sum_{j=0}^{B_0}\tau^j o_j,
\quad(A_0,B_0)=
\begin{cases}
(d,d-1),&h=2d,\\
(d,d),&h=2d+1.
\end{cases}
\tag{5.2}
\]

Here the dimension symbols \(A_0,B_0\), unlike the scalar
weights \(A,B\) in (5.1), are fixed by \(h\). Formula (1.2)
becomes

\[
C=A E(\tau)\wedge O(\tau)
+B e_{A_0}\wedge o_{B_0}.
\tag{5.3}
\]

If \(\Gamma=2\infty\), the exact coefficients are

\[
a_{N-1}=B\ne0,\qquad a_N=A,
\qquad a_k=0\quad(k<N-1).
\tag{5.4}
\]

Thus

\[
C=B(e_{A_0-1}\wedge o_{B_0}
+e_{A_0}\wedge o_{B_0-1})
+A e_{A_0}\wedge o_{B_0}.
\tag{5.5}
\]

These exhaust all rank-four vectors whose support contains the
endpoint. They include the repeated-point limit and the zero
finite parameter; neither is discarded.

## 6. A weight-independent three-space for the radical line

Let \(S=\operatorname{supp}C\), for a rank-four vector in
Section 5, and let \(\omega_C\) be the inverse symplectic form
on \(S\). Define

\[
H_\Gamma=\{v\in S:\omega_C(u,v)=0\}.
\tag{6.1}
\]

Despite the dependence of \(\omega_C\) on the weights,
\(H_\Gamma\) is independent of those weights. The formulas are

\[
\boxed{
\begin{aligned}
H_{\{\infty,\tau\}}
&=\langle u,E(\tau),O(\tau)\rangle,\\
H_{2\infty}
&=\langle f_{h-2},f_{h-1},f_h\rangle.
\end{aligned}}
\tag{6.2}
\]

For (5.3), the two wedge planes are complementary, and the inverse
form pairs \(u\) only with the other endpoint vector. Its
orthogonal hyperplane is consequently the first three-space in
(6.2). For (5.5), use its two-by-two nonzero Hankel block

\[
\begin{pmatrix}0&B\\B&A\end{pmatrix}^{-1}
=\begin{pmatrix}-A/B^2&1/B\\1/B&0\end{pmatrix}.
\tag{6.3}
\]

Pairing with \(u\), which is the last vector of one parity,
excludes only the penultimate vector of the opposite parity. The
three remaining basis vectors are precisely those in (6.2).

The repeated-point formula is also the Grassmannian limit of
the first one: subtract the leading endpoint term of
\(E(\tau)\) or \(O(\tau)\) before letting \(\tau\to\infty\).
In particular

\[
\dim\bigcup_{\Gamma\ni\infty,\ \ell(\Gamma)=2}
\mathbb P(H_\Gamma)\le3.
\tag{6.4}
\]

This dimension bound includes all weights and all nonreduced
limits. It is not the larger bound obtained by adding a free
weight parameter to each radical-line choice.

For a line \(R\subset S\), the support of the image of
\(C\) on \(S/R\) is

\[
R^{\perp_{\omega_C}}/R.
\tag{6.5}
\]

To check (6.5), identify a bivector with its map from the dual
space. A functional on the quotient is a functional vanishing
on \(R\); its image under \(C\) is the inverse-form orthogonal
of \(R\), modulo \(R\). Thus, when \(u\notin R\), the
quotient support contains the image of \(u\) if and only if
\(R\subset H_\Gamma\).

In the odd-dimensional transverse-space case, the old actual
sandwich theorem already forces a radical line \(R\subset S\),
\(u\in S\), and a rank-two quotient containing the image of
\(u\). Consequently it gives the stronger necessary condition

\[
\boxed{R\in\mathbb P(H_\Gamma)\setminus\{[u]\}
\quad\text{for some length-two }\Gamma\ni\infty.}
\tag{6.6}
\]

In an actual-net incidence, \(R\) is the radical of the same
transverse matrix that occurs in the other four equations.
Equations (6.4)--(6.6) are descriptions of its allowed locus for
a fixed binary pencil and endpoint; they do not replace that
matrix by an independently chosen flag.

## 7. Scope of the result

The formulas above retain all auxiliary coefficients of the
polarized kernel, every nonreduced support scheme, and all low
rank strata within (3.3). In particular they prove, rather than
assume, the small support family required by the transverse
incidence route.

They do not alone prove injectivity of the five actual equations.
The transverse incidence has to vary the body coefficient plane
with its correct parameter dimension and retain the first two
equations and all unused blocks. The \(h=5\) maximal-rank
exception must not be folded into the unique-support-scheme
argument. The scalar channels, higher positive-label depths,
lower response ranks, higher tensor coefficient ranks, full
fourth and third eta shadows, primitive corrections and all higher
corrected differentials remain outside this auxiliary theorem.

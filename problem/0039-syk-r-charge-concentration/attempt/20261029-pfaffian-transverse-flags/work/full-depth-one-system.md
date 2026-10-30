# The unused equations impose transverse complement conditions

Date: 2026-10-29. Status: the deterministic identities and the
fiber-codimension theorem below are proved. Their application to
the complete incidence count is recorded separately in this attempt.

This note uses the two exact depth-one \(b=2\) systems from
[the preceding body classification](../../20261029-pfaffian-five-shadow/work/five-shadow-planes.md),
not independently chosen compound coefficients. It retains the
arbitrary skew blocks of both binary matrices and of their transverse
matrix. The new ingredient is the part of the **first and second**
equations that was not used in
[the preceding transverse calculation](../../20261029-pfaffian-five-shadow/work/transverse-binary-residual.md).

## 1. The complete system and a binary normalization

Write \(X=\Omega_x\), \(Y=\Omega_y\), \(Z=\Omega_z\), and use
\(\mathcal P(X,Y)\) for the literal coefficient of \(xy\) in
\(\Lambda^2(xX+yY)\). For \(\epsilon\in\{0,1\}\), the
source is \(B\otimes\beta+C\otimes(\delta+\epsilon\alpha)\).
Its complete raw equation is

\[
\begin{aligned}
-4\mathcal P(X,Y)B+(8\Lambda^2X+\epsilon\Lambda^2Y)C&=0,\\
-(4\mathcal P(X,Z)+\tfrac32\Lambda^2Y)B
+(\tfrac43\mathcal P(X,Y)+\epsilon\mathcal P(Y,Z))C&=0,\\
(\epsilon\Lambda^2Z-\tfrac53\mathcal P(X,Z))C&=0,\\
\mathcal P(Y,Z)B-(2\mathcal P(X,Z)+\tfrac13\Lambda^2Y)C&=0,\\
(\Lambda^2Z)B-\tfrac13\mathcal P(Y,Z)C&=0.
\end{aligned}
\tag{1.1}
\]

Set

\[
E=\frac\epsilon2Z-\frac53X,
\qquad X=\frac{3\epsilon}{10}Z-\frac35E.
\tag{1.2}
\]

The third equation is \(\mathcal P(E,Z)C=0\). Assume that
the actual binary pencil spanned by \(E,Z\) has constant
corank one on \(U\), where \(\dim U=2h+1\). The
[polarized-kernel theorem](../../20261029-pfaffian-five-shadow/work/polarized-binary-kernel.md)
puts \(C\) in \(\Lambda^2F\), where \(F\) is the full
\((h+1)\)-dimensional span of the binary Pfaffian curve.

Choose the Pfaffian coefficient basis and a complement \(G\)
as in that theorem. With \(m=h+1\), write

\[
Z=\begin{pmatrix}0&-D_0^{\mathsf T}\\D_0&K_0\end{pmatrix},
\quad
E=\begin{pmatrix}0&-D_1^{\mathsf T}\\D_1&K_1\end{pmatrix},
\quad
D_0=(I_h\ \ 0),\quad D_1=(0\ \ I_h),
\tag{1.3}
\]

where \(K_0,K_1\) are arbitrary skew \(h\)-by-\(h\)
matrices. The transverse matrix is

\[
Y=\begin{pmatrix}M&-T^{\mathsf T}\\T&K\end{pmatrix},
\qquad M^{\mathsf T}=-M,\quad K^{\mathsf T}=-K.
\tag{1.4}
\]

The three blocks \(M,T,K\) are freely variable once the
binary pencil is fixed. Put

\[
u=f_h,\qquad a=Mu,\qquad R=\ker M,
\tag{1.5}
\]

and assume \(a\ne0\). This is guaranteed, simultaneously for
the required point-line flags, by the inherited actual-net open.
All products below use the skew-matrix convention
\((\Lambda^2Z)B=ZBZ^{\mathsf T}\).

Let \(S\) denote the regular nilpotent shift on coordinate
columns of length \(m\):

\[
S f_i^*=f_{i+1}^*\quad(0\le i<h),\qquad S f_h^*=0.
\tag{1.6}
\]

In these coordinates \(D_1^{\mathsf T}=S D_0^{\mathsf T}\).
This is a statement in the basis of the same actual pencil.
The shift is not an independent endomorphism of the original net.

## 2. The last two equations, including the lost endpoint condition

The \(F^*\wedge F^*\) block of the last equation of (1.1)
forces \(B_{GG}=0\), because \(\Lambda^2D_0^{\mathsf T}\)
is injective. Therefore write

\[
B=\begin{pmatrix}A&b\\-b^{\mathsf T}&0\end{pmatrix},
\qquad A^{\mathsf T}=-A.
\tag{2.1}
\]

Its \(F^*\otimes G^*\) block gives

\[
Q:=D_0^{\mathsf T}b^{\mathsf T}
=\frac13MC+v u^{\mathsf T}
\tag{2.2}
\]

for a coordinate column \(v\in F^*\). The penultimate
equation, in its \(F^*\wedge F^*\) block, gives

\[
-M Q^{\mathsf T}+Q M^{\mathsf T}=\frac13N,
\qquad N:=MCM^{\mathsf T}.
\tag{2.3}
\]

Substituting (2.2) yields the preceding sandwich identity

\[
\boxed{N=3(av^{\mathsf T}-va^{\mathsf T}).}
\tag{2.4}
\]

The last row of \(Q=D_0^{\mathsf T}b^{\mathsf T}\) is zero.
This also retains the endpoint condition

\[
\boxed{Ca=-3(u^{\mathsf T}v)u.}
\tag{2.5}
\]

Indeed \(u^{\mathsf T}M=-a^{\mathsf T}\), so the last row
of (2.2) gives \(a^{\mathsf T}C=3(u^{\mathsf T}v)u^{\mathsf T}\),
whose transpose is (2.5).

Finally, transposing (2.2), multiplying on the left by \(M\),
and using \(D_0D_0^{\mathsf T}=I_h\), gives

\[
\begin{aligned}
Mb
&=\left(-\frac13N+av^{\mathsf T}\right)D_0^{\mathsf T}\\
&=v(D_0a)^{\mathsf T}.
\end{aligned}
\tag{2.6}
\]

This exact rank-one factorization is the reason the transverse
complement block can be controlled below.

## 3. The first equation fixes the apparent v freedom

The sandwich identity alone fixes \(v\) only modulo
\(\mathbb Ca\). That freedom must not be discarded in an
incidence count. The first equation of (1.1) removes it.

Put \(J=D_1^{\mathsf T}b^{\mathsf T}=SQ\). Its
\(F^*\wedge F^*\) response is

\[
(\mathcal P(E,Y)B)_{FF}=-M J^{\mathsf T}+J M^{\mathsf T}.
\tag{3.1}
\]

The \(F^*\wedge F^*\) block of the first equation, together
with the penultimate equation and (1.2), says exactly

\[
-M J^{\mathsf T}+J M^{\mathsf T}=-\frac\epsilon4N.
\tag{3.2}
\]

For clarity, the first block before substitution is
\(-4(\mathcal P(X,Y)B)_{FF}+\epsilon N=0\).
The penultimate block is
\((\mathcal P(Z,Y)B)_{FF}=N/3\).
Using \(X=3\epsilon Z/10-3E/5\) gives precisely (3.2).

On the other hand, insert (2.2) and (2.4) into (3.1). All
terms involving \(Sv\) cancel, leaving

\[
-M J^{\mathsf T}+J M^{\mathsf T}
=(Sa)v^{\mathsf T}-v(Sa)^{\mathsf T}.
\tag{3.3}
\]

Thus

\[
\boxed{(S+\tfrac{3\epsilon}{4}I)a\wedge v=0.}
\tag{3.4}
\]

The two columns \(a,Sa\) are linearly independent. Indeed,
\(a_h=u^{\mathsf T}Mu=0\), while the only eigenvectors of
the regular nilpotent \(S\) lie in \(\mathbb C f_h^*\).
Since \(a\ne0\), it cannot be an eigenvector. In particular
\((S+3\epsilon I/4)a\ne0\). Consequently

\[
\boxed{
v=\lambda(S+\tfrac{3\epsilon}{4}I)a,
\qquad N=3\lambda\,a\wedge Sa.}
\tag{3.5}
\]

For fixed \(M,C\), the second equality determines
\(\lambda\) uniquely because \(a\wedge Sa\ne0\).
Therefore \(v\), \(Q\), and \(b\) are all uniquely
determined before \(T\) or \(K\) varies. If \(N=0\),
then \(\lambda=v=0\); if \(N\ne0\), then
\(v\notin\mathbb Ca\).

Combining (2.5) and (3.5) also gives

\[
Ca=-3\lambda a_{h-1}u.
\tag{3.6}
\]

Neither (3.5) nor (3.6) is a claim that the other blocks of
the first equation have been solved.

## 4. The second equation fixes the relevant A ambiguity

Substitute (1.2) into the second equation of (1.1), and use
the last equation to replace \((\Lambda^2Z)B\). Multiplying
by ten gives the exact equivalent equation

\[
24\mathcal P(E,Z)B-15(\Lambda^2Y)B
+(6\epsilon\mathcal P(Y,Z)-8\mathcal P(E,Y))C=0.
\tag{4.1}
\]

In its \(F^*\wedge F^*\) block, every term except
\((\Lambda^2Y)B\) is zero. The full condition is therefore

\[
\boxed{
MAM^{\mathsf T}+T^{\mathsf T}b^{\mathsf T}M^{\mathsf T}
-MbT=0.}
\tag{4.2}
\]

The \(G^*\wedge G^*\) block of the last equation is

\[
D_0AD_0^{\mathsf T}-K_0b^{\mathsf T}D_0^{\mathsf T}
-D_0bK_0
=\frac13(TCD_0^{\mathsf T}+D_0CT^{\mathsf T}).
\tag{4.3}
\]

For fixed binary matrices, \(M,C,T\), equations (4.2)--(4.3)
are independent of the skew complement block \(K\) of \(Y\).
Their solution space in \(A\), if nonempty, is an affine
translate of

\[
\boxed{u\wedge R.}
\tag{4.4}
\]

To see this, (4.3) first fixes \(A\) modulo
\(u\wedge F\). If a difference is \(u\wedge d\),
(4.2) requires \(a\wedge Md=0\). Since \(Mu=a\ne0\),
this is equivalent to \(d\in\mathbb Cu+R\). The
\(\mathbb Cu\) component has zero wedge with \(u\),
proving (4.4). No choice of a special complement or of zero
\(K_0\) was used in this argument.

## 5. The remaining second-equation block imposes h−1 conditions

For completeness, its full \(F^*\otimes G^*\) block is

\[
\begin{aligned}
0={}&24(JD_0^{\mathsf T}+QD_1^{\mathsf T})\\
&-15\bigl((MA+T^{\mathsf T}b^{\mathsf T})T^{\mathsf T}
+MbK^{\mathsf T}\bigr)\\
&+6\epsilon MC D_0^{\mathsf T}-8MC D_1^{\mathsf T}.
\end{aligned}
\tag{5.1}
\]

All blocks are those of the original actual matrices. In particular,
\(K_0,K_1\) were not assumed zero: they do not occur in this
specific block of \(\mathcal P(E,Z)B\), and \(K_0\) already
occurs in (4.3). The unused blocks still have to vanish for a
solution of the complete system.

Pass to the quotient of the first output factor by
\(\mathbb Ca\). Changing \(A\) by \(u\wedge r\),
\(r\in R\), changes (5.1) only by

\[
-15a(Tr)^{\mathsf T},
\tag{5.2}
\]

which is zero in this quotient. Thus the quotient of (5.1)
is independent of the entire remaining ambiguity (4.4).

Set \(d=D_0a\ne0\). By (2.6), its dependence on \(K\)
is precisely

\[
-15\overline v(Kd)^{\mathsf T}
\quad\text{in }(F^*/\mathbb Ca)\otimes G^*.
\tag{5.3}
\]

If \(N\ne0\), then \(\overline v\ne0\). The map
\(K\mapsto Kd\) from skew \(h\)-by-\(h\) matrices
has image the \((h-1)\)-dimensional hyperplane annihilated
by the coordinate row \(d^{\mathsf T}\). This does not require
\(d^{\mathsf T}d\ne0\): choose a column \(e\) with
\(e^{\mathsf T}d=1\). For any \(w\) with
\(w^{\mathsf T}d=0\), the skew matrix
\(K=we^{\mathsf T}-ew^{\mathsf T}\) satisfies \(Kd=w\).
Therefore (5.3) is a linear map of rank exactly \(h-1\).

**Theorem 5.1 (transverse complement codimension).** Fix a
constant-corank-one binary pencil, a nonzero polarized-kernel
coefficient \(C\), a skew \(M\) with \(Mu\ne0\), and
the cross block \(T\). Suppose the necessary equations above
hold and \(N=MCM^{\mathsf T}\ne0\). Then the set of skew
complement blocks \(K\) for which there exists any \(B\)
satisfying the complete five-equation system is contained in an
affine linear subset of codimension at least \(h-1\) in
\(\Lambda^2G^*\). It may be empty.

**Proof.** The first equation fixes \(v\) and \(b\) from
\(M,C\), by (3.5). The last equation and the
\(F^*\wedge F^*\) block of the second equation determine
\(A\) modulo (4.4), independently of \(K\). That ambiguity
vanishes in the quotient of (5.1). The remaining affine equation
has the rank-\((h-1)\) linear part (5.3), so its solution set
has the stated codimension. Additional equations can only make
that set smaller. \(\square\)

The theorem counts conditions in a genuinely free block of the
**same** transverse skew matrix after the binary matrices, its
\(F\)-restriction, and its cross block have been fixed. It
does not introduce an independent compound or an independent
radical. The uniqueness in (3.5) is necessary: without the first
equation one would have to retain the affine parameter
\(v\mapsto v+ta\) in the count.

## 6. Scope

The identities in Sections 2--4 apply whenever the displayed
two-plane system is the actual projected raw equation, regardless
of a response-rank equality. The codimension theorem requires
\(N\ne0\); it says nothing by itself about the zero-sandwich
branch. The rank-seven incidence application also uses the
inherited relation \(w(C)=5\), the exclusion of decomposable
\(C\), and the uniform radical bounds. Those hypotheses
must be stated at the point of that application.

No conclusion about an arbitrary plane of larger quadratic
shadow, a higher-depth module, or an arbitrary tensor coefficient
rank follows from these block equations. In particular, this
note does not discard any eta boundary, incoming image, primitive
correction, or higher compound in the first-wall problem.

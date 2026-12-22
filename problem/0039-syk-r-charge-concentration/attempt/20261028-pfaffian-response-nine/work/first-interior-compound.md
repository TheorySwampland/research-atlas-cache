# Generic injection on the complete first-interior scalar body channel

Date: 2026-10-28. Status: the uniform actual-net injection below is proved
for every odd $q\ge9$. It removes the full specified isotypic component
from the raw kernel, including its projection from mixed body sources and
all coefficient ranks. It does not prove the full second compound or RC.

## 1. Exact scope

Write $q=2h+1$, $r=h+1$, and let $U$ have dimension $q$. Retain the actual
body $Z=E_{2r}\otimes H_2$. Consider its scalar body type

\[
\mathcal V=V_{\operatorname{Sp}(E)}(2^{r-2}),\qquad
(a,b,s)=(r-2,0,2).
\tag{1.1}
\]

Its critical source and target have physical degrees $2r-2$ and $2r+2$.
The complete multiplicity modules in these degrees are

\[
S_1,\qquad S_3/\mathcal H_3,
\tag{1.2}
\]

where $S$ is the polynomial ring on the three actual body forms and
$\mathcal H_3$ is their degree-three harmonic Cartan relation. This is
the full presentation inherited from
[the body decomposition](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md).
It is not a quotient chosen independently of the exterior body.

**Theorem 1.1.** For every integer $h\ge4$, a nonempty Zariski open of
actual ternary alternating nets satisfies

\[
\boxed{
\Lambda^2\Omega:
\Lambda^2U\otimes\mathcal V\otimes S_1
\xrightarrow{\sim}
\Lambda^2U^*\otimes\mathcal V\otimes(S_3/\mathcal H_3).}
\tag{1.3}
\]

In particular the full raw second-compound kernel has zero projection
to the entire first-interior isotypic component (1.1), for every odd
$q\ge9$. Multiplication by the body three-space preserves its
$\operatorname{Sp}(E)$ decomposition, so this also applies to arbitrary
sources mixing it with other body types.

The proof supplies an actual spin-net witness, using a small anisotropy
of its three original coefficients when needed. All compound coefficients
remain those of the same matrix. The entire factor $\mathcal V$ is
retained. No finite physical-parameter rank experiment is used.

## 2. The literal multiplicity operator

Choose Cartesian body coordinates in which the invariant quadratic is
$x_1^2+x_2^2+x_3^2$. The quotient in (1.2) is identified with $S_1$ by
the ordinary Laplacian, since its kernel on $S_3$ is exactly
$\mathcal H_3$. One compatible actual change from the root body forms is

\[
(x_1,x_2,x_3)=(B_+-B_-,\ i(B_++B_-),\ 2B_0).
\tag{2.1}
\]

Under the usual compact spin normalization, the matched actual matrix is

\[
\Omega(x)=x_1J_1+x_2J_2+x_3J_3,
\tag{2.2}
\]

where $J_i$ are spin-$h$ operators, $[J_i,J_j]=i\epsilon_{ijk}J_k$ and
$\sum J_i^2=H=h(h+1)$. The integer-spin invariant symmetric form
identifies each $J_i$ with an alternating map $U\to U^*$; the constant
identification does not change a kernel. Thus (2.2) is an actual allowed
ternary skew net.

On $U\otimes U$, put

\[
A_i=J_i\otimes1,\qquad B_i=1\otimes J_i,\qquad
C=\sum_iA_iB_i.
\]

Restrict operators preserving the alternating summand to $\Lambda^2U$.
For $a(x)=\sum_kx_ka_k$, apply one half of the Laplacian to
$(\Lambda^2\Omega(x))a(x)$. The resulting actual operator on
$\Lambda^2U\otimes\mathbb C^3$ is

\[
\boxed{T_{jk}=C\delta_{jk}+A_jB_k+A_kB_j.}
\tag{2.3}
\]

Indeed $\tfrac12\Delta(x_ix_jx_k)
=\delta_{ij}x_k+\delta_{ik}x_j+\delta_{jk}x_i$.
This accounts for every term of the true compound and the whole Cartan
quotient. The omitted common normalization of the quotient map is
nonzero and irrelevant to invertibility.

Let $S_i$ be spin-one matrices on this Cartesian three-space, with
$(S_i)_{jk}=-i\epsilon_{ijk}$. The identity
$S_iS_j=\delta_{ij}I-e_je_i^{\mathsf T}$ gives the useful exact form

\[
\boxed{T=3C-\{A\cdot S,B\cdot S\}.}
\tag{2.4}
\]

Put $J=A+B$ and $D=A-B$. Then

\[
T=\frac32(J^2-2H)
-\frac12(J\cdot S)^2+\frac12(D\cdot S)^2.
\tag{2.5}
\]

This operator commutes with total spin $F=J+S$. The difference $D$ changes
the exchange parity of the two spin-$h$ auxiliary factors.

## 3. All isotropic total-spin blocks

The alternating auxiliary decomposition contains precisely the odd spins
$J=1,3,\ldots,2h-1$. After tensoring with body spin one, an odd total
spin $F$ has one auxiliary channel $J=F$, whereas an even interior $F$
has two, $J=F-1,F+1$. The endpoint $F=0$ has only $J=1$ and the endpoint
$F=2h$ has only $J=2h-1$.

For $1\le F\le2h-1$, temporarily include both auxiliary exchange parities.
In the three-dimensional multiplicity basis $J=F-1,F,F+1$, the operator
$2A\cdot S=J\cdot S+D\cdot S$ has the tridiagonal matrix

\[
\begin{pmatrix}
F-1&a_F&0\\
a_F&-1&b_F\\
0&b_F&-F-2
\end{pmatrix}.
\tag{3.1}
\]

The diagonal follows from
$J\cdot S=[F(F+1)-J(J+1)-2]/2$. The difference operator has zero
diagonal by exchange parity and changes auxiliary spin by at most one,
which gives the displayed off-diagonal positions. Phases may be chosen
so that $a_F,b_F$ are nonnegative.

Coupling $A$ first with $S$ gives spins $h+1,h,h-1$, so the three
eigenvalues of (3.1) are $2h,-2,-2h-2$. Its trace of the square and its
determinant determine

\[
\boxed{
\begin{aligned}
a_F^2&=\frac{(F+1)((2h+1)^2-F^2)}{2F+1},\\
b_F^2&=\frac{F((2h+1)^2-(F+1)^2)}{2F+1},\\
a_F^2+b_F^2&=4H+1-F(F+1).
\end{aligned}}
\tag{3.2}
\]

These formulas come from the complete spin couplings, not sampled values
of $h$. They also give the appropriate vanishing at the upper boundary.

### Odd total spin

If $F$ is odd, the alternating auxiliary space has $J=F$ only. Equation
(2.5) and the last line of (3.2) give the scalar

\[
\boxed{T_F=F(F+1)-H.}
\tag{3.3}
\]

It vanishes exactly when $F=h$, which occurs in the alternating source
if and only if $h$ is odd.

### Even interior total spin

For even $2\le F\le2h-2$, use $J=F-1,F+1$. Equation (2.5) becomes

\[
T_F=
\begin{pmatrix}d_-&0\\0&d_+\end{pmatrix}
+\frac12
\begin{pmatrix}a_F^2&a_Fb_F\\a_Fb_F&b_F^2\end{pmatrix},
\tag{3.4}
\]

where

\[
d_-=F^2-\tfrac12F-\tfrac12-3H,
\qquad
d_+=F^2+\tfrac52F+1-3H.
\]

Writing $L=F(F+1)$, direct substitution of (3.2) gives

\[
\boxed{
\det T_F=rac12\bigl[L^2-(5H+2)L+6H^2-2H\bigr].}
\tag{3.5}
\]

There is no zero of (3.5) for integer $h\ge4$. A zero would make

\[
H^2+28H+4=(H+14)^2-192
\tag{3.6}
\]

a square. Since $H=h(h+1)$ is even, its square root would be even.
Writing $H+14-k=2u$, $H+14+k=2v$ gives
$uv=48$ and $u+v=H+14$. The possible positive factor pairs give

\[
H\in\{35,12,5,2,0\}.
\]

The even values among these are $12,2,0$, all below $h(h+1)$ for $h\ge4$.
This is a uniform integer factorization argument, not a finite physical
rank check.

### The two endpoint blocks

At $F=0$, only $J=1$ is allowed and $D\cdot S=0$. At $F=2h$, the
full two-parity multiplicity space has $J=2h-1,2h$, and the remaining
off-diagonal square is $2h+1$. Substitution in (2.5) gives

\[
\boxed{T_0=1-3H,\qquad T_{2h}=h(h-3).}
\tag{3.7}
\]

Both are nonzero for $h\ge4$.

It follows that the entire isotropic first-interior map is invertible
when $h\ge4$ is even. When $h\ge5$ is odd, its complete kernel is
exactly one total-spin-$h$ copy:

\[
\boxed{\ker T\simeq V_h,\qquad \dim\ker T=2h+1.}
\tag{3.8}
\]

This is a multiplicity kernel. Tensoring by $\mathcal V$ restores the
whole actual body component. No other total-spin kernel is present in
this range.

## 4. A quadrupole can be invertible in every spin at least four

We need a small auxiliary lemma before deforming the actual matrix.
Let $F_i$ denote spin-$h$ generators on a single copy of $V_h$, and
write $H=h(h+1)$. A quadrupole is a traceless symmetric linear combination
of the symmetrized products $F_iF_j$.

**Lemma 4.1.** For every integer $h\ge4$, the determinant of a generic
quadrupole on $V_h$ is nonzero.

**Proof.** Start with

\[
Q_0=3F_z^2-HI.
\]

If $3m^2\ne H$ for every weight $m$, this is already invertible. Otherwise
its kernel is exactly the pair of weight vectors $e_m,e_{-m}$, where
$m>0$ and $3m^2=H$. For $h\ge4$ one has $m\ge3$: $m=1$ gives no
integral $h$, and $m=2$ gives only $h=3$. In fact $m+2\le h$ in the
present case, since $(m+1)(m+2)<3m^2$ for $m>2$.

Take the genuine biaxial quadrupole

\[
V=F_+^2+F_-^2=2(F_x^2-F_y^2),
\qquad Q_\epsilon=Q_0+\epsilon V.
\tag{4.1}
\]

Its first compression to $\langle e_m,e_{-m}\rangle$ is zero. The
second Schur coefficient is minus the compression of
$V(Q_0|_{\ker Q_0^\perp})^{-1}V$. Its off-diagonal entry is zero because
two steps of size two cannot bridge the distance $2m>4$.

For $e_m$, the two squared transition coefficients are

\[
\begin{aligned}
u^2&=(H-m(m+1))(H-(m+1)(m+2))
 =m(4m^2-1)(m-2),\\
d^2&=(H-m(m-1))(H-(m-1)(m-2))
 =m(4m^2-1)(m+2).
\end{aligned}
\]

The neighboring $Q_0$ eigenvalues are $12(m+1)$ and $12(1-m)$.
Consequently

\[
\boxed{
\frac{u^2}{12(m+1)}+\frac{d^2}{12(1-m)}
=-\frac{m^2(4m^2-1)}{2(m^2-1)}\ne0.}
\tag{4.2}
\]

Reflection gives the same value for $e_{-m}$. Thus the second Schur
coefficient is invertible on the entire two-dimensional kernel.
The exact determinant of (4.1) has a nonzero leading coefficient, proving
the lemma. All higher terms remain in the exact Schur complement; their
vanishing is not needed. $\square$

The exception $h=3$ is not silently included: for a diagonal quadrupole
on harmonic cubics, the vector $xyz$ is killed. The lemma is used only
in the proven $h\ge4$ range.

## 5. The actual anisotropy detects the whole isotropic kernel

It remains to treat odd $h\ge5$ in (3.8). Vary the original three
coefficients of the same net:

\[
\Omega_\epsilon(x)
=\sum_{i=1}^3(1+\epsilon d_i)x_iJ_i.
\tag{5.1}
\]

More invariantly the infinitesimal parameter is a symmetric coefficient
matrix $D$; diagonal choices in (5.1) suffice below. Let $\Pi$ be the
orthogonal projection to the complete isotropic kernel $V_h$ in (3.8),
using the compact spin Hermitian form.

The assignment $D\mapsto\Pi T'(D)\Pi$ is rotation equivariant. Its scalar
part is zero: a common scaling of all three original matrices multiplies
the compound by its square, and hence has zero compression to $\ker T$.
The traceless symmetric part is the spin-two representation. It occurs
once in $\operatorname{End}(V_h)$, so the compression is one scalar
multiple of the quadrupole map. We now compute that scalar and prove
that it is nonzero.

Take $D=\operatorname{diag}(0,0,1)$ and let $P_z$ be projection onto the
Cartesian $z$ line in the body spin-one factor. In (2.3) write
$M_{jk}=A_jB_k+A_kB_j$. Literal differentiation gives

\[
T'(D)=2A_zB_z I+P_zM+MP_z.
\tag{5.2}
\]

On the isotropic kernel, the auxiliary spin is $J=h$, so
$C=-H/2$ and $M=-C=H/2$. Therefore

\[
\Pi T'(D)\Pi
=2\Pi A_zB_z\Pi+H\Pi P_z\Pi.
\tag{5.3}
\]

### The required auxiliary quadratic projection

For two equal spins $h,h$, restrict to auxiliary total spin $J$ and put
$L=J(J+1)$. The scalar and rank-two decomposition gives

\[
P_J A_zB_zP_J
=\frac{L-2H}{6}I
+\frac{L+4H}{2(4L-3)}
\left(J_z^2-\frac L3I\right).
\tag{5.4}
\]

Here is a direct normalization check. Define traceless symmetric tensors

\[
Q^J_{ij}=\tfrac12\{J_i,J_j\}-\tfrac{\delta_{ij}}3J^2,
\qquad
Q^{AB}_{ij}=\tfrac12(A_iB_j+A_jB_i)
-\tfrac{\delta_{ij}}3C.
\]

The identities $J\cdot A=J\cdot B=J^2/2$ and
$J\cdot(A\times B)=0$, using the two commuting spin factors, give

\[
\sum_{ij}Q^J_{ij}Q^{AB}_{ij}
=\frac{L(L+4H)}{12}.
\]

For an explicit reordering check, one has
$A\cdot(A\times B)=iC$ and $B\cdot(A\times B)=-iC$.
The extra cross-product term therefore cancels when replacing
$\sum_{ij}J_iJ_jA_iB_j$ by $(J\cdot A)(J\cdot B)$.
The reversed ordering gives the same value, so

\[
\sum_{ij}\tfrac12\{J_i,J_j\}A_iB_j=\frac{L^2}{4}.
\]

Subtracting $LC/3$, with $C=(L-2H)/2$, gives the displayed
$L(L+4H)/12$. Similarly,
$\sum_jJ_jJ_iJ_j=(L-1)J_i$ gives
$\sum_{ij}Q^J_{ij}Q^J_{ij}=L(4L-3)/6$.
The ratio determines the unique rank-two coefficient in (5.4); its scalar
part is $C/3=(L-2H)/6$. This derives the formula without treating
quadratic entries as independent.

For $J=h$ one has $L=H$, so the coefficient of
$J_z^2-H/3$ in (5.4) is $5H/[2(4H-3)]$.

### Highest-weight calculation on the kernel

A normalized highest vector of total spin $F=h$ in
$V_{J=h}\otimes V_1$ is

\[
\psi=\sqrt{\frac h{h+1}}\,|h,h\rangle\otimes|1,0\rangle
-\frac1{\sqrt{h+1}}\,|h,h-1\rangle\otimes|1,1\rangle.
\tag{5.5}
\]

It has total weight $h$ and is killed by the total raising operator,
which verifies the needed coupling directly. Hence

\[
\langle P_z\rangle_\psi=\frac h{h+1},\qquad
\langle J_z^2\rangle_\psi
=h^2-2+\frac3{h+1}.
\]

Substituting in (5.4) gives

\[
\langle A_zB_z\rangle_\psi
=\frac{h(h^2-6)}{2(2h+3)}.
\]

Equation (5.3) therefore has highest-weight expectation

\[
\frac{3h(h-1)(h+2)}{2h+3}.
\]

The corresponding expectation of $3F_z^2-HI$ is $h(2h-1)$.
Consequently the complete compression is

\[
\boxed{
\Pi T'(\operatorname{diag}(0,0,1))\Pi
=c_h(3F_z^2-HI),
\qquad
c_h=\frac{3(h-1)(h+2)}{(2h-1)(2h+3)}\ne0.}
\tag{5.6}
\]

By equivariance, the traceless coefficient anisotropies give all
quadrupoles, with this same nonzero normalization. In particular the
axial plus biaxial choices of Lemma 4.1 come from diagonal changes of
the three actual original matrix coefficients.

## 6. Completion of the actual determinant argument

Choose a coefficient anisotropy $D$ whose quadrupole compression is
invertible, as provided by Lemma 4.1 and (5.6). Split the source into
$\ker T$ and its orthogonal complement. On the complement, the isotropic
operator is invertible by Section 3. The exact Schur complement of
$T(\epsilon)$ on its old kernel has leading term

\[
\epsilon\Pi T'(D)\Pi+O(\epsilon^2).
\tag{6.1}
\]

The leading coefficient is invertible. Therefore the determinant of
the full actual first-interior map is not identically zero as a
polynomial in the original coefficient deformation. This proves a
genuine witness for odd $h\ge5$. For even $h\ge4$, Section 3 already
supplies an isotropic witness.

The determinant is polynomial in the entries of the three original
alternating matrices. A nonzero witness therefore yields a nonempty
Zariski open in the entire actual-net parameter space for every
$h\ge4$. Intersecting with the previously retained height-three,
rank-one, spectator, and other nonempty net opens is legitimate because
the ambient framed-net space is irreducible. Tensoring with the full
body factor $\mathcal V$ makes the determinant a positive power of the
proved multiplicity determinant and proves Theorem 1.1.

## 7. Relation to the remaining problem

The scalar first-interior component was a real obstruction to deleting
the $c(K)=9$ rank-two stratum by body-growth arguments alone: its
source is $S_1$ and its entire quadratic target has dimension three.
The present proof removes this entire component by its actual compound
equation, for all coefficient ranks and including its projections from
mixed sources. It does not use eta incidence to overcome its large
symplectic multiplicity.

The inherited
[bare-channel anisotropy](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-anisotropy.md)
and
[adjacent-primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
remain separate inputs on different body types. Their conclusions were
not simply transferred to (1.1). The
[all-channel normal calculation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-all-channel.md)
retains lower-string sources after its second normal; it does not already
assert the complete determinant proved here.

This is a full injection on one actual isotypic component. Other body
types and their mixed eta-cycle constraints, general nondecomposable
auxiliary pencils, higher coefficient ranks, and all further corrected
Gaussian terms remain part of the original task. The cubic eta
primitive must still be handled by its saved full theorem when passing
to actual eta cohomology. No complete second-compound, first-wall,
larger-$N$, or generic RC conclusion is asserted.

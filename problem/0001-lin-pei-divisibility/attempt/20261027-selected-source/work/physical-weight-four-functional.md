# The complete physical weight-four vacuum functional

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 7. The original source remains pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note extends the physical Riesz states in [Current low returns](current-low-returns.md) to weight four. Its functional is the **permutation-twisted seed vacuum** \(\ell_0\), and all formulas use the original coordinate operation. The ordinary \(U_0\) vacuum functional is not substituted.

The result is a complete explicit functional on the five tensor distributions \((4),(3,1),(2,2),(2,1,1),(1,1,1,1)\). It includes arbitrary seed states in the first four distributions and has a closed current-only specialization requiring no inverse weight-two Gram matrix. That specialization covers the entire actual \(Q_1Q\), because

\[
Q=\frac{(-1)^hc}{m^3}\{H(Z)+2T_3(F)\}
\]

belongs to the tensor affine-current vertex subalgebra. Every resulting scalar retains exactly the original \(c^2\). The formulas below contain no additional source coevaluation or clearing scalar.

## 1. Coordinate and invariant notation

Let \(z_i=\zeta_m^i\) for the actual tensor slots. For distinct slots set

\[
q_{ij}=\frac{z_iz_j}{(z_i-z_j)^2},\qquad
R_{ij}=\frac{z_i}{z_i-z_j},\qquad
\Phi_{ijk}=\frac{z_iz_jz_k}{(z_i-z_j)(z_i-z_k)(z_j-z_k)}.
\tag{1}
\]

The last expression is alternating in its three positions. Its exact physical derivative correction is

\[
\mathscr L_{i;jk}=
\left(1-m-\frac{z_i}{z_i-z_j}-\frac{z_i}{z_i-z_k}\right)\Phi_{ijk}
=(z_i\partial_{z_i}-m)\Phi_{ijk}.
\tag{2}
\]

Use the original current form \(\kappa(x,y)=x_1y\), its original invariant bilinear form \(B_{\mathfrak g}=-\kappa\), and

\[
[x,y]=x_0y,\qquad t(x,y,z)=\kappa([x,y],z).
\tag{3}
\]

All current brackets and forms below are the actual seed data. In particular no normalized current level or auxiliary metric is substituted. Put

\[
a_1=\frac{1-m}{2},\qquad a_2=\frac{m^2-1}{12},\qquad
b_4=\frac{(m^2-1)(11m^2+1)}{480},\qquad b_{22}=\frac{a_2^2}{2}.
\tag{4}
\]

These rational coordinate coefficients are retained as written. The root differences in (1) are units at the two arithmetic primes, but that fact does not erase the denominators in (4).

The symmetric weight-two current state and its exact Gram form are

\[
S(x,y)=\tfrac12(x_{-1}y+y_{-1}x),\qquad
x_{-1}y=S(x,y)+\tfrac12T[x,y],
\tag{5}
\]

\[
\boxed{
\begin{aligned}
\mathcal H(x,y;u,v)
:={}&B_V(S(x,y),S(u,v))\\
={}&\kappa(x,u)\kappa(y,v)+\kappa(x,v)\kappa(y,u)\\
&-\tfrac12\{\kappa([x,u],[y,v])+\kappa([x,v],[y,u])\}.
\end{aligned}}
\tag{6}
\]

Here \(L_1S(x,y)=0\), \(L_2S(x,y)=\kappa(x,y)\mathbf1\). The halves in (5)–(6) are rational identities used to compute the functional; neither is an assertion of integral state divisibility.

Every formula is **per occupied set of actual slots**. An extra factor \(m\) appears only when the original state itself sums over an orbit. There is no additional orbit average in the evaluator.

## 2. The original coordinate operation through weight four

The supplied operation is

\[
\Delta_m(1)=\exp\!\left(\sum_{j\ge1}a_jL_j\right)m^{-L_0},\qquad
\exp\!\left(-\sum_{j\ge1}a_jx^{j+1}\partial_x\right)x
=\frac{(1+x)^m-1}{m}.
\tag{7}
\]

Its next two coefficients are

\[
a_3=-\frac{(m^2-1)(m+1)}{48},\qquad
a_4=\frac{(m^2-1)(2m+1)(m+2)}{360}.
\tag{8}
\]

For a homogeneous seed state \(v\) at slot \(i\), a weight-\(k\) component of \(\Delta_m(1)v\) contributes \(z_i^kY(v_{[k]},z_i)\) to the seed correlation. This is precisely the original permutation coordinate, including its lower-weight components.

For currents the same operation has a convenient local form. With
\(f_i(s)=z_i(1+s)^{1/m}\), the transformed current is

\[
f_i'(s)Y(x,f_i(s)).
\tag{9}
\]

For example the complete two-current kernel is
\(f_i'(s)f_j'(t)\kappa(x,y)/(f_i(s)-f_j(t))^2\). Its first derivative gives

\[
\ell_0((Tx)^{(i)}y^{(j)})
=\kappa(x,y)\left(-\frac{q_{ij}}{m^2}-\frac{w_{j-i}}{m^3}\right),
\tag{10}
\]

including the lower \(-q_{ij}/m^2\) term from the preceding note. Thus (9) is not a replacement by a primary-only coordinate rule for descendants.

## 3. Complete formulas on the five tensor distributions

For a weight-two seed state \(v\), write

\[
\lambda(v)=L_1v\in V_1,\qquad
L_2v=\nu(v)\mathbf1,\qquad
\mathcal H_v(x,y)=B_V(v,S(x,y)).
\tag{11}
\]

The CFT-type hypotheses give \(V_0=\mathbf k\mathbf1\), so \(\nu(v)\) is an actual scalar. Equations (12)–(16) give every possible weight-four tensor component.

### One occupied slot: \((4)\)

For every \(v\in V_4\),

\[
\boxed{
\ell_0(v^{(i)})=
\frac1{m^4}B_V\!\left(
b_4L_{-4}\mathbf1+b_{22}L_{-2}^2\mathbf1,\ v\right).}
\tag{12}
\]

This is the actual one-slot Riesz component. In particular it retains the full Virasoro coordinate correction, even when \(v\) is written entirely in current PBW words.

### Two occupied slots: \((3,1)\)

For \(v\in V_3\) and \(u\in V_1\),

\[
\boxed{
\ell_0(v^{(i)}u^{(j)})
=\frac{q_{ij}}{m^4}
\left\{
\frac{(R_{ij}-a_1)^2}{2}\kappa(L_1^2v,u)
+a_2\kappa(L_2v,u)
\right\}.}
\tag{13}
\]

This includes nonprimary weight-three states. A quasiprimary \(v\) can have \(L_2v\ne0\), and that contribution must remain.

### Two occupied slots: \((2,2)\)

For \(v,w\in V_2\),

\[
\boxed{
\begin{aligned}
\ell_0(v^{(i)}w^{(j)})=\frac1{m^4}\bigl\{&
q_{ij}^2B_V(v,w)
+(3a_2q_{ij}-q_{ij}^2)\kappa(\lambda(v),\lambda(w))\\
&+a_2^2\nu(v)\nu(w)\bigr\}.
\end{aligned}}
\tag{14}
\]

This is a functional formula using the original bilinear pairing. Its current-only evaluation in Section 5 uses the explicit scalar (6), so it requires no inversion of the seed weight-two Gram matrix.

### Three occupied slots: \((2,1,1)\)

For \(v\in V_2\) and currents \(x,y\),

\[
\boxed{
\begin{aligned}
\ell_0(v^{(i)}x^{(j)}y^{(k)})=\frac1{m^4}\bigl\{&
q_{ij}q_{ik}\mathcal H_v(x,y)
+a_2\nu(v)\kappa(x,y)q_{jk}\\
&+\tfrac12\mathscr L_{i;jk}\,t(\lambda(v),x,y)\bigr\}.
\end{aligned}}
\tag{15}
\]

This includes both the derivative-current term and the coordinate vacuum correction of the weight-two input.

### Four occupied slots: \((1,1,1,1)\)

For distinct \(i,j,k,l\), put

\[
U=\kappa([x,y],[u,v]),\qquad V=\kappa([x,u],[y,v]).
\]

Then

\[
\boxed{
\begin{aligned}
\ell_0(x^{(i)}y^{(j)}u^{(k)}v^{(l)})=\frac1{m^4}\biggl\{&
\kappa(x,y)\kappa(u,v)q_{ij}q_{kl}
+\kappa(x,u)\kappa(y,v)q_{ik}q_{jl}\\
&+\kappa(x,v)\kappa(y,u)q_{il}q_{jk}\\
&+\frac{Uz_iz_jz_kz_l}{(z_i-z_j)(z_i-z_l)(z_j-z_k)(z_k-z_l)}\\
&-\frac{Vz_iz_jz_kz_l}{(z_i-z_k)(z_i-z_l)(z_j-z_k)(z_j-z_l)}
\biggr\}.
\end{aligned}}
\tag{16}
\]

The last two terms retain the nonabelian connected four-current kernel. Despite the choice of two bracket contractions, the whole expression is invariant under simultaneous permutation of the current labels and their positions.

## 4. Proof of the full functional

For (12), transpose the exponential in (7) against the seed vacuum. Its weight-four Riesz vector is

\[
\left[\exp\!\left(\sum a_jL_{-j}\right)\mathbf1\right]_{[4]}
=\left(a_4+a_1a_3+\frac{a_1^2a_2}{3}\right)L_{-4}\mathbf1
+\frac{a_2^2}{2}L_{-2}^2\mathbf1.
\tag{17}
\]

Here \(L_{-1}\mathbf1=0\), \(L_{-1}L_{-3}\mathbf1=2L_{-4}\mathbf1\), and \(L_{-1}^2L_{-2}\mathbf1=2L_{-4}\mathbf1\). Substitution of (4), (8) gives exactly \(b_4\) in (12). This proof does not replace the physical vacuum functional by the ordinary vacuum component of \(v\).

For (13), invariant adjunction gives the plane two-point identities

\[
\langle v_3(z)u(w)\rangle
=\frac{\kappa(L_1^2v_3,u)}{2(z-w)^4},\qquad
\langle v_2(z)u(w)\rangle
=-\frac{\kappa(L_1v_2,u)}{(z-w)^3}.
\tag{18}
\]

The weight-three, weight-two and weight-one components of \(\Delta_m(1)v_3\) are

\[
m^{-3}v_3,\qquad m^{-3}a_1L_1v_3,\qquad
m^{-3}(a_2L_2v_3+\tfrac12a_1^2L_1^2v_3).
\]

Combining (18) with the root factors \(z_i^3,z_i^2,z_i\) and the other current's \(z_j/m\) yields the square \((R_{ij}-a_1)^2/2\), proving (13).

For (14) and (15), decompose every \(v\in V_2\) as

\[
v=v^\circ+\tfrac12T\lambda(v),\qquad L_1v^\circ=0,
\qquad L_2v^\circ=\nu(v)\mathbf1.
\tag{19}
\]

The physical coordinate of \(v^\circ\) is exactly
\(m^{-2}(v^\circ+a_2\nu(v)\mathbf1)\). Its two-point function with a current, or with a derivative current, is zero. Its two-point function with another weight-two quasiprimary is \(B_V(v^\circ,w^\circ)/(z-w)^4\). Meanwhile direct differentiation of (9) gives

\[
\ell_0((Tx)^{(i)}(Ty)^{(j)})
=\frac{\kappa(x,y)}{m^4}
\{(m^2-1)q_{ij}-6q_{ij}^2\}.
\tag{20}
\]

Use \(B_V(Tx,Ty)=-2\kappa(x,y)\) to rewrite the result in terms of \(B_V(v,w)\), obtaining (14).

The plane current Ward identity and quasiprimary covariance give

\[
\langle v^\circ(z_i)x(z_j)y(z_k)\rangle
=\frac{B_V(v^\circ,S(x,y))}{(z_i-z_j)^2(z_i-z_k)^2}.
\tag{21}
\]

The coordinate vacuum component contributes the second term of (15). The remaining derivative in (19) acts on the complete three-current kernel, giving \(m^{-4}\mathscr L_{i;jk}t\), as in (2). This proves (15).

For completeness, the unbalanced seed three-point function is

\[
\frac{t(x_1,x_2,x_3)}{z_{12}z_{13}z_{23}},\qquad z_{ij}=z_i-z_j.
\]

Apply the current OPE to the first current in a four-point function. Its central terms are the three metric pairings. Its bracket terms are

\[
\frac{U/z_{12}-V/z_{13}+W/z_{14}}{z_{23}z_{24}z_{34}},
\qquad W=\kappa([x_1,x_4],[x_2,x_3]).
\]

Jacobi and invariance give \(U-V+W=0\), so this is

\[
\frac{U}{z_{12}z_{14}z_{23}z_{34}}
-\frac{V}{z_{13}z_{14}z_{23}z_{24}}.
\tag{22}
\]

Multiplication by the four original current coordinate factors \(z_i/m\) proves (16). Taking the regular coincident coefficient in this same four-point identity, and symmetrizing the two currents in each coincident pair, gives (6). Equivalently (6) follows directly from the actual affine Gram pairing.

These arguments prove the functional on every weight-four tensor distribution. They do not assume a free affine realization or injectivity of the universal current algebra into the VOA.

## 5. Explicit current PBW specialization

The actual \(Q_1Q\) uses only current PBW words. Thus every quantity in (12)–(15) has the following finite closed evaluation. All mode orders displayed here are literal; changing their order requires the actual current commutator.

For the weight-three slot in (13):

| State \(v\) | \(L_1^2v\) | \(L_2v\) |
| --- | --- | --- |
| \(x_{-3}\mathbf1=T^{[2]}x\) | \(6x\) | \(3x\) |
| \(x_{-1}y_{-2}\mathbf1\) | \(4[x,y]\) | \([x,y]\) |
| \(x_{-2}y_{-1}\mathbf1\) | \(2[x,y]\) | \(2[x,y]\) |
| \(x_{-1}y_{-1}z\) | \(2[x,[y,z]]\) | \([[x,y],z]+\kappa(x,y)z+\kappa(x,z)y+\kappa(y,z)x\) |

For the one-slot weight-four input, let \(\ell_4(v)=\langle\mathbf1,L_4v\rangle\) and \(\ell_{22}(v)=\langle\mathbf1,L_2^2v\rangle\). Put

\[
K=\kappa(x,y)\kappa(z,w)+\kappa(x,z)\kappa(y,w)+\kappa(x,w)\kappa(y,z),
\]

\[
U=\kappa([x,y],[z,w]),\quad V=\kappa([x,z],[y,w]),\quad W=\kappa([x,w],[y,z]).
\]

| Literal PBW state | \(\ell_4\) | \(\ell_{22}\) |
| --- | --- | --- |
| \(x_{-4}\mathbf1\) | \(0\) | \(0\) |
| \(x_{-1}y_{-3}\mathbf1\), or \(x_{-3}y_{-1}\mathbf1\) | \(3\kappa(x,y)\) | \(3\kappa(x,y)\) |
| \(x_{-2}y_{-2}\mathbf1\) | \(4\kappa(x,y)\) | \(0\) |
| \(x_{-1}y_{-1}z_{-2}\mathbf1\), or \(x_{-2}y_{-1}z_{-1}\mathbf1\) | \(2t(x,y,z)\) | \(0\) |
| \(x_{-1}y_{-2}z_{-1}\mathbf1\) | \(t(x,y,z)\) | \(3t(x,y,z)\) |
| \(x_{-1}y_{-1}z_{-1}w\) | \(U\) | \(2K-V-W\) |

The separate \((1,2,1)\) line is essential. It agrees with the other lines after the actual PBW commutator, but one may not replace its labels by a reordered list without that correction. The tables follow from \([L_r,x_{-d}]=d\,x_{r-d}\) and the original current OPE.

For the two lighter distributions, set

\[
\mathcal K_{22}(q)=(m^2-1)q-6q^2.
\]

The following table lists \(m^4\ell_0\), with \(N(x,y)=x_{-1}y\):

| Distribution and input | Exact scalar \(m^4\ell_0\) |
| --- | --- |
| \((Tx)^{(i)}(Ty)^{(j)}\) | \(\kappa(x,y)\mathcal K_{22}(q_{ij})\) |
| \((Tx)^{(i)}N(u,v)^{(j)}\) | \(\tfrac12\kappa(x,[u,v])\mathcal K_{22}(q_{ij})\) |
| \(N(x,y)^{(i)}N(u,v)^{(j)}\) | \(\mathcal H(x,y;u,v)q_{ij}^2+a_2^2\kappa(x,y)\kappa(u,v)+\tfrac14\kappa([x,y],[u,v])\mathcal K_{22}(q_{ij})\) |
| \((Tx)^{(i)}u^{(j)}v^{(k)}\) | \(t(x,u,v)\mathscr L_{i;jk}\) |
| \(N(x,y)^{(i)}u^{(j)}v^{(k)}\) | \(\mathcal H(x,y;u,v)q_{ij}q_{ik}+a_2\kappa(x,y)\kappa(u,v)q_{jk}+\tfrac12\kappa([x,y],[u,v])\mathscr L_{i;jk}\) |

The general formulas also cover the Virasoro-current algebra. For example \(\lambda(\omega)=0\), \(\nu(\omega)=12n\), and \(\mathcal H_\omega(x,y)=\kappa(x,y)\), retaining every stress coordinate correction. For \(v=L_{-2}x\), the pair in (13) is \((L_1^2v,L_2v)=(6x,(4+12n)x)\).

## 6. Riesz reduction for the actual odd primary

Let \(\Lambda_4\) denote the Riesz state of the complete functional (12)–(16) on \(U_4\). The formulas specify it uniquely through the original nondegenerate pairing. Computing its values by the current tables does not require constructing an inverse Gram matrix for \(U_4\) or \(V_2\).

For the actual weight-three primary \(Q\), primary adjunction and skew symmetry give

\[
\boxed{
\ell_0(Q_1Q)=-B_U(Q,(\Lambda_4)_3Q),\qquad
S:=\ell_0(Q_1Q)-\ell_0(Q_3Q)
=-B_U(Q,\{(\Lambda_4)_3-(\Lambda_2)_1\}Q).}
\tag{23}
\]

Indeed \((Q_1)^\dagger=-Q_3\). The difference between \(Q_3\Lambda_4\) and \((\Lambda_4)_3Q\) is a sum of positive translations, each pairing to zero against the primary \(Q\). The same argument gives the already established weight-two identity. Since \(Q_1Q\) is reflection-even, only the reflection-even part of \(\Lambda_4\) contributes to the first expression.

One may also take its quasiprimary part

\[
\Theta_4=\Lambda_4^+-\frac3{20}T^2\Lambda_2.
\]

The full weight-three coordinate calculation gives \(\Lambda_3^+=-\tfrac12T\Lambda_2\): the one-slot and two-slot parts follow directly from (7), while the three-current kernel \(\Phi\) is odd under simultaneous inversion of the roots. The physical translation identity \(L_1\Lambda_4=-3\Lambda_3\) therefore gives \(L_1\Lambda_4^+=\tfrac32T\Lambda_2\), so \(L_1\Theta_4=0\). Since \(o(T^2\Lambda_2)=6o(\Lambda_2)\), equation (23) becomes

\[
S=-B_U(Q,(\Theta_4)_3Q)-\frac1{10}\ell_0(Q_3Q).
\tag{24}
\]

Equations (23)–(24) are rational scalar identities, not a division of an integral source relation. For arithmetic estimates the complete expression and all coordinate coefficients must remain. The companion direct current evaluator uses (12)–(16), without forming \(\Theta_4\).

## 7. Retained exact checks and the independent full-source comparison

The importable [evaluator](../script/physical_weight_four.py) implements the five formulas directly. It accepts the existing PBW format \((\text{slot},\text{positive degree},\text{current label})\), exact cyclotomic root values, and the caller's complete state coefficients. It never strips the original \(c\) or inverse current metrics.

The [checker](../script/check-physical-weight-four.py), with its [record](../output/physical-weight-four-check.json), uses one affine \(\mathfrak{sl}_2\) fixture at level six. Its actual positive Virasoro/current modes independently check 48 weight-three lowering formulas, 192 weight-four lowering formulas, and 81 symmetric weight-two Gram entries. It then checks 102 complete physical translation identities, 324 actual PBW reorderings, and 81 four-point Ward evaluations. All arithmetic is exact rational, with explicit rejection of floating-point results. Rational distinct seed insertion positions are used for these kernel identities; they are not a VOA-family scan or a substituted source.

There is a separate complete cyclotomic comparison with the remaining-low-return calculation. For \((m,n,k,c)=(5,1,6,2)\), the actual \(Q_1Q\) has 1,055 PBW terms across all five distributions. The above physical functional gives

\[
\ell_0(Q_1Q)=\frac{182334944}{3955078125},\qquad
\ell_0(Q_3Q)=\frac{2383904}{52734375},
\]

\[
S=\frac{3542144}{3955078125}.
\tag{25}
\]

The last value agrees with the independently compiled six-current forest-shell coefficient. This comparison retains the full nonabelian source and a current metric nonunit at both arithmetic primes. It tests the source normalization and physical coordinate formulas; it does not assert that the affine fixture is a holomorphic VOA realization. The separate remaining-low-return note provides the complete scalar formula and source-cost estimate for \(S\), and hence the last original observation \(U\).

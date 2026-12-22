# Complete zero-pairing Pfaffian secant-pencil exclusion

Date: 2026-10-28. Status: the marked-minor obstruction, the uniform
four-dimensional bridge expansion, and the raw-source exclusion below
are proved for every odd $q\ge11$. The complete second compound and the
first wall remain open.

## 1. Statement, actual objects, and inherited inputs

Let $q=2h+1\ge11$, $\dim U=q$, and retain one actual ternary alternating
net

\[
\Omega(x,y,z)=x\Omega_x+y\Omega_y+z\Omega_z.
\tag{1.1}
\]

All compounds are formed from these same three original matrices. On
the established open the net has corank one at every projective
coefficient point, and its Pfaffian map
$P:\mathbb P^2\to\mathbb P(U)$ is an embedding. The complete raw
second-compound source is

\[
X_\Omega=\ker\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right],
\qquad Z=E_{q+1}\otimes\mathbb C^2.
\tag{1.2}
\]

The three variables act through the three fixed actual body forms;
write $S=\mathbb C[x,y,z]$ and
$\mathcal B_+=S_1\Lambda^{q-3}Z$ for their full summed positive ideal.

**Theorem 1.1.** For every odd $q\ge11$, one nonempty open of actual
nets has no coefficient-rank-two raw source on any auxiliary pencil

\[
K=\langle A_0,B\rangle,\qquad
A_0=u\wedge v,\qquad
u=P(t_1),\quad v=P(t_2),\quad t_1\ne t_2,
\quad A_0\wedge B=0,
\tag{1.3}
\]

whose actual scalar pairing is identically zero:

\[
\Omega(x,y,z)(u,v)\equiv0.
\tag{1.4}
\]

The condition $A_0\wedge B=0$ means exactly
$B=u\wedge a_0+v\wedge b_0$ for some $a_0,b_0\in U$. It is retained
throughout. The source coefficients, the secant, and the second member
may all depend on the net.

Combined with the preceding
[tangent and nonzero-pairing secant theorem](../../20261028-pfaffian-response-nine/work/decomposable-member.md),
this closes every pencil (1.3), with either value of its pairing, and
also every analogous Pfaffian tangent-member pencil. It does not
classify general pencils containing a decomposable member.

The following exact inputs are inherited.

1. The complete raw source lies in the full summed body ideal, and
   every nonzero coefficient $\gamma\in\mathcal B_+$ has
   $\dim S_2\gamma\ge3$. These are the
   [adjacent-primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
   and the complete
   [quadratic-rank-at-most-two theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md).
2. For every nonzero auxiliary bivector $A$, its actual response
   coefficient map $C_A:S_2^*\to\Lambda^2U^*$ has rank $w(A)\ge4$.
   For a rank-two raw source with pencil $K$,
   \[
   c(K):=\operatorname{rank}
   [C_K:K\otimes S_2^*\to\Lambda^2U^*]
   \le3+\min_{0\ne A\in K}w(A).
   \tag{1.5}
   \]
   These are the literal same-net statements from the
   [auxiliary-pencil theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
3. Every Grassmann auxiliary pencil is already excluded, and a
   generic net has no simultaneous $3\to4$ compression. Both results
   hold for odd $q\ge9$ in the preceding
   [complete Grassmann-pencil proof](../../20261028-pfaffian-pencil-closure/work/common-pfaffian-pencil.md).
4. If the quadratic ideal of a noncollinear length-three scheme
   annihilates a nonzero element of $\mathcal B_+$, the scheme is a
   curvilinear triple point on the fixed body conic. This is
   [Proposition 4.2 of the response-nine body theorem](../../20261028-pfaffian-response-nine/work/rank-nine-body.md),
   proved there with all body types and symplectic multiplicities.

No new assumption of independence between compound coefficients is
made. The coordinate changes below are made simultaneously in the
actual coefficient three-space.

## 2. Secant coordinates and the two exceptional inverse images

Place $t_1=[0:0:1]$, $t_2=[1:0:0]$, so

\[
\Omega_z u=0,\qquad \Omega_xv=0.
\]

Write

\[
\Omega u=xf+yg,\qquad
\Omega v=za+yk,\qquad
H_u=\langle f,g\rangle,\quad H_v=\langle a,k\rangle.
\tag{2.1}
\]

The four covectors $f,g,a,k$ are independent. Indeed, if their span
had dimension at most three, the entire quadratic response of
$u\wedge v$ would lie in its second exterior power and have dimension
at most three, contradicting $w(u\wedge v)\ge4$. In particular

\[
H:=H_u+H_v=\langle f,g,a,k\rangle,\qquad\dim H=4.
\tag{2.2}
\]

Its actual response is

\[
(\Lambda^2\Omega)(u\wedge v)
=xz\,f\wedge a+xy\,f\wedge k
+yz\,g\wedge a+y^2\,g\wedge k.
\tag{2.3}
\]

The four displayed coefficient vectors are independent, so

\[
\boxed{w(u\wedge v)=4.}
\tag{2.4}
\]

Consequently any rank-two raw source on (1.3) must have $c(K)\le7$,
by (1.5).

The zero-pairing condition says that $H_u,H_v$ annihilate
$\langle u,v\rangle$. Since
$\operatorname{im}\Omega_x=v^\perp$ and
$\ker\Omega_x=\mathbb Cv$, there is a vector $w$, unique modulo $v$,
such that $\Omega_x w=g$. Likewise there is $s$, unique modulo $u$,
such that

\[
\Omega_xw=g,\qquad\Omega_zs=k.
\tag{2.5}
\]

The exact exceptional inverse images are

\[
\boxed{
\Omega_x^{-1}(H_u)=\langle u,v,w\rangle,\qquad
\Omega_z^{-1}(H_v)=\langle u,v,s\rangle.
}
\tag{2.6}
\]

The first equality uses the independent images $f,g$ of $u,w$ and
the one-dimensional kernel $\mathbb Cv$; the second is identical.
Both three-spaces are actual subspaces of the original net.

For a source

\[
\mathfrak a=(u\wedge v)\otimes\alpha+
(u\wedge a_0+v\wedge b_0)\otimes\beta,
\qquad \alpha,\beta\text{ independent},
\tag{2.7}
\]

there are two branches.

- At least one of $b_0\notin\langle u,v,w\rangle$ or
  $a_0\notin\langle u,v,s\rangle$ holds. Sections 3--5 exclude it.
- Both inverse-image conditions hold. After Grassmann pencils are
  removed, the pencil has the exact bridge form treated in
  Sections 6--8.

These conditions are independent of the ambiguity in writing the
second member: adding vectors in $\langle u,v\rangle$ to its
coefficients does not change the relevant inverse-image membership.

## 3. A marked quadratic-minor lemma

The following lemma supplies the two additional conditions needed in
the borderline isotropic compression at $q=11$.

**Lemma 3.1.** Fix

\[
p=(y,z,0)^{\mathsf T},\qquad
q_{\rm col}=(A,B,C)^{\mathsf T},
\qquad A,B,C\in S_1,\qquad
q_{\rm col}(o)\ne0,\quad o=[1:0:0].
\tag{3.1}
\]

Let $W_{\rm col}\subset S_2$ be the span of the three minors of
$(p,q_{\rm col})$. In the nine-dimensional coefficient space of
$(A,B,C)$, the set for which $W_{\rm col}$ annihilates some nonzero
coefficient of $\mathcal B_+$ has codimension at least two.

The body coefficient is allowed to vary through the whole actual
positive ideal. The assertion is a condition on the actual minors,
not a dimension count for an independently chosen body vector.

**Proof.** Up to signs, the minors are

\[
W_{\rm col}=\langle yC,zC,D\rangle,\qquad D=yB-zA.
\tag{3.2}
\]

First consider $\dim W_{\rm col}\le2$. If $C=0$, this is contained in a
codimension-three linear subspace. If $C\ne0$, the first two minors
are independent and

\[
D=C(\lambda y+\mu z)
\]

for constants $\lambda,\mu$. Equivalently,

\[
A=-\mu C+\nu y,\qquad
B=\lambda C+\nu z
\tag{3.3}
\]

for one further constant $\nu$. This parametrizes the locus by the
three coefficients of $C$ and the three constants
$\lambda,\mu,\nu$. Its dimension is at most six, hence codimension
at least three. It is harmless for the desired bound.

Now suppose $\dim W_{\rm col}=3$ and $W_{\rm col}\beta=0$ with
$0\ne\beta\in\mathcal B_+$. Write

\[
A=a_0x+a_1y+a_2z,\quad
B=b_0x+b_1y+b_2z,\quad
C=c_0x+c_1y+c_2z.
\]

We claim that necessarily

\[
\boxed{c_0=0,\qquad c_1a_0+c_2b_0=0.}
\tag{3.4}
\]

If the three minors have a common factor, it must be $C$, since
$yC,zC$ have gcd $C$. Thus $D=C\ell$. Independence of the minors
forces $\ell\notin\langle y,z\rangle$, so $\ell(o)\ne0$.
But $D(o)=0$; hence $C(o)=c_0=0$. Comparing the coefficients of
$xy,xz$ in $D=C\ell$ shows that
$(c_1,c_2)$ is proportional to $(b_0,-a_0)$, which gives the second
equation in (3.4).

If the minors have no common factor, their two linear syzygies give
the complete height-two maximal-minor resolution. Their projective
base is therefore a noncollinear length-three scheme $\Gamma$, and
$W_{\rm col}=I_{\Gamma,2}$. This follows directly from the actual
minors: over the fraction field their two columns span the syzygies;
at every height-one prime some minor is a unit, so the rational
coefficients have no height-one pole and are polynomials. The
resolution has Hilbert numerator $1-3t^2+2t^3$.

Since $p(o)=0$, the point $o$ belongs to $\Gamma$. The inherited
full body theorem in item 4 of Section 1 forces $\Gamma$ to be a
curvilinear triple point, supported at $o$.

If $c_0\ne0$, the ideal $(yC,zC,D)$ localized at $o$ contains
$(y,z)$, and $o$ is a reduced point of length one. Thus $c_0=0$.
The premise $q_{\rm col}(o)\ne0$ now gives $(a_0,b_0)\ne(0,0)$.
Change the $y,z$ basis and the first two target coordinates
compatibly so that $(a_0,b_0)=(1,0)$. On the affine chart $x=1$,
the third minor has nonzero linear term $-z$:

\[
D=-z+b_1y^2+(b_2-a_1)yz-a_2z^2.
\tag{3.5}
\]

The local equation $D=0$ gives $z\in(y^2)$ and a smooth formal
parameter $y$. If $c_1\ne0$, then
$yC=y(c_1y+c_2z)$ is $y^2$ times a unit in that local ring.
The local scheme then has length two, contradicting the triple
point. Hence $c_1=0$ in these normalized coordinates. In invariant
coordinates this is the second equation in (3.4).

On $q_{\rm col}(o)\ne0$ and $c_0=0$, the pair $(a_0,b_0)$ is nonzero.
Thus the second equation of (3.4) is a nonzero linear condition on
$(c_1,c_2)$, independent of $c_0=0$. The locus (3.4) has
codimension two. Together with the codimension-three rank-drop
locus, this proves the lemma. $\square$

The lemma deliberately uses only necessary conditions. It does not
assert that a minor system satisfying (3.4) actually annihilates a
body coefficient. The fixed body conic and the depth-dependent
curvilinear ideal impose further restrictions, which are not needed
for the incidence bound.

## 4. A nonexceptional second-member projection forces a compression

Suppose $b_0\notin\langle u,v,w\rangle$ in (2.7). Put
$N=U^*/H_u$ and use bars for this quotient. Equations (2.1)--(2.2)
give two independent coefficients for $\overline\Omega v$:

\[
\overline\Omega v=z\bar a+y\bar k.
\]

By (2.6), $\overline\Omega_xb_0\ne0$. Projection of the actual raw
equation to $\Lambda^2N$ kills both terms containing $\Omega u$ and
gives

\[
\bigl((z\bar a+y\bar k)\wedge
(\overline\Omega b_0)\bigr)\beta=0.
\tag{4.1}
\]

Every scalar coordinate minor belongs to $\operatorname{Ann}(\beta)_2$,
whose dimension is at most three. The
[coefficient-support lemma](../../20261028-pfaffian-response-nine/work/decomposable-member.md)
applies: for independent $a,b$ and nonzero $e$, a coefficient span
of dimension at most three for
$(ya+zb)\wedge(xe+yc+zd)$ forces the five vectors to span at most
three dimensions. For clarity, if $e$ is outside $\langle a,b\rangle$,
the two $x$-coefficients already span two dimensions; any remaining
component outside $\langle a,b,e\rangle$ contributes at least two
more. If $e$ is inside $\langle a,b\rangle$, two independent outside
components contribute three dimensions in addition to the nonzero
first wedge coefficient. These are exactly the two possibilities.

Adjoining $H_u$ therefore gives

\[
\boxed{
\Omega_iR\subset H'\quad(i=x,y,z),\qquad
R=\langle u,v,b_0\rangle,\quad
\dim R=3,\quad \dim H'\le5.
}
\tag{4.2}
\]

This is a constraint on the same three original alternating forms.
If instead $a_0\notin\langle u,v,s\rangle$, interchange
$(u,z)$ with $(v,x)$ and obtain the same conclusion. It is enough
to exclude (4.2) with the extra raw-body condition (4.1).

## 5. The zero-pairing three-to-five incidence, including q equals eleven

Pad $H'$ to dimension five, let $B'=(H')^\perp$, and put
$J=R\cap B'$, $j=\dim J$. The flag $(R,B')$ has dimension

\[
3(q-3)+5(q-5)-j(j+2)=8q-34-j(j+2).
\]

For a fixed flag, one alternating form compressed by it vanishes on
$R\wedge B'$, of dimension
$3(q-5)-j(j+1)/2$. Thus the ordinary three-to-five incidence has
excess codimension

\[
D_j=q-11-\frac{j(j-1)}2.
\tag{5.1}
\]

Mark distinct projective points $u,v\in R$ and distinct coefficient
points $t_1,t_2$. On normalization charts the extra matrix conditions
are

\[
\Omega_z u=0,\qquad\Omega_xv=0,\qquad
\Omega_y(u,v)=0.
\tag{5.2}
\]

For a compressed alternating form, evaluation at a point outside
$J$ has rank four, while evaluation at a point in $J$ has rank
$j+2$. Indeed its restriction to $R$ is a map to $H'$ whose
alternating part descends to $R/J$, and whose remaining values range
freely in $H'\cap R^\perp$. These descriptions also prove
surjectivity of the evaluation maps.

### 5.1 Strata with j at most one

For $j=0$, the two kernel conditions have eight independent
conditions on the independent matrices $\Omega_z,\Omega_x$.
The last equation in (5.2) gives one further condition on the
independent third matrix. The two auxiliary points contribute
four parameters and the two coefficient points contribute four.
The resulting codimension is at least

\[
D_0+9-8=q-10.
\tag{5.3}
\]

For $j=1$, distinguish the positions of
$L=\langle u,v\rangle$ relative to $J$.

| Position | Auxiliary point parameters | Extra conditions |
| --- | ---: | ---: |
| $L\cap J=0$ | $4$ | $4+4+1=9$ |
| $J\subset L$, neither point in $J$ | $3$ | $4+4=8$ |
| One point lies in $J$ | $2$ | $3+4=7$ |

The pairing is a nonzero functional on the available third skew
restriction only in the first row; in the other two it is automatic.
The coefficient points add four parameters in every row. Thus every
row again has excess codimension at least $D_1+1=q-10$.
Both points cannot lie in the one-dimensional $J$.

### 5.2 The j equals two stratum

If $j=2$, the alternating restrictions descend to the
one-dimensional quotient $R/J$ and hence vanish. Thus all three
images of $R$ lie in $H'\cap R^\perp$, of dimension $j+2=4$.
This contradicts the inherited no-$3\to4$ theorem. The stratum
contributes no source.

### 5.3 The totally isotropic j equals three stratum

Here $R\subset B'$, so $H'$ annihilates $R$. Each of the two kernel
conditions in (5.2) has rank five, the pairing is automatic, and
there are eight point parameters. Before using (4.1), its excess
codimension is therefore

\[
D_3+10-8=q-12.
\tag{5.4}
\]

This bound alone is insufficient at $q=11$.

For this fixed flag, the restrictions of each original form
$R\to H'$ are completely free: $H'$ annihilates $R$, so every
such restriction extends to an alternating form on $U$. After
$\Omega_z u=0$ and $\Omega_xv=0$ are imposed, the three columns
$\Omega_i b_0$ remain free. The subspace $H_u$ depends only on
the already chosen $u$ columns. On the open where the two
coefficients of $\overline\Omega v$ are independent, choose a
basis of the quotient $H'/H_u$, of dimension three, and a
compatible $y,z$ basis so that

\[
\overline\Omega v=(y,z,0)^{\mathsf T},\qquad
\overline\Omega b_0=(A,B,C)^{\mathsf T}.
\tag{5.5}
\]

The nine coefficients of $(A,B,C)$ are arbitrary actual
restriction coordinates. The nonexceptional premise is exactly
$q_{\rm col}(o)\ne0$ in Lemma 3.1. Equation (4.1) says that their
minors annihilate the nonzero full body coefficient $\beta$.
Lemma 3.1 therefore imposes at least two additional conditions
in these free coordinates.

This conclusion is unaffected by the choice of the third basis
vector of $R$. Replacing $b_0$ by
$\lambda b_0+\mu u+\nu v$ changes the projected second column to
$\lambda q_{\rm col}+\nu p$ and only rescales the minors. Thus the
auxiliary marking in the preceding count has no uncounted vector
or scale parameter.

The body-compatible incidence now has excess codimension at least

\[
(q-12)+2=q-10>0\qquad(q\ge11).
\tag{5.6}
\]

Combining all strata, the possible supports of (4.1)--(4.2) project
to a proper closed subset after taking their Zariski closure in
net space. This uses a dimension bound for actual matrix restrictions,
not a surrogate coefficient-span incidence. It proves the
nonexceptional-branch exclusion uniformly for odd $q\ge11$,
including the formerly missing $q=11$ totally isotropic stratum.

## 6. The double exceptional branch is an actual four-vector bridge

It remains to assume both inverse-image conditions from Section 2.
Modulo $\langle u,v\rangle$, the two second-member vectors are
multiples of $s,w$ in (2.5). If either multiple is zero, the
auxiliary pencil has a common vector and is Grassmann. Otherwise,
subtract a multiple of $u\wedge v$ from $B$ and rescale it to get

\[
\boxed{
B=\tau u\wedge s+v\wedge w,\qquad \tau\ne0,
}
\tag{6.1}
\]

with the exact same-net equations

\[
\Omega_z u=0,\qquad
\Omega_xv=0,\qquad
\Omega_xw=\Omega_yu,\qquad
\Omega_zs=\Omega_yv.
\tag{6.2}
\]

If $u,v,w,s$ span only three dimensions, every bivector in their
second exterior power is decomposable. The pencil is again
Grassmann. Thus the only remaining case has

\[
R=\langle u,v,w,s\rangle,\qquad\dim R=4.
\tag{6.3}
\]

The following generic statement about the original matrices is
independent of the body.

**Proposition 6.1 (uniform bridge expansion).** For every odd
$q\ge11$, a nonempty open of actual ternary nets satisfies

\[
\boxed{\dim\sum_i\Omega_iR\ge7}
\tag{6.4}
\]

for every four-plane (6.3) with distinct coefficient points and
the four equations (6.2). All vectors and points may depend on
the net.

## 7. Complete flag count for bridge expansion

Suppose instead that the image in (6.4) has dimension at most six.
Pad it to a six-plane $H'$, put $B'=(H')^\perp$, and let
$J=R\cap B'$ have dimension $j$, $0\le j\le4$.

The flag dimension is

\[
4(q-4)+6(q-6)-j(j+2)=10q-52-j(j+2).
\]

One compressed alternating form vanishes on $R\wedge B'$, of
dimension

\[
4(q-6)-\frac{j(j+1)}2.
\]

Thus the ordinary simultaneous four-to-six compression incidence
has excess codimension

\[
E_j=2q-20-\frac{j(j-1)}2.
\tag{7.1}
\]

For fixed $R,H'$, mark $[u],[v]\in\mathbb P(R)$, contributing at
most six parameters, and the two distinct coefficient points,
contributing four. Normalize representatives on affine charts.
The vector $w$ is defined modulo $v$, and $s$ modulo $u$, each
contributing three vector parameters. Their scales are retained.
The total additional parameter count is at most

\[
6+4+3+3=16.
\tag{7.2}
\]

The third coefficient direction is chosen on the coefficient-pair
chart, so it is not a further parameter. Changing that chart
just changes the resulting representatives in the equations.
For example replacing the third matrix by
$\Omega_y'=a\Omega_y+b\Omega_x+c\Omega_z$, $a\ne0$, sends
$w$ to $aw+bu$ modulo $v$ and $s$ to $as+cv$ modulo $u$.
Thus the four-plane $R$ is unchanged. Rescalings of the two
coefficient-point representatives and of $u,v$ similarly only
rescale these vector classes.

We now count the independent conditions in (6.2), after the
compression is imposed. Set

\[
H_0=H'\cap R^\perp,\qquad
\dim H_0=j+2,\qquad
D=R/J,\quad d=\dim D=4-j.
\]

Choose a splitting of the restriction map $H'\to D^*$.
The restriction of a compressed skew form to $R$ then consists
of an arbitrary map $R\to H_0$ together with an alternating
form on $D$. Conversely all these restrictions extend to skew
forms on $U$, by filling the opposite cross blocks.

### 7.1 The free H-zero part

For each output coordinate in $H_0$, the three unrestricted
linear forms on $R$ satisfy four independent equations:

\[
Z(u)=0,\qquad X(v)=0,\qquad
X(w)-Y(u)=0,\qquad Z(s)-Y(v)=0.
\]

They are independent because $u,v,w,s$ form a basis. This
contributes exactly

\[
4(j+2)
\tag{7.3}
\]

conditions.

### 7.2 The alternating part

Pull the three alternating forms on $D$ back to $R$. They have
the common radical $J$. First omit that radical condition and
write the dual basis of $u,v,w,s$ as $U,V,W,T$. Solving (6.2)
for unrestricted alternating forms on the four-space gives
exactly

\[
\begin{aligned}
X&=a\,U\wedge T+c\,W\wedge T,\\
Z&=b\,V\wedge W+e\,W\wedge T,\\
Y&=c\,U\wedge T-e\,V\wedge W+f\,W\wedge T,
\end{aligned}
\tag{7.4}
\]

with five free scalars $a,b,c,e,f$. Direct contraction verifies
all four equations, and solving the entries in the basis
$u,v,w,s$ leaves exactly these five.

Imposing the common radical $J$ can only reduce the solution
space. The original alternating-part domain has dimension
$3\binom d2$. Its contribution to the condition rank is at least

\[
3\binom d2-\min\left\{5,3\binom d2\right\}.
\tag{7.5}
\]

This estimate is uniform over every position of $J$ relative to
the marked vectors; no favorable position is silently assumed.

Combining (7.3)--(7.5), subtracting (7.2), and using (7.1) gives
the following bounds:

| $j$ | Extra condition rank at least | Total excess codimension at least |
| --- | ---: | ---: |
| $0$ | $21$ | $2q-15$ |
| $1$ | $16$ | $2q-20$ |
| $2$ | $16$ | $2q-21$ |
| $3$ | $20$ | $2q-19$ |
| $4$ | $24$ | $2q-18$ |

Every entry is at least $2q-21$, which is positive for
$q\ge11$. The vector markings and all flags are algebraic;
finite normalization charts suffice. The dimension of every
such incidence is smaller than net space, so the closure of
its projected image is proper. Removing that closure proves
Proposition 6.1 simultaneously for all marked coefficient pairs.

The use of arbitrary skew restrictions in this argument is a
coordinate description of original alternating forms. It does
not vary any compound coefficient independently.

## 8. Bridge expansion gives eight actual joint responses

Return to (6.1) on the open of Proposition 6.1. With
$H=\langle f,g,a,k\rangle$ from (2.2), write

\[
\Omega w=xg+yd+ze,\qquad
\Omega s=zk+xc+y\ell.
\tag{8.1}
\]

Then

\[
\sum_i\Omega_iR=H+\langle c,\ell,d,e\rangle.
\]

For $N=U^*/H$, Proposition 6.1 says

\[
\dim\langle\bar c,\bar\ell,\bar d,\bar e\rangle\ge3.
\tag{8.2}
\]

The response of the first member $u\wedge v$ is the
four-dimensional space (2.3), contained in $\Lambda^2H$.
Every response of $B$ lies in $H\wedge U^*$. Modulo $\Lambda^2H$,
identify this with $H\otimes N$. Its $xz$ coefficient is zero
in this quotient; its five other coefficients are

\[
\begin{array}{c|l}
x^2&\tau f\otimes\bar c\\
xy&\tau f\otimes\bar\ell+\tau g\otimes\bar c\\
y^2&\tau g\otimes\bar\ell+k\otimes\bar d\\
yz&a\otimes\bar d+k\otimes\bar e\\
z^2&a\otimes\bar e.
\end{array}
\tag{8.3}
\]

These five coefficient vectors have rank at least four. Here is
the complete linear-algebra check. A relation with coefficients
$\lambda_0,\ldots,\lambda_4$, in the displayed order, gives

\[
\begin{aligned}
\lambda_0\bar c+\lambda_1\bar\ell&=0,\\
\lambda_1\bar c+\lambda_2\bar\ell&=0,\\
\lambda_2\bar d+\lambda_3\bar e&=0,\\
\lambda_3\bar d+\lambda_4\bar e&=0.
\end{aligned}
\tag{8.4}
\]

The factor $\tau\ne0$ cancels. Condition (8.2) implies that at
least one of the pairs $(\bar c,\bar\ell)$ and
$(\bar d,\bar e)$ is independent, and the other pair is nonzero.
If the first is independent, then
$\lambda_0=\lambda_1=\lambda_2=0$. If $\bar e\ne0$, the last
two equations force $\lambda_3=\lambda_4=0$; if $\bar e=0$,
then $\bar d\ne0$ and only $\lambda_4$ can remain free.
The other case is symmetric. Thus the relation space has
dimension at most one, as claimed.

Consequently the response of $B$ contributes at least four
dimensions modulo $\Lambda^2H$, in addition to the four
independent responses (2.3). Therefore

\[
\boxed{c(\langle u\wedge v,B\rangle)\ge8.}
\tag{8.5}
\]

But any rank-two raw source on this pencil must have $c(K)\le7$
by (2.4) and the actual body-response inequality (1.5).
This contradiction excludes the entire double exceptional
branch, uniformly in $\tau$ and in source-dependent choices.

Together with Sections 4--5 and the inherited Grassmann
exclusion, this proves Theorem 1.1.

## 9. Scope and remaining work

The zero-pairing condition that blocked the previous secant proof
has now been treated on both of its exact branches. The proof
retains the enlarged inverse-image three-spaces and handles their
intersection by the actual bridge equations, instead of replacing
them by the nonzero-pairing two-dimensional inverse images.

Combining the new result with the preceding theorem, all
coefficient-rank-two raw sources are excluded whenever their
auxiliary pencil is tangent to the Pluecker decomposable locus
at a Pfaffian secant or tangent bivector. The assumptions
$A_0\wedge B=0$ and the specified position of $A_0$ remain
essential to the proved family.

Pencils with $A_0\wedge B\ne0$, decomposable members whose
support line is not such a secant or tangent, and pencils without
any decomposable member remain separate. Higher coefficient
ranks and the full coefficient-span incidence are also open.

This is a literal raw-source exclusion with the full positive
body ideal. Passage to actual $\eta$-cohomology still uses the
complete inherited cubic-primitive theorem and spectator
reduction. The incoming Gaussian image, $\eta$-boundaries,
primitive corrections, and higher corrected-differential terms
are unchanged. No full second-compound injection, first-wall
vanishing, larger-$N$ induction, or generic RC conclusion is
asserted. No finite physical-parameter rank test is used.


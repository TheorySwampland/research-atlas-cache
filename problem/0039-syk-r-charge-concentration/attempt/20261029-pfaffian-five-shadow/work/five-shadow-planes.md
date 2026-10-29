# Complete depth-one five-shadow geometry in the actual second-label-two module

Date: 2026-10-29. Status: the algebraic classification and exact raw
systems below are proved and have passed independent analytical review.
The two remaining raw systems are not asserted injective.

## 1. Scope and statement

Let \(H=\mathbb C^2\), let
\(S=\operatorname{Sym}(\operatorname{Sym}^2H)=\mathbb C[x,y,z]\),
and use the actual conventions

\[
D x=2y,\quad D y=z,\quad D e=f,
\qquad E y=x,\quad E z=2y,\quad E f=e.
\tag{1.1}
\]

We study the **entire depth-one, second-label-two multiplicity
module** \(M=M_{a,2}\), with \(s=r-a-2=1\). Its critical space is

\[
M_1=S_1\otimes\operatorname{Sym}^2H,
\tag{1.2}
\]

of dimension nine. The target \(M_3\) also has dimension nine.
The full symplectic representation multiplying this module is not
changed. A statement about a single multiplicity component can be
applied after any linear functional on that representation factor.

The module occurs at \(a=r-3\) for every \(r\ge3\), and therefore
for every odd \(q\ge5\). Its following calculation is independent
of physical \(q\); no finite physical-parameter rank test occurs.

Let

\[
\mathcal Z=
\{\Pi\in\operatorname{Gr}(2,M_1):\dim S_2\Pi\le5\},
\tag{1.3}
\]

with its natural determinantal scheme structure. The preceding
[full plane theorem](../../20261029-pfaffian-middle-four/work/four-shadow-pencils.md)
already gives \(\dim S_2\Pi\ge5\) for every plane in this module.

Identify both factors of \(M_1\) with
\(V_2=\operatorname{Sym}^2H\). Let \(F\) be the invertible
\(\operatorname{SL}_2\)-equivariant operator on
\(V_2\otimes V_2=V_4\oplus V_2\oplus V_0\) with scalars

\[
\boxed{F|_{V_4}=1,\qquad F|_{V_2}=\frac15,
\qquad F|_{V_0}=\frac1{10}.}
\tag{1.4}
\]

For a singular body form \(L\), meaning a square binary
quadratic, put

\[
G_L=F(L\otimes V_2)\subset M_1.
\tag{1.5}
\]

**Theorem 1.1.** The complete five-shadow scheme is the smooth
closed variety

\[
\boxed{
\mathcal Z=
\{\Pi\subset G_L:[L]\in\nu_2\mathbb P(H),\ \dim\Pi=2\}
\simeq\mathbb P^1\times\mathbb P^2.}
\tag{1.6}
\]

The singular form \([L]\) is unique for every such plane. More
generally, every coefficient subspace \(\mathcal S\subset M_1\)
of dimension at least two with \(\dim S_2\mathcal S\le5\) is
contained in a unique \(G_L\). In particular,
\(\dim\mathcal S\le3\).

These five-shadow planes really contain general coefficients of
quadratic rank five. Thus the previous exclusion of coefficient
lines whose individual ranks are all at most four cannot be
extended to all five-shadow planes by a body-only argument.

## 2. The complete presentation and the three-dimensional lift

The full degree-two relation space is the seven coefficients of

\[
(x+2ty+t^2z)^2(e+tf)^2=\sum_{j=0}^6t^jR_j.
\tag{2.1}
\]

Explicitly,

\[
\begin{aligned}
R_0&=x^2e^2,\\
R_1&=4xye^2+2x^2ef,\\
R_2&=(2xz+4y^2)e^2+8xyef+x^2f^2,\\
R_3&=4yze^2+(4xz+8y^2)ef+4xyf^2,\\
R_4&=z^2e^2+8yzef+(2xz+4y^2)f^2,\\
R_5&=2z^2ef+4yzf^2,\\
R_6&=z^2f^2.
\end{aligned}
\tag{2.2}
\]

The entire degree-three relation space is the injective image of
\(S_1\otimes\langle R_0,\ldots,R_6\rangle\). The first
syzygy degree is five, so there are no omitted relation
dependencies at the degree in use.

Set

\[
\alpha=xe^2,\qquad
\beta=2ye^2+3xef,\qquad
\delta=\frac13ze^2+2yef+xf^2,
\tag{2.3}
\]

and let \(G=\langle\alpha,\beta,\delta\rangle\). The exact
five-dimensional quadratic target of the preceding null line
\(\Pi_0=\langle\alpha,\beta\rangle\) has the independent basis

\[
T_1=y^2\alpha,\quad T_2=yz\alpha,\quad T_3=z^2\alpha,
\quad T_4=yz\beta,\quad T_5=z^2\beta.
\tag{2.4}
\]

Its independence is also the \(s=1\) case of the complete relation
calculation in the preceding plane theorem. The full multiplication
table, in the actual quotient, is

| Quadratic | \(\alpha\) | \(\beta\) | \(\delta\) |
| --- | --- | --- | --- |
| \(x^2\) | \(0\) | \(0\) | \(8T_1\) |
| \(xy\) | \(0\) | \(-4T_1\) | \(\frac43T_2\) |
| \(xz\) | \(0\) | \(-4T_2\) | \(-\frac53T_3-2T_4\) |
| \(y^2\) | \(T_1\) | \(-\frac32T_2\) | \(-\frac13T_4\) |
| \(yz\) | \(T_2\) | \(T_4\) | \(-\frac13T_5\) |
| \(z^2\) | \(T_3\) | \(T_5\) | \(0\) |

Here are explicit polynomial identities proving the new last
column, rather than merely reporting ranks:

\[
\begin{aligned}
x^2\delta-8T_1&=xR_2-3yR_1-\frac53zR_0,\\
xy\delta-\frac43T_2&=\frac14xR_3-\frac12zR_1,\\
xz\delta+\frac53T_3+2T_4&=zR_2,\\
y^2\delta+\frac13T_4&=\frac14yR_3,\\
yz\delta+\frac13T_5&=\frac14zR_3,\\
z^2\delta&=\frac13(zR_4-yR_5+xR_6).
\end{aligned}
\tag{2.5}
\]

Consequently

\[
\boxed{S_2G=\langle T_1,\ldots,T_5\rangle.}
\tag{2.6}
\]

Every plane in \(G\) therefore has joint shadow exactly five.
The inverse-image statement will follow globally from Theorem 1.1,
not from replacing the target relations by independent entries.

## 3. Individual ranks and the quartic annihilator map

For \(\gamma=a\alpha+b\beta+c\delta\), the table gives the
following actual matrix for \(S_2\to S_2G\), with columns
\(x^2,xy,xz,y^2,yz,z^2\):

\[
\mathsf M(a,b,c)=
\begin{pmatrix}
8c&-4b&0&a&0&0\\
0&\frac43c&-4b&-\frac32b&a&0\\
0&0&-\frac53c&0&0&a\\
0&0&-2c&-\frac13c&b&0\\
0&0&0&0&-\frac13c&b
\end{pmatrix}.
\tag{3.1}
\]

The minor on the first five columns is
\(-160c^5/81\). If \(c=0\), the table directly separates four
outputs when \(b\ne0\), and three when \(b=0,a\ne0\). Thus

\[
\boxed{
\dim S_2\gamma=
\begin{cases}
5,&c\ne0,\\
4,&c=0,\ b\ne0,\\
3,&c=b=0,\ a\ne0.
\end{cases}}
\tag{3.2}
\]

In particular \([\alpha]\) is the unique rank-three coefficient
in \(\mathbb P(G)\). The whole line
\(\mathbb P\langle\alpha,\beta\rangle\) has rank at most four,
in agreement with the preceding complete classification.

When \(c\ne0\), its unique quadratic annihilator is the line
spanned by

\[
\begin{aligned}
Q(a,b,c)={}&(36a^2c^2-270ab^2c+405b^4)x^2\\
&+(-360abc^2+810b^3c)xy+48ac^3xz\\
&+(-288ac^3+720b^2c^2)y^2+240bc^3yz+80c^4z^2.
\end{aligned}
\tag{3.3}
\]

Multiplying (3.1) by its six displayed coefficients proves the
annihilator identity exactly. For a coefficient plane in \(G\)
which avoids \([\alpha]\), formula (3.3) has no base point on
its projective line: at \(c\ne0\) its last coefficient is nonzero,
and at the unique \(c=0\) point one has \(b\ne0\) and a
nonzero first coefficient. Hence its extended annihilator map
has hyperplane pullback \(\mathcal O_{\mathbb P^1}(4)\).
It has exactly one rank-four coefficient and no rank-three
coefficient.

For example,

\[
\boxed{\langle\beta,\alpha+\delta\rangle}
\tag{3.4}
\]

is a genuine five-shadow plane whose general individual rank is
five. This is a body example and does not construct a raw source
for a generic actual ternary net.

## 4. The closed three-dimensional family

The equivariant operator in (1.4) can alternatively be written

\[
F=\frac35\operatorname{id}+\frac25\tau-\frac9{10}P_0,
\tag{4.1}
\]

where \(\tau\) interchanges the two \(V_2\) factors and \(P_0\)
is the invariant projection. This gives

\[
F(x\otimes e^2)=\alpha,\qquad
F(x\otimes ef)=\frac15\beta,\qquad
F(x\otimes f^2)=\frac3{10}\delta.
\tag{4.2}
\]

For the last identity, the invariant vector is
\(ze^2-2yef+xf^2\), and its coefficient in the invariant
projection of \(x\otimes f^2\) is \(1/3\). Thus \(G=G_x\).

For each null root, equivariance transports the complete table
(2.6). It follows that the closed family

\[
\mathcal F=
\{F(L\otimes P):[L]\in\nu_2\mathbb P(H),\ P\in\operatorname{Gr}(2,V_2)\}
\tag{4.3}
\]

lies in \(\mathcal Z\). It is a smooth copy of
\(\mathbb P^1\times\mathbb P^2\). To see that the displayed map
is a closed embedding, first remove the invertible exterior
operator \(\Lambda^2F\). Its Pluecker map is

\[
([v],[P])\longmapsto[v^4\otimes\Lambda^2P]
\quad\text{in}\quad
\mathbb P(\operatorname{Sym}^2V_2\otimes\Lambda^2V_2).
\tag{4.4}
\]

This is the product of the degree-four Veronese embedding and the
linear Pluecker embedding of \(\operatorname{Gr}(2,V_2)\), followed
by Segre. In particular it is a closed embedding. Also
\(G_L\cap G_{L'}=0\) for distinct \([L],[L']\), since this
holds before applying \(F\).

## 5. There is exactly one Borel-fixed five-shadow plane

Let the upper Borel be generated by the diagonal torus and \(E\)
in (1.1). The highest vectors in \(M_1\) are

\[
\alpha=xe^2\quad(\text{weight }4),\qquad
\theta=ye^2-xef\quad(\text{weight }2),\qquad
\kappa_0=ze^2-2yef+xf^2\quad(\text{weight }0).
\tag{5.1}
\]

Every Borel-fixed two-plane is of one of the following three
forms. This exhausts its torus weights and its at-most-length-two
nilpotent \(E\)-chain:

\[
\begin{array}{ll}
\mathrm{I}:&\langle\alpha,\ u\,ye^2+v\,xef\rangle,\quad(u,v)\ne(0,0),\\
\mathrm{II}:&\langle\alpha,\kappa_0\rangle,\\
\mathrm{III}:&\langle\theta,\ r\,ze^2+s\,yef+t\,xf^2\rangle,
\quad r+s+t=0.
\end{array}
\tag{5.2}
\]

The first and third lists include the planes spanned by two
highest vectors. A prospective chain from weight minus two to
the weight-zero highest vector is also impossible: that highest
vector is the invariant \(V_0\) summand and has no \(E\)-preimage
in the direct decomposition \(V_4\oplus V_2\oplus V_0\).
No negative-weight highest vector exists. These observations
exclude every remaining weight combination.

For type I, the three outputs of \(\alpha\) have weights
\(4,2,0\). Write \(\xi=u\,ye^2+v\,xef\). Its \(yz\) output
is independent of \(z^2\alpha\), and its \(z^2\) output is
nonzero; they supply new weight-zero and weight-minus-two
directions. These assertions follow directly from (2.2): at
weight zero compare \(xR_4,yR_3,zR_2\), and at weight minus two
compare \(xR_5,yR_4,zR_3\). The absent \(y^3ef\), respectively
\(y^3f^2\) and \(y^2zef\), force every possible relation
coefficient to vanish.

Its remaining \(y^2\) output lies in the weight-two line
\(\mathbb C yz\alpha\) exactly when

\[
3u-2v=0.
\tag{5.3}
\]

For an explicit verification, compare
\(y^2\xi-wyz\alpha\) with
\(i xR_3+j yR_2+k zR_1\). The coefficients of \(x^2yf^2\)
and \(x^2zef\) give \(j=-4i,k=-2i\); the \(y^3e^2\) and
\(xy^2ef\) coefficients then give \(u=-16i,v=-24i\).
Thus (5.3) is necessary and sufficient. If it fails the joint
target has at least six independent directions. If it holds,
the plane is exactly \(\Pi_0=\langle\alpha,\beta\rangle\).

Type II is excluded because \(\kappa_0\) has individual
quadratic rank six. The map \(S_2\to M_3\) on this invariant
coefficient has nonzero maps on both irreducible pieces
\(V_4,V_0\): \(x^2\kappa_0=16T_1\ne0\); and the nonzero
invariant polynomial
\((xz-y^2)\kappa_0\) cannot lie in the relation module
\(V_2\otimes V_6=V_8\oplus V_6\oplus V_4\), which contains
no invariant vector.

For type III, \(\theta\) itself has quadratic rank five, with
image weights \(4,2,2,0,-2\), by the same type-I calculation.
If \(\xi=rze^2+syef+txf^2\) supplied no sixth output, then
\(z^2\xi=0\) because the weight-minus-four target is absent
from \(S_2\theta\). Comparing \(zR_4,yR_5,xR_6\) gives
\(s=6r\). Together with \(r+s+t=0\), this makes
\(\xi=r(ze^2+6yef-7xf^2)\).

If \(r\ne0\), its \(xz\) output cannot be a multiple of
\(yz\theta\). Indeed, compare
\(xz(ze^2+6yef-7xf^2)-k yz\theta\) with
\(i xR_4+j yR_3+\ell zR_2\). The absent \(y^3ef\) term
forces \(j=0\), and the absent \(xy^2f^2\) term forces
\(i=0\). The \(x^2zf^2\) coefficient then gives
\(\ell=-7\), whereas the \(xz^2e^2\) coefficient requires
\(2\ell=1\), a contradiction. Thus type III is also excluded.

We have proved

\[
\boxed{\Pi_0\text{ is the unique Borel-fixed point of }\mathcal Z.}
\tag{5.4}
\]

## 6. Exact tangent space at the fixed plane

Since the rank at \(\Pi_0\) is five, the tangent equations for
the determinantal condition are precisely: the variation of
each kernel relation must stay in the existing target \(T\).
This is also immediate by putting the rank-five multiplication
matrix into block form and differentiating its six-minors.

Write a variation as
\(\alpha+\epsilon u,\beta+\epsilon v\), modulo changes of
basis in \(\Pi_0\). A complete independent set of seven kernel
relations at \(\Pi_0\) gives

\[
\begin{gathered}
x^2u,\quad xyu,\quad xzu,\quad x^2v,\\
xyv+4y^2u,\quad xzv+4yzu,\quad y^2v+\frac32yzu
\quad\in T.
\end{gathered}
\tag{6.1}
\]

Use the source basis

\[
\mathcal B=(ze^2,zef,zf^2,ye^2,yef,yf^2,xe^2,xef,xf^2),
\tag{6.2}
\]

and write \(u=\sum_{i=0}^8u_i\mathcal B_i\), and similarly
for \(v\). A basis of \(M_3/T\) is

\[
\mathcal Q=(y^3e^2,y^3ef,y^3f^2,z^3e^2).
\tag{6.3}
\]

For reproducibility, the entire quotient action on an arbitrary
\(u\) is the following table. All four entries are coordinates
in (6.3); each row is an exact reduction using (2.2).

| Multiplier | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| \(x^2\) | \(\frac43u_5\) | \(-\frac83u_2\) | \(0\) | \(0\) |
| \(xy\) | \(-\frac23u_4+\frac43u_8\) | \(\frac43(u_1-u_5)\) | \(\frac43u_2\) | \(0\) |
| \(xz\) | \(0\) | \(\frac43u_4-\frac83u_8\) | \(-\frac83u_1+\frac43u_5\) | \(0\) |
| \(y^2\) | \(u_3-\frac23u_7\) | \(-2u_0+u_4-\frac43u_8\) | \(-\frac43u_1+u_5\) | \(\frac1{12}u_2\) |
| \(yz\) | \(0\) | \(-2u_3+\frac43u_7\) | \(4u_0-\frac43u_4+\frac43u_8\) | \(-\frac16u_1+\frac1{12}u_5\) |
| \(z^2\) | \(0\) | \(0\) | \(4u_3-\frac83u_7\) | \(u_0-\frac16u_4\) |

Substituting this table into (6.1) gives exactly

\[
\begin{gathered}
u_0=\frac13u_8,\qquad u_1=u_2=u_5=0,\qquad
u_4=2u_8,\\
u_3=\frac23u_7+\frac16v_4-\frac13v_8,\\
v_0=\frac14v_4-\frac16v_8,\qquad
v_1=v_2=v_5=0,\qquad v_3=\frac23v_7.
\end{gathered}
\tag{6.4}
\]

These are eleven independent linear equations in eighteen
coefficients. The free parameters are
\(u_6,u_7,u_8,v_4,v_6,v_7,v_8\). Four directions are changes
of the two source basis vectors inside \(\Pi_0\). Consequently

\[
\boxed{\dim T_{\Pi_0}\mathcal Z=7-4=3.}
\tag{6.5}
\]

This tangent computation is in the full actual multiplicity
module with its complete relation space. It is not a rank check
on any physical exterior-power matrix.

## 7. Global completion of the classification

Every nonempty closed Borel-stable subset of a projective linear
representation contains a Borel-fixed point. Here is the direct
argument needed in this setting. Starting from \([w]\), take the
limit of \([\exp(tE)w]\) as \(t\to\infty\); it is the last
nonzero \([E^jw]\), hence is fixed by the upper unipotent group.
Then take a diagonal-torus limit. The unipotent-fixed locus is
closed and torus-stable, so the limit is fixed by both groups.
Closedness preserves membership in the original subset.

Apply this in the Pluecker embedding of the Grassmannian. The
Borel is connected, so every irreducible component of
\(\mathcal Z\) is Borel-stable. By (5.4), every component
contains \(\Pi_0\). The smooth closed threefold \(\mathcal F\)
also passes through \(\Pi_0\). Thus the local dimension of
\(\mathcal Z\) there is at least three, while (6.5) bounds its
embedding dimension by three. The local ring is regular of
dimension three. It has one irreducible component, namely the
one supplied by \(\mathcal F\).

Every global component had to meet this point. Hence the
underlying variety is exactly \(\mathcal F\). The nonsmooth
locus of the determinantal scheme is a closed Borel-stable
subset; if nonempty it would again contain \(\Pi_0\), contrary
to regularity there. Thus the scheme is smooth everywhere and
equals the reduced \(\mathcal F\). This proves (1.6).

For the coefficient-space extension in Theorem 1.1, every
two-plane in \(\mathcal S\) lies in some \(G_L\). Two such
planes sharing a nonzero vector must use the same \(L\),
because different \(G_L\)'s have zero intersection. Fix one
plane and join one of its nonzero vectors to every remaining
vector of \(\mathcal S\). This puts all of \(\mathcal S\) in
the same \(G_L\), proving the assertion and the dimension bound.

In particular the full quadratic inverse image of the target in
(2.4) is exactly

\[
\boxed{\{u\in M_1:S_2u\subset T\}=G_x.}
\tag{7.1}
\]

## 8. Two normal forms for planes avoiding the rank-three coefficient

Inside \(G_x\), a plane avoiding \(\alpha\) is uniquely of
the form

\[
\Pi(t,u)=\langle\beta+t\alpha,\ \delta+u\alpha\rangle.
\tag{8.1}
\]

The actual raising action gives

\[
E\alpha=0,\qquad E\beta=5\alpha,\qquad
E\delta=\frac43\beta.
\tag{8.2}
\]

Thus \(\exp(vE)\), followed only by a source-basis change, sends

\[
t\longmapsto t+5v,\qquad
u\longmapsto u-\frac43tv-\frac{10}3v^2.
\tag{8.3}
\]

Choose \(v=-t/5\). The remaining parameter is
\(u+2t^2/15\). The actual diagonal action scales it by a
nonzero fourth power, so over \(\mathbb C\) there are exactly
two orbits among these planes:

\[
\boxed{
\Pi_\epsilon=\langle\beta,\delta+\epsilon\alpha\rangle,
\qquad \epsilon\in\{0,1\}.}
\tag{8.4}
\]

This is a classification using the body-preserving
\(\operatorname{SL}_2\), not arbitrary changes of its three
quadratic variables. Both normal forms have general individual
rank five and one rank-four coefficient. Neither contains a
rank-three coefficient.

## 9. Exact actual-net equations; remaining obligation

Let \(\Omega=x\Omega_x+y\Omega_y+z\Omega_z\) be the same
actual ternary skew net. Write

\[
\Lambda^2\Omega=
x^2M_{xx}+xyM_{xy}+xzM_{xz}+y^2M_{yy}+yzM_{yz}+z^2M_{zz},
\tag{9.1}
\]

where \(M_{ii}=\Lambda^2\Omega_i\) and the mixed \(M_{ij}\)
are its literal polarized coefficients, with no independent
choices. For a raw tensor
\(A\otimes\alpha+B\otimes\beta+C\otimes\delta\), the complete
table (2.5) gives exactly the five equations

\[
\begin{aligned}
M_{yy}A-4M_{xy}B+8M_{xx}C&=0,\\
M_{yz}A-(4M_{xz}+\tfrac32M_{yy})B+\tfrac43M_{xy}C&=0,\\
M_{zz}A-\tfrac53M_{xz}C&=0,\\
M_{yz}B-(2M_{xz}+\tfrac13M_{yy})C&=0,\\
M_{zz}B-\tfrac13M_{yz}C&=0.
\end{aligned}
\tag{9.2}
\]

For a coefficient-rank-two source in either normal form (8.4),
write it as
\(B\otimes\beta+C\otimes(\delta+\epsilon\alpha)\), with
\(B,C\) independent. The exact system becomes

\[
\boxed{
\begin{aligned}
-4M_{xy}B+(8M_{xx}+\epsilon M_{yy})C&=0,\\
-(4M_{xz}+\tfrac32M_{yy})B+
(\tfrac43M_{xy}+\epsilon M_{yz})C&=0,\\
(\epsilon M_{zz}-\tfrac53M_{xz})C&=0,\\
M_{yz}B-(2M_{xz}+\tfrac13M_{yy})C&=0,\\
M_{zz}B-\tfrac13M_{yz}C&=0.
\end{aligned}}
\tag{9.3}
\]

In particular the response-five complementary member at a
response-seven source must have the reducible nonsquare
quadratic relation encoded by the third line. All other four
equations remain coupled to it. The bare square-output
isolation used for \(\langle\alpha,\beta\rangle\) does not
apply: the \(\delta\) column contributes essential additional
terms to both formerly isolated outputs.

For example, if \(u_z\) spans \(\ker\Omega_z\), the last and
third equations of (9.2), contracted with \(u_z\), impose

\[
C(\Omega_xu_z),\ C(\Omega_yu_z)\in\mathbb C u_z.
\tag{9.4}
\]

These are necessary same-net restrictions. They do not imply
\(C=0\) or decomposability by themselves.

The companion [rank-three-member theorem](rank-three-integration.md)
now supplies the required actual exclusion, including all
positive-label types and all auxiliary wedge pairings.

**Corollary 9.1.** For every odd \(q\ge11\), on the common
actual-net open, any nonzero coefficient-rank-two raw projection
onto a depth-one \(b=2\) module and a symplectic-factor functional,
whose joint quadratic target has dimension five, has one of
the two coefficient normal forms (8.4). Its entire raw equation
is (9.3).

**Proof.** Theorem 1.1 places the coefficient plane in one
\(G_L\). The actual rank-three-member theorem says that the
plane cannot contain its unique rank-three coefficient. An
actual body \(\operatorname{SL}_2\) change sends \(L\) to
\(x\), and Section 8 supplies the two normal forms. The table
in Section 2 retains every output, so (9.3) is equivalent to
the original projected raw equation. \(\square\)

There is also a uniform exact auxiliary restriction on its
third equation. Put

\[
X=\Omega_x,\qquad Z=\Omega_z,\qquad
Z'=\frac\epsilon2 Z-\frac53X.
\tag{9.5}
\]

Its operator is precisely the literal polarization
\(\mathcal P(Z,Z')\). The new
[complete polarized binary-kernel theorem](polarized-binary-kernel.md)
therefore gives

\[
\boxed{
C\in\ker\mathcal P(Z,Z')\subset\Lambda^2F_{\{y=0\}},
\qquad\dim\ker\mathcal P(Z,Z')=h=\frac{q-1}2.}
\tag{9.6}
\]

Here \(F_{\{y=0\}}\) is the full \((h+1)\)-dimensional
Pfaffian span of that actual binary restriction. The cited
theorem gives all \(h\) kernel basis vectors in endpoint-adapted
Pfaffian coordinates, including its nondecomposable members.
The kernel is not replaced by a square relation or a Grassmann
pencil. All other four equations in (9.3) still have to hold.

Neither this note nor the binary restriction proves injection
for either complete system (9.3). No complete assertion for
depths \(s\ge2\) is made here.

All symplectic multiplicities remain available through actual
body projections. Full eta does not preserve those projections.
The eta coefficient-span incidence, its fourth and third exterior
shadows, incoming image, primitive corrections, and complete
corrected differential remain the obligations in the original
first-wall problem. The present full body classification proves
neither complete second-compound injectivity nor generic RC.

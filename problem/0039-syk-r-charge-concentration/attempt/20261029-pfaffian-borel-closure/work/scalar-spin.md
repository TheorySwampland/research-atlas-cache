# A reducible actual spin net closes every scalar five-shadow source

Date: 2026-10-29. Status: the uniform scalar exclusion below is proved.
It applies to every odd \(q\ge5\) at scalar depths \(s\ge3\),
and, after intersecting the inherited two initial-depth opens, to
the entire scalar projection for every odd \(q\ge9\). All
coefficient ranks, full symplectic multiplicities, and the literal
compound of one actual matrix are retained. This is a raw-source
theorem, not full eta-cohomology exactness or RC.

## 1. Complete scalar modules and the result

Put \(q=2h+1\). The full scalar module of depth \(s\) is
\(A_s=S/\operatorname{Ann}(Q^s)\), where
\(S=\mathbb C[x,y,z]\) is the polynomial ring on the actual
body two-forms. Its critical source and quadratic target are

\[
(A_s)_{s-1}=S_{s-1},\qquad
(A_s)_{s+1}=S_{s+1}/\mathcal H_{s+1}.
\tag{1.1}
\]

Here \(\mathcal H_{s+1}\) is the entire harmonic Cartan
relation. No target relation is omitted. The full presentation,
and the body facts used below, are proved in
[scalar-shadow.md](scalar-shadow.md).

For a tensor \(a\in\Lambda^2U\otimes S_{s-1}\), let

\[
\mathcal S(a)=\operatorname{im}
[(\Lambda^2U)^*\longrightarrow S_{s-1}],
\qquad \sigma_2(a)=\dim S_2\mathcal S(a),
\tag{1.2}
\]

where the second image is taken in the full target (1.1).
Write \(K_\Omega^{(s)}\) for the literal second compound
of an actual alternating net \(\Omega\), followed by this
body multiplication.

**Theorem 1.1.** For every odd \(q\ge5\), one explicitly
constructed actual equivariant net satisfies, simultaneously for
every scalar depth \(s\ge3\),

\[
\boxed{K_\Omega^{(s)}a=0,\quad\sigma_2(a)\le5
\quad\Longrightarrow\quad a=0.}
\tag{1.3}
\]

For every finite set of these depths, (1.3) consequently holds
on a nonempty generic actual-net open. In particular the same
statement holds simultaneously at all physical scalar depths
\(3\le s\le h+1\), with arbitrary coefficient rank.

The construction uses one spin-two or spin-three summand and
symplectically paired spin-half summands. This change of the
auxiliary representation is essential: §3 exhibits a precise
small-shadow kernel for the irreducible spin-\(h\) net.

## 2. Exact body spans and their actual equations

The body raising convention is

\[
E_Bx=0,\qquad E_By=x,\qquad E_Bz=2y.
\tag{2.1}
\]

Let \(B\) be the corresponding torus and raising subgroup.
For \(s\ge3\), the complete list of \(B\)-stable
nonzero coefficient spaces of quadratic shadow at most five is

\[
\mathbb C\alpha_s,\qquad
\Pi_s=\langle\alpha_s,\beta_s\rangle,
\qquad
G^{\mathrm{sc}}_x\text{ only when }s=3,
\tag{2.2}
\]

where

\[
\alpha_s=x^{s-1},\quad \beta_s=x^{s-2}y,
\quad
G^{\mathrm{sc}}_x=\langle x^2,xy,\gamma\rangle,
\quad \gamma=xz+6y^2.
\tag{2.3}
\]

There are no larger \(B\)-stable five-shadow spaces.
These are fixed-point statements; no classification of every
nonfixed scalar plane or exceptional three-space is required.

The full quadratic target of \(\Pi_s\) has independent basis

\[
T_1=y^2\alpha_s,\quad T_2=yz\alpha_s,
\quad T_3=z^2\alpha_s,\quad T_4=yz\beta_s,
\quad T_5=z^2\beta_s.
\tag{2.4}
\]

Its complete multiplication relations are

\[
\begin{gathered}
x^2\alpha_s=xy\alpha_s=x^2\beta_s=0,
\qquad xz\alpha_s=-2sT_1,\\
xy\beta_s=T_1,\qquad xz\beta_s=T_2,
\qquad y^2\beta_s=-\frac{3}{2(s-1)}T_2.
\end{gathered}
\tag{2.5}
\]

Use auxiliary operators \(E,F,H\) with
\([E,F]=H\), \([H,E]=2E\), \([H,F]=-2F\),
and the actual net

\[
\Omega=xF-yH-zE.
\tag{2.6}
\]

On any two auxiliary factors, abbreviate

\[
\begin{gathered}
HH=H_1H_2,\quad EE=E_1E_2,\quad
FH=F_1H_2+H_1F_2,\\
FE=F_1E_2+E_1F_2,\quad
HE=H_1E_2+E_1H_2,\quad R=E_1+E_2,\quad D=F_1+F_2.
\end{gathered}
\tag{2.7}
\]

The actual compound coefficients of the monomials
\(x^2,xy,xz,y^2,yz,z^2\) are respectively
\(F_1F_2,-FH,-FE,HH,HE,EE\). Thus the source
\(A\alpha_s+B\beta_s\) has zero image exactly when

\[
\begin{aligned}
(HH+2sFE)A-FH B&=0,\\
HE A-\left(FE+\frac{3}{2(s-1)}HH\right)B&=0,\\
EE A&=0,\\
HE B&=0,\\
EE B&=0.
\end{aligned}
\tag{2.8}
\]

The scalar term \(2sFE\) is required by the actual
annihilator \(\langle x^2,xy,xz+2sy^2\rangle\)
of \(\alpha_s\). Replacing it with the positive-label
annihilator \(xS_1\) would change the problem.

At \(s=3\), the complete table for \(\gamma\) is

\[
\begin{gathered}
x^2\gamma=z^2\gamma=0,\qquad
xy\gamma=-\tfrac72T_2,\qquad
xz\gamma=T_3+6T_4,\\
y^2\gamma=-\tfrac94T_3-17T_4,\qquad
yz\gamma=-\tfrac72T_5.
\end{gathered}
\tag{2.9}
\]

Therefore the entire source \(A\alpha_3+B\beta_3+C\gamma\)
has zero image exactly when

\[
\begin{aligned}
(HH+6FE)A-FH B&=0,\\
HE A-(FE+\tfrac34HH)B+\tfrac72FH C&=0,\\
EE A-(FE+\tfrac94HH)C&=0,\\
HE B-(6FE+17HH)C&=0,\\
EE B-\tfrac72HE C&=0.
\end{aligned}
\tag{2.10}
\]

All five equations in each system come from one matrix (2.6).
The fixed spans are \(B\)-stable, with

\[
E_B\beta_s=\alpha_s,\qquad E_B\gamma=14\beta_3.
\tag{2.11}
\]

Since (2.6) is diagonally equivariant, a nonzero restricted
kernel would contain a highest weight vector. For the plane its
coefficients obey

\[
RB=0,\qquad RA=-B;
\tag{2.12}
\]

for the exceptional three-space they obey

\[
RC=0,\qquad RB=-14C,\qquad RA=-B.
\tag{2.13}
\]

It suffices to exclude these highest vectors in each complete
auxiliary block of the chosen representation.

## 3. The irreducible-spin obstruction and its precise scope

First take the irreducible auxiliary spin \(j\), on
\(R_j=\operatorname{Sym}^{2j}\mathbb C^2\), where \(j\)
is an integer. On its alternating square the highest vectors are

\[
v_J=\mathfrak d^{\,n}(u_1u_2)^J,\qquad
\mathfrak d=u_1v_2-v_1u_2,\qquad
n=2j-J,\quad J=1,3,\ldots,2j-1.
\tag{3.1}
\]

Every odd spin appears once and no even spin appears. This
explicit decomposition is also the one used in the previous
[complete three-space proof](../../20261029-pfaffian-three-space/work/depth-one-representation.md).

On the affine chart \(u_1=u_2=1\), put
\(t_i=v_i\), \(\tau=t_1+t_2\), and \(d=t_2-t_1\).
Then

\[
E_i=\partial_{t_i},\qquad
F_i=2j\,t_i-t_i^2\partial_{t_i},\qquad
H_i=2j-2t_i\partial_{t_i}.
\tag{3.2}
\]

In a highest kernel vector on \(\Pi_s\), if \(B\ne0\)
we may normalize \(B=v_J\). The absence of even highest
spin makes the solution of (2.12) unique:

\[
A=-\frac1{2J}Dv_J.
\tag{3.3}
\]

The last equation in (2.8) uses

\[
EEv_J=
\begin{cases}
-n(n-1)\mathfrak d^{\,n-2}(u_1u_2)^{J+2},&n\ge3,\\
0,&n=1.
\end{cases}
\tag{3.4}
\]

Thus \(n=1,J=2j-1\), and on the chart
\(B=d,A=-\tau d/2\). Directly from (3.2),

\[
\begin{gathered}
HH(\tau d)=(J-3)(J+1)\tau d,\qquad
FE(\tau d)=0,\\
FH(d)=J(J+1)\tau d.
\end{gathered}
\tag{3.5}
\]

The first raw equation in (2.8) is therefore

\[
\boxed{-6j(j-1)\tau d\ne0\qquad(j\ge2).}
\tag{3.6}
\]

If \(B=0\), a highest \(A\) is some \(v_J\).
Again (3.4) forces \(n=1,J=2j-1\). Here

\[
HH A=4j(j-1)A,\qquad FE A=-2jA,
\qquad HE A=EE A=0.
\tag{3.7}
\]

The remaining necessary and sufficient equation is

\[
\boxed{(HH+2sFE)A=4j(j-s-1)A.}
\tag{3.8}
\]

Consequently the irreducible spin-\(h\) net has an exact
rank-one raw kernel at every \(h\ge4\), in scalar depth
\(s=h-1\ge3\):

\[
\boxed{
v_{2h-1}\otimes x^{h-2}\ne0,
\qquad K_{\Omega_*}^{(h-1)}
(v_{2h-1}\otimes x^{h-2})=0.}
\tag{3.9}
\]

Its body quadratic shadow is exactly three. This is a genuine
obstruction to this particular irreducible equivariant witness,
including its use in a Borel-fixed incidence proof. It is not
a generic raw-kernel obstruction or an RC counterexample.

The coefficient in (3.8) suggests the repair: use only integer
spins \(j=2,3\) in the odd-dimensional block. Their possible
resonant depths are respectively one and two, which already have
separate full generic injections in the range needed below.

## 4. The reducible orthogonal representation in every odd dimension

For every odd \(q=2h+1\ge5\), choose

\[
(j,b)=
\begin{cases}
(2,(h-2)/2),&h\text{ even},\\
(3,(h-3)/2),&h\text{ odd}.
\end{cases}
\tag{4.1}
\]

In the odd case \(h\ge3\), so \(b\) is always a
nonnegative integer. Let \(T=\operatorname{Sym}^1\mathbb C^2\)
be the spin-half representation, and let \(K\) have dimension
\(2b\), with a nondegenerate alternating form. Define

\[
\boxed{U=R_j\oplus(T\otimes K),
\qquad\dim U=(2j+1)+4b=2h+1.}
\tag{4.2}
\]

The even symmetric power \(R_j\) has an invariant symmetric
form. The invariant form on \(T\) is alternating; tensoring
it with the alternating form on \(K\) gives a symmetric
form on \(T\otimes K\). Their orthogonal direct sum is a
nondegenerate invariant symmetric form on \(U\).

Every infinitesimal spin operator is therefore skew-adjoint on
this same \(U\). After that fixed invariant identification
\(U\simeq U^*\), the matrix (2.6), acting by the displayed
representation, is an actual ternary alternating net. It is
diagonally equivariant, as the exact raising identity shows:

\[
x[E,F]-xH-y[E,H]-2yE=0.
\tag{4.3}
\]

The lowering and torus identities hold as well.

The auxiliary exterior square decomposes completely as

\[
\begin{aligned}
\Lambda^2U={}&\Lambda^2R_j
\oplus(R_j\otimes T\otimes K)\\
&\oplus(\Lambda^2T\otimes\operatorname{Sym}^2K)
\oplus(\operatorname{Sym}^2T\otimes\Lambda^2K).
\end{aligned}
\tag{4.4}
\]

All compound coefficients preserve these summands and act
trivially on the displayed multiplicity factors. It is enough
to prove the required restrictions on exactly three auxiliary
types:

\[
\Lambda^2R_j,\qquad R_j\otimes T,\qquad T\otimes T.
\tag{4.5}
\]

The proof on the full \(T\otimes T\) implies both its
symmetric and alternating restrictions. Thus arbitrary numbers
of paired half-spin summands introduce no additional block types.
This is a uniform decomposition of every odd-dimensional
representation (4.2), rather than a check of selected physical
values of \(q\).

## 5. The integer-spin exterior block

For \(j=2,3\) and every \(s\ge3\), equations (3.6)
and (3.8) are both nonzero. They prove injection on the entire
\(\Lambda^2R_j\otimes\Pi_s\), including the line
\(\alpha_s\).

It remains to consider the full exceptional \(G^{\mathrm{sc}}_x\)
at \(s=3\). If a highest kernel vector has \(C=0\),
the plane injection already applies. Otherwise normalize
\(C=v_J\). Equation (2.13) and the same absence of even
auxiliary highest spin give

\[
B=-\frac7J Dv_J,
\qquad C=d^n,\qquad B=-7\tau d^n
\quad\text{on the chart.}
\tag{5.1}
\]

No condition on the possible extra highest component of \(A\)
is needed: the fourth row of (2.10) does not involve \(A\).
For clarity put \(P_n=n(n-1)d^{n-2}\) when \(n\ge3\),
and \(P_1=0\). The exact derivatives are

\[
\begin{aligned}
HH(d^n)&=(J^2-n)d^n-\tau^2P_n,\\
FE(d^n)&=-\left(Jn+\tfrac12n(n+1)\right)d^n
+\tfrac12\tau^2P_n,\\
HE(\tau d^n)&=2(J+n)d^n+2\tau^2P_n.
\end{aligned}
\tag{5.2}
\]

Substitution in that fourth row cancels every \(\tau^2P_n\)
term and leaves

\[
\boxed{4[3j(j+1)-5J(J+1)]C.}
\tag{5.3}
\]

For \(j=2\), \(3j(j+1)=18\); for \(j=3\), it is
\(36\). Neither integer is divisible by five, whereas
\(5J(J+1)\) is. Thus (5.3) never vanishes. This excludes
every highest kernel vector on the entire exceptional three-space
for both allowed integer-spin blocks.

## 6. The mixed integer-spin and half-spin block

On \(R_j\otimes T\), use chart coordinates \(t_1,t_2\),
with polynomials of degrees at most \(2j,1\) in the two
variables. The actual operators are

\[
\begin{array}{lll}
E_1=\partial_{t_1},&
F_1=2j\,t_1-t_1^2\partial_{t_1},&
H_1=2j-2t_1\partial_{t_1},\\
E_2=\partial_{t_2},&
F_2=t_2-t_2^2\partial_{t_2},&
H_2=1-2t_2\partial_{t_2}.
\end{array}
\tag{6.1}
\]

The complete tensor product has spins \(j+\tfrac12\) and
\(j-\tfrac12\), each once. Their highest vectors on the
chart are respectively \(1\) and \(d=t_2-t_1\).
Indeed the homogeneous highest vectors are
\(u_1^{2j}u_2\) and
\((u_1v_2-v_1u_2)u_1^{2j-1}\), and their generated
dimensions sum to \(2(2j+1)\).

### 6.1. Every canonical plane

Consider a highest vector satisfying (2.8) and (2.12).
If \(B=d\), the fourth raw row immediately contradicts

\[
HE(d)=2j-1\ne0.
\tag{6.2}
\]

If \(B=1\), its only possible preimage has the form

\[
A=a t_1+b t_2,\qquad a+b=-1.
\tag{6.3}
\]

The complete freedom in \(a,b\) retains the possible
highest-vector correction of the lower mixed spin. The first
raw row in (2.8) has coefficients

\[
\begin{aligned}
[t_1]:\ &(2j-2)a+4sjb-2j,\\
[t_2]:\ &-2jb+2sa-2j.
\end{aligned}
\tag{6.4}
\]

Using \(a+b=-1\), the second coefficient is
\(2(s+j)a\). It forces \(a=0\), hence \(b=-1\).
The first coefficient is then

\[
-2j(2s+1)\ne0.
\tag{6.5}
\]

If \(B=0\), a nonzero highest \(A\) is either \(1\)
or \(d\). The first case has
\((HH+2sFE)1=2j\ne0\), and the second violates
\(HE A=0\) by (6.2). This proves full plane injection
for the mixed block, for every \(s\ge3\).

### 6.2. The entire depth-three exceptional space

If \(C=0\), §6.1 applies. If \(C=d\), the weight
restriction and \(RB=-14d\) force

\[
B=-14t_1d.
\tag{6.6}
\]

The last row of (2.10) now equals

\[
\boxed{EE B-\tfrac72HE C
=-14-\tfrac72(2j-1)
=-\tfrac72(2j+3)\ne0.}
\tag{6.7}
\]

If \(C=1\), retain every allowed coefficient by writing

\[
B=a t_1+b t_2,\quad a+b=-14,
\qquad A=p t_1^2+r t_1t_2.
\tag{6.8}
\]

There is no \(t_2^2\) term because the second factor has
degree one. The highest equation \(RA=-B\) gives
\(r=-b\). The third raw row of (2.10) then gives

\[
-b-\frac92j=0,
\qquad b=-\frac92j.
\tag{6.9}
\]

The fourth raw row is
\(a+2jb-34j\). Substituting (6.8)–(6.9), it becomes

\[
\boxed{-\frac{18j^2+59j+28}{2}\ne0.}
\tag{6.10}
\]

All coefficients of the displayed polynomial are positive and
\(j=2,3\). This excludes every highest vector on the
mixed block of the complete exceptional three-space.

## 7. The two half-spin factors, with all their multiplicities

On \(T\otimes T\), both chart degrees are at most one.
Set

\[
E_i=\partial_{t_i},\qquad
F_i=t_i-t_i^2\partial_{t_i},\qquad
H_i=1-2t_i\partial_{t_i}.
\tag{7.1}
\]

The only auxiliary highest lines are \(1\) of spin one
and \(d=t_2-t_1\) of spin zero. The latter is an invariant
line, and cannot be a nonzero raising image: the weight-minus-two
source is \(\mathbb C t_1t_2\), whose raising image is
\(\mathbb C(t_1+t_2)\).

### 7.1. Every canonical plane

If \(B=d\), equation \(RA=-B\) has no solution by
the preceding observation. If \(B=1\), write

\[
A=a t_1+b t_2,\qquad a+b=-1.
\tag{7.2}
\]

The two coefficients of the first row in (2.8) are
\(-a+2sb-1\) and \(-b+2sa-1\). Their sum is

\[
\boxed{(2s-1)(a+b)-2=-(2s+1)\ne0.}
\tag{7.3}
\]

If \(B=0\), the possible highest vectors \(A=1,d\)
give respectively

\[
(HH+2sFE)1=1,\qquad
(HH+2sFE)d=-(2s+1)d.
\tag{7.4}
\]

They are nonzero. Thus the full \(T\otimes T\) plane
restriction is injective at every indicated scalar depth.

### 7.2. The entire exceptional three-space

If \(C=d\), the highest equation \(RB=-14C\) is
impossible because the invariant line has no raising preimage.
If \(C=1\), write
\(B=a t_1+b t_2\), with \(a+b=-14\). The fourth
row of (2.10) is exactly

\[
\boxed{HE B-(6FE+17HH)C=(a+b)-17=-31\ne0.}
\tag{7.5}
\]

If \(C=0\), §7.1 applies. This completes the entire
half-spin tensor block. The symmetric and alternating
restrictions, with their full multiplicities in (4.4), are
therefore injective as well.

## 8. Every coefficient rank through one closed projective locus

Sections 5–7 prove that the single actual net on (4.2) is
injective on

\[
\Lambda^2U\otimes\Pi_s\quad(s\ge3),
\qquad
\Lambda^2U\otimes G^{\mathrm{sc}}_x\quad(s=3).
\tag{8.1}
\]

This includes all auxiliary coefficient correlations and each
\(\alpha_s\) line. No independent compound entries have
been introduced by the representation decomposition.

For a general tensor in the entire scalar source, define

\[
\Phi_a:S_2\otimes(\Lambda^2U)^*\to(A_s)_{s+1},
\qquad \Phi_a(Q\otimes\lambda)
=Q(\lambda\otimes1)a.
\tag{8.2}
\]

Its entries are linear in \(a\), and its image is exactly
the full quadratic shadow \(S_2\mathcal S(a)\). Thus

\[
\{[a]\in\mathbb P(\Lambda^2U\otimes S_{s-1}):
K_\Omega^{(s)}a=0,\quad
\operatorname{rank}\Phi_a\le5\}
\tag{8.3}
\]

is closed, projective, and stable under the diagonal Borel.
If it were nonempty, a raising limit followed by a torus limit
would give a Borel-fixed tensor line in the same locus. More
explicitly, the last nonzero coefficient of \(\exp(tE)a\)
is raising-fixed; the torus normalizes that subgroup, so a
subsequent extremal-weight limit remains raising-fixed and
becomes torus-fixed. Closedness preserves both equations in
(8.3), including every drop of coefficient rank.

The full coefficient space of such a fixed tensor is Borel-stable:
the auxiliary invertible action changes only its coefficient
basis, while the body action transports the space. The complete
list (2.2) then puts that tensor in one of the restrictions
already excluded in (8.1). Hence (8.3) is empty. This proves
the fixed-net assertion (1.3), for all \(s\ge3\).

## 9. Generic openness and the full scalar projection

Let \(\mathcal N=S_1\otimes\Lambda^2U^*\) be the
affine parameter space of actual ternary alternating nets.
The incidence

\[
\{(\Omega,[a])\in
\mathcal N\times\mathbb P(\Lambda^2U\otimes S_{s-1}):
K_\Omega^{(s)}a=0,\quad
\operatorname{rank}\Phi_a\le5\}
\tag{9.1}
\]

is closed: the compound is polynomial in the same three
alternating matrices, and the shadow constraint is determinantal.
Projection to \(\mathcal N\) is proper. Its image is
therefore closed, and the actual witness (4.2) lies outside it.
The complement is a nonempty Zariski open. The same witness
works for every positive depth under consideration, so all
finitely many physical depths \(3\le s\le h+1\) hold
on a common nonempty open.

For \(s=1\), the inherited
[bare-channel theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-anisotropy.md)
proves complete actual injection on a nonempty open for
\(h\ge3\). For \(s=2\), the
[complete first-interior theorem](../../20261028-pfaffian-response-nine/work/first-interior-compound.md)
proves complete actual injection for \(h\ge4\). Intersect
these two opens with the preceding open. The actual net space is
irreducible, so the intersection is nonempty for \(h\ge4\).
The different witness families need not coincide.

Let \(W_s\) denote the entire symplectic factor of scalar
depth \(s\). The full scalar part of the physical raw source
is

\[
\bigoplus_{s=1}^{h+1}W_s\otimes S_{s-1}.
\tag{9.2}
\]

Suppose a complete actual raw second-compound source has global
quadratic shadow at most five. Project to any scalar depth and
apply an arbitrary linear functional to its complete \(W_s\).
This operation commutes with body multiplication and the same
actual compound. The projected tensor still has zero raw image,
and its shadow is a projection of the global shadow, hence is
at most five.

At depths \(s\ge3\), Theorem 1.1 makes every such
projection zero. At \(s=1,2\), the two complete inherited
injections do so. Taking all linear functionals retains every
symplectic coefficient and proves the following.

**Corollary 9.1.** For every odd \(q\ge9\), a nonempty
generic actual-net open satisfies

\[
\boxed{
K_\Omega a=0,\quad\dim S_2\mathcal S(a)\le5
\quad\Longrightarrow\quad \operatorname{pr}_{b=0}a=0.}
\tag{9.3}
\]

The conclusion removes the entire scalar projection, at every
depth, with arbitrary coefficient rank and arbitrary other-label
components in the source. In particular it closes the
shadow-at-most-five subcase of the previous scalar null-power
branch, together with scalar five-shadow planes without a
rank-three member. The null-power branch with larger joint
shadow remains outside the theorem. The depth-three three-space
is included, rather than being reduced to a plane.

## 10. Verification and the remaining boundary

The proof uses exact representation decompositions, polynomial
differential identities, and one proper projective incidence.
The three auxiliary types in (4.5) cover all odd dimensions
uniformly. Their finite list is an algebraic decomposition with
arbitrary multiplicities, not a finite sample of physical
\(q,N\) rank computations.

The irreducible-spin failure (3.9) and the reducible repair
both retain the full same-matrix compound. The former is not
interpreted as a generic counterexample. The latter is only
required to witness the new scalar restrictions; all other
established nonempty opens can subsequently be intersected.

For an eta-cohomology application, the full incoming image,
eta-boundaries, primitive corrections, target primitive terms,
and spectator coefficients must still be retained when reducing
to the actual raw equation. Full eta need not preserve the
body decomposition used for (9.3). Sources of quadratic shadow
at least six, the other remaining body labels, the full eta
incidence, and the higher corrected differential are outside
the scalar theorem. Neither the first-wall kernel equality nor
the all-odd-\(q\), all-\(N\) generic RC assertion follows
from a single raw compound restriction.

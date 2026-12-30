# Parabolic deck products and automatic common-pencil bounds

Date: 2026-10-28, Asia/Shanghai. Status: a dynamical reduction, a new absolute mixed-base-action bound for canonical caps, and a quantitative description of the remaining fiberwise branch. The lattice and surface arguments are given below. The topology conclusions remain conditional on the pinned actual-link and smoothing inputs. This batch uses author checks only, without a new team review, numerical examples, or computational experiments.

## Main statements

Let \(S\) be a smooth projective complex K3 surface with nonsymplectic involutions \(\sigma_-,\sigma_+\), and put
\[
\tau=\sigma_-\circ\sigma_+,\qquad
T=\tau^*=\sigma_+^*\sigma_-^*.
\tag{PD1}
\]
For the cap applications, their quotients \(Y_i=S/\langle\sigma_i\rangle\) are smooth rational surfaces, and \(R_i\) are the reduced ramification divisors.

Suppose \(\tau\) has infinite order and spectral radius one on \(\operatorname{NS}(S)_{\mathbb R}\), equivalently zero topological entropy. Then there is a unique primitive nef integral class
\[
\boxed{
F\ne0,\qquad F^2=0,\qquad
\tau^*F=\sigma_-^*F=\sigma_+^*F=F.
}
\tag{PD2}
\]
Thus the genus-one pencil is forced by the actual involution pair. Its ray is rational; no approximation of an irrational boundary ray is being substituted for a pencil.

Let \(m\) be the number of the two involutions acting trivially on the base of \(|F|\). The precise fixed-divisor alternative is
\[
\boxed{
FR_i=
\begin{cases}
0,&\text{nontrivial base action},\\
4,&\text{trivial base action}.
\end{cases}
\qquad m\in\{0,1,2\}.
}
\tag{PD3}
\]
In particular, parabolicity alone does not make both ramification divisors vertical.

Consider the canonical double-cover caps of the preceding batch: zero, one, or several disjoint branch-transverse node contractions are allowed on each quotient, followed by arbitrary ordinary smooth boundary-curve blowups and source-class smooth K3 links. For an actually normally matched path with a source semistable smoothing to a strict smooth projective Calabi–Yau threefold \(X_t\),
\[
\boxed{
\begin{array}{c|c}
m&h^{1,1}(X_t)+h^{2,1}(X_t)\\ \hline
0&\le450,\\
1&\le416998.
\end{array}
}
\tag{PD4}
\]
The first line is the earlier vertical-ramification theorem, now with its common pencil produced dynamically. The second line is proved here by a surface test from the horizontal side. It controls all effective integral correction representatives, including new support, and does not import an endpoint MMP hypothesis.

For \(m=2\), two canonical rational isotropic centers \(q_-,q_+\), defined in Section 5, give an intrinsic rational displacement
\[
s=q_-q_+\ge0.
\]
The unconditional output within the specified cap/smoothing class is
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)\le833702+272s.
}
\tag{PD5}
\]
For a parabolic product \(s>0\). No absolute upper bound for \(s\) is proved. Controlling this quantity by actual common polarization is the remaining problem in this branch.

## References and imported interfaces

The classical surface dynamics used for context are:

- Serge Cantat, [*Dynamique des automorphismes des surfaces K3*, Acta Mathematica 187 (2001), 1–57](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6611-11511_2006_Article_BF02392831.pdf), Section 1.4, Remark 1.1, Lemma 1.2 and Proposition 1.4, printed pp. 7–8; Theorem 2.1 and Corollary 2.2, p. 11. These give the finite/parabolic/positive-entropy trichotomy, rationality of the parabolic direction, and the entropy formula.
- Julien Grivaux, [*Parabolic automorphisms of projective surfaces (after M. H. Gizatullin)*, arXiv:1307.1771v2](https://arxiv.org/pdf/1307.1771v2), Lemma 3.8 and Proposition 3.9, printed p. 8, and Proposition 4.1, p. 9; subsequently Moscow Mathematical Journal 16 (2016), 275–298. These record the integral parabolic-isometry and invariant-nef-class facts. Section 1 below supplies an elementary argument tailored to the two-involution problem.

The primitive nef pencil and fiber data are the already used [Huybrechts, *Lectures on K3 surfaces*](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), Chapter 2, Proposition 3.10, and Chapter 11, Proposition 1.6, Corollary 1.7 and Theorem 1.9. The generic-fiber and ramification tests below are the surface portion of [the all-actions budget, AC11–27](common-pencil-all-actions-budget.md), restated to separate them from that note's outer MMP hypotheses. The finite base action is the [pencil-base theorem](pencil-base-dihedral-action.md).

All direct source files remain pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds):

- [Normal/polarization transport](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), (20)–(22), for the actual integral total correction.
- [The link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md), for mass and normalization-genus bounds.
- [The terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), FT14 for the inverse-Cartan row bound \(170\), and FT40–41 for restriction rank and smoothing topology. Its FT23–41 MMP transfer is used only in the explicitly separate terminal-endpoint interface of Section 6.
- [Topology and projectivity](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md), (3) and ordinary boundary blowups.
- [Polarized cap MMP](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md), KPM11–12 and KPM19–22, only for Section 6's actual terminal base terms and allocations.

The canonical cap data are [FP6–9](finite-product-ramification-topology.md) and [MI4–9](mixed-ramification-isotropic-bound.md). The new \(m=1\) bound uses these data and the surface test below, not the finite-product assumption of FP or an assumed equality of ramification classes.

## 1. The parabolic ray is integral and shared by both involutions

First, an automorphism acting with finite order on \(\operatorname{NS}(S)\) has finite order on \(S\). A power fixes an integral ample class. Its stabilizer is finite: a sufficiently high power of the associated line bundle embeds \(S\), the projective linear stabilizer is of finite type, and its Lie algebra injects into \(H^0(S,T_S)=0\). This last vanishing follows from the K3 symplectic form and \(H^0(S,\Omega_S^1)=0\). Consequently the action \(T\) in (PD1) has infinite order.

All eigenvalues of \(T\) have modulus one. Indeed they have modulus at most one, while their product has absolute value one because \(T\) is an integral lattice automorphism. One can see directly that they are roots of unity: every characteristic polynomial of \(T^n\) is monic integral, and each coefficient is bounded in absolute value by the corresponding binomial coefficient of the fixed rank. There are only finitely many such polynomials. The powers of any one eigenvalue belong to their finite union of root sets, so some two powers agree.

Choose \(a>0\) such that
\[
u=T^a=I+N,\qquad N\text{ nilpotent},\qquad N\ne0.
\tag{PD6}
\]
Let \(r\ge1\) be the largest integer with \(N^r\ne0\). Choose an integral ample class \(A\) with \(N^rA\ne0\); the ample cone is open and cannot be contained in the proper linear kernel. The binomial expansion gives
\[
u^nA=\sum_{j=0}^r\binom njN^jA,\qquad
n^{-r}u^nA\longrightarrow \frac{N^rA}{r!}.
\tag{PD7}
\]
Every class on the left is nef. Thus the nonzero integral class \(v=N^rA\) is nef. Since \((u^nA)^2=A^2\), its limiting square is zero, and \(uv=v\). Divide by its divisibility to obtain a primitive nef integral \(F\).

The fixed nef isotropic ray of \(u\) is unique. If two such rays were different, choose vectors \(F,F'\) on them. They have positive intersection by Hodge index, so \(F+F'\) has positive square and is fixed by \(u\). Its orthogonal complement is negative definite. A unipotent orthogonal map on a negative-definite real vector space is the identity, since an orthogonal map is diagonalizable over \(\mathbb C\). This would make \(u=I\), a contradiction.

Now \(T\) commutes with \(u\), so \(TF\) lies on that same nef isotropic ray. Primitivity and positivity give \(TF=F\). The reversing identities are
\[
\sigma_i^*T\sigma_i^*=T^{-1},\qquad
\sigma_i^*u\sigma_i^*=u^{-1},\qquad i\in\{-,+\}.
\tag{PD8}
\]
Hence \(\sigma_i^*F\) is also fixed by \(u\), is nef, and is primitive integral. Uniqueness gives \(\sigma_i^*F=F\), proving (PD2). The same argument shows that every positive power of \(\tau\) has this same invariant nef isotropic ray.

The primitive nef pencil theorem supplies \(p:S\to\mathbb P^1\) with fiber class \(F\). A section is not required. The rationality here follows from an integral unipotent orbit, rather than from choosing a rational approximation to a limit.

For terminology, Cantat's entropy formula identifies zero topological entropy with spectral radius one. On a projective K3, using the Néron–Severi space suffices: its orthogonal complement in \(H^{1,1}(S,\mathbb R)\) is negative definite and hence has spectral radius one under an isometry; the holomorphic two-form directions also have unit modulus.

## 2. Base actions, generic fixed points, and periodic curves

Both involutions now act on the base of \(p\).

If the base action of \(\sigma_i\) is nontrivial, its fixed locus lies in the two fixed base fibers. Every ramification component is therefore vertical, giving \(FR_i=0\).

If its base action is trivial, restrict to a general smooth geometric fiber. The K3 two-form has character \(-1\), while the base differential is fixed. The induced action on the fiber one-form is therefore \(-1\). After choosing a geometric origin, the fiber involution has the form \(x\mapsto b-x\). Its fixed equation \(2x=b\) has four reduced solutions in characteristic zero. These points vary in the horizontal fixed divisor, so \(FR_i=4\). This proves (PD3), including its horizontal case.

Write \(\bar\tau\) for the action on the pencil base. The earlier pencil-base theorem, applied when both induced involutions are nontrivial, gives a finite order at most \(24\). The other two cases are immediate. Thus
\[
b:=\operatorname{ord}(\bar\tau)=
\begin{cases}
\text{an integer at most }24,&m=0,\\
2,&m=1,\\
1,&m=2.
\end{cases}
\tag{PD9}
\]
The product is symplectic, so \(\tau^b\), acting trivially on the base, acts trivially on the generic fiber differential. It is translation by a rational point of the relative Jacobian over \(\mathbb C(t)\). The point is nontorsion because \(\tau\) has infinite order. This statement concerns the possibly nontrivial genus-one torsor and does not supply a section of \(S\).

There is a useful exact geometric test:
\[
\boxed{
C\text{ has finite orbit under }\tau
\quad\Longleftrightarrow\quad FC=0
}
\tag{PD10}
\]
for every prime curve \(C\subset S\). For the forward implication, choose a positive power of \(u\) fixing \(C\). Along its orbit of the ample class in (PD7), the intersection with \(C\) is constant. Division by the leading power of the iteration number gives \(FC=0\). Conversely, a vertical prime belongs to one fiber; the base orbit is finite by (PD9), and those finitely many fibers have only finitely many components.

In particular, a fixed curve of one involution need not be periodic under \(\tau\). The horizontal fixed divisor in the trivial-base-action case is not periodic. This distinction prevents an invalid shortcut from (PD2) to vertical ramification on both sides.

## 3. Mixed ramification intersection in the parabolic branch

We first record a local intersection fact. Let \(\sigma\) preserve \(F\), let \(R\) be its reduced fixed divisor, and let \(C\) be a smooth rational component of a reducible pencil fiber. Then
\[
RC=
\begin{cases}
-2,&C\text{ is fixed pointwise},\\
2,&C\text{ is preserved but not fixed pointwise},
\end{cases}
\qquad
0\le RC\le C\,\sigma(C)\le2
\quad\text{if }\sigma(C)\ne C.
\tag{PD11}
\]
In the first case, the other fixed components are disjoint from \(C\). In the second, the nontrivial involution of \(\mathbb P^1\) has two fixed points. At each the tangent direction of \(C\) has character \(-1\), whereas the ambient fixed curve has character \(+1\), so they meet transversely.

For the exchanged case, near a point of \(R\), choose coordinates with \(\sigma(x,y)=(x,-y)\) and \(R=\{y=0\}\). If \(C\) has local equation \(f\), then
\[
(f,f\circ\sigma)\subset(f,y),
\]
because \(f(x,-y)-f(x,y)\) is divisible by \(y\). Thus the local intersection length of \(C\) with \(\sigma(C)\) is at least its local intersection with \(R\). Summing gives the first inequality. Two distinct vertical rational components either lie in different fibers and have zero intersection, or lie in one Kodaira fiber and intersect with total multiplicity at most two. This includes the two intersections of \(I_2\) and the tangency of \(III\).

Suppose now \(m=1\). Call the two divisors \(R_{\mathrm v}\) and \(R_{\mathrm h}\), according as their base actions are nontrivial and trivial. Let \(q_{\mathrm v}\) and \(e_{\mathrm v}\) count rational and elliptic components of \(R_{\mathrm v}\). The quotient calculation gives
\[
\rho(Y_{\mathrm v})=10+q_{\mathrm v}\le\rho(S)\le20.
\]
Equality \(q_{\mathrm v}=10\) is impossible for an infinite product. In that case the quotient pullback would fill \(\operatorname{NS}(S)_{\mathbb Q}\), making \(\sigma_{\mathrm v}^*\) the identity there. Then \(\tau^*\) would have order at most two, and \(\tau\) would have finite order by Section 1. Consequently
\[
q_{\mathrm v}\le9,\qquad e_{\mathrm v}\le2,\qquad
e_{\mathrm v}=2\Longrightarrow q_{\mathrm v}=0.
\tag{PD12}
\]
The elliptic assertion follows from the two fixed base fibers: a smooth elliptic vertical component is an entire fiber.

Define the off-diagonal mixed intersection
\[
J=\sum_{\substack{C\subset R_{\mathrm v},\ C'\subset R_{\mathrm h}\\ C\ne C'}}CC'.
\]
A rational component shared by both fixed divisors contributes zero to this sum, since it is disjoint from every other component of \(R_{\mathrm h}\). Every nonshared rational component contributes at most two by (PD11). Each elliptic fiber contributes \(FR_{\mathrm h}=4\). Therefore
\[
\boxed{
J\le2q_{\mathrm v}+4e_{\mathrm v}\le22.
}
\tag{PD13}
\]
Without the infinite-product hypothesis, the same proof gives \(J\le24\). This is a geometric intersection bound; it does not count fixed points of an infinite-order automorphism as though the finite symplectic fixed-point formula applied.

The sharper topology argument below uses one test class instead of substituting (PD13) into the large general mixed-intersection bound.

## 4. A direct absolute bound when exactly one side is horizontal

### 4.1 The actual correction and the initial cap term

For the specified canonical caps, with any allowed number of disjoint original nodes, put \(r_i=\rho(Y_i)\). Their initial data are
\[
N_{S/V_i^0}=2R_i,\qquad
b_2(V_i^0)=r_i+1,\qquad b_3(V_i^0)=0,\qquad
\dim\operatorname{im}H^2(V_i^0)|_S=r_i.
\tag{PD14}
\]
These are the projective-bundle, ambient point-blowup, and quotient pullback calculations of FP6–9.

Let \(D\) be the actual integral effective sum of additional cap centers, counting repetitions, and link defects. Normal matching gives
\[
\boxed{D\equiv D_0:=2R_{\mathrm h}+2R_{\mathrm v}.}
\tag{PD15}
\]
Writing \(\operatorname{mass}\) for coefficient sum and \(\gamma\) for coefficient-weighted normalization genus, MI6–9 give
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)
\le22-|r_--r_+|+\operatorname{mass}(D)+\gamma(D).
}
\tag{PD16}
\]
Only the initial cap data, actual normal defects, and the specified smoothing are used here.

### 4.2 The test is a surface construction

Let \(V\) be the numerical span of \(F\) and all reducible-fiber components. On a whole scheme fiber \(T=\sum_j\mu_jC_j\), put
\[
\ell(F)=1,\qquad
\ell(C_j)=\frac1{\sum_j\mu_j},\qquad
V_0=\ker(\ell:V\to\mathbb R).
\tag{PD17}
\]
The whole-fiber kernel relations make this well defined; \(V_0\) is negative definite of dimension at most eighteen, and every vertical prime has \(1/34\le\ell(C)\le1\). Omitting one multiplicity-one component from each reducible fiber gives an ADE basis \(C_j-\ell(C_j)F\) of \(V_0\).

Choose an ample class, average it under \(\sigma_{\mathrm h}\), and normalize its \(F\)-degree to one. Correct its intersections on the reducible fibers to the profile \(\ell\): the relevant fiber matrix has kernel \((\mu_j)\), and the prescribed difference is perpendicular to that kernel because both total fiber degrees are one. Average this rational vertical correction under \(\sigma_{\mathrm h}\), then subtract half the corrected square times \(F\). The resulting rational class \(q\), and the class \(P=q+2F\), satisfy
\[
q^2=0,\quad qF=1,\quad q|_V=\ell,\quad
\sigma_{\mathrm h}^*q=q,\qquad
P^2=4,\quad PF=1.
\tag{PD18}
\]
This is the surface construction of AC11–19. It uses neither an actual MMP base term nor an alteration of the given cap polarization.

If a prime \(C\) is horizontal and \(a=FC\ge1\), Hodge index in the hyperbolic plane spanned by \(q,F\) gives \(C^2\le2a(qC)\). Since \(C^2\ge-2\),
\[
PC\ge2a-\frac1a\ge1.
\]
For a vertical prime, \(PC=\ell(C)\ge1/34\). Thus
\[
\boxed{P\text{ is nef and big},\qquad PC\ge1/34\text{ for every prime }C.}
\tag{PD19}
\]

The ramification estimate uses the following fiberwise fact:
\[
x\in\operatorname{NS}(S)_{\mathbb Q},\quad
\sigma_{\mathrm h}^*x=x,\quad Fx=0
\quad\Longrightarrow\quad x\in V.
\tag{PD20}
\]
After clearing denominators, restrict the corresponding invariant line bundle to the generic genus-one fiber. It has degree zero. The involution is translation followed by inversion, so its action on the Jacobian is multiplication by \(-1\); invariance therefore makes this restriction two-torsion. The square of the line bundle is trivial on the generic fiber. A rational function realizing that trivialization shows that twice its divisor differs from a vertical divisor by a principal divisor. This proves (PD20).

Since \(FR_{\mathrm h}=4\), it follows that
\[
R_{\mathrm h}=4q+\beta F+v,\qquad v\in V_0.
\tag{PD21}
\]
For each chosen fiber-root basis curve, (PD11) and \(\ell(C_j)\le1/2\) give
\[
vC_j=R_{\mathrm h}C_j-4\ell(C_j)\in[-4,2].
\]
The positive Cartan matrix \(\mathsf C\) has at most eighteen rows, nonnegative inverse entries, and inverse row sums at most \(170\). Therefore
\[
-v^2\le4^2\cdot18\cdot170=48960.
\tag{PD22}
\]
This is the same finite root estimate as AC22–24; no displacement between two involutions is involved.

The pencil descends to a rational ruling of \(Y_{\mathrm h}\), because the base action is trivial and the generic fiber quotient is \(\mathbb P^1\). Hence \(\rho(Y_{\mathrm h})\ge2\), and
\[
R_{\mathrm h}^2=2K_{Y_{\mathrm h}}^2\le16,\qquad
8\beta+v^2=R_{\mathrm h}^2,\qquad \beta\le6122.
\tag{PD23}
\]
It follows that
\[
\boxed{PR_{\mathrm h}=\beta+8\le6130.}
\tag{PD24}
\]
On the other side, \(R_{\mathrm v}\) is a reduced union in at most two fibers. On each such fiber the \(\ell\)-value of its reduced support is at most one, since every scheme multiplicity is at least one. Thus \(PR_{\mathrm v}=\ell(R_{\mathrm v})\le2\).

Consequently every actual correction in (PD15) satisfies
\[
\boxed{
PD\le2(6130+2)=12264,\qquad FD=8.
}
\tag{PD25}
\]

### 4.3 Integral fiber degree controls mass and genus jointly

Write \(D=\sum_Cd_CC\), with positive integral coefficients. Every horizontal prime occurring in \(D\) has \(1\le a=FC\le8\). Hodge index and adjunction give
\[
g(\widetilde C)\le1+aPC-2a^2,
\qquad
1+g(\widetilde C)\le aPC\le8PC.
\tag{PD26}
\]
The second inequality uses \(2-2a^2\le0\).

For a vertical prime, \(1+g(\widetilde C)\le34PC\): a rational fiber component has genus zero and \(PC\ge1/34\); an irreducible singular fiber has normalization genus zero and \(PC=1\); a smooth elliptic fiber has \(PC=1\) and genus one. Therefore
\[
\begin{aligned}
\operatorname{mass}(D)+\gamma(D)
&=\sum_Cd_C\bigl(1+g(\widetilde C)\bigr)\\
&\le34PD\le416976.
\end{aligned}
\]
Combining with (PD16),
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)
\le416998-|r_--r_+|\le416998.
}
\tag{PD27}
\]
This proves the mixed line of (PD4). In fact Section 4 only needs a common preserved \(F\) with exactly one trivial base action; the product need not be parabolic once those hypotheses are supplied.

The integral nature of \(D\) is material. This proof has no MMP coefficient denominator because it budgets the actual normal-matching divisor of the initial canonical caps.

## 5. Both trivial base actions: one intrinsic displacement remains

Now both involutions act trivially on the pencil base. Construct \(q_i\) separately by (PD17)–(PD18), using the same vertical profile. These centers are unique:
\[
\boxed{
q_iF=1,\quad q_i^2=0,\quad q_i|_V=\ell,\quad
\sigma_i^*q_i=q_i
\quad\text{determine }q_i.
}
\tag{PD28}
\]
Indeed the difference of two choices is invariant and has \(F\)-degree zero, so (PD20) places it in \(V\). It annihilates \(V_0\), and hence is a multiple of \(F\). The two square-zero normalizations then force that multiple to vanish.

Put
\[
s=q_-q_+,\qquad P_i=q_i+2F.
\]
Since \(q_--q_+\in F^\perp\), Hodge index gives
\[
(q_--q_+)^2=-2s\le0,\qquad s\ge0.
\tag{PD29}
\]
Both ramification classes have the expansions \(R_i=4q_i+\beta_iF+v_i\), with \(v_i\in V_0\) and \(\beta_i\le6122\), exactly as in (PD21)–(PD24). Because both centers annihilate \(V_0\),
\[
P_-R_-=\beta_-+8,\qquad
P_-R_+=4s+\beta_++8.
\]
Thus
\[
\boxed{
P_-D\le24520+8s,\qquad FD=16,
\quad D\equiv2R_-+2R_+,\ D\ge0\text{ integral}.
}
\tag{PD30}
\]
For a horizontal prime of \(D\), its fiber degree is now at most sixteen. The argument of (PD26) still gives \(1+g\le16P_-C\le34P_-C\); the vertical estimate is unchanged. Hence
\[
\boxed{
\operatorname{mass}(D)+\gamma(D)\le833680+272s,
\qquad
h^{1,1}+h^{2,1}\le833702+272s.
}
\tag{PD31}
\]

This scalar has an exact dynamical meaning. Let
\[
W=V_0^\perp,\qquad
v=q_+-q_--sF.
\]
Then
\[
vF=vq_-=0,\qquad v^2=-2s,\qquad q_i,F\in W.
\tag{PD32}
\]
The subspace \(W\) is preserved by both involutions. On the negative-definite complement of \(\langle q_i,F\rangle\) inside \(W\), the involution has no fixed vector: (PD20) would place such a vector in \(V\), and the two orthogonality conditions would make it zero. Since it is an involution, its action on that complement is \(-1\). Therefore, for \(x\in W\),
\[
\sigma_i^*x=-x+2(Fx)q_i+2(q_ix)F.
\tag{PD33}
\]
With the pullback order fixed in (PD1), multiplication yields
\[
\boxed{
T x=x+2(Fx)v+\bigl(4s(Fx)-2(vx)\bigr)F,
\qquad x\in W.
}
\tag{PD34}
\]
In particular
\[
\boxed{
(T-I)^2x=8s(Fx)F,\qquad (T-I)^3x=0
\quad(x\in W).
}
\tag{PD35}
\]
This is translation with parameter \(2v\) on the hyperbolic space. The formulas are asserted on \(W\); a finite permutation action on reducible-fiber components may remain on \(V_0\).

If \(s=0\), then \(q_+=q_-\), and \(P=q_-+2F\) is a common invariant rational ample class by (PD19) and Nakai–Moishezon. Its automorphism stabilizer is finite, so a parabolic product necessarily has \(s>0\).

There is also a general reason that zero entropy alone cannot bound this displacement. Starting with any such fiberwise parabolic pair and an integer \(n\ge1\), set \(\sigma_{+,n}=\sigma_-\tau^n\). The reversing relation makes this an involution; according to the parity of \(n\), it is conjugate to one of the original involutions, so its quotient is again smooth rational. The product with \(\sigma_-\) is \(\tau^n\). Formula (PD34) gives its center and displacement:
\[
q_{+,n}=q_-+nv+n^2sF,\qquad q_-q_{+,n}=n^2s.
\tag{PD36}
\]
This is an identity for actual automorphisms, not a constructed normally matched polarized path or a smoothing. It shows why a bound for (PD31) must use additional two-end geometry. It does not produce an unbounded Hodge sequence.

## 6. Separate interface with actual terminal conic endpoints

There is a second application of (PD2), with different hypotheses. Suppose \(\sigma_i\) are the deck involutions of the actual conic Mori endpoints selected by the source MMP with one common polarization. If their product is parabolic, the common-pencil premise of the earlier allocation theorems is now automatic.

If both boundary maps are finite, set
\[
r=\operatorname{lcm}(1,\ldots,20),\qquad T_m=8+12256m.
\]
The [all-actions theorem](common-pencil-all-actions-budget.md) supplies, for the original rational-coefficient occurrence list,
\[
\boxed{
M_{\mathrm{occ}}\le34T_m,\qquad
G_{\mathrm{occ}}\le(1+8mr)T_m.
}
\tag{PD37}
\]
The [terminal topology theorem](common-pencil-all-actions-topology.md) gives \(\rho(W_i)\le21\) and
\(\tfrac12\sum_i b_3(W_i)\le(68+32m)T_m\), with the stronger zero value when \(m=0\). These conclusions cover all three base-action patterns, including \(m=2\), because their actual MMP allocations provide the favorable paired displacement term.

If the boundary maps are nonfinite but every exceptional prime is periodic under \(\tau\), (PD10) makes every such prime vertical. The [vertical-contraction theorem](common-pencil-vertical-contractions-all-actions.md) applies with
\[
L_m=12248+12256m,\qquad
M_m=34L_m,\qquad
G_m=(1+8mr)L_m.
\tag{PD38}
\]
For example, put
\[
C_m=(204+64m)L_m+72m+277+76r,\qquad
Q_m=\max_{0\le d\le rM_m}D'_d+2+19\cdot119.
\]
Its source-relative whole-path bounds are
\[
\boxed{
h^{1,1}(X_t)\le41+(r+1)M_m,\qquad
h^{2,1}(X_t)\le C_m+G_m+21+\frac{rM_m}{2}Q_m.
}
\tag{PD39}
\]
The \(D'_d\) are the fixed source point-contraction constants; they are not numerically evaluated here. Finite boundary maps satisfy the vertical-exception hypothesis with empty exceptional locus and can also use this coarse whole-path bound.

For arbitrary horizontal exceptional roots, the uniquely determined \(F\) supplies the remaining integer
\[
\mathcal H=F(E_-+E_+).
\tag{PD40}
\]
The [horizontal-exceptional theorem, HE5–6 and HE35–36](common-pencil-horizontal-exceptional-budget.md), then gives a bound depending on \(\mathcal H\). Its high-genus corollary HE37–44 gives an absolute subcase when both terminal ramification divisors contain a pointwise fixed component of genus at least two: \(\mathcal H\le342\). If one has such a component and all exceptional curves of the other are periodic under \(\tau\), the corresponding bound is \(\mathcal H\le171\).

This section concerns the actual terminal involutions. It does not identify them with the initial canonical-cover involutions after an arbitrary MMP, or assert that the initial pencil extends to the cap or its smoothing. The constants of Section 4 have no such terminal-MMP premise.

## 7. The three dynamical cases and the remaining boundary

For clarity, the alternatives for the actual product \(\tau\) are distinct.

| Product dynamics | Geometric consequence | Current canonical-cap output |
| --- | --- | --- |
| Finite order | Finite dihedral deck group | The earlier finite-product bound \(h^{1,1}+h^{2,1}<15\,000\,000\); equal involutions retain \(6200\) |
| Infinite order, spectral radius one | Unique rational common pencil, with \(m=0,1,2\) as above | \(450\) for \(m=0\); \(416998\) for \(m=1\); \(833702+272s\) for \(m=2\) |
| Spectral radius greater than one | Two irrational nef isotropic eigenrays | The earlier mixed-intersection bound remains available; no absolute bound is deduced here |

In the positive-entropy case, let \(L_+,L_-\) be the eigenrays for eigenvalues \(\lambda>1\) and \(\lambda^{-1}\). The reversing relation exchanges them:
\[
\boxed{
\sigma_i^*L_+=L_-,\qquad \sigma_i^*L_-=L_+.
}
\tag{PD41}
\]
Here the equalities refer to rays, without a chosen vector normalization. A rational invariant eigenray with eigenvalue \(\lambda>1\) is impossible: an integral automorphism and its inverse would both preserve its primitive generator, forcing eigenvalue one. No common invariant primitive fiber class can exist in this case. For if such an \(F\) existed, its intersection with a nef expanding eigenvector would be zero by invariance, forcing the two nef isotropic classes to be proportional, which contradicts their different eigenvalues.

Thus the rationality conclusion of Section 1 belongs specifically to the infinite-order zero-entropy case. It does not justify replacing the irrational eigenrays of a positive-entropy product by a genus-one pencil.

The new absolute \(m=1\) bound uses the complete actual integral correction divisor and a single surface test. The remaining \(m=2\) parameter \(s\) is intrinsic to the pair and its forced pencil; the actual common-polarization conditions have not yet been shown to bound it. The terminal-MMP application has a different available cancellation mechanism and retains all of its stated source assumptions.

No claim is made that arbitrary strict projective Calabi–Yau threefolds admit these cap presentations or these products. No smoothing is constructed from numerical normal matching alone. The imported source results and the new deductions remain pending external independent mathematical review; this batch records only the author's basic checks.


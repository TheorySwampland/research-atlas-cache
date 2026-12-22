# SU(4) defect orbit and mass-minimum selection

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30.

**Status.** New finite-probability theorems conditional on a physical SU(4) charged tangent lift of the eight-point local hypergroup. They do not construct that lift. The reference's source electric bundle and physical reclosure remain required. The results reduce the subsequent mass-selection problem to an explicit pair of finite stochastic matrices and, directly on the full tangent class, two nonnegative scalar selection defects.

The main new conclusions are:

1. Every orbit of this particular hypergroup has \(4n\) phases, exactly \(n\) per flux, with \(1\leq n\leq6\). A nonzero mass channel requires \(n\geq2\), and its joint eigenspace has dimension exactly \(n-1\).
2. An eight-phase orbit with one neutral conditional Haar atom saturating its universal lower bound has precisely the canonical SU(4) mass profile, up to its real amplitude and orientation. This uses stochastic positivity, without identifying a full boundary category.
3. On the whole tangent class, the deviation from the sine ratio is exactly
   \[
   g(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})=\delta_0-\delta_1,
   \]
   where \(\delta_0,\delta_1\geq0\) are the excess mass responses of a normalized fundamental channel applied to sector-0 and sector-1 mass minimizers.
4. If all competing branches have the eight-phase saturated structure, negatively oriented branches need not be absent: their maximal amplitude may be as large as \((\sqrt2-1)^2\) times the positive one without changing the sine profile. Above this precise threshold they alter the sector-2 coefficient.

These are statements about normalized **closed-loop** state maps. No open-line crossing relation is substituted for such a map.

## Input and scope

Use the revised flux convention of the reference unit at commit
[dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2).
Its relevant records are:

- [general-cup.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/general-cup.md): the eight-point local SU(4) operation and its character table;
- [defect-kernel.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/defect-kernel.md): unique phase disintegration, finite hypergroup orbits and the physical charged-segment criterion;
- [charged-defect-map.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/charged-defect-map.md): anomalous chiral action and the finite-circle obstruction;
- [defect-response.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/defect-response.md): boundary matching and the competing-copy obstruction.

The conformal-net origin of the local finite hypergroup is covered by
[Bischoff–Del Vecchio–Giorgetti, Theorem 6.8](https://arxiv.org/html/2204.14105v2#S6).
That theorem does not establish a charged gauge lift, its source electric form or its action on the physical tangent class.

Write \(\mathcal T_k\) for the actual sector-\(k\) tangent ground class and \(X_k\) for its ergodic phases, as in the reference. A common renormalized scalar is subtracted from the physical mass response, leaving a continuous affine functional \(f\). The imported variational identification is
\[
\alpha_{4,k}=\frac{\min_{\mathcal T_k}f-\min_{\mathcal T_0}f}{g}.
\tag{1}
\]
The reference records this identification and the ordered spectral limits as derived results awaiting independent review. This note does not repeat that review.

The additional physical hypothesis needed below is a normalized affine charged action on \(\mathcal T=\operatorname{conv}\bigcup_k\mathcal T_k\) of the reference's eight-point hypergroup, with its exact flux grading and physical mass eigenchannel. The fundamental map has charge \(+1\); the chiral involution has charge \(+2\) and reverses \(f\). Unique ergodic disintegration gives probability kernels on \(X=\bigsqcup_kX_k\).

All finite-matrix conclusions below follow from this hypothesis and the specified character table. They do not assume integer boundary multiplicities, a complete infrared TQFT, a gap, exact finite-circle ground preservation or a globally finite set of phases.

## Multiplication from the local character table

Put
\[
r=\sqrt2-1,\qquad q=r^2=3-2\sqrt2,\qquad
d=q^{-1}=3+2\sqrt2,
\]
\[
u=\frac{2q}{1+q}=1-\frac1{\sqrt2},\qquad
v=\frac{1-q}{1+q}=\frac1{\sqrt2}.
\tag{2}
\]
The eight points can be specified by the two coordinates \(z,t\):
\[
\begin{array}{c|c|c}
\text{point}&z&t\\ \hline
e&1&1\\
a&1&-q\\
\tau&-1&-1\\
\tau a&-1&q\\
x&i&r\\
\tau\bar x&i&-r\\
\bar x&-i&r\\
\tau x&-i&-r .
\end{array}
\tag{3}
\]
The eight characters are \(z^j,z^jt\), \(j=0,1,2,3\). They separate the eight point masses and hence determine every convolution product. Denote the corresponding kernels by \(I,A,T,P,\bar P\). The symbol \(\bar P\) denotes the conjugate hypergroup point; an adjoint with respect to an interacting phase measure is not assumed.

Multiplying the character values in (3) gives
\[
\boxed{
\begin{aligned}
&T^2=I,\qquad TA=AT,\qquad TP=PT,\\
&A^2=qI+(1-q)A,\\
&P^2=TA,\qquad \bar P^{\,2}=TA,\\
&P\bar P=uI+vA.
\end{aligned}}
\tag{4}
\]
The kernels commute. For example, \(x^2\) has \(z=-1,t=q\), so it is exactly \(\tau a\). The product \(x\bar x\) has \(z=1,t=q\); writing it as \(u e+v a\) requires \(u+v=1\), \(u-qv=q\), which gives (2). Similarly \(a^2\) has \(z=1,t=q^2\), and its mixture is \(qe+(1-q)a\).

The neutral two-point Haar operator is
\[
E=\frac{A+qI}{1+q}.
\tag{5}
\]
Equation (4) proves
\[
E^2=E,\qquad E\geq cI,\qquad
c=\frac{q}{1+q}=\frac{2-\sqrt2}{4}.
\tag{6}
\]
Every inequality here is an inequality of positive maps on bounded functions. It is the positive identity contribution in (5), not a Hilbert-space spectral inequality.

A useful further exact identity is
\[
\boxed{\qquad
\bar P=TP(2E-I).
\qquad}
\tag{7}
\]
Indeed, the two factors \(E,I-E\) are invariant under all the kernels. On \(\operatorname{ran}E\), \(A=I\), \(P^2=T\) and \(P\bar P=I\), so \(\bar P=TP\). On \(\ker E\), \(A=-qI\), \(P^2=-qT\) and \(P\bar P=qI\), so \(\bar P=-TP\). Since \(q>0\), the displayed inverses are legitimate in both finite-dimensional summands. The same identity can also be checked on all eight characters, independently of any representation.

## Equal-size flux blocks in every orbit

The general finite-orbit theorem from the reference applies to this finite hypergroup, so each full orbit is a finite set. The following argument sharpens its bound and fixes the possible sector counts.

First consider \(E\) on one full orbit. A positive idempotent Markov kernel satisfying \(E\geq cI\) is conditional averaging over a partition into finite blocks. One direct proof is as follows. If \(h=Eb\), Jensen gives \(E(h^2)-h^2\geq0\); applying \(E\) gives zero. The domination \(E\geq cI\) then makes this difference zero pointwise. Thus \(E(x,\cdot)\) is supported where every function in \(\operatorname{ran}E\) has its value at \(x\). On each block \(B\), all rows equal one probability \(\mu_B\), and
\[
\mu_B(y)=E(y,\{y\})\geq c.
\tag{8}
\]
The last inequality is also immediate from (6). Because \(A\) has charge zero, every block lies in a single flux sector.

The restriction of \(P\) to \(\operatorname{ran}E\) has positive inverse \(\bar P\), by (4). An invertible Markov map with a Markov inverse permutes the primitive block indicators: equivalently its matrix sends vertices of the probability simplex bijectively to vertices. Thus \(P\) permutes the \(E\)-blocks. On the quotient,
\[
P^2=T,\qquad P^4=I.
\tag{9}
\]
Charge \(+1\) implies that its cycles have length exactly four. A full hypergroup orbit is generated by \(P,\bar P,T,A\); \(A\) stays within an \(E\)-block, and \(T=P^2\) on the quotient. Consequently **one full orbit has precisely one \(E\)-block in each sector**.

Label these blocks \(B_0,B_1,B_2,B_3\). The involution \(T\) gives bijections \(B_0\leftrightarrow B_2\), \(B_1\leftrightarrow B_3\). Use these bijections to identify the paired blocks. Let
\[
U:\mathbb C^{B_1}\longrightarrow\mathbb C^{B_0},
\qquad
V:\mathbb C^{B_0}\longrightarrow\mathbb C^{B_1}
\]
be the two successive row-stochastic matrices of \(P\). Its other two blocks are again \(U,V\). Let \(\mu_0,\mu_1\) be the conditional Haar rows and put
\[
E_i=\mathbf1\mu_i.
\]
Then \(P^2=TA\) says
\[
UV=(1+q)E_0-qI_{B_0},
\qquad
VU=(1+q)E_1-qI_{B_1}.
\tag{10}
\]
Each right-hand side is invertible: it has eigenvalue \(1\) on constants and \(-q\) on the conditional mean-zero subspace. A rectangular \(U\) and \(V\) cannot have both products invertible unless their dimensions are equal. Therefore
\[
|B_0|=|B_1|=|B_2|=|B_3|=:n.
\tag{11}
\]
From (8),
\[
n c\leq1,\qquad
n\leq\lfloor c^{-1}\rfloor
=\lfloor4+2\sqrt2\rfloor=6.
\]
Hence
\[
\boxed{\quad
|\mathcal O|=4n,\quad 1\leq n\leq6,
\quad |\mathcal O\cap X_k|=n .
\quad}
\tag{12}
\]

This is stronger than the unspecialized Haar-identity bound, which only gave at most \(\lfloor16+8\sqrt2\rfloor=27\) points and did not force equal sector counts. No count of exact Ramond ground vectors is used.

## A stochastic normal form and the mass-channel multiplicity

Besides (10), the matrices obey
\[
U\mathbf1=\mathbf1,\quad V\mathbf1=\mathbf1,\qquad
\mu_0U=\mu_1,\quad \mu_1V=\mu_0.
\tag{13}
\]
For example, commutation \(EP=PE\) gives the first stationary relation. Identity (7) says that the two corresponding conjugate-channel blocks are
\[
\bar U=2\mathbf1\mu_1-U,\qquad
\bar V=2\mathbf1\mu_0-V.
\tag{14}
\]
Positivity of both the fundamental and conjugate channel is therefore precisely the entrywise constraint
\[
\boxed{
0\leq U_{ij}\leq2\mu_1(j),\qquad
0\leq V_{ji}\leq2\mu_0(i).
}
\tag{15}
\]
Together, (10), (13) and (15) give a concrete finite-matrix necessary normal form for every physical orbit.

For the centered mass channel,
\[
Tf=-f,\qquad Pf=rf.
\tag{16}
\]
Equation (4) then gives \(Af=-qf\), so \(Ef=0\). Write its four block vectors as
\[
f=(h,\ell,-h,-\ell).
\]
Equations (16) are
\[
U\ell=rh,\qquad Vh=-r\ell,\qquad
\mu_0h=\mu_1\ell=0.
\tag{17}
\]
Conversely, every mean-zero \(h\) defines
\[
\ell=-r^{-1}Vh.
\tag{18}
\]
The second relation in (13) makes \(\ell\) mean zero; (10) and \(q=r^2\) give \(U\ell=rh\). Thus (17) has precisely \(n-1\) independent solutions:
\[
\boxed{\quad
\dim\{f:Pf=rf,\ Tf=-f\}=n-1.
\quad}
\tag{19}
\]
Identity (7) shows automatically that \(\bar P f=rf\), so this is the full joint mass-character eigenspace. In particular, a nonzero simple joint mass-character eigenspace requires exactly eight phase points in that orbit. Merely specifying one physical mass operator does not establish that the full joint eigenspace is simple. A four-point orbit has zero mass channel. Nonzero channels can occur only on orbits of size \(8,12,16,20,24\).

This statement makes the remaining multiplicity question concrete. It does not prove that the physical theory chooses \(n=2\), and it does not say that a nonzero vector in a larger eigenspace is physically realized.

## A minimal Haar atom fixes the eight-phase profile

Assume \(n=2\) for one orbit. Write
\[
\mu_0=(p,1-p),\qquad \mu_1=(s,1-s),
\qquad 0<p,s<1.
\tag{20}
\]
Define \(w_0=(1-p,-p)^T\), \(w_1=(1-s,-s)^T\). Every pair satisfying (13) has
\[
U=\mathbf1\mu_1+\lambda w_0(1,-1),
\qquad
V=\mathbf1\mu_0+\eta w_1(1,-1).
\tag{21}
\]
Equation (10) is equivalent to
\[
\lambda\eta=-q.
\tag{22}
\]
Both parameters are nonzero. Positivity of \(U,\bar U\) in (15) says
\[
|\lambda|\max(p,1-p)\leq\min(s,1-s);
\tag{23}
\]
positivity of \(V,\bar V\) says
\[
|\eta|\max(s,1-s)\leq\min(p,1-p).
\tag{24}
\]
Multiplying and using (22) gives the sharp necessary constraint
\[
q\leq
\frac{\min(p,1-p)\min(s,1-s)}
     {\max(p,1-p)\max(s,1-s)}.
\tag{25}
\]

Suppose a conditional Haar atom in the calibrated neutral block attains the universal lower bound \(c=q/(1+q)\). Relabel within that block so \(p=c\). Since
\[
\frac{c}{1-c}=q,
\]
(25) forces
\[
\frac{\min(s,1-s)}{\max(s,1-s)}\geq1.
\]
Thus \(s=1/2\). Both (23) and (24) must then be equalities:
\[
|\lambda|=\frac{1+q}{2},\qquad
|\eta|=\frac{2q}{1+q}.
\tag{26}
\]

Let the rare neutral atom carry negative mass. Writing
\[
h=-a\,w_0,\qquad a>0,\qquad
\kappa=\frac{ar}{1+q}>0,
\]
the mass values in the four flux sectors are necessarily
\[
\begin{array}{c|c}
k&\{f(x):x\in B_k\}\\ \hline
0&\{-\kappa/r,\ \kappa r\}\\
1&\{-\kappa,\ \kappa\}\\
2&\{-\kappa r,\ \kappa/r\}\\
3&\{-\kappa,\ \kappa\}.
\end{array}
\tag{27}
\]
The sign of \(\lambda\) only exchanges the two labels in odd sectors. The opposite sign of \(h\) reverses every mass value and exchanges the neutral/charge-two roles.

For the orientation displayed in (27), the sector-minimum differences are
\[
(\Delta_0,\Delta_1,\Delta_2,\Delta_3)
=\kappa(0,\sqrt2,2,\sqrt2).
\tag{28}
\]
This is the SU(4) sine profile. A complete boundary-category identification is therefore sufficient but stronger than necessary for this orbit: simple mass character, one saturated neutral conditional Haar atom, and orientation already determine the profile.

The saturation premise is **not** supplied by finite index alone. The local conformal Haar atom and the conditional Haar weight of an interacting ergodic phase are different objects. The proof identifies an exact quantitative dynamical/representation target; it does not identify those objects automatically.

## Exact selection-defect identity on the full tangent class

The following reduction does not require the orbit-size or Haar-saturation hypotheses.

Suppose the normalized fundamental charged map acts on the whole actual tangent class, with \(Pf=rf\). Assume charge conjugation of the physical sector response, the chiral relation \(Tf=-f\) with sector shift two, and the common scalar convention used in (1). Let
\[
\min_{\mathcal T_0}f=-A,\qquad
\min_{\mathcal T_1}f=\min_{\mathcal T_3}f=-B,\qquad
\min_{\mathcal T_2}f=-C.
\tag{29}
\]
In the presence of the full hypergroup, every sector has zero conditional Haar mean of \(f\), as \(Ef=0\). Hence \(A,B,C\geq0\). The imported reference-sector ordering gives \(A\geq B,C\). The chiral symmetry also identifies the mass maxima as \(C,B,A,B\).

Choose any mass minimizer \(\omega_0\in\mathcal T_0\) and \(\omega_1\in\mathcal T_1\). They may be chosen ergodic, but ergodicity is unnecessary for this step. Define the two actual channel-selection defects by
\[
\delta_0=f(P\omega_0)-\min_{\mathcal T_1}f,\qquad
\delta_1=f(P\omega_1)-\min_{\mathcal T_2}f.
\tag{30}
\]
Here \(P\omega\) denotes the affine state map dual to the observable operation; its mass value is \(r f(\omega)\). Positivity and the target-sector support give
\[
\boxed{\quad
\delta_0=B-rA\geq0,\qquad
\delta_1=C-rB\geq0.
\quad}
\tag{31}
\]
These quantities do not depend on which minimizer is chosen.

On the ergodic decomposition, (30) is explicitly
\[
\delta_0=\int_{X_1}(f(y)+B)\,K_x(\omega_0,dy),
\qquad
\delta_1=\int_{X_2}(f(y)+C)\,K_x(\omega_1,dy).
\tag{32}
\]
Thus \(\delta_i=0\) means precisely that the channel image of a minimizing input is supported on mass-minimizing target phases, almost everywhere. No state-dependent success normalization occurs.

Using \(r=\sqrt2-1\), direct subtraction gives
\[
\begin{aligned}
g(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})
&=(A-C)-\sqrt2(A-B)\\
&=(B-rA)-(C-rB).
\end{aligned}
\]
Consequently
\[
\boxed{\qquad
g(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})
=\delta_0-\delta_1.
\qquad}
\tag{33}
\]
The sine shape is equivalent to equality of these two nonnegative selection defects. Vanishing of both is a stronger sufficient criterion. This avoids assuming a unique vacuum, a single orbit, a one-dimensional total mass eigenspace, or complete exhaustion by canonical category vacua.

The normalization and nonvanishing issue remains visible:
\[
\boxed{\qquad
g\alpha_{4,1}=(1-r)A-\delta_0.
\qquad}
\tag{34}
\]
Thus equal defects establish the shape with a possibly zero common coefficient; strictness additionally requires \(\delta_0<(1-r)A\). For example, a proved bound \(A\geq a g>0\) and \(\delta_0\leq\eta A\) with \(\eta<1-r\) would give
\[
\alpha_{4,1}\geq a(1-r-\eta)>0.
\tag{35}
\]
No such physical estimate is claimed here.

There is also a useful error version. If an approximate tangent channel satisfies
\[
|f(P\omega)-r f(\omega)|\leq\epsilon
\]
uniformly on the two minimizing families, define \(\Delta_0,\Delta_1\) from the actual image values as in (30). Then
\[
\left|g(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})
-(\Delta_0-\Delta_1)\right|\leq2\epsilon.
\tag{36}
\]
This follows by inserting the two Ward errors separately. The target channel must still be normalized and tangent preserving; (36) is not a replacement for the electric/reclosure construction.

## How much competing negative orientation is harmless

For a more restrictive but explicit application, suppose every orbit relevant to the minima has the saturated eight-phase form (27), with one common identity scalar and the same calibrated flux grading. Allow either real orientation. Let
\[
\kappa_+=\sup\{\kappa:\text{positive orientation as in (27)}\},
\quad
\kappa_-=\sup\{\kappa:\text{opposite orientation}\},
\tag{37}
\]
with the supremum of an empty class set to zero. Boundedness of the physical mass functional makes these suprema finite. No attainment of a supremum across the orbit space is needed.

The envelopes of the sector minima are
\[
\begin{aligned}
A&=\max(\kappa_+/r,\ r\kappa_-),\\
B&=\max(\kappa_+,\kappa_-),\\
C&=\max(r\kappa_+,\ \kappa_-/r).
\end{aligned}
\tag{38}
\]
If the established reference ordering \(A\geq C\) holds, necessarily \(\kappa_+\geq\kappa_-\). To see this, \(\kappa_->\kappa_+\) would make \(C=\kappa_-/r\) strictly larger than each term defining \(A\). Therefore (38) simplifies to
\[
A=\kappa_+/r,\qquad B=\kappa_+,\qquad
C=\max(r\kappa_+,\kappa_-/r).
\tag{39}
\]
In particular,
\[
\delta_0=0,\qquad
\delta_1=\max\{0,\kappa_-/r-r\kappa_+\}.
\tag{40}
\]
The exact coefficients are
\[
\boxed{
\alpha_{4,1}=\alpha_{4,3}
=\frac{\sqrt2\,\kappa_+}{g},\qquad
\alpha_{4,2}
=\frac1g\min\left\{2\kappa_+,
\frac{\kappa_+-\kappa_-}{r}\right\}.
}
\tag{41}
\]
Consequently,
\[
\boxed{\quad
\text{sine shape}\quad\Longleftrightarrow\quad
\kappa_-\leq q\kappa_+.
\quad}
\tag{42}
\]
The coefficient is positive when \(\kappa_+>0\) under (42). If \(q\kappa_+<\kappa_-<\kappa_+\), all nonreference slopes remain positive but the sector-2 slope is below its sine value. If \(\kappa_-=\kappa_+>0\), the sector-2 slope is zero although the odd-sector slopes are positive.

This gives a sharp quantitative refinement of the reference's competing-copy obstruction. Requiring every branch to have positive orientation is unnecessary; the weaker amplitude threshold (42) is sufficient and, under the stated canonical-orbit premise, necessary. The premise itself remains a statement about all competing tangent branches and is not implied by the exact finite-circle ground count.

## What has and has not advanced

The eight-point algebra now gives an explicit reduced problem after a physical SU(4) lift is available:

- prove or disprove the occurrence of orbit sizes \(4n\) with \(n>2\);
- on an eight-phase orbit, compare the actual conditional Haar atom with \(c=(2-\sqrt2)/4\);
- for the global coefficient, estimate the two minimizing-channel defects in (30), whose difference is exactly the sine-shape error;
- separately obtain a positive neutral mass amplitude and a strict selection bound as in (34).

No new lattice diagonalization, DMRG or numerical tension fit is used. All new statements are finite positive-kernel algebra or exact consequences for the imported tangent variational formula. The charged source electric construction remains the first physical prerequisite, and neither the nonzero coefficient nor the full all-rank conjecture is proved.


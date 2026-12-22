# Divisorial separation along paths with few negative directions

Date: 2026-10-27. Status: new conditional continuation of the pinned source's prime-free Hessian-gap theorem; full proof below, independent review pending. The original deformation-finiteness proposition remains unresolved.

Eighth-batch deformation consequence: [the nef-big spectrum theorem](deformation-nef-spectrum.md) shows that a seed with \(c_2E>0\) for every prime has trivial **small Wilson group** and the full generic nef cone. Under compatible common-generic markings, every smooth deformation has nef cone contained in that of the seed. Consequently absence of a nonzero rational nef Chern-zero class persists throughout its specified smooth deformation class. This uses the deformation action; it does not trivialize the actual flop markings or strengthen the path estimates below without an additional selector argument.

## Result

The preceding bounded-depth theorem counts every flop. Its proof can be strengthened to count only the independent directions of flops that have **negative intersection with the eventual exceptional prime**. All other flops may be arbitrarily numerous and may span the entire numerical curve space.

For a type-III endpoint, approaching a seed null wall forces at least \(R_F-2\) independent negative-intersection directions. For a type-II endpoint it forces at least \(R_F-1\). In the minimum-rank case \(R_F=4\), these numbers are two and three, respectively. A quantitative version bounds below the corresponding eigenvalue of the accumulated positive quadratic correction. This conclusion is independent of any lower bound on \(c_2E\) for arbitrary exceptional primes.

## Input and notation

The reference state is `TheorySwampland/calabi-yau-threefold` at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. All source statements below are inherited with their stated hypotheses and remain subject to that unit's independent-review status.

Let \(X\) be a smooth connected complex projective threefold with

\[
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Assume that an attained nef class \(\alpha\) satisfies

\[
\nu(\alpha)=2,\qquad \alpha^2=\kappa c_2(X),\quad \kappa>0,
\qquad c_2(X)E>0\text{ for every prime }E,
\tag{ND1}
\]

and assume that there is no nonzero rational nef Chern-zero class. Fix an integral ample class \(H\), a Euclidean inner product on \(V=N^1(X)_{\mathbb R}\), and write

\[
q_D(A,B)=DAB,\qquad
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad R_F=\min_{0\ne v\in F}\operatorname{rank}q_v.
\tag{ND2}
\]

The pinned [divisorial-wall separation note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-divisorial-wall-separation.md), especially (DS3), (DS15), and (DS17), supplies

\[
R_F\ge4,\qquad
\overline{\operatorname{Eff}}(X)\cap c_2(X)^\perp=F,
\qquad
\overline{\operatorname{NE}}(X)\cap\alpha^\perp
=\mathbb R_{\ge0}c_2(X).
\tag{ND3}
\]

For both theorems below, **(ND3) is an explicit hypothesis package**. Its geometric derivation in the source unit is an inherited research claim, not an independently certified theorem of this note or a claim of established literature. The sector (ND1) and the no-selector assumption identify the source's intended application. The new argument is proved directly from (ND3), elementary Hodge index, and the actual flop formula.

Consider any finite sequence of smooth projective relative-Picard-number-one flops

\[
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_k,
\]

and let \(E_k\) be a prime exceptional divisor of a primitive divisorial contraction on \(X_k\). The strict transforms of \(E_k\) are primes \(E_j\); write \(E=E_0\). All divisor and curve functionals are transported to the seed marking. Let \(\gamma_j\) be the positively oriented primitive numerical functional of the \(j\)-th flop, so its orientation is effective on \(X_j\). Define

\[
W_-(E)=\operatorname{span}_{\mathbb R}
\{\gamma_j:E_j\gamma_j<0\},\qquad r_-(E)=\dim W_-(E).
\tag{ND4}
\]

The indices of the path and the endpoint are suppressed from the notation. The space can depend on the path even for a fixed endpoint. Every curve in a step counted by (ND4) is contained in \(E_j\), since an effective Cartier divisor has nonnegative degree on a curve not contained in it. Containment alone does not imply negative intersection, so no converse is used.

## Theorem 1: uniform separation independent of path length

For each integer \(r\ge0\), the following collections of marked divisorial walls are disjoint from a single seed-dependent neighborhood of \(\alpha\):

1. Every type-III endpoint reachable by a finite flop path with \(r_-(E)\le r\), provided \(r+2<R_F\).
2. Every type-II endpoint reachable by a finite flop path with \(r_-(E)\le r\), provided \(r+1<R_F\).

The neighborhood may depend on \(r\) and the seed numerical geometry, but it is independent of the path length, the nonnegative-intersection flop directions, and their multiplicities. There is no directed-MMP hypothesis on the path.

### Negative inertia at the seed face

For a nef nonzero \(v\in F\), the forms \(q_{v+\varepsilon H}\) have signature \((1,\rho(X)-1)\) by the Hodge index theorem. Taking \(\varepsilon\downarrow0\) shows that \(q_v\) has at most one positive eigenvalue. Since \(q_v(H,H)=H^2v>0\), it has exactly one. Consequently

\[
n_-(q_v)=\operatorname{rank}q_v-1\ge R_F-1,
\tag{ND5}
\]

where \(n_-\) denotes negative inertia. This holds on the entire closed face, including its square-zero boundary.

### Negative inertia at the endpoint

For a primitive divisorial contraction \(f:X_k\to Y\), relative Picard number one writes the numerical divisor space as pullbacks plus the exceptional prime. Restriction of pullbacks to \(E_k\) factors through its image.

If the image is a point, all pullbacks restrict numerically trivially and \(-E_k|_{E_k}\) is ample. Therefore \(q_{E_k}^{(k)}\) has rank one with its sole nonzero eigenvalue positive:

\[
n_-(q_{E_k}^{(k)})=0\qquad\text{(type II)}.
\tag{ND6}
\]

If the image is a curve, the restriction image has dimension at most two. Choose an ample pullback \(A=f^*B\) with \(B\) positive on the image curve. Then

\[
E_kA^2=0,\qquad E_k^2A<0.
\]

The second inequality follows by intersecting the relatively antiample \(E_k\) with a general fiber over the positive divisor \(B\) on the image curve. Thus the form on the span of \(A,E_k\) has matrix

\[
\begin{pmatrix}0&E_k^2A\\ E_k^2A&E_k^3\end{pmatrix},
\]

whose determinant is negative. The rank is exactly two and the signature is \((1,1)\):

\[
n_-(q_{E_k}^{(k)})=1\qquad\text{(type III)}.
\tag{ND7}
\]

Neither argument assumes that \(E_k\) is normal or that its image curve is smooth.

### Only negative-intersection flops remove negative inertia

[Wilson, Proposition 2.1 and equation (2.1.1)](https://arxiv.org/pdf/alg-geom/9707008v4#page=4), gives the rank-one cubic update with its full local multiplicity sum. Polarization at the marked prime gives

\[
q_E^{(j+1)}=q_E^{(j)}-T_j(E_j\gamma_j)\,\gamma_j\otimes\gamma_j,
\qquad T_j=\sum_{d>0}d^3n_{j,d}>0.
\tag{ND8}
\]

This uses the full rank-one contraction formula; it does not identify a reducible fiber with a single smooth-curve flop. Summing and separating signs yields

\[
q_E^{(0)}=q_E^{(k)}+P_E-N_E,
\tag{ND9}
\]

where

\[
\begin{aligned}
P_E&=\sum_{E_j\gamma_j>0}T_j(E_j\gamma_j)\,\gamma_j\otimes\gamma_j\succeq0,\\
N_E&=\sum_{E_j\gamma_j<0}T_j(-E_j\gamma_j)\,\gamma_j\otimes\gamma_j\succeq0.
\end{aligned}
\tag{ND10}
\]

Since all coefficients in \(N_E\) are positive,

\[
\operatorname{rank}N_E=r_-(E).
\]

Adding \(P_E\) cannot increase negative inertia, and subtracting a rank-\(r_-\) positive form can increase it by at most \(r_-\). Hence

\[
\boxed{n_-(q_E^{(0)})\le r_-(E)+\nu,\qquad
\nu=\begin{cases}0&\text{type II},\\1&\text{type III}.\end{cases}}
\tag{ND11}
\]

This is the new path estimate. In particular, arbitrarily many flops having nonnegative intersection with the marked prime do not help to overcome the negative-inertia gap.

### Compactness and transported covering curves

For \(s<R_F-1\), consider

\[
\mathcal I_s=\{D\in\overline{\operatorname{Eff}}(X):H^2D=1,
\ n_-(q_D)\le s\}.
\tag{ND12}
\]

This set is compact: the normalized pseudoeffective slice is compact, and the condition of having at most \(s\) negative eigenvalues is closed. Equations (ND3) and (ND5) show that \(\mathcal I_s\) avoids the Chern-zero face. Thus \(c_2(X)D\) has a positive uniform lower bound on \(\mathcal I_s\), unless the set is empty.

Let \(\gamma\) be the transported class of general contracted curves covering \(E_k\). As in the pinned [bounded-flop separation note, (BD5)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-bounded-flop-divisorial-separation.md),

\[
E\gamma<0,\qquad
\gamma\in\overline{\operatorname{Mov}}(X)^\vee
\subset\overline{\operatorname{NE}}(X).
\tag{ND13}
\]

Indeed, the transform of a movable linear system has no fixed prime on \(X_k\), so a general member has nonnegative intersection with general covering curves of \(E_k\). Taking closed-cone limits proves the first cone inclusion. This is numerical transport; it does not require an actual strict transform of each curve across all flops.

The compact slice \(H\gamma=1\) of the seed Mori cone has exactly one \(\alpha\)-null point, namely \(\gamma_0=c_2(X)/(Hc_2(X))\). The positive lower bound on \(D\gamma_0\), uniform over \(D\in\mathcal I_s\), gives \(\eta_s>0\) such that

\[
D\gamma\le0,\quad D\in\mathcal I_s,\quad\gamma\in\overline{\operatorname{NE}}(X)\setminus\{0\}
\quad\Longrightarrow\quad\alpha\gamma\ge\eta_sH\gamma.
\tag{ND14}
\]

Apply this to \(D=E/(H^2E)\) and \(s=r+\nu<R_F-1\), using (ND11). The same compact curve slice bounds \(|A\gamma|/(H\gamma)\) by a constant times \(\|A\|\). Therefore one neighborhood of \(\alpha\) is strictly positive on every functional in (ND13) and cannot meet its supporting hyperplane. This proves Theorem 1. \(\square\)

## Theorem 2: a quantitative charge obstruction

There are constants \(\eta>0\) and \(\delta>0\), depending only on the fixed seed and the chosen Euclidean metric, with the following property. For any path and endpoint as above, normalize a covering functional by \(H\gamma=1\). If \(\alpha\gamma<\eta\), define

\[
\mathcal N_E=\frac{N_E}{H^2E},\qquad m=R_F-1-\nu.
\tag{ND15}
\]

Then, ordering eigenvalues of the positive matrix \(\mathcal N_E\) decreasingly,

\[
\boxed{\lambda_m(\mathcal N_E)\ge\delta.}
\tag{ND16}
\]

Thus type III requires \(m=R_F-2\) nonvanishing quadratic directions, and type II requires \(m=R_F-1\). The statement applies in particular to any sequence of divisorial supporting hyperplanes meeting points tending to \(\alpha\).

### Proof

Put \(F_1=\{v\in F:H^2v=1\}\). It is compact. By (ND5), the \((R_F-1)\)-st largest eigenvalue of \(-q_v\) is positive on \(F_1\), so it has a positive minimum \(2\delta\).

If normalized pseudoeffective classes \(D_i\) and normalized seed Mori classes \(\gamma_i\) obey

\[
D_i\gamma_i\le0,\qquad\alpha\gamma_i\to0,
\]

then every cluster point of \(D_i\) belongs to \(F_1\). To see this, \(\gamma_i\to\gamma_0\) by (ND3); a cluster point \(D\) satisfies \(Dc_2(X)\le0\), while pseudoeffectivity and (ND1) give the opposite inequality. Apply the face equality in (ND3). Spectral continuity and compactness therefore give \(\eta>0\) such that the hypotheses of the theorem force \(q_{E/(H^2E)}^{(0)}\) to be at most \(-\delta\) times the metric on a subspace of dimension \(R_F-1\).

Divide (ND9) by \(H^2E\). Write the normalized endpoint form as \(B=B_+-B_-\), its positive and negative spectral parts, with \(\operatorname{rank}B_-\le\nu\). The seed negative subspace intersects \(\ker B_-\) in dimension at least \(R_F-1-\nu=m\). On this intersection,

\[
\mathcal N_E=B+P_E/(H^2E)-q_{E/(H^2E)}^{(0)}
\succeq\delta I.
\]

The minimum-maximum characterization of eigenvalues gives (ND16). \(\square\)

### Explicit angular and exterior consequence

For every subspace \(L\subset V^*\) of dimension \(d<m\), identify covectors with vectors using the fixed metric. Then (ND16) gives

\[
\boxed{
\frac1{H^2E}\sum_{E_j\gamma_j<0}
T_j(-E_j\gamma_j)\,
\|\operatorname{pr}_{L^\perp}\gamma_j\|^2
\ge(m-d)\delta.}
\tag{ND17}
\]

This follows by taking the trace of \(\mathcal N_E\) on \(L^\perp\): discarding a \(d\)-dimensional space can remove at most the largest \(d\) eigenvalues. In particular, negative-intersection charge cannot concentrate in one direction when \(m\ge2\), no matter how many flop steps contribute.

Writing \(a_j=T_j(-E_j\gamma_j)/(H^2E)>0\), Cauchy–Binet also gives

\[
\sum_{j_1<\cdots<j_m\atop E_{j_t}\gamma_{j_t}<0}
a_{j_1}\cdots a_{j_m}
\|\gamma_{j_1}\wedge\cdots\wedge\gamma_{j_m}\|^2
\ge\delta^m.
\tag{ND18}
\]

The left side is the \(m\)-th elementary symmetric function of the eigenvalues of \(\mathcal N_E\). This is a sum bound; when the number of steps grows, it does not give a uniform lower bound on a single selected tuple.

## A Chern-moment consequence for directed simple-flop paths

This consequence uses a separate local input. Suppose each step has a reduced exceptional locus consisting of one smooth rational curve \(C_j\), and use the actual class \([C_j]\), rather than a primitive global generator, to define

\[
S_j=\sum_{d\ge1}d\,n_{j,d},\qquad
T_j=\sum_{d\ge1}d^3n_{j,d}.
\]

The pinned [simple-flop local-charge note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-small-flop-local-charge.md), (LC2), obtains

\[
T_j\le C_*S_j,\qquad C_*=410/29,
\tag{ND19}
\]

from the cited smooth simple-flop classification. This numerical input is inherited with that note's source scope. More generally the argument below works with any proved uniform local constant \(C_*\). The corollary is not asserted for connected reducible fibers.

Assume the path is \(E\)-nonpositive, meaning \(E_jC_j\le0\) at every step. Write \(b_j=-E_jC_j\ge0\) and

\[
\Delta_E=c_2(X)E-c_2(X_k)E_k.
\]

Wilson's Chern transformation, equation (2.1.2), gives the exact identity

\[
\Delta_E=2\sum_jS_jb_j.
\tag{ND20}
\]

Let \(M=\max_j\|[C_j]\|\), measured as marked covectors in the same Euclidean metric as above. Then

\[
\operatorname{tr}\mathcal N_E
=\frac1{H^2E}\sum_jT_jb_j\|[C_j]\|^2
\le\frac{C_*M^2}{2H^2E}\Delta_E.
\]

Combining this with (ND16) proves

\[
\boxed{M^2\frac{\Delta_E}{H^2E}\ge\frac{2m\delta}{C_*}.}
\tag{ND21}
\]

The actual-curve normalization is essential: replacing \([C_j]\) by a primitive global generator also rescales \(T_j/S_j\) by the square of the global divisibility. Formula (ND21) already includes that factor through the actual-curve norm. Transported curves on later models need not be effective on the seed, so \(M\) is not silently replaced by the seed ample intersection \(HC_j\).

For mixed-sign paths, the same argument holds with \(\Delta_E\) replaced by the **total negative Chern variation** \(2\sum_{E_jC_j<0}S_j(-E_jC_j)\). It need not equal the net endpoint drop; positive steps can offset it.

Suppose now a sequence of such directed paths has divisorial endpoint walls approaching \(\alpha\), and the endpoints independently satisfy one common bound

\[
c_2(X_{k_i})E_{k_i}\ge-B.
\tag{ND22}
\]

The compactness argument in Theorem 2 gives

\[
\frac{c_2(X)E_i}{H^2E_i}\longrightarrow0.
\]

The numerator is a positive integer, so \(H^2E_i\to\infty\). Equations (ND20) and (ND22) imply

\[
0\le\frac{\Delta_{E_i}}{H^2E_i}
\le\frac{c_2(X)E_i+B}{H^2E_i}\longrightarrow0.
\]

Equation (ND21) therefore forces \(M_i\to\infty\). Thus a bounded marked norm for every negative-intersection curve excludes this directed simple-flop endpoint accumulation whenever an independent endpoint Chern lower bound is available.

The current source's corrected general type-III bound is not used to supply (ND22). Only an independently verified endpoint sector, such as the retained normal/classical case with its actual hypotheses, may supply it. Without (ND22), the theorem still proves the exact alternative (ND21), but it does not bound either the Chern drop or the marked curve norm separately.

## Boundary of the method

The negative-inertia threshold is sharp for the linear-algebra mechanism. For example,

\[
A=\operatorname{diag}(1,-1,-1,-1),\qquad
B=\operatorname{diag}(1,-1,0,0),\qquad
N=\operatorname{diag}(0,0,1,1)
\]

satisfy \(A=B-N\). Two independent negative-intersection correction directions suffice to change a rank-four Lorentz form into a type-III-signature form. Replacing \(B\) by \(\operatorname{diag}(1,0,0,0)\) requires three such directions. These are matrix models of the argument, not constructed Calabi–Yau flop paths.

Consequently the result does not exclude all long flop paths, does not control the number of small walls on the seed, and does not turn the woven tangent currents into a holomorphic foliation. It provides a sharper target: to extend divisorial separation through arbitrary marked models, it suffices to rule out, for actual eventual exceptional primes, the normalized multi-direction negative-intersection budget (ND16) or (ND17). No such global estimate has been proved here.

The current original-problem implication is conditional and local to the specified seed sector. There is still no uniform minimum movable-volume bound, rational nef selector for every CY3, or infinite family of distinct deformation classes.

## Source

- Source theorem and exact scope: [general-divisorial-wall-separation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-divisorial-wall-separation.md).
- Previous result extended here: [general-bounded-flop-divisorial-separation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-bounded-flop-divisorial-separation.md).
- Numerical null-ray input: [general-null-current-numerical-ray.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-null-current-numerical-ray.md).
- Primary flop formula, checked directly at v4: P. M. H. Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, [arXiv:alg-geom/9707008v4](https://arxiv.org/abs/alg-geom/9707008v4), Proposition 2.1, equation (2.1.1), printed p. 4. Only the type-I cubic transformation is used, not its classical smooth-center type-III claims.

## Verification

The proof uses the signs of actual rank-one flop updates and elementary spectral arguments. No claim of an independent audit of the inherited seed theorem is made. The endpoint inertia proof is supplied explicitly to avoid the corrected conic-center assumption. No computation, single-flop classification, or numerical experiment is needed.

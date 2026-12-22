# A Frobenius obstruction to unbounded birational models

2026-12-11, atlas-56. Proposed deduction for Atlas #56, awaiting independent review. The last section gives ordinary model finiteness in rank two if the primitive walls along one infinite marked end have bounded second Chern degree. A separate application rules out geometric realization of the [old numerical rank-two fan](https://github.com/TheorySwampland/calabi-yau-threefold/blob/e8ffd931aa981a45a9bc7338427097d410af6019/research/calabi-yau-threefold-deformation-finiteness/work/formal-rank-two-fan.md), even with zero topological Euler characteristic. The obstruction uses an actual rational curve. A uniform wall Chern bound on arbitrary infinite ends is open in this argument.

## Criterion

Take a smooth connected complex projective threefold \(X\) as in #56. Write \(\Lambda\) for its integral numerical divisor lattice. A test functional is \(E\mapsto H_Y^2 E_Y\), where \(X\dashrightarrow Y\) is a marked smooth projective flop model, \(E_Y\) denotes strict transform, and \(H_Y\) is ample integral. Take a finite set of test functionals spanning the dual and let \(K\) be the cone cut out by their nonnegativity. Write \(\langle U,V\rangle=AUV\) for a fixed very ample integral \(A\) on \(X\).

Choose very ample \(U_1,\ldots,U_s\) spanning the real divisor space, a smooth rational curve \(C\subset X\), and set
\[
R=8A+\sum_i U_i,\qquad M=1+c_2(X)A+AC .
\]
Fix a real divisor \(D\), and let \(P_t=D-tR,\ \ell_t(E)=\langle P_t,E\rangle\). Assume the following conditions.

* Some test functional, possibly additional to those defining \(K\), is strictly negative on \(D\), and \(DC<1/4\).
* For some \(0<\theta<1/4\) and all \(0\le t\le\theta\),
\[
A^2P_t>0,\qquad AP_t^2>100M,\qquad \ell_t\in\operatorname{int} K^\vee .
\]
* For every \(t,t'\) in that interval, \(\ell_t\le 2\ell_{t'}\) on \(K\). On each nonzero lattice point of \(K\), \(\ell_t>32M/\theta\).

Then
\[
\boxed{\quad c_2(X)D-\tfrac12 D^3-\tfrac12 |c_3(X)|\ \ge\ 1/64.\quad} \tag{1}
\]
Here \(D^3\) is on the indicated model \(X\). The constants are conservative. The mixed positivity hypotheses permit \(D\) outside the pseudoeffective cone of \(X\). The strong positivity against the whole lattice cone is a constraint.

## Reduction to large characteristic

Spread out \(X\), the finite list of models, the common codimension-one isomorphisms, the chosen line bundles and the embedded \(\mathbf P^1\) over an integral finite-type base over \(\mathbb Z\), shrinking throughout. For a finite set of markings the complements still have codimension at least two after shrinking, by generic flatness and fibre dimension. All numerical data for the fixed classes persist. Use geometric closed fibres in unbounded characteristics \(p\), still denoted by the original letters.

After including a lattice basis in the spread for each model, the numerical lattices stay unchanged for all sufficiently large \(p\) in this argument. Indeed \(b_2=\rho\) in characteristic zero by the exponential sequence and the two structure-sheaf vanishings. Smooth proper base change and the cycle class injection into second étale cohomology bound the geometric Picard rank by \(b_2\). The specialized lattice has full rank by the nonzero determinant of \(A(-)(-)\) on a basis. At each prime \(l\ne p\) the original basis already spans the torsion-free second \(l\)-adic cohomology over \(\mathbb Z_l\), by complex comparison and the same exponential sequence. Thus the index in the new numerical lattice is a power of \(p\), and its square divides the fixed nonzero determinant. This proves the assertion. Equivalently one can use [Maulik–Poonen, Proposition 3.6](https://arxiv.org/pdf/0907.4781) for the prime-to-\(p\) specialization assertion, allowing also for torsion in the source and target. Every effective divisor on the reduction lies numerically in \(K\), by effectivity of strict transform on all the test models.

Take \(B=T_X\) or \(\Omega_X^1\), choosing the sign so that \(c_3(B)=-|c_3(X)|\). Let \(F\) denote absolute Frobenius. On each marked model the corresponding bundle is slope semistable for the selected ample class in characteristic zero by Ricci-flat polystability, hence on the reductions by openness of semistability. Make the same choice for \(A\) on \(X\). As the cotangent bundle also has slope zero and is semistable, [Langer, Corollary 6.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf#page=25) gives strong semistability. Both bundles agree on the common big opens of the models, as do their Frobenius pullbacks. Taking saturations on another model preserves determinants by strict transform. It follows that \(F^*B\) is slope semistable with slope zero against each test functional, hence against every element of \(K^\vee\).

Choose integers rounding \(p\) times the coordinates of \(D\) in a fixed presentation by the \(U_i\), giving a line bundle \(D_p=pD+O(1)\) in additive notation. Put
\[
L_j=D_p-jR,\quad G_j=F^*B(-L_j),\quad 0\le j\le n=\lfloor p\theta\rfloor .
\]
Write \(Q_j=L_j/p,\ \lambda_j=A Q_j(-)\), and \(d_j=AL_j^2\). For large \(p\) we have \(d_j>90p^2 M\), \(A^2Q_j>0\), \(\lambda_j\in\operatorname{int} K^\vee\), and \(\lambda_j\le3\lambda_i\) on \(K\) for any \(i,j\). Moreover \(\lambda_j(E)>24M/\theta\) on its nonzero integral points. These perturbation assertions follow from compactness on the unit slice of \(K\) and strict positivity there, so they are uniform over the lattice.

## The small pole bound

Let \(U=X\setminus C\). Use local cohomology with support in \(C\), and consider any class
\[
u\in H^1(U,G_j)
\]
whose image in \(H^2_C(X,G_j)\) is locally annihilated by \(I_C^p\). More precisely, use \(H^2_C(X,G_j)=H^0(X,\mathcal H^2_C(G_j))\), since \(C\) is a regular embedding of codimension two and \(G_j\) is locally free. A class coming from \(H^1(X,G_j)\) satisfies this condition as well.

We claim that \(u\) is represented on an affine cover of \(U\) by differences of rational sections of \(G_j\), with their poles bounded by one effective divisor \(E\) satisfying
\[
\lambda_j(E)\le4pM . \tag{2}
\]
For the zero class take the zero representative. For a nonzero class let \(\mathcal V\) be the reflexive extension to \(X\) of the corresponding extension of \(\mathcal O_U\) by \(G_j|_U\). Pushforward from \(U\) gives
\[
0\longrightarrow G_j\longrightarrow\mathcal V\longrightarrow I_Z\longrightarrow0,\qquad
I_C^p\subset I_Z\subset\mathcal O_X .
\]
Indeed the image ideal is the kernel of the local connecting map to \(\mathcal H^2_C(G_j)\), given by multiplication by the local image of \(u\). At the generic point of \(C\), the length of the \(p\)-th infinitesimal neighbourhood defined by \(I_C^p\) is \(p(p+1)/2\). Hence \([Z]_1=z[C]\) with \(0\le z\le p^2\).

Use the slope defined by \(AL_j\). It has Harder–Narasimhan filtrations, since it is rational and positive on every nonzero effective divisor, and slopes of subsheaves of any fixed torsion-free sheaf are bounded above by embedding that sheaf in a sum of ample line bundles. For each semistable quotient \(W\) of rank \(r\le4\) we have
\[
2\,\operatorname{ch}_2(W)A\le \frac{c_1(W)^2 A}{r}+O(p^{-2})\le \frac{r\,\mu(W)^2}{d_j}+O(p^{-2}). \tag{3}
\]
For the first bound apply [Langer, Theorem 3.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf#page=11) with its two auxiliary polarizations both \(A\). A negative discriminant beyond the stated error produces a subsheaf whose normalized determinant difference lies in the positive component of \(A(-)(-)\), so is strictly positive against \(AL_j\) by Hodge index. This contradicts the chosen slope semistability even though \(L_j\) need not be nef. The error there uses \(\beta_r=O(p^{-2})\) for fixed rank and polarization, since \(T_X(4A)\) is globally generated by \(\Omega_X^2(4A)\simeq T_X(4A)\) and the projective Euler sequence. See also the [addendum](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p10.pdf). In fact the discriminant paired with \(A\) is integral, so that on each fixed model the errors can be dropped for all sufficiently large \(p\). The second inequality is Hodge index. All these constants are for the fixed complex model under reduction, with no uniformity in the models required.

Every slope of \(\mathcal V\) lies in \([-d_j,0]\), by the two semistable terms of the extension. List its four slopes with rank multiplicity as \(-b_i d_j\), \(0\le b_i\le1\). We have \(\sum_i b_i=3\). Additivity of the Chern character and (3) give
\[
d_j\sum_i b_i(1-b_i)
\le 2p^2c_2(X)A+2zAC+O(p^{-2})\le 2p^2 M .
\]
Since \(\sum_i(1-b_i)=1\), the smallest \(b_i\) is at most \(2p^2M/d_j<1/4\). It has multiplicity one. Thus the first saturated term is a reflexive rank-one sheaf and maps nontrivially to \(\mathcal O_X\), giving \(\mathcal O_X(-E)\) with \(L_jAE\le2p^2M\). Dividing this lift by its image in \(\mathcal O_X\) gives a rational splitting with poles at most \(E\). Subtracting local regular splittings gives the desired representatives. If they have no divisorial pole, they are regular on \(U\), which makes the class zero.

## Pole growth

Put \(k=\lfloor p/4\rfloor\). We now prove
\[
u\in H^1(U,G_0),\quad I_C^k\,\operatorname{loc}(u)=0
\quad\Longrightarrow\quad u=0. \tag{4}
\]
Here \(\operatorname{loc}\) is the local cohomology image in the previous section.

Suppose otherwise, and fix a prime \(P\) at which a representative from (2) has a pole. Its order \(m\) satisfies \(1\le m<p\theta/6\) by (2) and the lattice bound. Choose effective divisors for the \(U_i\) and \(R_0\in|4A|\) avoiding \(P\) as a component. Use \(R=2R_0+\sum_i U_i\) and these representatives to realize all twists. Choose a rational vector field \(v\) with pole at most \(R_0\) and generically transverse to \(P\), by global generation of \(T_X(4A)\) and generic smoothness of the prime over the perfect field.

Apply \(v\) to rational coefficients in a local Frobenius frame of \(F^*B\), using the divisor realization \(G_j\subset (F^*B)_{\rm rat}\). The transition functions are \(p\)-th powers. This defines additive, base-field-linear sheaf differential operators
\[
\partial_j:G_j\longrightarrow G_{j+1}.
\]
Indeed differentiating local generators of the divisorial twist costs at most their reduced support plus the poles of \(v\), covered by \(R\). This also proves that a meromorphic section with extra poles at most \(E\) maps to one with extra poles at most \(E+E_{\mathrm{red}}\) relative to the new twist. At \(P\) the pole order goes up by exactly one provided the prior positive order is less than \(p\), by differentiating a uniformizer to a negative power. These sheaf operators act on cohomology and commute with localization. The local annihilator condition with exponent \(k+j\) implies that with exponent \(k+j+1\) after applying \(\partial_j\), by the Leibniz rule and \(v(I_C^{k+j+1})\subset I_C^{k+j}(R_0)\) locally. Explicitly, if \(f_j\) is a local rational generator of \(\mathcal O(-L_j)\) and \(g\) a local equation of \(R\), use \(f_{j+1}=f_j/g\). In these frames the operator is \(u\mapsto g v(u)+(g v(f_j)/f_j)u\). Both the symbol \(gv\) and the zeroth-order coefficient are regular. The commutator with multiplication by \(h\) is multiplication by \(gv(h)\).

At each step the differentiated representatives agree, modulo regular sections, with the new small representatives of (2). To see this, refine the affine covers on \(U\). After adjusting the coboundary by a regular cochain, the two systems differ by a single rational section of \(G_{j+1}\) with pole bound \(2E_j+E_{j+1}\), where \(E_j,E_{j+1}\) are the small divisors. The \(\lambda_{j+1}\)-degree of that pole bound is at most \(28pM\), whereas \(\lambda_{j+1}(L_{j+1})>90pM\). Such a nonzero section is impossible by slope semistability of \(F^*B\) for \(\lambda_{j+1}\) and extension across codimension two. This comparison works also if the new cohomology class is zero. It is made after each derivative, so no large factor multiplying the earlier pole divisor accumulates.

Inductively the small representatives after \(n\) steps have a pole of order \(m+n\) at \(P\), still less than \(p\), since \(\theta<1/4\). All local exponents are at most \(k+n<p\), so (2) was available throughout. But (2) bounds the final order by \(p\theta/6\), a contradiction. This proves (4).

## A local contribution that survives globally

The long exact sequence of cohomology with supports and (4) show both that \(H^1(X,G_0)=0\) and that
\[
H^0\big(X,\mathcal E xt^2_X(\mathcal O_X/I_C^k,G_0)\big)
\ \lhook\joinrel\longrightarrow H^2(X,G_0) . \tag{5}
\]
In fact the local Ext sheaf is the \(I_C^k\)-annihilator in \(\mathcal H_C^2(G_0)\), by the local-to-support Ext spectral sequence and vanishing of lower local cohomology. The first assertion also uses \(\mathcal H^1_C(G_0)=0\).

On \(C\simeq\mathbf P^1\) write \(N=N_{C/X}\), with degree \(-2\). Both possible \(B|_C\) have a line summand of degree \(b\ge1\). For the tangent case use the injection of \(T_C\), and for the cotangent case the conormal subbundle of degree two. The canonical factorization of Frobenius on \(C_k=V(I_C^k)\) through \(C\) for \(k\le p\) lifts this summand after Frobenius pullback to an actual direct summand on \(C_k\). Its degree on \(C\), after twisting, is \(pb-D_p C\). Tensor the local Ext sheaf of \(\mathcal O_{C_k}\) into \(\mathcal O_X\) with this summand. Its successive layers for \(0\le i< k\) are
\[
\mathcal O_C(pb-D_pC)\otimes\det N\otimes\operatorname{Sym}^i N .
\]
This follows by dualizing the \(I_C\)-adic filtration with quotients \(\operatorname{Sym}^i N^\vee\), since the layers have local Ext only in degree two, and \(i<p\). The Euler characteristic of layer \(i\) is \((i+1)(pb-D_pC-1-i)\). For large \(p\) the second factor is at least \(p/2\) uniformly by \(DC<1/4\). The sheaf has one-dimensional support, so its section count is at least its Euler characteristic. Consequently
\[
\liminf_{p\to\infty}p^{-3}h^2(X,G_0)\ge 1/64 .
\]
The splitting used here exists on these characteristic-\(p\) thickenings because the ideal of the reduced curve has zero image under the restricted Frobenius comorphism.

Semistability against \(\lambda_0\) excludes \(H^0(X,G_0)\). The additional model testing \(D\) negatively excludes \(H^0(X,F^*(B^\vee)(D_p))\) by strict transform and semistability there, hence \(H^3(X,G_0)=0\). Thus \(\chi(G_0)=h^2(X,G_0)\). Hirzebruch–Riemann–Roch, \(\operatorname{ch}_i(F^*B)=p^i\operatorname{ch}_i(B)\), and \(D_p/p\to D\) give precisely (1). This uses reductions to prove a numerical restriction on the original complex model. It does not require the nonspecialization of any cone.

## A rank-two consequence

Use an integral basis on each of a sequence of smooth marked models \(X_j\) of rank two to identify its divisor lattice with the same \(\mathbb Z^2\). Write \(F_j\) for the cubic, \(c_j\) for \(c_2(X_j)(-)\). The following data cannot all occur.

1. There are fixed independent linear forms \(x,y\) and numbers \(s_j\to\infty\) such that \(F_j/s_j\to x^2 y\). In the open quadrant \(x,y>0\) there are two fixed independent integral classes ample on every \(X_j\), and the coefficients of \(c_j\) are bounded.
2. There is a smooth rational \(C_j\subset X_j\) with bounded coordinate functional in this basis.
3. For a fixed \(v\) with \(x(v)>0,\ y(v)=0\), the numbers \(F_j(v)\) are bounded. In every neighbourhood of \(v\) there are classes tested strictly negatively by some test functional on \(X_j\), for each \(j\).
4. Write \(A\) for ten times the first of the two given ample classes. There are finitely many tests depending on \(j\) which after positive rescaling converge to fixed covectors whose positive hull contains \(A v(-)\) for the limiting cubic in its interior.

Indeed ten times each ample class is very ample in this dimension by the result used in [Wilson, §1](https://arxiv.org/html/1706.01268v8#S1). Use both multiples as \(U_1,U_2\). Thus \(A,R\) have fixed coordinates and \(M\) is bounded. Choose a sufficiently small fixed \(\delta>0\), and take \(D_j\) tested negatively and arbitrarily close to \(\delta v\), say within \(o(1/s_j)\). We can ensure \(D_j C_j<1/4\) and
\[
c_j(D_j)-F_j(D_j)/2 <1/64
\]
for large \(j\). On the other hand \(A^2v\) and \(Av^2\) for \(x^2y\) are strictly positive. The fourth hypothesis puts the normalized covectors \(A D_j(-)/s_j\) in a uniform interior subset of the test cones. By compactness on the unit slice and continuity we can take one sufficiently small \(\theta>0\) such that the mixed positivity and factor-two comparison in the criterion hold for all large \(j\), with \(\ell_t(E)\ge c\, s_j\|E\|\) on \(K_j\) for one fixed \(c>0\). This implies all lattice bounds. The contradiction to (1) proves the consequence. For any one \(j\) the reduction prime is taken to infinity before drawing the numerical conclusion.

## Application to the formal fan

Use the precise lattice data of the [formal fan](https://github.com/TheorySwampland/calabi-yau-threefold/blob/e8ffd931aa981a45a9bc7338427097d410af6019/research/calabi-yau-threefold-deformation-finiteness/work/formal-rank-two-fan.md). Suppose a smooth projective chain realizes the marked chambers and numerical forms, with successive walls given by actual flops. In the local chamber coordinates \((u,w)\), write
\[
T=\begin{pmatrix}0&-1\\1&3\end{pmatrix},\quad
\lambda=(3+\sqrt5)/2,\quad
r_+=(-1,\lambda),\quad r_-=(\lambda,-1),\quad
(u,w)=x r_++y r_- .
\]
Thus \(T\) acts by \((\lambda x,\lambda^{-1}y)\), and \(Q=u^2+3uw+w^2=qxy\) for \(q>0\). Put \(L(u,w)=u+w\). The prescribed cubic and Chern functional on the \(j\)-th model are
\[
F_j=F_*+6Q\,L\circ T^j,\quad
F_*=6u^3+27uw(u+w)+6w^3,\qquad c_j=24L .
\]
Then \(F_j/s_j\to x^2y\) for \(s_j=6q(\lambda-1)\lambda^j\), and \(F_j(r_+)=F_*(r_+)\). Take the two ample classes \((1,1),(1,2)\).

For the forward flop, the cubic jump is \(-12u^3\). Every irreducible contracted curve is a smooth rational curve. One direct verification is that rationality of the target singularity gives \(R^1f_*\mathcal O=0\), and formal functions with surjective transition maps on first cohomology of the one-dimensional thickenings then gives \(H^1(\mathcal O_C)=0\) for each reduced irreducible component \(C\). Its coordinate functional is \(a u\), \(a\) a positive integer. Its local class is a restricted simple root, so its local GV multiplicity is positive by [Nabijou–Wemyss, Corollary 3.1](https://www.cambridge.org/core/journals/moduli/article/gv-and-gw-invariants-via-the-enhanced-movable-cone/7C7C3D1B22D45E68286F77F1600E02D9). In [Wilson's cubic flop formula, §2](https://arxiv.org/pdf/alg-geom/9707008), every such local multiplicity contributes nonnegatively to the total cubic loss for a positive transverse divisor, hence \(a^3\le12\). This checks the curve hypothesis even if the proposed realization did not consist of twelve disjoint ordinary curves.

Let \(h=(1,1)\). For a fixed integer \(m\) the ample square on the \(j+m\)-th model, transported to the \(j\)-th marking, is the gradient of \(F_{j+m}\circ T^{-m}\) at \(T^m h\), divided by three. After division by \(s_j\) this converges to the gradient of \(x^2y\) at \(T^m h\), divided by three. The ratio of the \(y\)-coefficient to the \(x\)-coefficient in that covector is \(\lambda^{2m}/2\). Consequently two fixed choices of \(m\) straddle the strictly positive covector \(A r_+(-)\) for the limit cubic. For a fixed \(j\) and \(m\to+\infty\), the same transported square converges projectively to the positive \(y\)-functional, since the two partials of \(F_{j+m}/s_{j+m}\) at \(h\) have positive limits and the transport multiplies their coefficients by \(\lambda^{-m},\lambda^m\). A class with \(y<0\) arbitrarily near \(r_+\) thus has a negative test. All four hypotheses hold, contradicting (1).

The contradiction rules out the proposed smooth geometric chain. No deformation identification across a singular fibre or a flop was made. The argument has not shown existence of controlled bases, small Chern and curve degrees, or a suitable exterior class on arbitrary escaping models. In particular it does not bound the primitive polarization in rank one.

## Bounded Chern degree on an infinite rank-two tail

**Theorem (proposed).** Let a smooth strict projective Calabi–Yau threefold of Picard rank two admit an ordered infinite tail of distinct consecutive marked ample chambers, with flops at their common rays. Write \(X_i\) for the chamber \((w_i,w_{i+1})\), where \(w_i\) are the positive primitive generators of the successive walls in the common integral divisor lattice. Write \(F_i\) for its cubic and \(c_i\) for its second Chern form. If the integers \(t_i=c_i(w_i)\) stay bounded, all smooth projective minimal models of the threefold form finitely many ordinary isomorphism classes. The Chern value at a wall is independent of side. No bound on determinants between primitive wall vectors or on flop multiplicities is assumed.

**Reduction to escaping wall volumes.** Suppose there are infinitely many unmarked types. Then
\[
F_i(w_i)\longrightarrow+\infty . \tag{6}
\]
Otherwise infinitely many \(X_i\) have nef big Cartier polarizations of bounded cube, hence form a bounded family by [Martinelli–Schreieder–Tasin, Corollary 10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf). They consequently admit ample polarizations of bounded cube by finite stratification. [Szendrői, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) gives only finitely many ordinary model types among them.

A repeated model occupying infinitely many distinct marked chambers would provide a birational action moving one chamber to another by an orientation-preserving element, by composing two elements of the same orientation. A nontrivial orientation-preserving projective action on the projectivized movable interval fixes both extremities and no interior point. Its translates of the interval from an interior ample point to its image cover the open interval. Local finiteness in the big locus ([Kawamata, Theorem 2.6](https://arxiv.org/pdf/alg-geom/9701006)) gives only finitely many chambers meeting that compact interval, contrary to infinitely many unmarked types. This proves (6).

**Coordinates and Chern bounds.** Fix an ample integral \(H\) on \(X_0\), oriented so \(h_i=\det(H,w_i)>0\) for \(i\ge1\). Set
\[
d_i=\det(w_i,w_{i+1})>0,\quad
\beta_i(E)=\det(E,w_{i+1}).
\]
Use the smooth threefold flop formula cited above, also in [Xu, Appendix C.5](https://arxiv.org/html/2611.30618v1):
\[
F_{i+1}-F_i=-a_i\beta_i^3,\quad c_{i+1}-c_i=2b_i\beta_i,\qquad
1\le a_i\le b_i^3,\quad b_i\in\mathbb Z_{>0}.
\]
Each \(c_i\) is nonnegative on the entire tail by nonnegativity on the nef cones and the sign of every intervening jump. Each is nonzero, since otherwise the next form would be negative on its own chamber. Thus \(1\le t_i\le B\) on the interior walls for a fixed \(B\).

Normalize the forward limiting ray \(\alpha\) by \(\det(H,\alpha)=1\). It has volume zero by local finiteness on the big locus. In each local frame \((w_i,w_{i+1})\), \(i\ge1\), put
\[
P_i=h_{i+1}/d_i,\quad
z_i=H/P_i=(1,-r_i),\quad r_i=h_i/h_{i+1},\qquad
v_i=(-e_i,1)\ \text{on the ray of }\alpha .
\]
From \(c_{i-1}(z_i)\ge0\) and \(c_{i+1}(v_i)\ge0\),
\[
0<r_i\le \frac{t_i}{t_{i+1}+2b_{i-1}d_i},
\qquad 0<e_i\le\frac{t_{i+1}}{t_i+2b_i d_i}. \tag{7}
\]
In particular \(r_i,e_i\) are bounded, \(r_i e_i\) stays uniformly below one, and
\[
2\sum_{k=0}^{i-1}b_k h_{k+1}\le c_i(H)=P_i(t_i-r_i t_{i+1})\le BP_i . \tag{8}
\]
In particular \(P_i\to\infty\).

**Forward value and exterior test.** For a later nef point \(u\), each crossed wall has \(\beta_h(u)\le0\). The volume is the final cube, so
\[
0\le \operatorname{vol}(u)-F_i(u)
=\sum_h a_h(-\beta_h(u))^3
\le \left(\sum_h b_h(-\beta_h(u))\right)^3
\le (c_i(u)/2)^3 .
\]
Pass to the limit to obtain \(|F_i(v_i)|\le (c_i(v_i)/2)^3=O(1)\).

The dual ray annihilating \(v_i\) and positive on the tail is approximated by test functionals. Indeed, in a fixed frame take an integral ample \(J\) on \(X_i\) and \(f(t)=\operatorname{vol}(v_i+tJ)\). For small \(t>0\) these rays run through the later chambers. The positive function is continuous and tends to zero. Away from the wall parameters its logarithmic derivative \(f'/f\) is unbounded above near zero, since otherwise integrating on compact subintervals, each with finitely many walls, gives a positive lower bound. For a sequence on which \(f'/f\to+\infty\), the ample square \(l\) of \(v_i+tJ\) on the corresponding model satisfies \(l(v_i)/l(J)=3f/f'-t\to0\). Approximate by rational ample classes and rescale. This also permits negative tests arbitrarily close to \(v_i\) on its exterior side.

**A backward gradient bound.** For each \(k\ge0\), write \(w_{k+1}=h_{k+1}\alpha+g_{k+1}H\) with \(g_{k+1}>0\). Then \(\beta_k(\alpha)=-g_{k+1}\). The inequalities \(c_{k+1}(\alpha)\ge0\) and \(c_k(H)\ge0\) give
\[
2b_k g_{k+1}\le c_k(\alpha)\le t_{k+1}/h_{k+1}\le B/h_{k+1}.
\]
Consequently for \(k<i\) and \(l=i,i+1\),
\[
0\le -\beta_k(w_l)=h_lg_{k+1}-h_{k+1}g_l
\le B h_l/(2b_k h_{k+1}).
\]
Polarize the cubic jumps, denoting trilinear evaluation also by \(F_i\). By (8),
\[
\begin{aligned}
|F_i(z_i,z_i,w_l)|
&\le P_i^{-2}\left(|F_0(H,H,w_l)|
+\sum_{k<i} a_k h_{k+1}^2|\beta_k(w_l)|\right)\\
&\le O\left(\frac{h_l}{P_i^2}\right)
\left(1+\sum_{k<i} b_k^2 h_{k+1}\right)\\
&= O\left(d_i\left(1+\max_{k<i} b_k\right)\right). \tag{9}
\end{aligned}
\]
Here \(w_l/h_l\to\alpha\), and \(h_i\le O(h_{i+1})\) by (7). This keeps one factor of the largest preceding first moment. It is important here that \(a_k/b_k\) can be as large as \(b_k^2\).

**Limiting cubic.** Let \(s_i\) be the maximum absolute trilinear coefficient of \(F_i\) in the local frame. By the mean-value estimate between \((0,1)\) and \(v_i\),
\[
F_i(w_{i+1})\le O(1)+O(s_i e_i)
\le O(1)+O(s_i/(b_i d_i)).
\]
By (6), \(\sigma_i=s_i/d_i\to\infty\) and \(b_i=o(\sigma_i)\). Choose indices at which \(\sigma_i\) is a new record. On these indices \(\max_{k<i} b_k=o(\sigma_i)\), since \(b_k\le\varepsilon\sigma_k\le\varepsilon\sigma_i\) after any sufficiently long fixed prefix and the finitely many earlier values become negligible. Hence the bound in (9) is \(o(s_i)\) on the records. Pass to a further subsequence on which \(z_i\to z,\ v_i\to v,\ F_i/s_i\to F_\infty\ne0\). The bounds above give \(F_\infty(v)=0\) and, by (9), \(F_\infty(z,z,-)=0\). The rays are distinct by (7). Hence \(F_\infty=x^2y\) for suitable linear forms positive on the open quadrant, with \(x(z)=y(v)=0\). The sign follows from nonnegativity on the chamber.

**Application of (1).** Use \(A=U_1=10(1,1)\) and \(U_2=10(1,2)\) in each local frame. A forward contracted component \(C_i\) has functional \(m_i\beta_i\) with \(m_i^3\le a_i\), as proved for the formal fan. Thus \(AC_i=O(b_i d_i)=o(s_i)\), \(v_i C_i<0\), and \(M_i=o(s_i)\). For a small fixed \(\delta>0\), use points \(D_i\) tested negatively arbitrarily close to \(\delta v_i\), with \(D_i C_i<1/4\) and \(\|D_i-\delta v_i\|=o(1/s_i)\). The left side of (1) is then at most \(O(\delta)+O(\delta^3)+o(1)\) by the forward value bound, contradicting (1) for sufficiently small fixed \(\delta\) once its other hypotheses are checked.

The limiting test \(A^2(-)\) for this cubic has ratio of \(y\)- to \(x\)-coefficient \(x(A)/(2y(A))\), and \(Av(-)\) has twice this ratio. Tests converging projectively to \(y\) are available from the forward-end argument. Thus \(Av(-)\) is in the interior of the cone spanned by the two limiting tests. As in the rank-two consequence, a sufficiently small fixed \(\theta>0\) makes the mixed positivity and factor-two comparisons hold, with \(\ell_t(E)\ge c s_i\|E\|\) on the test cone for some fixed \(c>0\).

It remains to handle the local lattices. If \(d_i\) stays bounded on a subsequence, the denominators are bounded and we are done. Otherwise pass to \(d_i\to\infty\), so (7) gives \(z=(1,0), v=(0,1)\). Add the fixed initial test \(F_0(H,H,-)\). In the local frames it tends projectively to the covector \((0,1)\), since \(w_l/h_l\to\alpha\), \(F_0(H,H,\alpha)>0\) and \(r_i\to0\). The strict positivity follows from \(H\) ample and \(\alpha\) nonzero pseudoeffective, for instance by bounding its pairings with \(H(H\pm\epsilon L)\) for a basis \(L\) and using Hodge index. The forward tests tend projectively to \((1,0)\). Thus after adding this test the integral functional \(c_i=(t_i,t_{i+1})\), with both entries in \([1,B]\), is strictly positive on \(K_i\setminus\{0\}\) for all large \(i\). On the possibly much larger coordinate lattice a nonzero point of \(K_i\) therefore has Euclidean norm at least \(1/(\sqrt2 B)\). Adding a test only shrinks \(K_i\). The required lattice bound follows since \(M_i=o(s_i)\). This completes the contradiction and the proof.

A putative infinite collection of pairwise nonisomorphic rank-two models must therefore have unbounded primitive wall Chern degrees on each infinite ordered end. The theorem supplies no general bound for those degrees and does not address higher ranks without the criterion's extra inputs.

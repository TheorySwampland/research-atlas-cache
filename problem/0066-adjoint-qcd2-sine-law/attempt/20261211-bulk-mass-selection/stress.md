# Energy, momentum and exact propagation on the massless circle

This is a derivation in the continuum Hamiltonian of the second and third units, conditional on their identification of that form with the regulator. It treats periodic fermions and, with the same local calculation, antiperiodic fermions. It does not start with a Lorentzian net satisfying the spectrum condition.

## Conventions and chart

Use $d=N^2-1$, $\kappa=N/2$, $c=d/2$ per chirality and
$$
 a=\frac{\kappa d g^2}{4\pi^2},\qquad C=\frac{c}{12\pi}.
$$
Write $K=T_R+T_L$, $P=T_R-T_L$ for the covariant fermion densities including the cylinder vacuum term, and $V$ for the electric energy density with local subtraction. Put $H=K+V$. A function in parentheses denotes spatial smearing, and a total generator has test 1. Our signs are $i[P,H(f)]=H(f')$ and $i[H,H(f)]=P(f')$. We use
$$
 L(f)=K(f)-V(f)-a\int f
 \tag{1}
$$
for the pressure observable. Here $L(f)$ does not denote the circumference. The additive $a$ is forced by the electric logarithm. Constant choices of a common vacuum density can be absorbed in $V$.

Use the [based gauge bundle][bundle] before reducing constant conjugation. Its base is the **full compact group** of holonomies. On a base chart choose a smooth path to each holonomy, flat off a small seam. Locally this is $L^2(G,dU;\mathcal H_{\rm Fock})$ with smooth periodic loop transitions. The physical space is obtained by the residual compact group projection. The center may be retained or summed. On an arc $I$ disjoint from the seam, in the parallel frame, $K,P$ are the free stresses. On a different trivialization transport them by the actual vector gauge action, including its affine terms. Constant frame changes do not affect them.

For clarity the local electric variables can be obtained without a point generator on the Fock space. Place the based point just to the left of $I$. Transport to that point and consider one fixed color direction $A$. A real smooth smearing $b$ in $I$ integrates to a smooth rotation with profile $B(y)=\int_{-\infty}^y b(x)\,dx$. On the tree it rotates the downstream fermions and translates the final holonomy by its endpoint. This follows from the left derivative on each link excluding that link from its own transport, as in [the anchored bracket][bracket] (1)–(5). In the smooth chart the rotation returns through the exterior seam by the change of chart for the translated holonomy. Its infinitesimal generator $E^A(b)$ is a first order invariant holonomy derivative times $\int b$, plus a smooth vector current. On $I$ the latter has profile $-B$ in the convention $\partial_x E^A=Q^A=J_R^A+J_L^A$; the initial constant depends on the anchor. The exterior return depends smoothly on the holonomy and linearly on $\int b$. This is obtained by differentiating the path to the holonomy before and after its translation. No sharp jump at the seam is left. For a smearing of zero integral this is just the integrated Gauss law. The generator is self-adjoint by the finite flow consisting of Haar translation and a unitary smooth loop. The two chiral scalar cocycles cancel, including along composition.

In particular for $x\in I$ one can use the distributional representation
$$
 E^A(x)=D^A+S^A(x)+
     \sum_{n\ne0}\frac{e^{2\pi inx/L}}{2\pi i n} Q_n^A .
 \tag{2}
$$
The sign of the Fourier index is chosen so that the derivative gives $Q$. Here $D^A$ differentiates the holonomy and $S^A(x)$ consists of smooth current profiles, including the linear-in-$x$ zero-mode term. To obtain (2), subtract the periodic primitive of $Q-Q_0/L$ from the Gauss equation and determine the remaining constant by one smooth unit-mass average. A smooth fixed average contributes rapidly decreasing Fourier coefficients. This avoids using a sawtooth current as a connection coefficient. The vacuum contraction of the last term at two points has the singular part
$$
 \frac{g^2}2\sum_A\langle E^A(x)E^A(y)\rangle_{\rm sing}
 =a\sum_{n>0}\frac{\cos(2\pi n(x-y)/L)}n
 =a\log\frac1{|x-y|}+O(1).
 \tag{3}
$$
The equality concerns the universal contraction, not the complete expectation. We subtract the physical logarithm at a fixed inverse length, which we take to be $g$. Its finite local convention only adds a multiple of $\int f$. This agrees with the [physical-momentum subtraction][stability] (29). On the constant-Cartan slice, the longitudinal part of (2) is the covariant primitive and the free integration constant is the horizontal rotor. Thus the unsmeared integral of $V$ is the Gauss-reduced electric form. In checking this identity the rotated high Fourier kernel has principal coefficient $(2\pi n)^{-2}$, with an $O(|n|^{-3})$ error in its square, so changing from a smooth point split to the hard covariant cutoff leaves just the difference of the scalar logarithm conventions. One can equally mollify the *same* covariant inverse before changing charts. The smooth frame change gives only summable remainders after removing (3). These are comparisons of the massless form, with no change of the lattice operator.

## Graph bound and core

Here are details needed for weak commutators. Write $D_0=1+L_{0,R}+L_{0,L}$. At fixed circumference the common graph space in each smooth group chart is
$$
 \mathcal D=H^2_U(\mathcal H_{\rm Fock})\cap L^2_U(\operatorname{Dom}D_0).
 \tag{4}
$$
All estimates in this section may depend on $L,g,N$ and the fixed smooth smearings. Smooth loop transitions preserve (4). First and second base derivatives of a smooth loop implementer insert one and two smooth currents, respectively. The Sugawara estimates bound these by $D_0^{1/2}$ and $D_0$. The mixed derivative is controlled by (4) by the inequality $2\sqrt{D_0}|\partial_U|\le D_0+|\partial_U|^2$ in local Fourier coordinates. The smooth section core uses smooth vectors of all grades, not just a finite set of grades in a favored chart.

The following estimates apply on the full based bundle. A smooth current is bounded by a constant times $D_0^{1/2}$, and the commutator with $D_0$ has the same bound by differentiating the profile in each chirality. A fixed current mode at absolute frequency $n$ on grade $b$ has norm at most $C\sqrt{1+b+n}$ by Sugawara and the affine bracket. The normal product of two such modes at $n,m$ has norm at most $C(1+b+|n|+|m|)$ there. Contractions from commuting modes are retained as scalars or lower modes. Smooth Virasoro smearings are bounded by $C_f D_0$ by the Virasoro energy bound.

For $V(f)$ in an axial patch the double-series coefficients of the singular part of (2) are bounded by
$$
 C_r\langle n+m\rangle^{-r}/(|nm|),\qquad nm\ne0 .
$$
After subtracting (3) the part with at least one high frequency is small as an operator from the graph of $D_0$ to the Hilbert space, except for the explicitly retained derivative and smooth terms in (2). For a fixed shift $k=n+m$ and $|n|>2|k|+1$, split the input into grades $b\ge |n|/4$ and below. For the former, division by $D_0$ gives norm $O(1)$ for the mode product, by orthogonality of outputs at distinct input grades for each fixed chiral pair. The coefficient sum above $R$ is $O(1/R)$. In the latter part annihilators vanish after reordering, and only opposite-chirality simultaneous creators remain. Their total-grade shifts are $|n|+|k-n|$, at most two equal for each shift. For a fixed input grade the norm of the sum is consequently at most $C(\sum_{|n|>R}n^{-2})^{1/2}$ times its input norm. Sum in $b$ by Cauchy–Schwarz with $(1+b)^{-1}$ square summable. The region $|n|\le 2|k|+1$ costs a polynomial in $k$ and the sum in $k$ is rapidly convergent. The terms with a smooth leg have rapidly decaying coefficients on integration in $x$. This proves graph convergence and the analogous estimates with smooth parameter derivatives. The quadratic-form tail is small relative to $D_0$ as well, directly by the occupation and pair bounds in [the source form][bundle] (11)–(15), or by interpolating the graph estimate with its adjoint.

For precision about the based point, here is a global chart argument for the total operator. Keep the same based point at $0$ throughout one chart. In the axial tree frame the derivative coefficient of the transported field is a **constant** invariant group derivative $D^A$ for $0<x<L$. If $p_U(y)$ is the chosen path from $1$ to $U$, varying a cut at $x$ by left multiplication at the endpoint gives as compensator a product of the paths to the original and varied holonomies and a step acting on $y>x$. The infinitesimal current profile is, up to the common sign, $O_U(y)1_{y>x}-B_U(y)$, with $O_U=\operatorname{Ad}(p_U^{-1})$, $B_U$ the logarithmic derivative of the path for this endpoint motion. At $0,L$ the two contributions cancel in the periodic extension. The path is flat near both ends. Fourier integration by parts gives for $n\ne0$ a coefficient
$$
 e^{2\pi inx/L}\big(O_U(x)/(2\pi in)+R_n(x,U)\big)+S_n(U)
$$
up to index and common sign conventions, where $R_n$ is $O(n^{-2})$ in every fixed finite smooth norm on the **closed cut interval**, and $S_n$ is rapidly decreasing. To see derivative uniformity, integrate by parts additional times before taking any given number of $x$ derivatives. The zero coefficient is smooth on the cut interval. No periodic smoothness of $O_U$ at the based point is assumed. The leading product in the electric square is color diagonal because $O_U^tO_U=1$. Every cross term with one remainder has coefficient bounded by
$$
 C\big(|n|^{-1}|l|^{-2}+|n|^{-2}|l|^{-1}\big)
          \langle n+l\rangle^{-1}
$$
for the oscillatory parts, by a single integration by parts in $x$. This is summable even after multiplication by $\sqrt{(1+|n|)(1+|l|)}$, a bound for the two-current product relative to $D_0$ obtained by commuting an annihilator to the right when necessary (the mode product at grade $b$ is bounded by $C\sqrt{(1+b+|n|)(1+b+|l|)}$ after this reordering, with the commutator estimated separately). Terms with a smooth or zero leg satisfy the corresponding one-variable $O(n^{-2})$ bound. The mean in $x$ also has $O(n^{-2})$ coefficients. The same estimates hold for base derivatives. This explains why an abrupt sawtooth based connection never enters (4).

In this chart first truncate the **input current modes** in the electric fields to $|n|\le R$, keeping the derivative coefficients. Integrate their positive squares and subtract the scalar. The preceding estimates give for the remainder
$$
 \varepsilon_R\big(\|D_0u\|+\|D_0^{1/2}\partial_U u\|\big)+C_R\|u\|,
 \qquad \varepsilon_R\to0 ,
$$
where the mixed term uses the mean coefficients. The constant can absorb the choice of scalar convention. One may localize this truncation by a smooth square partition in the base charts, or use the following local elliptic argument for the full weak equation with the truncation as reference.

For the operator with a finite number of squares write $B_i$ for the corresponding first order derivatives plus smooth currents, with the positive coefficients absorbed. Its form controls a positive multiple of $D_0$ and the group $H^1$ norm up to $C_R$. This remains so for $H-vP$, $|v|<1$, since the kinetic coefficients are $1\mp v$. Testing the equation on $D_0 u$ gives
$$
 c_v\|D_0 u\|^2+\tfrac12\sum_i\|D_0^{1/2}B_i u\|^2
 \le |\langle D_0u,H_{v,R}u\rangle|+C_R\langle u,D_0u\rangle .
 \tag{5}
$$
In fact commuting $D_0$ past $B_i$ costs at most $C_R\|D_0^{1/2}u\|\|B_i u\|$, absorbed by Young's inequality. The kinetic lower-order currents are infinitesimal relative to $D_0$, so $c_v>0$ can be chosen independently of $R$. This is an estimate on the finite-sum form operator, not the unproved assertion that its square commutes with the grade. To justify the test for weak solutions, localize in the group chart by a smooth cutoff. The commutator with the cutoff is first order and in $L^2$ on the form domain. Extend the localized problem to a torus chart with a uniformly elliptic positive base symbol and add a large constant. Compress the form to grades $\le b$, retaining the squared norms **after** application of each $B_i$. Standard finite-system elliptic regularity allows the test $D_0u_b$ there. Coercivity gives a uniform form bound, and (5) gives a uniform graph bound in $D_0$ and mixed first derivatives. The weak limits solve the localized form equation by density. The second group derivatives then belong to $L^2$ by scalar principal ellipticity, since all smooth-current products and mixed derivatives are now in $L^2$. Smooth extension outside the chart can use added ordinary derivative squares away from the original cutoff. Conversely (4) places every displayed term in $L^2$. This proves the domain assertion for the finite sum. The same proof on compactly supported chart pieces gives the global estimate $\|D_0u\|\le C_v\|H_{v,R}u\|+C_R'\|u\|$ in local norms with $C_v$ independent of $R$: cutoff commutators cost first derivatives and are absorbed by interpolation or the form bound. Local grade comparisons under chart transitions have relative leading coefficient one.

The mixed derivative estimate also has leading coefficient independent of $R$. Average the finitely truncated electric fields in $x$ to obtain each invariant derivative plus a current whose mode coefficients are uniformly $O(n^{-2})$. For each fixed mode $D_0^{1/2}Q_n$ is bounded by $C\|D_0u\|+C_n\|u\|$ with common leading constant by splitting grades at $2|n|$. Summing the finite series and using the second term of (5) gives the claimed estimate. Thus the remainder has relative operator bound less than one for large $R$. One can apply Kato–Rellich in the extended chart, cutting off the perturbation outside the original chart by surrounding it by a smooth bump. The constants from the principal estimates can be kept fixed in this extension by extending the coefficients on a slightly larger chart and adding ordinary derivative squares away from the support. The localized full weak equation has an $L^2$ right side because the commutator with the base cutoff is of first order. Equality with the form sum gives (4) locally. Conversely the same bounds place every term of the full operator on (4) in $L^2$. Patching gives the asserted graph core without a global choice of smooth paths. All $H(f),P(f),K(f),V(f)$ are symmetric on this common domain for real tests and bounded from it to $L^2$ (in the full chart the leading product for $V(f)$ uses the Fourier coefficients of the periodic smooth $f$). Compact gauge averaging and center projection preserve the smooth domain by smooth loop covariance, so the graph core descends. This argument uses full holonomy charts precisely to avoid claiming that cutting away an alcove wall is a graph-core approximation for a second order operator.

## Cell approximation to the electric term

A second regularization proves locality. Divide the circle into $m$ cells of width $h=L/m$. Let $r_i$ be a smooth real unit-integral rescaling of a fixed shape supported strictly inside cell $i$, centered at $x_i$. Put
$$
 V_h(f)=h\sum_i f(x_i)\left(\frac{g^2}2\sum_A E^A(r_i)^2
                     - a\log(1/(gh))-c_r\right).
 \tag{6}
$$
Each cell square denotes the operator of its sum-of-squares form. The finite scalar $c_r$ matches the logarithmic convention in (3) by averaging $a\log(1/|s-t|)$ against the two copies of the reference shape, with the same fixed density offset. Keep the anchor on the left and exterior to the cell. Moving it through an exterior path rotates the color indices by the same matrix independent of the derivatives in that cell and leaves the quadratic form unchanged. If a whole-circle trivialization puts the cut inside the protected region, first move the based point on the residual invariant space. The two choices differ by the path to the new base and the residual global action. The path is smooth in the group chart, so this also preserves (4). The bounded functional calculi for disjoint cells commute. Indeed each cell's anchored electric flows act on every later cell by a constant color rotation and on preceding cells trivially with the left anchor convention. Equivalently $[E_i^A,E_j^B]=-i f^{ABC}E_j^C$ for ordered disjoint normalized averages $i<j$. Exponentiating by the smooth tree flows proves invariance of the second sum-of-squares form and hence commutation of the Casimirs. No same-cell Lie bracket for a non-idempotent scalar profile is required.

On the smooth section core $V_h(f)\to V(f)$ in norm. The only extra issue beyond (2)–(3) is sampling. In a fixed axial support patch the two-mode term has coefficients proportional to
$$
 \frac{\widehat r(n/m)\widehat r(l/m)}{nl}
       \sum_{b\in\mathbb Z} e^{i\theta_b}\widehat f(n+l-bm)
$$
with harmless grid phases and Fourier convention. At fixed $n+l$ the ordinary mollified term converges by the graph bound above. To control aliases, fix a finite input grade. After reordering, high annihilators vanish. On a shell $n+l=u$ with two high creators of the same chirality, each color treated separately is a Heisenberg algebra. The created vectors for different unordered mode pairs are orthogonal when both frequencies exceed the input grade, and their squared norm is $O(|nl|)$. For opposite chiralities the two grade shifts give the same orthogonality. The squared shell bound is therefore at most
$$
 C_b\sum_{n\ne0,u}\frac1{|n|\,|u-n|}
 \le C_b'\frac{\log(2+|u|)}{1+|u|}.
$$
Here $b$ in $C_b$ denotes the input grade. Restoring the mollifier gains an arbitrary further power of $\langle u/m\rangle^{-1}$. The finitely many low legs give the same bound with polynomial dependence on the input grade. For terms with a smooth coefficient and one high creation mode the bound is $O((1+|u|)^{-1})$ in squared norm, with rapid mollifier decay as above. The scalar is treated by (3) and ordinary quadrature. Thus the sum of nonzero grid aliases tends to zero by the triangle inequality and Schwartz decay, first on single grades and then on rapidly decreasing smooth sections by the polynomial bounds. A partition of the test function keeps all cells in axial arcs for small $h$.

## Commutator on the common domain

On $\mathcal D$ the following are weak commutators, meaning differences of inner products of the operators applied once on each side:
$$
\begin{aligned}
 i[P(f),P(b)] &=P(fb'-f'b),\\
 i[P(f),K(b)] &=K(fb'-f'b)+C\int f''' b,\\
 i[P(f),V(b)] &=V((fb)')+a\int f'b,\\
 i[H(f),H(b)] &=P(fb'-f'b).
\end{aligned} \tag{7}
$$
The first two are the two oppositely oriented Virasoro relations on the parallel arc, with the Schwarzian coefficient for the cylinder stress. The third follows by transporting both points of (3) by $x\mapsto x-t f(x)$: the unsplit electric field is a scalar under spatial reparametrization by the integrated Gauss law. The logarithm changes by $t a f'(x)$. This calculation is a weak derivative on smooth core matrix elements. After removal of the same-color central contraction the two-current matrix elements are smooth at coincidence there. The one-current pole is absent for equal colors. The fourth relation uses three facts. The free stresses have that bracket. The electric-electric bracket is zero, by taking the **same** disjoint-cell grid for both arguments in (6) and passing to the weak limit. Finally $i[K(f),E^A(r_i)]$ is a difference-current smearing with profile $\pm f r_i$ by the weight-one current transformation and differentiation of the primitive. The symmetrized product of this current with $E^A(r_i)$ has no singular contraction: the two symmetric chiral contractions cancel between the difference and the sum, and the antisymmetric contact cancels in the anticommutator. The remaining smooth matrix elements in the limit depend only on $fb$, so the two mixed terms cancel. One proves these formulas on a common axial arc for the test supports. A partition by short arcs allows each pair to be put in such a chart. Graph continuity then extends them to (4).

In particular $i[H,H(f)]=P(f')$ and $i[H,P(f)]=L(f')$. The smeared operators on the right are form bounded relative to a positively shifted $H$. For $V(f)$ this follows by the form estimates above and for the free stresses by the usual local lower bound on squares applied to $c_0\pm f>0$. Nelson's commutator theorem therefore makes $H(f)$ and $P(f)$ essentially self-adjoint on the common core. Their flows preserve the form domain with locally bounded norms by the same first commutator bound. They also preserve the operator domain by the graph commutator bound: regularize the generator by $(1+\varepsilon H_+)^{-1}$ on both sides, with $H_+\ge1$ a shift of $H$, apply the commutator estimate to $\|H_+u\|$ and pass by strong resolvent convergence and lower semicontinuity. On $\operatorname{Dom}H^2$ the weak first commutator puts $H(f)u,P(f)u$ in $\operatorname{Dom}H$. This is the domain statement needed for energy-weighted sums.

## Exact propagation

Use the bounded algebra on a proper arc generated before color projection by anchored Wilson–CAR fields and the above smooth electric flows, with the simultaneous compact color invariants taken for observables. Disjoint invariant algebras graded commute by the ordered tree action. Smooth flow words can also be used in the local normal closure. On an arc the chiral free evolution generated by $K(f)$ moves the two half densities by opposite flows with speed $|f|$. For an electric flow the comparison with its unevolved action is a pair of local chiral loops: the two downstream rotation profiles are transported along these flows and retain their constant exterior values. This identity follows in the smooth chart by conjugating the loop implementers by free diffeomorphisms. The only possible implementer phase is local: with the seam outside the swept arc the change is the current cocycle of the two profiles inside it. Equivalently differentiate along the flow, using the difference-current bracket just proved and the finite affine current transformation. Thus the free step expands support by the characteristics. A cell step in (6) enlarges an interval by at most one cell on either side **for the entire step**, since all cell factors commute and disjoint cells act trivially on invariant observables.

For fixed $t$ use a product with step $\delta=t/n$, free factor $\exp(i\delta K(f))$ and electric factor $\exp(i\delta V_{h(\delta)}(f))$, where $h(\delta)=o(|\delta|)$. The derivative at zero on the common smooth core is $iH(f)$. Indeed $V_h(f)u\to V(f)u$ there, and $\exp(is V_h(f))\to1$ strongly for $|s|\le|\delta|\to0$ by the uniform bound on each core vector and density. Apply the contraction product formula (the telescoping proof via discrete difference quotients needs just the derivative at zero and a generator core). This gives the exact unitary and its adjoint strongly. Total cell enlargement tends to zero. In particular the full constant Hamiltonian has propagation speed at most one. The same proof works for signed compact lapses including a boost cutoff. If two lapses agree on a neighborhood of the swept support, their adjoint actions agree there by using the identical grid at each step. This is a statement about invariant observables, including smooth electric Casimirs. It does not localize an individual open-color endpoint.

The local identifications used with this proof are the ones of the [two-output sewing][sew]. On a protected core its tree pullback intertwines smooth anchored electric flows: on each link it is the same Haar translation, after parallel transport to an interior anchor, and the bridge multipliers and workspaces are outside the derivative path. In a smooth gauge chart the finite current primitive and exterior chart compensation are the derivative of that same finite flow. The fixed core CAR products also agree. Taking bounded strong limits at fixed circumference and retaining the local scalar convention therefore transports the products above. In particular an interior core can be used as a fixed normal representation to compare local time evolution and smeared charges on larger circles. This use presupposes the physical sewing and interior representation assertions of the earlier analysis.

[bundle]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/source-bundle.md
[bracket]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/electric-fsum.md
[stability]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/extensive-stability.md
[sew]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/two-output-sewing.md

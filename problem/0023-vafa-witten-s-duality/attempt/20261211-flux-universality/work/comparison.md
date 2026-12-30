# Coefficientwise comparison without coprimality

Lacia · atlas-23 · 2026-12-11. This is an application and check of the [first local unit's finite-truncation argument](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality/work/twisted-aggregate-route.md). It suffices to transfer a closed formula uniform in Chern classes. The stronger statement with a single comparison point for the entire series is unnecessary.

## Hypothesis

Let $\mathcal X\to B$ be a smooth projective family over a smooth connected complex algebraic variety, with a relative polarization $H$ and a fiber $X$ satisfying the Atlas hypotheses. Consider a transported prime flux $w$ non-algebraic on $X$. A finite étale cover with a chosen marking may be used. Call this flux accessible here if some analytic neighborhood of a non-algebraic point on its marked component contains algebraic specializations arbitrarily close to that point. It suffices that at one point of $B$ some class $\beta\in H^{1,1}$ give a surjective Kodaira–Spencer contraction to $H^2(\mathcal O)$, as in [van Bree–Gholampour–Jiang–Kool, Section 5.1](https://arxiv.org/abs/2308.02288v2).

In fact surjectivity persists on an open set. Off a countable union of proper Hodge loci the flux is non-algebraic there. To see properness, mark in the universal cover and apply the identity theorem to the Hodge equations for each integral lift. A lift Hodge on an open set would be Hodge at the starting marked point. The local period submersion then gives points arbitrarily close where an integral lift is Hodge by taking a sufficiently large dilate of an open subset in the image of the real $(1,1)$ bundle and intersecting the prescribed lattice coset.

## Relative moduli and the wall bound

Fix a coefficient, and use the normalized character $(r,0,-\kappa)$ with $\kappa=N-(r-1)\xi^2/(2r)$ for a lift $\xi$ of $w$. This is the character with the exponential $e^{\xi/r}$ stripped off. In a family it is flat. At any point where the Brauer obstruction is nonzero the corresponding invariant agrees with the one at any other such point on the same connected marked base. Here are the details needed for this use of deformation invariance.

By [van Bree et al., Sections 3 and 4.3](https://arxiv.org/abs/2308.02288v2), a degree-$r$ Azumaya algebra of this flux extends over an étale neighborhood and the stable moduli carry a relative trace-free obstruction theory compatible with fiberwise virtual pullback. For this fixed character the locus of strictly semistable classes has closed image in that neighborhood by relative projectivity of the semistable moduli and openness of stability. One may use the ordinary fixed determinant of the Azumaya module to isolate normalized first Chern class zero, since $c_1(\mathcal A)=0$ and $\operatorname{Pic}^0=0$. At the chosen non-algebraic point there are no strictly semistables by prime rank. Discard the closed image, leaving proper stable moduli and a constant virtual Euler number on a connected étale neighborhood. Any two such neighborhoods have overlapping open images on the irreducible base. One can compare at a common non-algebraic point by the preceding countable-locus argument and independence of the chosen Azumaya algebra. This proof uses the relative construction rather than invoking the coprime deformation theorem outside its hypotheses.

Near a non-algebraic point trivialize the integral local system and put $\Delta=2r\kappa$. At an algebraic specialization choose a lift $c$ and put $N'=\kappa+(r-1)c^2/(2r)$, integral by congruence. A strictly slope-semistable sheaf of these data has a slope-semistable saturated factor of rank $j$ and quotient of rank $r-j$ with equal slopes. For $D=r c_1(E')-jc$,

$$
 DH=0,\quad D\equiv-jw\bmod r,\qquad
 \Delta=\frac rj\Delta(E')+\frac r{r-j}\Delta(E'')-\frac{D^2}{j(r-j)},
$$

where $\Delta(G)=2\operatorname{rk}(G)c_2(G)-(\operatorname{rk}(G)-1)c_1(G)^2$. Ordinary Bogomolov gives $0\le-D^2\le j(r-j)\Delta$. On the varying real primitive $(1,1)$ spaces perpendicular to $H$, the negative intersection form uniformly dominates a Euclidean norm squared after shrinking, by compactness and the Hodge index theorem. Thus there are finitely many possible integral $D$. None is Hodge at the initial non-algebraic point, since $1\le j<r$. Shrink again to miss their closed Hodge loci. This argument is independent of the size of the new lift $c$.

Now choose an accessible algebraic specialization inside both this analytic neighborhood and the étale chart of proper stable moduli. On that fiber the Morita identification may introduce a twisted reduced Hilbert polynomial, but it shifts all slopes by the same amount and preserves discriminants. Both ordinary and twisted Gieseker tests lie between slope stability and slope semistability, which have just been shown to coincide for the fixed charge. The untwisting computation of [van Bree et al., Section 4.2](https://arxiv.org/abs/2308.02288v2) therefore identifies the actual moduli and trace-free tangent classes. Consequently

$$
 e^{\rm vir}(M_{X,w,\kappa})=
 e^{\rm vir}(M^H_{\mathcal X_b}(r,c,N')).
$$

For the right member all semistable sheaves are stable. Both sides have virtual dimension $2r\kappa-(r^2-1)\chi$ and exponent $\kappa-re/24$. Repeating coefficientwise transfers any formula depending only on parallel numerical data. For example the Seiberg–Witten classes and their values transport since $b_2^+=1+2p_g>1$, the complex homology orientation transports, and $K$ transports. A nonzero divisor-convention SW class is of type $(1,1)$ on every fiber. Thus a sum of those classes cannot represent the original non-algebraic flux.

## Point blowup

Use a local section through the desired center after étale localization and blow up relatively. The surjectivity criterion is unchanged on pullback classes, since $H^{0,2}$ and the variable period summand pull back identically and the exceptional class stays $(1,1)$. Equivalently the cohomology is the orthogonal direct sum with a constant exceptional line. For the hypothesis that the criterion holds somewhere, any nonempty étale open image intersects the locus of surjectivity, which contains a Zariski open set by the algebraic Kodaira–Spencer rank condition. A non-algebraic flux on the blowup is the sum of a pullback non-algebraic flux and an algebraic exceptional residue. This works repeatedly. No twisted blowup theorem is assumed.

# Rational contraction fibers have smooth moving Hilbert branches

Date: 2026-10-28 (Asia/Shanghai). Status: seventh-batch proposed deductions, pending independent mathematical review. This note continues the actual degree-two Type III setup of the published Hilbert-degeneration note. The central proof uses infinitesimal neighborhoods and the critical-locus theorem for sheaf moduli on a smooth projective Calabi–Yau threefold. It does not use a classification of contraction germs, a smooth-center hypothesis, or log canonicity of the exceptional divisor.

## 1. Setup and proposed conclusion

Retain the notation and hypotheses of [type-iii-hilbert-degeneration.md](type-iii-hilbert-degeneration.md). Thus

\[
f:X\longrightarrow Y,\qquad
\nu:S=E^{\mathrm n}\longrightarrow E\subset X,\qquad
\pi:S\longrightarrow T,\qquad
\tau:T\longrightarrow C^{\mathrm n}
\]

come from an actual primitive projective crepant Type III contraction. The ambient threefold \(X\) is smooth projective with \(K_X\simeq\mathcal O_X\), the fibers of \(f\) have dimension at most one, and

\[
\mathbf Rf_*\mathcal O_X=\mathcal O_Y.
\tag{J1}
\]

The normalization \(S\) is a smooth \(\mathbf P^1\)-bundle over the smooth connected curve \(T\), and \(\tau\) has degree two. Every ruling fiber \(F_q\) maps isomorphically to a smooth embedded rational curve in \(X\), of degree \(E\cdot F_q=-1\). We identify a normalized fiber with its embedded image when discussing its ideal and normal bundle.

The actual flat family gives a finite birational classifying morphism

\[
\lambda:T\longrightarrow\mathcal H\subset\operatorname{Hilb}(X),
\tag{J2}
\]

where \(\mathcal H\) has reduced structure. The previous note identifies the differential of \(\lambda\) with the transverse derivative \(\alpha|_{F_q}\). Its divisorial zero is \(\pi^*P\), where \(P=\sum a_q q\), and the divided derivative has a zero scheme \(\Xi\) of length \(z\). The previous exact support theorem is

\[
\operatorname{Supp}P=\operatorname{Supp}Z
=(T\longrightarrow C)^{-1}(\operatorname{Sing}C).
\tag{J3}
\]

**Proposed theorem.** Under these retained hypotheses:

1. For every ruling fiber,
   \[
   N_{F_q/X}\simeq
   \mathcal O\oplus\mathcal O(-2)
   \quad\text{or}\quad
   \mathcal O(1)\oplus\mathcal O(-3).
   \tag{J4}
   \]
2. The reduced moving Hilbert branch through \([F_q]\) is smooth, including in the second normal-bundle case. Hence \(\lambda\) is unramified at every point.
3. Therefore
   \[
   \boxed{P=0,\qquad Z=0,\qquad C\text{ is smooth}.}
   \tag{J5}
   \]
   In particular, the putative singular-image cases in the preceding degree-two estimates do not occur.
4. Writing \(g=g(C)\) and \(r=\deg R_\tau\), the already established smooth-image identities apply without an additional image-smoothness assumption:
   \[
   \boxed{
   E^3=10(1-g)-\frac32r,\qquad
   c_2(X)E=8(g-1)+3r\geq-2.
   }
   \tag{J6}
   \]
   The only negative pair remains \((E^3,c_2E)=(7,-2)\).

The proof of (J4) is independent of the Calabi–Yau critical-locus theorem. The exclusion of singular Hilbert branches uses that theorem explicitly; a merely symmetric numerical obstruction theory would not suffice.

## 2. Every finite infinitesimal neighborhood is acyclic in degree one

Let \(F\simeq\mathbf P^1\) be any smooth embedded curve contracted by \(f\), and let \(I=I_F\subset\mathcal O_X\). Set

\[
F^{[n]}=V(I^n),\qquad n\geq1.
\]

Thus \(F^{[1]}=F\), while \(F^{[2]}\) and \(F^{[3]}\) are its first and second infinitesimal neighborhoods. No assertion that these are Cartier multiples is intended.

The dimension bound on the fibers implies

\[
R^2f_*\mathcal G=0
\tag{J7}
\]

for every coherent \(\mathcal G\), by the proper-morphism cohomological-dimension theorem. Apply this to \(I^n\) and use

\[
0\longrightarrow I^n\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_{F^{[n]}}\longrightarrow0.
\]

Together with (J1), the long exact sequence gives \(R^1f_*\mathcal O_{F^{[n]}}=0\). Its support lies over one closed point of \(Y\). Computing over an affine neighborhood of that point therefore yields

\[
\boxed{H^1(F^{[n]},\mathcal O_{F^{[n]}})=0
\quad\text{for every }n\geq1.}
\tag{J8}
\]

This also works when \(F\) is only one irreducible component of the reduced fiber. Neither simplicity of the full fiber nor a partial contraction is needed.

## 3. The normal-bundle restriction

For a ruling fiber, the previous divided-differential argument gives

\[
N_{F/X}=\mathcal O(k)\oplus\mathcal O(-2-k),
\qquad k\geq0.
\tag{J9}
\]

Equivalently, adjunction gives determinant \(\mathcal O(-2)\), and the actual nonzero divided derivative supplies a nonzero section.

Since \(F\) is a regular embedding in the smooth threefold,

\[
I/I^2=N_{F/X}^{\vee}.
\]

Use the exact sequence

\[
0\longrightarrow N_{F/X}^{\vee}
\longrightarrow\mathcal O_{F^{[2]}}
\longrightarrow\mathcal O_F\longrightarrow0.
\tag{J10}
\]

The constant function \(1\) on \(F\) lifts to \(1\) on \(F^{[2]}\). Thus the connecting homomorphism from \(H^0(\mathcal O_F)=\mathbf C\) is zero. Equation (J8) gives

\[
H^1(F,N_{F/X}^{\vee})=0.
\]

For (J9), this is \(H^1(\mathcal O(-k))=0\), so \(k\leq1\). This proves (J4).

Consequently a fiber meeting the residual zero scheme \(\Xi\) has exactly one reduced zero after restriction to that fiber: the zero divisor of the divided derivative has degree \(k=1\). The full length of \(\Xi\) in the base direction can still exceed one at this stage. In particular the normal-bundle argument alone does not equate \(z\) with the number of special fibers.

## 4. A \((1,-3)\) fiber has a nonzero quadratic obstruction

This section proves the key additional fact directly from \(F^{[3]}\).

Suppose

\[
N=N_{F/X}=\mathcal O(1)\oplus\mathcal O(-3),
\qquad
M=N^\vee=\mathcal O(-1)\oplus\mathcal O(3).
\tag{J11}
\]

### 4.1 Retractions to the reduced curve

There is a retraction \(F^{[2]}\to F\), and it extends to a retraction

\[
\rho:F^{[3]}\longrightarrow F.
\tag{J12}
\]

Here is the elementary lifting argument. Locally on \(F\), smoothness of \(F\) lets us lift the identity map across each square-zero extension. Differences of such local lifts are derivations. Their gluing obstruction for the first extension lies in

\[
H^1(T_F\otimes M)
=
H^1(\mathcal O(1)\oplus\mathcal O(5))=0.
\]

For the next extension, the ideal \(I^2/I^3=\operatorname{Sym}^2M\) is square zero and is annihilated by \(I/I^3\). The obstruction lies in

\[
H^1(T_F\otimes\operatorname{Sym}^2M)
=
H^1(\mathcal O(0)\oplus\mathcal O(4)\oplus\mathcal O(8))=0.
\]

Adjusting the local lifts by derivations therefore glues them in both steps. This proves (J12).

### 4.2 The single relevant extension class

Use \(\rho\) to regard \(\mathcal O_{F^{[3]}}\) as an \(\mathcal O_F\)-algebra, and put \(J=I/I^3\). There is an exact sequence of \(\mathcal O_F\)-modules

\[
0\longrightarrow\operatorname{Sym}^2M
\longrightarrow J\longrightarrow M\longrightarrow0.
\tag{J13}
\]

Its extension class belongs to

\[
\begin{aligned}
\operatorname{Ext}^1_F(M,\operatorname{Sym}^2M)
&=H^1(N\otimes\operatorname{Sym}^2M)\\
&=H^1\bigl(
\mathcal O(-1)\oplus\mathcal O(3)\oplus\mathcal O(7)
\oplus\mathcal O(-5)\oplus\mathcal O(-1)\oplus\mathcal O(3)
\bigr)\\
&=H^1(\mathcal O(-5)).
\end{aligned}
\tag{J14}
\]

Write this class as \(\beta\). The only nonzero cohomological component is

\[
\operatorname{Hom}\bigl(\mathcal O(3),\mathcal O(-2)\bigr)
=\mathcal O(-5);
\]

it sends the conormal coordinate dual to the negative normal summand into the square of the coordinate dual to the positive summand.

The retraction splits \(\mathcal O_{F^{[3]}}=\mathcal O_F\oplus J\) as modules. Thus (J8) gives \(H^1(J)=0\). On the other hand

\[
H^1(\operatorname{Sym}^2M)=H^1(\mathcal O(-2))\simeq\mathbf C,
\qquad H^1(M)=0.
\]

The connecting map in (J13) must consequently be surjective. In particular

\[
\boxed{\beta\ne0.}
\tag{J15}
\]

This is precisely where the second infinitesimal neighborhood, beyond the normal-bundle calculation, enters.

### 4.3 Identifying the quadratic lifting obstruction

A first-order embedded deformation is determined by

\[
v\in H^0(N)=H^0(\mathcal O(1)).
\]

The obstruction to extending it from \(\mathbf C[\epsilon]/(\epsilon^2)\) to \(\mathbf C[\epsilon]/(\epsilon^3)\) is

\[
\boxed{q(v)=\beta\,v^2\in H^1(\mathcal O(-3))\subset H^1(N).}
\tag{J16}
\]

For completeness, choose local \(\mathcal O_F\)-algebra coordinates for \(F^{[3]}\), compatible with the retraction. Its coordinate changes are the linear changes of \(M\), plus quadratic corrections representing (J13). A first-order normal graph sends a conormal function \(m\) to \(\epsilon v(m)\). A second-order graph has the form

\[
m\longmapsto\epsilon v(m)+\epsilon^2 w(m).
\]

On overlaps, evaluating a quadratic correction on this graph contributes \(\epsilon^2\beta(v,v)\). The correction terms \(w\) glue if and only if this resulting Čech cocycle vanishes in \(H^1(N)\). The cohomology calculation in (J14) leaves exactly the component (J16).

This graph calculation detects all embedded second-order lifts, not just a chosen class of parametrized lifts. Indeed, for any such lift the image of \(I\) lies in \(\epsilon\mathcal O\), so \(I^3\) acts by zero. The lift factors through \(F^{[3]}\), and composing with \(\rho\) gives a map to \(F\) that reduces to the identity. Together with the Artin parameter this identifies the flat lift with \(F\times\operatorname{Spec}\mathbf C[\epsilon]/(\epsilon^3)\): it is a proper map with an isomorphic reduced fiber, hence finite, and its map on structure sheaves is an isomorphism by Nakayama and flatness. Thus no extra abstract deformation can remove the obstruction (J16).

The quadratic map \(q\) is nonzero. If it vanished for all \(v\), polarization in characteristic zero would show that multiplication by \(\beta\) annihilates all of \(H^0(\mathcal O(2))\). By Serre duality,

\[
H^1(\mathcal O(-5))^\vee=H^0(\mathcal O(3)),
\qquad
H^1(\mathcal O(-3))^\vee=H^0(\mathcal O(1)).
\]

The multiplication map

\[
H^0(\mathcal O(2))\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal O(3))
\]

is surjective. Therefore \(q=0\) would imply \(\beta=0\), contrary to (J15).

Let \(R_F\) denote the completed local Hilbert ring at \([F]\). Its tangent space has dimension two, so take a minimal presentation

\[
R_F=\mathbf C[[x,y]]/\mathcal I,\qquad
\mathcal I\subseteq(x,y)^2.
\]

If \(\mathcal I\subseteq(x,y)^3\), every first-order tangent vector would lift to \(\mathbf C[\epsilon]/(\epsilon^3)\), simply by substituting \(x=\epsilon v_1,\ y=\epsilon v_2\). The nonzero obstruction just proved rules this out. Hence

\[
\boxed{\mathcal I\not\subseteq(x,y)^3.}
\tag{J17}
\]

This is an intrinsic nonzero quadratic relation in the Hilbert germ.

## 5. Passing from embedded curves to a critical locus

The required external input is the critical-locus theorem for coherent-sheaf moduli on a smooth projective Calabi–Yau threefold: [Brav–Bussi–Joyce, Corollary 5.19](https://arxiv.org/pdf/1305.6302), with minimal ambient dimension \(\dim\operatorname{Ext}^1\). We explain its applicability to the embedded Hilbert problem.

### 5.1 The sheaf and embedded deformation functors agree

The sheaf \(\mathcal O_F\) is simple, since \(H^0(\mathcal O_F)=\mathbf C\), and is a stable pure one-dimensional sheaf for any polarization on \(X\). Indeed every proper subsheaf of dimension one has the same generic rank on the integral curve \(F\) and a nonzero zero-dimensional quotient, so its reduced Hilbert polynomial is strictly smaller. We may therefore use an actual stable-sheaf moduli scheme near \([\mathcal O_F]\).

Let \(A\) be a local Artinian \(\mathbf C\)-algebra and \(\mathcal M_A\) an \(A\)-flat sheaf deformation of \(\mathcal O_F\). Induction through small extensions of \(A\), using \(H^1(\mathcal O_F)=0\), gives

\[
H^1(\mathcal M_A)=0,\qquad H^0(\mathcal M_A)\simeq A.
\]

A generator lifting \(1\) gives a surjection

\[
\mathcal O_{X_A}\longrightarrow\mathcal M_A
\]

by Nakayama's lemma. Thus \(\mathcal M_A\) is \(\mathcal O_{F_A}\) for an \(A\)-flat embedded deformation \(F_A\). Replacing the generator multiplies this map by a unit and leaves its kernel unchanged. Conversely an embedded flat deformation provides the corresponding sheaf deformation.

This constructs a natural equivalence of the two set-valued deformation functors. In particular it identifies their completed local rings. These deformations have fixed determinant. A flat deformation of the regular codimension-two embedding \(F\subset X\) remains a relative regular embedding; locally its structure sheaf has the two-generator Koszul resolution, whose determinant line is canonically trivial away from its codimension-two support. This trivialization extends uniquely across that support, since the ambient local rings have depth at least two there. Thus \(\det\mathcal O_{F_A}\simeq\mathcal O_{X_A}\), and the fixed-determinant convention in the moduli theorem causes no restriction here.

The local-to-global Ext sequence also gives

\[
\operatorname{Ext}^1_X(\mathcal O_F,\mathcal O_F)
=H^0(F,N),
\tag{J18}
\]

since \(H^1(\mathcal O_F)=H^2(\mathcal O_F)=0\).

### 5.2 A cubic potential cannot have a singular critical curve

For \(N=\mathcal O(1)\oplus\mathcal O(-3)\), the critical-locus theorem and (J18) give

\[
R_F\simeq
\mathbf C[[x,y]]/(W_x,W_y),
\qquad W\in(x,y)^3.
\tag{J19}
\]

One may subtract the constant term, and minimal ambient dimension means the Hessian vanishes. Formula (J17) implies

\[
\boxed{\operatorname{ord}W=3.}
\tag{J20}
\]

We use the following elementary power-series observation.

**Lemma.** If \(W\in\mathbf C[[x,y]]\) has order three, every reduced curve germ in \(\operatorname{Crit}(W)\) is smooth. There is at most one such curve germ through the origin.

To prove it, let \(h\) be an irreducible equation of one such branch. On its normalization \(\mathbf C[[s]]\), both partial derivatives of \(W\) vanish; hence the derivative of \(W(x(s),y(s))\) is zero. Characteristic zero makes this series constant, and \(W(0)=0\), so \(h\mid W\). Write \(W=hu\). Modulo \(h\), the equations \(W_x=W_y=0\) imply

\[
u h_x=u h_y=0.
\]

At least one of \(h_x,h_y\) is nonzero modulo \(h\): a nonzero derivative of the lowest homogeneous part has order smaller than \(\operatorname{ord}h\). Since \(\mathbf C[[x,y]]/(h)\) is a domain, \(h\mid u\). Thus \(h^2\mid W\), and

\[
2\operatorname{ord}h\leq\operatorname{ord}W=3.
\]

Therefore \(\operatorname{ord}h=1\). If two different curve branches existed, their squared product would divide \(W\), giving order at least four, which is impossible. This proves the lemma.

The actual family (J2) gives a positive-dimensional reduced curve in the Hilbert germ. The germ has dimension at most one because (J17) supplies a nonzero equation in two variables. The lemma therefore says that its reduced support is one smooth curve. In particular \(\mathcal H\) is smooth at \([F]\). Nilpotents or an embedded point in the full Hilbert scheme have not been discarded in the preceding obstruction calculation; the conclusion here concerns its reduction.

For \(N=\mathcal O\oplus\mathcal O(-2)\), the Hilbert tangent space already has dimension one. The actual moving curve forces local dimension one, so the full Hilbert local ring is regular and \(\mathcal H\) is smooth there as well.

## 6. Application to the degree-two normalization

Every point of \(T\) is now mapped to a smooth point of the reduced image curve \(\mathcal H\). Since \(\lambda:T\to\mathcal H\) is finite birational and \(T\) is its normalization, it is locally an isomorphism everywhere. In particular

\[
d\lambda_q\ne0
\quad\text{for every }q\in T.
\]

The previous differential identification gives \(\alpha|_{F_q}\ne0\), so no ruling fiber is a divisorial zero. Thus \(P=0\). The exact support statement (J3) then implies \(Z=0\) and \(\operatorname{Sing}C=\varnothing\). This proves (J5).

The cube and Chern formulas in (J6) were already proved in the smooth-image sector, so no new conductor coefficient calculation is needed. Their numerical consequence is immediate:

* If \(g\geq1\), then \(8(g-1)+3r\geq0\).
* If \(g=0\), connectedness of the double cover gives even \(r\geq2\). For \(r=2\) the pair is \((7,-2)\); for \(r\geq4\), the Chern degree is positive.

This also determines the formerly residual length: the exact differential identity and the smooth-image formula give \(z=r\). Hence each ramification fiber contributes one reduced residual point, and no other fiber contributes. Its normal bundle is \(\mathcal O(1)\oplus\mathcal O(-3)\); every other ruling fiber has \(\mathcal O\oplus\mathcal O(-2)\).

The earlier relative-conic calculation gives a further local consequence. At a vertex, after completion the surface has equation \(x^2-u^n y^2=0\), and \(Z=0\) forces \(n=0\) or \(n=1\). The first equation is an ordinary double crossing; the second is the ordinary pinch point. Away from these vertices the surface is smooth. Thus \(E\) is semismooth in this sector, with double crossings along the unramified part of the conductor image and pinch points at its branch points. This uses the already established smooth-base conic model only after smoothness of \(C\) has been proved.

## 7. Independent contraction-algebra cross-check

The main proof above does not require this paragraph. It records a separate compatibility check and the precise deformation-functor bridge, rather than importing a classification of simple contractions into a reducible-fiber setting.

[Donovan–Wemyss, *Contractions and deformations*, Setup 3.1 and Theorem 3.9](https://arxiv.org/pdf/1511.00406) apply to a projective birational morphism of normal noetherian complex schemes with \(\mathbf Rf_*\mathcal O=\mathcal O\) and fibers of dimension at most one. For a simple reduced fiber \(F\), the contraction algebra prorepresents deformations of \(\mathcal O_F(-1)\); restricting to commutative Artin algebras gives its completed abelianization.

In the present geometry the ambient line bundle \(\mathcal O_X(-E)\) restricts to \(\mathcal O_F(1)\). Tensoring by it identifies these sheaf deformations with those of \(\mathcal O_F\). The evaluation argument in §5.1 then identifies the latter with embedded Hilbert deformations. Thus, whenever the hypotheses of a simple contraction-algebra classification have separately been established,

\[
\widehat{\mathcal O}_{\operatorname{Hilb}(X),[F]}
\simeq A_{\mathrm{con}}^{\mathrm{ab}}.
\tag{J21}
\]

The current Brown–Wemyss list for smooth simple crepant divisor-to-curve contractions, in its stated cDV scope, is consistent with the result: the only abelianizations having a curve of deformations are those from the potentials \(x^2\) and \(x^2y\), with reduced rings respectively \(\mathbf C[[y]]\) and \(\mathbf C[[y]]\). The other listed potentials have zero-dimensional abelianization. This observation is not used to bypass the cDV or simple-fiber hypotheses. See [Brown–Wemyss, Definition 9.1 and Corollary 9.4(2)](https://arxiv.org/pdf/2610.31073v1).

## 8. Scope and references

The proof closes the singular-image gap **within the retained actual degree-two Stein sector with smooth ruled normalization and embedded ruling fibers**, which the earlier notes established from that sector's contraction hypotheses. It does not address the geometrically integral generic-fiber sector, where normalized special fibers can change and the required constant Hilbert family need not exist. In particular it does not contradict the Brown–Wemyss singular-image example already assigned to that other sector.

No conclusion is drawn about a general uncontracted rational curve, an abstract conductor algebra, terminal nonsmooth ambient models, or a nonproper ambient Calabi–Yau space. The critical-locus input here is applied to the actual smooth projective \(X\).

Primary references used:

1. [Stacks Project, Lemma 69.22.9, tag 0A4T](https://stacks.math.columbia.edu/tag/0A4T): higher direct images of a coherent sheaf under a proper map vanish in degrees greater than the fiber dimension. This gives (J7).
2. [C. Brav, V. Bussi and D. Joyce, *A Darboux theorem for derived schemes with shifted symplectic structure*, Corollary 5.19, arXiv:1305.6302v4](https://arxiv.org/pdf/1305.6302): the minimal local critical-locus presentation of a simple-sheaf moduli scheme on a smooth projective threefold with trivial canonical bundle. The preceding definition there uses exactly that meaning of Calabi–Yau. This gives (J19).
3. [W. Donovan and M. Wemyss, *Contractions and deformations*, arXiv:1511.00406v3](https://arxiv.org/pdf/1511.00406), Setup 3.1, Theorem 3.9: only for the optional cross-check (J21).
4. [G. Brown and M. Wemyss, *The Classification of Smooth 3-fold Flops*, arXiv:2610.31073v1](https://arxiv.org/pdf/2610.31073v1), Definition 9.1 and Corollary 9.4(2): only for the optional cross-check. Its simple cDV hypotheses are not silently assumed in the main proof.

All other new steps are proved above: acyclicity of the infinitesimal neighborhoods, the two retractions, the unique second-neighborhood extension class, its quadratic lifting obstruction, the embedded/sheaf deformation equivalence, and the elementary critical-curve lemma.

The unrestricted negative-prime estimates, universal kernel existence in the separate tangent problem, and the original unpolarized deformation-finiteness problem remain open.

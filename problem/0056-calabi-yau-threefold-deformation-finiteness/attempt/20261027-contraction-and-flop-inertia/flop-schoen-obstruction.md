# Infinitely many negative flop markings on a Schoen threefold

Date: 2026-10-28 (Asia/Shanghai). Status: fifth-batch boundary result, reconstructed explicitly from the standard Schoen fiber-product construction. The construction is not claimed to be new. It gives actual projective smooth CY3 flops, and identifies an obstruction to extending the preceding fixed-seed theorem without an additional hypothesis. It is not a counterexample to deformation finiteness.

## 1. Result

The rational seed sector with \(K_E^2=0\) left open in [finite marking](flop-finite-marking.md) cannot satisfy unrestricted fixed-seed finiteness of negative marked curve classes.

**Proposition.** There exist a smooth connected complex projective threefold \(X\) with

\[
K_X\simeq\mathcal O_X,\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\tag{SC1}
\]

one fixed smooth prime divisor \(E\subset X\) with \(E^3=0\), and infinitely many distinct numerical curve classes \([C_n]\in N_1(X)\) such that:

1. Each \(C_n\simeq\mathbf P^1\) lies in \(E\), satisfies \(EC_n=-1\), and has normal bundle \(\mathcal O(-1)^{\oplus2}\).
2. Each \(C_n\) is the entire exceptional locus of a projective elementary small contraction to an ordinary node. Its opposite small resolution is projective and smooth. Thus every \(C_n\) is an actual available negative simple flop on the same seed \((X,E)\).
3. The marked covectors \(D\mapsto DC_n\) are unbounded. They can be chosen to satisfy an exact quadratic formula
   \[
   [C_n]=[C_0]+n\alpha+n^2\beta,
   \qquad \beta\ne0,
   \tag{SC2}
   \]
   where \(\beta\) is an effective elliptic-fiber curve class in \(E\).
4. All these flops lie in one orbit under a subgroup of \(\operatorname{Aut}(X,E)\). Their resulting pairs \((X_n^+,E_n^+)\) are isomorphic as unmarked pairs. Each step has width one and the exact budgets
   \[
   E^3=0\longmapsto(E_n^+)^3=1,
   \qquad c_2(X)E=12\longmapsto c_2(X_n^+)E_n^+=10.
   \tag{SC3}
   \]

The example also has a nonzero integral nef divisor \(A\) with \(c_2(X)A=0\). It therefore lies outside the no-rational-nef-Chern-zero seed sector of [flop inertia](flop-inertia.md). Neither that sector's conditional separation theorem nor the original deformation-finiteness target is contradicted.

The significance for the present attempt is precise: an unrestricted extension of fixed-seed negative-marking finiteness to all rational \(K^2=0\) primes is false. Passing to suitable automorphism orbits, or retaining genuinely restrictive geometric hypotheses, is necessary. A bound on the number or width of steps alone cannot repair that extension: the example uses paths of one step and no zero steps.

## 2. The smooth projective CY3 and the fixed prime

Choose two general pencils of plane cubics, and let

\[
\pi_i:S_i\longrightarrow\mathbf P^1\qquad(i=1,2)
\]

be their resolved rational elliptic surfaces. The nine base points of each pencil are distinct. We choose the pencils with all singular fibers irreducible nodal cubics, and with their finite discriminant sets disjoint after identifying the two bases. These are nonempty open conditions. Write \(F_i\) for an elliptic fiber, so \(K_{S_i}=-F_i\). Every exceptional curve of a plane-pencil blowup is a section.

Set

\[
X=S_1\times_{\mathbf P^1}S_2,
\qquad p_i:X\longrightarrow S_i.
\tag{SC4}
\]

At every point of this fiber product at least one \(\pi_i\) is smooth, because the discriminant sets are disjoint. The equation identifying the two base coordinates therefore has nonzero differential, and \(X\) is smooth. It is projective as a closed subscheme of \(S_1\times S_2\).

Here is also a direct check of the strict CY conditions, without relying on terminology about Schoen varieties. A resolved cubic pencil is its incidence hypersurface of bidegree \((3,1)\) in \(\mathbf P^2\times\mathbf P^1\). Consequently \(X\) is the smooth complete intersection of multidegrees

\[
(3,1,0),\quad(0,1,3)
\]

in \(P=\mathbf P^2\times\mathbf P^1\times\mathbf P^2\). Adjunction gives \(K_X\simeq\mathcal O_X\). Its Koszul resolution is

\[
0\longrightarrow\mathcal O_P(-3,-2,-3)
\longrightarrow
\mathcal O_P(-3,-1,0)\oplus\mathcal O_P(0,-1,-3)
\longrightarrow\mathcal O_P
\longrightarrow\mathcal O_X\longrightarrow0.
\tag{SC5}
\]

Both middle negative line bundles are acyclic because their \(\mathbf P^1\) factor is \(\mathcal O(-1)\). The first term is \(K_P\), with its sole nonzero cohomology in degree five, of dimension one. Since \(H^{>0}(P,\mathcal O_P)=0\), (SC5) gives

\[
h^0(\mathcal O_X)=h^3(\mathcal O_X)=1,
\qquad h^1(\mathcal O_X)=h^2(\mathcal O_X)=0.
\]

In particular \(X\) is connected.

Fix one section \(O_2\subset S_2\), and define the single prime used throughout the argument by

\[
E=p_2^{-1}(O_2)\simeq S_1.
\tag{SC6}
\]

It is a smooth Cartier divisor. A section of a rational elliptic surface has self-intersection \(-1\): adjunction gives \(-2=O_2^2+K_{S_2}O_2=O_2^2-1\). Thus

\[
N_{E/X}=\pi_1^*\mathcal O_{\mathbf P^1}(-1)
=\mathcal O_E(-F_1)=K_E.
\tag{SC7}
\]

In particular \(E^3=K_E^2=0\).

## 3. Infinitely many sections, with an explicit numerical formula

Choose two distinct exceptional sections \(O,P\subset S_1\) from its plane-pencil presentation. They are disjoint. Regard \(O\) as the zero section of the generic elliptic curve. For each integer \(n\), let \(P_n\) be the section given by the generic-fiber point \(nP\). Properness extends this generic point to a section over the smooth base curve.

All fibers of \(S_1\to\mathbf P^1\) are irreducible. Therefore a divisor whose restriction to the generic elliptic curve is principal is linearly equivalent to a vertical divisor, whose numerical class is an integer multiple of \(F_1\). Applying this to

\[
P_n-O-n(P-O)
\]

shows that \([P_n]\) has the form \(O+n(P-O)+a_nF_1\).

Put

\[
v=P-O-F_1.
\]

The elementary intersection identities are

\[
O^2=P^2=-1,\quad OP=0,\quad OF_1=PF_1=1,
\quad F_1^2=0,
\]

and hence

\[
vO=vF_1=0,\qquad v^2=-2.
\]

Write \(P_n=O+nv+b_nF_1\). Since every section has square \(-1\), squaring gives \(-1=-1-2n^2+2b_n\). Consequently

\[
\boxed{[P_n]=O+nv+n^2F_1.}
\tag{SC8}
\]

The classes are distinct: pairing the difference for two indices with \(v\) gives \(-2(n-m)\). In particular the original point \(P\) has infinite order. This proof requires neither a Mordell–Weil rank calculation nor a classification of the entire section lattice.

Inside the fixed divisor (SC6), take

\[
C_n=P_n\times_{\mathbf P^1}O_2\subset X.
\tag{SC9}
\]

Then \(C_n\simeq\mathbf P^1\), and (SC7) gives \(EC_n=-1\). If \(\iota:E\hookrightarrow X\), define \(\alpha=\iota_*v\) and \(\beta=\iota_*F_1\). Pushing (SC8) forward gives (SC2). The class \(\beta\) is nonzero because it pairs positively with an ample divisor.

Distinctness is visible in the ambient marking, without needing a formula for the full Picard group of \(X\). Every divisor \(L\) of \(S_1\) gives a Cartier divisor \(p_1^*L\) on \(X\), and

\[
(p_1^*L)C_n=LP_n.
\tag{SC10}
\]

For example \(L=v\) distinguishes all indices. For an ample \(L\), the right side is

\[
LO+nLv+n^2LF_1,
\]

with strictly positive leading coefficient. Thus the ambient numerical covectors are unbounded in every fixed norm. For ample \(L_i\) on \(S_i\), the ample divisor \(H=p_1^*L_1+p_2^*L_2\) satisfies

\[
HC_n=(L_1F_1)n^2+(L_1v)n+L_1O+L_2O_2.
\tag{SC11}
\]

## 4. These are actual projective ordinary flops

The normal-bundle calculation is immediate but is not by itself used to assert projectivity. Along a section of \(\pi_i\), its differential is split by the differential of that section. Taking the fiber product of the two split tangent sequences along \(C_n\) gives

\[
N_{C_n/X}
\simeq N_{P_n/S_1}\oplus N_{O_2/S_2}
\simeq\mathcal O(-1)\oplus\mathcal O(-1).
\tag{SC12}
\]

We next construct both projective small resolutions globally.

### 4.1 Blow down the two surface sections

Fix \(n\), and blow down \(P_n\subset S_1\) and \(O_2\subset S_2\):

\[
\beta_1:S_1\to T_1,\qquad \beta_2:S_2\to T_2.
\]

These are blowdowns of \((-1)\)-curves to smooth points \(q_i\) on smooth projective surfaces. The elliptic pencils descend to pencils of anticanonical sections

\[
a_0,a_1\in H^0(T_1,-K_{T_1}),\qquad
b_0,b_1\in H^0(T_2,-K_{T_2}).
\]

Each pair has precisely the one simple base point \(q_i\). To see this directly, the canonical formula for a point blowup gives

\[
\beta_i^*(-K_{T_i})=F_i+\text{the contracted section}.
\]

The corresponding upstairs pencil has that section as its fixed part and the basepoint-free elliptic pencil as its moving part. The section meets every elliptic fiber once. After blowing it down, the two pencil generators therefore generate the maximal ideal of the image point and have no other common zero. We use the same projective coordinate on the two original bases.

In \(T_1\times T_2\), define

\[
Z_n:\quad a_0b_1-a_1b_0=0.
\tag{SC13}
\]

The equation is a section of the exterior tensor product of the two anticanonical line bundles, so this is a projective hypersurface. The product map \(\beta_1\times\beta_2\) restricts to a morphism

\[
f_n:X\longrightarrow Z_n.
\tag{SC14}
\]

Away from \((q_1,q_2)\), at least one pencil pair is nonzero and determines its unique base parameter. This determines the unique lifts to the two blown-up surfaces, even if the other point equals its pencil base point. The ordinary blowup charts show that this inverse is regular. Hence (SC14) is an isomorphism away from \(C_n\). Its fiber over \((q_1,q_2)\) is exactly

\[
P_n\times_{\mathbf P^1}O_2=C_n,
\]

not the full product \(P_n\times O_2\).

At \((q_1,q_2)\), the pairs \((a_0,a_1)\) and \((b_0,b_1)\) are regular parameters. Thus (SC13) has local equation

\[
xw-yz=0,
\tag{SC15}
\]

an ordinary threefold node. Off that point it is smooth, by the preceding isomorphism with the smooth \(X\). The hypersurface is integral and normal: its dense open set is integral, it is a hypersurface without another three-dimensional component, and it is Cohen–Macaulay and regular in codimension one. Thus (SC14) already has a normal target. Its only positive-dimensional fiber is the one reduced rational curve, and \(\rho(X/Z_n)=1\).

### 4.2 Construct the opposite projective small resolution

On \(Z_n\), let \(\mathcal I\) be the coherent ideal generated by \(a_0\) and \(b_0\), using the maps from their inverse line bundles to \(\mathcal O_{Z_n}\). This is a globally defined ideal even though its two generators belong to different line bundles.

Its vanishing subscheme is Cartier away from the node. Indeed, if \(a_1\) is a unit, (SC13) expresses \(b_0=a_0b_1/a_1\), and the ideal is generated by \(a_0\). If \(b_1\) is a unit, the analogous assertion uses \(b_0\). The only point where neither is available and \(a_0=b_0=0\) is \((q_1,q_2)\).

Define

\[
X_n^+=\operatorname{Bl}_{\mathcal I}(Z_n).
\tag{SC16}
\]

It is projective over the projective \(Z_n\), and it is unchanged away from the node. In the coordinates (SC15), it is the standard small resolution obtained by blowing up \((x,z)\). Its two affine charts have equations \(z=\lambda x,\ w=\lambda y\), or \(x=\mu z,\ y=\mu w\), respectively; they are smooth three-dimensional affine charts. The exceptional fiber is \(\mathbf P^1\).

The original \(X\) instead records the common ratio \([a_0:a_1]=[b_0:b_1]\), corresponding locally to the other small resolution of (SC15). Thus the birational map

\[
X\dashrightarrow X_n^+
\]

is the ordinary Atiyah flop of \(C_n\). Both sides are smooth projective, and the contractions have relative Picard number one. They are crepant: the node is Gorenstein and the resolutions are small. In particular \(K_{X_n^+}\simeq\mathcal O_{X_n^+}\); birational invariance of \(h^i(\mathcal O)\) for smooth projective varieties gives the other strict CY conditions.

This constructs actual compact projective flops. It does not infer their existence from an abstract root reflection or from the normal-bundle splitting alone.

## 5. Exact width and surface budgets

The strict transform of \(E\) under this flop is the smooth surface obtained by blowing down \(P_n\subset E\). One can see this on the common blowup, or apply the already proved smooth negative-step case of [Du Val transport](flop-duval-budget.md). Thus

\[
K_E^2=0,
\qquad K_{E_n^+}^2=1,
\qquad \rho(E)-\rho(E_n^+)=1.
\]

The local flop is ordinary, with width one and no ADE contribution on either surface. Each curve class is primitive in the ambient numerical lattice, since it pairs to \(-1\) with the integral divisor \(E\). Both surfaces are rational and have \(\chi(\mathcal O)=1\). The smooth-divisor Riemann–Roch identity gives

\[
2E^3+c_2(X)E=12,
\qquad
2(E_n^+)^3+c_2(X_n^+)E_n^+=12,
\]

which proves (SC3). These are exactly the width and Chern-drop identities from the preceding note. No budget is violated: infinitely many *choices of the first curve* coexist with one unit of expenditure in each chosen path.

We do not assert that \(E_n^+\) is the exceptional divisor of a primitive contraction. The proposition concerns the same collection of arbitrary finite nonpositive simple-flop paths as the fixed-seed marking theorem. Its one-step paths are already enough to disprove unrestricted fixed-seed finiteness in this remaining surface sector.

## 6. Automorphism symmetry and the original target

Translation by the generic-fiber point \(P\) extends to an automorphism of the relatively minimal rational elliptic surface \(S_1\) over \(\mathbf P^1\). This standard extension is recorded directly in Grassi–Morrison, §1. One can also use uniqueness of the relatively minimal regular model of the elliptic curve over the base to extend the generic-fiber isomorphism.

Consequently

\[
g_n=(t_P^n,\operatorname{id}_{S_2})\in\operatorname{Aut}(X,E)
\]

maps \(C_0\) to \(C_n\). The section blowdowns, node contractions and opposite small resolutions are identified under this automorphism. Equivalently, uniqueness of the flop of the identified ordinary node gives

\[
(X_n^+,E_n^+)\simeq(X_0^+,E_0^+)
\tag{SC17}
\]

as abstract pairs. The infinite set appears in the fixed numerical marking. The example produces one orbit and one isomorphism type among the indicated outputs, not infinitely many deformation types.

There is a further essential restriction when comparing with the source's null-wall argument. Let \(A\) be a general fiber divisor of

\[
X\longrightarrow\mathbf P^1.
\]

It is a product of two smooth elliptic curves, hence an abelian surface, and is a nonzero integral nef divisor. Its normal line bundle is trivial. Restricting the tangent sequence of \(X\) to \(A\) gives

\[
c_2(X)A=c_2(A)=0.
\tag{SC18}
\]

Thus this example has a rational nef Chern-zero selector. It is outside the explicit no-selector sector in the inertia note, and also fails positivity of \(c_2\) on every prime. It does not rule out stronger marking or orbit bounds under that source sector's actual hypotheses.

The corrected research target is accordingly narrower: use the no-selector geometry, a symmetry quotient compatible with the desired endpoint problem, or another real restriction. Do not seek a theorem saying that every smooth rational square-zero prime on every compact CY3 has finitely many available negative marked flop classes; (SC1)–(SC16) disprove that statement.

## 7. Sources and verification boundary

The underlying family and its infinite-section automorphisms are classical. The primary reference checked here is:

* A. Grassi and D. R. Morrison, *Automorphisms and the Kähler cone of certain Calabi–Yau manifolds*, [arXiv:alg-geom/9212004v1](https://arxiv.org/pdf/alg-geom/9212004v1), introduction and §1 for the fiber products, irreducible-fiber rational elliptic surfaces, sections and the extension of translations. Its Theorem 3.4 proves the nef-cone fundamental-domain statement for the sufficiently general threefolds it studies. That theorem is not needed in the proof above.

The strict CY cohomology, quadratic numerical section formula, global node contraction, opposite projective resolution, and specialization of the width budget are supplied in the preceding sections. The only surface existence input is the usual general plane-cubic pencil with nine distinct base points and irreducible nodal singular fibers; the two discriminant sets can be made disjoint by a general change of base coordinate.

No claim is made about realization of the particular affine-root reflection word in the previous note. This example gives a separate, stronger obstruction to unrestricted marked finiteness using actual curves already present on the initial projective threefold. It does not assert any new failure of the Morrison–Kawamata cone conjecture, finite unmarked birational type, or the original deformation-finiteness proposition.

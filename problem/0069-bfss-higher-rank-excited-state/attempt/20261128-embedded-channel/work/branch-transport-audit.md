# Stabilizer branch transport in the fixed-type shape operator

Date: 2026-11-28. Status: exact representation audit and an explicit nonzero coupling in the already derived finite-band Born–Oppenheimer kinetic operator. This is not a radiation lower bound, an embedded eigenstate, or a point-spectrum exclusion. The full BFSS remainder and actual core matching remain.

## Correction of the preceding diagnostic

The integer multiplicities in [the preceding table](fixed-type-exact-multiplicities.md) are correct. The standalone [exact character script](fixed_type_multiplicity.py) reproduces every displayed entry using integer arithmetic, with no floating-point matrix or spectral computation. Its finite bound is \(l\le k+p+q\) for \(\mu=(k,k,r,0)\); hence the zero entries are exhaustive. The integral target and harmonic have central Spin(8) character \(+1\), so only the even number of half-spin factors contributes. This also proves the displayed odd-parity zero without a separate signed convolution.

Two interpretations need correction.

1. The absence of \((9,9,9,0)\) from these low occupation fibers already follows from the main repository's bound \(\lambda_3\le N+4\). It concerns this particular local model, not the original fixed \((9,9,9,0),C=+1\) actual matching problem with all admitted excited dimers. That original diagnostic window is not replaced by this calculation.
2. The labels \(r\) in \(\mu_r=(6,6,r,0)\) are local Spin(8) restriction labels. They do not define independent radial Hamiltonians once the complete shape geometry is retained. The preceding request that the \(r=1,2\) blocks “must not be mixed” is false. The explicit coupling below identifies the missing term.

Throughout, main-repository results are read-only inputs pinned at [5394bf6c33dceef59993e4a8b5145716daa3bcfa](https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states).

## An explicit parent coupling

Let \(e_1,e_2\) span the body plane, \(H=\operatorname{Spin}(7)\) fix it pointwise, and \(W=\operatorname{span}(e_1,e_2)^\perp\). Set \(\lambda_0=(6,6,6,0)\). Its restriction is
\[
\operatorname{Res}_{H}V_{\lambda_0}
=\bigoplus_{0\le t\le s\le6}(s-t+1)V_{(6,s,t)},
\]
where the copies of \((6,s,t)\) pass through precisely \(r=t,t+1,\ldots,s\). This is the branching used in the main [angular seed](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/angular-crossing-seed.md).

Realize \(V_{\lambda_0}\) as the harmonic Cartan component of \(\operatorname{Sym}^6(\Lambda^3\mathbb C^9)\), and denote its orthogonal equivariant projector by \(Q\). Choose mutually orthogonal highest isotropic vectors \(z,w\in W_{\mathbb C}\). Products below are symmetric products of three-forms. Put
\[
\begin{aligned}
\beta&=e_1\wedge e_2\wedge z,\\
a&=Q\bigl[\beta^5(e_1\wedge z\wedge w)\bigr],\\
b&=Q\bigl[\beta^5(e_2\wedge z\wedge w)\bigr].
\end{aligned}
\tag{1}
\]
Both are \(H\)-highest vectors of weight \(\sigma=(6,1,0)\). They are nonzero. For example, choose \(z=(e_3+ie_4)/\sqrt2\), \(w=(e_5+ie_6)/\sqrt2\), and
\[
\omega=z\wedge(e_1+ie_7)\wedge(e_2+ie_5).
\]
The three factors span an isotropic three-plane, so \(\omega^6\) lies in the Cartan component. Both \(\langle\omega,\beta\rangle\) and \(\langle\omega,e_1\wedge z\wedge w\rangle\) are nonzero; hence \(\langle\omega^6,a\rangle\ne0\). A quarter-turn in the body plane carries \(a\) to \(b\), proving the second assertion and equality of their norms.

Let \(J_{12}\) be the anti-Hermitian infinitesimal rotation with \(J_{12}e_1=e_2\), \(J_{12}e_2=-e_1\). The form \(\beta\) is invariant, and \(Q\) commutes with rotations. Consequently
\[
\boxed{J_{12}a=b,\qquad J_{12}b=-a.}
\tag{2}
\]

The two vectors lie in different Spin(8) parent branches. Reflection of \(e_1\) gives sign \(+1\) on \(a\) and \(-1\) on \(b\). On the degree-eighteen orthogonal tensor representation this reflection equals the central \(-I_8\) acting on the eight perpendicular coordinates: the extra \(-I_9\) acts as \(+1\). On \(V_{(6,6,r,0)}\), the former has sign \((-1)^{12+r}=(-1)^r\). Since \(\sigma\) occurs only through \(r=0,1\),
\[
a\in V_{\mu_0},\qquad b\in V_{\mu_1}.
\tag{3}
\]
The two are orthogonal. After normalization and the same normalized \(H\)-lowering construction, (2) holds on two complete isometric copies of \(V_\sigma\). In particular,
\[
P_{\mu_1}J_{12}P_{\mu_0}\ne0.
\tag{4}
\]

The full even triangle fiber contains this \(H\) type: its seven vector summands already contain the Cartan product of \(V_{(5,0,0)}\) and \(\Lambda^2\mathbf7\), namely \((6,1,0)\). Choosing any such isometric fast intertwiner \(i:V_\sigma\to\mathcal F_T\) gives body coefficients \(iI_a^*\) and \(iI_b^*\). Thus (4) is present in the actual complete triangle multiplicity space, not only in an irrelevant part of the parent representation. It also occurs in the double-short fiber, which contains seven vector summands and one scalar summand after restriction to \(H\).

This first bridge survives either physical conjugation sign. Canonical conjugation exchanges the two triangle orientations. On the parent multiplicity just constructed, \(D_{\lambda_0}(g_\pi)=e^{\pi J_{12}}=-I\). Hence the compensated body conjugation preserves the two \(r\) supports and exchanges their fast orientation. Given a nonzero \(r=0\) coefficient \(F\) in one orientation, \((F\pm C_{\rm body}F)/\sqrt2\) are nonzero coefficients of the two signs. Right multiplication by \(J_{12}\) commutes with \(C_{\rm body}\); its two resulting \(r=1\) outputs have orthogonal triangle orientations and cannot cancel. The argument can be placed in a generic ordered regular-tube shape neighborhood and Weyl-saturated over disjoint copies, so physical Weyl identification does not remove this local coupling. This does not use a nonzero seed at the specially disconnected equal-spacing stabilizer.

The same construction connects \(r=1\) and \(r=2\) in the double-short fiber. Choose a third highest isotropic vector \(v\in W_{\mathbb C}\), and replace (1) by
\[
\begin{aligned}
a'&=Q\bigl[\beta^4(e_1\wedge z\wedge w)(z\wedge w\wedge v)\bigr],\\
b'&=Q\bigl[\beta^4(e_2\wedge z\wedge w)(z\wedge w\wedge v)\bigr].
\end{aligned}
\tag{5}
\]
Their \(H\) type is \((6,2,1)\), whose only branches are \(r=1,2\). Reflection parity assigns \(a'\) to \(r=1\) and \(b'\) to \(r=2\), while \(J_{12}a'=b'\), \(J_{12}b'=-a'\). Nonvanishing follows by pairing with \([z\wedge(e_1+ie_7)\wedge(e_2+ie_5)]^6\), taking \(w=(e_5+ie_6)/\sqrt2\) and \(v=(e_7+ie_8)/\sqrt2\).

This fast type is present in the complete even double-short fiber. Four vector factors give \((4,0,0)\); four spinor factors contain the Cartan product \((1,1,1)\otimes(1,1,0)\supset(2,2,1)\), because \(\mathbf8\otimes\mathbf8\) contains both \(\Lambda^3\mathbf7\) and \(\Lambda^2\mathbf7\). Their Cartan product is \((6,2,1)\). Hence this second bridge is also an actual retained even-fiber coupling.

## The coefficient in the exact shape kinetic operator

The main [fixed-type shape operator](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/fixed-type-shape-crossing.md) uses
\[
q=Re_1,\qquad y=Ce_1+Be_2,\qquad I=R^2+C^2+B^2
\]
and the mechanical connection
\[
\mathfrak a_R=0,\qquad \mathfrak a_C=-B/I,\qquad \mathfrak a_B=C/I.
\]
Its inverse shape metric satisfies
\[
g^{Cj}\mathfrak a_j=-\frac B{R^2},\qquad
g^{Bj}\mathfrak a_j=\frac C{R^2}.
\tag{6}
\]
With anti-Hermitian generators, the angular action has the form
\(\mathscr V_{12}F=S_{12}F-FJ_{12}\), and the horizontal derivative subtracts \(\mathfrak a_i\mathscr V_{12}\). Terms acting on the fast output have been collected in its left connection. The right-parent part is therefore
\[
\mathscr D_iF=\partial_iF+(\hbox{left connection})F+\mathfrak a_iFJ_{12}.
\]
In the resulting covariant Laplacian, the right-parent first-derivative term in the Hamiltonian is
\[
\boxed{
\frac{h^2}{R^2}\bigl(B\partial_CF-C\partial_BF\bigr)J_{12}.
}
\tag{7}
\]
Changing the common convention for infinitesimal rotations changes the displayed sign and not the nonzero coupling. The expression is obtained from \(-h^2g^{ij}\mathfrak a_j(\partial_iF)J_{12}\) and (6).

Fast left connections preserve the right support \(FP_{\mu_r}\). They cannot cancel the off-right-branch first-derivative coefficient in (7). Zeroth-order angular terms cannot cancel that coefficient either. Applying (7) to the body intertwiners constructed above, with an envelope on which \(B\partial_C-C\partial_B\) is nonzero, yields a nonzero component in the adjacent \(r\) branch. The coefficient remains present at equal spacing \(C=0\), where it is \(h^2B\partial_C/R^2\); freezing the aspect derivative would discard it.

Thus the singular normal Casimir diagonalization is legitimate, but its \(r\) decomposition is not a reduction of the complete shape operator. An equivalent gauge can move the coupling to another coefficient; it cannot make the physical connection preserving every \(r\) projector without an additional invariant-subspace argument. This does not assert a cancellation-free BFSS transition probability: (7) belongs to the exact geometric reduction of the retained kinetic form, and its complete physical comparison and matching remain separate.

## The sign of the proposed long-pair detector

The main [extremal angular selection theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/extremal-angular-selection.md), already proved in batch 030, supplies a second required correction:
\[
\boxed{\Pi_P P_{(6,6,6,0)}\frac{1-C}{2}=0.}
\tag{8}
\]
Here \(\Pi_P\) is the genuine equivariant geometric occupation projector in a regular tube, not an arbitrary formal corrected symbol. The unique long-pair body type is \((6,0,0)\), and its physical conjugation sign is positive. The extremal old dark source \(J_ui\) has negative sign. In the negative physical sector the entire proposed two-quantum long-pair detector is therefore absent exactly, even under full BFSS evolution. This remains an occupation exclusion: higher single-root occupations and the actual excited SU(2) dimer scattering channels remain.

Consequently the unrefined parity table is not yet a table for a fixed physical conjugation sector. The old negative-sign seed cannot test long-pair radiation in a positive-sign sector merely by changing the parent label. Equation (8) is inherited main-repository input, not a new result of this audit.

## Consequence for the research route

The table can still organize local calculations, but it cannot support three independent radial evolution problems or a test of the original all-channel matching kernel. Any use of the low-band probe must retain (7), the full body multiplicities, the conjugation projection, and the genuine higher-occupation output. Even proving a nonzero transfer into \(P\) would still require its identification with the actual atomic SU(2) channel and propagation from the same matched core data.

The concrete new result here is the explicit cross-branch parent matrix (2), its companion (5), and its nonzero occurrence in the known shape coefficient (7). It invalidates the proposed branchwise decoupling. It does not change the unsolved status of \(\ker A_E\cap\ker T_E\), and it does not replace the original \((9,9,9,0),C=+1\) matching diagnostic.

## Higher-pair crest: an explicit allowed third-order intertwiner

The subsequent [regular escape crest](rotating-well-escape-crest.md) identifies a different local cluster, \(T_{111,+}\oplus T_{111,-}\oplus P_{004}\), and proves that its first two canonical direct coefficients vanish. Here the ordinary parent is \((k,k,0,0)\). Representation symmetry does **not** force its third coefficient to vanish in either conjugation sign. The following explicit physical intertwiner proves this stronger statement; it is not a computation of the actual BFSS coefficient.

At a generic noncollinear ordered shape, orient the three roots cyclically as \(a,b,c\), so \(\alpha_a+\alpha_b+\alpha_c=0\). For each edge choose the unit in-plane transverse vector \(u_r\), and let \(w_1,\ldots,w_7\) be an orthonormal basis of the common perpendicular space \(W\). Write \(a_{r,\pm}^\dagger(v)\) for bosonic creators of residual charge \(\pm\alpha_r\), with canonical oscillator normalization. Choose a unit Cartan Spin(9) singlet \(\Omega_C\subset44\otimes44\); it is even and has compensated conjugation \(+1\). Let \(\Omega_f\) be the canonical fast ground vector.

The two unit triangle singlets are
\[
s_\pm=
a_{a,\pm}^\dagger(u_a)
a_{b,\pm}^\dagger(u_b)
a_{c,\pm}^\dagger(u_c)\Omega_f\otimes\Omega_C.
\tag{9}
\]
They are orthogonal and residual-torus neutral. Define quadratic creators on the selected root by
\[
A_\pm=\frac{a_{c,\pm}^\dagger(u_c)^2}{\sqrt2},\qquad
B_\pm=\frac1{\sqrt{14}}
\sum_{j=1}^7a_{c,\pm}^\dagger(w_j)^2,
\]
and set
\[
t_1=A_+B_-\Omega_f\otimes\Omega_C,
\qquad
t_2=B_+A_-\Omega_f\otimes\Omega_C.
\tag{10}
\]
These are orthonormal even \(H=\operatorname{Spin}(7)\) singlets in the complete \(P_{004}\) fiber.

Let \(\mathcal A=C U(g_\pi)\) be compensated conjugation. The canonical vacuum sign and the Cartan action are fixed in the main [Cartan fast-cost calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-cartan-fast-cost.md#conjugation-sign). An in-plane bosonic creator is exchanged positively by \(\mathcal A\): the color-conjugation minus and the plane-rotation minus cancel. A \(W\) creator is exchanged negatively. Consequently
\[
\mathcal A s_+=s_-,\qquad
\mathcal A t_1=t_2.
\tag{11}
\]
All pairs of \(W\) creators have positive exchange sign.

Now consider the five-fast-field operator
\[
\begin{aligned}
M_+={}&a_{c,+}^\dagger(u_c)
\left(\sum_{j=1}^7a_{c,-}^\dagger(w_j)^2\right)
a_{a,+}(u_a)a_{b,+}(u_b),\\
M_-={}&\mathcal A M_+\mathcal A^{-1},
\qquad
\mathcal B=P_4(M_++M_-)P_T.
\end{aligned}
\tag{12}
\]
Each monomial is residual-neutral: its charge is
\(-\alpha_a-\alpha_b+\alpha_c-2\alpha_c=0\).
It is \(H\)-scalar and fermion-even, and \(M_++M_-\) commutes with \(\mathcal A\). It acts as the identity on the entire Cartan and fast Clifford factors. Thus it is a well-defined operator on the complete decorated endpoint fibers; the singlets below only witness a nonzero block and do not replace those fibers by a bosonic truncation. Adding \(\mathcal B^*\) gives an allowed Hermitian cluster operator.

The exact canonical oscillator matrix elements are
\[
\mathcal B s_+=\sqrt{28}\,t_1,
\qquad
\mathcal B s_-=\sqrt{28}\,t_2.
\tag{13}
\]
The opposite monomial annihilates each selected source because its two other roots have the wrong orientation. Therefore, with
\(s^{(\chi)}=(s_++\chi s_-)/\sqrt2\) and
\(t^{(\chi)}=(t_1+\chi t_2)/\sqrt2\),
\[
\boxed{\mathcal B s^{(\chi)}=\sqrt{28}\,t^{(\chi)}\ne0,
\qquad \chi=\pm1.}
\tag{14}
\]

The parent contains a unique \(H\)-singlet. Its nonzero tensor representative is the harmonic Cartan projection of \((e_1\wedge e_2)^k\); every plane rotation, including \(g_\pi\), fixes it. Pairing with the \(k\)-th power of an isotropic two-form proves nonvanishing, and the Spin(9)–Spin(8)–Spin(7) interlacing gives uniqueness through \((k,0,0,0)\). Coupling (9) and (10) to this same parent singlet makes their compensated signs in (11) the actual physical color-conjugation signs. Equation (14) is then a nonzero intertwiner between their ordinary-\((k,k,0,0)\) body spaces, with no suppression arising solely from growing \(k\). Generic scalene patches can be Weyl-saturated over disjoint copies. No nonzero value is asserted at the exact isosceles crest point with an additional disconnected stabilizer.

Thus there is no analogue here of the \((6,6,6,0),C=-1\) long-pair selection zero: the residual charge, fermion parity, complete stabilizer representation, conjugation sign, and allowed five-fast-field order all permit a coupling in both signs. This is a constructive allowed-operator statement, not a claim that (12) occurs with a nonzero net coefficient in the actual \(K_3\). The full BFSS third coefficient still sums cubic–quartic, three-cubic, folded internal, and derivative terms; they can cancel the displayed allowed tensor. Its value and its kernel on the transported actual well space remain undetermined.

## Complete stable dimension check

There is also a compact check that the **complete** physical source dimension does not exceed the target dimension in either conjugation sign. This does not assert injectivity. No individual stabilizer type is treated as an invariant dynamical block.

The relevant parent restriction includes two-row types, not only the single rows used for the preceding witness:
\[
\operatorname{Res}_{H}V_{(k,k,0,0)}
=\bigoplus_{0\le b\le a\le k}(a-b+1)V_{(a,b,0)}.
\tag{15}
\]
Indeed the intermediate Spin(8) weights are \((k,t,0,0)\), with \(b\le t\le a\). For \(K=\operatorname{Spin}(5)\subset H\) fixing an additional two-plane, the two-step Spin(7)–Spin(6)–Spin(5) branching gives
\[
\dim V_{(a,b,c)}^K=
\begin{cases}a-b+1,&c=0\text{ on the integral lattice},\\0,&\text{otherwise}.
\end{cases}
\tag{16}
\]
The intermediate Spin(6) label must be \((t,0,0)\), with \(b\le t\le a\). Consequently, if the fast fiber has first-weight support at most \(k\),
\[
\dim\operatorname{Hom}_H(V_{(k,k,0,0)},\mathcal F)
=\dim\mathcal F^K.
\tag{17}
\]
This is a character identity, not an assertion that the actual shape connections become scalar.

Write \(V=\mathbf1\oplus\mathbf7\) and \(W=V\oplus\mathbf8\) as graded \(H\) modules, with \(V\) even and the spinor odd. The complete degree-two module of one oriented root is
\[
E_2=\operatorname{Sym}^2\mathbf8_v
\oplus(\mathbf8_v\otimes\mathbf8_s)
\oplus\Lambda^2\mathbf8_s
\simeq\mathbf8_v\otimes(\mathbf8_v\oplus\mathbf8_s).
\tag{18}
\]
This graded identity uses \(\Lambda^2\mathbf8_s\simeq\Lambda^2\mathbf8_v=\mathbf{28}\); it respects Bose/Fermi statistics rather than treating repeated quanta as distinguishable. Hence the complete fibers have characters
\[
\mathcal F_T:2W^7,\qquad
\mathcal F_4:V^2W^6.
\tag{19}
\]
The four Cartan factors are included. Their first-weight supports are at most seven and eight, respectively, so (17) applies to both for \(k\ge8\).

Use \(K\simeq\operatorname{Sp}(4)\), with spinor weights \(x,x^{-1},y,y^{-1}\), and put \(X=x+x^{-1}\), \(Y=y+y^{-1}\). Restriction gives
\[
V=\mathbf3\cdot\mathbf1\oplus\mathbf5,
\qquad W=\Lambda^\bullet\mathbf4,
\qquad
\chi_V=4+XY,
\quad\chi_W=(2+X)(2+Y),
\quad\operatorname{sch}_W=(2-X)(2-Y).
\tag{20}
\]
Integration below is normalized Haar character integration on \(K\). Opposite triangle orientations are exchanged by conjugation, so each physical sign has dimension
\[
d_{T,+}=d_{T,-}=\int_K\chi_W^7.
\tag{21}
\]
The integral automatically removes the odd-parity, half-integral summands: none has a \(K\)-fixed vector.

To resolve the target sign, plane rotation \(g_\pi\) acts as \((-1)^{a+b}\) throughout the parent multiplicity of \((a,b,0)\). In its two-row tensor realization the total degree is \(2k\), and the transverse degree has parity \(a+b\); metric contractions change it by two. A determinant-associated transverse extension would require a column longer than two and is absent. The same argument shows that the extra-plane rotation \(r_\pi\in H\) acts as \((-1)^{a+b}\) on \(V_{(a,b,0)}^K\). Thus the physical target conjugation trace is
\[
\mathfrak c_4
=\int_K\operatorname{Tr}_{\mathcal F_4}
\bigl(\mathcal A r_\pi h\bigr)\,dh,
\qquad \mathcal A=C U(g_\pi).
\tag{22}
\]
This implements the sign on the entire parent multiplicity, not a selected highest vector.

On the opposite oriented \(E_2\) factors, \(\mathcal A r_\pi\) acts by graded interchange. Its square on a one-root excitation is \(+1\): the two plane-\(\pi\) rotations have cancelling spin-central squares. The canonical fast vacuum has positive sign. The resulting trace is therefore
\(\operatorname{sch}_{E_2}(h^2)=\chi_V(h^2)\operatorname{sch}_W(h^2)\), including the fermion exchange sign.

For one Cartan factor, the relevant trace is the supercharacter of \(44\oplus84\oplus128\) at the spatial rotation \((-I_4,h_5)\). It equals
\[
\operatorname{Str}_{44\oplus84\oplus128}((-I_4,h_5))
=(4-X^2)(4-Y^2).
\tag{23}
\]
This sign can be verified without a Clifford-polarization convention. The vector character is \(v=XY-3\), its second and third power characters are
\(v_2=5+(X^2-2)(Y^2-2)\) and
\(v_3=-3+(X^3-3X)(Y^3-3Y)\). Use
\(\chi_{44}=(v^2+v_2)/2-1\) and
\(\chi_{84}=(v^3-3vv_2+2v_3)/6\). The spinor character vanishes because of either plane-\(\pi\) factor, so \(\chi_{128}=(v-1)\chi_{16}=0\). Their sum simplifies to (23). The two complete Cartan factors square this expression. Therefore
\[
\begin{aligned}
d_4&=\int_K\chi_V(h)^2\chi_W(h)^6,\\
\mathfrak c_4
&=\int_K\chi_V(h^2)\operatorname{sch}_W(h^2)
\bigl[(4-X^2)(4-Y^2)\bigr]^2.
\end{aligned}
\tag{24}
\]

These scalar integrals require only eight Weyl terms. For any symmetric Laurent polynomial \(f(x)=\sum_m f_mx^m\), define
\[
\mathcal I(f)=(f_0-f_4)(f_0-f_2)-(f_1-f_3)^2.
\tag{25}
\]
The \(C_2\) Weyl vector is \((2,1)\); Weyl alternation gives
\(\int_K f(x)f(y)=\mathcal I(f)\). With
\(f_n(x)=(2+x+x^{-1})^n\), its coefficients are simply
\((f_n)_m=\binom{2n}{n+m}\), interpreted as zero outside the binomial range. Thus
\[
\begin{aligned}
d_{T,\chi}&=\mathcal I(f_7)=379236,\\
d_4&=16\mathcal I(f_6)+8\mathcal I(Xf_6)+\mathcal I(X^2f_6)\\
&=16(40898)+8(37180)+68276=1020084.
\end{aligned}
\tag{26}
\]
For the trace put \(g(x)=(2-x^2-x^{-2})^3\). Then (24) reduces to
\[
\mathfrak c_4=4\mathcal I(g)+\mathcal I((x^2+x^{-2})g)
=4(490)+784=2744.
\tag{27}
\]
For example \((g_0,g_2,g_4)=(20,-15,6)\), while the second polynomial has these coefficients \((-30,26,-16)\); all relevant odd coefficients vanish. Equations (25)–(27) make the arithmetic finite and directly auditable without a coefficient table or spectral computation.

In the fixed canonical conjugation convention,
\[
\boxed{
d_{4,+}=511414>379236=d_{T,+},\qquad
d_{4,-}=508670>379236=d_{T,-}.
}
\tag{28}
\]
Hence source dimension does not force a kernel of the complete physical \(T\)-to-\(P_4\) matrix in either sign. This does not prove any lower singular value, eliminate a dynamical kernel, or say that every symmetry-allowed matrix is realized by BFSS. Individual \(H\) types and their parent multiplicities remain coupled by the full angular and shape terms. A deficit in an artificially isolated stabilizer block would not be a protected kernel of that complete problem. No further dimension enumeration is needed for this diagnostic.

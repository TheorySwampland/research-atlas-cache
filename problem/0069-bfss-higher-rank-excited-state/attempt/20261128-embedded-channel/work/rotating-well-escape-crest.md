# Rotating-well regular escape crest

Date: 2026-11-28. Status: a regular finite-action escape geometry, identification of its complete neutral fast cluster, exact zeros of its first two canonical direct coupling coefficients, a selected nonzero complete third coefficient, and a compulsory 4096-dimensional fast kernel of the complete third-order vertex from supersymmetry. The third-order block is independent of the full slow covector, including complex covectors before angular quantization. The kernel under actual transport and the coherent outgoing map remain undetermined. The calculation concerns the high-angular occupied-well family, not a new estimate for a state below a scattering threshold.

All main-repository inputs are read-only at [commit 5394bf6](https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states). The normalization and actual occupied well are those of [occupied rotating well](occupied-rotating-well.md). The full regular-collar obstruction is established separately in [rotating-well collinear barrier](rotating-well-crossing-barrier.md). Neither note decides whether the same exact core candidate radiates.

## Geometric replacement

Let \(a,b,c\) be the three root lengths of a regular commuting SU(3) shape. Use orthonormal Jacobi vectors \(q,y\), with \(2\times2\) Gram matrix \(G\). Then
\[
\operatorname{tr}G=\frac{a^2+b^2+c^2}{3},
\qquad
\operatorname{Area}^2=\frac34\det G.
\tag{C.1}
\]
The rank-four equal-angular-momentum principal term for the family
\[
\lambda_k=(k,k,0,0),\qquad
\epsilon_k=j/k,\qquad j^2=\frac2{243}
\]
is \(j^2\operatorname{tr}G^{-1}/2\). The normalized triangle well has energy one. Write
\[
U_T=a+b+c+\frac{j^2}{2}\operatorname{tr}G^{-1},
\qquad
U_n=nc+\frac{j^2}{2}\operatorname{tr}G^{-1}
\tag{C.2}
\]
for the triangle occupation and the neutral single-root occupation \(n\), respectively. Here \(n\) is even. The term \(nc\) is the energy of the indicated occupied fast branch. It is **not** an exact SU(2) atomic eigenvalue or a theorem about a scattering threshold.

The \(T\)-to-\(P_2\) equality \(a+b=c\) is collinear. Its Gram matrix is singular. This is the route blocked in the fixed finite-occupation angular model and strongly suppressed in the actual regular collar. Higher single-root occupations give a different geometry:
\[
U_T=U_n
\quad\Longleftrightarrow\quad
a+b=(n-1)c.
\tag{C.3}
\]
For every even \(n\ge4\), this equality has regular noncollinear shapes.

Put \(d=a-b\). On (C.3),
\[
a=\frac{(n-1)c+d}{2},\qquad
b=\frac{(n-1)c-d}{2},\qquad |d|<c.
\]
Heron's formula gives
\[
\operatorname{Area}^2
=\frac{n(n-2)c^2(c^2-d^2)}{16}.
\tag{C.4}
\]
With \(A_n=n^2-2n+3\), (C.1) consequently gives
\[
\operatorname{tr}G=\frac{A_nc^2+d^2}{6},
\quad
\det G=\frac{n(n-2)c^2(c^2-d^2)}{12},
\quad
\operatorname{tr}G^{-1}
=\frac{2(A_nc^2+d^2)}{n(n-2)c^2(c^2-d^2)}.
\tag{C.5}
\]
At fixed \(c\), the last expression is strictly increasing in \(d^2\); thus the crest is minimized at \(a=b=(n-1)c/2\). Its remaining scale minimization is
\[
U_{\mathrm{crest},n}(c)
=nc+\frac{j^2A_n}{n(n-2)c^2},
\qquad
c^3=\frac{2j^2A_n}{n^2(n-2)}.
\tag{C.6}
\]
Therefore
\[
\boxed{e_{\mathrm{crest},n}^3
=\frac{n(n^2-2n+3)}{18(n-2)}.}
\tag{C.7}
\]
In particular,
\[
\boxed{
a=b=\frac32c,\qquad
\operatorname{tr}G^{-1}=\frac{11}{4c^2},
\qquad
c^3=\frac{11j^2}{16},
\qquad
e_{\mathrm{crest},4}^3=\frac{11}{9}>1.
}
\tag{C.8}
\]
This is a regular forbidden crest, at a finite distance from the occupied well.

For comparison with an escaping *branch*, let the spectator Jacobi separation tend to infinity while the occupied root length \(c\) remains fixed. The smallest limiting angular energy is obtained with the large Jacobi direction perpendicular to the root direction. Equivalently, the finite Gram eigenvalue tends to \(c^2/2\), while the other tends to infinity. Thus
\[
\inf U_{n,\infty}(c)=nc+\frac{j^2}{c^2},
\qquad
\boxed{e_{\infty,n}^3=\frac{n^2}{18}.}
\tag{C.9}
\]
The infimum in the first formula refers to the angle of the escaping Jacobi direction; a nonperpendicular escape direction has a larger inverse-Gram contribution. For \(n=4\), \(e_{\infty,4}^3=8/9<1\), whereas \(e_{\infty,6}^3=2>1\). Hence \(n=4\) is the unique even single-root occupation \(n\ge4\) having both a regular crest and a principal binary-branch floor below the normalized triangle well. This is a route-selection statement within the occupied branch model. Passage to a genuine binary channel requires the full internal SU(2) spectral decomposition, including excited point states and continuous spectral data. No such decomposition is replaced by (C.9).

The older [neutral graph rotation obstruction][graph] already compared principal branch floors. The new geometric information here is the location and height of the regular \(T_{111}\)-to-\(P_{004}\) crest, together with the matrix calculation below.

## Finite forbidden path

There is an explicit compact path of positive Gram matrices from the triangle well to (C.8). Set \(a=b=\eta c\), \(1\le\eta\le3/2\), and minimize the triangle potential over \(c\). Directly,
\[
\operatorname{tr}G^{-1}
=\frac{4(2\eta^2+1)}{(4\eta^2-1)c^2},
\qquad
c(\eta)^3
=\frac{4j^2(2\eta^2+1)}
{(2\eta+1)(4\eta^2-1)}.
\tag{C.10}
\]
Along this path,
\[
e_T(\eta)^3
=\frac{(2\eta+1)(2\eta^2+1)}{9(2\eta-1)}.
\tag{C.11}
\]
It increases from \(1\) to \(11/9\), since
\[
\frac{d}{d\eta}
\frac{(2\eta+1)(2\eta^2+1)}{2\eta-1}
=\frac{4(\eta-1)(4\eta^2+2\eta+1)}{(2\eta-1)^2}.
\tag{C.12}
\]
The shape and inverse metric are smooth on this compact regular path. Its forbidden-region Agmon length at energy one is finite. There is also an explicit outgoing shore. Keep \(c=c_*=(11j^2/16)^{1/3}\) fixed after the crest and increase \(\eta\) from \(3/2\) toward infinity on the \(P_4\) sheet. Then
\[
U_4(\eta)
=4c_*+\frac{j^2}{c_*^2}
\left(1+\frac3{4\eta^2-1}\right)
\searrow \frac{60}{11}c_*,
\qquad
\left(\frac{60}{11}c_*\right)^3=\frac{1000}{1089}<1.
\tag{C.12a}
\]
Consequently this fixed-\(c\) path reaches an allowed \(P_4\) region at a finite regular shape. The crossing is transverse in the same coordinate:
\[
\left.\partial_\eta U_T\right|_*=\frac{13}{11}c_*,
\qquad
\left.\partial_\eta U_4\right|_*=-\frac9{11}c_*,
\qquad
\partial_\eta(U_T-U_4)=2c_*.
\tag{C.12b}
\]
This gives a continuous piecewise-sheet route from the well through a finite forbidden segment to an allowed occupied branch, with no collinear endpoint.

These observations distinguish this route from the collinear \(P_2\) contact. They do not identify a minimal tunnelling trajectory, prove a lower width bound, or justify replacing a matrix transition by a scalar Agmon integral.

## Complete fast cluster

The full neutral fast spectrum can be classified by a circulation integer \(q\) and nonnegative opposite-orientation pair counts \(p_a,p_b,p_c\):
\[
N_r=2p_r+|q|,\qquad
E_f=2(p_aa+p_bb+p_cc)+|q|(a+b+c).
\tag{C.13}
\]
This counts total occupation on each root and retains every bosonic and fermionic decoration, both circulation orientations, and the full Cartan Clifford module. It is the neutral graph parametrization in [the graph calculation][graph].

At a regular point of \(a+b=3c\), the triangle inequalities imply
\[
c<a,b<2c.
\tag{C.14}
\]
The entire fast eigenspace at energy \(4c\) is then
\[
\boxed{\mathcal E_{4c}
=\mathcal T_{111,+}\oplus\mathcal T_{111,-}
\oplus\mathcal P_{004}.}
\tag{C.15}
\]
To check exhaustiveness, \(|q|\ge2\) already costs at least \(8c\). For \(|q|=1\), adding any opposite pair costs a positive amount, so only \(p_a=p_b=p_c=0\) remains. For \(q=0\), \(p_a+p_b\ge2\) costs more than \(4c\). If \(p_a+p_b=1\), the energy is below \(4c\) for \(p_c=0\) and above \(4c\) for \(p_c\ge1\). The only remaining possibility is \(p_c=2\).

Every complementary occupation is separated from \(4c\) by at least
\[
\boxed{g(c,a,b)=2\min\{c,a-c,b-c\}>0.}
\tag{C.16}
\]
The argument just given also proves this bound: the nearest possibilities are the pairs on \(a,b,c\), a pair on \(a\) or \(b\) together with a pair on \(c\), and the next pure-\(c\) pair. At the isosceles crest \(g=c\). On any compact regular part of the crest, the whole complementary fast space has a uniform gap. Thus its inverse can be used without discarding higher occupations. In a sufficiently small neighborhood, use the constant occupation-label projection
\[
P=P_T+P_4,\qquad Q=1-P,
\tag{C.17}
\]
in the instantaneous oscillator frame. \(P_T\) includes both orientations. It is a complete isolated cluster, even though its two branch energies separate off the crest. This isolation is local to the regular crest: at the equilateral well the \(P_4\) energy coincides with the other total-occupation-four branches. The two-occupation projection (C.17) must not be extended through that degeneracy while deleting those branches. A well-to-crest construction must use compatible local clusters or retain a larger complete band.

## Physical nonempty coefficient space

The two branches have actual nonzero body coefficients in the high-angular family, in both physical color-conjugation signs. This can be checked constructively without selecting a nonphysical ordered-fiber matrix element.

Let \(H=\operatorname{Spin}(7)\) fix the center plane \(\operatorname{span}(e_1,e_2)\). The representation \(V_{(k,k,0,0)}\) has a unique \(H\)-singlet, represented by the nonzero Cartan component of \((e_1\wedge e_2)^k\). Its plane rotation \(g_\pi\) has sign \(+1\). Choose a normalized Spin(9)-singlet \(\Omega_C\subset44\otimes44\) in the Cartan Clifford module; it is even and has compensated sign \(C\,U(g_\pi)=+1\).

For the selected root \(c\), let \(u\) be its in-plane transverse unit vector and let \(w_1,\ldots,w_7\) be an orthonormal basis perpendicular to the center plane. With the two color orientations denoted by \(+\) and \(-\), put
\[
A_\pm=\frac{(a_\pm^\dagger(u))^2}{\sqrt2},
\qquad
B_\pm=\frac1{\sqrt{14}}
\sum_{j=1}^7(a_\pm^\dagger(w_j))^2.
\tag{C.17a}
\]
Their vacuum images are orthonormal \(H\)-singlets. The two neutral four-quantum states
\[
\frac{A_+B_-\pm B_+A_-}{\sqrt2}\,
\Omega_f\otimes\Omega_C
\tag{C.17b}
\]
are normalized, even, and have compensated signs \(+1\) and \(-1\), respectively. Indeed, \(C\,U(g_\pi)\) maps an in-plane bosonic creator to the positive opposite-orientation creator and an out-of-plane creator to its negative. The squares in (C.17a) remove the latter sign. The canonical fast vacuum has positive sign, as fixed in [Cartan fast cost][cartan]. Because the parent \(H\)-singlet has \(U(g_\pi)=+1\), these are also the physical \(C\) signs of the induced body coefficients.

On the triangle side, put one in-plane transverse boson on each directed cyclic root. This is another \(H\)-singlet. Its two circulation orientations are orthogonal and are exchanged positively by \(C\,U(g_\pi)\). Their symmetric and antisymmetric combinations, tensored with \(\Omega_C\), give the same two physical \(C\) signs. Pairing these source and target \(H\)-singlets with the unique parent singlet produces nonzero coefficients in both branch spaces.

This argument constructs sections on a **generic scalene regular patch** of the crest; Weyl saturation uses disjoint patch translates and preserves nonvanishing. The exact isosceles minimizing shape has an additional disconnected stabilizer. The construction above does not assert a nonzero point value there without checking that stabilizer or a compatible shape envelope. It establishes nonempty physical branch spaces, not a nonzero \(K_3\), a transition, or a radiation amplitude.

## Canonical first and second coefficient

Use the actual fixed-axis slice and instantaneous rootwise oscillator frame of [equilateral pair transfer][pair], with the canonical off-cluster dressing of [second-order crossing vertex][second]. The order and root-support statements used here are those proved in [higher-pair crossing][higher], and the Berry and physical metric terms are those of [regular band subprincipal form][subprincipal]. Write the local Weyl symbol
\[
H=H_0+\epsilon H_1+\epsilon^2H_2+\cdots,
\qquad H_0=\tfrac12|\xi|^2+H_f.
\tag{C.18}
\]
The same algebra holds for real slow momentum and for its analytic complexification wherever this local frame is analytic.

The following facts concern the **complete** coefficients, not just the potential cubic.

* The degree-three part of \(H_1\) has one fast field on each root. It includes the bosonic potential and Gauss kinetic cubics and the three-root Yukawa/spin terms. Every such complete Hamiltonian monomial is fermion-even and has no Cartan Clifford generator.
* The relevant degree-two terms of \(H_1\) act on one root. They include rootwise Berry pairs, the slow-momentum Gauss terms, and Cartan-root Yukawa/spin insertions. A term carrying one fast and one Cartan fermion is still fermion-even as a complete monomial.
* The direct coefficient \(H_2\) has fast degree at most four. Frame derivatives are quadratic; the constrained momenta are linear or quadratic in fast fields; the potential is quartic. Coefficient derivatives and ordering contractions do not increase this bound. The physical Cartan--Cartan shape tensor vanishes in the affine diagonal directions, so there is no omitted cubic slow-kinetic contribution with a different root support.

Here fast degree counts bosonic creation/annihilation factors and fast Clifford creation/annihilation factors; the full Cartan coefficient is retained. These support statements hold on a regular fixed-axis chart. They do not require equality of the root frequencies.

Residual-torus charge neutrality supplies an additional direct check on the support statement. A neutral monomial with two charged fast fields uses opposite charges of one root; a neutral monomial with three charged fast fields uses the three roots of a directed triangle. Cartan Clifford factors have zero residual charge. Thus a hidden cross-root quadratic term cannot evade the classification.

For the endpoint change
\[
(1,1,1)\longrightarrow(0,0,4),
\qquad
\Delta N=(-1,-1,+3),
\tag{C.19}
\]
at least five fast factors are needed. It follows immediately that
\[
P_4H_1P_T=0,\qquad P_4H_2P_T=0.
\tag{C.20}
\]
The first equation is the complete direct order-\(\epsilon\) zero. The second concerns the raw second coefficient; a virtual contribution still has to be included.

Let the first skew-Hermitian normal-form generator \(S_1\) have zero \(PP\) and \(QQ\) blocks and satisfy
\[
[H_0,S_1]=-H_{1,\mathrm{off}},
\quad H_{1,\mathrm{off}}=PH_1Q+QH_1P.
\tag{C.21}
\]
No order-\(\epsilon\) unitary inside \(P\) is applied. At the crest, \(P H_fP=4cP\), and the canonical second coefficient is
\[
K_2=P H_2P
-P H_1Q(H_f-4c)^{-1}QH_1P.
\tag{C.22}
\]
The additional Weyl term
\[
\frac{1}{2i}\bigl(\{H_0,S_1\}-\{S_1,H_0\}\bigr)
\tag{C.23}
\]
has zero \(PP\) block: \(P\) is constant in occupation labels, \(H_0\) is block diagonal, and \(S_1\) and its derivatives are block off diagonal. This is precisely the convention and argument in [the second-order calculation][second].

For two \(H_1\) vertices to supply (C.19), their only possible maximal-degree changes are
\[
C:\ (-1,-1,+1),\qquad
B:\ (0,0,+2).
\tag{C.24}
\]
Two triangular terms have even rootwise parity and cannot give (C.19). Two rootwise quadratic terms have insufficient degree. Lower-degree terms cannot provide five factors. Thus (C.24) exhausts the possibilities, including the fermionic and Cartan cases.

All five factors in (C.24) must be external. A fast contraction would leave at most three and could not connect the endpoints. Consequently the two complete even monomials commute in the selected endpoint matrix element. This statement includes a Cartan-root pair term: \(C\) is even and carries no Cartan generator, and all target-root factors in this maximal component are creators. No sign or Cartan expectation is suppressed.

At the crest, the two intermediate energies are \(2c\) and \(6c\). They belong to \(Q\), by (C.15). With the full polarization matrix products written as \(BC\) and \(CB\), their contribution to (C.22) is
\[
-P_4\left(\frac{BC}{-2c}+\frac{CB}{2c}\right)P_T=0.
\tag{C.25}
\]
The cancellation holds separately for every pair of complete monomials and therefore after summing all degeneracies, both triangle orientations, and all coherent Cartan data. Together with (C.20) and (C.23), it proves
\[
\boxed{P_4K_1P_T=0,\qquad P_4K_2P_T=0.}
\tag{C.26}
\]
The adjoint blocks also vanish.

There is a stronger local statement. Put \(F=a+b+c\), so the two retained fast energies are \(F\) and \(4c\). The symmetric canonical second-order formula uses
\[
\frac12\sum_m (H_1)_{4m}(H_1)_{mT}
\left(\frac1{F-E_m}+\frac1{4c-E_m}\right).
\tag{C.27}
\]
For the two orders in (C.24), \(E_m=2c\) and \(E_m=F+2c\), respectively. Their coefficient sum is
\[
\frac12\left[
\frac1{F-2c}+\frac1{2c}
-\frac1{2c}+\frac1{2c-F}
\right]=0.
\tag{C.28}
\]
Thus the direct canonical off-diagonal coefficient is identically zero in a sufficiently small regular neighborhood of the crest, in the stated frame and dressing convention. This is stronger than a pointwise zero at the minimizing shape.

The energy-dependent Feshbach expression at a free parameter \(z\) instead contains denominators \(z-2c\) and \(z-F-2c\); their sum is proportional to \(2z-F-4c\). It need not vanish off the midpoint energy. That expression must not be confused with the energy-independent, Hermitian canonical coefficient (C.27).

## Complete third-order specification

For use in an actual next calculation, the canonical third coefficient can be specified without deleting its internal or derivative terms. The following formula is a bookkeeping identity, not an evaluation of its matrix or a new nonvanishing result.

For fixed occupation-label blocks, write
\[
D_1=PH_1P+QH_1Q,\qquad V_1=PH_1Q+QH_1P,
\qquad
\mathcal O(A)=PAQ+QAP.
\tag{C.29}
\]
Use the Weyl convention
\[
[A,B]_\star=[A,B]+\epsilon\,\mathcal M_1(A,B)+O(\epsilon^2),
\qquad
\mathcal M_1(A,B)=
\frac1{2i}\bigl(\{A,B\}-\{B,A\}\bigr).
\tag{C.30}
\]
The complete second off-diagonal generator satisfies
\[
[H_0,S_2]=-
\left(\mathcal O(H_2)+[D_1,S_1]
+\mathcal M_1(H_0,S_1)\right),
\qquad PS_2P=QS_2Q=0.
\tag{C.31}
\]
All terms on the right are block off diagonal. The ordinary commutator \([V_1,S_1]\) is block diagonal and therefore does not enter (C.31). The cluster gap (C.16) makes the homological equation well defined locally. In particular (C.31) includes the full subprincipal matrices on both retained branches **and** on the complementary intermediate space.

Conjugating by
\(\exp_\star(\epsilon S_1+\epsilon^2S_2+\cdots)\)
in the convention \(e_\star^{-S}\star H\star e_\star^S\) gives
\[
\boxed{
K_3=P\left[
H_3+\frac12[\mathcal O(H_2),S_1]
+\frac12[V_1,S_2]
+\frac12\mathcal M_1(V_1,S_1)
\right]P.
}
\tag{C.32}
\]
One way to verify (C.32) is to expand the three nested commutators through order \(\epsilon^3\). The terms containing \([D_1,S_1]\) and \(\mathcal M_1(H_0,S_1)\) cancel from the explicit \(PP\) expression after using (C.31), but remain inside \(S_2\). The second Weyl correction to \([H_0,S_1]_\star\), the first correction to \([H_0,S_2]_\star\), and \([H_0,S_3]\) are block off diagonal and have zero \(PP\) compression. Omitting \(S_2\)'s internal or derivative terms would therefore change (C.32).

At the crest, the nonderivative part can equivalently be checked against the familiar degenerate expression, with \(R=Q(H_f-4c)^{-1}Q\):
\[
\begin{aligned}
K_{3,\mathrm{alg}}={}&PH_3P
-PH_2RH_1P-PH_1RH_2P\\
&+PH_1RH_1RH_1P
-\frac12\left\{
PH_1R^2H_1P,\ PH_1P
\right\}.
\end{aligned}
\tag{C.33}
\]
Equation (C.33) is only the ordinary matrix-product part; (C.30)--(C.32) retain the Weyl/Berry derivative contribution as well. The folded anticommutator in (C.33) must be kept even though the direct \(T\)-to-\(P_4\) part of \(PH_1P\) vanishes: each retained branch has its own full internal matrix.

The endpoint needs five external fast factors. At order three, contractions can leave five from cubic--quartic or three-cubic products, so the two-order cancellation in (C.25) no longer disposes of all terms. The derivative products can also supply five external factors. In particular a computation of a bosonic potential tree alone would not evaluate (C.32). The following calculation evaluates and projects a selected block; the complete physical matrix and its kernel have not been computed.

There is nevertheless an exact finite reduction for evaluating this coefficient. Retain **all** neutral occupations of total number at most seven, with their full fast degeneracy and Cartan module. No larger occupation can mediate the \(T_{111}\)-to-\(P_{004}\) block of (C.32). In a three-\(H_1\) word the first intermediate lies within occupation change three of the total-three source, hence has total number at most six; the last lies within change three of the total-four target, hence at most seven. In an \(H_1\)--\(H_2\) word the sole intermediate is within change three of one endpoint and change four of the other, again giving at most seven. Folded words obey the same bounds. The fast resolvent and its coefficient derivatives preserve occupation labels in the instantaneous frame, so neither their denominators nor the Weyl terms introduce an unlisted higher occupation. Direct \(H_3\) matrix elements have no intermediate resolvent. This reduction is an exact endpoint support bound for the third coefficient, not a finite-band approximation to the actual Hamiltonian or a discarded tail estimate.

The raw \(H_3\) must still be included. For example, an order-\(\epsilon^2\) constrained-momentum term with two fast fields, one fast field, and a slow derivative acquires a degree-five order-\(\epsilon^3\) contribution when that derivative is conjugated into the oscillator frame and supplies its quadratic connection. The original quartic potential does not make the complete \(H_3\) vanish.

## Selected static third coefficient

A further exact calculation first determines the connected degree-five static bosonic normal symbol from the complete potential and orbital Gauss cubic and quartic terms. The endpoint support argument below then disposes of the remaining Clifford, frame, and Weyl contributions for this particular matrix element at full slow covector \(\xi=0\). A subsequent total-degree argument proves that the selected coefficient is independent of \(\xi\), so the static evaluation also determines it at complex slow covectors at this crest.

At unit target-root length, use the fixed spectral slice with centers displayed up to their irrelevant common translation:
\[
c_1=-\frac12e,\qquad c_2=\sqrt2\,u,\qquad c_3=\frac12e,
\qquad e\perp u,\quad |e|=|u|=1.
\tag{C.34}
\]
For the actual traceless SU(3) configuration subtract \(\sqrt2\,u/3\) from each displayed center. Every root difference and commutator below is unchanged. Thus \(a=b=3/2\), \(c=1\). Choose orthonormal \(f,g\) perpendicular to the center plane and \(z=(f+ig)/\sqrt2\). Let \(C_{ab,r}\) and \(A_{ab,r}\) denote normalized bosonic creation and annihilation symbols of color orientation \(ab\) and polarization \(r\). The normalized source and two targets are
\[
\begin{aligned}
T_+&=C_{12,z}C_{23,z}C_{31,z}\Omega_f,\\
P_+&=\frac1{\sqrt2}C_{13,z}C_{13,u}C_{31,z}^{\,2}\Omega_f,\\
P_-&=\frac1{\sqrt2}C_{13,z}^{\,2}C_{31,z}C_{31,u}\Omega_f.
\end{aligned}
\tag{C.35}
\]
All three are highest vectors of the transverse \(\operatorname{Spin}(7)\) type \((3,0,0)\). Tensoring with the Cartan highest vector of type \((4,0,0)\) gives type \((7,0,0)\), which is admitted in \(V_{(k,k,0,0)}\) for \(k\ge7\), with multiplicity eight by (W.22) of the occupied-well calculation. This only verifies representation admission; it does not supply the missing terms of the coefficient.

Here is a reproducible polynomial specification of the calculation. For each directed root \(ab\), let \(\omega_{ab}=3/2\) on the short-root labels \(12,23\), and \(\omega_{13}=1\). In the real polarizations \(r=u,f,g\), use
\[
(t_r)_{ab}=
\frac{\kappa_{ab,r}}{\sqrt{2\omega_{ab}}}
(C_{ab,r}+A_{ba,r}),
\quad
(p_r)_{ab}=
\frac{i\sqrt{\omega_{ab}/2}}{\kappa_{ab,r}}
(C_{ab,r}-A_{ba,r}),
\tag{C.36}
\]
where \(\kappa_{12,u}=\kappa_{23,u}=3\) and every other \(\kappa\) is one. Reverse orientations have the same \(\omega,\kappa\). The real-to-null-polarization conversion is
\[
C_f=\frac{C_z+C_{\bar z}}{\sqrt2},\quad
C_g=\frac{C_z-C_{\bar z}}{i\sqrt2},\quad
A_f=\frac{A_z+A_{\bar z}}{\sqrt2},\quad
A_g=\frac{i(A_z-A_{\bar z})}{\sqrt2}.
\tag{C.37}
\]
Write \(d_{ab}=c_e^a-c_e^b\), \(v_{ab}=c_u^a-c_u^b\), and set
\[
(p_0)_{ab}=-\frac{v_{ab}(p_u)_{ab}}{d_{ab}},
\qquad
(p_1)_{ab}=-\frac{\sum_{r=u,f,g}[t_r,p_r]_{{\rm mat},ab}}{d_{ab}},
\qquad (p_0)_{aa}=(p_1)_{aa}=0.
\tag{C.38}
\]
The complete purely bosonic static cubic and quartic polynomials in this slice are
\[
\begin{aligned}
C_3&=
-\sum_{r=f,g}\operatorname{Tr}
[c_u,t_r]_{\rm mat}[t_u,t_r]_{\rm mat}
+\operatorname{Tr}(p_0p_1),\\
H_{2,B}^{[4]}&=
-\frac12\sum_{r<s}\operatorname{Tr}[t_r,t_s]_{\rm mat}^{\,2}
+\frac12\operatorname{Tr}(p_1^2).
\end{aligned}
\tag{C.39}
\]
The superscript \([4]\) specifies the degree-four normal symbol. Lower-degree ordering terms do not contribute to the connected degree-five symbol below.

For a cubic monomial \(M\), put
\[
\Delta(M)=\sum_{ab,r}\omega_{ab}
\bigl(\deg_{C_{ab,r}}M-\deg_{A_{ab,r}}M\bigr),
\qquad
S_3=-\sum_M\frac{(C_3)_M}{\Delta(M)}\,M.
\tag{C.40}
\]
Every cubic divisor is nonzero at (C.34), because the triangle inequalities are strict. The highest-degree part of a fast operator commutator is
\[
\llbracket F,G\rrbracket
=\sum_{ab,r}
\left(\partial_{A_{ab,r}}F\,\partial_{C_{ab,r}}G
-\partial_{C_{ab,r}}F\,\partial_{A_{ab,r}}G\right).
\tag{C.41}
\]
Eliminating the cubic by \(e^{-\epsilon S_3}He^{\epsilon S_3}\), the connected static bosonic degree-five coefficient is exactly
\[
F_5=
\llbracket H_{2,B}^{[4]},S_3\rrbracket
+\frac13
\llbracket\llbracket C_3,S_3\rrbracket,S_3\rrbracket.
\tag{C.42}
\]
At this degree the commutator formula needs only one contraction at each bracket. Additional contractions leave fewer than five fast fields. The connected tree has no free transverse polarization loop: any internal transverse index is fixed by its external \(z,\bar z\) contractions. The \(u,f,g\) calculation therefore gives the full transverse tensor component in (C.35), not a deletion of an independent polarization sum.

The static **fast-algebraic** Clifford terms cannot alter this pure-bosonic degree-five component. This is a commutator statement, not the assertion that fermionic intermediate states are absent. At zero slow symbol the first coefficient has the form \(C_{B,3}+Y\), where the complete Yukawa and gauge-spin part \(Y\) has bosonic degree at most one and an even Clifford coefficient; Cartan Clifford variables are included. Dividing a monomial by its nonzero fast energy shift preserves its bosonic degree. If \(X_b\) has bosonic degree \(b\), then
\[
\deg_B[C_{B,3},X_b]\le b+1,
\tag{C.42a}
\]
because the scalar bosonic cubic commutes with its Clifford coefficient and a nonzero commutator requires at least one bosonic contraction. A nested three-first-order commutator involving any \(Y\) has bosonic degree at most three: \([Y,Y]\) has degree at most two before commuting with a cubic, while \([C_{B,3},Y]\) has degree at most two before its next commutator. The alternative with two cubics and one \(Y\) has the same bound. The fermionic terms of the direct static \(H_2\) have bosonic degree at most two, so their commutators with a cubic have degree at most three; a pure bosonic quartic commuted with a degree-one Clifford vertex also has degree at most three.

This argument also covers the resonant internal part of \(Y\). A global fast normal form keeps that part \(D_1\); at third order it contributes nested terms of the form \([[D_1,S_1],S_1]\), with the same bosonic-degree bound. Thus the apparent process consisting of one bosonic cubic and two fermionic vertices with five external bosons cancels as a disconnected contribution in the full commutator/folded sum. It cannot modify (C.42). This conclusion concerns ordinary fast algebraic products; the slow Weyl and oscillator-frame terms remain separate.

Direct exact polynomial expansion of (C.36)--(C.42) gives:

| External monomial | Quartic--cubic term | Three-cubic term | Sum |
| --- | ---: | ---: | ---: |
| \(A_{12,z}A_{23,z}C_{13,z}^2C_{31,u}\) | \(8/3\) | \(-8/3\) | \(0\) |
| \(A_{12,z}A_{23,z}C_{13,z}C_{13,u}C_{31,z}\) | \(-4\) | \(8/3\) | \(-4/3\) |

These are exact rational polynomial identities; no numerical approximation or spectral discretization is used. The self-contained [symbolic certificate](rotating_well_quintic.py) constructs precisely (C.36)--(C.42), including the traceless common-center subtraction, and extracts the two coefficients. It uses SymPy's exact polynomial arithmetic. The Bose factor from the existing \(31,z\) quantum converts the second entry into
\[
\boxed{
\langle P_+,F_5T_+\rangle=-\frac{4\sqrt2}{3},
\qquad
\langle P_-,F_5T_+\rangle=0.
}
\tag{C.43}
\]
At general common scale \(c\), these coefficients scale by \(c^{-7/2}\). The two terms in the first row illustrate why even a selected output requires coherent addition.

### Completion at the static covector

The remaining terms can be checked without assuming that every connection derivative is scalar. Write the exact eliminated momentum before oscillator-frame conjugation schematically as
\[
p_e=p_0+\epsilon(B+F+D\xi),
\tag{C.44}
\]
where \(B\) is the quadratic orbital term, \(F\) the full Clifford Gauss term, and \(D\) is linear in fast bosons. The exact slice density depends only on the slow coordinates and produces only lower bosonic degrees in the terms considered here. For \(\mathcal A=U^*dU\), instantaneous-frame conjugation gives
\[
p_e'=p_0+\epsilon(B+F+D\xi)-i\epsilon^2D\mathcal A.
\tag{C.45}
\]
The remaining slow kinetic term has the usual \(\mathcal A^2\) and \(d\mathcal A\) contributions. These formulas come directly from the exact slice [gauge-momentum identity][slice], rather than a quartic-potential truncation.

At the target root, \(v_c=0\) in the fixed spectral slice. Its bosonic Gaussian width is
\[
\Gamma(d,v)=rI-\frac{vv^t}{r}.
\]
Therefore its first derivative at \(v=0\) is a scalar multiple of \(I\); the pair-creation part of every first root-\(c\) connection is a multiple of
\[
T_c^\dagger=\sum_{\alpha=1}^{8}
C_{13,\alpha}C_{31,\alpha}.
\tag{C.46}
\]
The \(zz\) and \(zu\) contractions of this trace pair are zero. Number-preserving orthogonal frame rotations preserve the trace tensor. All other root connections remain unrestricted.

The following table exhausts the possible extra contributions of five external bosons to the selected endpoint. Statements of degree refer to bosonic degree, with every Clifford coefficient still present.

| Term family | Complete endpoint argument at \(\xi=0\) |
| --- | --- |
| Raw \(H_3\) of degree five | From (C.45), its bosonic top term is the symmetrized \(BD\mathcal A\). Five external factors force the connection to create the two additional target-root quanta. It therefore contains (C.46), whose selected projection is zero. Replacing \(B\) or \(\mathcal A\) by its Clifford part lowers the bosonic degree. |
| Degree-four frame terms in \(H_2\) | They are products \(\mathcal A_r\mathcal A_s\) and \(p_{0,r}D_r\mathcal A_s\). A commutator with the cubic can reach degree five only with one contraction. Occupation support then leaves an untouched target-root trace pair. If both connection factors are on \(c\), the Leibniz commutator consumes at most one factor and leaves the other trace pair. A target pair carried by \(p_{0,c}D_c\) instead has zero coefficient because \(p_{0,c}=0\). |
| \(d\mathcal A\), density, and ordering terms of degree at most two | Their fast commutator with a cubic has degree at most three. This includes second derivatives of \(\Gamma\); no assertion that those second derivatives are scalar is needed. |
| \(\mathcal M_1(V_1,S_1)\) | The bosonic cubic is independent of \(\xi\), and the additional quadratic first-order term \(B_2(q,\xi)\) is linear in \(\xi\). At \(\xi=0\), only \(\partial_\xi B_2\) times a \(q\)-derivative of \(C_3\) or its energy-divided analogue can supply five bosons. Derivatives of the cubic divisor do not change the target-pair support. The required pair is the first connection (C.46), or the zero \(p_{0,c}D_c\) pair. A \(q\)-derivative of \(B_2\) is zero at this covector. Clifford alternatives have insufficient bosonic degree. |
| The derivative part of \(S_2\) | In \(\mathcal M_1(H_0,S_1)\), the scalar kinetic transport term carries \(\xi=0\). The remaining derivative is \(\partial_qH_f=\sum_s(\partial_q\omega_s)N_s\), diagonal in occupation. The relevant insertion has form \(N_sB_c\), where \(B_c\) is the pure trace-pair creator. Endpoint support forces the cubic to create its target-root leg, so it cannot contract directly with this pair. Commuting the cubic with \(N_s\) leaves the trace pair intact. Clifford terms obey the degree bound (C.42a). |
| Higher Weyl correction to \([H_0,S_1]_\star\), and \([H_0,S_3]\) | Their \(PP\) blocks vanish for the constant occupation-label projection. This is the same block argument used in (C.23) and the derivation of (C.32). |

In particular the Moyal terms do not differentiate a trace creator into a traceless \(zu\) pair at this covector. The place where a second connection derivative occurs directly has too low a bosonic degree. This is the distinction needed to complete the calculation.

For the algebraic cubic calculation, eliminating all off-energy cubics rather than only the \(PQ\) blocks changes the first generator only inside \(Q\). Its \(PP\) effect through second order is zero. A possible third-order internal \(P\) change commutes with the common \(H_0=4c\) at the crest. Thus the selected on-crest coefficient agrees with the canonical convention (C.21); no neighborhood agreement for the third coefficient is asserted.

Combining the table, the full Clifford degree argument, and (C.43) gives the selected **complete static** result
\[
\boxed{
\left.\langle P_+,K_3T_+\rangle\right|_{\xi=0}
=-\frac{4\sqrt2}{3c^{7/2}},
\qquad
\left.\langle P_-,K_3T_+\rangle\right|_{\xi=0}=0.
}
\tag{C.47}
\]
The common Cartan factor is arbitrary in this selected calculation; the extremal choice in the representation discussion is one available physical projection. The symbolic arithmetic and the support exclusions have been independently reviewed.

For the frozen multiplication tensor, the result observes an entire transverse extremal source type, not just one chosen highest vector. The full triangle fiber in either circulation has maximal first transverse weight seven. Saturation forces all three fast factors to be highest bosonic vectors and the Cartan factor to be its unique type \((4,0,0)\). Thus \(\tau=(7,0,0)\) occurs exactly once per circulation in the **complete** source fiber. Reverse all color arrows and use the same phases as (C.35). Compensated conjugation exchanges the two source copies with a minus sign and exchanges the two target copies with the same minus sign. The selected two-by-two block is therefore
\[
\left.K_3\right|_{\{T_+,T_-\}\to\{P_+,P_-\},\,\tau,\,\xi=0}
=-\frac{4\sqrt2}{3c^{7/2}}\,
I_{\mathbb C^2}\otimes I_{V_\tau}.
\tag{C.48}
\]
Schur's lemma supplies the identity on \(V_\tau\), and (C.47) supplies both scalar entries. No hidden fermionic source multiplicity exists on this maximal face. The eight parent restriction copies can be represented by the nonzero Cartan projections
\[
Q\!\left[
(e_1\wedge e_2)^{k-7}
(e_1\wedge z)^r(e_2\wedge z)^{7-r}
\right],
\qquad 0\le r\le7.
\tag{C.49}
\]
They realize \(\det^{k-7}\otimes\operatorname{Sym}^7\) of the center plane. Thus \(U(g_\pi)=-I\) on all eight. Since compensated conjugation on both source and target is minus the orientation exchange, the physical \(C=\chi\) vectors are the matching combinations \(T_++\chi T_-\) and \(P_++\chi P_-\). Before the additional isosceles condition, (C.48) gives selected Gram matrix \(32/(9c^7)\) times the identity on these eight parent copies.

The disconnected isosceles condition can also be paid for this specific tensor. Because \(a=b\ne c\), the additional geometric stabilizer is the endpoint transposition \(w=(13)\), compensated by a rotation through \(\pi\) in the \((e_1,f_0)\) plane, where \(f_0\in W\) is perpendicular to \(z\). With the canonical vacuum convention used in [the physical crossing analysis][higher], this operation exchanges the two source circulation vectors and the two target orientation vectors with the same positive sign. On a physical \(C=\chi\) combination its fast/Cartan action is therefore \(\chi\,S_{f_0}^{\otimes7}\). On the parent copy (C.49) its action is
\[
(-1)^{k-7+r}S_{f_0}^{\otimes7}.
\tag{C.50}
\]
Exactly four values of \(r\) satisfy \((-1)^{k-7+r}=\chi\). They give nonzero physical point values at the isosceles crest, and (C.48) restricts to the same positive Gram matrix on that four-dimensional multiplicity space. The connected \(H\) condition is already supplied by the intertwiner. Generic scalene patches have no extra endpoint stabilizer and admit the eight-copy body space.

This is an injective selected observation of the complete **static extremal** source type in either \(C\) sign. It does not assert that the type is preserved by the actual internal transport, that other transverse source types are observed, or that the full operator after high-angular quantization is determined by this frozen multiplication tensor alone. The next argument addresses the covector dependence of the symbol itself.

### Independence of the slow covector

The static limitation on the **selected symbol value** can be removed by a filtration of the complete exact-slice symbol. Give degree one to each fast bosonic creation or annihilation factor, each real Clifford generator in both the fast and Cartan modules, and each component of the slow covector \(\xi\). Smooth functions of the slow base have degree zero. Work before angular quantization. The exact density-conjugated and instantaneous-frame Hamiltonian satisfies
\[
\deg H_j\le j+2,\qquad 0\le j\le3.
\tag{C.51}
\]
For the gauge kinetic part this follows directly from (C.45): \(p_0\) has degree one; \(B\), \(F\), and \(D\xi\) have degree at most two; and \(D\mathcal A\) has degree at most three. Squaring gives degrees \(2,3,4,5\) in the four successive orders. The quartic potential, linear-coordinate Yukawa term, slow kinetic term, oscillator connection, density terms, and Weyl ordering satisfy the same or lower bounds. For example, \(H_1\)'s bosonic pieces have \((\text{bosonic degree},\xi\text{-degree})=(3,0)\) or \((2,1)\); the possible highest pieces of \(H_2\) have \((4,0),(3,1),(2,2)\). All Clifford factors are counted, including the Cartan generators in mixed Yukawa terms.

All these symbols are even in total Clifford parity. The highest graded products of two such symbols commute. Consequently an ordinary fast commutator requires a bosonic CCR or a Clifford contraction and lowers total degree by at least two:
\[
\deg[A,B]\le\deg A+\deg B-2.
\tag{C.52}
\]
The \(r\)-th slow Moyal coefficient instead contains a total of \(r\) differentiations in \(\xi\), so it has degree at most \(\deg A+\deg B-r\). Differentiation in the slow base does not raise degree.

For the first normal form, eliminate all off-energy first-order monomials, retaining the complete energy-diagonal part \(D_1\). The quadratic fast Hamiltonian preserves this filtration, and its monomial energy shifts are independent of the common scalar slow kinetic symbol. Dividing by a nonzero shift therefore gives a smooth first generator \(\widetilde S_1\) of degree at most three. At a regular shape, every triangular cubic shift is nonzero; the rootwise quadratic terms have shifts zero or \(\pm2r\), and the zero-shift terms are retained.

Apply the full slow-Weyl BCH expansion of
\(e_\star^{-\epsilon\widetilde S_1}\star H\star
e_\star^{\epsilon\widetilde S_1}\).
Its order-three coefficient has total degree at most five. In particular, ordinary terms such as \([H_2,\widetilde S_1]\) and the nested first-order commutators have degree at most five by (C.52); the first Moyal terms have degree at most \(3+3-1=5\); and the second Moyal correction involving \(H_0,\widetilde S_1\) has degree at most \(2+3-2=3\). Thus the bound includes slow derivatives and all Clifford contributions:
\[
\deg \widetilde K_3\le5.
\tag{C.53}
\]

No degree assignment to the infinite occupation projector is needed to compare this calculation with the canonical cluster convention. After the global first step, \(D_1\) is fast-energy diagonal and therefore \(P\)-block diagonal by the complete cluster gap. The following order-\(\epsilon^2\), \(P\)-off-diagonal correction changes the order-three \(PP\) block only by \([D_1,S_2]\) and the first Moyal correction involving \(H_0,S_2\); both are \(P\)-off diagonal. The first global generator differs from (C.21) only inside \(Q\). A relative \(P\) change needs two \(PQ\) legs and that additional \(QQ\) insertion, so its \(PP\) block vanishes through order two. At order three its ordinary commutator with the common \(PH_0P\) vanishes on the crest. Hence (C.53) determines the same on-crest \(K_3\) as (C.32), for arbitrary \(\xi\).

The occupation-distance argument applies to the **whole decorated block**. Between \(T_{111}\) and \(P_{004}\), at least
\[
|0-1|+|0-1|+|4-1|=5
\]
charged fast factors are required. Each bosonic or fast fermionic creation/annihilation factor changes the occupation of one root by one. A Cartan Clifford generator and a slow covector factor change no root occupation. Under (C.53), a nonzero matrix element therefore has no degree left for either. Consequently, on the entire decorated on-crest cluster,
\[
\boxed{
P_4K_3(q,\xi)P_T
=\mathsf M_3^{\mathrm{fast}}(q)\otimes I_{\mathcal F_C},
}
\tag{C.53a}
\]
independently of \(\xi\). Both circulation orientations and every fast Bose/Fermi decoration are included. The leading block also preserves fast fermion parity separately, since there is no remaining Cartan Clifford generator. This is a structural reduction of the full matrix. The supersymmetry argument below determines a compulsory kernel; a residual scalar multiplicity block and the actual transported kernel remain undetermined.

For the pure-bosonic selected endpoints, all five factors must be bosonic, so (C.47) determines the corresponding entry of (C.53a):
\[
\boxed{
\langle P_+,K_3(q_*,\xi)T_+\rangle
=-\frac{4\sqrt2}{3c^{7/2}},
\qquad
\langle P_-,K_3(q_*,\xi)T_+\rangle=0
}
\tag{C.54}
\]
for every real \(\xi\), and by the same polynomial identity for every complex \(\xi\) in the local analytic symbol chart. Here \(q_*\) is the specified isosceles regular crest; the statement does not require the slow kinetic energy to be positive or characteristic at that point. It is an identity of the unreduced complete symbol before angular quantization.

The degree argument and the comparison of conventions have been independently reviewed. It pays the complex-covector evaluation of this selected matrix element. It does **not** assert that the actual matched well field arrives in this source type, that this type is preserved by internal transport, or that the full physical channel map has trivial kernel. Passing from this local symbol to the high-angular reduced propagation and then to the same candidate's outgoing amplitudes still requires those operator and matching steps. No lower radiation bound is inferred from (C.54).

## Supersymmetry forces a leading vertex kernel

The full leading kernel is constrained more strongly than representation admission alone suggests. The exact physical supercharges imply that (C.53a) intertwines the sixteen leading fast supercharges. This forces a large kernel of the **actual complete third-order vertex**, even though the selected tensor (C.54) is nonzero.

### Effective charge identity

Normalize the exact local physical supercharges by the same occupied-well scaling as the Hamiltonian. In the exact slice of [the charge calculation][slice], their leading term is
\[
Q_{\alpha,0}=Q_{\alpha,f}+\Theta_{\alpha,C}\cdot\xi,
\qquad \alpha=1,\ldots,16.
\tag{C.55}
\]
Graded tensor signs are understood. The fast charge preserves each root occupation and both circulation sectors: its square on the neutral space is the fast Hamiltonian, and its rootwise oscillator terms exchange a bosonic and a fermionic quantum at the same root energy. The Cartan term changes no fast occupation. Thus \(Q_{\alpha,0}\) preserves \(P_T,P_4,Q\).

The exact slice charge contains the fast terms \(\theta_f p_f\), \(\theta_f ct\), the slow term \(\theta_C\xi\), and at the next order \(\theta t^2\), \(\theta_f tp_f\), \(\theta_f t\xi\), and the cubic Clifford Gauss term. Oscillator-frame conjugation supplies terms such as \(\theta_f D\mathcal A\) one order later. With the total degree used in (C.51), the raw coefficients satisfy
\[
\deg Q_{\alpha,j}^{\rm raw}\le j+2,\qquad j=0,1,2.
\tag{C.56}
\]
The charges are Clifford-odd and the dressing generators are Clifford-even, so their highest graded products still commute. The ordinary commutator degree bound (C.52) therefore applies. The global first dressing gives effective first and second charge coefficients of degree at most three and four, respectively, including their slow Weyl terms.

Choose the Hamiltonian dressing to remove \(PQ\) entries through the order needed below. At leading order \(Q_{\alpha,0}\) is \(P\)-block diagonal. At order one of the exact local identity \([H,Q_\alpha]_\star=0\), the gapped \(PQ\) equation then forces the first effective charge to be \(P\)-block diagonal as well. The following order-\(\epsilon^2\) Hamiltonian generator changes the \(PP\) second charge only by \(P[Q_{\alpha,0},S_2]P=0\). Thus the degree bounds really hold on the complete effective \(PP\) charge, without assigning polynomial degree to an occupation projector:
\[
\deg q_{\alpha,1}\le3,\qquad
\deg q_{\alpha,2}\le4.
\tag{C.57}
\]
The endpoint needs five charged fast factors. Consequently
\[
P_4q_{\alpha,1}P_T=0,\qquad
P_4q_{\alpha,2}P_T=0
\tag{C.58}
\]
as identities in a regular neighborhood, including every fast and Cartan decoration.

Take the order-three \(P_4P_T\) block of the fully dressed identity
\([K,q_\alpha]_\star=0\). Every product or slow-Weyl term involving lower off-diagonal coefficients vanishes: \(K_1,K_2,q_{\alpha,0},q_{\alpha,1},q_{\alpha,2}\) are all block diagonal between \(T\) and \(P_4\), and their derivatives retain that property. The two remaining ordinary terms are
\[
[K_3,q_{\alpha,0}]_{4T}
+[H_0,q_{\alpha,3}]_{4T}=0.
\tag{C.59}
\]
On the crest, \(PH_0P=(4c+\tfrac12|\xi|^2)P\), so the second commutator is zero. A Moyal term involving \(q_{\alpha,3}\) first appears at order four and cannot change this conclusion. Since (C.53a) is even and scalar on the Cartan module, it commutes with the Cartan part of (C.55). Therefore
\[
\boxed{
\mathsf M_3^{\rm fast}Q_{\alpha,f}^{T}
=Q_{\alpha,f}^{4}\mathsf M_3^{\rm fast},
\qquad \alpha=1,\ldots,16.
}
\tag{C.60}
\]
This is obtained from the actual supercharges and the complete isolated cluster. It is not a supersymmetry assumption imposed on a selected bosonic truncation.

### Complete Clifford multiplicity

The neutral fast square in [the exact slice][slice] is independent of the chosen unit spinor. Polarization gives, on the fast energy \(4c>0\),
\[
\{Q_{\alpha,f},Q_{\beta,f}\}
=2(4c)\delta_{\alpha\beta}I.
\tag{C.61}
\]
The normalized fast charges generate the complex Clifford algebra on sixteen generators. Its irreducible module \(\mathcal S\) has dimension \(256\).

Let \(H=\operatorname{Spin}(7)\) fix the center plane and write
\[
W=(\mathbf1\oplus\mathbf7)_{\bar0}\oplus\mathbf8_{\bar1},
\qquad V=\mathbf1\oplus\mathbf7.
\tag{C.62}
\]
The sixteen charge generators restrict to two copies of the Spin(7) spinor \(\mathbf8\). Their Clifford spin module consequently restricts as
\[
\mathcal S\big|_H\simeq W^{\otimes2}.
\tag{C.63}
\]
For example, each eight-generator Clifford factor has spin module
\(\mathbf1\oplus\mathbf7\oplus\mathbf8\) under this Spin(7) embedding; the two factors give (C.63). Spin(7) is connected and simply connected, so there is no additional scalar character.

The complete fast source and target spaces, before tensoring with Cartan, are
\[
\mathcal F_T^{\rm fast}=2W^{\otimes3},\qquad
\mathcal F_4^{\rm fast}
=\bigl(\operatorname{Sym}_{\rm gr}^{2}W\bigr)^{\otimes2}.
\tag{C.64}
\]
Here the two source copies are the two circulation orientations. The target retains both two-quantum orientation sectors and all Bose/Fermi decorations. Its one-orientation two-quantum space obeys the exact graded identity
\[
\operatorname{Sym}_{\rm gr}^{2}W\simeq V\otimes W.
\tag{C.65}
\]
Indeed its even part is
\[
\operatorname{Sym}^2(\mathbf1\oplus\mathbf7)
\oplus\Lambda^2\mathbf8
=2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27},
\]
and its odd part is \((\mathbf1\oplus\mathbf7)\otimes\mathbf8\); these are exactly the even and odd parts of \(V\otimes W\).

Factoring the unique Clifford module from (C.64), with the residual Spin(7) action on the Clifford multiplicity spaces, gives
\[
\mathcal F_T^{\rm fast}\simeq\mathcal S\otimes(2W),
\qquad
\mathcal F_4^{\rm fast}\simeq\mathcal S\otimes V^{\otimes2}.
\tag{C.66}
\]
Equations (C.60) and Spin(7) covariance then force
\[
\boxed{
\mathsf M_3^{\rm fast}=I_{\mathcal S}\otimes m_3,
\qquad
m_3:2W\longrightarrow V^{\otimes2}.
}
\tag{C.67}
\]
This factorization follows from the commutant of the actual Clifford action; it is not the removal of a fermionic degeneracy by hand.

Now
\[
2W=2\mathbf1\oplus2\mathbf7\oplus2\mathbf8,
\qquad
V^{\otimes2}
=2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}.
\tag{C.68}
\]
There is no target \(\mathbf8\). Hence the entire residual spinor source is killed:
\[
\boxed{
\mathcal D
:=
\mathcal S\otimes(2\mathbf8)
\subset\ker\mathsf M_3^{\rm fast},
\qquad \dim\mathcal D=256\cdot16=4096.
}
\tag{C.69}
\]
The total fast source dimension is \(2\cdot16^3=8192\), so this is a compulsory half-dimensional leading-vertex kernel. All Cartan states tensor with it. The subspace is characterized by the joint leading Clifford and residual Spin(7) action; a change of compatible frame conjugates it rather than changing its meaning.

At the specified isosceles crest, and by continuity on a sufficiently small regular crest neighborhood, there is also a precise reduction of the remaining rank question. The observed pure-bosonic fast type \((3,0,0)\) can only arise from the unique highest type \((2,0,0)\) of \(\mathcal S=W^2\) tensored with the residual \(\mathbf7\). Its two source copies are exactly the two circulation copies used in (C.48). Their selected rank two therefore makes the residual two-by-two \(\mathbf7\) matrix invertible. Only the residual scalar two-by-two matrix remains unknown:
\[
\operatorname{rank}\mathsf M_3^{\rm fast}
=3584+256r,\qquad
\dim\ker\mathsf M_3^{\rm fast}
=4608-256r,\qquad r\in\{0,1,2\}.
\tag{C.70}
\]
In particular the fast kernel has dimension at least \(4096\), even though the extremal observed block is injective.

### Canonical projector

The compulsory kernel can be specified directly from the actual fast charges, without choosing an abstract tensor factorization. Let \(J_A^{\rm fast}\) be the Spin(7) generators on the complete triangle fast fiber. Normalize the charges in (C.61) and let \(S_A^Q\) be their canonical Clifford spin lift: it is the quadratic Clifford operator inducing on those sixteen normalized charges the same Spin(7) transformation as \(J_A^{\rm fast}\). This characterization fixes the convention without an arbitrary sign in a gamma-matrix formula. Define the residual generators and their Casimir by
\[
\Sigma_A=J_A^{\rm fast}-S_A^Q,
\qquad C_{\rm sup}=\sum_A\Sigma_A^2,
\tag{C.71}
\]
using Hermitian-generator normalization. The \(\Sigma_A\) commute with every fast charge and with the charge spin lift; they form the residual Spin(7) action on the Clifford multiplicity module \(2W\).

In the convention where the vector Casimir is six, the only eigenvalues of \(C_{\rm sup}\) on the complete triangle fiber are
\[
0\quad(\mathbf1),\qquad
6\quad(\mathbf7),\qquad
\frac{21}{4}\quad(\mathbf8).
\]
It follows that
\[
\boxed{
P_{\mathcal D}(q)
=\frac{16}{63}\,
C_{\rm sup}(q)\bigl(6I-C_{\rm sup}(q)\bigr)
}
\tag{C.72}
\]
is the exact orthogonal projector onto the 4096-dimensional submodule (C.69). The polynomial is zero on the scalar and vector multiplicities and one on the spinor multiplicity. Compatible frame changes conjugate the actual charges, their spin lift, and this projector together. Canonical color conjugation preserves the projector, and it is covariant under Weyl chart changes.

The compulsory kernel is not wholly removed by the ordinary physical projection. In the grading compatible with (C.62)--(C.66), the residual spinor \(\mathbf8\) is odd and
\[
\mathcal S_{\bar1}\big|_H=4\mathbf8\oplus2\mathbf{48}.
\]
Consequently \(\mathcal S\otimes\mathbf8\) contains four even \(H\)-singlets in each circulation, from \(\mathbf8\otimes\mathbf8\supset\mathbf1\). Tensor with an even Cartan Spin(9) singlet in \(44\otimes44\), and use the unique \(H\)-singlet of \(V_{(k,k,0,0)}\), fixed by the center-plane \(\pi\) rotation. Compensated conjugation exchanges the two circulation singlet spaces and squares to one on these even vectors. Both physical conjugation signs therefore have nonzero body data in the compulsory kernel. Generic scalene crest patches can be Weyl-saturated over disjoint copies. This establishes physical admission of the leading kernel, not an actual field or a choice of nonzero point value on every enhanced-symmetry stratum.

### Transport scope

**Subsequent calculation.** The explicit projector (C.72) has now been tested in the complete actual first transport: see [the covariant defect](dark-band-transport.md). The actual rotating well orbit retains a physically admitted nonzero parallel dark subspace, whereas [actual anisotropic shape trajectories](shape-transport-kernel.md) with sufficiently small nonzero radial velocity have no physical leading amplitude that stays in this compulsory subspace throughout a local interval. The latter uses a complete dynamical jet, quaternionic reflection closure and the retained charge-module representation. It is not a determination of the remaining scalar block in (C.70), a complex forbidden passage, or the full matching kernel. The following paragraph records the starting scope of this continuation.

Equations (C.69) and (C.72) decide a nontrivial part of the full **leading local vertex kernel**. They do not construct an exact nonradiating core field. The next calculation is specifically whether the actual triangle-band transport preserves this \(P_{\mathcal D}(q)\), including its base derivative, the full Cartan coupling, and the actual angular dynamics. Higher canonical coefficients and other outgoing routes also remain. The same matched core data must be tested against those operators. Treating \(\mathcal D\) as an invariant physical channel without proving that statement would recreate the gap this calculation is intended to expose.

## Scope and next coefficient

The regular \(P_4\) crest is therefore not reached by a direct first- or second-order canonical vertex. Order \(\epsilon^3\) is the first direct order not excluded by this result. Products of three cubic terms, cubic--quartic terms, the complete retained internal matrices, and Weyl/Berry derivatives can contribute there. This is a different event from the previously computed equilateral \(D_{220}\)-to-\(P_{004}\) process in [higher-pair crossing][higher]; that process starts with a different occupation and a different complete resonant cluster.

The zeros (C.26)--(C.28) are identities on the full ordered neutral fiber. Hence imposing physical parity, ordinary Spin(9) type, Weyl covariance, or a charge-conjugation sign cannot turn these zero blocks into nonzero ones. Conversely, a nonzero third coefficient on an ordered fiber would still need those physical projections, compatible endpoint dressing, and the actual internal transport. A selected nonzero coefficient alone would not prove that the same core candidate has a nonzero outgoing amplitude.

The useful reduction is now concrete: the high-angular triangle well has a finite regular escape crest with a complete isolated fast cluster; its first two direct coefficients vanish coherently; and its third coefficient has a nonzero selected physical tensor and the full structural reduction (C.53a). The next task is to compute the remaining scalar multiplicity block and determine whether actual triangle-band transport and higher vertices preserve the explicit projector (C.72), then connect the same resulting field to the exact SU(2) spectral channels. The common matching kernel and the question of an upper bound on SU(3) positive point spectrum remain open.

[graph]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-neutral-graph-rotation-obstruction.md
[pair]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/equilateral-pair-transfer.md
[second]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/second-order-crossing-vertex.md
[higher]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/higher-pair-crossing.md
[subprincipal]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/regular-band-subprincipal.md
[cartan]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-cartan-fast-cost.md
[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex

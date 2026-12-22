# Gauge projection and the positive point count

Date: 2026-10-27. Source snapshot: `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`, unit `research/bfss-higher-rank-excited-states`. Status: a new analytic deduction from explicitly identified inherited estimates, awaiting independent review. The source entry and the target problem-attempt workflow were read in full. No source repository was modified.

## Result

Let \(H_2\) be the specified physical relative SU(2) BFSS Hamiltonian, including the entire Clifford module and every rotation type. Write

\[
P_M^{\mathrm p,+}=\mathbf1_{(0,M]}(H_2)P_{\mathrm p}(H_2),
\qquad N_2^+(M)=\operatorname{rank}P_M^{\mathrm p,+}.
\]

Using the inherited quantitative positive-eigenvector moment estimate, the exact gauge projection improves the previously available count to

\[
\boxed{N_2^+(M)\le C_\eta(1+M)^{36+\eta}
\quad\text{for every fixed }\eta>0.}
\tag{1}
\]

This counts full physical eigenvector multiplicity, including magnetic and Clifford multiplicities. It is not merely a count of distinct energies, angular labels, or supermultiplets. All constants are finite but unevaluated. In particular this is not a numerical enumeration certificate.

For the full SU(2) reducing sum whose ordinary rotation types have no physical scalar channel, the stronger inherited coercivity gives the endpoint

\[
\boxed{N_{2,\mathrm{closed}}(M)\le C(1+M)^{36}.}
\tag{2}
\]

The endpoint exponent 36 is not asserted for the unrestricted positive point spectrum.

The new capture lemma also has an unconditional finite-rank form. On the gauge-invariant space of nine adjoint copies of SU(\(N\)), with any finite unitary fiber \(F\),

\[
\boxed{\operatorname{Tr}_{\mathrm{phys}}
\bigl[\chi_R e^{\Delta/K^2}\chi_R\bigr]
\le C_N\dim F\,(RK)^{8(N^2-1)},\qquad RK\ge1.}
\tag{G1}
\]

All singular stabilizer strata are retained. This auxiliary statement does not assume a BFSS eigenvector exists, and does not supply higher-rank eigenfunction moments. Its proof and conditional counting transfer appear below.

There are two direct consequences. First, for every fixed \(s\ge0\) and \(\varepsilon>0\),

\[
\boxed{\|\rho^sP_M^{\mathrm p,+}\|
\le C_{s,\varepsilon}(1+M)^{s+19+\varepsilon},
\qquad \rho=(1+|X|^2)^{1/2}.}
\tag{3}
\]

Second, the full rank-three geometric threshold set is \(\Theta_3=\{0\}\cup\mathcal P_2\), so every sufficiently large dyadic band \([M,2M]\) contains a closed interval \(I_M\) with

\[
\boxed{|I_M|\ge c_\eta M^{-35-\eta},\qquad
\operatorname{dist}(I_M,\Theta_3)\ge c_\eta M^{-35-\eta}.}
\tag{4}
\]

In the inherited smooth complete-child current construction, its scalar positive margin on such an interval can therefore be at least \(c_\eta M^{-71-2\eta}\). Its continuous compact-average time and physical resolvent norm remain uncontrolled. The new statements neither construct a higher-rank eigenvector nor bound the positive point spectrum above.

## Provenance and scope of the input

The following inputs are used from the fixed source snapshot. They are inherited research claims, not newly independently verified results in this note.

1. [SU(2) point band energy budget](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-point-band-energy-budget.md), equation (2), gives for every fixed \(q>0\)

   \[
   H_2\psi=E\psi,\quad E>0
   \quad\Longrightarrow\quad
   \|\rho^q\psi\|\le C_q(1+E)^{q+1}\|\psi\|.
   \tag{5}
   \]

   This is uniform over the complete positive point band. Its proof includes the low ordinary types. Its constants may depend on the fixed positive-point floor established there. They need not be uniform in \(q\).

2. [SU(2) closed-channel coercivity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-closed-channel-coercivity.md), equation (3), gives on the entire physical closed sum

   \[
   \tfrac12\|\nabla u\|^2+V_4[u]+\|\rho^{1/2}u\|^2
   \le Cq_2[u].
   \tag{6}
   \]

   The closed sum consists of ordinary types absent from
   \([L^2(\mathbb R^9)\otimes(44\oplus84\oplus128)]^{\mathbb Z_2}\), with the actual pair-Weyl action. This inherited result also gives compact resolvent and a positive lower bound on that entire sum.

3. [Fixed-rank regular energy window](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/fixed-rank-regular-energy-window.md), equations (7a), (23)–(25), previously used the ambient count exponent \(81/2+\eta\) at rank two to obtain rank-three threshold-free intervals of width \(M^{-79/2-\eta}\) and scalar margin \(M^{-80-2\eta}\). The present calculation replaces that count. It does not change the current's other hypotheses or remove its compact correction.

The only additional BFSS facts used in the new counting proof are immediate from the specified operator: the SU(2) bosonic space is nine copies of its three-dimensional adjoint representation; the Clifford fiber has dimension \(2^{24}\); \(V_4\ge0\); and \(\|V_F(X)\|\le C_F|X|\). The last bound needs only finite-dimensionality and linearity of the Yukawa matrix, and no sharp value of \(C_F\).

## Gauge-invariant capture lemma

Let \(\mathscr F\) be any finite-dimensional unitary SU(2) module and set

\[
\mathscr H_{\mathrm{inv}}
=\left[L^2((\mathbb R^3)^9)\otimes\mathscr F\right]^{SU(2)}.
\]

Choose a real radial cutoff \(0\le\chi_R\le1\), supported in \(|X|\le2R\), with no dependence on the gauge or spatial orientation. For \(K>0\), define the positive trace-class capture operator

\[
A_{R,K}=\chi_R\exp(\Delta_X/K^2)\chi_R.
\tag{7}
\]

Both factors commute with the full gauge action, including its action on \(\mathscr F\). If \(R K\ge1\), then

\[
\boxed{\operatorname{Tr}_{\mathscr H_{\mathrm{inv}}}A_{R,K}
\le C\dim\mathscr F\,(R K)^{24}.}
\tag{8}
\]

The constant depends only on the fixed ambient dimension and the support convention. In particular there is no deleted singular orbit or free-action assumption.

### Exact projection

Let \(P_{\mathrm{inv}}=\int_{SU(2)}U(g)\,dg\), with Haar probability measure. The scalar kernel of (7) is

\[
\chi_R(X)\chi_R(Y)
\left(\frac{K^2}{4\pi}\right)^{27/2}
\exp\left(-\frac{K^2|X-Y|^2}{4}\right).
\tag{9}
\]

The operator is positive and trace class because the cutoff has compact support. Its invariance gives

\[
\begin{aligned}
\operatorname{Tr}_{\mathscr H_{\mathrm{inv}}}A_{R,K}
&=\operatorname{Tr}(P_{\mathrm{inv}}A_{R,K})\\
&=\left(\frac{K^2}{4\pi}\right)^{27/2}
\int_{SU(2)}\chi_{\mathscr F}(g)
\int\chi_R(X)^2
e^{-K^2|X-\operatorname{Ad}(g)X|^2/4}\,dX\,dg.
\end{aligned}
\tag{10}
\]

Taking the absolute value of the integrand and using
\(|\chi_{\mathscr F}(g)|\le\dim\mathscr F\) gives an upper bound. Trace continuity against a trace-class operator justifies the Haar integral; the resulting Gaussian integral is absolutely convergent. No sign assumption on the fermion character is made.

### Rotation integral and singular stratum

Under the adjoint map, Haar probability on SU(2) pushes forward to Haar probability on SO(3). A rotation of angle \(\theta\in[0,\pi]\) has one fixed color axis. Split the nine copies of that axis and its orthogonal plane as

\[
X=(Z,W),\qquad Z\in\mathbb R^9,\quad W\in\mathbb R^{18}.
\]

With \(s=\sin(\theta/2)\),

\[
|X-\operatorname{Ad}(g)X|^2=4s^2|W|^2.
\tag{11}
\]

Consequently the spatial integral in the absolute bound for (10) obeys

\[
\begin{aligned}
\int_{|X|\le2R}e^{-K^2s^2|W|^2}\,dX
&\le C R^9\min\{R^{18},(Ks)^{-18}\}\\
&=C R^{27}\min\{1,(R K s)^{-18}\}.
\end{aligned}
\tag{12}
\]

The value at \(s=0\) is interpreted by the first term. In particular configurations on the fixed axis are retained, rather than removed by a generic-orbit argument.

The normalized SO(3) angle density is \((2/\pi)\sin^2(\theta/2)\,d\theta\). Put \(L=R K\ge1\). The remaining scalar integral satisfies

\[
\int_0^\pi\sin^2(\theta/2)
\min\{1,(L\sin(\theta/2))^{-18}\}\,d\theta
\le C L^{-3}.
\tag{13}
\]

For \(0\le\theta\le L^{-1}\), use \(\sin(\theta/2)\le\theta/2\); this contributes at most \(C L^{-3}\). For \(\theta\ge L^{-1}\), use
\(\theta/\pi\le\sin(\theta/2)\le\theta/2\) and bound the integrand by
\(C L^{-18}\theta^{-16}\). Its integral is again at most \(C L^{-3}\). Multiplying (12) by the kernel prefactor in (10) proves (8).

The gain of three powers in the position-momentum product is the exact gauge constraint in this estimate. The calculation includes the full stabilizer strata and shows directly why their contribution does not spoil that gain. It supplies an upper bound, not a Weyl asymptotic or an optimal BFSS counting exponent.

## Fixed-rank gauge capture

The preceding elementary SU(2) calculation generalizes without a singular-orbit hypothesis. More generally, take \(d\ge2\) adjoint copies of SU(\(N\)), with \(g=N^2-1\), ambient dimension \(D=dg\), and any finite unitary fiber \(F\). On

\[
\left[L^2(\mathfrak{su}(N)^d)\otimes F\right]^{SU(N)},
\]

the same radial capture operator satisfies

\[
\boxed{\operatorname{Tr}_{\mathrm{phys}}A_{R,K}
\le C_{N,d}\dim F\,(RK)^{(d-1)(N^2-1)},\qquad RK\ge1.}
\tag{G2}
\]

For BFSS, \(d=9\), which is (G1). The constant is allowed to depend on the fixed rank. No uniform statement as \(N\to\infty\) is made.

### Root-plane integral

Repeat the exact gauge projection (10), with ambient dimension \(D\), and bound the fiber character by \(\dim F\). Because the cutoff and the adjoint metric are invariant, the remaining scalar integrand is a class function. Write an element of a maximal torus as

\[
\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_N}),
\qquad \sum_i\theta_i=0\pmod{2\pi}.
\]

Let \(r=N-1\), \(m=N(N-1)/2\), and
\(s_{ij}=|\sin((\theta_i-\theta_j)/2)|\). The real adjoint space decomposes orthogonally into a fixed Cartan subspace of dimension \(r\) and one two-dimensional rotation plane for each pair \(i<j\). In the \(d\) copies, these have dimensions \(dr\) and \(2d\), respectively. On the latter plane, the squared displacement is \(4s_{ij}^2\) times its squared norm. Enlarging the ambient ball to the product of the corresponding factor balls gives

\[
\int_{|X|\le2R}
e^{-K^2|X-\operatorname{Ad}(t)X|^2/4}\,dX
\le C_{N,d}R^D
\prod_{i<j}\min\{1,(RK s_{ij})^{-2d}\}.
\tag{G3}
\]

The real Cartan directions are included in the factor \(R^D\). At a vanishing root angle, the minimum in (G3) is one, so enlarged centralizers are included literally.

The Weyl integration formula has density proportional to
\(\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2
=4^m\prod_{i<j}s_{ij}^2\) against normalized maximal-torus Haar measure. Hence, with \(L=RK\ge1\), the dimensionless group factor is bounded by

\[
J_{N,d}(L)
\le C_N\int_{T^{N-1}}
\prod_{i<j}\left[s_{ij}^2
\min\{1,(Ls_{ij})^{-2d}\}\right]dt.
\tag{G4}
\]

For this use, the density follows directly from the conjugation map \((gT,t)\mapsto gtg^{-1}\): on each real root plane its transverse derivative is \(1-\operatorname{Ad}(t)\), whose determinant is \(4s_{ij}^2\), while on the Cartan directions its determinant is one. Dividing by the finite Weyl covering gives the normalized integration formula on the regular set. Its complement has Haar measure zero, and the bounded positive integrand extends the formula to the full integral. No neighborhood of the collision set is removed from the estimates (G4)–(G9).

For \(0\le s\le1\),

\[
s^2\min\{1,(Ls)^{-2d}\}
\le C_dL^{-2}(1+Ls)^{-(2d-2)}.
\tag{G5}
\]

For \(Ls\le1\), this follows from \(s^2\le L^{-2}\); for \(Ls\ge1\), the left side is \(L^{-2}(Ls)^{-(2d-2)}\). The constant accommodates the factor of two when replacing \(Ls\) by \(1+Ls\).

### Spanning tree and the determinant constraint

Factor out \(L^{-2m}\) in (G4), and choose any spanning tree \(\mathcal T\) on the \(N\) vertices. Each remaining factor in (G5) is at most one. Dropping the non-tree factors gives

\[
J_{N,d}(L)
\le C_{N,d}L^{-2m}
\int_{T^{N-1}}
\prod_{(i,j)\in\mathcal T}
(1+L|\sin((\theta_i-\theta_j)/2)|)^{-(2d-2)}dt.
\tag{G6}
\]

The tree-difference map

\[
\Phi_{\mathcal T}:T_{SU(N)}\longrightarrow(S^1)^{N-1},
\qquad
(e^{i\theta_i})\longmapsto
(e^{i(\theta_i-\theta_j)})_{(i,j)\in\mathcal T}
\tag{G7}
\]

is a surjective finite covering. Its kernel consists exactly of the scalar diagonal elements with determinant one, namely the center \(\mathbb Z_N\). To see surjectivity, prescribe the edge differences and reconstruct all vertex phases from one arbitrary root phase; that root phase can be chosen to make the determinant one, with exactly \(N\) choices. Equivalently its derivative is an isomorphism and its connected torus image has full dimension. Thus normalized Haar measure pushes forward to product normalized Haar. No determinant constraint is lost in using these coordinates.

The integral in (G6) therefore factorizes as

\[
\left[
\frac1{2\pi}\int_0^{2\pi}
(1+L|\sin(u/2)|)^{-(2d-2)}\,du
\right]^{N-1}.
\tag{G8}
\]

Because \(2d-2>1\), each one-dimensional integral is at most \(C_d/L\), by comparison near zero and \(2\pi\) with \((1+L\operatorname{dist}(u,2\pi\mathbb Z))^{-(2d-2)}\). Combining (G6)–(G8) gives

\[
J_{N,d}(L)\le C_{N,d}L^{-2m-(N-1)}
=C_{N,d}L^{-(N^2-1)}.
\tag{G9}
\]

Finally the Gaussian kernel and volume factor in (G3) contribute \(L^D\). Equation (G9) proves (G2). The proof treats all simultaneous root-angle collisions without a decomposition into regular and singular orbit pieces.

### Conditional higher-rank counting transfer

For any fixed rank, suppose a family of orthonormal physical vectors admits a common radial localization scale \(R_M\) and kinetic scale \(K_M\) such that

\[
\|\chi_{R_M}\psi\|^2\ge7/8,
\qquad
\|\nabla(\chi_{R_M}\psi)\|^2\le K_M^2/8.
\tag{G10}
\]

Then the Bessel argument (18)–(19) and (G1) bound its cardinality by

\[
C_N\dim F_N\,(R_MK_M)^{8(N^2-1)}.
\tag{G11}
\]

This statement includes whole magnetic multiplicities and does not require the localization estimate on coherent combinations. For a BFSS eigenvector family with \(R_M\asymp(1+M)^a\), \(a\ge1\), the same elementary localized kinetic estimate as (17) allows \(K_M\asymp R_M^{1/2}\); (G11) then gives exponent \(12a(N^2-1)\).

No such higher-rank localization exponent is established in this note. In particular substituting \(a=1+1/q\) for \(N>2\) would require a separate higher-rank counterpart of the precise inherited bound (5). The rank-two application below has that input and hence is an actual consequence at its stated provenance.

## Full positive point count

Fix \(q>0\), an energy ceiling \(M\ge0\), and \(L_E=1+M\). Let \(\psi\) be any normalized positive eigenvector with \(E\le M\). From (5), choose

\[
R=A_qL_E^{1+1/q},
\tag{14}
\]

where \(A_q\ge1\) is fixed sufficiently large, and take \(\chi_R=1\) on \(|X|\le R\). Then

\[
\|\chi_R\psi\|^2\ge\frac78.
\tag{15}
\]

Indeed the omitted squared norm is at most
\(R^{-2q}C_q^2 L_E^{2q+2}\), which becomes at most \(1/8\) by choosing \(A_q\). All constants are uniform in \(E\le M\), including its exact rotation type.

The localized eigenfunction form identity gives

\[
q_2[\chi_R\psi]
=E\|\chi_R\psi\|^2
+\tfrac12\|\nabla\chi_R\,\psi\|^2.
\tag{16}
\]

This follows first with bounded smooth compact cutoffs and then on the physical form domain. Gauge averaging does not change it because \(\chi_R\) is gauge invariant. Since \(V_4\ge0\), \(V_F\ge-C_F|X|\), and \(|X|\le2R\) on the cutoff support,

\[
\|\nabla(\chi_R\psi)\|^2\le C(L_E+R).
\tag{17}
\]

Set \(K^2=B(L_E+R)\), with a fixed sufficiently large \(B\). Fourier functional calculus and \(e^{-a}\ge1-a\) for \(a\ge0\) give

\[
\begin{aligned}
\langle\psi,A_{R,K}\psi\rangle
&=\langle\chi_R\psi,e^{\Delta/K^2}\chi_R\psi\rangle\\
&\ge\|\chi_R\psi\|^2-K^{-2}\|\nabla(\chi_R\psi)\|^2
\ge\frac34.
\end{aligned}
\tag{18}
\]

For any finite orthonormal family \(\{\psi_j\}_{j=1}^n\) of such actual eigenvectors, Bessel's inequality for the positive capture operator and (8) yield

\[
\frac34 n
\le\sum_j\langle\psi_j,A_{R,K}\psi_j\rangle
\le\operatorname{Tr}_{\mathcal H_2^{\mathrm{phys}}}A_{R,K}
\le C(RK)^{24}.
\tag{19}
\]

The bound applies across distinct eigenspaces as well as within a degenerate eigenspace. It does not presume that (5) holds with the same constant on coherent combinations of different energies.

As \(R\ge L_E\), equations (14), (17)–(19) give

\[
N_2^+(M)\le C_qR^{36}
\le C_q(1+M)^{36(1+1/q)}.
\tag{20}
\]

For any fixed \(\eta>0\), choose finite \(q\ge36/\eta\). This proves (1). Taking \(q\to\infty\) inside the constant is not legitimate, and does not prove the unrestricted endpoint.

## Closed-sum endpoint

For a normalized closed-sum eigenvector at \(E\le M\), (6) gives

\[
\int_{|X|>R}|\psi|^2\le CM/R,
\qquad \|\nabla\psi\|^2\le CM.
\tag{21}
\]

Choose \(R=A(1+M)\) and \(K^2=B(1+M)\). A radial cutoff obeys the same lower capture bound (18). Applying the full physical gauge trace (8) to a finite orthonormal family in the narrower closed sum now gives

\[
N_{2,\mathrm{closed}}(M)\le C\bigl((1+M)^{3/2}\bigr)^{24}
=C(1+M)^{36},
\]

which proves (2). No explicit value for the constant in the inherited coercivity is available here. The proof needs no heat-trace inequality, no assumption that the gauge action is free, and no replacement of physical by charged-color states.

## Weighted band and resolvent tail

Let \(\{\psi_j\}\) be an orthonormal eigenbasis of \(P_M^{\mathrm p,+}\). Using (5) at the requested weight \(s\), and (1) with count exponent \(36+2\varepsilon\),

\[
\begin{aligned}
\|\rho^sP_M^{\mathrm p,+}\|^2
&\le\|\rho^sP_M^{\mathrm p,+}\|_{\mathrm{HS}}^2\\
&=\sum_j\|\rho^s\psi_j\|^2
\le C_{s,\varepsilon}(1+M)^{2s+38+2\varepsilon}.
\end{aligned}
\tag{22}
\]

This proves (3). In particular

\[
\|\rho^{3/2}P_M^{\mathrm p,+}\|
\le C_\varepsilon(1+M)^{41/2+\varepsilon}.
\tag{23}
\]

For the inherited adapted child generator satisfying
\(\|A_2u\|\le C(\|\rho Q_\alpha u\|+\|u\|)\), the charge preserves the complete point band and has norm at most \(\sqrt M\) there. Hence the same exponent gives

\[
\|A_2P_M^{\mathrm p,+}\|
\le C_\varepsilon(1+M)^{41/2+\varepsilon}.
\tag{24}
\]

This improves the inherited exponent \(59/2\) in both of those band factors. The fixed ground projection can be added at weight \(3/2\) using its separately inherited finite moment. Equation (3) does not assert arbitrary ground-state moments.

For \(a,p>0\) with \(ap>36\), spectral calculus and (1) imply

\[
\boxed{(1+H_2)^{-a}P_{\mathrm p,+}(H_2)\in\mathcal S_p.}
\tag{25}
\]

Choose \(0<\eta<ap-36\). The high-energy tail has the explicit power bound

\[
\left\|(1+H_2)^{-a}\mathbf1_{(M,\infty)}(H_2)
P_{\mathrm p,+}(H_2)\right\|_{\mathcal S_p}^{p}
\le C_{a,p,\eta}(1+M)^{36+\eta-ap}.
\tag{26}
\]

To prove (26), integrate \((1+e)^{-ap}\) against the counting measure and integrate by parts, dropping its nonpositive lower endpoint term. This is a controlled finite-energy truncation of a regularized point operator, not a claim that the complete resolvent is compact. On the closed sum, (2) gives (26) with \(\eta=0\) and the same strict condition \(ap>36\).

There is also a simple channel consequence which preserves the high-child remainder. Let
\(K_{\mathrm{ch}}=H_{2,\mathrm{closed}}+T_C\), with any nonnegative spectator \(T_C\), and let \(Q_{>M}\) be the actual child projection above \(M\). If \(\operatorname{Re}z\le L\) with \(0\le L<M\), then

\[
\|Q_{>M}(K_{\mathrm{ch}}-z)^{-1}\|\le(M-L)^{-1},
\tag{27}
\]

\[
\|(1+K_{\mathrm{ch}})^{1/2}Q_{>M}
(K_{\mathrm{ch}}-z)^{-1}\|
\le\frac{\sqrt{1+M}}{M-L}.
\tag{28}
\]

These follow by full joint spectral calculus. A positive-pure-point child projection can replace the closed sum, but then the entire child continuous complement must be retained separately. There is no analogous small factor with a full form weight on both endpoints: that spectral multiplier approaches one at high energy. Nor do (27)–(28) by themselves commute a noncommuting physical coupling through the child cutoff.

## Threshold interval

For rank three, the only proper nonsingleton block is SU(2), so the full geometric root set used in the inherited current is

\[
\Theta_3=\{0\}\cup\mathcal P_2.
\tag{29}
\]

Distinct roots are counted at most once; therefore (1), which is stronger because it counts full multiplicities, gives

\[
\#(\Theta_3\cap[0,M])\le C_\eta(1+M)^{36+\eta}.
\tag{30}
\]

Cut \([M,2M]\) at its roots. The sum of component lengths is \(M\), and the number of components is at most \(C_\eta M^{36+\eta}+1\). One component has length at least \(c_\eta M^{-35-\eta}\). Its middle half is \(I_M\). Roots outside the dyadic band are no closer than the corresponding band endpoints, so the same lower distance holds against the entire set \(\Theta_3\). This proves (4).

The inherited current's scalar speed obeys \(g(e)\gtrsim d(e,\Theta_3)^2/M\) after the prescribed smoothing at a smaller scale. Thus on \(I_M\),

\[
g(e)\ge c_\eta M^{-71-2\eta}.
\tag{31}
\]

This changes only the scalar spectral geometry. The original construction still removes actual parent atoms and still uses a nonquantitative continuous compact average. Equations (30)–(31) give neither a numerical location of \(I_M\) nor an upper bound on the norm of the physical limiting-absorption resolvent.

## Research boundary

The earlier representation route is already obstructed by complete channel coverage: [sector extension](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/sector-extension.md) and [low-rank superspin channel](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md) leave no channel-free ordinary/superspin/conjugation sector at rank three. The current result uses exact gauge symmetry to improve finite-band control instead of trying that excluded compact-sector strategy again.

The new ingredient is the capture trace (8) and its all-rank extension (G1)–(G9), proved directly on the physical gauge space. The BFSS deductions (1)–(6), (20)–(31) remain conditional on the inherited moment/coercivity/current inputs at their stated scopes. The general capture lemma does not supply any missing higher-rank localization estimate. No claim is made that exponent 36 is sharp for BFSS, that all positive SU(2) states belong to the closed sum, or that an unbounded discrete sequence cannot hide inside the remaining threshold neighborhoods. Atlas #69 remains unresolved.

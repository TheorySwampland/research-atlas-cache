# Source curves forced by high-jet multiplier ideals

Date: 2026-10-29 America/Los_Angeles (2026-10-30 UTC). Continuation of the actual finite-curvilinear branch through own commit 63896698cb0034c601d9660212cc57204727f4d1. This note uses the setup and audited hypotheses of *jet-nef-effective-stabilization.md*. It adds a source-support theorem, a quantitative cycle bound, and a conditional exact characterization of the extremal cohomology value. It does not assume that a general residual boundary is log canonical.

## 1. Actual setup and the new statements

Let \(X\) be the smooth strict projective CY threefold and let \(H\) be the actual integral nef-big minimum selector. Write
\[
V=H^3,\qquad r=h^0(X,H),\qquad
I=\mathfrak b_{|H|},\qquad B_0=V(I).
\]
Retain actual section atomicity:
\[
h^0(X,H-D)\le1
\quad\text{for every nonzero effective integral source divisor }D.
\tag{1.1}
\]
Assume the finite-curvilinear branch
\[
I_p=(x,y,z^{k_p}),\qquad
\Delta=\ell(B_0)=\sum_p k_p>0.
\tag{1.2}
\]
Its derivation from the quadratic adjoint condition retains the inherited free-double / internal Du Val dependency.

Use the chosen point principalization, not an arbitrary additional blowup:
\[
p:Z\longrightarrow X,\qquad
p^*H=M+F,\qquad K_Z=2F,\qquad I\mathcal O_Z=\mathcal O_Z(-F).
\tag{1.3}
\]
Here \(M\) is generated and nef-big. The inherited calculations give
\[
p_*\mathcal O_Z(-F)=I,\qquad
h^1(Z,M)=\Delta,\qquad H^{\ge2}(Z,nM)=0\quad(n\ge1).
\tag{1.4}
\]
Let \(g:Z\to Y\) be the normalized first-image morphism, \(M=g^*B\), with \(B\) ample Cartier. Retain the previously proved small ordinary-blowup factorization and
\[
\mathcal R=R^1g_*\mathcal O_Z,\qquad
\lambda=\ell(\mathcal R),\qquad R^{\ge2}g_*\mathcal O_Z=0,
\tag{1.5}
\]
where \(\mathcal R\) has finite support. In particular \(\lambda=0\) is equivalent to the rationality or Cohen--Macaulay property of \(Y\); it is not equivalent to \(B_0=\varnothing\).

For an integer \(j>2\), put
\[
W_j=H^0(X,H\otimes I^{j+1}),\qquad
c=\frac2j,\qquad
\mathfrak b_j=\operatorname{im}\bigl(W_j\otimes\mathcal O_X(-H)\to\mathcal O_X\bigr).
\tag{1.6}
\]
The main geometric assumption below is \(\dim W_j\ge2\). Its audited sufficient numerical condition is
\[
r-\left\{\binom{j+3}{3}-1\right\}\Delta\ge2.
\tag{1.7}
\]

**Main source theorem.** Under these assumptions there is an intrinsic mixed multiplier ideal
\[
\boxed{\mathfrak a_j=
\mathcal J_X\!\left(I^{\,1-c}\mathfrak b_j^{\,c}\right)\subset I}
\tag{1.8}
\]
with the following properties.

1. The scheme \(C_j=V(\mathfrak a_j)\) has support of dimension at most one. Each point of \(\operatorname{Supp}B_0\) lies on a curve component of \(C_j\).
   In fact the full scheme \(B_0\), including its curvilinear thickness, is contained in the pure one-dimensional quotient \(C_j^{\rm pure}\) obtained by removing the finite torsion of \(\mathcal O_{C_j}\).
2. Every such curve is a fixed source curve of \(W_j\), and at its generic point
   \[
   \operatorname{lct}(\mathfrak b_j)\le\frac2j.
   \tag{1.9}
   \]
3. If \(C_1,\ldots,C_t\) are all the curve components of \(\operatorname{Supp}C_j\), then
   \[
   \boxed{j^2\sum_{i=1}^t H\cdot C_i\le V.}
   \tag{1.10}
   \]
   Every original base point lies on at least one of these curves with \(H\cdot C_i>0\).
4. The exact cohomological source identities are
   \[
   H^i(X,H\otimes\mathfrak a_j)=0\quad(i>0),
   \tag{1.11}
   \]
   \[
   H^i(C_j,H|_{C_j})=0\quad(i>0),\qquad
   H^0(X,H)\twoheadrightarrow H^0(C_j,H|_{C_j}),
   \tag{1.12}
   \]
   \[
   \boxed{H^1(X,H\otimes I/\mathfrak a_j)
   \simeq H^0(B_0,H|_{B_0}),\qquad h^1=\Delta.}
   \tag{1.13}
   \]

Thus the residual singularity obstruction cannot be supported solely on the auxiliary source-exceptional locus. More strongly, it must reach every original base point along an actual source curve.

## 2. Push Nadel vanishing all the way to the original CY source

Choose a sufficiently general member \(D_j\) of \(W_j\). Its divisor on the chosen principalization has the decomposition
\[
p^*D_j=(j+1)F+\widetilde G_j,\qquad
\widetilde G_j\ge0,\qquad
\widetilde G_j\sim M-jF.
\tag{2.1}
\]
Set
\[
\Theta_j=c\widetilde G_j,\qquad
\mathcal J_j=\mathcal J_Z(\Theta_j).
\]
The precise coefficient \(c=2/j<1\) gives
\[
K_Z+\Theta_j\sim_{\mathbf Q}cM,\qquad
M-(K_Z+\Theta_j)\sim_{\mathbf Q}(1-c)M.
\tag{2.2}
\]
Hence smooth Nadel vanishing gives
\[
H^i(Z,M\otimes\mathcal J_j)=0\quad(i>0).
\tag{2.3}
\]

We also need relative vanishing for \(p\). To avoid hiding any relative-bigness convention, it follows directly from absolute vanishing and Serre's theorem. Fix any ample Cartier divisor \(A_X\) on \(X\). For every integer \(u\ge0\),
\[
\begin{aligned}
M+2p^*H+u p^*A_X-K_Z
&=3M+u p^*A_X,\\
M+2p^*H+u p^*A_X-(K_Z+\Theta_j)
&\sim_{\mathbf Q}(1-c)M+2p^*H+u p^*A_X.
\end{aligned}
\tag{2.4}
\]
Both right sides are nef and big: \(M\) is nef-big, \(p^*H\) is nef, and \(p^*A_X\) is nef. Kawamata--Viehweg and Nadel vanishing therefore kill all positive cohomology of the two sheaves
\[
\mathcal O_Z(M)\otimes p^*\mathcal O_X(2H+uA_X),
\quad
\mathcal O_Z(M)\otimes\mathcal J_j\otimes
p^*\mathcal O_X(2H+uA_X).
\]
For \(u\) sufficiently large, Serre vanishing makes the Leray spectral sequences identify these positive cohomology groups with the global sections of the corresponding higher direct images, twisted by \(2H+uA_X\). Those twisted coherent sheaves are themselves globally generated for large \(u\). Consequently
\[
\boxed{R^ip_*\mathcal O_Z(M)=
R^ip_*(\mathcal O_Z(M)\otimes\mathcal J_j)=0
\quad(i>0).}
\tag{2.5}
\]
This proof uses only the actual displayed nef divisors, not an unsupported assertion of absolute positivity on a negative pullback.

Define initially
\[
\mathfrak a_j=p_*\!\left(\mathcal O_Z(-F)\otimes\mathcal J_j\right).
\tag{2.6}
\]
It is an ideal subsheaf of \(p_*\mathcal O_Z(-F)=I\). Projection formula and (2.5) give
\[
p_*(M\otimes\mathcal J_j)=H\otimes\mathfrak a_j,\qquad
p_*\mathcal O_Z(M)=H\otimes I.
\tag{2.7}
\]
Together with (2.3), this proves (1.11).

For the non-klt scheme \(N_j=V(\mathcal J_j)\), apply \(Rp_*\) to its ideal sequence, twisted by \(M\). Equations (2.5)--(2.7) give the exact identities
\[
\boxed{p_*(M|_{N_j})=H\otimes(I/\mathfrak a_j),\qquad
R^ip_*(M|_{N_j})=0\quad(i>0).}
\tag{2.8}
\]
The global ideal sequence and (2.3) identify
\[
H^1(N_j,M|_{N_j})\simeq H^1(Z,M).
\]
Thus (2.8) already proves \(h^1(X,H\otimes I/\mathfrak a_j)=\Delta\), and proves that its support has a source curve. Section 4 will strengthen this to a curve through every original base point.

The vanishing input is the smooth Nadel theorem in Lazarsfeld, *A short course on multiplier ideals*, Theorem 2.4, [author PDF](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf), read directly. The ordinary nef-big vanishing is its boundary-zero case.

## 3. An intrinsic mixed multiplier ideal and actual fixed curves

We verify (1.8), including independence of the chosen sufficiently general member. Take a common log resolution \(\mu:U\to Z\) of \(F+\widetilde G_j\), and write \(h=p\mu\). Since \(K_{Z/X}=2F\),
\[
K_{U/X}=K_{U/Z}+2\mu^*F.
\tag{3.1}
\]
The total weighted vanishing of the mixed source data is
\[
(1-c)\mu^*F+c\,h^*D_j
=\{1-c+c(j+1)\}\mu^*F+c\,\mu^*\widetilde G_j
=3\mu^*F+c\,\mu^*\widetilde G_j.
\tag{3.2}
\]
The divisor \(\mu^*F\) is integral. In the log-resolution definition of the mixed multiplier ideal, (3.1)--(3.2) therefore give
\[
\begin{aligned}
\mathcal J_X(I^{1-c}D_j^c)
&=h_*\mathcal O_U\!\left(
K_{U/Z}-\mu^*F-\lfloor c\mu^*\widetilde G_j\rfloor
\right)\\
&=p_*(\mathcal O_Z(-F)\otimes\mathcal J_j)
=\mathfrak a_j.
\end{aligned}
\tag{3.3}
\]

Next resolve \(I\) and \(\mathfrak b_j\) simultaneously. The pullback of a sufficiently general member of \(W_j\) is its fixed divisor plus a general member of a free linear system. The latter is smooth and transverse to the chosen resolution divisors. Its coefficient \(c<1\) contributes zero to the round-down. Thus the same definition proves
\[
\boxed{\mathfrak a_j=
\mathcal J_X(I^{1-c}D_j^c)
=\mathcal J_X(I^{1-c}\mathfrak b_j^c).}
\tag{3.4}
\]
This is the standard general-member calculation, spelled out here to avoid replacing the actual linear system by an unrelated ideal. It is also why the restriction \(j>2\) matters.

Atomicity and \(\dim W_j\ge2\) exclude every fixed source prime of \(W_j\): a fixed prime \(D\) would give \(\dim W_j\le h^0(X,H-D)\le1\). Hence the source base locus of \(W_j\) has dimension at most one. Outside it, \(\mathfrak b_j=\mathcal O_X\) and also \(I=\mathcal O_X\), so (3.4) is the unit ideal. Therefore
\[
\operatorname{Supp}C_j\subset\operatorname{Bs}(W_j),
\qquad \dim\operatorname{Supp}C_j\le1.
\tag{3.5}
\]
The scheme inclusion holds as well: \(\mathfrak b_j\subset\mathfrak a_j\).
Indeed \(v(I)\le v(\mathfrak b_j)\) for every divisorial valuation, so every
local section \(f\in\mathfrak b_j\) satisfies
\(v(f)+A_X(v)>(1-c)v(I)+c\,v(\mathfrak b_j)\), since \(X\) is smooth.
The valuative definition of the mixed multiplier ideal gives the inclusion.

At the generic point of any curve component \(C\) of \(C_j\), the original ideal \(I\) is the unit ideal. Equation (3.4) becomes
\[
(\mathfrak a_j)_{\eta_C}
=\mathcal J(\mathfrak b_j^c)_{\eta_C}\ne\mathcal O_{X,\eta_C}.
\tag{3.6}
\]
Equivalently, the generic transverse log canonical threshold is at most \(c=2/j\). Such a curve is a genuine source fixed curve of the actual \(W_j\).

## 4. Every original base point is on one of those curves

Since \(H\) is nef and big on the smooth CY source, \(H^i(X,H)=0\) for \(i>0\). Apply cohomology to
\[
0\longrightarrow H\otimes\mathfrak a_j
\longrightarrow H
\longrightarrow H|_{C_j}
\longrightarrow0.
\tag{4.1}
\]
Equation (1.11) gives (1.12), including surjectivity on global sections and vanishing of positive cohomology on \(C_j\).

The inclusion \(\mathfrak a_j\subset I\) means that \(B_0\) is a closed subscheme of \(C_j\). Every global section of \(H\) lies in \(H\otimes I\). Therefore the composition
\[
H^0(X,H)\twoheadrightarrow H^0(C_j,H|_{C_j})
\longrightarrow H^0(B_0,H|_{B_0})
\]
is zero, and consequently
\[
\boxed{H^0(C_j,H|_{C_j})\longrightarrow
H^0(B_0,H|_{B_0})\text{ is the zero map}.}
\tag{4.2}
\]

Suppose some \(p\in\operatorname{Supp}B_0\) lay on no curve component of \(\operatorname{Supp}C_j\). By (3.5), \(p\) would be an isolated point of that support, giving a nonempty zero-dimensional open-and-closed component of \(C_j\). A line bundle on this finite scheme has global sections with arbitrary prescribed value at \(p\); equivalently its restriction onto the nonzero finite subscheme \((B_0)_p\) is surjective on sections. Extending those sections by zero on the other components contradicts (4.2). Therefore every original base point lies on a curve component of \(C_j\).

These covering curves have positive \(H\)-degree. Indeed, the inherited full CY ample-model morphism \(f:X\to T\), \(H=f^*A\), is an isomorphism near \(\operatorname{Supp}B_0\). One can also see this directly: a positive-dimensional \(f\)-fiber through a base point would be entirely contained in the complete base locus, contradicting its finiteness; the proper birational morphism to normal \(T\) is an isomorphism near its zero-dimensional fibers. A curve through such a point cannot be contracted by \(f\), so \(H\cdot C=A\cdot f_*C>0\).

Finally apply cohomology to
\[
0\longrightarrow H\otimes I/\mathfrak a_j
\longrightarrow H|_{C_j}
\longrightarrow H|_{B_0}
\longrightarrow0.
\tag{4.3}
\]
Equation (4.2) and \(H^1(C_j,H|_{C_j})=0\) identify the connecting homomorphism with the isomorphism in (1.13). In particular the entire length-\(\Delta\) failure of restriction to the original base is carried by a one-dimensional source scheme.

### The full thick base survives on the pure curve

There is a scheme-theoretic strengthening of the support assertion. Let \(\mathcal T\subset\mathcal O_{C_j}\) be its largest subsheaf with zero-dimensional support. It is an ideal of \(\mathcal O_{C_j}\), and define
\[
\mathcal O_{C_j^{\rm pure}}=\mathcal O_{C_j}/\mathcal T.
\]
The quotient has no zero-dimensional associated components; it is a pure one-dimensional, hence locally Cohen--Macaulay, curve scheme. It need not be reduced or irreducible.

All sections of \(H\otimes\mathcal T\) are global sections on a finite scheme. Their images in \(H|_{B_0}\) are zero by (4.2). Global sections are faithful on finite-supported coherent sheaves, so the sheaf map \(\mathcal T\to\mathcal O_{B_0}\) is zero. Hence
\[
\boxed{B_0\subset C_j^{\rm pure}\quad\text{as closed schemes}.}
\tag{4.4}
\]
In particular the thickness \(k_p\) is not supplied merely by an isolated embedded component at \(p\). Since \(\mathcal T\) has no positive cohomology, (1.12) also gives
\[
H^0(X,H)\twoheadrightarrow H^0(C_j^{\rm pure},H),\qquad
H^1(C_j^{\rm pure},H)=0.
\]
The restriction of these sections to \(B_0\) is still zero, and the same connecting argument gives
\[
H^1\!\left(C_j^{\rm pure},
H\otimes\mathcal I_{B_0/C_j^{\rm pure}}\right)
\simeq H^0(B_0,H|_{B_0}).
\tag{4.5}
\]
This does not assert that any single reduced curve component contains the full curvilinear subscheme.

**A useful exclusion criterion.** If, for even one \(j>2\) with \(\dim W_j\ge2\), the actual high-jet system has no fixed source curve through some original base point, the nonempty finite-curvilinear branch is impossible. In particular a zero-dimensional base locus for such a \(W_j\) would force \(\Delta=0\). This criterion requires a statement about the actual source system; freeness on an unrelated auxiliary model does not suffice.

## 5. A quantitative budget for the forced source curves

Let \(C_1,\ldots,C_t\) be all the curve components of \(\operatorname{Supp}C_j\). At their generic points the regular local rings
\[
R_i=\mathcal O_{X,\eta_{C_i}}
\]
have dimension two. The ideals \((\mathfrak b_j)_{\eta_{C_i}}\) are maximal-ideal-primary, since \(W_j\) has no fixed prime. Let their Samuel multiplicities be \(e_i\).

The primary inequality of de Fernex--Ein--Mustaţă gives
\[
e_i\ge
\frac4{\operatorname{lct}((\mathfrak b_j)_{\eta_{C_i}})^2}
\ge j^2.
\tag{5.1}
\]
The precise primary source is *Multiplicities and log canonical threshold*, Theorems 0.1 and 1.2, [arXiv:math/0205171](https://arxiv.org/pdf/math/0205171), read directly. It is formulated for the local ring at an irreducible component of a subscheme of a smooth variety, so it applies to these generic curve points without replacing them by closed points.

Choose two sufficiently general members \(D'_j,D''_j\) of \(W_j\). They have no common prime divisor, since \(W_j\) has none fixed. Their intersection is an effective curve cycle. Its coefficient \(m_i\) along \(C_i\) is
\[
m_i=\ell\!\left(R_i/(d'_j,d''_j)\right)\ge e_i.
\tag{5.2}
\]
For clarity, equality for general reductions is unnecessary. The two local equations form a parameter ideal contained in \((\mathfrak b_j)_{\eta_{C_i}}\); multiplicity is monotone under this inclusion, and multiplicity of a parameter ideal in the regular two-dimensional local ring equals its colength. This proves the inequality needed here.

Intersect the effective cycle with the nef divisor \(H\). Since \(D'_j\sim D''_j\sim H\), all other cycle components contribute nonnegatively and
\[
V=H\cdot D'_j\cdot D''_j
\ge\sum_i m_i(H\cdot C_i)
\ge\sum_i e_i(H\cdot C_i)
\ge j^2\sum_i H\cdot C_i.
\tag{5.3}
\]
This proves (1.10). It produces a finite collection of actual source curves covering the original base and controls their total \(H\)-degree by \(V/j^2\). It does not bound their genera, does not make them movable, and does not give a new source divisor with sublinear complete volume.
The sum in (1.10) is over the distinct reduced support curves. It is not a bound for the fundamental cycle of \(C_j^{\rm pure}\) with that scheme's generic multiplicities.

The sufficient jet budget (1.7) permits orders on the scale \((r/\Delta)^{1/3}\). In a regime in which one uses only this budget, (5.3) consequently has the scale
\[
\sum_i H\cdot C_i
=O\!\left(V^{1/3}\Delta^{2/3}\right).
\tag{5.4}
\]
This is a statement about a degree budget, not a bound for \(V\). With only the retained \(\Delta=O(V^{3/4})\) input it has the scale \(O(V^{5/6})\), and no source-volume conclusion is obtained by reusing that estimate.

For a simple uniform nonempty range, \(j=3\) requires \(r-19\Delta\ge2\). If \(m=\lfloor V^{1/4}\rfloor\), the inherited integer budget \(\Delta\le26m^3-1\) and \(r\ge V/6\) give
\[
r-19\Delta\ge\frac{m^3(m-2964)}6+19.
\tag{5.5}
\]
Thus \(m\ge2964\) is one sufficient uniform threshold. The theorem itself uses only \(\dim W_j\ge2\) and can apply much earlier.

### A concrete obstruction in every exceptional leading-jet system

There is a local consequence useful for a future section-ring calculation. On the ordinary base blowup \(\mathcal X\), let \(P_p\simeq\mathbf P^2\) be the reduced exceptional plane over \(p\). The residual sections \(W_j\) are sections of \(L-jE\), whose restriction to \(P_p\) is \(\mathcal O_{\mathbf P^2}(j+1)\).

Choose a source curve supplied by Section 4 through \(p\). Its strict transform on \(\mathcal X\) is not contained in \(E_p\), but meets it: it maps to a source curve passing through the blowup center. Every residual section vanishes along this strict transform, and hence vanishes at any point of its intersection with \(P_p\). Consequently
\[
\boxed{\operatorname{im}\!\left(
W_j\to H^0(P_p,\mathcal O_{\mathbf P^2}(j+1))
\right)\text{ has a common zero on }P_p.}
\tag{5.6}
\]
If all restrictions vanish identically, the conclusion is of course still true. The argument occurs on the ordinary blowup; it does not separate or identify planes in the raw projective image.

Let \(s=\#\operatorname{Supp}B_0\). The inherited exceptional-scheme description is
\[
E_p\simeq\mathbf P^2_{\mathcal O_{B_0,p}},\qquad
\mathcal O_{E_p}(-E_p)\simeq\mathcal O_{E_p}(1).
\]
Thus the entire leading-jet target has dimension
\[
h^0(E,(L-jE)|_E)=\Delta\binom{j+3}{2}.
\]
Its restriction to the residue field at any chosen point of each reduced plane is a nonzero functional, and the \(s\) functionals are independent because the exceptional schemes over different source points are disjoint. By (5.6), all these functionals vanish on the image of \(W_j\). The kernel of restriction to \(E\) is exactly \(W_{j+1}\). Therefore
\[
\boxed{\dim W_j-\dim W_{j+1}
\le\Delta\binom{j+3}{2}-s
\quad(j>2,\ \dim W_j\ge2).}
\tag{5.7}
\]
The kernel assertion uses the inherited equality \(p_*\mathcal O_Z(-nF)=I^n\) for these curvilinear ideals, equivalently the previously checked integral closedness of all their powers and the actual ordinary-blowup description. It is not asserted for an arbitrary normalized blowup. Likewise (4.4) is not used to claim that the exceptional intersection is flat over the entire Artin base: the proved rank deficit in (5.7) is \(s\), not automatically \(\Delta\).
In particular, proving generation of even one of the actual reduced-plane leading-jet systems in (5.6) would exclude the nonempty finite-curvilinear branch. Neither generation nor a stronger asymptotic rank deficit is asserted here.

## 6. A log-canonical residual boundary forces lambda to equal Delta

This final statement is conditional and does not assert existence of a log-canonical residual boundary.

Recall the ordinary base blowup
\[
\mathcal X=\operatorname{Bl}_{\mathfrak b_A}T,\qquad
K_{\mathcal X}=2E,\qquad
L=\beta^*A-E,\qquad q^*L=M,\quad q^*E=F,
\]
with crepant \(q:Z\to\mathcal X\) and small \(b:\mathcal X\to Y\), \(L=b^*B\). Take any effective Cartier divisor
\[
G_j\in|L-jE|,\qquad j>2,
\]
not necessarily general. It gives the same relation
\[
K_{\mathcal X}+cG_j\sim_{\mathbf Q}cL,\qquad c=2/j.
\tag{6.1}
\]

### Proposition 6.1

If \((\mathcal X,cG_j)\) is log canonical, then
\[
\boxed{\lambda=\Delta,\qquad
H^i(Y,nB)=0\quad(i>0,\ n\ge1),\qquad
h^1(Z,nM)=\Delta\quad(n\ge1).}
\tag{6.2}
\]
For the finite normalization map \(\nu:Y\to\mathbf P^{r-1}\),
\[
\boxed{\operatorname{reg}(\nu_*\mathcal O_Y)=4.}
\tag{6.3}
\]

**Proof.** Let \(\Gamma_j=c\,b_*G_j\). Choose canonical divisors compatibly. Since \(b\) is small, pushing (6.1) shows that \(K_Y+\Gamma_j\) is \(\mathbf Q\)-Cartier and \(\mathbf Q\)-linearly equivalent to \(cB\). Moreover
\[
K_{\mathcal X}+cG_j=b^*(K_Y+\Gamma_j)
\]
after the same principal-divisor adjustment. Thus \((Y,\Gamma_j)\) is log canonical. For every \(n\ge1\),
\[
nB-(K_Y+\Gamma_j)\sim_{\mathbf Q}(n-c)B
\]
is ample. Fujino's log-canonical ample vanishing theorem applies, giving \(H^i(Y,nB)=0\) for \(i>0\). More precisely, use Theorem 8.1 of *Fundamental theorems for the log minimal model program* (2011), [published author PDF](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf), taking the empty collection of lc centers and using the unit non-lc ideal of an lc pair. That statement was read directly.

Leray and (1.5) now identify \(H^1(Z,nM)\) with \(H^0(Y,\mathcal R\otimes B^n)\), whose dimension is \(\lambda\), for every positive \(n\). Degree one gives \(\lambda=\Delta\). Finite pushforward then gives 4-regularity from the positive-twist vanishing. The inherited equality \(h^3(Y,\mathcal O_Y)=1\) shows that 3-regularity fails. Persistence of regularity proves (6.3). \(\square\)

Consequently, whenever \(\lambda\ne\Delta\), every effective residual divisor as above satisfies the strictly stronger obstruction
\[
\boxed{\operatorname{lct}_{\mathcal X}(G_j)<\frac2j.}
\tag{6.4}
\]
In the previously established range \(\lambda\le\Delta\), this applies precisely when \(\lambda<\Delta\). In particular a CM/rational normalized first image with \(\Delta>0\) would force strict non-lc behavior at this coefficient for every such residual divisor. Equality \(\lambda=\Delta\) does not, conversely, produce an lc boundary.

Under the conditional lc hypothesis the normalized-ring gaps also have the exact values
\[
\epsilon_n=\Delta\left\{\binom{n+2}{3}-1\right\}\quad(n\ge1).
\]
This remains a normalized first-image statement.

## 7. What remains open

The unconditional new constraint is the collection of actual fixed source curves through every original base point, carrying transverse singularities of the jet system, with the cycle budget (1.10) and the exact source defect formula (1.13). No singularity of the reduced curves themselves is asserted. The conditional lc result identifies one precise route to \(\lambda=\Delta\), while showing that \(\lambda<\Delta\) requires strict non-lc residual behavior.

No argument here forces \(\lambda=0\), \(\lambda=\Delta\), or \(\Delta=0\) unconditionally. The source curves are fixed curves of high-jet subsystems, not new source prime divisors violating atomicity. Their existence and degree budget are compatible with the assumptions currently proved. Eliminating them would require an additional geometric argument.

The residual log canonical threshold in Section 6 is not the historical proper-quartic MMP recovery threshold \(\tau\). Neither the source curve degree bound nor the residual singularity bound supplies a uniform lower bound for that \(\tau\), and no auxiliary small cube is used as a CY source-volume decrease. A universal bound for \(V\), global Hodge/birational boundedness, and deformation finiteness of all smooth models remain separate goals.

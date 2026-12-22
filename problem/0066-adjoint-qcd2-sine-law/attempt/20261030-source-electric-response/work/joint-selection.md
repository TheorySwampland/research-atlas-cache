# SU(4) joint selection, adjointness and quantitative stability

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30.

**Status.** This follow-up completely classifies the positive eight-phase kernel problem left by [defect-response.md](defect-response.md), proves sharp stability bounds for the sine ratio, and identifies a source-backed route to the stronger adjoint relation. It distinguishes a relation proved on the local matter algebra from its still-required implementation on the physical charged gauge algebra.

The principal new results are:

- Every positively oriented eight-phase orbit has normalized mass minima
  \[
  (-1,-b_1,-t,-b_3),\qquad
  q\leq t\leq1,\qquad
  r\leq b_1,b_3\leq t/r,
  \]
  with \(r=\sqrt2-1\), \(q=r^2\). Every point of this parameter region is realized by an explicit positive representation of all eight hypergroup points.
- Near saturation of the neutral conditional Haar atom gives sharp quantitative control of the sine error, including an envelope over arbitrarily many competing positively oriented orbits.
- The local matter hypergroup has a conditional-expectation-valued adjoint identity. It follows from the actual vacuum adjointness in the source, rather than from positive fusion alone. A precise graded central extension and phase-limit lemma state what is needed to promote it to detailed balance for the physical phase kernels.
- In an eight-phase orbit, detailed balance is exactly \(t=b_1b_3\). If charge conjugation preserves that orbit, it reduces to \(b_1=b_3=\sqrt t\). It does not force \(t=q\).
- Even with that stronger relation, competing amplitudes matter. Their sharp sine-ratio interval is derived below, without replacing an envelope by a single orbit.
- A commuting mirrored action alone imposes no additional restriction; it can be realized by the conjugate kernel on every member of the classified family.

No statement here supplies the outstanding source electric/reclosure theorem, a nonzero physical mass amplitude, or the full all-rank sine law.

## Reference and imported hypothesis

The fixed reference is
[adjoint-qcd2 at dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81).
The relevant source records are:

- [general-cup.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/general-cup.md), for the eight local matter maps;
- [joint-defect.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/joint-defect.md), for the distinction between a mirrored chiral cup, spatial RP, and a physical joint-action theorem;
- [mass-reflection.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/mass-reflection.md), especially its physical reflection action and the scope of its RP test algebra.

The operator-algebraic adjoint input is
[Bischoff–Del Vecchio–Giorgetti, equation (4.3), Lemma 4.5 and Theorem 6.8](https://arxiv.org/html/2204.14105v2#S4).
Their involution is the adjoint with respect to the faithful local vacuum, and their hypergroup Haar barycenter is a conditional expectation. These facts apply to the local conformal-net setting. Neither theorem constructs the specified charged gauge extension.

As in the first note, assume for a *physical application* that the SU(4) local operations have been lifted to normalized charged maps on the actual tangent class. Use its continuous centered physical mass functional \(f\), with
\[
\alpha_{4,k}
=\frac{\min_{\mathcal T_k}f-\min_{\mathcal T_0}f}{g}.
\tag{1}
\]
The reference's ordered-limit and tangent identification are imported results awaiting their stated independent review. The calculations below are exact consequences of the normalized action, not substitutes for that construction.

The notation \(P,\bar P,A,T\) is that of the first note: the fundamental and conjugate kernels have charges \(+1,-1\), \(T\) is the chiral involution of charge two, and \(A\) is the second neutral hypergroup point. The mass equations are \(Pf=\bar Pf=rf\), \(Tf=-f\), \(Af=-qf\).

## Complete eight-phase positivity region

An eight-phase orbit has two phases in every sector. Its conditional neutral Haar measure can be written
\[
\mu_0=(p,1-p),\qquad p\in[c,1-c],
\qquad c=\frac{q}{1+q}.
\]
Choose the sign of the orbit mass vector so that its most negative sector-0 value has at least the magnitude of its most positive sector-0 value. Equivalently, this orbit's sector-0 minimum is no higher than its sector-2 minimum. This is a **per-orbit orientation**, not a consequence of global reference ordering for every competing orbit.

Label the negative atom first. With \(A_0>0\) as its magnitude, write
\[
f_0=A_0(-1,t),\qquad
t=\frac{p}{1-p},\qquad
q\leq t\leq1 .
\tag{2}
\]
The mean-zero condition fixes \(p=t/(1+t)\). Chiral symmetry gives
\[
f_2=-f_0=A_0(1,-t).
\]
After relabeling the two odd-sector phases if necessary, write
\[
f_1=A_0(-b_1,b_3),\qquad
f_3=-f_1=A_0(b_1,-b_3),\qquad b_1,b_3>0.
\tag{3}
\]
Its conditional Haar row is
\[
\mu_1=\frac1{b_1+b_3}(b_3,b_1).
\tag{4}
\]

Here is an explicit complete construction. Put \(S=b_1+b_3\) and define the successive fundamental transition blocks
\[
U=\frac1S
\begin{pmatrix}
b_3+r&b_1-r\\
b_3-rt&b_1+rt
\end{pmatrix},
\qquad
V=\frac1{1+t}
\begin{pmatrix}
t-rb_1&1+rb_1\\
t+rb_3&1-rb_3
\end{pmatrix}.
\tag{5}
\]
The four sector steps of \(P\) are \(U,V,U,V\), using the chiral identification between sectors zero and two and between one and three. Define
\[
\bar U=2\mathbf1\mu_1-U,\qquad
\bar V=2\mathbf1\mu_0-V.
\tag{6}
\]
These give the conjugate steps, with the sector direction reversed.

All row sums are one. Direct multiplication, or the rank-one computation in the first note, gives
\[
UV=(1+q)\mathbf1\mu_0-qI,\qquad
VU=(1+q)\mathbf1\mu_1-qI,
\tag{7}
\]
\[
\mu_0U=\mu_1,\qquad \mu_1V=\mu_0.
\]
Moreover,
\[
Uf_1=rf_0,\qquad Vf_0=-rf_1.
\tag{8}
\]
Thus the correct mass character and all the algebraic relations already hold.

Positivity of \(U,\bar U\) is equivalent, for \(t\leq1\), to
\[
b_1,b_3\geq r.
\]
Positivity of \(V,\bar V\) is equivalent to
\[
b_1,b_3\leq t/r.
\]
The remaining neutral kernel in (7) is positive as well. Its first diagonal entry is \((t-q)/(1+t)\), and its second is \((1-qt)/(1+t)\); these are nonnegative exactly in the stated range \(q\leq t\leq1\). The involution \(T\) is a permutation, and its products with the four charged kernels are positive.

Consequently,
\[
\boxed{\quad
q\leq t\leq1,\qquad
r\leq b_1,b_3\leq t/r
\quad}
\tag{9}
\]
is sufficient for a representation of the full eight-point hypergroup by positive normalized kernels. Conversely, inserting the general two-point normal form of the first note into its positivity conditions gives exactly (9). This proves necessity, too.

The mass minima in flux order are therefore precisely
\[
\boxed{\quad
A_0(-1,-b_1,-t,-b_3).
\quad}
\tag{10}
\]
An overall amplitude \(A_0\), the orientation-reversed copy, and internal phase relabeling are the only changes suppressed in this normalized description.

If this single orbit supplies the physical minima, reference ordering additionally requires \(b_1,b_3\leq1\). Charge conjugation preserving this orbit implies \(b_1=b_3\). Neither condition has been inserted into the classification of a general competing orbit.

## Sharp control from a small neutral-atom deficit

For a charge-conjugation-symmetric minimum profile, write \(b_1=b_3=b\). The slope ratio from a single orbit is
\[
R=\frac{\alpha_{4,2}}{\alpha_{4,1}}
=\frac{1-t}{1-b}.
\tag{11}
\]
Assume \(q\leq t<r\). Then (9) automatically gives \(b<1\), so a nonzero amplitude produces positive slopes. Since \(R\) increases with \(b\), the exact interval is
\[
\boxed{\quad
\frac{1-t}{1-r}
\leq R\leq
\frac{r(1-t)}{r-t}.
\quad}
\tag{12}
\]
Both endpoints occur in the explicit family (5), with \(b=r\) and \(b=t/r\), respectively. Thus this is a sharp interval, not just an asymptotic bound.

Since \(q=r^2\) and \(1+r=\sqrt2\), (12) is equivalently
\[
\boxed{\quad
-\frac{t-q}{1-r}
\leq R-\sqrt2
\leq\frac{t-q}{r-t}.
\quad}
\tag{13}
\]
For the unnormalized sine error,
\[
\boxed{\quad
-(t-q)
\leq\frac{g}{A_0}
(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})
\leq\frac{t-q}{r}.
\quad}
\tag{14}
\]
The mass coefficients themselves have the lower bounds
\[
\alpha_{4,1}\geq \frac{A_0}{g}(1-t/r),
\qquad
\alpha_{4,2}=\frac{A_0}{g}(1-t).
\tag{15}
\]

The parameter has a direct atom interpretation. If
\[
p=c+\epsilon,
\]
then
\[
t-q=\frac{(1+q)\epsilon}{1-c-\epsilon}.
\tag{16}
\]
Consequently a uniform small atom deficit yields an explicit small sine error, with no uncontrolled remainder. The condition \(t<r\) is exactly
\[
p<\frac{r}{1+r}=2c.
\tag{17}
\]
The source's exact-saturation theorem is recovered at \(\epsilon=0\).

### Stability survives a competing-orbit envelope

Consider any collection of positively oriented eight-phase orbits, with amplitudes \(A_j\), parameters \(t_j\leq t_*<r\), and the same identity scalar and calibrated flux grading. No bound on their number is needed. Let their global minimum magnitudes be
\[
A=\sup_j A_j,\qquad
B_1=\sup_j A_jb_{1j},\qquad
C=\sup_j A_jt_j,\qquad
B_3=\sup_j A_jb_{3j}.
\tag{18}
\]
Assume \(A>0\). From the pointwise inequalities in (9),
\[
qA\leq C\leq t_*A,\qquad
rA\leq B_1,B_3\leq C/r.
\tag{19}
\]
Taking suprema is legitimate even if no orbit realizes the largest amplitude. Thus the envelope again lies in the same parameter cone, with \(t=C/A\), \(b_i=B_i/A\).

If physical charge conjugation gives \(B_1=B_3\), equations (12)–(14) apply to that envelope. In particular,
\[
\boxed{\quad
-\frac{t_*-q}{1-r}
\leq
\frac{\alpha_{4,2}}{\alpha_{4,1}}-\sqrt2
\leq
\frac{t_*-q}{r-t_*}.
\quad}
\tag{20}
\]
This is a stability theorem for competing tangent minima, not a finite-vacuum exhaustion assumption.

Orientation-reversed orbits must still be controlled. A sufficient uniform allowance is available: suppose their own positive-orientation amplitudes are bounded by \(qA\) and their parameters satisfy \(t_j\leq t_*\leq1\). Their actual sector-2 minima then have magnitude at most \(qA\), their sector-0 magnitudes at most \(t_*qA\), and their odd-sector magnitudes at most \(t_*rA\). Each is below a corresponding lower bound for the positive-orientation envelope in (19). They therefore do not change it. This recovers the exact threshold of the first note while allowing nonsaturated positive orbits.

The premise about all relevant branch amplitudes and atom deficits is a dynamical requirement. It is not inferred from one selected finite-circle ground vector.

## Why adjointness is an additional structured input

Positive stochastic fusion does not by itself state
\[
\bar P=P^\dagger
\quad\text{in }L^2(\nu_{\mathcal O}),
\tag{21}
\]
where \(\nu_{\mathcal O}\) is the stationary orbit probability. The explicit family (5) generally violates (21), as calculated below. Thus the bar on a hypergroup label must not be silently replaced by a Hilbert-space adjoint.

There is, however, a stronger identity available for the actual **local matter operations**.

Let \(B\subset M\) be a local current-net inclusion with Haar expectation \(\mathscr E:M\to B\). Let \(\omega_{\mathrm v}\) be its faithful vacuum state, preserved by \(\mathscr E\). Let \(\phi\) and \(\bar\phi\) be the conjugate hypergroup maps. The source gives
\[
\omega_{\mathrm v}(x\phi(y))
=\omega_{\mathrm v}(\bar\phi(x)y),
\qquad x,y\in M.
\tag{22}
\]
Both maps fix \(B\) pointwise. Since they are UCP, \(B\) lies in their multiplicative domain.

**Conditional-expectation-valued adjoint lemma.** Under these hypotheses,
\[
\boxed{\quad
\mathscr E(x\phi(y))
=\mathscr E(\bar\phi(x)y),
\qquad x,y\in M.
\quad}
\tag{23}
\]

To prove this, test the difference against \(\omega_{\mathrm v}(b\,\cdot)\) for any \(b\in B\). Bimodularity of the expectation and vacuum preservation reduce the left-hand side to \(\omega_{\mathrm v}(bx\phi(y))\). Apply (22) to \(bx,y\), then use \(\bar\phi(bx)=b\bar\phi(x)\). The result is the corresponding right-hand side. The difference lies in \(B\); testing with its adjoint and using faithfulness shows it vanishes.

If \(\sigma\) is any state on \(B\), no vacuum or product assumption is needed for the state \(\omega=\sigma\circ\mathscr E\). Equation (23) gives
\[
\omega(x\phi(y))=\omega(\bar\phi(x)y).
\tag{24}
\]
Every Haar-invariant state factors this way. Thus the local adjointness is not restricted to a vacuum expectation once its conditional-expectation-valued form is retained.

The spectator descent used in the reference respects this statement: its embedding is a *-homomorphism, the stabilized vacuum restricts to the fermion vacuum on that embedding, and the descended maps retain the current multiplicative domain. This supplies (23) on the descended local matter algebra. It still does not identify the charged gauge source with that algebra.

## A graded central extension and its physical requirement

The precise central bookkeeping needed by a charged lift can be treated algebraically without pretending to fix every gauge observable.

Let the matter hypergroup have an integer charge \(q_h\in\mathbb Z_N\), additive on fusion support, and let \(Z\) be the unitary generator of \(C(\mathbb Z_N)\), \(Z^N=I\). On the auxiliary tensor algebra
\[
\widetilde M=M\ \bar\otimes\ C(\mathbb Z_N)
\]
define
\[
\boxed{\quad
\widetilde\phi_h(aZ^j)
=\zeta^{j q_h}\phi_h(a)Z^j,
\qquad \zeta=e^{2\pi i/N}.
\quad}
\tag{25}
\]
Each map is the tensor product of a UCP matter map and a central permutation, hence UCP. Charge additivity preserves the hypergroup relations. The faithful reference state
\[
\widetilde\omega_{\mathrm v}
=\omega_{\mathrm v}\otimes u_N,
\tag{26}
\]
where \(u_N\) is the uniform probability, is invariant. Fourier orthogonality and (22) give the adjoint identity for \(\widetilde\phi_h,\widetilde\phi_{\bar h}\) with respect to (26).

Their Haar average \(\widetilde{\mathscr E}\) is an idempotent UCP map onto the common fixed algebra. This range is a genuine subalgebra: if \(a\) is fixed, Schwarz gives
\[
\widetilde\phi_h(a^*a)-a^*a\geq0;
\]
its faithful invariant expectation under (26) is zero, so it vanishes. The same holds for \(aa^*\), placing every fixed element in the multiplicative domain of every map. Hence \(\widetilde{\mathscr E}\) is a conditional expectation. The preceding proof now gives
\[
\boxed{\quad
\widetilde{\mathscr E}
(x\widetilde\phi_h(y))
=
\widetilde{\mathscr E}
(\widetilde\phi_{\bar h}(x)y).
\quad}
\tag{27}
\]
It follows for **every** invariant state \(\sigma\circ\widetilde{\mathscr E}\); the interacting state itself need not be a product state.

An additional gauge-*multiplication* factor, fixed by the maps and furnished with a faithful reference state, can be included in this construction. This does not justify extending the map as the identity on the full canonical gauge algebra: such an extension would fix the electric center rather than shift it. Equation (25) explicitly changes the independent central bookkeeping variable.

For an actual gauge application one must prove that the physical local Wilson–CAR/flux algebra is an invariant subalgebra or a compatible realization of this extension, with its actual Gauss relation, center calibration and source trace. The canonical physical algebra is **not assumed** to split as \(M\bar\otimes C(\mathbb Z_N)\). An equivariant *-realization preserving (27) would suffice; an abstract equality of character eigenvalues would not.

This is the concrete additional target for the source lift: preserve the two-sided identity (27), on an algebra rich enough to approximate the phase selectors. It is weaker than assuming all interacting states are vacuum-like and stronger than checking the single mass eigenvalue.

### Passage to the phase kernel

Suppose the physical realization just described is available and the maps are translation covariant. On one finite orbit, let
\[
\Omega=\sum_{x\in\mathcal O}\nu_{\mathcal O}(x)\,\omega_x
\]
be its Haar-invariant state. Every weight is positive. Equation (27) then yields the state adjoint identity in \(\Omega\).

The implementing contractions
\[
W_h\pi(a)\Omega_\mathrm{GNS}
=\pi(\Phi_h(a))\Omega_\mathrm{GNS}
\]
satisfy \(W_h^*=W_{\bar h}\). Let \(\mathcal H_{\mathrm{ph}}\) be only the closed span of the phase-selector vectors \(z_f\Omega_{\mathrm{GNS}}\), where the spatial central decomposition assigns \(z_f\) the value \(f(x)\) in component \(\omega_x\). The imported phase-selector approximation identifies this subspace with \(L^2(\mathcal O,\nu_{\mathcal O})\). It need not identify the entire spatial-invariant subspace, and the ergodic phases need not be pure states of the quantum algebra.

Write \(\Pi_{\mathrm{ph}}\) for its orthogonal projection. The induced kernel is the compression
\[
K_h=\Pi_{\mathrm{ph}}W_h\big|_{\mathcal H_{\mathrm{ph}}}.
\]
Indeed, approximate \(z_g\) by uniformly bounded physical phase selectors \(a_n\) in the Haar-mixture state norm. Each orbit state, and each of its kernel images, is dominated by a finite constant times \(\Omega\), because the orbit is finite and every Haar weight is positive. The same approximation consequently holds in all their expectations. Unique ergodic disintegration then gives
\[
\begin{aligned}
\langle z_f\Omega_{\mathrm{GNS}},W_hz_g\Omega_{\mathrm{GNS}}\rangle
&=\lim_n\sum_x\nu_{\mathcal O}(x)\overline{f(x)}\,
\omega_x(\Phi_h(a_n))\\
&=\sum_{x,y}\nu_{\mathcal O}(x)\overline{f(x)}
K_h(x,y)g(y).
\end{aligned}
\]
The contractions justify the state-norm limit. Translation covariance supplies compatibility with the physical selector approximants; no assertion that \(W_h\) preserves \(\mathcal H_{\mathrm{ph}}\) is needed.

Compressing both sides of \(W_h^*=W_{\bar h}\) therefore gives
\[
\boxed{\quad
\nu_{\mathcal O}(x)K_h(x,y)
=\nu_{\mathcal O}(y)K_{\bar h}(y,x).
\quad}
\tag{28}
\]
The phase-limit step must apply to the physical algebra containing those selectors, including the flux information. A matter-only identity does not suffice if those selectors have not been represented there.

Ordinary equal-time spatial RP does not replace this argument. In the reference's mass-reflection construction, the anti-linear reflection preserves the two chiral labels with different signs. Its inequality is for bounded even physical observables. A source cup changes Hilbert representation and is not one of those tests. In particular, the theorem does not identify a right cup with the adjoint of the left cup on the phase center.

## Detailed balance cuts the parameter region exactly

For the eight-phase family, the full stationary probability is \(\mu_0/4,\mu_1/4,\mu_0/4,\mu_1/4\). Equation (28) for the fundamental point is equivalent to
\[
\mu_0(i)U_{ij}+\mu_1(j)V_{ji}
=2\mu_0(i)\mu_1(j).
\tag{29}
\]
This uses \(\bar U=2\mathbf1\mu_1-U\), not an assumed symmetry of \(U\) or \(V\) individually.

Substitute (4)–(5). For \(i=j=1\), the left side minus the right side is
\[
\frac{r(t-b_1b_3)}{(1+t)(b_1+b_3)}.
\]
The other entries give the same condition with the appropriate sign; normalization also makes them follow from this one. Thus
\[
\boxed{\quad
\text{conjugate-kernel detailed balance}
\quad\Longleftrightarrow\quad t=b_1b_3.
\quad}
\tag{30}
\]
Every \(t\in[q,1]\) and every pair \(b_1,b_3\geq r\) with product \(t\) satisfies the full positivity region (9), so this condition is exact and sufficient.

If charge conjugation preserves this particular orbit, its mass minima satisfy \(b_1=b_3\). Then
\[
\boxed{\quad
b_1=b_3=\sqrt t,\qquad
\frac{\alpha_{4,2}}{\alpha_{4,1}}=1+\sqrt t
\quad(q\leq t<1).
\quad}
\tag{31}
\]
The sine ratio is obtained at \(t=q\), but the entire interval \(q<t<1\) is allowed. The ratio error is
\[
1+\sqrt t-\sqrt2
=\frac{t-q}{\sqrt t+r}.
\tag{32}
\]
This is a stronger stability law for the adjoint-compatible, charge-conjugation-invariant single orbit; it does not prove atom saturation.

Global charge conjugation alone may exchange two distinct orbits. It then equates the two global odd-sector envelopes, without forcing \(b_1=b_3\) in either orbit. This distinction must be kept when applying (31).

### Sharp envelope bound with adjoint-compatible invariant orbits

A useful quantitative statement survives even when different orbits supply different minima. Suppose each relevant positive-orientation orbit individually satisfies (28) and is preserved by charge conjugation, with
\[
q\leq t_j\leq t_*<1.
\]
Let \(A=\sup_jA_j>0\), and define the global \(B,C\) by (18). Since \(b_j=\sqrt{t_j}\),
\[
B=\sup_j A_j\sqrt{t_j},
\qquad C=\sup_j A_jt_j.
\]
Writing \(t=C/A\), \(b=B/A\), one has
\[
q\leq t\leq t_*,
\qquad
\max\{r,t/\sqrt{t_*}\}\leq b\leq\sqrt t.
\tag{33}
\]
For the lower bounds, use \(b_j\geq r\) and \(A_jt_j\leq\sqrt{t_*}\,A_j\sqrt{t_j}\), then take suprema. For the upper bound, \(A_j^2t_j\leq AC\) for every \(j\), hence \(B^2\leq AC\).

As \(R=(1-t)/(1-b)\) increases with \(b\), (33) gives the sharp interval
\[
\boxed{\quad
\frac{1-r\sqrt{t_*}}{1-r}
\leq
\frac{\alpha_{4,2}}{\alpha_{4,1}}
\leq
1+\sqrt{t_*}.
\quad}
\tag{34}
\]
To minimize the lower expression, use \(b=r\) for \(t\leq r\sqrt{t_*}\), where the ratio decreases with \(t\), and \(b=t/\sqrt{t_*}\) afterward, where it increases. Both pieces meet at \(t=r\sqrt{t_*}\). The upper bound follows from \(b\leq\sqrt t\) and \(t\leq t_*\).

Sharpness is explicit within the classified family. The upper bound uses one orbit with parameter \(t_*\). For the lower bound, take two positive-orientation orbits: one with amplitude one and parameter \(q\), and one with amplitude \(r/\sqrt{t_*}\) and parameter \(t_*\). Both are individually adjoint compatible and charge-conjugation invariant. Their envelope has
\[
A=1,\qquad B=r,\qquad C=r\sqrt{t_*},
\]
which realizes the lower bound. This is an algebraic sharpness construction, not a finite-lattice spectral calculation or an asserted gauge-theory phase.

Equivalently,
\[
-\frac{r}{1-r}(\sqrt{t_*}-r)
\leq
\frac{\alpha_{4,2}}{\alpha_{4,1}}-\sqrt2
\leq
\sqrt{t_*}-r.
\tag{35}
\]
A common upper atom deficit therefore controls the ratio uniformly over the competing envelope even though each sector can select a different orbit. There is also a strictness bound:
\[
\alpha_{4,1}\geq\frac{A}{g}(1-\sqrt{t_*})>0,\qquad
\alpha_{4,2}\geq\frac{A}{g}(1-t_*)>0.
\tag{36}
\]
The requirements \(A>0\), \(t_*<1\), control of all competing branches, and physical adjoint implementation remain substantive.

The orientation-reversed branches bounded by \(qA\) discussed after (20) are still harmless here, because \(t_*\leq1\). Thus that controlled class need not be discarded from the envelope theorem.

## What a commuting right action does and does not add

At the level of kernel relations, every representation above admits the mirrored action
\[
P_R=\bar P_L,\qquad
\bar P_R=P_L,\qquad
A_R=A_L,\qquad T_R=T_L.
\tag{37}
\]
The maps commute, have the opposite fundamental charge, obey all the same hypergroup identities, and have the same real mass eigenvalue \(r\). Thus merely adding commuting left/right actions, the expected parity identification, and their mass eigenvalues does not remove any point of (9). A physical right cup may carry additional independent structure, but it must be used explicitly.

Even the proven adjoint relation would not automatically reduce an orbit to eight points. There is an exact twelve-phase kernel construction showing this. On each of four flux blocks, take three points with uniform conditional probability. Put
\[
E_3=\frac13\mathbf1\mathbf1^T,\qquad
J=\frac1{\sqrt3}
\begin{pmatrix}
0&1&-1\\
-1&0&1\\
1&-1&0
\end{pmatrix}.
\]
Then
\[
J^T=-J,\qquad J^2=-(I-E_3),\qquad JE_3=E_3J=0.
\]
Set
\[
U=V=E_3+rJ,\qquad
\bar U=\bar V=E_3-rJ.
\tag{38}
\]
All entries are strictly positive because \(r<1/\sqrt3\). The products satisfy
\[
UV=E_3-q(I-E_3)=(1+q)E_3-qI.
\]
The conjugate matrices are the ordinary transposes, so the full kernels satisfy detailed balance with their uniform stationary measure. The action is irreducible: the neutral kernel has positive off-diagonal entries inside each block, and the fundamental kernel connects successive blocks. It therefore has one twelve-point orbit. Equation (37) supplies a commuting mirrored copy as well.

This construction is necessary to delimit the inference: positive fusion, conjugate adjointness and a commuting mirrored action together still allow \(n>2\). It is a finite probability model, not a realization of local fermionic junction fields, the source electric form, or the adjoint-QCD Hamiltonian. The additional physical finite-index module or dynamics must exclude it if the actual orbit is to have a simple mass character.

## Concrete next physical condition

The new algebraic problem is quantitative rather than an unspecified request to identify a full infrared theory.

1. Preserve the two-sided conditional-expectation identity (27) in the actual charged gauge lift, including the flux observable and the phase-selector core. This would make (28) a proved physical constraint instead of an extra assumption.
2. Control the realized mass-character multiplicity, or otherwise exclude competing \(n>2\) kernel modules using the physical source/current representation.
3. For the resulting eight-phase components, obtain a uniform upper bound on the neutral conditional Haar atom deficit. Equations (16), (20) and, with the appropriate adjoint/conjugation premises, (34)–(36) turn it directly into a sine-error and strictness estimate.
4. Retain the amplitude envelope and orientation threshold. A bound on one selected orbit cannot replace control of all tangent minima.

The reference's ordinary spatial RP and finite-index number alone do not establish any of these missing physical implications. The source provides a valid local adjoint identity, and this note identifies its exact extension target and its precise finite-orbit consequences.


# Compact-source exterior current

Date: 2026-11-29. This note extends the actual full-norm well
concentration argument to physical fields with a small, compactly
supported strong source. The source and its complete finite charge
orbit vanish literally on the exterior current region. No general
weighted-source limiting-absorption estimate is assumed.

The consequence is new for the actual orthogonal well-core
complement of [core complement return][return]: for sufficiently
large angular type it has no point spectrum in the complete scaled
well window. On its actual L2 range, compact strong sources satisfy
a polynomial solution estimate. This removes the homogeneous datum
in the exact Cayley return relation. It does not remove the
inhomogeneous exterior return or determine the original Hamiltonian's
embedded-eigenstate kernel.

## A fixed source graph and window

Use the actual scaled physical operator
\[
 H_h=H_3/L,\qquad L=h^{-2/3},\qquad hk=j=\sqrt3/2,
 \qquad \lambda_k=(k,k,0,0),
 \tag{F.1}
\]
with all fixed compatible physical discrete conditions. Let
\[
 I_h=[E_0-C_-h,E_0+C_+h],\qquad E_0=9/2,
 \qquad C_-,C_+>0.
 \tag{F.2}
\]
The full magnetic factor and all Clifford variables remain.
Write \(\mathcal Y_h=D(q_h)\) with norm
\(\|u\|_{\mathcal Y_h}^2=q_h[u]+\|u\|^2\).
For a fixed source ball \(\{|X|/L\le R_c\}\), define the
strong source norm
\[
 \mathfrak g_h(F)=\sum_{m=0}^{17}\|H_h^mF\|.
 \tag{F.3}
\]
Its domain is \(D(H_h^{17})\). The fixed upper index
seventeen pays every product of the sixteen normalized charges,
its energy form, and the domain approximations below. No graph
order is allowed to grow with \(h^{-1}\).

The first result is:
\[
\boxed{
\begin{gathered}
 \|u_h\|=1,\quad (H_h-z_h)u_h=F_h,\quad z_h\in I_h,\\
 \operatorname{supp}F_h\subset\{|X|/L\le R_c\},\qquad
 \mathfrak g_h(F_h)=o(h)\\
 \Longrightarrow\quad
 \|\mathbf1_{\{X/L\notin U\}}u_h\|\longrightarrow0
 \quad\text{for every neighborhood }U\supset\mathcal W.
\end{gathered}}
 \tag{F.4}
\]
Here \(\mathcal W\) is the full equilateral commuting well
orbit of [compact core concentration][compact]. The fields
need not be eigenvectors. The strong source hypothesis and its
fixed physical support are used explicitly in the proof.

## The complete forced charge orbit

Let \(\mathcal Q_\alpha=L^{-1/2}Q_\alpha\), so
\(\mathcal Q_\alpha^2=H_h\) on the physical space. For each
ordered subset \(I\subset\{1,\ldots,16\}\), put
\[
 \zeta_I=z_h^{-|I|/2}\mathcal Q_Iu_h,
 \qquad
 F_I=z_h^{-|I|/2}\mathcal Q_IF_h.
 \tag{F.5}
\]
The actual physical charge algebra and strong commutation with
\(H_h\) give
\[
 (H_h-z_h)\zeta_I=F_I,
 \qquad
 \mathcal Q_\alpha\zeta_I=
 \begin{cases}
  \pm\sqrt{z_h}\,\zeta_{I\cup\{\alpha\}},&\alpha\notin I,\\
  \pm\sqrt{z_h}\,\zeta_{I\setminus\{\alpha\}}
      \pm z_h^{-1/2}F_{I\setminus\{\alpha\}},&\alpha\in I.
 \end{cases}
 \tag{F.6}
\]
The signs are the ordering signs, fixed together within each
charge pair. They are irrelevant to norm bounds, but are not
dropped from paired current identities.

These are legitimate strong expressions. From
\(H_hu_h=z_hu_h+F_h\), induction gives
\(u_h\in D(H_h^{18})\) and, for every integer \(1\le p\le18\),
\[
 H_h^pu_h=z_h^pu_h+
       \sum_{m=0}^{p-1}z_h^{p-1-m}H_h^mF_h.
 \tag{F.7}
\]
Only values with an available source graph are used. Charge
products satisfy \(\mathcal Q_I^*\mathcal Q_I=H_h^{|I|}\)
by closure of the physical algebra. The scalar products of
(F.7), for \(p\le17\), consequently give, uniformly over
this finite family,
\[
 \|\zeta_I\|^2=1+o(h),\qquad
 q_h[\zeta_I]=z_h+o(h),\qquad
 \|F_I\|\le C\mathfrak g_h(F_h)=o(h).
 \tag{F.8}
\]
The first identity uses \(p=|I|\), the second
\(p=|I|+1\). Positivity of \(H_h\) and the available
higher graph justify the intermediate half-integer charge
norms. In particular no assumption that these are exact
eigenvectors, or exact norm-preserving charge partners, is made.

Every charge is a local first-order differential operator
with polynomial physical coefficients. Hence
\[
 \operatorname{supp}F_I\subset\operatorname{supp}F_h
                      \subset\{|X|/L\le R_c\}.
 \tag{F.9}
\]
On any region separated from this fixed source ball, both the
weak equation and the paired charge algebra (F.6) are exactly
homogeneous. The representation-theoretic bounded shift of the
second ordinary row, at least \(k-8\), is the same one proved
in [unprojected angular current][angular]. It concerns the
transformation law of the charge products and does not require
an eigen-equation. An individual partner is not assigned the
original ordinary type.

## Compact concentration with the source retained

The compact part of [compact core concentration][compact]
extends to (F.4) as follows. For a compact invariant physical
multiplier \(\chi\), the exact scaled IMS identity is
\[
 q_h[\chi u_h]
  =z_h\|\chi u_h\|^2
    +\operatorname{Re}\langle\chi^2u_h,F_h\rangle
    +\frac{h^2}{2}\||d\chi|u_h\|^2.
 \tag{F.10}
\]
The new term is \(o(h)\). Thus the Cartesian kinetic bound,
quartic localization, actual all-form occupation tail, and
fixed-occupation coordinate comparison in (C.4)--(C.12) have
the same uniform bounds. The exact angular central characters
are unchanged because the original field still has the stated
ordinary type. Every compact principal measure is therefore
on the same regular rank-two commuting set.

For the actual finite Hermite column and a buffered compact
phase cutoff, taking the adjoint of the actual intertwining
identity now gives the additional source \(J_h^*F_h\).
On such tests \(J_hA_h\) is uniformly bounded, by
(C.15)--(C.17). Consequently this additional term is
\(o(h)\) in every required finite negative semiclassical
Sobolev norm after increasing the fixed test order. The actual
finite-column remainder can also be made \(o(h)\).
The characteristic condition only needs \(o(1)\).
For each complete-band compact-phase current, the new right
side is bounded by
\[
 h^{-1}\|F_h\|\,\|A_hu_h\|=o(1).
 \tag{F.11}
\]
Thus the same trace-current invariance holds. In particular,
the complete pair-crossing blocks, internal degeneracies and
off-diagonal coherence are treated exactly as in that proof;
no branch is omitted because the source is small.

The complete nontriangle-flow residence argument and triangle
minimum then imply
\[
 \|\chi u_h\|\longrightarrow0
 \quad\text{for every compact cutoff supported away from }\mathcal W.
 \tag{F.12}
\]
This is only compact concentration at this stage. Escape of
mass to scaled infinity has not yet been excluded.

## Choosing an exterior with literally zero source

Choose a fixed \(R_0\) sufficiently large that every actual
exterior chart, its enlarged annuli, all matched-neck sources,
and the inner current shell have physical support outside the
source ball in (F.9). The support comparison is the one in
[actual exterior current][current], (AC.9)--(AC.12), and
[escape current domain][domain], before (D.15).
Enlarge \(R_0\) also so that
\[
 r_*=LR_0\ge C_0(E_h+1),\qquad E_h=Lz_h,
 \tag{F.13}
\]
uniformly on (F.2). Such a fixed choice is possible because
\(z_h\) remains in a fixed compact positive interval and
the geometric support comparisons have fixed constants.

In unscaled variables, (F.9) says that every source in the
complete charge orbit vanishes on these supports. Therefore:

* the actual complementary weak equation (AC.9) has exactly
  its old cutoff source and no additional forcing;
* the paired extracted equations (AC.13) and weak current
  identity (AC.14) have exactly their old defects;
* the nested complementary reconstruction (AC.21), the
  differentiated chart comparison (AC.23), and the full signed
  neck estimate (AC.28) remain their literal actual equations;
* the annular IMS identity (AC.30) used for physical mass
  detection is exact on every such localized field.

This is stronger than estimating a new arbitrary source by
comparison with a scalar current. It uses the support of the
specific source in (F.4) and locality before extraction.
The compact fast supports of the actual embeddings and their
derivatives are part of the support comparison. A slow base
cutoff alone, with an unrestricted unknown fast coordinate,
would not justify the assertion.

The two global budgets also remain valid. The extraction
bound (AC.3), or (D.2), holds for every physical form vector.
Equation (F.8), after multiplying energies by \(L\), gives
\[
 \sum_{I,a,r}
  \bigl(q_{K_a}[f_{a,I,r}]+\|f_{a,I,r}\|^2\bigr)
                  \le C(E_h+1),\qquad
 \sum_{r\ge r_*}b_r^2\le C.
 \tag{F.14}
\]
Orbit sums may be averaged with the same fixed weights as
before. Exact equality of the global orbit norms is unnecessary;
(F.8) is uniform. On the current supports, its paired algebra
is exact by (F.9).

## The inner shell and the actual limiting current

Choose finitely many buffered scaled annuli around the inner
current shell, all disjoint from both the source ball and
\(\mathcal W\). Equation (F.12) starts the induction with
vanishing mass for \(u_h\). For every charge partner, local
IMS on those annuli has no source term, and
\[
 [\mathcal Q_\alpha,\chi]=-ih\,c_\alpha(d\chi)
 \tag{F.15}
\]
has uniformly bounded Clifford coefficient. Applying the
charge product rule through the finite ordered orbit, with
nested buffers, therefore gives
\[
 \|\chi\zeta_I\|\longrightarrow0,\qquad
 q_h[\chi\zeta_I]\longrightarrow0
 \quad\text{for every }I.
 \tag{F.16}
\]
This is the same local argument as (D.11)--(D.14), now valid
because the source vanishes there. No separate concentration
theorem for a shifted ordinary type is being used.

The all-form extraction bound applied to these physically
localized fields yields the inner-shell quantities
\(\mathcal M_L=o(1)\), \(\mathcal Q_L=o(L)\) in (D.15).
Thus the complete signed inner current term, divided by
\(L^3\), tends to zero by the derivative calculation
(D.16)--(D.17). This includes the matched Hamiltonian neck
and the complementary response.

At each fixed \(h,s>0\), the outer cutoff can be removed
using the strong unweighted sum in (F.14), exactly as in
(D.9). The sources are already zero there. The weak equations
on compact exterior supports have the required physical
regularity by (F.7) and the smooth actual extractions.
Next send \(s\downarrow0\); the actual bulk and neck error
bounds have the same summable majorant and are uniform in
\(s\). Finally send \(h\to0\).

Consequently the *actual assembled current*, not a replacement
comparison current, gives the extension of (G.29):
\[
 c j^2\mathcal M_{h,0}
 \le C\eta\bigl(z_h+L^{-1}+o(1)\bigr)
                    +C_\eta h^2+o(1),\qquad \eta>0.
 \tag{F.17}
\]
The small Young parameters for the kinetic absorption remain
separate from the child-energy trade parameter \(\eta\).
All complete child continuous spectra and the regular
three-singleton coefficient remain in \(\mathcal M_{h,0}\).
The actual physical reconstruction estimate (AC.32) has the
same \(O(L^{-3})\) loss because its annular source is zero.
The finite orbit average contains \(u_h\) with fixed positive
weight, even though its members' local masses need not agree.

For each fixed \(\eta>0\), let \(h\to0\) in (F.17), and
then let \(\eta\downarrow0\). The physical exterior mass
vanishes beyond this sufficiently large fixed scaled onset.
Combining it with (F.12) proves (F.4).

## Uniform observation for a compact strong source

Fix \(\delta>0\). Make the common well-column and auxiliary
choices for the whole window (F.2), with complete auxiliary
core projection
\[
 P_{\rm low}=\mathbf1_{(-\infty,E_0+(C_++\delta)h]}
                              (K_h^{\rm aux}).
 \tag{F.18}
\]
Its complementary auxiliary spectrum stays at least
\(\delta h\) above every energy in the window. The exact
compact column \(\mathcal I_h\), Gram-normalized isometry \(U_h\),
and projection \(P=U_hU_h^*\) are those in
[core complement return][return], (Q.2)--(Q.4).
The actual observation may be taken as \(\mathcal I_h^*\): its
operator-norm difference from the observation in (B.27) is
\(O(h^N)\) for the chosen fixed order and is absorbed there.

For a fixed source ball containing these columns, there are
\(C,h_0>0\), uniform for \(z\in I_h\), such that
\[
\boxed{
 \|u\|_{\mathcal Y_h}
 \le C\left[h^{-1}\mathfrak g_h((H_h-z)u)
                          +\|\mathcal I_h^*u\|\right]
 }
 \tag{F.19}
\]
whenever \(u\in D(H_h)\) is in the physical symmetry sector
and its displayed source belongs to \(D(H_h^{17})\) and
is supported in that fixed ball.

Here is the uniform contradiction argument. If the L2 version
of (F.19) failed for arbitrarily small \(h\), normalize a
violating sequence to \(\|u_h\|=1\). Its strong source
would be \(o(h)\), and \(\mathcal I_h^*u_h=o(1)\). The compact-source
theorem (F.4) gives \(\|w u_h\|=o(1)\) for the absorber
of [actual low boundary][boundary]. Its exact observation
estimate (B.27), after the just-stated change of observation,
would imply
\[
 1\le C\left[h^{-1}\|F_h\|_{\mathcal Y_h^*}
                   +\|\mathcal I_h^*u_h\|+\|w u_h\|\right]=o(1),
 \tag{F.20}
\]
a contradiction. This proves a uniform constant for sufficiently
small \(h\) on the entire window. Finally
\(q_h[u]=z\|u\|^2+\operatorname{Re}\langle u,F\rangle\)
upgrades the L2 estimate to (F.19). The constants may depend
on the fixed source ball, window, \(\delta\), and chosen
finite column order, but not on the energy inside the window.

## Paying the strong graph of the actual core column

For any prescribed fixed \(N>2\), the core construction can
be made once, common to the whole window, so that
\[
 \sum_{m=0}^{17}\|H_h^mU_h\|_{\mathcal C_h\to L^2}\le C_N,
 \qquad
 \sum_{m=0}^{17}\|H_h^mV_h\|_{\mathcal C_h\to L^2}
                         \le C_Nh^N,
 \qquad V_h=QH_hU_h.
 \tag{F.21}
\]
All these columns have support in the same fixed scaled compact
set. This strengthens only the fixed finite graph realization
of (Q.2), not its formal asymptotic order.

To verify (F.21), start with a sufficiently high finite
intertwining column of [occupied rotating well][well],
(W.29a)--(W.38). On its complete auxiliary low space every
fixed slow semiclassical graph is uniformly bounded. The
finite-column output consists of finite Hermite jets, with
uniform fast moments of any preassigned order. Applying a
fixed word of at most eighteen actual scaled Hamiltonians to
the column or its intertwining residual only adds finitely
many fast moments and slow derivatives to those in (W.29a).
In the actual normal tube the Hamiltonian has the same
finite-order coefficient expansion. In particular, because
\(V_4=dV_4=0\) at a commuting base,
\(h^{-2}V_4(b+ht)=O(t^2)+hO(t^3)+h^2O(t^4)\);
there is no unaccounted negative power from applying this
potential to a finite jet. Its differentiated
Taylor remainders have those higher finite graph bounds.
Thus increasing the fixed formal order and the fixed graph
orders gives
\[
 \sum_{m=0}^{17}
 \|H_h^m(H_h\mathcal I_h-\mathcal I_hK_h^{\rm aux,c})\|
                                      \le C_Nh^N,
 \qquad
 \sum_{m=0}^{18}\|H_h^m\mathcal I_h\|\le C_N.
 \tag{F.22}
\]
The physical fast cutoff errors obey the same statement:
each of these fixed differential words costs only a finite
power and finitely many derivatives, while the finite jets
have arbitrary fixed fast weights. Take those weights large
enough before taking \(h\to0\). The compact slow cutoff
and phase changes are paid on the auxiliary low space by
(W.36), in every required fixed graph. No norm estimate for
an arbitrary high-fast input is used.

The exact Gram square root acts only on the finite core,
and its norms are uniformly bounded. For
\(E_h^{\rm col}=H_h\mathcal I_h-\mathcal I_hK_h^{\rm aux,c}\), one has
\[
 V_h=Q E_h^{\rm col}G_h^{-1/2},\qquad
 H_h^mQ E_h^{\rm col}
 =H_h^mE_h^{\rm col}-H_h^mU_hU_h^*E_h^{\rm col}.
 \tag{F.23}
\]
Equations (F.22)--(F.23) prove (F.21), including the
noncommutation of \(Q\) with \(H_h\). Actual physical
Hamiltonians and charges are local, so none of these finite
words enlarges the compact support. Equivariance makes the
norm estimates uniform on the full magnetic factor and all
coherent core vectors.

## The actual complement has no point spectrum in this window

Keep this fixed high-order core and set
\[
 H_Q=QH_hQ\big|_{Q\mathcal H},\qquad D(H_Q)=QD(H_h).
\]
Its self-adjoint realization and inherited form domain are
proved in (Q.7). If \(v\in D(H_Q)\) satisfies
\((H_Q-z)v=g\), then its actual full-space equation is
\[
 (H_h-z)v=g+U_hV_h^*v,\qquad \mathcal I_h^*v=0.
 \tag{F.24}
\]
Suppose \(g\in Q\mathcal H\cap D(H_h^{17})\) has support
in the fixed source ball. The second source in (F.24) is
supported there as well, and (F.21) gives
\[
 \mathfrak g_h(U_hV_h^*v)\le C_Nh^N\|v\|.
\]
Apply (F.19) to (F.24), and absorb \(C_Nh^{N-1}\|v\|\).
This proves the actual range estimate
\[
 \boxed{
 \|v\|_{\mathcal Y_h}\le C_Nh^{-1}\mathfrak g_h(g),
 \quad (H_Q-z)v=g,\quad z\in I_h.
 }
 \tag{F.25}
\]
The assertion concerns solutions which actually belong to L2.
It does not claim that every compact source has such a
solution, or replace that range condition by an outgoing
boundary value.

Taking \(g=0\) in (F.25) gives
\[
 \boxed{\ker(H_Q-z)=\{0\},\qquad z\in I_h,
                \quad 0<h<h_N.}
 \tag{F.26}
\]
The constants and \(h_N\) are uniform across the entire
window. This is a point-spectrum exclusion for the *actual
orthogonal core complement*. It is not an exclusion for
\(H_h\), whose finite core is still present.

## The same-field consequence and the remaining range question

For an actual original eigenfield write
\[
 \Psi=U_hc+v,\qquad c=U_h^*\Psi,\quad v=Q\Psi.
\]
Its complement equation has the literal compact source
\(g=-V_hc\), with the same support and strong graph bound
as (F.21). Thus
\[
 \boxed{
 \|Q\Psi\|_{\mathcal Y_h}\le C_Nh^{N-1}\|c\|,
 \qquad
 \|(K_h-z)c\|\le C_Nh^{2N-1}\|c\|,
 \quad K_h=U_h^*H_hU_h.}
 \tag{F.27}
\]
The second bound uses the actual core row and \(\|V_h\|=O(h^N)\).
This is a global polynomial estimate for the same eigenfield,
including its low-band exterior component. It does not imply
a fixed-action exponential relative estimate; multiplying
\(h^{N-1}\) by \(e^{S/h}\) is still uncontrolled for every
fixed \(N\).

The exact bijection (Q.26) in [core complement return][return]
now yields
\[
 \boxed{\ker(1+S(z))=\{0\},\qquad P_-(z)=0,
                             \quad z\in I_h.}
 \tag{F.28}
\]
The homogeneous datum \(d_-\) can therefore be removed from
(Q.24)--(Q.25). The remaining vector \(\mathcal Bc\) must
still satisfy the spectral-integrability range condition
(Q.23), and the undamped Cayley response remains unbounded
near the essential spectral point \(-1\). The physical
open-channel Weyl construction in that note is consistent
with (F.28): essential approximate spectrum is not point
spectrum.

No limiting-absorption estimate for general noncompact
weighted sources, no physical outgoing amplitude, and no
injectivity of the original finite-core matching kernel
has been inferred. Those require control of the remaining
actual range and return relation.

[return]: core-complement-return.md
[boundary]: actual-low-boundary.md
[compact]: compact-core-concentration.md
[angular]: unprojected-angular-current.md
[current]: actual-exterior-current.md
[domain]: escape-current-domain.md
[well]: occupied-rotating-well.md

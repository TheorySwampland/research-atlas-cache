# Unprojected angular current

Date: 2026-11-29. This note supplies the angular part of the exterior
current for the same actual SU(3) field. The binary estimate uses the
complete SU(2) child form, including its continuous spectrum. It uses
no child spectral cutoff. It also records the actual extraction
graph estimate and the exact two-charge energy identity needed to
apply that estimate to the extracted field.

The last section proves the corresponding angular coercivity for
the regular scalar comparison and the exact smoothed maximum used
in [the assembled escape][assembled]. Positive radial and angular
kinetic fractions are retained for the actual source estimates.
The source pairing, overlap assembly, and limiting current domain
are separate steps; this note does not discard their defects.

All main-repository inputs are read-only at
[commit 5394bf6][main]. The full child theorem and the tensor-support
argument used below were proved in [Child angular budget][child],
(A.2) and (A.20)--(A.24).

## Full binary form

Let the ordinary parent be
\(\lambda_k=(k,k,0,0)\). Use physical outer radius \(r=|y|\),
scaled radius \(R=r/L\), and
\[
 \epsilon=L^{-3/2},\qquad \epsilon k=j>0,\qquad E=Lz.
\tag{U.1}
\]
Here \(j\) is fixed and \(z\) ranges over a fixed bounded positive
interval. The unitary dilation acts only on the outer coordinate.
The exact comparison operator is
\[
 K_L=\frac{H_2}{L}-\frac{\epsilon^2}{2}\Delta_Y,\qquad
 \Lambda_Y^2=-\Delta_{\mathbb S^8}.
\tag{U.2}
\]
The child variable and its full physical fermion module are
retained. In particular, \(H_2/L\) in (U.2) is not a finite matrix.

Allow a finite collection of ordinary parent types \(\lambda'\)
with \(\lambda'_2\ge k-d\), for a fixed \(d\ge0\).
If \(\nu\) is an ordinary child type and \(\ell\) an outer spherical
harmonic degree, the actual relative Clifford module gives
\[
 \ell\ge(k-d-\nu_2-2)_+,\qquad
 H_2|_\nu\ge c_*(\nu_2-C_*)_+^{4/3}.
\tag{U.3}
\]
The second inequality is the full closed-form inequality, rather
than a statement only about child eigenvalues. All these
projectors commute with \(H_2\) and with the outer radial
coordinate. On their joint direct sum and spectral integral,
\[
 \epsilon^2\ell(\ell+7)
 \ge j^2-\frac{2j^2}{k}(\nu_2+2+d),\qquad
 \nu_2\le C_*+c_*^{-3/4}H_2^{3/4}.
\tag{U.4}
\]
The first estimate follows from
\((k-t)_+^2\ge k^2-2kt\), including \(t\ge k\).

For every \(\eta>0\), maximizing
\(A x^{3/4}-b x\) over \(x\ge0\) gives
\[
 A x^{3/4}-b x\le\frac{27A^4}{256b^3}.
\]
With \(A=2j^2c_*^{-3/4}/k\), \(b=\eta/L\), and
\(L^3=k^2/j^2\), (U.4) proves
\[
 \boxed{\quad
 \epsilon^2\Lambda_Y^2+\eta\frac{H_2}{L}
 \ \ge\ \kappa_{k,\eta,d} I,\qquad
 \kappa_{k,\eta,d}
 =j^2-\frac{2j^2(C_*+2+d)}{k}
       -\frac{27j^6}{16c_*^3\eta^3k^2}.
 \quad}
\tag{U.5}
\]
This is an inequality of nonnegative closed forms on the specified
whole binary parent support. In particular it keeps all child
energy degeneracies and all coherent sums inside a degeneracy.
It makes no assumption about the first child row, child threshold
spacing, or a finite occupation approximation.

Let \(w=w(R)\ge0\) be a bounded radial weight. Since \(H_2\) and
\(\Lambda_Y^2\) commute with \(w\), the weighted version is exactly
\[
 \epsilon^2\|\Lambda_Y\sqrt w\,f\|^2+
 \eta q_{H_2/L}[\sqrt w\,f]
 \ge\kappa_{k,\eta,d}\|\sqrt w\,f\|^2.
\tag{U.6}
\]
No derivative of \(w\) enters (U.6). If a further invariant
localization \(\theta\) is needed, apply (U.5) to \(\theta f\);
its actual form derivatives must be retained in any graph bound.

## Ordinary type of the charge orbit

Suppose \(H_3\Psi=E\Psi\), \(E>0\), and initially
\(\Psi\) has ordinary type \(\lambda_k\). On this eigenspace set
\[
 \Gamma_\alpha=E^{-1/2}Q_\alpha,\qquad
 \{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}.
\tag{U.7}
\]
The charge transforms as the spatial spinor \(16\), so
\(\Gamma_\alpha\Psi\) need not have type \(\lambda_k\).
Its ordinary support is contained in \(V_{\lambda_k}\otimes16\),
and consequently \(\lambda'_2\ge k-\tfrac12\).
More generally the ordered products of at most sixteen charges
transform inside the finite exterior algebra of that spinor.
Every weight-coordinate shift there has absolute value at most
eight. Thus every vector in the finite normalized-charge orbit has
\[
 \lambda'_2\ge k-8,\qquad
 \|\Gamma_I\Psi\|=\|\Psi\|,\qquad
 H_3\Gamma_I\Psi=E\Gamma_I\Psi.
\tag{U.8}
\]
The necessary tensor-weight rule is the one proved in [the child
note][child], (A.22); it also applies to spinorial ordinary types.
The uniform choice \(d=8\) in (U.5) covers this entire orbit.

Charges can change fermion parity and the chosen charge-conjugation
sector. The estimates here apply to the full physical gauge
space and hence to every auxiliary orbit vector. This use does
not change the sector of the original field or replace it by a
choice of unrelated fields. The orbit is determined by that one
field. Exact invariant extractions preserve its stated ordinary
support.

## Actual extraction and graph estimate

Fix a small invariant \(2+1\) tube and the actual covariant
fast-section extraction \(L_r\) with the exact slice density.
Physical dyadic radii are denoted by \(r\) in this section.
Use bounded-overlap invariant annular and conic cutoffs with
derivative \(O(r^{-1})\). The pinned
[weighted covariant charge defect][defect], (1), (14)--(20) and
its section **Domain justification**, prove for every physical
charge-domain input \(\phi\)
\[
 \begin{split}
 F_{\alpha,r}(\phi)&=S_\alpha L_r\phi-L_rQ_\alpha\phi,\\
 \sum_r\|\langle y\rangle F_{\alpha,r}(\phi)\|^2
 &\le C_\delta\bigl(q_3[\phi]+\|\phi\|^2\bigr),\\
 \sum_r\|L_r\phi\|^2&\le C_\delta\|\phi\|^2 .
 \end{split}
\tag{U.9}
\]
Here \(S_\alpha^2=K=H_2-\Delta_y/2\). The coefficient and its
defect have the actual projected slow support
\(|y|\asymp r\), \(|B_{\rm int}|\le C\delta r\).
Fast contraction creates no new slow support.

For clarity, (U.9) includes all four terms of the pinned
equation (14): the covariant fast-charge defect, the full
moving-slice remainder, the derivative of the bra, and the literal
physical cutoff commutator. In particular the conic overlap
source is part of \(F_{\alpha,r}\).
The theorem is a global form theorem, not an estimate whose
constant depends on an eigenvalue or angular label.

The actual identity in (U.9), closedness of \(S_\alpha\), and
bounded overlap give
\[
 \boxed{\quad
 \sum_r q_K[L_r\phi]
 =\sum_r\|S_\alpha L_r\phi\|^2
 \le C_\delta\bigl(q_3[\phi]+\|\phi\|^2\bigr).
 \quad}
\tag{U.10}
\]
It is initially proved on the invariant physical core, then
extended by the common charge graph norm, exactly as in the
pinned domain argument. It assumes no separate unweighted
kinetic or quartic moment of \(\phi\).
The final **Regular singleton corollary** of the same pinned
note proves (U.9)--(U.10) also for the invariant regular scalar
extraction, with the exact free charges on \(\mathbb R^{18}\).

After the outer-only unitary dilation \(\mathcal D_L\), put
\[
 f_{I,r}=\mathcal D_L L_r\Gamma_I\Psi,\qquad
 \widehat F_{I,r}
   =L^{-1/2}\mathcal D_LF_{\alpha,r}(\Gamma_I\Psi),\qquad
 S_{\alpha,L}=L^{-1/2}\mathcal D_LS_\alpha\mathcal D_L^{-1}.
\]
Then \(S_{\alpha,L}^2=K_L\), and for each fixed finite orbit
family
\[
 \sum_{I,r}q_{K_L}[f_{I,r}]
 \le C_\delta(z+L^{-1})\|\Psi\|^2.
\tag{U.11}
\]
This is an actual same-field bound for the entire child space.
In particular it replaces the use of a nonlocal child-energy
projector in (U.5).

## The same-charge energy identity

Fix one charge and use the two actual fields
\(\zeta_0=\Psi\), \(\zeta_1=\Gamma_\alpha\Psi\). Use the same
extraction and the same invariant cutoffs for both. Incorporate
a smooth exterior onset \(|y|\ge LR_0\), \(R_0\ge1\), whose
derivative remains \(O(|y|^{-1})\). All its derivatives remain
inside (U.9). Then, with \(j_0\in\{0,1\}\),
\[
 S_{\alpha,L}f_{j_0,r}
 =\sqrt z\,f_{1-j_0,r}+\widehat F_{j_0,r},\qquad
 \sum_{j_0,r}\|\widehat F_{j_0,r}\|^2
 \le\frac{C_\delta(z+L^{-1})}{L^2R_0^2}\|\Psi\|^2 .
\tag{U.12}
\]
The factor \(L^{-2}\) follows by first using the physical
\(\langle y\rangle\) weight on \(|y|\ge LR_0\) and then dividing
the squared charge norm by \(L\).

Set \(\mathcal M=\sum_{j_0,r}\|f_{j_0,r}\|^2\).
Squaring the two equations and summing gives the exact identity
\[
 \begin{split}
 \mathcal E
 &:=
 \sum_{j_0,r}q_{K_L}[f_{j_0,r}]-z\mathcal M\\
 &=2\sqrt z\,\operatorname{Re}
   \sum_{j_0,r}\langle f_{1-j_0,r},\widehat F_{j_0,r}\rangle
    +\sum_{j_0,r}\|\widehat F_{j_0,r}\|^2,\\
 |\mathcal E|&\le
 \frac{C_\delta}{LR_0}\|\Psi\|^2 .
 \end{split}
\tag{U.13}
\]
The last line uses bounded overlap and bounded \(z\).
Thus the energy penalty in (U.5) can be charged to the mass
of the same extracted pair, with its full source error retained.
No lower bound on the ratio of retained mass to global mass is
assumed.

The weighted form of this identity is equally literal. For
\(0\le w\le1\), put \(f^w=\sqrt w f\), and replace the defect by
\[
 \widehat F^w_{j_0,r}
  =\sqrt w\,\widehat F_{j_0,r}
    +[S_{\alpha,L},\sqrt w]f_{j_0,r}.
\tag{U.14}
\]
If \(|\partial_R\sqrt w|\le C\sqrt w/R\), the added commutator
has norm at most \(C\epsilon\|f_{j_0,r}\|/R_0\).
Since \(\epsilon\le L^{-1}\) for \(L\ge1\), (U.12)--(U.13)
hold with weighted mass and energy and with the same order of
error. In particular this applies uniformly for
\[
 w_s(R)=(1+sR)^{-2},\qquad s\ge0.
\tag{U.15}
\]
There is no commutation assumption about a conic cutoff here:
its derivative was already retained in (U.9).

## Binary current with reserved kinetic energy

After the radial half-density transformation in nine outer
dimensions, \(p_R=-i\epsilon\partial_R\) and
\[
 K_L=\frac{p_R^2}{2}+\frac{H_2}{L}
       +\frac{\epsilon^2(\Lambda_Y^2+12)}{2R^2}.
\tag{U.16}
\]
For \(a_s(R)=R^3/(1+sR)^2\) and
\(A_s=(a_sp_R+p_Ra_s)/2\), the compact radial test-core identity is
\[
 \begin{split}
 \mathfrak c_s[f]
 &:=
 \left\langle f,\frac{i}{\epsilon}[K_L,A_s]f\right\rangle\\
 &=\|\,\sqrt{a_s'}p_Rf\,\|^2
  +\epsilon^2\langle f,w_s(\Lambda_Y^2+12)f\rangle
  -\frac{\epsilon^2}{4}\langle f,a_s'''f\rangle,\\
 a_s'&=\frac{R^2(3+sR)}{(1+sR)^3}\ge R^2w_s,\qquad
 a_s'''=\frac{6(1-3sR)}{(1+sR)^5}\le6w_s .
 \end{split}
\tag{U.17}
\]
In particular \(s=0\) gives precisely
\(3\|Rp_Rf\|^2+\epsilon^2\|\Lambda_Yf\|^2+
(21/2)\epsilon^2\|f\|^2\).
The internal \(H_2\) commutes with \(A_s\) exactly.

Apply (U.6) with parameter \(2\eta\) to half of the angular
term in (U.17). Dropping only the nonnegative residual
\((21/2)\epsilon^2\|\sqrt{w_s}f\|^2\) gives
\[
 \begin{split}
 \mathfrak c_s[f]\ge{}&
 \|\sqrt{a_s'}p_Rf\|^2+
 \frac{\epsilon^2}{2}\|\Lambda_Y\sqrt{w_s}f\|^2\\
 &+\left[
    \frac{j^2}{2}-\frac{j^2(C_*+2+d)}{k}
    -\frac{27j^6}{256c_*^3\eta^3k^2}
   \right]\|\sqrt{w_s}f\|^2
   -\eta q_{H_2/L}[\sqrt{w_s}f].
 \end{split}
\tag{U.18}
\]
Both displayed kinetic terms remain available for actual source
pairings. This is stronger for that purpose than replacing the
entire current by its mass lower bound.

For the actual two-charge extracted family, use
\(q_{H_2/L}\le q_{K_L}\) and (U.13)--(U.15).
Choose a fixed \(\eta>0\) with \(\eta z_{\max}\le j^2/8\).
For sufficiently large \(k\), uniformly in \(s\ge0\),
\[
 \begin{split}
 \sum_{j_0,r}\mathfrak c_s[f_{j_0,r}]
 \ge{}&
 \sum_{j_0,r}
 \left(\|\sqrt{a_s'}p_Rf_{j_0,r}\|^2+
 \frac{\epsilon^2}{2}
       \|\Lambda_Y\sqrt{w_s}f_{j_0,r}\|^2\right)\\
 &+\frac{j^2}{4}\sum_{j_0,r}
             \|\sqrt{w_s}f_{j_0,r}\|^2
 -\frac{C_{\delta,\eta}}{LR_0}\|\Psi\|^2 .
 \end{split}
\tag{U.19}
\]
The current identity is first tested on compact smooth radial
vectors. Its extension to these actual coefficients uses the
regularized current domain, not a prior \(R^3p_Rf\in L^2\)
assumption. At fixed \(L,s>0\), \(a_s\) has only linear growth.
The outer cutoff limit, then \(s\downarrow0\), are addressed in
[the current domain note][domain].

## Complement version and order of limits

The mixed inequality does not require a homogeneous charge
equation. For any family \(g_\gamma\) in the same ordinary support,
(U.18) holds with the actual term
\[
 -\eta\sum_\gamma q_{H_2/L}
                 [\sqrt{w_s}g_\gamma].
\tag{U.20}
\]
For example it applies to the physical inner fast complement
\(g_2=(1-P_2)f\) whenever the compatible invariant child
extraction is used: \(P_2\) is rotation-equivariant, so the ordinary
support is preserved. It is not being claimed that \(g_2\)
satisfies the two-charge equation (U.12).

For any family with the full graph bound
\[
 \sum_\gamma q_{H_2/L}[g_\gamma]
 \le C_{\rm gr}(z+L^{-1})\|\Psi\|^2,
\tag{U.21}
\]
then (U.20) is at worst
\(-\eta C_{\rm gr}(z+L^{-1})\|\Psi\|^2\).
No derivative of \(w_s\) enters this conclusion, since \(H_2\)
acts only on the child variable. The genuine graph bound, rather
than orthogonality of \(P_2\), is required.
For the unprojected extracted \(f\), (U.21) is already (U.11).
For the complete child complement used in the assembled current,
the graph bound can be paid before the stronger neck
reconstruction. Choose child-only invariant cutoffs
\(\chi_2^2+\chi_{\rm in}^2=1\), with \(\chi_2=1\) on the
support of the scalar correction and zero before the inner
boundary of the child scalar embedding. Their transition may be
placed at child radius comparable to the physical exterior onset
\(r_*=LR_0\), so \(|d\chi_2|+|d\chi_{\rm in}|\le C/r_*\).
The spectator generator commutes with these cutoffs exactly.
The two pieces remain in the stated ordinary support.

For \(f_s=J_2^*\chi_2 f\), the pinned
[SU(2) extraction][su2], the paragraph preceding its (16), gives
the global free-form bound. Conversely its raw blocks (10) give
\[
 q_{H_2}[J_2h]=\|A_2h\|^2+\|B_2h\|^2
       \le C\bigl(q_{\rm free}[h]+\|h\|^2\bigr).
\tag{U.21a}
\]
Both statements extend with the independent spectator variable:
\(J_2\) commutes with its derivative and is fiberwise isometric.
Therefore, in physical coordinates,
\[
 \begin{split}
 q_K[J_2f_s]+\|J_2f_s\|^2
   &\le C\bigl(q_K[\chi_2f]+\|\chi_2f\|^2\bigr),\\
 q_K[g_2]+\|g_2\|^2
   &\le C\bigl(q_K[f]+\|f\|^2+r_*^{-2}\|f\|^2\bigr),
 \qquad g_2=\chi_2f-J_2f_s .
 \end{split}
\tag{U.21b}
\]
The second line is the charge-form triangle inequality together
with the child cutoff IMS bound. The inner piece
\(\chi_{\rm in}f\) satisfies the same form budget. After division
by \(L\), outer dilation, and summation, (U.11) proves (U.21)
for both pieces. This argument keeps the complete deep-binary
complement and does not require it to obey a homogeneous
two-charge equation.

The stronger localized estimate on the fixed-ratio neck is still
needed for actual source pairing; it is proved in
[the actual exterior current][actual-current], and the pinned
unscaled reconstruction is [the aggregate weak virial][aggregate],
(35)--(36). Global form boundedness of the projection is not
substituted for that small neck estimate.

The useful order is to fix \(\eta>0\), let \(k\) tend to infinity,
and only then let \(\eta\downarrow0\). The
\(\eta^{-3}k^{-2}\) term of (U.18) is not uniform under an
arbitrary simultaneous limit. No unknown complement equation,
child spectral projector, or cutoff-Gram approximation is
inserted in this procedure.

## Exact scalar escape geometry

Write the regular scalar coordinates as \(Q=(x,y)\in\mathbb R^{18}\),
\(\rho^2=|x|^2+|y|^2\), with the three constant orthogonal Jacobi
splittings \((x_r,y_r)\). Set
\[
 q_0=a\rho^2,\qquad q_r=|y_r|^2,\qquad
 a=1-\tau,\quad 0<\tau<\tfrac18.
\]
Choose an even, nonnegative, normalized smooth density
\(\varrho_\delta\) supported in \((-\delta,\delta)\), with
\(\delta<\tau/8\) small enough that
\(\beta=a(1-\delta)/(1+\delta)>3/4\). Define
\[
 \begin{split}
 M_\delta(A,B)
  &=\int\max\{(1+t)A,(1-t)B\}\varrho_\delta(t)\,dt,\\
 G&=q_0+\sum_{r=1}^3\bigl(M_\delta(q_0,q_r)-q_0\bigr),\\
 g_s&=\Gamma_s(\sqrt G),\qquad
 \Gamma_s'(R)=\frac{R^3}{(1+sR)^2}.
 \end{split}
\tag{U.22}
\]
The irrelevant additive constant in \(\Gamma_s\) is fixed once.
This is the geometry of [the assembled escape][assembled].
The present proof uses its exact inactive-strip property.

Indeed \(q_r+q_t\le3\rho^2/2\) for distinct Jacobi splits.
Hence the strips \(\Omega_r=\{q_r>\beta\rho^2\}\) are disjoint.
At every point either \(G=q_0\), or on a single \(\Omega_r\)
one has exactly \(G=M_\delta(q_0,q_r)\).
All other summands vanish identically in an open neighborhood.
For \(M=M_\delta\),
\[
 M_A,M_B\ge0,\qquad
 1-\delta\le M_A+M_B\le1+\delta,\qquad
 \nabla^2_{A,B}M\ge0,\qquad G\ge q_0.
\tag{U.23}
\]
These facts follow directly from its integral definition; evenness
ensures \(\int t\varrho_\delta(t)\,dt=0\).
In the deep binary region \(G=q_r\), so \(g_0=|y_r|^4/4\)
and its current is exactly the outer current (U.17).
It exerts no child dilation force there.

## Full scalar angular coercivity

The scalar slow Clifford fiber is the complete Cartan fiber
\[
 \mathscr F_C=\mathscr F_{16}\otimes\mathscr F_{16},\qquad
 \mathscr F_{16}=44\oplus84\oplus128 .
\tag{U.24}
\]
Every weight coordinate of \(\mathscr F_C\) has absolute value at
most four. Retain the full normalized-charge ordinary support
\(\lambda'_2\ge k-8\), and put \(m=(k-12)_+\).
The same necessary tensor-weight rule gives the two exact bounds
\[
 C_{\rm orb,9}\ge2m(m+6),\qquad
 C_{y_r}=\ell_{y_r}(\ell_{y_r}+7)\ge m(m+7)
 \quad\hbox{for every }r.
\tag{U.25}
\]
For the first, every orbital type \(\nu\) that can couple to
\(\lambda'\) has \(\nu_2\ge\lambda'_2-4\ge m\);
\(\nu_1\ge\nu_2\) then gives the displayed Casimir bound.
For the second, decompose the \(x_r\) orbital factor as the
one-row harmonic \((\ell_{x_r},0,0,0)\). A total \(\lambda'\)
in its tensor product with the \(y_r\) harmonic and
\(\mathscr F_C\) must satisfy
\(\lambda'_2\le\ell_{y_r}+4\).
There is no bound on \(\ell_{x_r}\), and none is needed.

The pointwise wedge inequalities are
\[
 \sum_{I<J}|L^{\rm orb}_{IJ}f|^2
       \le\rho^2|\nabla_Qf|^2,\qquad
 \sum_{I<J}|L^{y_r}_{IJ}f|^2
       \le|y_r|^2|\nabla_{y_r}f|^2 .
\tag{U.26}
\]
The first is the norm bound for the map
\((\xi,\eta)\mapsto x\wedge\xi+y\wedge\eta\);
the second is its one-vector version.
The associated integrated estimates can be weighted by any
nonnegative function invariant under the respective rotation
action. They require no derivative of such a weight.

This weight qualification is essential. On \(\Omega_r\), every
coefficient in (U.22)--(U.23) depends only on
\(|x_r|^2,|y_r|^2\). The strip itself has that invariance.
Thus its weights commute with the *partial* \(y_r\) rotation.
On the remaining region only the total rotation estimate is
used; every \(q_r\) is invariant under that action. One may
justify the regionwise statements by angular disintegration,
without differentiating a characteristic function.

Put \(W_s=(1+s\sqrt G)^{-2}\) and
\[
 \mathcal T_{g_s}[f]
  =\epsilon^2\int(\nabla_Q f)^*
                       (\nabla_Q^2g_s)\nabla_Qf.
\]
Direct differentiation gives
\[
 \nabla^2g_s
 =\frac{GW_s}{2}\nabla^2G
   +\frac{dG\otimes dG}{2(1+s\sqrt G)^3}.
\tag{U.27}
\]
Consequently on \(\Omega_r\)
\[
 \nabla^2g_s\ge
 W_sG\bigl(aM_A I+M_B\Pi_{y_r}\bigr),
\tag{U.28}
\]
and on the inactive region it is at least
\(W_sa^2\rho^2I\).
Apply the two weighted estimates (U.25)--(U.26) to (U.28).
Since \(G\ge a\rho^2\), \(|y_r|^2\le\rho^2\), and \(2a>1\),
\[
 \begin{split}
 \mathcal T_{g_s}[f]\big|_{\Omega_r}
 &\ge\epsilon^2m^2
 \int_{\Omega_r}W_s
 \left(\frac{2aGM_A}{\rho^2}
       +\frac{GM_B}{|y_r|^2}\right)|f|^2\\
 &\ge a(1-\delta)\epsilon^2m^2
                  \int_{\Omega_r}W_s|f|^2.
 \end{split}
\tag{U.29}
\]
The inactive-region constant \(2a^2\) is larger. Thus, with
\(c_0=a(1-\delta)>0\),
\[
 \boxed{\quad
 \mathcal T_{g_s}[f]\ge
 c_0\epsilon^2m^2\|\sqrt{W_s}f\|^2 .
 \quad}
\tag{U.30}
\]
All Cartan spin, magnetic, and angular multiplicities remain in
this inequality. It is not an expectation in a chosen scalar
Cartan vector.

Let \(p=-i\epsilon\nabla_Q\) and
\(A_{g_s}=(\nabla g_s\cdot p+p\cdot\nabla g_s)/2\).
For compact scalar test vectors away from the origin,
\[
 \left\langle f,\frac{i}{\epsilon}
          [p^2/2,A_{g_s}]f\right\rangle
 =\mathcal T_{g_s}[f]
   -\frac{\epsilon^2}{4}
           \langle f,(\Delta^2g_s)f\rangle.
\tag{U.31}
\]
Smooth homogeneity of \(G\), its comparability with \(\rho^2\),
and differentiation of \(\Gamma_s'\) give
\(|\Delta^2g_s|\le C_gW_s\), uniformly for \(s\ge0\).
Equivalently, for derivatives of order \(1\le b\le4\),
\(|\partial^bg_s|\le C_b\rho^{4-b}(1+s\rho)^{-2}\);
the fixed geometry constants absorb the comparison
\(\sqrt G\asymp\rho\).
Reserve half of \(\mathcal T_{g_s}\) and use (U.30):
\[
 \boxed{\quad
 \left\langle f,\frac{i}{\epsilon}
          [p^2/2,A_{g_s}]f\right\rangle
 \ge\frac12\mathcal T_{g_s}[f]
   +\left(\frac12c_0\epsilon^2(k-12)_+^2-C_g\epsilon^2\right)
                          \|\sqrt{W_s}f\|^2 .
 \quad}
\tag{U.32}
\]
For large \(k\), the mass coefficient is bounded below by a
fixed positive multiple of \(j^2\), uniformly in \(s\).
The retained Hessian form controls the full scalar gradient
where \(M_A\) is bounded below. At the pure binary edge the
child-direction Hessian can vanish; no full-gradient claim is
made there. The partial outer angular bound is precisely what
keeps the mass lower bound positive at that edge.

## Scope

Equations (U.5)--(U.6) replace a child spectral cutoff by a
full-form trade between child energy and outer angular momentum.
Equations (U.9)--(U.15) put that trade on the actual extracted
charge orbit and retain its complete source. The independent
scalar estimate (U.32) is compatible with the exact binary
generator and with the full physical Cartan fiber.

These statements do not set the actual charge defect to zero,
delete a reconstructed complement, or infer an outgoing amplitude
from a comparison current. Their use for a physical exterior
escape estimate still includes the actual source and overlap
estimates in [the exterior current][actual-current], the
regularized domain argument in [the domain note][domain], and
the assembly in [the escape note][assembled]. In particular
neither an unregularized cubic moment nor a limiting-absorption
principle is assumed here.

[main]: https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states
[child]: child-angular-budget.md
[defect]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/weighted-covariant-charge-defect.md
[aggregate]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-aggregate-weak-virial.md
[su2]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-positive-eigenfunction-decay.md
[actual-current]: actual-exterior-current.md
[assembled]: assembled-escape.md
[domain]: escape-current-domain.md

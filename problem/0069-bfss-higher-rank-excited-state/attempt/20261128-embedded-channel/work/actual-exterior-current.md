# Actual exterior current

This note proves the uniform source and overlap estimate for the actual
eigenfield in the scaled exterior.  It retains the entire physical child
space, including its continuous spectrum, and the regular three-singleton
coefficient.  No child spectral cutoff or inverse cutoff Gram matrix is
used.

The common scalar generator is constructed in
[assembled escape](assembled-escape.md).  This note pays its charge
extraction, the uniform annular budget, the full Hamiltonian overlap
error, and detection of physical exterior mass.  Radial domain closure
is treated in [escape current domain](escape-current-domain.md).

## Input and normalization

All main-repository inputs are read at commit
5394bf6c33dceef59993e4a8b5145716daa3bcfa.  The precise inputs are:

* [Weighted covariant charge defect](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/weighted-covariant-charge-defect.md),
  equation (1), its domain proof, and the direct-sum slow-form conclusion.
* [Continuous source map](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-continuous-source-map.md),
  equations (2), (5)--(6), and (11)--(20).
* [Threshold complement reconstruction](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/threshold-complement-reconstruction.md),
  equations (8)--(19), only for the whole-space complementary gap and
  actual inhomogeneous reconstruction.  Its later angular exclusion of
  the regular channel is not used.
* [Aggregate weak virial](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-aggregate-weak-virial.md),
  equations (4)--(6), (33)--(42), and the actual coordinate identification.
* [Coupled escape](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-coupled-escape.md),
  equations (3)--(6), giving the first-order weak identity.
* [SU(2) eigenfunction decay](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-positive-eigenfunction-decay.md),
  the global unprojected extraction form bound and equations (19)--(21),
  also used with an independent spectator variable.
* [SU(3) exterior threshold](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-exterior-threshold.md),
  the invariant annular partition and uniform regular normal bundle.
  Only that physical geometry is used; its later vanishing of the
  regular coefficient for a different angular support is not used.

Let
\[
 H_3\Psi=E\Psi,\qquad E>0,\qquad
 \Gamma_\alpha=E^{-1/2}Q_\alpha .
 \tag{AC.1}
\]
Use all ordered products of the sixteen normalized charges and average
over them.  Every \(\zeta_I=\Gamma_I\Psi\) has norm \(\|\Psi\|\);
multiplication by any \(\Gamma_\alpha\) permutes this family up to sign.
Thus every charge partner used below belongs to the same actual family.
Neither a charge partner nor a local frame component is assigned the
original ordinary type.  Starting from \((k,k,0,0)\), the second ordinary
coordinate throughout this family is at least \(k-8\); see
[unprojected angular current](unprojected-angular-current.md).

Fix the conic tube, nested fast cutoffs, and a finite invariant geometric
partition.  Constants may depend on these choices but not on \(E\), the
ordinary type, or the physical exterior onset \(r_*\), provided
\[
 r_*\ge C_0(E+1).
 \tag{AC.2}
\]
In the following \(r\) denotes a dyadic physical radius, comparable to
the outer center radius and, on overlaps, the common scalar radius.
All annular enlargements have bounded overlap.  Every embedding includes
the exact density, covariant fast section, and compact fast cutoff.

## Two distinct global budgets

The all-form extraction theorem gives
\[
 \sum_r\bigl(q_K[L_r\phi]+\|L_r\phi\|^2\bigr)
 \le C\bigl(q_3[\phi]+\|\phi\|^2\bigr),\qquad
 K=H_2-\tfrac12\Delta_y .
 \tag{AC.3}
\]
This holds for every global physical form vector.  Indeed,
\(S_\alpha L_r\phi=L_rQ_\alpha\phi+F_{\alpha,r}\phi\), extraction of
\(Q_\alpha\phi\) is square summable, and
\(\sum_r r^2\|F_{\alpha,r}\phi\|^2
\le C(q_3[\phi]+\|\phi\|^2)\).  Closedness gives the direct-sum slow
form domain.  Its constant does not arise from a fixed-energy spectral
argument.

The same statement holds for regular scalar extraction and the actual
nested scalar coefficient \(f_s=J_2^*f\) on an overlap.  The SU(2)
extraction is globally form bounded and independent of \(y\), so its
spectator derivative commutes.  Conic restrictions use larger compatible
cutoffs.  Hence for the finite family of coefficients in this note,
\[
 \sum_{I,c,r}
 \bigl(q_{K_c}[f_{c,I,r}]+\|f_{c,I,r}\|^2\bigr)
 \le C(E+1)\|\Psi\|^2 .
 \tag{AC.4}
\]
Orbit sums are averaged; chart sums are finite.  This unweighted graph
sum remains available independently of the smaller budget below.  It
controls the final graph tail at fixed radial regularization.

Define \(b_r^2\), with a fixed enlargement by neighboring annuli, as the
sum over these coefficients and orbit vectors of
\[
 r^{-1}q_{K_c}[f_{c,I,r}]+\|f_{c,I,r}\|^2
 +\|\mathbf1_{\Omega_r^+}\zeta_I\|^2
 +r^{-1}\|\mathbf1_{\Omega_r^+}Q_\alpha\zeta_I\|^2 .
 \tag{AC.5}
\]
Include the finitely many charges needed in the current calculation.
Bounded overlap, (AC.4), and the normalized-charge algebra give
\[
 \boxed{\displaystyle
 \sum_{r\ge r_*}b_r^2
 \le C\left(1+\frac{E+1}{r_*}\right)\|\Psi\|^2
 \le C\|\Psi\|^2 .}
 \tag{AC.6}
\]
This is not a local mass domination of an arbitrary source: all graph
and charge terms in the budget are explicit.

## Uniform actual complementary reconstruction

The actual annular complementary form satisfies
\[
 q_3[w]\ge cr\|w\|^2,\qquad P_fw=0.
 \tag{AC.7}
\]
Under (AC.2), putting \(R_E=(L_{0,r}-E)^{-1}\) gives
\[
 \|R_E^{1/2}v\|\le Cr^{-1/2}\|v\|,\qquad
 q_3[R_E^{1/2}v]^{1/2}\le C\|v\|.
 \tag{AC.8}
\]
The constants are uniform because
\(L_{0,r}(L_{0,r}-E)^{-1}\le1+E/(c_g r)\).
This is the energy factor in the inverse and the normalized
complementary charge adjoints.

For the actual localized field \(u_r=\beta_r\tau\zeta_I=Jf_r+g_r\),
the complementary source is exactly
\[
 q_3(u_r,z)-E\langle u_r,z\rangle
 =\langle[Q_\alpha,\beta_r\tau]\zeta_I,Q_\alpha z\rangle
 -\langle Q_\alpha\zeta_I,[Q_\alpha,\beta_r\tau]z\rangle .
 \tag{AC.9}
\]
Testing with \(z=R_E^{1/2}v\) gives
\(C(r^{-1}n_r^++r^{-3/2}d_r^+)\|v\|\).  Thus the actual complement
differs from the Schur minimizer by \(R_E^{1/2}\) applied to this source.
The raw charge bounds and the exact minimizer formula give
\[
 \boxed{\displaystyle
 r^3\|g_r\|^2+r^2q_3[g_r]\le Cb_r^2 .}
 \tag{AC.10}
\]
This is reconstruction of the same localized field.  The compatible
global section and charge product rule identify the annular sums with
the corresponding weighted global component.

Split the exact defect as
\[
 F_I=SL\zeta_I-LQ_\alpha\zeta_I=B_I+N_I,\qquad
 B_I=(S-A)f_I-Ug_I .
 \tag{AC.11}
\]
The actual cutoff symbol remains in \(N_I\).  The estimates
\[
 \|(S-A)f_r\|\le Cr^{-3}q_K[f_r]^{1/2}
                         +Cr^{-5/2}\|f_r\|,\qquad
 \|Ug_r\|\le C(r^{-3/2}q_3[g_r]^{1/2}+r^{-1}\|g_r\|)
\]
imply
\[
 \boxed{\quad r^5\|B_{I,r}\|^2\le Cb_r^2 .\quad}
 \tag{AC.12}
\]
Commuting the dyadic partition through \(S-A\) costs \(O(r^{-4})f_I\);
commuting it through \(U\) costs \(O(r^{-1})g_I\).  These are covered
by (AC.5) and (AC.10), so (AC.12) holds for the actual global source.

The reconstruction (AC.9)--(AC.10) also applies directly to
\(u_r=\chi_r\zeta_I\) for a physical annular cutoff with
\(|d\chi_r|\le C/r\), supported inside a larger compatible tube:
replace \(\beta_r\tau\) by \(\chi_r\) in (AC.9), and define
\(f_r=J^*\chi_r\zeta_I\), \(g_r=(1-P_f)\chi_r\zeta_I\).
The actual supported retained coefficient and its reconstruction
have slow and physical radii comparable to \(r\); enlarged annuli
contain their support.  In this version no commutation of \(\chi_r\)
with the fiber projection, and no identity \(f_r=\chi_r f\), is used.
This is the version used for the physical mass identity below.

The fast cutoff can equal one near the extracting bra and its
derivatives, making its extracted derivative source zero.  The slow
internal cutoff still contributes \([S,\theta]f_+\), plus its known
bra remainder.  It is treated in the matched neck, not in (AC.12).

## Exact current and the bulk gain

For a fixed charge and two paired coefficients, absorb its orbit sign
into \(f_1\), so
\[
 Sf_j=\sqrt E\,f_{1-j}+F_j,\qquad j=0,1.
 \tag{AC.13}
\]
For a symmetric retained first-order generator \(a\), initially with
compact radial support, the inner product linear in its second entry
gives
\[
\begin{split}
 \mathfrak c_K(a)[f_j]=2\operatorname{Re}i\bigl\{
 &\sqrt E\,\langle F_{1-j},af_j\rangle
 -\sqrt E\,\langle af_{1-j},F_j\rangle\\
 &+\langle F_j,[S,a]f_j\rangle\bigr\}.
\end{split}
 \tag{AC.14}
\]
Apply the main weak identity (4) with \(h=\sqrt E f_{1-j}\), and
replace \(h\) by \(Sf_j-F_j\) on its left.  The added term is exactly
the last term above.  Thus no \(aF\), derivative of the fast complement,
or second slow derivative is required.  Fixed-radius physical regularity
and the displayed first-order bounds justify approximation from the core.

For the outer cubic dilation, \(Q_2\) commutes with \(a_y^3\), and
\[
 \|a_y^3f\|\le C(r^3\|\nabla_yf\|+r^2\|f\|),\qquad
 \|[S,a_y^3]f\|\le C(r^2\|\nabla_yf\|+r\|f\|).
 \tag{AC.15}
\]
The outer angular derivative in this formula is retained.  For the
regularized generator write
\[
 w_\sigma(r)=\frac{r^2}{(1+\sigma r)^2}.
\]
The three coefficients \(r^3,r^2,r\) in (AC.15) become
\(rw_\sigma,w_\sigma,w_\sigma/r\).  On regular scalar support the
corresponding derivatives are scalar derivatives.  Their actual
coefficient-square bounds, rather than an assumed uniformly
nondegenerate scalar Hessian, are what is used.

Here is the bound at the edge of the binary transition, where the
child part of the Hessian can vanish.  Put
\(H_g=\operatorname{Hess}g_\sigma\) and
\(H_y=\operatorname{Hess}g_{y,\sigma}\).  On the binary chart,
the explicit geometric formula gives
\[
 H_y\le C H_g,\qquad
 \|H_g\|+\|H_y\|\le Cw_\sigma.
\]
For the scalar correction vector \(v_C=\nabla g_\sigma-
\nabla g_{y,\sigma}\), positivity then gives
\[
 (Dv_C)^tDv_C=(H_g-H_y)^2\le Cw_\sigma H_g.
\]
Euler's identity for the quartic function gives
\(H_{g_0}Q=3\nabla g_0\).  Together with
\(\nabla g_\sigma=\omega_\sigma\nabla g_0\) and
\(H_g\ge(\omega_\sigma/3)H_{g_0}\), it gives
\[
 v_Cv_C^t\le Cr^2w_\sigma H_g.
\]
The same estimates hold for the pure scalar or spectator generator
with its own positive Hessian.  Thus the derivative parts of \(Cf\)
and \([S_0,C]f\) have bounds
\(Cr\sqrt{w_\sigma}\,\mathcal T_{g,\sigma}^{1/2}\) and
\(C\sqrt{w_\sigma}\,\mathcal T_{g,\sigma}^{1/2}\), respectively.
The zero-order terms cost \(Cw_\sigma\|f\|\) and
\(Cw_\sigma r^{-1}\|f\|\).  No lower bound on the vanishing
child Hessian weight is needed.  On the partition neck itself,
the stronger full-gradient bound (AC.22) is available.

Keep these differentiated coefficients in (AC.14), rather than bounding
them by an undifferentiated graph budget.  Young's inequality gives
\[
 \boxed{\displaystyle
 |\mathcal E_{\rm bulk}|
 \le \eta\,\mathcal T_\sigma
 +C_\eta\sum_r\frac{w_\sigma(r)}{r^2}
                 \left(1+\frac Er\right)b_r^2 .}
 \tag{AC.16}
\]
Here \(\mathcal T_\sigma\) is the sum of the available positive model
kinetic terms and \(\eta>0\) is arbitrary.  The differentiated terms
alone cost
\[
 C_\eta\frac{w_\sigma(r)}{r^2}(E/r+r^{-3})b_r^2.
\]
The zero-order symmetric-generator terms add at most
\[
 C\frac{w_\sigma(r)}{r^2}(\sqrt{E/r}+r^{-3/2})b_r^2.
\]
These are included in (AC.16), without silently using extra mass
coercivity.  The factor \(\sqrt E\) is explicit.  Orbit summation
supplies the positive kinetic term for every charge partner.

Set \(E=Lz\), \(r=LR\), \(\epsilon=L^{-3/2}\), and
\(\sigma=s/L\).  Then
\[
 \frac{w_\sigma(r)}{r^2}=(1+sR)^{-2}=\omega_s(R).
\]
After division of the physical current by \(L^3\), the last term in
(AC.16) is at most
\[
 C_\eta\epsilon^2(1+z/R_0)\|\Psi\|^2,\qquad r_*=LR_0.
 \tag{AC.17}
\]
Only the chosen small fraction of positive kinetic energy is lost.

## Nested implementation of the common scalar generator

Let \(g_\sigma\) be the common scalar function and
\(a_{g,\sigma}=\tfrac12(\nabla g_\sigma\cdot p+
p\cdot\nabla g_\sigma)\).  Its binary correction
\(C_\sigma=a_{g,\sigma}-a_{y,\sigma}\) is supported in a fixed regular
overlap.  Use
\[
 A_{r,\sigma}=a_{y,\sigma}+J_2C_\sigma J_2^*.
 \tag{AC.18}
\]
The internal projection is independent of \(y\).  For the actual
\(f=J_2f_s+g_2\), therefore,
\[
 A_{r,\sigma}f=J_2a_{g,\sigma}f_s+a_{y,\sigma}g_2.
 \tag{AC.19}
\]
Apply (AC.14) once to \(f\) with \(a_{y,\sigma}\), and once to the
actual nested \(f_s\) with free scalar generator \(C_\sigma\).
They are the two summands of the same physical current.  Their model
parts combine exactly as
\[
 \mathfrak c_K(a_{y,\sigma})[g_2]
       +\mathfrak c_{K_0}(a_{g,\sigma})[f_s],
 \qquad K_0=-\tfrac12\Delta_{x,y}.
 \tag{AC.20}
\]
The entire internal complement is present.  This avoids estimating
\([S,A_{r,\sigma}]f\) directly, which would produce unproved expressions
such as \(a_{g,\sigma}U_2g_2\).

The inner projection in this local identity is not extended through
the child origin.  The global implementation and graph bound are
given in (AC.33)--(AC.34) below.  The stronger small graph estimate
that follows is used only on the fixed-ratio regular overlap.

The full outer defect on an enlarged overlap is \(O(r^{-1})b_r\);
its paired term in the weak second-order equation has the factor
\(\sqrt E\).  Testing the actual inner complementary equation with
\((L_{\perp,r}-E)^{-1/2}v\) costs
\[
 C(r^{-1}+\sqrt E\,r^{-3/2})b_r\|v\|\le Cr^{-1}b_r\|v\|.
\]
The SU(2) Schur formula with its spectator variable then gives
\[
 \boxed{\displaystyle
 \|g_{2,r}\|\le Cr^{-3/2}b_r,\qquad
 q_K[g_{2,r}]^{1/2}+\|\nabla_{B,y}g_{2,r}\|
      \le Cr^{-1}b_r .}
 \tag{AC.21}
\]
The derivative bound uses the local physical estimate
\(\|V_{F,2}\|\le Cr\).  It is not a global bound of raw child kinetic
energy by \(H_2\).  Inner charge leakage is \(O(r^{-5/2})b_r\).
Together with the exact outer source and common cutoff symbol, this
proves (AC.12) for the nested scalar bulk source as well.

## Full matched neck

On the common squared partition's derivative support, assembled escape
gives
\[
 \operatorname{Hess}g_\sigma\ge c w_\sigma(r)I .
 \tag{AC.22}
\]
Compare each actual nested scalar coefficient to the same regular
coefficient \(f_0\).  The geometric graph comparison gives
\(\|d_r\|\le Cr^{-3/2}b_r\), where \(d=f_s-f_0\).
Their actual charge equations with the same leading cutoff symbol give
\(S_0d=\sqrt E\,d_{\rm partner}+O(r^{-5/2})b_r\).  Thus
\[
 \boxed{\displaystyle
 \|d_r\|\le Cr^{-3/2}b_r,\qquad
 \|\nabla d_r\|
 \le C(\sqrt E\,r^{-3/2}+r^{-5/2})b_r
 \le Cr^{-1}b_r .}
 \tag{AC.23}
\]
The energy factor in this derivative estimate has not been omitted.

For a real intrinsic slow cutoff, the complete Hamiltonian partition
term and the known-section estimate are
\[
 \mathfrak N(a,\theta;f)
 =2\operatorname{Re}i\langle a\theta f,[K,\theta]f\rangle ,
 \tag{AC.24}
\]
\[
 \|([K,\theta]J_2-J_2[K_0,\theta])f_s\|
 \le C(r^{-2}\|f_s\|+r^{-5/2}\|\nabla f_s\|).
 \tag{AC.25}
\]
The latter is the actual main overlap formula (41); only known
sections and at most one derivative of \(f_s\) occur.  Intrinsic slow
extension makes multiplication intertwine on the compact fast support;
the retained bra error pays other compatible extensions.

In (AC.24), use (AC.19), (AC.21), and (AC.25).  The necessary estimates
are
\[
\begin{array}{c|c}
\text{factor}&\text{annular bound}\\ \hline
[K,\theta]g_2 & Cr^{-2}b_r\\
a_{y,\sigma}\theta g_2 & Cw_\sigma b_r\\
a_{g,\sigma}\theta f_s &
 Cr\sqrt{w_\sigma}\,\mathcal T_{\sigma,r}^{1/2}
       +Cw_\sigma\|f_s\|\\
[K_0,\theta]f_s &
 Cr^{-1}w_\sigma^{-1/2}\mathcal T_{\sigma,r}^{1/2}
       +Cr^{-2}\|f_s\|.
\end{array}
 \tag{AC.26}
\]
Here the scalar kinetic term is available by (AC.22).  Mixed products
are bounded by
\[
 C\frac{\sqrt{w_\sigma}}r b_r\mathcal T_{\sigma,r}^{1/2}
       +C\frac{w_\sigma}{r^2}b_r^2.
\]
The last term of (AC.25) also costs
\(Cr^{-3/2}\mathcal T_{\sigma,r}\), absorbed by increasing the lower
radius.  The first term is paid by Young's inequality.  Scalar chart
differences use (AC.23), with the extra bounded factor \(1+E/r\).

One must not assume \([a_{g,\sigma},\theta]=0\): it generally fails
for this nonradial scalar function.  Instead \(\sum\theta^2=1\)
gives \(\sum\theta a_{g,\sigma}\theta=a_{g,\sigma}\) exactly, and
the free quadratic current gives
\[
\begin{split}
 \sum_\theta\mathfrak c_{K_0}(a_{g,\sigma})[\theta f_0]
 ={}&\mathfrak c_{K_0}(a_{g,\sigma})[f_0]\\
 &+\int\sum_\theta(\nabla\theta)^T
       \operatorname{Hess}g_\sigma(\nabla\theta)|f_0|^2 .
\end{split}
 \tag{AC.27}
\]
The last term is bounded by \(Cw_\sigma r^{-2}\|f_0\|^2\).
This is the complete common scalar IMS remainder, not merely a
charge-transport subexpression.

The enlarged common scalar kinetic form used in the estimates is
itself paid by the actual partitioned positive forms.  In fact
\[
 \theta_j\nabla f_0
 =\nabla(\theta_j f_{s,j})
   -(\nabla\theta_j)f_{s,j}-\theta_j\nabla d_j .
\]
Square, sum using \(\sum_j\theta_j^2=1\), and apply (AC.23).
On the neck, where the Hessians are comparable to
\(w_\sigma I\), this bounds the common kinetic form by a fixed
multiple of the sum of the partitioned kinetic forms plus
\(C\sum_r(w_\sigma/r^2)(1+E/r)b_r^2\).
Therefore absorption does not presume a positive current on an
unpartitioned enlarged coefficient where a particular \(\theta_j\)
is small.  Choose the Young parameter smaller by this fixed factor.
It follows that
\[
 \boxed{\displaystyle
 |\mathcal E_{\rm neck}|
 \le\eta\mathcal T_{\rm neck,\sigma}
 +C_\eta\sum_r\frac{w_\sigma(r)}{r^2}
                    (1+E/r)b_r^2 .}
 \tag{AC.28}
\]
All continuous child and complement terms remain.  Full scalar
gradient positivity on the overlap is essential; a pure spectator
current would not pay the internal derivative in (AC.24).

## Detection of the physical exterior

Before reconstruction, the actual projection estimate already gives
\[
 \|(1-P_f)v_r\|^2\le Cr^{-1}(q_3[v_r]+\|v_r\|^2).
 \tag{AC.29}
\]
Take the fixed finite invariant conic partition near the normalized
commuting locus, with binary pieces and the regular three-singleton
region.  Root labels on an ordered cover carry the same Weyl
normalization as the physical extraction.  Its complement has
\(V_4(X)\ge c|X|^4\).  Include an exterior radial cutoff and a dyadic
squared partition.  The eigenfunction IMS identity is
\[
 q_3[\chi_r\zeta_I]
 =E\|\chi_r\zeta_I\|^2
       +\tfrac12\||d\chi_r|\zeta_I\|^2 .
 \tag{AC.30}
\]
Physical cutoff derivatives are \(O(r^{-1})\).  Summing (AC.29) gives
\[
 \boxed{\displaystyle
 \sum_{I,c,r\ge r_*}\|(1-P_{f,c})\chi_{c,r}\zeta_I\|^2
 \le C\frac{E+1}{r_*}\|\Psi\|^2 .}
 \tag{AC.31}
\]
The remaining conic region has localized form lower bound
\(H_3\ge cr^4-Cr\); its exterior mass is at most
\(C(E+1)r_*^{-4}\|\Psi\|^2\).  First use finite annular sums, then
pass to the limit by the nonnegative form and bounded overlap.  No
global separate kinetic or quartic moment is assumed.

Since each chart splitting is orthogonal, the retained coefficient
norms detect all but \(C(E+1)/r_*\) of the physical exterior mass.
On reconstructed charts (AC.10) even gives an \(O(r_*^{-3})\)
complementary mass bound.  The weaker (AC.31) already suffices for
uniform physical detection and never substitutes a minimizer for the
actual field.

For each actual orbit eigenfield there is a useful stronger version.  The
regular scalar chart has the same raw charge blocks and growing
complementary gap, with \(K\) replaced by \(K_0\); this is also the
scalar-channel statement in the local input of aggregate weak virial.
Its constants are uniform on the fixed normalized regular region.
Thus the reconstruction (AC.8)--(AC.12) applies to that chart, as well
as to each binary chart.  Include the radial index in the actual
physical squared partition
\(\sum_{c,r}\chi_{c,r}^2+\chi_{\rm nc}^2=\chi_{\rm ext}^2\), and
write \(f_{c,r,I}=J_c^*\chi_{c,r}\zeta_I\).  The cutoff
\(\chi_{\rm ext}\) equals one beyond a fixed multiple of \(r_*\)
and vanishes before the inner region.  It may be defined by this
square partition; it need not be a scalar multiplier on every
individual fast fiber.  Use the direct actual-annular version of
(AC.9) just explained.  Orthogonality of each literal splitting gives,
for each \(I\),
\[
 \boxed{\displaystyle
 0\le\|\chi_{\rm ext}\zeta_I\|^2
               -\sum_{c,r}\|f_{c,r,I}\|^2
 \le C\bigl(r_*^{-3}+(E+1)r_*^{-4}\bigr)\|\Psi\|^2 .}
 \tag{AC.32}
\]
Averaging (AC.32) compares
\(\operatorname{avg}_I\|\chi_{\rm ext}\zeta_I\|^2\) with
\(\operatorname{avg}_I\sum_{c,r}\|f_{c,r,I}\|^2\).
The first average is not identified with the exterior mass of
\(\Psi\) alone.  Since the finite orbit contains \(\Psi\), its
vanishing implies vanishing of the original field's exterior mass.
When \(E=Lz\) with bounded \(z\) and \(r_*=LR_0\), the error is
\(O(L^{-3})\) for each fixed admissible \(R_0\).  This follows from
the same-field source equation, not from an operator-norm assertion
on a full continuous spectral window.

## Child origin and the global form split

Choose a child-only smooth square partition with
\[
 \begin{gathered}
 \chi_{\rm in}(B)^2+\chi_2(B)^2=1,\qquad
 \chi_2=0\quad(|B|\le cr_*/2),\qquad
 \chi_2=1\quad(|B|\ge cr_*),\\
 |d\chi_{\rm in}|+|d\chi_2|\le C/r_* .
 \end{gathered}
 \tag{AC.33}
\]
The fixed \(c>0\) is small enough that the entire physical compact
fast support of the correction and its derivatives lies in
\(\chi_2=1\).  This is possible because the correction has its
short-to-long ratio bounded below on the exterior.

The pure spectator current commutes exactly with both multipliers.
Consequently its square-partition split has no current error.  Apply
the nested decomposition only to \(\chi_2f\); the remaining
\(\chi_{\rm in}f\) retains its whole binary spectator current.
The correction is unchanged, since it only sees the region where
\(\chi_2=1\).

Define the child scalar projection only above a positive inner
slow-base radius \(c'r_*/4\).  On the compact fast support of \(J_2\),
the physical child radius and its slow-base radius are comparable.
Choosing \(c'\) accordingly, the contraction \(J_2^*\chi_2f\)
vanishes in a fixed-width collar of this inner slow boundary.
Thus \(P_2\chi_2f\) and
\(g_2=\chi_2f-P_2\chi_2f\) belong to the actual physical form
domain.  No commutation of \(\chi_2\) with \(P_2\) is assumed,
and no extension of \(J_2\) through the child origin is made.

The global inner extraction bounds
\(q_{K_0}[J_2^*\chi_2f]\).  The raw inner charge blocks also give
\[
 q_K[J_2v]=\|A_2v\|^2+\|B_2v\|^2
       \le C(q_{K_0}[v]+\|v\|^2).
\]
Combining these with child-only charge IMS yields
\[
 \boxed{\displaystyle
 q_K[g_2]\le C\bigl(q_K[f]+(1+r_*^{-2})\|f\|^2\bigr),\qquad
 \sum_{\iota\in\{{\rm in},2\}}q_K[\chi_\iota f]
       =q_K[f]+O(r_*^{-2})\|f\|^2 .}
 \tag{AC.34}
\]
These are full child-space graph statements, sufficient for the
angular energy penalty.  They do not say that a deep-binary
compact-child complement is small.  Actual smallness (AC.21) is
used only on the regular fixed-ratio overlap.

## Scope

The actual bulk and matched-neck errors in (AC.16), (AC.28) are
\(O(\epsilon^2)\) after division by \(L^3\), apart from arbitrarily
small fractions of their positive kinetic terms.  The entire child
continuum and regular channel are present.

Calculations begin with compact radial currents.  To remove the final
cutoff for fixed \(L,s>0\), use the stronger unweighted graph sum
(AC.4), not only (AC.6).  In a deep binary region the generator and
outer cutoff depend only on \(y\), so only spectator kinetic energy
is needed.  Child derivatives occur in the nested free scalar field
on a regular overlap; the inner complement uses (AC.21).

The inner physical annulus remains an actual term.  Its vanishing for
the high-angular eigenfamily uses compact-core concentration followed
by eigenfunction IMS, including the complete normalized charge orbit.
These source estimates alone do not assert an outgoing boundary value,
scattering completeness, or absence of positive point spectrum.

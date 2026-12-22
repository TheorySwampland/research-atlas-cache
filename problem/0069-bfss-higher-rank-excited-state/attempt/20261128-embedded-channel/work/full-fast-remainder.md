# Full fast remainder

Date: 2026-11-28. This note proves an Agmon-weighted extension of
the actual high-occupation inverse and Schur estimate in the pinned
main-repository [occupation comparison][occupation]. It addresses
the infinite fast complement on a fixed compact regular chart.
It does not replace the retained finite system by its triangle and
four-quantum sheets, and it keeps the boundary source of the same
actual field.

The result is useful because it is an exact weighted response
estimate. It does not require a Gevrey estimate on an all-order
formal series before the infinite fast complement can be controlled.
It also does not turn an unweighted \(O(\epsilon^\infty)\) remainder
into an exponentially relative one.

## Actual operator and domain

Use the physical scale
\[
 X=L b+L^{-1/2}t,\qquad
 \epsilon=L^{-3/2},\qquad {\mathscr H}_\epsilon=H_3/L .
\tag{R.1}
\]
Fix a bounded smooth slow domain \(K\), compactly contained in an
actual fixed-axis spectral slice with all three projected root
separations bounded below. The source
[exact slice and charge lemma][slice] permits arbitrary fast
\(t\in\mathbb R^{48}\); the slice density depends on \(b\) alone.
Take the actual slow Dirichlet form, with the full residual
\(T^2\)-neutral fermion and boson space, and all Cartan fermions.

The exact scaled charges in this representation are
\[
 {\cal Q}_{\alpha,\epsilon}
   =E_\alpha+\epsilon D_\alpha^C
       +\epsilon A_\alpha
       +\epsilon^2\sum_jB_{\alpha j}p_{b_j}.
\tag{R.2}
\]
Here \(A_\alpha\) has fast polynomial degree at most two and
\(B_{\alpha j}\) is fast-linear. The formula includes the actual
Gauss momentum, spin, and density terms. It is the exact formula
(13) of [occupation comparison][occupation], not a Taylor
polynomial in a small fast tube.

Write
\[
 {\mathfrak q}_\epsilon[v]
     =\frac1{16}\sum_{\alpha=1}^{16}
                      \|{\cal Q}_{\alpha,\epsilon}v\|^2,
 \qquad
 \|v\|_{\mathcal X_\epsilon}^2
   =\|\epsilon p_bv\|^2+
                         \langle v,({\cal N}+1)v\rangle .
\tag{R.3}
\]
The full occupation \({\cal N}(b)\) counts all three roots; roots
are not required to be separately neutral.
The actual arbitrary-vector estimate, equation (20) of the source,
is
\[
 {\mathfrak q}_\epsilon[v]
       \ge c_0\|v\|_{\mathcal X_\epsilon}^2-C_0\|v\|^2 .
\tag{R.4}
\]
In particular it controls arbitrary complementary vectors,
including vectors with no finite Hermite cutoff.

Let
\[
 P=P_M(b)={\bf1}_{[0,M]}({\cal N}(b)),\qquad Q=1-P .
\tag{R.5}
\]
These are the actual moving oscillator projections. They preserve
the form domain and the slow zero trace, as proved in the source.
The retained space contains every neutral occupation up to \(M\).
For \(M\) chosen below it includes all intermediate low bands,
their degeneracies and both circulations. It is not the
two-sheet \(T_{111}\oplus P_{004}\) cluster.

## Exact weight identity

Let \(\varphi\) be real and Lipschitz on \(\overline K\), and put
\[
 W_\varphi=e^{\varphi/\epsilon},\qquad
 B_\varphi=\|\nabla_b\varphi\|_{L^\infty(K)} .
\tag{R.6}
\]
For the application one may use a smooth branch of the already
constructed \(S_T\) or \(S_P\) on a fixed compact regular patch.
Its gradient is bounded there. No uniform claim as the root
separation tends to zero is required here.

The weight commutes pointwise with \(P(b)\) and \(Q(b)\).
It does not make either projection commute with differentiation.
The exact charge formula gives
\[
 W_\varphi{\cal Q}_{\alpha,\epsilon}W_\varphi^{-1}
     ={\cal Q}_{\alpha,\epsilon}+iC_{\alpha,\varphi},
 \qquad
 C_{\alpha,\varphi}
       =\Gamma_\alpha^C\!\cdot\nabla\varphi
           +\epsilon\sum_jB_{\alpha j}\partial_j\varphi .
\tag{R.7}
\]
Every \(C_{\alpha,\varphi}\) is a Hermitian multiplication
operator, since it is the real principal charge coefficient
contracted with the real covector \(d\varphi\).
Its estimate on the entire form domain is
\[
 \frac1{16}\sum_\alpha\|C_{\alpha,\varphi}v\|^2
   \le C_1B_\varphi^2
       \left(\|v\|^2+\epsilon^2
                            \langle v,({\cal N}+1)v\rangle\right).
\tag{R.8}
\]
This uses only the fast-linear degree of \(B_{\alpha j}\),
not an upper cutoff on occupation.

Let \(0\le z\le\Lambda\) and let \(a_\varphi\) be the form of
\[
 A_{Q,\varphi}
      =QW_\varphi({\mathscr H}_\epsilon-z)
                                      W_\varphi^{-1}Q
\]
on \(QD({\mathfrak q}_\epsilon)\).
By the charge form and polarization, the exact real-part identity
is
\[
 \boxed{
 \operatorname{Re}a_\varphi(v,v)
      ={\mathfrak q}_\epsilon[v]-z\|v\|^2
           -\frac1{16}\sum_\alpha
                                 \|C_{\alpha,\varphi}v\|^2 .
 }
\tag{R.9}
\]
The cross terms in the two opposite charge shifts are purely
imaginary. There is no unestimated Hessian of the weight in
(R.9). The identity follows first on the physical core and then
by closure and bounded Lipschitz approximation.

## Uniform high-occupation inverse in the same weight

On \(Q\), one has
\(\langle{\cal N}+1\rangle\ge(M+2)\|v\|^2\).
Choose, for example,
\[
 M+2\ge\frac8{c_0}
               (C_0+\Lambda+C_1B_\varphi^2),\qquad
 C_1\epsilon^2B_\varphi^2\le c_0/8 .
\tag{R.10}
\]
Then (R.4) first gives
\({\mathfrak q}_\epsilon[v]\ge(c_0/2)\|v\|_{\mathcal X_\epsilon}^2\)
on \(Q\). Equations (R.8)--(R.10) subsequently imply
\[
 \boxed{
 \operatorname{Re}a_\varphi(v,v)
       \ge\frac12{\mathfrak q}_\epsilon[v]
       \ge\frac{c_0}{4}\|v\|_{\mathcal X_\epsilon}^2 .
 }
\tag{R.11}
\]
This coercivity is in the full actual form norm as well as in
the weaker oscillator/slow graph. In particular the quartic
fast terms in the true form have not been assigned an unjustified
upper bound by \({\cal X}_\epsilon\).

More precisely, use the Hilbert form domain
\({\cal Y}_Q=QD({\mathfrak q}_\epsilon)\) with norm
\({\mathfrak q}_\epsilon^{1/2}\), which is a norm on this high
block by (R.10). This space can be strictly stronger than
\({\cal X}_\epsilon\).
The form is bounded on its actual form domain: the first-order
charge terms are controlled by \({\mathfrak q}_\epsilon\), and
(R.8) controls the two weight factors. The coercive form theorem
therefore supplies the exact inverse. For sources in
\({\cal X}_\epsilon^*\), its energy estimate gives
\[
 \boxed{
 \left\|W_\varphi
       [Q({\mathscr H}_\epsilon-z)Q]^{-1}
                        W_\varphi^{-1}\right\|
       _{{\cal X}_\epsilon^*\to{\cal X}_\epsilon}
          \le C_K .
 }
\tag{R.12}
\]
The inverse has the chosen slow Dirichlet boundary condition.
For an \(L^2\) source the corresponding bounds improve to
\[
 \|R_{Q,\varphi}f\|_{\mathcal X_\epsilon}
          \le\frac C{\sqrt{M+2}}\|f\|,\qquad
 \|R_{Q,\varphi}f\|\le\frac C{M+2}\|f\|.
\tag{R.13}
\]
The constants do not contain
\(\exp(\operatorname{osc}\varphi/\epsilon)\). The displayed
conditions depend on \(d\varphi\), the regular chart and the
energy ceiling. This is the relative exponential-weight
content of the estimate.

## Off-diagonal estimate with the moving projection retained

Put \(\eta=\epsilon\sqrt{M+1}\), and assume \(\eta\) is below
the fixed chart constant in the source comparison.
For \(u=Pu,\ v=Qv\), the weighted off-diagonal forms satisfy
\[
 \boxed{
 |a_\varphi(v,u)|+|a_\varphi(u,v)|
       \le C_{K,B_\varphi}\eta
                \|u\|_{{\cal X}_\epsilon}
                \|v\|_{{\cal X}_\epsilon}.
 }
\tag{R.14}
\]
The constant is uniform in \(M,\epsilon\) subject to these
conditions. Here are the occupation and weight estimates that
justify this assertion.

Decompose the exact charge as \(G_\alpha+R_\alpha\), with
\(G_\alpha=E_\alpha+\epsilon D_\alpha^C\).
The weight adds respectively a fast-degree-zero term
\(i\Gamma_\alpha^C d\varphi\), and a term
\(i\epsilon B_\alpha d\varphi\) of fast degree one.
On a finite occupation window enlarged by a fixed amount,
\[
 \begin{array}{c|c}
 \text{term}&\text{norm relative to }{\cal X}_\epsilon\\ \hline
 G_\alpha\ \text{and }i\Gamma_\alpha^Cd\varphi
                                      & C(1+B_\varphi)\\
 \epsilon A_\alpha
                          & C\epsilon\sqrt{M+1}\\
 \epsilon B_\alpha(\epsilon p_b)
                          & C\epsilon\sqrt{M+1}\\
 i\epsilon B_\alpha d\varphi
                          & C B_\varphi\epsilon .
 \end{array}
\tag{R.15}
\]
The third row includes the quadratic oscillator connection when
a moving Fock frame is used; retaining the raw slice derivative
gives the stated bound, as in equation (15) of the source.
Thus the polarized terms containing a charge remainder cost
\(C_{B_\varphi}(\eta+\eta^2)\).

The exact squared charge, including the weight, has a fixed
occupation bandwidth. Therefore only
\[
 v_{\rm near}
     ={\bf1}_{(M,M+k_0]}({\cal N})v
\tag{R.16}
\]
contributes when paired with \(u=Pu\); \(k_0\) is independent of
\(M,\epsilon\). A derivative of the moving shell projection
costs \(C(M+1)\), but its supporting shell has
\[
 \|v_{\rm shell}\|\le C(M+1)^{-1/2}
                               \|v\|_{{\cal X}_\epsilon}.
\]
Consequently, exactly as in the source's proof of (22),
\[
 \|v_{\rm near}\|_{{\cal X}_\epsilon}
       \le C(1+\eta)\|v\|_{{\cal X}_\epsilon}.
\tag{R.17}
\]
No charge-remainder bound has been applied directly to arbitrary
high-occupation \(v\).

Finally, the averaged \(G_\alpha\) square is the principal
slow kinetic form plus \(H_f\), and a fast-linear
\(O(\epsilon)\) term. The fast block commutes with \(P_M\).
Every nonzero slow off-diagonal term contains a derivative of
\(P_M\). In the weight-dependent part the scalar
\(|d\varphi|^2\) term also commutes with \(P_M\); the remaining
first-order off-diagonal term contains
\(\epsilon d\varphi\cdot(\partial_bP_M)\).
The bounds
\[
 \|(\partial_bP_M)u\|
      \le C\sqrt{M+1}\|u\|_{{\cal X}_\epsilon},\qquad
 \|v_{\rm shell}\|
      \le C(M+1)^{-1/2}\|v\|_{{\cal X}_\epsilon}
\]
make this new contribution at most
\(CB_\varphi\epsilon\|u\|_{\cal X}\|v\|_{\cal X}\).
Together with (R.15)--(R.17), this proves (R.14).
In particular no factor \(M\) from a moving projection has been
silently declared bounded.

## Exact weighted Schur remainder

Write \({\cal B}_\varphi=Q({\mathscr H}_{\epsilon,\varphi}-z)P\)
and \({\cal C}_\varphi=P({\mathscr H}_{\epsilon,\varphi}-z)Q\)
for the two form blocks, with
\({\mathscr H}_{\epsilon,\varphi}=W_\varphi{\mathscr H}_\epsilon
W_\varphi^{-1}\).
The exact reduced form is
\[
 {\cal F}_{\epsilon,M,z,\varphi}
     =P({\mathscr H}_{\epsilon,\varphi}-z)P
                    -{\cal C}_\varphi R_{Q,\varphi}{\cal B}_\varphi .
\tag{R.18}
\]
This is the conjugate of the exact unweighted Schur form,
because \(W_\varphi\) commutes with \(P,Q\).
Equations (R.12),(R.14) prove
\[
 \boxed{
 |\langle u,{\cal C}_\varphi R_{Q,\varphi}{\cal B}_\varphi f\rangle|
    \le C_{K,B_\varphi}\epsilon^2(M+1)
                       \|u\|_{{\cal X}_\epsilon}
                       \|f\|_{{\cal X}_\epsilon}.
 }
\tag{R.19}
\]
The weighted form need not be Hermitian; no sign is assigned to
this Schur term. Both off-diagonal blocks and all coherent
virtual returns are retained. The precise adjoint identities are
\({\cal B}_\varphi^*={\cal C}_{-\varphi}\) and
\(R_{Q,\varphi}^*=R_{Q,-\varphi}\) for real \(z\);
the two cross blocks at the same nonzero weight are not silently
identified as adjoints. Its reconstructed high component
has
\[
 \|R_{Q,\varphi}{\cal B}_\varphi f\|_{{\cal X}_\epsilon}
       \le C_{K,B_\varphi}\epsilon\sqrt{M+1}
                                  \|f\|_{{\cal X}_\epsilon}.
\tag{R.20}
\]

More generally an actual residual source \(r\), already measured
in this same exponential weight, satisfies the exact correction
bound
\[
 \boxed{
 \|W_\varphi R_Qr\|_{{\cal X}_\epsilon}
              \le C_K\|W_\varphi r\|_{{\cal X}_\epsilon^*}.}
\tag{R.21}
\]
Thus a fixed-order phase-adapted residual
\(e^{-\varphi/\epsilon}\epsilon^N r_N\) is corrected in the
infinite high-fast block with the same exponential factor and
the same polynomial order. This conclusion requires the stated
weighted residual bound; an unweighted
\(O(\epsilon^\infty)\) statement alone does not supply it.

## The same actual field and its boundary source

Let \(\Psi\) be an actual local homogeneous solution of
\(({\mathscr H}_\epsilon-z)\Psi=0\), and choose a slow cutoff
\(\chi\) supported in \(K\). The exact high-block equation is
\[
 Q({\mathscr H}_\epsilon-z)Q\,Q(\chi\Psi)
  =-Q{\mathscr H}_\epsilon P\,P(\chi\Psi)
                            +Q[{\mathscr H}_\epsilon,\chi]\Psi .
\tag{R.22}
\]
The last term is the actual collar source and is not set to zero.
Applying the proved inverse yields
\[
 \begin{split}
 \|W_\varphi Q(\chi\Psi)\|_{\cal X}
 \le{}&C_{K,B_\varphi}\eta
                         \|W_\varphi P(\chi\Psi)\|_{\cal X}\\
 &+C_K\|W_\varphi Q[{\mathscr H}_\epsilon,\chi]\Psi
                                                   \|_{{\cal X}^*},
 \end{split}
\tag{R.23}
\]
whenever the displayed source belongs to \({\cal X}^*\).
For an arbitrary local form solution one uses the full form
dual in the second term instead. That version always follows
from the first coercivity inequality in (R.11).

For example the exact identity
\[
 [{\mathscr H}_\epsilon,\chi]
   =\frac1{16}\sum_\alpha
     \left({\cal Q}_{\alpha,\epsilon}
                         [{\cal Q}_{\alpha,\epsilon},\chi]
       +[{\cal Q}_{\alpha,\epsilon},\chi]
                         {\cal Q}_{\alpha,\epsilon}\right),
 \quad
 [{\cal Q}_{\alpha,\epsilon},\chi]
      =-i\epsilon\left(\Gamma_\alpha^Cd\chi
                           +\epsilon B_\alpha d\chi\right)
\tag{R.24}
\]
bounds the weighted collar source in the actual form dual by
\(C_{\varphi,\chi}\epsilon\) times the full weighted form norm
of the same \(\Psi\) in that collar. This is a bound on the
source, not a claim that its weighted norm is small.
Equivalently one may keep the exact high-fast Poisson term
associated with the actual nonzero boundary trace.

Both equations retain this source coherently. If
\(u=W_\varphi P(\chi\Psi)\),
\(v=W_\varphi Q(\chi\Psi)\), and
\(r_P,r_Q\) are the two projections of the weighted commutator
source, the exact equations are
\[
 v=R_{Q,\varphi}(r_Q-{\cal B}_\varphi u),\qquad
 {\cal F}_{\epsilon,M,z,\varphi}u
       =r_P-{\cal C}_\varphi R_{Q,\varphi}r_Q .
\tag{R.24a}
\]
Thus eliminating the high component does not erase its actual
boundary contribution from the retained equation.

## What fast creation growth does and does not decide

For a fast word of degree \(d\), the actual ladder coefficients
give on occupation at most \(n\)
\[
 \|{\cal W}_dP_n\|
    \le C^d\sqrt{\frac{(n+d)!}{n!}}.
\tag{R.25}
\]
The raw cubic correction therefore costs \(O((n+1)^{3/2})\),
and the quartic correction costs \(O((n+1)^2)\).
A reduced fast inverse at bounded energy gains one full
occupation power on the high tail. Accordingly a vertex of
formal order \(j\), of the paid degree \(j+2\), costs at most
\(C_j(n+1)^{j/2}\) after that inverse.

For a word built from the finitely many raw vertices
\(j=1,2,3,4\), with total formal order \(N\), occupation never
exceeds \(n_0+3N\), so the purely fast growth is bounded by
\[
 C^N N^{N/2}\le C_2^N\sqrt{N!}.
\tag{R.26}
\]
The constants may depend on the fixed initial occupation \(n_0\).
The bound allows each raw vertex its fixed coefficient constant.
It does not assume a similar bound for already resummed
high-order normal-form vertices. It concerns the fast ladder
and inverse factors,
not the complete slow-symbol recursion. Slow analytic
derivatives, ordering, and matrix normal-form convolutions
still require their own bounds; (R.26) is not a proved Gevrey
order for the whole BFSS expansion.
In particular the present finite-order construction cannot
simply be renamed an exponentially accurate superadiabatic
reduction.

For the infinite high-fast response itself, (R.12),(R.21)
provide a more direct conclusion than such a rename: a fixed
Agmon weight is controlled by the exact operator, with a finite
occupation threshold depending on its gradient. No all-order
optimization is needed for that high block.

## Scope

The new paid estimate is local on a compact regular spectral
slice. It extends the unweighted actual inverse and Schur
estimate of the pinned occupation comparison to the same
\(e^{\varphi/\epsilon}\) weight used by the forbidden
characteristic. The closest pinned regular-tube comparison
and dressed-dynamics results use unweighted or energy-filtered
estimates; the nonlinear-affine weighted-band result controls
fixed polynomial moments. Neither is being substituted for
the exponential-weight identity proved here.

The retained \(P_M\) equation is still the complete finite
occupation system with its exact, slow-nonlocal Schur return.
This note does not prove the relative approximation of that
system by the previously derived finite crossing transport,
does not control its actual boundary trace, and does not
compute the complete second-crossing or binary outgoing map.
It removes one infinite-complement precision obstruction
without claiming those remaining steps.

## Separated slow support

There is a further off-diagonal consequence of the same actual
inverse. Let \(K_1\Subset K\) contain a neighborhood of the slow
support of a source \(F\in{\cal Y}_Q^*\), and let
\(\chi_0\in C_c^\infty(K)\) have support at positive slow
distance from \(K_1\). Choose
\[
 0<d<\operatorname{dist}(\operatorname{supp}\chi_0,K_1).
\tag{R.27}
\]
Slow support for a form-dual source means the following precise
condition: there is a slow cutoff \(\zeta_1\) supported in
\(K_1\), equal to one near its distributional support, such that
\(F(v)=F(\zeta_1v)\) for all \(v\in{\cal Y}_Q\).
The multiplication preserves \({\cal Y}_Q\), since it commutes
pointwise with \(Q(b)\).

For an arbitrary fixed \(a>0\), choose the real Lipschitz weight
\[
 \varphi(b)=a\min\{\operatorname{dist}(b,K_1),d\}.
\tag{R.28}
\]
It is identically zero on a neighborhood of the source support,
and identically \(ad\) on a neighborhood of
\(\operatorname{supp}\chi_0\). In particular
\(W_\varphi F=F\) as a form-dual source; this remains true for
derivative sources, because the weight is constant on the whole
source neighborhood.

Choose the complete occupation cutoff \(M=M(a)\) by (R.10),
and then take \(\epsilon\) sufficiently small. The inverse
estimate on the actual form domain gives
\[
 \boxed{
 \|\chi_0R_QF\|_{{\cal Y}_Q}
      +\|\chi_0R_QF\|_{{\cal X}_\epsilon}
       \le C_{a,\chi_0}\,e^{-ad/\epsilon}
                                  \|F\|_{{\cal Y}_Q^*}.}
\tag{R.29}
\]
Indeed \(W_\varphi R_QF=R_{Q,\varphi}F\), whose
\({\cal Y}_Q\) norm is bounded by (R.11). On the target
cutoff the weight is the constant \(e^{ad/\epsilon}\).
Multiplication by \(\chi_0\) is uniformly bounded on
\({\cal Y}_Q\): its charge commutator is
\(-i\epsilon(\Gamma^Cd\chi_0+\epsilon B\,d\chi_0)\), and
(R.4),(R.10) control that commutator by the form norm.
These facts prove (R.29), without differentiating the distance
function twice or losing an exponential factor in a norm
comparison.

The same statement controls the local return to the retained
equation. Choose a target cutoff equal to one on a neighborhood
of a retained test field \(u=Pu\), with its support still at
distance greater than \(d\) from \(K_1\). Locality of the
actual form and (R.14) at zero weight imply
\[
 \boxed{
 |\langle u,P{\mathscr H}_\epsilon Q R_QF\rangle|
   \le C_{a}\epsilon\sqrt{M(a)+1}\,
        e^{-ad/\epsilon}\,
           \|u\|_{{\cal X}_\epsilon}\|F\|_{{\cal Y}_Q^*}.}
\tag{R.30}
\]
Thus the estimate concerns both the high component and its
coherent local Schur return. All \(P_{M(a)}\) low bands are
retained. An arbitrary exponential rate here is obtained by
increasing this fixed complete cutoff with \(a\), not by
claiming that one fixed cutoff supports every rate.

## The actual boundary amplitude in this estimate

For the same actual field of (R.22), choose the slow cutoff
so that its derivative support has a neighborhood contained
in \(K_1\). The actual source
\[
 F_\chi=Q[{\mathscr H}_\epsilon,\chi]\Psi
\tag{R.31}
\]
has the required slow form-dual support. Whenever this slow
cutoff is admissible in the actual local form domain, (R.24)
gives the more explicit unweighted bound
\[
 \begin{split}
 \|F_\chi\|_{{\cal Y}_Q^*}
 \le C_\chi\epsilon\bigg[
     \|\Psi\|_{K_1}
      +\left(\frac1{16}\sum_\alpha
                \|{\cal Q}_{\alpha,\epsilon}\Psi\|_{K_1}^2
         \right)^{1/2}
      +\epsilon\|t\Psi\|_{K_1}\bigg].
 \end{split}
\tag{R.32}
\]
To verify it, pair the two charge commutator terms with
\(v\in{\cal Y}_Q\). One term is bounded by
\(\|{\cal Q}v\|\,\epsilon\|(\Gamma d\chi+
\epsilon B d\chi)\Psi\|\); the other by
\(\epsilon\|(\Gamma d\chi+\epsilon B d\chi)v\|\,
\|{\cal Q}\Psi\|\).
The charge norm controls the first test factor, and
(R.11) controls the linear-fast test factor by the same
form norm. This proves (R.32). A slightly enlarged fixed
collar may be used to accommodate the supports.

For a normalized global actual eigenfield with scaled energy
\(z\le\Lambda\), the first two terms in brackets are bounded
by \(1+\sqrt{\Lambda}\), using the exact unitary slice
normalization and the global charge-square identity.
The last term
\(\epsilon\|t\Psi\|_{K_1}\) is not discarded. The present
argument does not derive a uniform collar occupation moment
from global \(L^2\) normalization alone: applying (R.4)
requires a form-admissible cutoff, whose charge commutator
itself contains the linear-fast multiplier. Thus the exact
actual collar norm, or an independently established estimate
of this moment, remains an explicit factor.

Combining (R.29) and (R.32) proves a separated high-fast
boundary-return estimate with that actual source factor.
If this factor has a polynomial or subexponential bound,
one can choose a fixed \(a\) with \(ad>S_*+\sigma\), for
any prescribed finite tunneling action \(S_*\) and margin
\(\sigma>0\). The pure high-fast boundary return is then
smaller than the tunneling scale. The off-diagonal operator
estimate itself is unconditional on such a source-amplitude
bound; the final comparison is stated only with its explicit
factor.

The retained low-block boundary source in (R.24a) is still
present. The high-fast estimate neither suppresses that
source nor supplies the finite-system matching theorem.

## Global form control of the collar amplitude

The outstanding moment in (R.32) is supplied, for global
physical form vectors, by [regular collar moment][collar],
equations (L.3),(L.18)--(L.20). For any fixed compact regular
collar \(K_1\), that result proves
\[
 \|t\Psi\|_{K_1}^2
 \le C_{K_1}\bigl(
     \mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr).
\tag{R.33}
\]
Here and below the local field is the exact unitary slice
pullback of the global vector. The proof uses a bounded
spectral-window cutoff, a decaying multiplier in the other
Cartan coordinates, and a radial fast cutoff. The latter
commutes exactly with the skew Gauss rotation fields. The
remaining dangerous charge commutator is
\(O(\epsilon^2|t|)\) times the same cut vector; the
fixed-axis quartic potential absorbs its square before the
fast cutoff is removed. This also proves that the compact
slow cutoff used in (R.31) is form-admissible. It does not
assume an occupation bound in order to localize.

Consequently the actual source in (R.31) satisfies
\[
 \boxed{
 \|F_\chi\|_{{\cal Y}_Q^*}
 \le C_{\chi,K_1}\epsilon
    \bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr)^{1/2}.}
\tag{R.34}
\]
In particular, a globally normalized actual eigenfield with
\(0\le z\le\Lambda\) has source norm at most
\(C_{\chi,K_1}\epsilon\sqrt{1+\Lambda}\). Combining this
with (R.29) gives the absolute same-field estimate
\[
 \boxed{
 \|\chi_0R_QF_\chi\|_{{\cal Y}_Q}
      +\|\chi_0R_QF_\chi\|_{{\cal X}_\epsilon}
 \le C_{a,\chi,\chi_0}\epsilon\sqrt{1+\Lambda}\,
                                  e^{-ad/\epsilon}.}
\tag{R.35}
\]
The local Schur return has the additional
\(O(\epsilon\sqrt{M(a)+1})\) factor in (R.30).
Every prescribed fixed rate \(a>0\) is available by increasing
the fixed complete occupation cutoff to \(M(a)\) and taking
\(\epsilon\) sufficiently small. Thus this pure high-fast
boundary contribution can be made smaller than any prescribed
absolute scale \(e^{-(S_*+\sigma)/\epsilon}\).

This conclusion uses the bounded global physical form norm.
For a merely local homogeneous solution its collar norm is
still an input. Even for a globally normalized eigenfield,
comparison with its own selected-well core amplitude times
\(e^{-S_*/\epsilon}\) requires a separate lower bound for
that core amplitude relative to the global normalization.
The present estimate does not supply such a bound or remove
the complete retained low-block boundary source.

[collar]: regular-collar-moment.md
[occupation]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-occupation-comparison.md
[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex

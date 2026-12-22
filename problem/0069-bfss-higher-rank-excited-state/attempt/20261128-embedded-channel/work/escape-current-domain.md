# Escape current domain

Date: 2026-11-29. This note supplies the domain and limiting argument
for the actual assembled exterior current. It also proves that its
inner boundary term vanishes, after the cubic-energy normalization,
on the eigenfamilies of [compact core concentration][core]. The
complete finite normalized-charge orbit is retained. In particular,
no concentration theorem is applied to a charge image in a presumed
unchanged ordinary rotation type.

The exterior current inequality and its signed overlap estimates
are supplied by [actual exterior current][current]. This note does
not replace those estimates by a scalar comparison current. It
justifies using that actual inequality on the eigenfield and
removing its two exterior regularizations in the stated order.

## The strong, unweighted form sum

Write \(H=H_3\), \(Q_\alpha^2=H\), and let
\(H\Psi=E\Psi\), \(E>0\). For an ordered subset \(I\) of the
sixteen charges set
\[
 \zeta_I=E^{-|I|/2}Q_I\Psi.
 \tag{D.1}
\]
The physical charge algebra makes this a finite family of
same-energy eigenvectors with bounded norm. Ordered products span
the entire charge orbit; no asymptotic Clifford projection is used.

The actual outer binary and regular singleton extractions obey
\[
 \sum_R\bigl(q_{K_a}[L_{a,R}\phi]
                   +\|L_{a,R}\phi\|^2\bigr)
       \le C\bigl(q_H[\phi]+\|\phi\|^2\bigr)
 \tag{D.2}
\]
for every global physical form vector \(\phi\). Here
\(K_a=H_2-\Delta_y/2\) in a binary chart and is the exact free
operator in a regular singleton chart. All child spectra and
multiplicities are retained.

For clarity, (D.2) uses the **unweighted** direct-sum form theorem,
not merely a bound for \(\sum_R R^{-1}q_{K_a}[L_{a,R}\phi]\).
It follows directly from [weighted covariant charge defect][defect],
equation (1) and its `Domain justification` section:
\[
 S_\alpha L_{a,R}\phi
  =L_{a,R}Q_\alpha\phi+F_{\alpha,a,R}(\phi),
 \quad
 \sum_RR^2\|F_{\alpha,a,R}(\phi)\|^2
       \le C(q_H[\phi]+\|\phi\|^2).
 \tag{D.3}
\]
The extraction has bounded overlap, so the sum of
\(\|L_{a,R}Q_\alpha\phi\|^2\) is bounded by the global charge
norm. Since \(R\ge1\), (D.3) controls the unweighted defect sum.
Closedness of the model charge gives (D.2).

The actual nested SU(2) scalar extraction has the corresponding
global form bound, [SU(2) positive eigenfunction decay][child],
the paragraph preceding equation (16). It acts only in the child
variables and commutes with the external spectator derivative.
Consequently the same unweighted sum holds for the nested free
coefficients in the current. Composition of the two form bounds
does not require a child spectral cutoff.

It follows, for each fixed \(E\), that all retained free kinetic
forms and binary spectator kinetic forms have summable tails.
One must not infer a global bare child kinetic norm from
\(q_{H_2}\): its Yukawa term can have either sign. The current
does not need that inference. In the deep binary region its
generator acts only on \(y\). In the overlap, child derivatives
act on the nested free coefficient; the complete complementary
field is estimated by the actual reconstruction bound
\[
 \|\nabla g_{2,R}\|^2\le C R^{-2}b_R^2,
                       \qquad \sum_R b_R^2<\infty,
 \tag{D.4}
\]
as retained in [actual exterior current][current]. These are
precisely the derivatives occurring in the overlap calculation.

The weaker, energy-uniform normalization
\(b_R^2\supset R^{-1}q_K[f_R]\) remains useful for the exterior
source budget. It is not substituted for (D.2) in the limit below.

## A bounded-Hessian regularization

Let \(G\) be the actual smooth, positive, degree-two Graf function
of [actual exterior current][current], and write \(r=\sqrt G\).
The construction has
\[
 c\rho^2\le G\le C\rho^2,\qquad
 \operatorname{Hess}G\ge0,
 \qquad G=|y_a|^2
       \quad\hbox{in the deep binary region }a.
 \tag{D.5}
\]
Its fixed angular transition profiles have bounded derivatives.
The unregularized scalar generator function is \(g_0=G^2/4\).
For \(s>0\) define
\[
 g_s=\Gamma_s(r),\qquad
 \Gamma_s'(r)=\frac{r^3}{(1+sr)^2},\qquad
 w_s=(1+sr)^{-2}.
 \tag{D.6}
\]
The irrelevant additive constant in \(\Gamma_s\) is fixed once.
Its derivatives give the exact identities
\[
 \begin{split}
 \nabla g_s&=w_s\nabla g_0,\\
 \operatorname{Hess}g_s
  &=w_s\left[
       \frac G2\operatorname{Hess}G
       +\frac{\nabla G\otimes\nabla G}{2(1+sr)}
                \right].
 \end{split}
 \tag{D.7}
\]
Euler's identity and positivity of \(\operatorname{Hess}G\)
imply
\(\nabla G\otimes\nabla G\le2G\operatorname{Hess}G\).
Thus, including where the Hessian is degenerate,
\[
 \frac{w_s}{3}\operatorname{Hess}g_0
   \le\operatorname{Hess}g_s
   \le w_s\operatorname{Hess}g_0,
 \qquad
 |\Delta^2g_s|\le Cw_s.
 \tag{D.8}
\]
The last bound follows by differentiating (D.6) four times:
\(|\partial^m g_s|\le C_m r^{4-m}w_s\), \(1\le m\le4\),
on the fixed angular charts. Its constants are independent of
\(s\). For each fixed \(s>0\), the Hessian is bounded and
\(\nabla g_s=O_s(r)\). This is the regularization needed for
the domain argument; it assumes no radial moment of the field.

## Removing the outer cutoff

Keep an inner cutoff fixed. Multiply the generator vector field
by a smooth \(\theta_T(r)^2\), equal to one below \(T\) and
zero above \(2T\), and use its symmetric first-order operator.
In a deep binary chart this cutoff also depends only on \(y\).
Use the same cutoff in the full charge-pair identity, including
every cutoff source and all signed overlap terms.

For finite \(T\), all relevant physical chart supports are
compact. The physical weak eigen-equation is elliptic in ambient
coordinates, after the gauge-invariant formulation is imposed.
Interior regularity, the smooth compact fast extraction, and
physical-core approximation justify the integrations by parts
at this fixed cutoff. No global second graph norm is assumed.

For fixed \(s,E\), the terms containing derivatives of
\(\theta_T\) satisfy
\[
 |\mathfrak B_{s,T}^{\rm out}|
 \le C_{s,E}\sum_{R\asymp T}^{+}
       \left[q_{K_a}[f_{a,R}]+\|f_{a,R}\|^2+b_R^2\right].
 \tag{D.9}
\]
The superscript indicates a fixed enlargement of the annuli
and the finite set of actual outer and nested charts.

Here is the derivative bookkeeping behind (D.9). On that shell,
\(|\nabla g_s|\le C_sT\),
\(|\nabla^2g_s|\le C_s\), and
\(|\nabla^m\theta_T|\le C_mT^{-m}\).
The Hamiltonian cutoff forms therefore cost a bounded multiple
of the relevant kinetic form and \(T^{-2}\) times the mass.
Equivalently, the extra charge source is
\([S,\theta_T]f=O(T^{-1})f\). Its pairing with
the first-order test costs at most
\(C_s\sqrt E\,\|f\|\,q_K[f]^{1/2}\), and its commutator
pairing costs less. Cauchy--Schwarz gives the right side of
(D.9). Deep binary tests differentiate only the spectator;
overlap tests use the nested free and complementary bounds
in (D.4). There is no unestimated bare child derivative.

By (D.2)--(D.4), the right side of (D.9) tends to zero.
The other signed source and overlap forms converge using their
already proved summable bounds. Hence the exact current
inequality holds with no outer cutoff for every fixed \(s>0\)
and every fixed actual eigenfield.

This order matters. A bound only for
\(\sum_RR^{-1}q_K[f_R]\) would leave a possible term
\(T b_T^2\) in (D.9), and would not justify this limit.
There is no requirement that \(T\) grow at a prescribed rate
relative to the eigenenergy.

After this limit, send \(s\downarrow0\). The positive Hessian
forms in (D.7) increase pointwise to their unregularized forms,
and \(w_s\uparrow1\). The signed source bounds in the actual
current inequality are uniform in \(s\), with the original
summable \(b_R^2\) majorant. Fatou's lemma, or monotone
convergence for the displayed positive forms, therefore gives
the unregularized inequality. This step does not presuppose
finite \(\int r^2|\nabla f|^2\); any such conclusion is obtained
from the inequality after the limit. Terms not already absorbed
on its positive side remain as their actual signed source forms.

## Compact concentration of the complete charge orbit

Now use the high-parent eigenfamily and normalization
\[
 E=Lz_L,\qquad L\longrightarrow\infty,
 \qquad z_L\longrightarrow E_0=\frac92,
 \qquad x=X/L,\quad \epsilon=L^{-3/2}.
 \tag{D.10}
\]
Take fixed buffered compact physical annuli in \(x\), all with
positive distance from the equilateral well orbit. The compact
concentration theorem says that the original field has vanishing
mass on each such annulus.

For any same-energy eigenvector \(\zeta\) and any real smooth
physical multiplier \(\chi_L(X)=\chi(X/L)\), the exact IMS
identity is
\[
 q_H[\chi_L\zeta]
  =E\|\chi_L\zeta\|^2
       +\frac1{2L^2}\|\nabla\chi(X/L)\zeta\|^2.
 \tag{D.11}
\]
All these multipliers have bounded physical gradient and
preserve the gauge constraint. If \(\chi_L\zeta\to0\), then
\[
 L^{-1}q_H[\chi_L\zeta]\longrightarrow0.
 \tag{D.12}
\]
With a slightly larger cutoff equal to one on the support of
\(\chi\), the exact charge product rule gives
\[
 \left\|\chi_L\frac{Q_\alpha\zeta}{\sqrt E}\right\|^2
 \le 2\|\widetilde\chi_L\zeta\|^2
                   +C L^{-3}\|\zeta\|^2.
 \tag{D.13}
\]
The charge image is again a same-energy global eigenvector.
Starting with \(\Psi\), apply (D.11)--(D.13) inductively through
the finite charge orbit (D.1), using finitely many buffered
annuli. This proves, for every member of that orbit,
\[
 \boxed{\quad
 \|\chi_L\zeta_I\|\longrightarrow0,
 \qquad L^{-1}q_H[\chi_L\zeta_I]\longrightarrow0.
 \quad}
 \tag{D.14}
\]
No ordinary rotation label of \(Q_\alpha\zeta_I\) has been
assumed. Its compact concentration was proved by the actual
charge identity, rather than by applying the original
representation-specific theorem to it.

## Vanishing of the inner cubic-current term

Choose the inner exterior radius \(R_{\rm in}=L R_0\), with
fixed \(R_0\) sufficiently large that all enlarged inner
annuli are disjoint from the scaled well orbit and that the
actual exterior estimates apply. The physical support of the
dyadic extraction and its defect is \(|X|\asymp R\), by
[weighted covariant charge defect][defect], equation (2) and
`Weighted summation and physical support`. The nested cutoffs
have the same property. Fast contraction does not create new
slow support; the compact fast reconstruction in the nested
calculation preserves this comparability.

Consequently one may apply (D.2) to
\(\widetilde\chi_L\zeta_I\), where the physical radial
cutoff equals one on all these enlarged inner supports.
This field agrees with the original one in every extraction
and source term under consideration. Equation (D.14) yields
\[
 \mathcal M_L:=\sum_I\|\widetilde\chi_L\zeta_I\|^2=o(1),
 \qquad
 \mathcal Q_L:=\sum_{a,I,R\asymp LR_0}^{+}
                   q_{K_a}[f_{a,I,R}]=o(L).
 \tag{D.15}
\]
The actual neck complementary graph terms have the same localized
bound by their reconstruction estimate. In the deep binary
region the current is kept on the full extracted coefficient;
no smallness of its compact-child component is needed. This use of physical
support is essential: a compact slow base with an unrestricted,
unlocalized fast field would not by itself justify (D.15).

On the inner shell, derivatives of its cutoff have size
\(O(L^{-m})\). Uniformly in \(s\ge0\), the generator and its
first three coefficient derivatives are bounded by their cubic
orders. In particular the actual free or spectator test obeys
\[
 \|a_s f\|\le C(L^3\mathcal Q_L^{1/2}
                            +L^2\mathcal M_L^{1/2}),
 \qquad
 \|[S,a_s]f\|\le C(L^2\mathcal Q_L^{1/2}
                            +L\mathcal M_L^{1/2}).
 \tag{D.16}
\]
Here the binary test is evaluated as the pure spectator test on
the full coefficient plus the nested free correction supported
in the neck, as in (AC.18)--(AC.20) of [actual exterior current][current].
Thus (D.16) does not commute a child derivative through an
uncontrolled complementary source.
The extra cutoff charge source is bounded by
\(C L^{-1}\mathcal M_L^{1/2}\). Insert it, together with its
charge partner, into the exact two-charge current identity.
For example its energy term is bounded by
\(C\sqrt E L^2\mathcal M_L^{1/2}\mathcal Q_L^{1/2}\),
which is at most a fixed multiple of
\(L^2\mathcal Q_L+E L^2\mathcal M_L\).
The commutator term and the scalar cutoff terms have lower
powers. Thus the complete inner boundary form satisfies
\[
 \boxed{\quad
 L^{-3}|\mathfrak B_{s,L}^{\rm in}|
 \le C\left[
       \frac{\mathcal Q_L}{L}
       +\left(\frac EL+L^{-3}\right)\mathcal M_L
            \right]\longrightarrow0,
 \quad}
 \tag{D.17}
\]
uniformly for the regularizations being removed. The signed
Hamiltonian partition terms and complementary response are
included, rather than discarded as presumed positive boundary
terms.

The admissible order of limits is therefore
\[
 \boxed{\quad
 \text{fixed }L,s:\ T\to\infty;\qquad
 \text{fixed }L:\ s\downarrow0;\qquad L\to\infty.
 \quad}
 \tag{D.18}
\]
The first limit uses the strong unweighted graph sum, the second
uses the already proved uniform actual-current estimates, and
the third uses compact concentration and exact charge IMS.
No global polynomial moment or moment of a nonlocal child
spectral projection is assumed at any stage.

This pays the domain and inner-boundary step of the exterior
estimate. It does not alone prove an outgoing amplitude or
replace the current's separate angular coercivity and
same-field reconstruction estimates.

[core]: compact-core-concentration.md
[current]: actual-exterior-current.md
[defect]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/weighted-covariant-charge-defect.md
[child]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-positive-eigenfunction-decay.md

# Corner matching

Date: 2026-11-28. This note records estimates for the **same actual
triangle characteristic and seven-component transport** used in
[the corner action](corner-action.md),
[the breathing response](breathing-response.md), and
[the breathing connection](breathing-connection.md).
It pays the normalization of the small anisotropy parameter and a
uniform fast/Cartan propagator bound. It does not yet prove the
two-term outer/inner expansion needed to turn the nonzero breathing
connection into a nonzero first-crest observation.

## Actual anisotropy parameter

Write
\[
 D=v^2-u^2,\qquad 0<u\le v\le K u,
 \qquad j=\sqrt3/2.
\tag{M.1}
\]
Here \(K>1\) is fixed. Along the actual inward gradient graph,
(A.19) of the corner action gives
\[
 \frac{dD}{du}=f(u,D)D,\qquad |f(u,D)|\le C_Ku.
\tag{M.2}
\]
For each positive \(u\), \(f\) extends analytically to \(D=0\).
This follows either by division of the analytic equation for
\(D_u\), which vanishes on the invariant breathing line, or
directly from the analytic triangle gradient graph. No uniform
radius of analyticity at \(u=0\) is asserted here.

Fix a small regular section \(u=\rho>0\). Let \(D_1(u)\) be
the first variation of \(D\) about the breathing trajectory,
normalized by the actual Jacobi field in (B.4):
\[
 D_1(u)=-2\lambda a(\lambda),\qquad
 \lambda=\sqrt2u,\qquad
 \lim_{u\downarrow0}D_1(u)=1.
\tag{M.3}
\]
The change from fixed time to fixed \(u\) does not alter this
first variation: the unperturbed \(D\) is identically zero.
Consequently \(D_1'=f(u,0)D_1\), and \(D_1>0\).

One may choose the analytic outer parameter exactly as
\[
 \delta=\frac{D(\rho)}{D_1(\rho)}.
\tag{M.4}
\]
This changes no first-order well normalization. For an alternative
analytic parameter with the same first derivative, (M.4) changes
only by \(O(\delta^2)\).
Integration of (M.2) gives the exact identity
\[
 \log\frac{D(u)}{\delta D_1(u)}
 =\int_\rho^u\bigl[f(t,D(t))-f(t,0)\bigr]\,dt.
\tag{M.5}
\]
Consider the actual family ending at a fixed-ratio small point
\((u_c,v_c)\), where \(v_c/u_c=K\) and \(u_c\downarrow0\).
The bound in (M.2) makes \(D(t)\) comparable to
\(D(u_c)\) throughout \([u_c,\rho]\). Thus
\(\delta\to0\), and \(D(t)\to0\) for every fixed positive
\(t\). In (M.5) the integrand tends pointwise to zero and is
bounded by \(2C_Kt\). Extending it by zero below \(u_c\)
allows dominated convergence on \((0,\rho)\). It follows that
\[
 \boxed{\frac{D(u_c)}\delta\longrightarrow1.}
\tag{M.6}
\]
In particular, on the actual isosceles crest
\(u_c=c/\sqrt2\), \(v_c=2c/\sqrt3\),
\[
 \boxed{\delta=\frac56c^2(1+o(1)).}
\tag{M.7}
\]
This is an actual characteristic-family statement. It does not
freeze the radial scale or replace the gradient graph by the
inverse-square limiting trajectory. It supplies no rate for the
\(o(1)\) term.

## Complete seven-component propagator

Split the actual real coefficient space into its three fast and
four Cartan components. The matrix in
[endpoint transport](endpoint-transport.md) has the form
\[
 H=\begin{pmatrix}H_F&C^t\\C&H_C\end{pmatrix},
 \qquad \|C\|\le C_Ku^{-1/2}.
\tag{M.8}
\]
The fixed-basis angular fast block consists of the short-root
scalar and the two-by-two block (C.2) of
[corner response](corner-response.md). Since
\(\omega_1=j/u^2\ge\omega_2=j/v^2\),
\[
 \|H_F\|\le\frac{\omega_1}{2},\qquad
 \|H_C\|\le\frac{\omega_1+\omega_2}{2}.
\tag{M.9}
\]
The second bound follows from the actual Cartan eigenvalues
\(\pm(\omega_1+\omega_2)/2\) and
\(\pm(\omega_1-\omega_2)/2\).
The same estimates apply to either sign of \(H\). The scalar
well-normalization term \(\pm\mu I\), with \(\mu=\sqrt3/2\),
only contributes a bounded factor over the corner interval.

The corner action proves uniformly on the cone
\[
 u'=-j/u+O(u),\quad v'=-j/v+O(v),\quad
 |ds/du|\le C_Ku.
\tag{M.10}
\]
Therefore
\(\omega_i=-(\log q_i)'+O(1)\), where \(q_1=u,q_2=v\).
For the uncoupled fast and Cartan propagators, from a larger
radius \(t\) to an inward radius \(u\le t\le\rho\), logarithmic
norm estimates give
\[
 \|\Phi_F(u,t)\|\le C_K\sqrt{t/u},\qquad
 \|\Phi_C(u,t)\|
 \le C_K\sqrt{\frac{t\,v(t)}{u\,v(u)}}
 \le C_K t/u.
\tag{M.11}
\]
The constants are uniform over the actual fixed-ratio family.
In particular these are bounds for the varying angular matrices,
not eigenvalue estimates for a frozen coefficient.

For a solution of either complete homogeneous transport equation,
put
\[
 F(u)=\sqrt u\,\|U_F(u)\|,\qquad
 G(u)=u\,\|U_C(u)\|.
\tag{M.12}
\]
Variation of constants, (M.8), and (M.10)--(M.11) give
\[
 \begin{split}
 F(u)&\le C_KF(\rho)+C_K\int_u^\rho G(t)\,dt,\\
 G(u)&\le C_KG(\rho)+C_K\int_u^\rho tF(t)\,dt.
 \end{split}
\tag{M.13}
\]
Gronwall, or the two suprema followed by absorption for small
fixed \(\rho\), yields
\[
 \boxed{
 F(u)+G(u)\le C_{K,\rho}\bigl[F(\rho)+G(\rho)\bigr].}
\tag{M.14}
\]
For example the separate supremum estimates can be written
\[
 \sup F\le C_K\bigl[F(\rho)+\rho G(\rho)\bigr],\qquad
 \sup G\le C_K\bigl[G(\rho)+\rho^2F(\rho)\bigr]
\tag{M.15}
\]
after reducing the fixed section if necessary. Thus the full
fundamental matrix grows at most like \(u^{-1}\), while its
fast output from fixed-section data grows at most like
\(u^{-1/2}\). All four Cartan components and their coupling
back to the fast block remain in these bounds.

## What fixed-section analyticity already controls

On the fixed regular section, the actual well-normalized field
is analytic in \(\delta\). Hence
\[
 U_\rho(\delta)=U_\rho(0)+\delta\dot U_\rho(0)
                         +O_\rho(\delta^2).
\tag{M.16}
\]
Propagate the displayed affine datum and the complete datum using
the **same actual \(\delta\)-dependent coefficient** on the
same actual characteristic. Their difference solves the full
homogeneous equation. By (M.14), its fast output at the crest is
\[
 \|\Delta U_F(c)\|\le C_\rho\delta^2c^{-1/2}
                         =O_\rho(c^{7/2})
                         =o(c^{5/2}).
\tag{M.17}
\]
Thus nonlinear *initial-data* terms at a fixed outer section do
not obstruct the desired second fast observation order.
Equation (M.17) does not linearize the transport coefficients or
the characteristic. Replacing those by their breathing
linearization is a separate operation and is not justified by
(M.16).

## The remaining uniform remainder

The paid ingredients now have distinct roles:

- The actual connection theorem proves
  \((C_0,C_1)\ne(0,0)\), and if \(C_0=0\) it proves \(C_1>0\).
- [The complete corner mode calculation](corner-mode-observation.md)
  observes both the \(C_0\) and \(C_1\) fast modes at every
  ordered fixed ratio; both displayed angular rows are strictly
  positive in their fixed normalization.
- The pure angular external background, its common-energy
  correction, and the complete cubic shape/Yukawa particular
  observation cancel coherently.
- The fourth half-power mode has a Cartan component whose fast
  Yukawa feed occurs at the same order as \(C_1\). Its complete
  angular/Yukawa residual observation cancels identically in the
  actual matched normalization. The other half-power mode first
  feeds the fast field one power later. These facts keep both
  modes in the calculation; they do not discard their data.

To conclude from these facts that the actual crest observation
is nonzero, one still needs a uniform expansion of the complete
field through fast order \(c^{5/2}\). In the case \(C_0=0\),
the exact zero of the **actual** first connection coefficient
must remain exact throughout this comparison.

There is a concrete reason a fixed-cutoff formal expansion is
insufficient. Suppose a calculation on \(u\ge\rho\) replaces
that zero coefficient by an error \(O(\rho^m)\). Its first
anisotropic angular contribution at the crest has size
\[
 \delta\,O(\rho^m)c^{-1/2}
                 =O(\rho^m c^{3/2}).
\tag{M.18}
\]
For every fixed \(\rho>0\), this can dominate the desired
\(c^{5/2}\) term. Sending \(c\to0\) before \(\rho\to0\)
does not repair that comparison. Choosing \(\rho=\rho(c)\)
requires corresponding bounds on the constants and parameter
derivatives; interior analyticity alone gives none of them.

The actual corner-action remainder is also not, by itself, the
missing transported estimate. After subtraction of the displayed
common and cubic terms, a fast source of order \(u^{3/2}\)
has a lower-limit particular scale \(u^{7/2}\). But the same
weighted Green integral contains an upper-limit homogeneous part:
\[
 c^{-1/2}\int_c^\rho t^3\,dt
              =\frac14\rho^4c^{-1/2}-\frac14c^{7/2}.
\tag{M.19}
\]
The first term changes a connection coefficient. It cannot be
discarded while retaining only the small particular term.
Its dependence on the same anisotropy parameter must be combined
with the prescribed outer field before the zero of \(C_0\) is
used.

The precise remaining estimate is therefore a uniform control of
the anisotropy-dependent remainder **after the actual connection
terms and all coherent local particular terms are subtracted**.
It could be paid by a weighted Green construction with the exact
connection coefficients, or by uniform parameter-derivative
bounds for a shrinking-section construction. The current
uniform action expansion and fixed-section analyticity do not
yet supply that estimate.

Accordingly this note does not assert either of the anticipated
expansions for the paired observation, does not assert
\(\beta(c)\ne0\) at an actual crest point, and does not invoke
analyticity on the crest to fill that missing premise. The
finite-dimensional endpoint theorem remains available once an
actual nonexceptional crest value is proved. No claim about
the coherent outgoing amplitude or the exact BFSS matching
remainder is made here.

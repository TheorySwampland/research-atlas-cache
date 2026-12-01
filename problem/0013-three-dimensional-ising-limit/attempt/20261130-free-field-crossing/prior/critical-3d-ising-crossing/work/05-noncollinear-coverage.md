# Non-collinear pair states cover the Euclidean cross-ratio domain

## 1. Configuration and radial reflection

Use the antipodal pair state
\[
|\Psi_{aa}(r,\hat n)\rangle
=(2r)^{2\Delta_a}
a(r\hat n)a(-r\hat n)|0\rangle-|0\rangle,
\qquad 0<r<1.
\]
For the Gram entry
\(\langle\Psi_{aa}(r_1,\hat n_1)|\Psi_{bb}(r_2,\hat n_2)\rangle\),
radial reflection maps the bra insertions to
\[
x_1=\hat n_1/r_1,\qquad x_2=-\hat n_1/r_1,
\]
while the ket insertions are
\[
x_3=r_2\hat n_2,\qquad x_4=-r_2\hat n_2.
\]
Let
\[
\rho=r_1r_2\in(0,1),\qquad
c=\hat n_1\cdot\hat n_2\in[-1,1].
\]
With the standard convention
\[
u=\frac{x_{12}^2x_{34}^2}{x_{13}^2x_{24}^2},
\qquad
v=\frac{x_{14}^2x_{23}^2}{x_{13}^2x_{24}^2},
\]
the distances are
\[
x_{12}^2=\frac4{r_1^2},\quad x_{34}^2=4r_2^2,
\]
\[
x_{13}^2=x_{24}^2
=\frac{1+\rho^2-2\rho c}{r_1^2},
\qquad
x_{14}^2=x_{23}^2
=\frac{1+\rho^2+2\rho c}{r_1^2}.
\]
Consequently
\[
\boxed{
u=\frac{16\rho^2}{(1+\rho^2-2\rho c)^2},
\qquad
v=\left(
\frac{1+\rho^2+2\rho c}
{1+\rho^2-2\rho c}
\right)^2 .
}
\]

## 2. Exact image of the configuration map

Taking positive square roots,
\[
\sqrt u=\frac{4\rho}{1+\rho^2-2\rho c},
\qquad
\sqrt v=\frac{1+\rho^2+2\rho c}
{1+\rho^2-2\rho c}.
\]
Hence
\[
\boxed{c=\frac{\sqrt v-1}{\sqrt u}.}
\]
Eliminating \(c\) gives
\[
\sqrt u(1+\rho^2)=2\rho(1+\sqrt v),
\]
so the unique solution with \(0<\rho<1\) is
\[
\boxed{
\rho=
\frac{\sqrt u}
{1+\sqrt v+\sqrt{(1+\sqrt v)^2-u}}.
}
\]

It follows that the image for \(0<r_1,r_2<1\) is
\[
\boxed{
\mathcal D_E^\circ=
\left\{(u,v):u>0,\ v>0,\ 
|\sqrt v-1|\le\sqrt u<1+\sqrt v
\right\}.
}
\]
The closure is the full Euclidean cross-ratio domain
\[
\overline{\mathcal D_E^\circ}
=\left\{(u,v):u,v\ge0,\ 
|\sqrt v-1|\le\sqrt u\le1+\sqrt v
\right\}.
\]
The excluded upper boundary is the limit \(\rho\to1\); it can be approached with \(r_1,r_2\to1\).

**Surjectivity proof.** Given any point in \(\mathcal D_E^\circ\), the displayed inverse gives \(0<\rho<1\), while \(c=(\sqrt v-1)/\sqrt u\in[-1,1]\). Choose \(r_1=r_2=\sqrt\rho<1\) and two unit vectors with dot product \(c\). This realizes the prescribed \((u,v)\). Conversely, every physical configuration has \(0<\rho<1\) and \(|c|\le1\), hence lies in the stated domain.

Thus non-collinear antipodal pair-state Gram entries cover the full two-dimensional Euclidean cross-ratio domain up to its degenerate boundary, not merely a one-dimensional slice.

## 3. Geometric meaning

- \(c=1\) and \(c=-1\) are the two collinear boundaries. In the usual \(z,\bar z\) variables these are the real-cross-ratio configurations.
- \(-1<c<1\) fills the interior, corresponding to genuinely non-collinear configurations and generically complex-conjugate \(z,\bar z\).
- The map depends on \(r_1,r_2\) only through \(\rho=r_1r_2\). A common dilation changes the individual radii but not the cross ratios.
- A collinear restriction explores only a boundary slice and cannot establish coverage of the interior. Allowing the relative angle fills the two-dimensional domain directly; no recursive cross-ratio map is needed for this geometric coverage statement.

## 4. Consequence for the Ising mixed Gram bootstrap

The natural object is not a recursively generated sequence of diagonal cross ratios, but a matrix-valued positive kernel over the full configuration domain:
\[
\mathbb K_{AB}(p,q)
=\langle\Psi_A(p)|\Psi_B(q)\rangle,
\qquad A,B\in\{\sigma\sigma,\epsilon\epsilon\}.
\]
Finite choices of non-collinear configurations yield PSD constraints sampling the interior of \(\mathcal D_E^\circ\). Crossing permutations relate the even-sector off-diagonal entries to the odd \(\sigma\epsilon\) channel.

This gives a concrete next construction:
1. parameterize configurations by \((\rho,c)\), or equivalently \((u,v)\in\mathcal D_E^\circ\);
2. choose a finite configuration set that resolves both cross-ratio directions;
3. build the full block Gram matrix across pair species and configurations;
4. impose conformal Ward identities and the spin-2 primary filter on the same probe space;
5. compare the resulting finite PSD constraints with the \(2\times2\) even-sector positivity conditions in the certified mixed-correlator bootstrap.

The coverage statement is exact geometry. It does not yet show that a finite configuration set yields a stronger Ising bound; that requires an explicit crossing certificate.

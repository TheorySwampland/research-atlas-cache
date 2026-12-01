# Normalization and recession in the finite crossing-jet cone

## Result

The finite jet system in [primary-jet.md](primary-jet.md), with raw four-point
crossing, Ward identities, finite conformal covariance, Gram positivity,
and the support localizers $D,Q,J^2\ge0$, has an explicit unbounded ray.
It preserves the separately prescribed two-point normalization. The
missing information is the absence of an additional zero-energy sector
after the known vacuum has been subtracted.

The ray has a fully reflection-positive realization with a nonunique
vacuum; it is not obtained by confusing pointwise positivity with radial
positivity. A positive nonvacuum spectral gap is a legitimate way to
exclude that model. Together with crossing, a sufficiently strong gap
also yields an explicit norm cap and hence a candidate-uniform
primary-moment tail bound. The threshold and the limits of that elementary
repair are stated below.

## An exact positive scaling ray

Let $F_0$ denote any unit-normalized collection of four-point functions
for the chosen real scalar primaries, with their two-point functions
held fixed. For $t\ge1$, put

\[
F_t=tF_0
\]

for every retained ordering and field-label combination. Raw four-point
crossing, Ward equations, and finite conformal covariance are homogeneous
linear equations in $F$, so they remain satisfied, including every
retained derivative.

For normalized identical-pair preparations, let $H_0$ be the Gram matrix
of retained polynomial probes on the vacuum-subtracted states. Let $c$
be the vector of vacuum overlaps of the corresponding unsubtracted
probes. In the first basis $p=(1,D,Q,J^2)$ at a single preparation,
$c=(1,0,0,0)^T$; for multiple species and configurations the constant
entries are repeated in the appropriate positions. The unsubtracted
four-point Gram is $H_0+cc^\dagger$. Therefore the jet construction gives

\[
\boxed{H_t=tH_0+(t-1)cc^\dagger\succeq0.}\tag{1}
\]

The subtraction remains exactly the prescribed $cc^\dagger$. Thus merely
subtracting the number one in the normalized kernel does not fix its
zero-energy coefficient.

For any retained support polynomial $h(D,Q,J^2)$ that is nonnegative on
the nonnegative coordinate region and has $h(0,0,0)\ge0$, the analogous
localizer is

\[
H_{h,t}=tH_{h,0}+(t-1)h(0,0,0)cc^\dagger\succeq0.
\]

In particular, the $D,Q,J^2$ localizers are simply multiplied by $t$.
Adding more finite derivatives of these same constraints does not remove
the ray. Including a known vacuum column orthogonal to the subtracted
probes also leaves a positive block matrix: the extra zero-energy vector
can be orthogonal to that known vacuum.

### Reflection-positive realization

Let $A$ be a classical scalar random variable with

\[
\Pr(A=\sqrt t)=1/t,\qquad \Pr(A=0)=1-1/t.
\]

Then $\mathbb E A^2=1$ and $\mathbb E A^4=t$. On

\[
\mathcal H_t=L^2(\mu_A)\otimes\mathcal H_0,
\qquad \Omega_t=1\otimes\Omega_0,
\]

let every conformal generator be $I\otimes G_0$, and set
$O_{a,t}(x)=A\otimes O_{a,0}(x)$. The fields have the same dimensions and
normalized two-point functions, while every four-point function is
$tF_0$. Locality, covariance and Hilbert positivity follow directly from
the tensor product. Positivity of arbitrary reflection-positive
polynomial tests also follows by integrating their nonnegative base
norms against the positive measure $\mu_A$.

For a normalized pair state,

\[
\Psi_{a,t}=A^2\otimes\Psi_{a,0}+(A^2-1)\otimes\Omega_0.
\]

The two summands are orthogonal. Their norms produce (1), since
$\mathbb E(A^2-1)^2=t-1$. The second summand is an additional state with
$D=Q=J^2=0$, orthogonal to $\Omega_t$. Hence this model violates unique
vacuum/cluster behavior and the positive nonvacuum unitarity gap. It is
an exact model of the omitted constraint, not a candidate for the
ordinary irreducible Ising CFT.

## Unboundedness of the actual atom objective

At the existing free-scalar geometry $r=1/2$, the computed $4\times4$
Gram $H_\phi$ for $(1,D,Q,J^2)$ is positive definite. For the proposed
spin-two primary target

\[
v_*=(1,7/2,0,6)^T,
\]

the exact previously checked budget is

\[
w_0=\frac{23826110676992}{105849503650845}>0,
\qquad H_\phi-w_0v_*v_*^T\succeq0.
\]

Equation (1) immediately allows $w_t=tw_0\to\infty$ in the finite atom
LMI. No actual atom at $7/2$ is asserted: its allowance is precisely the
finite moment relaxation, while the unbounded normalization supplies
arbitrarily large allowed mass.

The same conclusion holds for the proposed mixed matrix. In the free
model, $\Psi_\epsilon=2\Psi_\phi+w_4$, with two- and four-particle sectors
orthogonal and preserved by the conformal generators. For
$u=(1,2)^T$, and probe-first/species-second ordering,

\[
H_{\rm mixed}\succeq H_\phi\otimes uu^T.
\]

Thus

\[
W_t=tw_0uu^T\succeq0
\]

satisfies

\[
H_{{\rm mixed},t}
-(v_*\otimes I_2)W_t(v_*\otimes I_2)^\dagger\succeq0.
\]

Both selected diagonal objectives diverge, including the
$\phi\phi$-coupled spin-two primary objective. This uses the exact
computed Gram and an analytic ray, so no numerical SDP diagnosis is
required.

## A legitimate finite support repair

In a unitary three-dimensional CFT with a unique vacuum, every
nonvacuum conformal state has $D\ge1/2$. More generally, a stated
channel gap $g>0$ implies the localizer

\[
\langle p\Psi,(D-g)p\Psi\rangle\ge0
\]

for every retained probe for which the moment is available. This is
stronger than $D\ge0$. It is not enough merely to describe the
subtracted state as vacuum-free while omitting this support constraint.

The effect on the scaling ray can be checked exactly. For the ordinary
free $\phi$ pair on the diagonal, with $q=r^2$,

\[
K_0(q)=\frac{8q(1+q^2)}{(1-q^2)^2},\qquad D=q\partial_q.
\]

At $r=1/8$ and $g=1/2$, the scalar gap-localizer entry along the ray is

\[
\langle\Psi_t,(D-1/2)\Psi_t\rangle
=\frac12-t\frac{60054055423}{137338314750}.
\]

Its positivity forces

\[
\boxed{t\le\frac{68669157375}{60054055423}.}\tag{2}
\]

This is a check that a valid finite constraint removes the exhibited ray;
no free values would be imposed when using the constraint on unknown
jets. It is not a proof that all other recession directions disappear.

Geometry matters. At the earlier $r=1/2$, even the recession localizer
on the probe basis $(1,D)$ is positive definite:

\[
L_\infty=
\begin{pmatrix}
11057/6750&82192/16875\\
82192/16875&3832336/253125
\end{pmatrix},\qquad
\det L_\infty=\frac{920494984}{854296875}>0.
\]

So this particular small list of gap moments at that radius still
admits the whole scaling ray. Positivity at a finite list of tests must
be checked concretely.

## A finite crossing normalization certificate

This subsection uses a declared support gap $E\ge g$ for the actual
vacuum-subtracted identical-pair state. It does not use known free
moments.

For collinear antipodal preparations, let

\[
0<r<r_*:=\sqrt2-1,\qquad
R=\frac{1-r}{1+r}>r_*,\qquad
\alpha=\frac rR,
\]

and define

\[
C=\left(\frac{2r}{1-r^2}\right)^{4\delta}\in(0,1).
\]

The usual radial cross-ratio is
$z(r)=4r^2/(1+r^2)^2$, and $z(R)=1-z(r)$. Exact crossing of the full
normalized correlator says

\[
1+K(r)=C[1+K(R)].\tag{3}
\]

Normalized radial scaling gives
$\Psi(r)=\alpha^D\Psi(R)$. For the positive spectral measure at $R$,

\[
K(r)=\int\alpha^{2E}\,d\mu_R(E),\qquad
K(R)=\int d\mu_R(E).
\]

Consequently (3) is the exact identity

\[
\boxed{\int[C-\alpha^{2E}]\,d\mu_R(E)=1-C.}\tag{4}
\]

If $C>\alpha^{2g}$, the integrand is bounded below by the positive
constant $C-\alpha^{2g}$. It follows that

\[
\boxed{K(R)\le\frac{1-C}{C-\alpha^{2g}},\qquad
w_R(E_*)\le\frac{1-C}{C-\alpha^{2E_*}}.}\tag{5}
\]

The latter holds for an energy atom or any primary subset of that atom.
This is a finite-geometry positive crossing functional and a genuine
normalization cap for the unknown feasible class with the stated gap.
For example,

\[
\delta=1/2,\quad g=1,\quad r=1/3,\quad R=1/2
\]

give $C=9/16$, $\alpha^{2g}=4/9$, and $K(R)\le63/17$.

In the limit $r\to r_*^-$, set $\gamma=\sqrt2\delta$. Equation (4)
reduces to the crossing first-moment identity

\[
\int(E-\gamma)\,d\mu_{r_*}(E)=\gamma.
\]

For $g>\gamma$, this gives

\[
\boxed{K(r_*)\le\frac{\gamma}{g-\gamma},\qquad
w_{r_*}(E_*)\le\frac{\gamma}{E_*-\gamma}.}\tag{6}
\]

This agrees with the independent first-derivative
construction in [crossing-frame.md](crossing-frame.md).

### The gap threshold of this elementary certificate

The condition in (5) is

\[
g>g_c(r):=\frac{\log C}{2\log(r/R)}.
\]

For $0<r<r_*$,

\[
\sqrt2\delta<g_c(r)<2\delta,
\qquad
\lim_{r\to r_*^-}g_c(r)=\sqrt2\delta.
\]

An elementary proof writes $x=-\log r$, $x_*=\operatorname{arsinh}1$,
and $y=-\log\tanh(x/2)$. Then

\[
\frac{g_c(r)}{2\delta}
=\frac{\log\sinh x}{x-y}.
\]

Both numerator and denominator vanish at $x_*$. The ratio of their
positive derivatives is
$\cosh x/(1+\sinh x)$, which increases from $1/\sqrt2$ to $1$ for
$x\ge x_*$. The ratio itself is a weighted average of those derivative
ratios, proving the inequalities and endpoint limits.

Thus the universal nonvacuum bound $g=1/2$ alone does not make this
particular positive functional coercive for a three-dimensional scalar
with $\delta\ge1/2$. A stronger channel gap, a stronger positive
functional, or further mixed/angular information is needed. This is a
limitation of this certificate, not a claim that no upper correlator
bound can exist with only unitarity.

## From a crossing norm cap to a uniform tail

A norm cap at one outer radius already replaces the free Gaussian trace
input for a single local preparation. Suppose crossing or another valid
certificate proves

\[
K(R_0)\le M
\]

uniformly over a declared candidate class. At any $r<R_0$, put
$\beta=2\log(R_0/r)>0$. Exact radial scaling implies

\[
\boxed{\int e^{\beta E}\,d\mu_r(E)=K(R_0)\le M.}\tag{7}
\]

No free four-point values appear. Using the already proved unitary
bounds $J^2\le(1+D)^2$ and $Q\le3(1+D)^2$, the first primary probe
basis has $\sum p_i^2\le12(1+D)^4$. For its $4\times4$ Gram matrix,

\[
\boxed{0\preceq H_r-H_{r,L}
\preceq12M(L+1)^4e^{-\beta L}I_4,
\qquad L\ge4/\beta-1.}\tag{8}
\]

For instance, one can take $R_0=r_*$ and
$M=\gamma/(g-\gamma)$ when the hypothesis of (6) holds. This gives a
candidate-uniform, non-Gaussian conditional version of the previous
free-field tail completion. The corrected finite atom constraint uses
$H_{r,L}$ plus the displayed positive error, exactly as before.

If both mixed pair species separately have caps $M_a$ at the same
$R_0$, positivity and Cauchy--Schwarz imply

\[
\int e^{\beta E}\,dM_r(E)\preceq2\operatorname{diag}(M_1,M_2),
\]

so the mixed $8\times8$ error is bounded by
$24(L+1)^4e^{-\beta L}(I_4\otimes\operatorname{diag}(M_1,M_2))$.
Separate caps are genuine additional inputs. In particular, if
$\epsilon\times\epsilon$ contains $\epsilon$, its channel gap cannot
exceed $\Delta_\epsilon$, so the simple condition
$g_\epsilon>\sqrt2\Delta_\epsilon$ cannot hold. A sigma-channel cap
alone still bounds the selected sigma-coupled atom objective, but does
not by itself supply the full mixed tail matrix.

## Secondary source check

Paulos--Zheng, *Bounding 3d CFT correlators*,
[arXiv:2107.01215v2](https://arxiv.org/pdf/2107.01215), equation (5.1),
displays $G_C=(uv)^{-\delta/2}+u^{-\delta/2}+v^{-\delta/2}$ in its
$(x_{13}x_{24})^{-2\delta}$ convention. Its use here as a positive
homogeneous direction would require a separate positivity check.

After conversion to the normalized radial pair kernel it is

\[
s^\delta+t^\delta+(st)^\delta,
\quad s=\frac{4q}{1+q^2-2qc},\quad
 t=\frac{4q}{1+q^2+2qc}.
\]

At $\delta=1$, the first two terms have only odd powers of $q$. The
third is

\[
(st)=16q^2+16(4c^2-2)q^4+O(q^6).
\]

Its $q^4P_0(c)$ coefficient in three dimensions is $-32/3$. This is a
negative energy-four, spin-zero radial spectral coefficient, so the
displayed candidate cannot be used as a reflection-positive ray in
this attempt at that dimension. More generally, for positive non-even
$\delta$, the isolated $E=2\delta+2$ scalar coefficient is
$-(2\delta/3)16^\delta$; the other two terms have energies
$\delta+2n$ and cannot cancel it. This calculation concerns the displayed
formula and does not assess the paper's numerical bounds. The scaling
ray and normalization repair above are independent of that formula.

## Verification scope

All statements about the scaling model and the finite crossing
functional have direct analytic proofs above. The rational gap-localizer
entries were evaluated from the explicit free kernel using exact SymPy
arithmetic. The existing exact Ward script supplies $H_\phi$ and $w_0$.
The source convention and equation (5.1) were checked against the
primary PDF. No interacting SDP has been run in this note.

The companion [verify_crossing_jet.py](../script/verify_crossing_jet.py)
records the exact small-radius gap cap and the source-candidate scalar
coefficient in [crossing-jet-verification.json](../output/crossing-jet-verification.json).

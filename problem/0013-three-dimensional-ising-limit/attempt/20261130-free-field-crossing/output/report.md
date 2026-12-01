# Free-field crossing: bounded sewing and primary moments

## Outcome

The tensor-inspired route now has a constructive second step. The
previous inverse-metric obstruction can be repaired on a sharp damping
domain, and the repair supplies an explicit finite-energy error bound.
The abstract primary-atom inequality can also be evaluated using actual
four-point derivatives. An explicit map from the ordinary free scalar's
local mixed pair states joins these two calculations.

The concrete chain is

\[
\text{corrected Gaussian pairing}
\ \longrightarrow\ \text{bounded prepared-state map}
\ \longrightarrow\ \text{positive energy-tail bound}
\ \longrightarrow\ \text{safe primary-atom LMI}.
\]

The last arrow is important: deleting intermediate states makes a Gram
matrix smaller. Using that smaller matrix as though it were exact can
produce an invalid exclusion. The construction below supplies the
positive completion that prevents this error.

The result is established for specified free-field preparations. A finite
crossing-jet outer relaxation is defined, but no new interacting Ising
exclusion bound has been computed. Standard Hermite, Gaussian-state,
Ward and moment methods are used; the explicit derivations and checks
here are not claims of novelty for those general methods. Attribution is
collected in [reference.md](../reference.md).

## The bounded sewing repair

Let \(H=L^2(\gamma)\), where \(\gamma\) is a standard real Gaussian, and
\(h_n=\operatorname{He}_n/\sqrt{n!}\). The free scalar-power three-point
coefficients are \(C_{abk}=\mathbb E[h_a h_b h_k]\). Define

\[
B_r(h_a\otimes h_b)=r^{a+b}\sum_k C_{abk}h_k,
\qquad B_r(f\otimes g)=(r^Nf)(r^Ng).
\]

The desired extension is a bounded **linear** map from the Hilbert tensor
product \(H\widehat\otimes_2H\) to \(H\). Put \(t=r^2\). The all-leg
regulated cubic tensor obeys \(T_t=t^{N/2}B_r\), so its corrected sewing is

\[
G_t=T_t^*t^{-N}T_t=B_r^*B_r.
\]

The equality means a positive form: apply \(t^{-N/2}\) to each prepared
output. The unsplit product \(t^{-N}T_t\) need not be defined on every
input. Thus a globally bounded inverse metric is unnecessary; its action
on the prepared image is what must be controlled.

Mehler's formula gives the kernel \((B_rB_r^*)(x,y)=k_t(x,y)^2\).
After conjugating to Lebesgue measure it is

\[
\frac{1}{\sqrt{2\pi}(1-t^2)}
\exp\left[-\frac{1+3t^2}{4(1-t^2)}(x^2+y^2)
          +\frac{2t}{1-t^2}xy\right].
\]

Its diagonal quadratic coefficient changes sign at \(t=1/3\). Direct
kernel analysis proves

\[
\boxed{B_r\text{ is bounded exactly when }r^2\le1/3.}
\]

It is Hilbert–Schmidt below the threshold. At equality it is bounded but
noncompact, with \(\|B_r\|^2=3\sqrt3/4\). Above it, translated test
functions make the quadratic form unbounded. Gaussian hypercontractivity
also bounds product inputs at this threshold, but its optimal constant
one is not the linear Hilbert-tensor operator norm.

Below the threshold, let

\[
\Delta_t=\sqrt{(1-t^2)(1-9t^2)},\qquad
\eta_t=\frac{4t}{1+3t^2+\Delta_t}.
\]

All squared singular values are

\[
\lambda_n=\lambda_0\eta_t^n,\qquad
\lambda_0=\frac{\sqrt2}
 {\sqrt{1-t^2}\sqrt{1+3t^2+\Delta_t}}.
\]

This gives exact optimal compression in a squeezed oscillator basis.
A physical-energy cutoff requires a separate estimate because that basis
differs from the original number basis. The required generating trace is

\[
M_t(z)=\operatorname{Tr}(z^N B_rB_r^*)
=\frac1{\sqrt{(1-t^2)((1-2tz)^2-t^2)}},
\qquad z<\frac{1-t}{2t}.
\]

For \(P_L=\mathbf1_{N\le L}\), the omitted Gram contribution obeys

\[
0\preceq R_L=B_r^*(1-P_L)B_r,
\qquad \operatorname{Tr}R_L\le z^{-L-1}M_t(z),\quad z>1.
\]

Crossing permutes the four coefficient legs and is an isometry of their
Hilbert norm. Its residual after internal truncation is at most twice
this bound. There is no assumption that reshuffling is an operator-norm
isometry. Full details are in [bounded-sewing.md](../work/bounded-sewing.md).

## The global tree condition and physical finite bond

An individual cubic Hilbert norm does not control a whole sewn network.
For \(m\) external Gaussian legs with damping parameters \(0\le q_i<1\),
set

\[
W_m(\boldsymbol q)_{\boldsymbol n}
=\prod_iq_i^{n_i/2}\,\mathbb E\!\left[\prod_i h_{n_i}\right].
\]

Its Bargmann matrix is \(A=rr^{\mathsf T}-\operatorname{diag}(q_i)\),
\(r_i=\sqrt{q_i}\). The exact condition is

\[
\boxed{\|W_m\|<\infty
\quad\Longleftrightarrow\quad
\sum_i\frac{q_i}{1+q_i}<1.}
\]

For equal \(q\),

\[
\|W_m(q)\|^2
=\frac1{(1-q^2)^{(m-1)/2}\sqrt{1-(m-1)^2q^2}},
\qquad q<\frac1{m-1}.
\]

Correctly compensated tree contractions all give this same tensor.
If each internal degree is restricted to \(k\le L\), an omitted term
must have total external degree at least \(2(L+1)\). Positivity of all
Hermite coefficients then gives, for \(q<q'<1/(m-1)\),

\[
\|W_m(q)-W_{T,L}(q)\|^2,
\quad \|W_{T,L}(q)-W_{T',L}(q)\|^2
\ \le\left(\frac q{q'}\right)^{2(L+1)}\|W_m(q')\|^2.
\]

There is no extra number-of-edges factor: both truncated coefficients lie
between zero and the same full coefficient. Loops are not covered by
this argument. A cut of \(p\) versus \(m-p\) legs has one entangled
collective oscillator; its exact geometric Schmidt spectrum and the
resulting many-copy relative-error rank are also computed in
[gaussian-tree.md](../work/gaussian-tree.md).

For the full ordinary free scalar on the unit \(S^2\), the mode energies
are \(\omega_\ell=\ell+1/2\), with multiplicity \(2\ell+1\), and
\(D=\sum\omega_\ell N_{\ell m}\). The mode multiplication map

\[
\mathcal B_\tau(f\otimes g)=(e^{-\tau D}f)(e^{-\tau D}g)
\]

is bounded exactly for \(\tau\ge\log3\); it is Hilbert–Schmidt when the
inequality is strict. More generally the \(m\)-leg Hilbert tensor exists
exactly for \(\tau>\log(m-1)\), for \(m\ge3\). Thus
\(\log2<\tau\le\log3\) makes each cubic vertex Hilbert while its
corrected four-leg sewing is not a Hilbert tensor.

For the pair map, the product of one-mode weighted traces converges when

\[
0<\beta<2\log\frac{e^\tau-1}{2}.
\]

At the entirely explicit choice
\(\tau=\log4\), \(\beta=2\log(4/3)\), geometric sums and rational
inequalities prove

\[
\mathcal M_{\tau,\beta}
:=\|e^{\beta D/2}\mathcal B_\tau\|_{\mathrm{HS}}^2<7.
\]

Hence, with \(\Pi_L=\mathbf1_{D\le L}\),

\[
\operatorname{Tr}\bigl[\mathcal B_\tau^*(1-\Pi_L)\mathcal B_\tau\bigr]
<7(3/4)^{2L},
\]

and the four-leg crossing residual is less than \(14(3/4)^{2L}\).
The corresponding tree theorem has squared error
\(e^{-4(\tau-\tau')L}\mathcal Z_m(\tau')\) for
\(\log(m-1)<\tau'<\tau\).

Each retained internal wire has dimension at most the physical state
count \(D_{3d}(L)\), whose previously derived asymptotic is
\(\log D_{3d}(L)\sim3(\zeta(3)/2)^{1/3}L^{2/3}\). At fixed damping
margin, the achieved finite-bond approximation therefore has

\[
\boxed{\log R_\varepsilon
=O\!\left((\log(1/\varepsilon))^{2/3}\right).}
\]

This is an upper bound for an explicit Gaussian-mode factorization,
not an optimal tensor-rank theorem. It uses the actual three-dimensional
state count; the original paper's chiral square-root entropy is not
substituted here.

## A primary detector from four-point derivatives

Use normalized, vacuum-subtracted identical-pair states

\[
\Psi_\delta(x,y)
=(2|y|)^{2\delta}O_\delta(x+y)O_\delta(x-y)\Omega-\Omega.
\]

The midpoint is \(x\), the half-separation is \(y\), and both insertions
are distinct and strictly inside the radial ball. Normalization cancels
the explicit external-dimension term in the scalar special conformal
Ward action. It gives

\[
\mathcal P_\mu=\partial_{x_\mu},\qquad
\mathcal D=x\cdot\partial_x+y\cdot\partial_y,
\]

\[
\mathcal K_\mu=A_{\mu\nu}\partial_{x_\nu}
                 +B_{\mu\nu}\partial_{y_\nu},
\]

with
\(A_{\mu\nu}=2x_\mu x_\nu+2y_\mu y_\nu-(x^2+y^2)\delta_{\mu\nu}\)
and
\(B_{\mu\nu}=2x_\mu y_\nu+2y_\mu x_\nu-2(x\cdot y)\delta_{\mu\nu}\).

The physical operator and parameter differential operator compose in
opposite orders. Therefore

\[
Q=\sum_\mu P_\mu K_\mu=\sum_\mu K_\mu^\dagger K_\mu
\quad\longleftrightarrow\quad
\mathcal Q=\sum_\mu\mathcal K_\mu\partial_{x_\mu}.
\]

Swapping the differential factors would add \(6\mathcal D\). The joint
observables \(D,Q,J^2\) commute; \(Q\ge0\), and \(Q=0\) is exactly the
primary condition. A spin-two primary is their joint atom at
\((\Delta_*,0,6)\).

The first probe basis \(p=(1,D,Q,J^2)\) has Gram entries using only
four-point derivatives through total order four. Keeping spin as its own
variable avoids the eighth derivative order required by the first basis
using \(Q+(J^2-6)^2\).

A single \(Q\) action at the antipodal midpoint \(x=0\) is

\[
\mathcal Q_0=2(y\cdot\partial_x)^2-|y|^2\Delta_x.
\]

For \(Q^2\), however, the full off-slice operator must be composed before
restriction. Equivalently apply \(\mathcal Q_0\) once in each of the
independent bra and ket midpoints. Derivatives of the off-slice
coefficients cannot be discarded.

At the ordinary free configuration \(r=1/2\), identical bra and ket
directions, the exact first-level Gram is positive definite. Its
\(Q^2\) entry is \(262272128/11390625\). Iterating the frozen slice
operator instead gives \(39772928/11390625\), making the smaller
\((1,D,Q)\) Gram determinant negative. This is an explicit false-exclusion
regression, not only a formal warning about differentiation.

For the same exact unprojected pair state, normalized by its total mass
\(K=544/225\), the atom hierarchy at energy \(7/2\) gives:

| Probe basis | Target | Exact normalized upper bound |
|---|---|---:|
| \((1,D)\) | Energy \(7/2\) | \(205568/1369809\) |
| \((1,D,Q)\) | Primary at \(7/2\) | \(1037375488/10297043811\) |
| \((1,D,Q,J^2)\) | Spin-two primary at \(7/2\) | \(218989987840/2352211192241\) |

Each extra condition selects a smaller subset of the energy measure.
For the actual stress atom, the unnormalized bound is
\(372282979328/979845153705>1/4\), retaining its known positive mass.
The exact matrix and derivation appear in
[primary-jet.md](../work/primary-jet.md).

That note also specifies a finite crossing relaxation: take a finite
set of separated coordinate configurations, their label permutations,
and the explicit conformal maps needed for the chosen radial frames;
retain raw four-point jets through a fixed order; impose permutation
crossing, differentiated finite conformal covariance, Ward identities,
and radial Gram positivity. All moment entries are affine in those jets.
The mixed atom condition is

\[
H-(v_*\otimes I)W(v_*\otimes I)^\dagger\succeq0,
\qquad W\succeq0,\qquad v_*=(1,\Delta_*,0,6)^{\mathsf T}.
\]

Every actual CFT with the fixed external data gives a feasible point.
Feasible finite jets need not extend to a CFT, and the optimization need
not be bounded. Local Ward identities at isolated points do not replace
the finite conformal covariance relations between frames. Defining this
relaxation does not itself truncate an OPE or require an OPE tail.
Approximating its entries does require error control.

## An actual mixed local preparation and its tail completion

The Gaussian multiplication algebra alone is not the full spacetime OPE.
The local bridge can nevertheless be constructed explicitly for the free
field. Choose real spherical mode functions satisfying
\(\sum_m e_{\ell m}(n)e_{\ell m}(n')=P_\ell(n\cdot n')\), and let

\[
f_r(n)=\sum_{\ell,m}r^\ell e_{\ell m}(n)X_{\ell m},
\qquad c_r=\langle f_r(n),f_r(-n)\rangle=\frac1{1+r^2}.
\]

Under the Fock-to-Gaussian identification, creation products are Gaussian
Wick products. The actual physical pair states become

\[
\Psi_\phi=2r:f_r(n)f_r(-n):,
\]

\[
\Psi_\epsilon=2r^2:f_r(n)^2f_r(-n)^2:
                 +4r:f_r(n)f_r(-n):,
\qquad \epsilon=:\phi^2:/\sqrt2.
\]

The Gaussian contraction \(c_r\) differs from the physical flat-space
contraction \(1/(2r)\). Accounting for this difference is essential in
the \(\epsilon\) preparation.

Let \(R=e^\tau r<1\),
\(g_{\phi,\pm}=e^{\tau/2}f_R(\pm n)\), and
\(g_{\epsilon,\pm}=e^\tau:f_R(\pm n)^2:/\sqrt2\). Put
\(F_a=g_{a,+}\otimes g_{a,-}\). The correct inputs are

\[
U_\phi=2rF_\phi,\qquad
U_\epsilon=4r^2F_\epsilon+4r(1-2rc_r)F_\phi,
\]

and both actual pair states satisfy
\(\Psi_a=P_{\Omega^\perp}\mathcal B_\tau U_a\).
A compatible \(\tau>\log3\) exists when \(r<1/3\). This does not
extend the sewing-derived tail bound to the preceding \(r=1/2\) Ward
matrix.

At \(\tau=\log4,r=1/8\), the exact input Gram is

\[
R_U=\begin{pmatrix}
16/9&1568/585\\
1568/585&256/81+153664/38025
\end{pmatrix},\qquad \det R_U=4096/729>0.
\]

For the matrix-valued joint spectral measure of the actual two pair
states, the weighted trace estimate implies

\[
\int e^{\beta E}\,dM(E,q,j)\preceq\mathcal M_{\tau,\beta}R_U
\prec7R_U,\qquad \beta=2\log(4/3).
\]

In a unitary three-dimensional bosonic conformal module,
\(J^2\le(1+D)^2\) and \(Q\le3(1+D)^2\). Thus
\(\sum_i p_i^2\le12(1+D)^4\). Combining this polynomial bound with the
exponential moment gives the mixed \(8\times8\) estimate

\[
\boxed{0\preceq H-H_L\preceq
84(L+1)^4(3/4)^{2L}(I_4\otimes R_U),\qquad L\ge6.}
\]

Define the right-hand positive completion

\[
\overline H_L=H_L+84(L+1)^4(3/4)^{2L}(I_4\otimes R_U).
\]

Then the safe finite-cutoff atom constraint is

\[
\boxed{\overline H_L-(v_*\otimes I_2)W(v_*\otimes I_2)^\dagger\succeq0.}
\]

Its validity follows from \(H\preceq\overline H_L\) and the exact atom
inequality. Substituting \(H_L\) alone would give the wrong direction of
protection. The full proof and the scalar-column version are in
[radial-tail-completion.md](../work/radial-tail-completion.md).

## Initial calibration retained

The first stage's results remain useful controls. The exact mixed Wick
Gram has the form
\(\bigl(\begin{smallmatrix}A&2A\\2A&4A+B\end{smallmatrix}\bigr)\),
with positive two- and four-particle kernels \(A,B\). A vanishing
bilinear species direction does not imply a zero vector in the full
pair-state space. The low-energy primary/descendant splits are:

| Probe sector | Energy, spin | Total residue | Scalar descendant | Spin-two primary |
|---|---|---:|---:|---:|
| Ordinary free, two particles | \(3,2\) | \(64/3\) | \(16/3\) | \(16\) |
| Ordinary free, four particles | \(4,2\) | \(1280/3\) | \(256/3\) | \(1024/3\) |
| Generalized free, \(\Delta_\phi=3/4\) | \(7/2,2\) | \(80\) | \(64/5\) | \(336/5\) |

These are residues in the specified radial/Legendre convention. The
ordinary even pair sector has no spin-two primary in \((3,4)\); the
full free theory does have an odd primary at \(7/2\). The generalized-free
case is a positive atom control, not a substitute for the Ising candidate
class with a local stress tensor.

The initial degree-eight rational certificate bounds a known normalized
free **energy** atom at \(7/2\) by \(8.17538\times10^{-8}\). It uses a
different, spin-projected prepared-state measure from the new four-jet
example, so their numerical bounds are not a common-level comparison.
The source audit also retains the inverse-pairing norm lower bound
\(\binom{2N}{N}\) and the distinction between chiral and 3D state counting.

## Verification and next mathematical target

[verify_sewing.py](../script/verify_sewing.py) checks the exact Mehler
identities, anisotropic determinant, cut spectrum, full-field rational
trace constant, mixed preparation Gram, and tail constants.
[verify_ward.py](../script/verify_ward.py) independently differentiates the
bra and ket midpoints, checks full off-slice composition, verifies every
entry and principal minor of the displayed first-level Gram, and records
the incorrect-slice negative determinant. It also checks the ordinary
and generalized-free first \(Q\) moments and all stated atom bounds.
All new checks use exact SymPy and rational arithmetic. Their recorded
outputs are [sewing-verification.json](sewing-verification.json) and
[ward-verification.json](ward-verification.json).

The next concrete target is to instantiate the stated finite mixed
crossing relaxation with a fixed list of radial configurations and their
crossed frames, then determine whether its atom objective is bounded.
It should first retain the ordinary-free stress atom and the
corresponding generalized-free positive control at their own external
dimensions. Any estimated moment entries need certified upper
completions. A useful Ising result would then require maximizing over
unknown interacting jets, rather than inserting known free moments.

The Gaussian weighted trace is a sufficient model input, not an assumed
property of the interacting theory. A direct certified enclosure of its
finite jets could supply an alternative. No lattice scaling limit,
non-Gaussianity theorem, or Ising rigidity result has been established by
this attempt.

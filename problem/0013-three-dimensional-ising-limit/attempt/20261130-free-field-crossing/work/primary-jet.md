# Primary-resolving moments from finite crossing jets

## Result and scope

The abstract atom constraint can be made into a finite four-point-jet
constraint without a conformal-block decomposition or an ideal spectral
projector. The useful variables are the commuting observables
\((D,Q,J^2)\), where \(Q=\sum_\mu K_\mu^\dagger K_\mu\). Their joint atom
at \((\Delta_*,0,6)\) is exactly a spin-two primary atom in three
dimensions.

The first polynomial basis \((1,D,Q,J^2)\) requires derivatives of the
four-point function only through total order four. Folding spin selection
into \(A_2=Q+(J^2-6)^2\) would make the first basis \((1,D,A_2)\) require
order eight. Keeping the spin variable separate gives the same target
without that derivative-order penalty.

The derivation below also identifies an implementation error that would
falsely exclude the actual free scalar: restricting the Ward operator to
antipodal configurations before composing it produces a negative Gram
determinant. A full off-slice calculation fixes that problem. These are
concrete finite constraints and exact free-field checks, not a certified
bound over an interacting Ising crossing feasible set.

## Normalized bilocal and its generator action

Let \(O_\delta\) be a real scalar primary with unit two-point coefficient.
For two distinct points inside the unit ball, write their midpoint and
half-separation as \(x\) and \(y\), and define

\[
 \Psi_\delta(x,y)
 =(2|y|)^{2\delta}O_\delta(x+y)O_\delta(x-y)\Omega-\Omega.
\]

The subtraction removes the vacuum component exactly. Radial adjoints
obey \(P_\mu^\dagger=K_\mu\).

All retained polynomial probes are taken in separated interior
preparation neighborhoods where their finite generator norms exist. The
finite-coordinate inversion formula below also requires the bra insertion
points \(u\pm v\ne0\). An insertion at the origin is handled instead in
an infinity chart or by a justified chart limit; it is not substituted
into the displayed finite inversion formula.

Standard scalar Ward identities give

\[
 P_\mu\Psi=\mathcal P_\mu\Psi,
 \quad D\Psi=\mathcal D\Psi,
 \quad K_\mu\Psi=\mathcal K_\mu\Psi,
\]

where repeated indices are summed and

\[
 \mathcal P_\mu=\partial_{x_\mu},\qquad
 \mathcal D=x\cdot\partial_x+y\cdot\partial_y,
\]

\[
 \mathcal K_\mu=A_{\mu\nu}\partial_{x_\nu}
                  +B_{\mu\nu}\partial_{y_\nu},
\]

\[
 A_{\mu\nu}=2x_\mu x_\nu+2y_\mu y_\nu-(x^2+y^2)\delta_{\mu\nu},
\]

\[
 B_{\mu\nu}=2x_\mu y_\nu+2y_\mu x_\nu
                  -2(x\cdot y)\delta_{\mu\nu}.
\]

In particular, these normalized equal-pair generator coefficients do
not depend on \(\delta\). Before normalization, the special conformal
operator has a multiplication term \(4\delta x_\mu\). Conjugating by
\((2|y|)^{2\delta}\) cancels precisely that term. This cancellation
works separately for each identical pair, so the same operators act on
the \(\sigma\sigma\) and \(\epsilon\epsilon\) pair columns at fixed
external dimensions.

For rotation, set

\[
 \mathcal M_{\mu\nu}
 =x_\mu\partial_{x_\nu}-x_\nu\partial_{x_\mu}
  +y_\mu\partial_{y_\nu}-y_\nu\partial_{y_\mu},
 \qquad
 \mathcal J^2=-\sum_{\mu<\nu}\mathcal M_{\mu\nu}^2.
\]

This convention gives eigenvalue \(j(j+1)\) on spin \(j\).

## Operator order and the exact primary penalty

These differential operators act on a parameterized family of vectors.
Their multiplication order is reversed:

\[
 GH\Psi=\mathcal D_H\mathcal D_G\Psi.
\]

Indeed the physical operator \(G\) acts on the state, not on the scalar
parameter coefficients in \(\mathcal D_H\). Consequently

\[
 Q=\sum_\mu P_\mu K_\mu
 \quad\longleftrightarrow\quad
 \boxed{\mathcal Q
 =\sum_\mu\mathcal K_\mu\partial_{x_\mu}
 =A_{\mu\nu}\partial_{x_\mu}\partial_{x_\nu}
  +B_{\mu\nu}\partial_{x_\mu}\partial_{y_\nu}.}
\]

Reversing these two differential factors instead would add
\(2d\mathcal D=6\mathcal D\). This is not a harmless convention change.

On the antipodal slice \(x=0\), a *single* action reduces to

\[
 \boxed{Q\Psi(0,y)
 =\left[2(y\cdot\partial_x)^2-|y|^2\Delta_x\right]
       \Psi(x,y)\big|_{x=0}.}\tag{1}
\]

The midpoint derivatives in (1) cannot be recovered by merely
differentiating a kernel restricted to the antipodal slice. More
importantly, \(Q^2\) requires composing the full \(\mathcal Q\) before
setting \(x=0\). Derivatives of \(A\) and \(B\) then contribute. An
equally valid and often simpler calculation is

\[
 \langle\Psi_i,Q^2\Psi_j\rangle
 =\langle Q\Psi_i,Q\Psi_j\rangle:
\]

apply (1) once in the bra midpoint and once in the independent ket
midpoint. There is no premature restriction in that procedure.

The observables \(D,Q,J^2\) commute and are self-adjoint on the conformal
spectral decomposition. Positivity of \(Q\) follows from its sum-of-norms
definition. Therefore \(Q=0\) means every \(K_\mu\) annihilates the
state. Together with \(J^2=6\), this is exactly the spin-two primary
condition. This statement is representation-theoretic and does not
assume an Ising spectral gap.

## An exact free and generalized-free first moment

For a generalized free scalar of dimension \(\delta\), the one-particle
radial kernel is

\[
 W_\delta(u,v)
 =(1-2u\cdot v+|u|^2|v|^2)^{-\delta}.
\]

For a bra pair centered at zero with half-separation \(u\), and a ket
pair with midpoint \(x\) and half-separation \(y\), Wick's rule gives

\[
 K(x;u,y)=(2|u|)^{2\delta}(2|y|)^{2\delta}
 \left[W_\delta(u,x+y)W_\delta(-u,x-y)
       +W_\delta(u,x-y)W_\delta(-u,x+y)\right].
\]

Put \(q=|u||y|\), \(c=u\cdot y/q\), and
\(a_\pm=1+q^2\pm2qc\). Applying (1) gives the closed formula

\[
 \boxed{K_Q(q,c)
 =(4q)^{2\delta}4\delta q^2
 \sum_{\pm}\frac{4(q\pm c)^2-a_\pm}{a_\pm^{2\delta+2}}.}\tag{2}
\]

For example, in one Wick term let
\(a=1-2u\cdot y+|u|^2|y|^2\) and
\(b=|u|^2y-u\). Its two denominators multiply to
\((a+|u|^2x^2)^2-4(b\cdot x)^2\). The midpoint Hessian of the term is

\[
 a^{-2\delta}
 \left(-\frac{4\delta|u|^2}{a}I
       +\frac{8\delta}{a^2}bb^{\mathsf T}\right).
\]

Contracting this with \(2yy^{\mathsf T}-|y|^2I\) proves (2), including
its normalization.

At the first spin-two energy \(E=2\delta+2\), the \(P_2(c)\)
coefficient in \(K_Q\) is

\[
 4^{2\delta}\frac{64\delta}{3}.
\]

It equals the scalar-descendant residue
\(4^{2\delta}16\delta/[3(2\delta+1)]\) times its \(Q\)-eigenvalue
\(4(2\delta+1)\). The actual spin-two primary contributes zero to
this moment. At \(\delta=1/2\), the coefficient is \(128/3\); at
\(\delta=3/4\), it is \(128\). Thus the differential detector agrees
with the independent Fock decomposition, including the positive-control
primary at dimension \(7/2\).

## A four-jet Gram matrix and a false-exclusion regression

Take the ordinary free scalar, one fixed antipodal configuration
\(r=1/2\), and identical directions for bra and ket. Thus \(q=1/4\),
\(c=1\), and \(K=4q(a_-^{-1}+a_+^{-1})\). At the slice,

\[
 \mathcal D\longleftrightarrow q\partial_q,
 \qquad
 \mathcal J^2\longleftrightarrow
 \mathcal L_c=2c\partial_c-(1-c^2)\partial_c^2.
\]

These restricted expressions are safe for \(D,J^2\), which preserve
the slice. In particular,
\((\mathcal L_c^2f)(1)=4f'(1)+8f''(1)\).

For the probe basis \((\Psi,D\Psi,Q\Psi,J^2\Psi)\), exact derivatives
give

\[
 H=\begin{pmatrix}
 \frac{544}{225}&\frac{11296}{3375}&\frac{22592}{16875}&\frac{139264}{50625}\\
 \frac{11296}{3375}&\frac{110432}{16875}&\frac{1385536}{253125}&\frac{7626752}{759375}\\
 \frac{22592}{16875}&\frac{1385536}{253125}&\frac{262272128}{11390625}&\frac{35946496}{2278125}\\
 \frac{139264}{50625}&\frac{7626752}{759375}&\frac{35946496}{2278125}&\frac{330612736}{11390625}
 \end{pmatrix}.\tag{3}
\]

Its leading principal minors are strictly positive. The full determinant
is

\[
 \det H=
 \frac{108728139032841875881984}{295578376007080078125}>0.
\]

The \(Q^2\) entry in (3) was obtained by two independent calculations:
one midpoint Hessian on each side of the Wick kernel, and full
off-slice composition of \(\mathcal Q\). Both give
\(262272128/11390625\).

In contrast, iterating the *frozen* operator
\(2(y\cdot\partial_x)^2-|y|^2\Delta_x\) on the ket gives
\(39772928/11390625\). In the smaller basis \((1,D,Q)\), that
incorrect substitution changes the determinant from

\[
 \frac{9246019837493248}{129746337890625}>0
 \quad\text{to}\quad
 -\frac{2463091342180352}{129746337890625}<0.
\]

This is a genuine implementation test: a hierarchy that makes that
restriction error would falsely reject a valid free CFT.

## Exact low-order primary-atom bounds

For the first basis, the evaluation vector at a spin-two primary is

\[
 v_*=(1,\Delta_*,0,6)^{\mathsf T}.
\]

Every actual primary atom of prepared-state mass \(w\) satisfies
\(H-wv_*v_*^{\mathsf T}\succeq0\). Using (3) at
\(\Delta_*=7/2\) gives the exact bound

\[
 w\le\frac{23826110676992}{105849503650845}.
\]

After normalizing the whole pair-state measure by \(K=544/225\), this is

\[
 \frac wK\le\frac{218989987840}{2352211192241}.
\]

For the same unprojected pair-state measure, retaining the primary and
spin data gives the following exact improvement at \(\Delta_*=7/2\):

| Probe basis | Target conditions | Bound divided by \(K\) |
|---|---|---:|
| \((1,D)\) | Energy \(7/2\) | \(205568/1369809\) |
| \((1,D,Q)\) | Energy \(7/2\), primary | \(1037375488/10297043811\) |
| \((1,D,Q,J^2)\) | Energy \(7/2\), spin-two primary | \(218989987840/2352211192241\) |

The last two feasible atom masses are subsets of the first one. The
comparison illustrates the gain from the extra spectral coordinates;
it does not equate energy mass with primary mass.

For the existing stress atom \((3,0,6)\), the same first-level bound is
\(372282979328/979845153705\), above the actual prepared-state mass
\(16q^3=1/4\). Hence the detector retains that nonzero primary. The
finite bound at the absent target remains positive, as expected.

These bounds use known free-field jets. They show that the joint atom
matrix is operational at finite derivative order; they do not optimize
over unknown crossing data. Nor should they be compared as equal-degree
objects to the earlier degree-eight **energy-only, spin-projected**
certificate, which uses a different prepared-state measure.

## Explicit finite crossing-jet feasible set

Here is a precise finite outer relaxation to which the same atom variable
can be added. All external dimensions are fixed parameters.

Choose finitely many normalized identical-pair preparations with both
insertions strictly inside the unit ball. For every pair of such
preparations, form the corresponding separated four-point configuration.
Include its finite permutation orbit, carrying the external field labels
with the points. Introduce raw coordinate Taylor coefficients

\[
 j_{\pi,\alpha}
 =\partial^\alpha F_{a_{\pi(1)}a_{\pi(2)}a_{\pi(3)}a_{\pi(4)}}
   (X_{\pi(1)},\ldots,X_{\pi(4)}),
 \qquad |\alpha|\le L.
\]

For bosonic scalar fields, permutation crossing is linear in these
variables: the derivative labels are permuted with their point labels.
Using raw full correlators makes the crossing relation a permutation
matrix. If reduced correlators are used instead, the known external
prefactor and the full coordinate chain rule must be included.

To compare different OPE pairings in their own radial frames, also include
the finitely many explicit conformal maps used to put those pairings in
the selected frames. Their finite covariance identities, including the
external conformal factors, are differentiated through order \(L\).
They give further known linear maps between the jet arrays. Local Ward
equations at isolated configurations must not be mistaken for these
finite-separation identities. It is enough to retain a chosen finite
list of such maps and their endpoint configurations; closure under an
infinite group is not required. This is the raw-coordinate version of
retaining the exact prefactor in ordinary reduced-correlator crossing.

Impose the conformal Ward identities and their derivatives through the
orders supported by the finite jet:

\[
 \sum_i\partial_{X_i^\mu}F=0,
 \qquad
 \sum_i(X_i\cdot\partial_{X_i}+\Delta_i)F=0,
\]

\[
 \sum_i(X_i^\mu\partial_{X_i^\nu}
       -X_i^\nu\partial_{X_i^\mu})F=0,
\]

\[
 \sum_i\left(2X_i^\mu X_i\cdot\partial_{X_i}
       -X_i^2\partial_{X_i^\mu}+2\Delta_iX_i^\mu\right)F=0.
\]

At fixed configurations and dimensions these are linear constraints.
For first-order Ward operators, derivatives of those equations only
through order \(L-1\) are used. Two-point normalization and the vacuum
subtraction supply known affine terms.

The radial Gram kernel itself is a known scalar multiple of one raw
correlator. With bra midpoint/half-separation \((u,v)\), ket
\((x,y)\), and inversion \(\iota(z)=z/|z|^2\), it is

\[
 \begin{split}
 K_{ab}(u,v;x,y)={}&
 (2|v|)^{2\Delta_a}(2|y|)^{2\Delta_b}
 |u+v|^{-2\Delta_a}|u-v|^{-2\Delta_a}\\
 &\times F_{aabb}\bigl(\iota(u+v),\iota(u-v),x+y,x-y\bigr)-1.
 \end{split}
\]

Use this formula, the Ward operators above, and the ordinary chain rule
to construct each desired Gram/moment entry as an affine linear
functional of the finite jet. Impose Gram positivity for all retained
probes. Additional support localizers for \(D\ge0,Q\ge0,J^2\ge0\)
can be included whenever the retained degree permits them.

For the mixed first-level atom at one fixed preparation, add

\[
 H_1-(v_*\otimes I)W(v_*\otimes I)^\dagger\succeq0,
 \qquad W\succeq0,
 \quad v_*=(1,\Delta_*,0,6)^{\mathsf T},
\]

and maximize a selected diagonal of \(W\). This is a concrete SDP:
its variables are finite coordinate jets and a finite PSD atom matrix;
all entries and constraints are explicitly specified linear forms. The
four-jet choice suffices for the displayed first basis. Every actual
unitary CFT with the specified external data maps to a feasible point.

The finite system need not be bounded or strong enough to exclude any
candidate, and feasible jets need not extend to full CFT correlators.
No claim of finite completeness is made. If experimental or computed
jets are supplied with certified intervals, those intervals can be
imposed directly. Otherwise the optimization must range over all unknown
jets satisfying the stated constraints; known free-field values must not
be substituted as assumptions for an interacting candidate.

This finite construction does not truncate an OPE, so it does not require
an OPE tail merely to define the constraints. A subsequent approximation
of its entries or a block expansion would require its own error control.

## Source and verification

The conformal generator, radial adjoint, and Ward conventions are standard;
see David Simmons-Duffin, *TASI Lectures on the Conformal Bootstrap*,
[arXiv:1602.07982](https://arxiv.org/abs/1602.07982). The normalized
midpoint formulas, the closed \(Q\) kernel, the exact matrices, and the
frozen-slice countercheck are derived here. They use the Wick model and
moment principle already defined in this attempt.

The independent symbolic check is
[verify_ward.py](../script/verify_ward.py). It computes the
two-sided midpoint derivatives directly and verifies the full composition,
exact determinants, low-energy coefficients, and atom bounds with SymPy
rational arithmetic. Its stdout is JSON, and `--output` saves the same
result to a supplied path. The
script is a reproducibility aid; the identities and their scope are
specified above.

The checked rational output is
[ward-verification.json](../output/ward-verification.json). When its moment
entries are approximated by an energy cutoff, the free mixed preparation
has the explicit positive completion in
[radial-tail-completion.md](radial-tail-completion.md).

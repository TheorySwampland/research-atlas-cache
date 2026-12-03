# Bosonic commutator crossing with exact energy shifts

## Result

The free bosonic oscillator algebra supplies a central identity with the same *two crossed cuts* as the source tensor paper. It is more faithful to that construction than the native even/odd mixed-correlator grouping. Its finite energy version has exact intermediate bounds E+h and E-h, without an OPE tail, provided that the full creation/annihilation operators are used before the external energy space is compressed.

The construction is a free-field benchmark. It uses oscillator operators, not local interacting-CFT fields, and does not supply an Ising exclusion or the tensor paper's asymptotic Euclidean-price theorem.

## Fixed particle sector

Let \(V\) be an \(m\)-dimensional real orthonormal mode space,
\(H_k=\operatorname{Sym}^k V\), and

\[
 D_k=\dim H_k=\binom{m+k-1}{k},\qquad D_0=1.
\]

Take \(k\ge1\) and use bosonic operators with
\([a_\alpha,a_\gamma^*]=\delta_{\alpha\gamma}I\). Define

\[
 B_+:V\otimes H_k\to H_{k+1},\quad
 B_+(e_\alpha\otimes\psi)=a_\alpha^*\psi,
\]
\[
 B_-:V\otimes H_k\to H_{k-1},\quad
 B_-(e_\alpha\otimes\psi)=a_\alpha\psi.
\]

Their positive Grams are \(G_+=B_+^*B_+\) and \(G_-=B_-^*B_-\).
Use paired indices \((\alpha,\beta),(\gamma,\delta)\), where
\(\beta,\delta\) label \(H_k\):

\[
 (G_+)_{\alpha\beta,\gamma\delta}
 =\langle\beta|a_\alpha a_\gamma^*|\delta\rangle,
\quad
 (G_-)_{\alpha\beta,\gamma\delta}
 =\langle\beta|a_\alpha^*a_\gamma|\delta\rangle.
\]

Let \(\Gamma\) transpose the mode indices only:

\[
 (\Gamma M)_{\alpha\beta,\gamma\delta}
 =M_{\gamma\beta,\alpha\delta}.
\]

The canonical commutator gives the exact central tensor identity

\[
 \boxed{I_{V\otimes H_k}=G_+-\Gamma(G_-).}
\tag{1}
\]

The first term factors through H_(k+1) in the cut (alpha,beta)|(gamma,delta); the second factors through H_(k-1) in the cut (gamma,beta)|(alpha,delta). Both cuts separate the two endpoints of each central identity wire. This is the cut pattern of the source paper. By contrast, the native sigma-sigma|epsilon-epsilon mixed block places the endpoints of each identity wire together; its central tensor has native rank one.

## Exact rank and norm

On the target spaces,

\[
 B_+B_+^*=\sum_\alpha a_\alpha^*a_\alpha=(k+1)I_{H_{k+1}},
\]
\[
 B_-B_-^*=\sum_\alpha a_\alpha a_\alpha^*=(m+k-1)I_{H_{k-1}}.
\]

Thus, writing P_sym for the orthogonal projection from V tensor H_k onto its fully symmetric (k+1)-particle summand,

\[
 G_+=(k+1)P_{\rm sym},\qquad
 \operatorname{rank}G_+=D_{k+1},\quad \|G_+\|=k+1,
\tag{2}
\]
\[
 \operatorname{rank}G_-=D_{k-1},\quad \|G_-\|=m+k-1.
\tag{3}
\]

Partial transpose changes the spectrum to

\[
 \Gamma(G_-)=(k+1)P_{\rm sym}-I:
 \quad k\ [D_{k+1}],\quad -1\ [mD_k-D_{k+1}].
\tag{4}
\]

In particular it typically takes a low-rank positive matrix to a full-rank indefinite one. Ordinary matrix rank subadditivity cannot compare the two native factorization ranks with mD_k. At m=4,k=2, the central rank is 40, the creation rank is 20 and annihilation rank is 4, while Gamma(G_-) has full rank 40.

The norm-sensitive negative-spectrum witness is exact in this example:

\[
 \|[ -\Gamma(G_-)]_+\|_F^2
 =mD_k-D_{k+1}=\dim\ker G_+.
\tag{5}
\]

The cruder Frobenius budget is

\[
 \|G_-\|_F^2=(m+k-1)^2D_{k-1}
 =k^2D_{k+1}+mD_k-D_{k+1}.
\tag{6}
\]

Equation (3) exhibits the ultraviolet mode-count price in the annihilation map. The central metric is exactly orthonormal in this finite model; the price is therefore genuine operator norm growth, not a poorly conditioned basis choice.

## Exact energy shift

Now use the free scalar Fock space with Hamiltonian

\[
 H=\sum_\alpha\omega_\alpha a_\alpha^*a_\alpha.
\]

Select a finite shell \(V_h\) of \(m\) modes all having the same
one-particle energy \(h>0\). Let
\(W_E=\mathbf1_{H\le E}\mathcal H_{\rm Fock}\). The external tensor
space is \(V_h\otimes W_E\). Define \(B_+,B_-\) using the full
oscillator operators, restricted only in their input:

\[
 B_+:V_h\otimes W_E\longrightarrow W_{E+h},
 \qquad B_-:V_h\otimes W_E\longrightarrow W_{E-h}.
\tag{7}
\]

The second target is zero if E<h. These ranges are exact because a shell creation raises H by h and annihilation lowers it by h. The central identity remains

\[
 \boxed{I_{V_h\otimes W_E}=B_+^*B_+-\Gamma(B_-^*B_-),}
\tag{8}
\]

with no discarded intermediate state and hence no tail error. Inserting output projectors at E+h and E-h changes neither map.

Let N_h be the shell occupation operator and K=floor(E/h). On the full indicated target spaces,

\[
 B_+B_+^*=N_h|_{W_{E+h}},\qquad
 B_-B_-^*=(N_h+m)|_{W_{E-h}}.
\tag{9}
\]

For the first equality, a shell annihilation from W_(E+h) always lies in W_E; for the second, creation from W_(E-h) always lies in W_E. Therefore

\[
 \|B_+\|^2=K+1,
 \quad
 \|B_-\|^2=m+K-1\quad(E\ge h),
\tag{10}
\]

and B_-=0 for E<h. The equalities are attained by pure shell occupation states. With D(E)=dim W_E and D_perp_h(E) counting states with zero shell occupation,

\[
 \operatorname{rank}B_+=D(E+h)-D_{\perp h}(E+h),
\]
\[
 \operatorname{rank}B_-=D(E-h)\quad(E\ge h).
\tag{11}
\]

In particular the two crossed factorizations have rank at most D(E+h) and D(E-h), respectively. This is a concrete exact shifted-energy identity; the two ranks are still measured in different cuts.

## Placement of the projection

It is essential not to replace the oscillator operators by P_E a P_E before taking their commutator. A single oscillator compressed to occupation 0,...,K obeys

\[
 [P_KaP_K,P_Ka^*P_K]
 =I-(K+1)|K\rangle\langle K|.
\]

The boundary term destroys the central identity. Equations (7)–(9) avoid it by allowing the creation output space to extend to E+h. This is the simplest exact demonstration of why shifted intermediate cutoffs are needed.

## Free scalar shell and asymptotic limitation

For the ordinary conformal scalar in three dimensions, a mode shell with angular momentum ell has

\[
 h=\ell+\tfrac12,\qquad m=2\ell+1=2h.
\]

The full Fock state count used in the existing source audit satisfies

\[
 \log D(E)\sim3(\zeta(3)/2)^{1/3}E^{2/3}.
\]

Thus (8) gives an exact free-field control with the correct bosonic state counting. It does not reproduce the paper's chiral sqrt(E) counting or yield its Euclidean-price exponent. The external shell has only polynomial size in h, and no free oscillator commutator is being assumed for an interacting scalar.

## Damping and inverse pairing

For an orthonormal mode family with nonnegative weights \(w_\alpha\),
replace \(a_\alpha^{(*)}\) by \(w_\alpha a_\alpha^{(*)}\).
The central metric becomes \(\operatorname{diag}(w_\alpha^2)\otimes I\).
On a fixed \(k\)-particle sector, \(k\ge1\),

\[
 \|B_{+,w}\|^2\le(k+1)\sup_\alpha w_\alpha^2,
\]
\[
 \|B_{-,w}\|^2\le\sum_\alpha w_\alpha^2
 +(k-1)\sup_\alpha w_\alpha^2.
\tag{12}
\]

Square-summable weights control the annihilation norm as the mode
cutoff grows. Choosing \(w_\alpha=e^{-\tau\omega_\alpha}\) makes the
inverse central metric through mode energy \(H\) cost
\(e^{2\tau H}\) when that shell is present. Bounded sewing and
inverse-pairing control therefore remain a joint requirement in this
exact free model.

## A bounded fixed-chaos multiplication map

The CCR identity also identifies a useful damping repair for the
Gaussian mode multiplication map with a freely varying quadratic leg.
Let \(T\) be diagonal with nonnegative weights \(t_i\), and define
\[
B_T:\mathcal H_1\otimes\mathcal H_2
\longrightarrow\mathcal H_1\oplus\mathcal H_3,\qquad
B_T(e_i\otimes g)=t_i(a_i+a_i^\dagger)g .
\]
On the finite-particle core, split it into creation \(A\) and
contraction \(C\). Put
\[
a=\|T\|_{\rm op}^2,\qquad s=\operatorname{Tr}T^2,\qquad
t=\operatorname{Tr}T^4.
\]
The target-space products are
\[
AA^*=d\Gamma(T^2)|_{\mathcal H_3}\preceq3aI,\qquad
CC^*=sI+T^2|_{\mathcal H_1},
\]
\[
AC^*=\sum_i t_i^2(a_i^\dagger)^2,\qquad
\|AC^*\|^2=2t+4a^2.
\]
For the last equality, commute \(\sum_i t_i^2a_i^2\) past its adjoint
on one-particle space. The resulting operator is
\(2tI+4T^4\), whose norm is \(2t+4a^2\).

It follows that \(B_T\) extends to a bounded Hilbert-tensor operator
**if and only if \(T\) is Hilbert–Schmidt**. Sufficiency follows from
the displayed blocks. For necessity, take increasing finite mode
restrictions: the contraction block has squared norm at least the
partial sum of \(\sum_i t_i^2\).

A useful quantitative bound is
\[
\boxed{\|B_T\|^2\le
U(a,s,t):=\frac{s+4a+\sqrt{(s-2a)^2+8t+16a^2}}2.}       \tag{13}
\]
It is the largest eigenvalue of the scalar \(2\times2\) matrix
dominating the target blocks. At \(T=I_m\), the bound is exact:
\[
U(1,m,m)=\frac{m+4+\sqrt{m^2+4m+20}}2.
\]
This is the Gaussian fixture's largest squared singular value in
[mixed-identity-crossing.md](mixed-identity-crossing.md), and it
diverges as \(m+3+o(1)\) without damping.

For the ordinary three-dimensional free scalar, take \(T=r^{D_1}\)
on the one-particle mode space. Its energy spectrum is
\(\ell+1/2\) with multiplicity \(2\ell+1\), giving
\[
a=r,\qquad s=\frac{r(1+r^2)}{(1-r^2)^2},\qquad
t=\frac{r^2(1+r^4)}{(1-r^4)^2}.
\]
Thus the fixed-chaos map is bounded for every \(0<r<1\). At the
numerical parameter \(r_*=\sqrt2-1\),
\[
s=\frac1{\sqrt2},\qquad t=\frac3{16},
\]
\[
\boxed{\|B_T\|^2\le
-2+\frac{9\sqrt2}{4}+\frac12\sqrt{58-38\sqrt2}
<\frac94.}                                            \tag{14}
\]
The strict comparison is algebraic: after squaring positive sides,
it reduces to \(219>154\sqrt2\), and
\(219^2-2(154)^2=529>0\).

This is a **Gaussian mode-algebra** map. Its damping parameter has not
been identified with a separated-point local radial preparation:
a local field's annihilation coefficients differ from its creation
coherent coefficients. The explicit local obstruction and the
prepared-vector repair are in
[composite-sewing.md](composite-sewing.md). The old all-chaos Gaussian
threshold and this fixed-chaos criterion address different domains.

## Reproduction and next input

[verify_bosonic_crossing.py](../script/verify_bosonic_crossing.py)
checks the CCR tensor, both native ranks, partial-transpose spectrum,
weighted pairing, exact energy shifts and the finite-boundary term.
Its generated result is
[bosonic-crossing-verification.json](../output/bosonic-crossing-verification.json).
The additional fixed-chaos constants and Gaussian spectrum are checked
by [verify_crossing_realignment.py](../script/verify_crossing_realignment.py),
with output
[crossing-realignment-verification.json](../output/crossing-realignment-verification.json).

The original source and free state-count derivation are recorded in
[shifted-crossing-audit.md](shifted-crossing-audit.md) and
[reference.md](../reference.md). These calculations establish an exact
free-field model of the tensor identity, not a new classification result.

The composite continuation now resolves the first structural question.
[composite-crossing.md](composite-crossing.md) replaces the small mode
shell by an exponentially large energy-shell family, with an exact
two-cut identity. Its crossed exact rank retains the leading central
entropy and its norm cost is exponential in energy.
[composite-spectrum.md](composite-spectrum.md) supplies the full
fixed-degree spectrum and a robust approximation bound, while
[contraction-filter.md](contraction-filter.md) computes the cost of
signed central extraction. Variable-degree shells admit exponential
families of controlled small-eigenvalue deletions, but
[energy-shell-rank.md](energy-shell-rank.md) proves that their remaining
rank retains the full leading entropy with creation fixed. The next
route is the energy-preserving output reweighting constructed in
[crossing-deformation.md](crossing-deformation.md). For an interacting
CFT, neither the oscillator algebra nor these norm bounds can be assumed.

# Gaussian tree sewing with a global damping condition

## Result and scope

The all-leg damping obstruction can be repaired for the Gaussian polynomial
algebra, with a sharp condition on the **whole sewn tensor**. Correcting
the internal metric restores every tree association coefficientwise. A
global damping inequality then upgrades that algebraic identity to an
identity of Hilbert tensors, with an explicit internal-cutoff error that
is uniform over trees.

The ingredients are standard Hermite multiplication and finite-dimensional
Gaussian Fock calculus. The result below is an explicit benchmark derived
from them, not a new abstract Gaussian-state theorem. It concerns the
Gaussian polynomial algebra whose cubic coefficients are the scalar-power
three-point coefficients of the free scalar. It does not identify that
algebra with the complete spacetime OPE of a three-dimensional CFT.

## The exact global condition

Let \(h_n=\operatorname{He}_n/\sqrt{n!}\) be the normalized Hermite basis
of \(L^2(\gamma)\), with \(\gamma=N(0,1)\). For \(m\) external legs and
\(0\le q_i<1\), define the formal coefficient tensor

\[
 W_m(\boldsymbol q)_{n_1\ldots n_m}
 =\prod_{i=1}^m q_i^{n_i/2}
   \int\prod_{i=1}^m h_{n_i}(x)\,d\gamma(x).
 \tag{1}
\]

All coefficients are nonnegative: Wick pairings connect distinct
normal-ordered factors, and each admissible pairing has a positive
combinatorial multiplicity. They vanish unless the total degree is even.
The Bargmann generating function is

\[
 \sum_{\boldsymbol n}W_m(\boldsymbol q)_{\boldsymbol n}
       \prod_i\frac{z_i^{n_i}}{\sqrt{n_i!}}
 =\exp\!\left(\sum_{i<j}\sqrt{q_iq_j}\,z_iz_j\right)
 =\exp\!\left(\tfrac12z^{\mathsf T}Az\right),
 \quad A=rr^{\mathsf T}-\operatorname{diag}(q_i),\ r_i=\sqrt{q_i}.
 \tag{2}
\]

Orthogonally diagonalize the real symmetric matrix \(A\). The resulting
oscillator transformation is unitary on bosonic Fock space. Each
eigenvalue \(\lambda\) contributes the one-mode norm
\((1-\lambda^2)^{-1/2}\), which is finite exactly when
\(|\lambda|<1\). Therefore

\[
 \|W_m(\boldsymbol q)\|^2=\det(I-A^2)^{-1/2}
 \quad\text{if and only if}\quad -I<A<I.
 \tag{3}
\]

In the stated range \(q_i<1\),
\(I+A=\operatorname{diag}(1-q_i)+rr^{\mathsf T}>0\). On the other
side, the rank-one criterion gives

\[
 I-A=\operatorname{diag}(1+q_i)-rr^{\mathsf T}>0
 \quad\Longleftrightarrow\quad
 \boxed{\eta_-:=\sum_{i=1}^m\frac{q_i}{1+q_i}<1.}
 \tag{4}
\]

Thus (4) is the exact global Hilbert condition. Set also
\(\eta_+=\sum_iq_i/(1-q_i)\). The matrix determinant lemma gives the
closed norm formula

\[
 \boxed{Z_m(\boldsymbol q):=\|W_m(\boldsymbol q)\|^2
 =\left[\prod_i(1-q_i^2)(1-\eta_-)(1+\eta_+)\right]^{-1/2}.}
 \tag{5}
\]

At equality in (4), an eigenvalue of \(A\) is one and the norm diverges.
For equal external damping \(q_i=q\), the eigenvalues are
\((m-1)q,-q,\ldots,-q\), so

\[
 \boxed{Z_m(q)=
 \frac1{(1-q^2)^{(m-1)/2}\sqrt{1-(m-1)^2q^2}},
 \qquad q<\frac1{m-1}.}
 \tag{6}
\]

For the free-scalar powers \(\Delta_n=n/2\), a leg regulator
\(e^{-\tau D}\) has \(q=e^{-\tau}\). The uniform condition is therefore
\(\tau>\log(m-1)\). A fixed positive regulator does not make tensors of
every arbitrarily high point order Hilbert. The anisotropic condition
(4) allows stronger damping on some external legs to compensate for
weaker damping on others.

This is a condition for summing the squares of **all** external-state
coefficients at once. Each fixed polynomial matrix element remains a
finite Gaussian moment; failure of (4) is not a failure of that moment
or of physical CFT crossing.

## Corrected tree contraction

Write \(C_{abc}=\int h_ah_bh_c\,d\gamma\). The identity

\[
 h_ah_b=\sum_k C_{abk}h_k
\]

has a finite sum, with \(|a-b|\le k\le a+b\). Hence any trivalent tree
with \(m\) external legs evaluates to
\(\int\prod_i h_{n_i}\,d\gamma\), independently of its association.

Put the factors \(q_i^{n_i/2}\) on the external legs. An internal edge
may be dressed at its two endpoints by arbitrary positive factors
\(a_e^{k}\) and \(b_e^{k}\), provided its contraction metric is changed
to

\[
 g_e^{-1}(k)=(a_eb_e)^{-k}.
 \tag{7}
\]

The factors cancel exactly for every coefficient and every finite
internal cutoff. In the equal all-leg convention of the preceding note,
\(a_e=b_e=\sqrt q\), so (7) is \(q^{-k}\).

Under (4), this coefficientwise tree identity converges to the same
Hilbert tensor \(W_m(\boldsymbol q)\). This statement does not require
the inverse metric to be bounded on all internal vectors. It instead
proves convergence on the specific externally damped tensor, with the
quantitative estimate below. One can also choose sufficiently small
positive internal leg regulators so that every individual cubic vertex
is Hilbert: at each vertex the sum of its external contributions to (4)
is already less than one, and the finite set of internal contributions
can be made small enough. The global criterion is still necessary for
the correctly sewn tensor.

Only trees are covered. A closed internal loop can insert a trace of an
identity after the regulator cancellation. Its convergence requires an
additional propagator condition and is not a consequence of this theorem.

## Uniform error from an internal cutoff

Let \(W_{T,L}\) denote the correctly contracted tree \(T\) with every
internal Hermite degree restricted to \(0\le k\le L\). Its coefficients
obey

\[
 0\le (W_{T,L})_{\boldsymbol n}
 \le (W_m)_{\boldsymbol n}.
 \tag{8}
\]

Every internal edge splits the leaves into \(S\) and \(S^c\). A
nonzero intermediate degree satisfies

\[
 k\le\sum_{i\in S}n_i,
 \qquad k\le\sum_{i\notin S}n_i.
 \tag{9}
\]

Therefore omission of a term with \(k>L\) requires total external degree
at least \(2(L+1)\). In particular, every tree cutoff is exactly correct
on the entire external subspace of total degree at most \(2L+1\).

For equal damping, choose \(q<q'<1/(m-1)\). Homogeneity and (8)–(9)
give

\[
 \boxed{\|W_m(q)-W_{T,L}(q)\|^2
 \le\left(\frac q{q'}\right)^{2(L+1)}Z_m(q').}
 \tag{10}
\]

Indeed the coefficient difference vanishes below the stated total
degree, and its absolute value is at most the full positive coefficient.
Increasing \(q\) to \(q'\) then pays for that degree before summing its
square. This is a norm bound, not an observed finite-coefficient plateau.

The same bound controls two arbitrary truncated associations:

\[
 \boxed{\|W_{T,L}(q)-W_{T',L}(q)\|^2
 \le\left(\frac q{q'}\right)^{2(L+1)}Z_m(q').}
 \tag{11}
\]

There is no extra factor of four here: both coefficients lie between
zero and the same full coefficient, and both truncations are exact below
total degree \(2(L+1)\).

For anisotropic damping choose \(q_i<q_i'<1\) with
\(\sum_i q_i'/(1+q_i')<1\), and put
\(\rho=\max_i(q_i/q_i')<1\). Such a choice exists whenever (4) has
strict slack. Then the right side of either bound is replaced by

\[
 \rho^{2(L+1)}Z_m(\boldsymbol q').
 \tag{12}
\]

For unequal edge cutoffs \(L_e\), a useful alternative allocation is

\[
 \|W_m-W_{T,\{L_e\}}\|^2
 \le Z_m(\boldsymbol q')
 \sum_e\left(\rho_{S_e}\rho_{S_e^c}\right)^{L_e+1},
 \qquad
 \rho_S=\max_{i\in S}\frac{q_i}{q_i'}.
 \tag{13}
\]

This follows from the union bound over omitted edges and the separate
degree constraints on their two sides. For a common cutoff, (12) avoids
the edge-count loss and is preferable.

## Why local Hilbert bounds are insufficient

For four equally damped external legs, corrected sewing is Hilbert
exactly when \(q<1/3\). Each equal-damped cubic vertex is Hilbert when
\(q<1/2\). Thus \(q=2/5\) gives two individually well-defined Hilbert
vertices whose correctly sewn four-leg tensor has infinite Hilbert norm.
Ordinary contraction without the inverse metric would remain Hilbert,
but would compute a different object and fail the intended association
identity.

This loss of uniform control is quantitatively sharp. In the equal-damped
case, diagonalizing (2) produces a collective oscillator with squeeze
parameter \(\lambda=(m-1)q\). Since the tree cutoff is exact through
external degree \(2L\),

\[
 \|W_{T,L}(q)\|^2
 \ge\sum_{n=0}^L\binom{2n}{n}
       \left(\frac{(m-1)^2q^2}{4}\right)^n.
 \tag{14}
\]

The total-degree projection commutes with the orthogonal oscillator
change of basis, so the terms with all other oscillators in their vacuum
already give this lower bound. At \(q=1/(m-1)\), the right side grows
as \(2\sqrt{L/\pi}\). Above that value, its final term is asymptotic
to \(((m-1)q)^{2L}/\sqrt{\pi L}\). In the four-leg example with
\(1/3\le q<1/2\), every finite edge-cutoff contraction is Hilbert,
but its norm cannot remain bounded as the cutoff is removed.

## A cut spectrum and many-copy compression

For equal \(q\) in the stable range, split the \(m\) legs into groups
of sizes \(p\) and \(s=m-p\), both positive. Within each group, rotate
to its collective oscillator and its orthogonal complement. The
cross-group block of \(A\) has rank one, so the only entangled pair is
the pair of collective oscillators; all other modes are pure local
squeezed states.

Let \(\lambda=(m-1)q\). The covariance of the collective oscillator
in the first group is diagonal, with

\[
 2V_x=\frac p m\frac{1+\lambda}{1-\lambda}
       +\frac s m\frac{1-q}{1+q},
 \qquad
 2V_p=\frac p m\frac{1-\lambda}{1+\lambda}
       +\frac s m\frac{1+q}{1-q}.
\]

The single nontrivial symplectic eigenvalue is
\(\nu=\sqrt{V_xV_p}\). Consequently

\[
 \boxed{\kappa_{p|s}^2=(2\nu)^2
 =1+\frac{4psq^2}{(1-q^2)(1-(m-1)^2q^2)},
 \qquad \zeta_{p|s}=\frac{\kappa_{p|s}-1}{\kappa_{p|s}+1}.}
 \tag{15}
\]

The normalized squared Schmidt coefficients are
\((1-\zeta)\zeta^k\), \(k\ge0\). This follows from the same local
squeeze and thermal-oscillator diagonalization used in the cubic note.
In the balanced four-leg cut,
\(D=(1-q^2)(1-9q^2)\) gives

\[
 \zeta_{2|2}=
 \left(\frac{4q}{1+3q^2+\sqrt D}\right)^2.
 \tag{16}
\]

Thus it is the square of the Mehler eigenvalue ratio of the corrected
pair-map Gram operator, as required when that Gram operator itself is
viewed as a four-leg tensor.

For \(n\) independent copies, the total Schmidt occupation \(K\) has
the negative-binomial law

\[
 \Pr(K=k)=\binom{k+n-1}{n-1}(1-\zeta)^n\zeta^k.
 \tag{17}
\]

Keeping all occupations through \(K=L\) has exactly

\[
 R_{n,L}=\binom{L+n}{n}
\]

Schmidt states and relative squared Hilbert error \(\Pr(K>L)\). Since
eigenvalues decrease with total occupation, this is the optimal
bipartite rank truncation at these complete-level ranks. In particular,
for any fixed relative Hilbert error \(0<\varepsilon<1\), the minimum approximate rank
satisfies

\[
 \lim_{n\to\infty}\frac1n\log R_n(\varepsilon)
 =S_{\rm geom}(\zeta)
 =(1+\mu)\log(1+\mu)-\mu\log\mu,
 \qquad\mu=\frac\zeta{1-\zeta}.
 \tag{18}
\]

An elementary proof uses the law of large numbers for the sum of \(n\)
geometric occupations, so that the fixed-error quantile has
\(L/n\to\mu\), followed by Stirling's formula for the binomial rank.
Possible partial selection within the last degenerate level lies between
two consecutive complete-level ranks and has the same limiting rate.

This gives an explicit norm-sensitive, cut-specific many-copy
compression law. At a fixed finite coefficient cutoff, changing positive
\(q\) is still an invertible local diagonal transformation, so unrestricted
tensor-restriction invariants cannot record this changing rate. Formula
(18) is not claimed to extend to a compatible multipartite CFT spectral
price, or to construct a Euclidean metric on a space of CFTs.

## The three-dimensional free-field mode algebra

The preceding theorem extends from one Gaussian coordinate to the actual
free scalar oscillator spectrum on the unit \(S^2\). A mode of angular
momentum \(\ell\) has cylinder energy \(\omega_\ell=\ell+1/2\) and
multiplicity \(2\ell+1\). In the vacuum Schrödinger representation,
rescaling the real mode coordinates to unit variance identifies the
Hilbert space with a product Gaussian \(L^2\) space; the occupation basis
is a product Hermite basis. Vacuum energy is subtracted, and

\[
 D=\sum_{\ell,j}\omega_\ell N_{\ell,j}.
\]

Here the multiplication operation is multiplication of Gaussian mode
wavefunctions. This uses the physical free-field Hilbert spectrum, but
does not identify the resulting cubic tensor with a complete local
spacetime OPE tensor.

Regulating each of \(m\) external legs by \(e^{-\tau D}\) gives a
product of the one-mode tensors, with
\(q_\ell=e^{-2\tau\omega_\ell}\). Its norm is

\[
 \boxed{\mathcal Z_m(\tau)
 =\|W^{\rm field}_{m,\tau}\|^2
 =\prod_{\ell\ge0} Z_m(e^{-2\tau\omega_\ell})^{2\ell+1},
 \qquad \tau>\log(m-1).}
 \tag{19}
\]

This condition is necessary and sufficient for \(m\ge3\). Necessity
already follows from the lowest \(\ell=0\) mode. For sufficiency, every
mode is below its threshold, and
\(\log Z_m(q)=\binom m2q^2+O(q^4)\), while
\(\sum_\ell(2\ell+1)e^{-4\tau\omega_\ell}<\infty\). This also
proves convergence of the infinite product as a Hilbert vector: its
vacuum coefficient is one in every mode, and the squared distance between
two finite-mode products is the difference of their squared norms.

Use the corrected internal metric \(e^{2\tau D}\) on every internal
edge of a tree. Restrict **all** its internal physical energies to
\(D\le L\), obtaining \(W^{\rm field}_{T,L,\tau}\). Inequality (9)
holds separately in every mode. Multiplying by the positive
\(\omega_\ell\) and summing shows that an omitted internal state of
energy greater than \(L\) forces total external energy greater than
\(2L\). Thus the cutoff is exactly correct on the external subspace of
total energy at most \(2L\).

For \(\log(m-1)<\tau'<\tau\), coefficient positivity and comparison
with the less-damped tensor give

\[
 \boxed{\|W^{\rm field}_{m,\tau}
       -W^{\rm field}_{T,L,\tau}\|^2
 \le e^{-4(\tau-\tau')L}\mathcal Z_m(\tau').}
 \tag{20}
\]

Exactly the same upper bound holds for the squared Hilbert difference
between two arbitrary trees truncated at that energy. Neither statement
has a number-of-internal-edges factor. Proof first on finitely many
Gaussian modes and then passage to the convergent product in (19)
justifies all infinite-mode operations.

The bond dimension on each internal edge is at most the physical state
count \(D_{3d}(L)\). The explicit counting argument in the source audit
gives

\[
 \log D_{3d}(L)
 \sim c_3L^{2/3},\qquad
 c_3=3\left(\frac{\zeta(3)}2\right)^{1/3}.
\]

For fixed \(m,\tau,\tau'\), an absolute Hilbert error at most
\(\varepsilon\) is obtained with

\[
 L\ge\frac{\log\mathcal Z_m(\tau')+2\log(1/\varepsilon)}
                 {4(\tau-\tau')}.
 \tag{21}
\]

Each internal wire therefore needs only

\[
 D_{3d}(L)=
 \exp\!\left[O\!\left((\log(1/\varepsilon))^{2/3}\right)\right]
 \tag{22}
\]

states as \(\varepsilon\downarrow0\), with the damping margin fixed.
Across a cut traversing several internal wires, their dimensions
multiply. This supplies a literal finite-wire approximation construction
with a proved norm error, using the free three-dimensional state count.
It does not use the chiral fermion's different state-count exponent.

For the four-point example, \(\log2<\tau\le\log3\) makes each cubic
free-field mode tensor Hilbert while the correctly sewn four-leg tensor
still has infinite norm. Thus the global threshold persists in the full
three-dimensional free-field Hilbert spectrum.

## Use in the crossing continuation

The concrete gain over the previous obstruction is simultaneous control
of three quantities: the correct internal metric, a global existence
condition, and a quantitative association error after an internal cutoff.
The cut-spectrum calculation supplies a separate exact compression
benchmark. A non-Gaussian extension would need an analogue of the global
damping bound and of the common positive tail domination. Those are
specific analytic inputs; they do not follow from local invertibility or
from the Hilbert norm of each individual vertex.

## Verification

The exact anisotropic determinant, collective-cut invariant and balanced
four-leg comparison are checked by
[verify_sewing.py](../script/verify_sewing.py). The full-field cutoff proof
uses the analytic positivity and energy inequalities above, rather than
a numerical fit to finite tensors.

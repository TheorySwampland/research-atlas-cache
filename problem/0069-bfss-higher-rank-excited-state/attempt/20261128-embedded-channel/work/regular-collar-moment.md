# Regular collar moment

Date: 2026-11-28. This note supplies the actual source-amplitude
bound needed by the separated high-fast response estimate in
[full fast remainder][remainder]. The input is a vector in the
**global physical form domain**, with its global norm and energy
retained. No bound on an arbitrary local homogeneous solution is
inferred from local normalization.

The proof uses the exact fixed-axis spectral slice. It does not
extend a compact-chart oscillator comparison to an unbounded
slow chart. Its lower bound comes directly from the physical
kinetic and potential energy, and its localization argument keeps
the fast-linear part of the slow cutoff commutator.

## Statement

Use the scale and exact unitary pullback of the pinned
[occupation comparison][occupation],
\[
 X=L b+L^{-1/2}t,\qquad \epsilon=L^{-3/2},
 \qquad {\mathscr H}_\epsilon=H_3/L .
\tag{L.1}
\]
Write \(\mathfrak q^{\rm glob}_\epsilon\) for the global physical
form of \({\mathscr H}_\epsilon\). Thus, on its physical form
domain,
\[
 \mathfrak q^{\rm glob}_\epsilon[\Psi]
   =\frac1{16}\sum_{\alpha=1}^{16}
        \|{\cal Q}^{\rm glob}_{\alpha,\epsilon}\Psi\|^2.
\tag{L.2}
\]
The global charges in (L.2) are divided by \(\sqrt L\).
Let \(\psi(b,t)\) denote the exact unitary slice pullback of
\(\Psi\), with all physical fermions retained.

Fix a compact slow set \(K_c\) inside one regular fixed-axis
spectral chart. Its ordered eigenvalues of \(b_e\) lie in
disjoint bounded windows, and all their pair differences are
bounded away from zero. The fast variable is unrestricted:
\(t\in\mathbb R^{48}\).
There are \(C_{K_c}<\infty\) and \(\epsilon_0>0\) such that
every global physical form vector satisfies
\[
 \boxed{
 \|t\psi\|_{L^2(K_c\times\mathbb R^{48})}^2
   \le C_{K_c}\bigl(
         \mathfrak q^{\rm glob}_\epsilon[\Psi]
                         +\|\Psi\|^2\bigr),
 \qquad 0<\epsilon\le\epsilon_0 .}
\tag{L.3}
\]
Here \(\|t\psi\|^2\) means the sum over all fast coordinate
multipliers. The constant is uniform in \(\epsilon\) and in
the global vector. No finite occupation cutoff occurs in this
statement.

In particular, for a globally normalized actual eigenfield of
scaled energy \(z\le\Lambda\),
\[
 \|t\psi\|_{K_c}\le C_{K_c}\sqrt{1+\Lambda}.
\tag{L.4}
\]
The stronger global-form statement (L.3), rather than just the
eigenfield case, will be used in the proof.

## An admissible multiplier with a decaying slow tail

Split the diagonal slow variables as
\[
 b=(b_e,\beta),\qquad \beta=(b_r)_{r\perp e}.
\tag{L.5}
\]
There are sixteen real \(\beta\) coordinates for SU(3).
Choose \(0\le\chi_e\le1\), smooth and supported in slightly
larger disjoint bounded spectral windows, equal to one on the
\(b_e\) projection of \(K_c\). On its support,
\(|\alpha(b_e)|\ge\delta>0\) for every root. Set
\[
 f(\beta)=\exp\bigl(-\sqrt{1+|\beta|^2}\bigr).
\tag{L.6}
\]
Then \(|\nabla_\beta f|\le f\), while both
\((1+|\beta|)f\) and \((1+|\beta|)f^2\) are bounded.
The function \(f\) has a positive lower bound on the compact
\(\beta\) projection of \(K_c\).

Let \(\theta_N(t)\) be a smooth radial cutoff, equal to one for
\(|t|\le N\), zero for \(|t|\ge2N\), with
\(|\nabla_t\theta_N|\le C/N\), and choose these cutoffs to
increase pointwise to one. Define the real scalar multiplier
\[
 m_N(b,t)=\chi_e(b_e)f(\beta)\theta_N(t).
\tag{L.7}
\]
It reconstructs to a gauge-invariant multiplier on the original
physical space and is extended by zero outside the spectral
windows. Smooth spectral projectors give this reconstruction;
the support of \(\chi_e\) stays away from their collision
boundary. In particular \(|\beta|^2\) and \(|t|^2\) can be
defined by the diagonal and off-diagonal components relative to
the three spectral projectors of \(X_e\). No global choice of
eigenvector frame is needed for this scalar multiplier.

For each fixed \(\epsilon,N\), this is a bounded multiplier
with bounded physical gradient. The only possibly unbounded
slow coefficients in a derivative of the slice reconstruction
are linear in \(\beta\); they are multiplied by \(f\).
The fast variable on the support of a derivative is bounded by
\(2N\), and all inverse spectral gaps are bounded. Equivalently,
the exact charge commutators computed below are bounded
multiplication operators for fixed \(N\). The usual closed
first-order charge product rule therefore makes
\(m_N\Psi\) a global physical form vector. This step does not
presuppose any moment of \(t\Psi\).

## The exact charge commutator

The pinned [exact slice lemma][slice], equations
`fast:E-coordinate` and `fast:R-coordinate`, and equation (13)
of [occupation comparison][occupation], give
\[
 {\cal Q}_{\alpha,\epsilon}
 =E_\alpha+\epsilon D^C_\alpha+\epsilon A_\alpha
       +\epsilon^2\sum_{r\perp e}B_{\alpha r}p_{b_r}.
\tag{L.8}
\]
Three details of this exact expression are essential here.

1. The fast-linear slow derivative term has **no** \(p_{b_e}\)
   component. Consequently differentiating \(\chi_e\) does
   not produce a fast multiplier.
2. The coefficients of the \(p_t\) part of \(E_\alpha\) grow
   at most linearly in \(\beta\), uniformly on the chosen
   \(b_e\) windows.
3. The derivative part of \(A_\alpha\) is a sum of the color
   rotation fields
   \[
    \sum_r\langle\Pi_{\mathfrak n}[w_A,t_r],p_{t_r}\rangle,
    \qquad w_A=-\operatorname{ad}(b_e)^{-1}n_A.
   \tag{L.9}
   \]
   Every one of these fields annihilates a radial fast cutoff:
   \[
    \sum_r\langle\Pi_{\mathfrak n}[w_A,t_r],t_r\rangle=0.
   \tag{L.10}
   \]
   This is skew-adjointness of \(\operatorname{ad}(w_A)\) for
   the real trace metric, also after compression to
   \(\mathfrak n\). All other terms of \(A_\alpha\), including
   the density and full Clifford terms, are multiplication
   operators and commute with \(\theta_N\).

It follows that the charge commutator with (L.7) has the uniform
estimate
\[
 \boxed{
 \frac1{16}\sum_\alpha
    \|[{\cal Q}_{\alpha,\epsilon},m_N]\psi\|^2
 \le C\left[(\epsilon^2+N^{-2})\|\Psi\|^2
                  +\epsilon^4\|t m_N\psi\|^2\right].}
\tag{L.11}
\]
Indeed the free Cartan derivative costs \(C\epsilon\|\Psi\|\).
The last term in (L.8), acting on \(f\), is bounded by
\(C\epsilon^2|t|m_N\), because \(|\nabla f|\le f\).
It vanishes when acting on \(\chi_e\), and it does not
differentiate \(\theta_N\). The remaining fast-cutoff
commutator comes only from \(E_\alpha\) and is bounded by
\(C N^{-1}(1+|\beta|)\chi_e f\), hence by \(C/N\).
No norm of an uncut fast multiplier on the original field was
used in establishing (L.11).

The product rule and \(0\le m_N\le1\) now give
\[
 \mathfrak q^{\rm glob}_\epsilon[m_N\Psi]
 \le2\mathfrak q^{\rm glob}_\epsilon[\Psi]
       +C(\epsilon^2+N^{-2})\|\Psi\|^2
       +C\epsilon^4\|t m_N\psi\|^2 .
\tag{L.12}
\]
An eigenvalue equation or an eigenfield IMS identity is not
required for this upper bound.

## Absorption using the physical potential

The fixed-axis quartic identity is exact for all fast variables,
\[
 [X_e,X_r]_{\rm off}=L^{1/2}[b_e,t_r].
\tag{L.13}
\]
It is equation (19) and its preceding identity in the pinned
[occupation comparison][occupation]. On the support of
\(\chi_e\), these terms alone give
\[
 V_4/L\ge c_\delta |t|^2.
\tag{L.14}
\]
The full Yukawa matrix is linear in \(X\) and acts in a fixed
finite-dimensional Clifford space. Since \(b_e\) is bounded,
\[
 \|V_F/L\|\le C(1+|\beta|+\epsilon|t|).
\tag{L.15}
\]
The original physical kinetic energy is nonnegative. Dropping
it, and absorbing \(C\epsilon|t|\) into a fixed fraction of
(L.14), gives for \(0<\epsilon\le1\)
\[
 \begin{split}
 \mathfrak q^{\rm glob}_\epsilon[m_N\Psi]
 &\ge c\|t m_N\psi\|^2
       -C\int (1+|\beta|)|m_N\psi|^2\\
 &\ge c\|t m_N\psi\|^2-C\|\Psi\|^2 .
 \end{split}
\tag{L.16}
\]
The last inequality uses the bounded function
\((1+|\beta|)f^2\) and the exact unitary slice normalization.
In particular, no compact-chart bound on \(V_F\) has been
applied where \(\beta\) is unbounded.
The potential identity and its lower bound extend from the
physical core by charge-graph approximation: for each fixed
\(N\), multiplication by the physical potential followed by
\(m_N\) is bounded, since \(t\) is cut off and \(f\) suppresses
every polynomial in \(\beta\). Thus dropping the nonnegative
kinetic form in (L.16) does not assume separate global kinetic
or potential moments of \(\Psi\).

Combining (L.12) and (L.16), and choosing \(\epsilon_0\) so
that \(C\epsilon_0^4\le c/2\), proves
\[
 \|t m_N\psi\|^2
   \le C\bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr),
 \qquad N\ge1.
\tag{L.17}
\]
Fatou's lemma as \(N\to\infty\) gives the same estimate for
\(t\chi_e f\psi\). On \(K_c\), \(\chi_e=1\) and \(f\)
has a positive lower bound. This proves (L.3).

The circular localization difficulty is avoided by the order of
these steps: the bounded physical-gradient multiplier is used
first; its only dangerous commutator term is a multiple of the
**same cut** \(t m_N\psi\); the fixed-axis quartic potential
then absorbs that term before the cutoff is removed.

## Compact slow localization and the actual collar source

Let \(\chi(b)\) be a fixed smooth slow cutoff supported in a
compact regular chart. The preceding result pays the product
rule for this cutoff even though its reconstructed physical
gradient need not be bounded as \(|t|\to\infty\). Indeed
\[
 \frac1{16}\sum_\alpha
   \|[{\cal Q}_{\alpha,\epsilon},\chi]\psi\|^2
 \le C_\chi\epsilon^2
       \bigl(\|\Psi\|^2+
                         \epsilon^2\|t\psi\|_{K_c}^2\bigr),
\tag{L.18}
\]
where \(K_c\) contains the derivative support of \(\chi\).
This follows from the actual identity
\[
 [{\cal Q}_{\alpha,\epsilon},\chi]
 =-i\epsilon(\Gamma^C_\alpha d\chi+
                  \epsilon B_\alpha d\chi).
\]
One may first use \(\chi\theta_N\): its extra radial-cutoff
commutator is \(O(N^{-1})\) on the compact slow support, by
(L.9)--(L.10). Equation (L.18) then lets this approximation
converge in every charge graph. Thus \(\chi\psi\) belongs to
the actual local form domain, with
\[
 \boxed{
 \mathfrak q_\epsilon[\chi\psi]+\|\chi\psi\|^2
 \le C_\chi\bigl(
      \mathfrak q^{\rm glob}_\epsilon[\Psi]+\|\Psi\|^2\bigr).}
\tag{L.19}
\]
The chart density and all Gauss terms are those of the exact
pullback; (L.19) is not a statement that a moving oscillator
projection commutes with differentiation.

Let \(Q=1-P_M(b)\) be the complete high-occupation projection
and \({\cal Y}_Q\) the actual high-block form domain used in
[full fast remainder][remainder]. Take \(M\) above that note's
coercivity threshold. Pairing the exact two charge-commutator
terms in (R.24), and using (L.3),(L.18), gives
\[
 \boxed{
 \|Q[{\mathscr H}_\epsilon,\chi]\psi\|_{{\cal Y}_Q^*}
 \le C_\chi\epsilon
    \bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr)^{1/2}.}
\tag{L.20}
\]
For a normalized global eigenfield with \(z\le\Lambda\), the
right side is at most \(C_\chi\epsilon\sqrt{1+\Lambda}\).
The high-block test vector's linear fast multiplier is controlled
by that note's actual form coercivity. The source uses the same
field \(\Psi\); it is not replaced by an arbitrary test source.

Combining (L.20) with the separated-support estimate (R.29) gives,
for a target cutoff at the stated buffered slow distance \(d>0\),
\[
 \begin{split}
 &\|\chi_0R_Q Q[{\mathscr H}_\epsilon,\chi]\psi\|_{{\cal Y}_Q}
  +\|\chi_0R_Q Q[{\mathscr H}_\epsilon,\chi]\psi\|
                                             _{{\cal X}_\epsilon}\\
 &\qquad\le C_{a,\chi,\chi_0}\epsilon e^{-ad/\epsilon}
    \bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr)^{1/2}.
 \end{split}
\tag{L.21}
\]
Every fixed \(a>0\) is available after increasing the fixed
complete occupation cutoff to \(M(a)\) and taking \(\epsilon\)
sufficiently small. The coherent local Schur return has the
additional \(O(\epsilon\sqrt{M(a)+1})\) factor from (R.30).
All retained low-band boundary data remain in the exact retained
equation.

## Complete occupation tail on a regular set

Let \(K_0\) be compact in the regular chart, and choose a smooth
compact slow cutoff \(\chi=1\) on a neighborhood of \(K_0\).
Combining (L.19) with the arbitrary-vector graph coercivity (20)
of [occupation comparison][occupation] controls
\(\|({\cal N}+1)^{1/2}\chi\psi\|^2\) by the global form
norm. Since \(\chi\) commutes pointwise with the complete
moving occupation projection, the spectral tail estimate gives,
for every integer \(M\ge0\),
\[
 \boxed{
 \|Q_M\psi\|_{K_0}^2
 \le\frac{C_{K_0}}{M+2}
       \bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]
                                      +\|\Psi\|^2\bigr),
 \qquad Q_M=1-P_M(b).}
\tag{L.22}
\]
Indeed the intermediate bound is
\(\|Q_M\chi\psi\|^2\le
(M+2)^{-1}\|({\cal N}+1)^{1/2}\chi\psi\|^2\).
No derivative of \(P_M\) occurs. This pure \(L^2\) tail bound
has no \(\epsilon\sqrt M\) restriction; it does not assert the
same unrestricted cutoff range for the Schur comparison.

Consequently, if
\(\mathfrak q^{\rm glob}_\epsilon[\Psi]+\|\Psi\|^2\le B\)
and \(\|\psi\|_{K_0}\ge\delta>0\), pointwise orthogonality
of \(P_M,Q_M\) implies
\[
 \boxed{
 M+2\ge\frac{2C_{K_0}B}{\delta^2}
 \quad\Longrightarrow\quad
 \|P_M\psi\|_{K_0}\ge\frac{\delta}{\sqrt2}.}
\tag{L.23}
\]
This detects mass in the complete retained occupation space.
Finite occupation means a finite fiber rank; the slow-variable
space remains infinite-dimensional. The estimate neither
selects \(T_{111}\) nor a rotating-well candidate. It also does
not prove a uniform \(\delta\), rule out \(\delta\to0\), or
prevent global mass from lying outside \(K_0\).

For a uniformly bounded global form family, (L.22) also shows
that nonzero mass remaining in this fixed regular set cannot
hide at occupation tending to infinity: if every fixed
\(P_M\) has local mass tending to zero, first take the family
limit at fixed \(M\), then let \(M\to\infty\), to conclude
that the entire mass in \(K_0\) tends to zero. This does not
prevent escape in the slow variables or toward a root collision.

## Scope of normalization

The estimate is unconditional for bounded **global physical
form** families. For an arbitrary local homogeneous solution,
its actual collar form norm remains an input; local \(L^2\)
normalization is not a substitute for the global hypothesis in
(L.3).

For a globally normalized eigenfield, (L.21) is an absolute
exponential bound. Choosing \(ad>S_*+\sigma\) makes this
high-fast boundary return smaller than a prescribed absolute
tunneling scale. Comparing it with the same field's
\(\text{core amplitude}\times e^{-S_*/\epsilon}\) still
requires control of that core amplitude relative to the global
normalization. Neither (L.3) nor (L.21) proves that the field has
non-negligible mass in the particular well family studied here.
The retained low-block boundary source, complete finite-system
matching, binary outgoing map, and the original positive-point-
spectrum question are not resolved by this localization result.

[remainder]: full-fast-remainder.md
[occupation]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-occupation-comparison.md
[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex

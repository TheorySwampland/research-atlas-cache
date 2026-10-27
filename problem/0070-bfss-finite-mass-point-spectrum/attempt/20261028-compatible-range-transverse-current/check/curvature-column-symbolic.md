# Symbolic audit of the new curvature-column and hard-current formulas

This record contains only universal algebra and exponent bookkeeping. There is no rank scan, numerical example, sampled matrix or finite-dimensional substitute for a physical operator.

## Analytic inputs, distinct from symbolic verification

The following are the analytic premises proved in the pinned source at
`104716666422a5bb310d009b335baf713fea58a5`; they are not represented as numerical or symbolic checks in this record.

| Input | Source and scope |
|---|---|
| Exact bounded-current normal form, its $A,J,S$ estimates, and the infinitesimal relative-energy remainder | `work/rank-four-regularized-square.md`, equations (19)--(25), at each fixed physical rank and uniformly over the sixteen charge labels |
| Full-kernel quadratic Ward identity and the bounded finite-rank operator $fP_0$ | `work/point-quadratic-ward-resonance.md`, equation (27) and its whole-kernel moment input; no uniqueness of the zero state is assumed |
| Rank-two pure positive-input inverse-energy column | `work/rank-two-curvature-energy-column.md`, equation (2) |
| Exact compact-soft Ward identity, bounded even primitive and odd error $\|L^{\rm soft}\|\le C\sqrt\tau/R_n^{\rm ext}$ | `work/stopped-soft-current-cancellation.md`, equations (12)--(17), with the ordinary compact projection and its actual $[H,P]$ correction |
| Physical charge-graph closure, $Q_\alpha^2=H$, the graded child realization, and the complete right-Clifford action | The original physical source realization, used before total-energy compression |

Their full statements and primary-source links appear in the
[column proof](../work/cubic-logarithmic-curvature-column.md) and
[hard-current proof](../work/hard-current-dynamics.md).
Strong convergence followed by the finite-rank factor gives the strict modulus
$\kappa_n(e)\to0$ in the proof itself. Bounded extension of inverse-input columns and strong commutation of the charge flows are likewise justified analytically there, rather than certified by the formal expansions below.

## Regularizer powers

For a symbolic regularizer $\rho=e^\gamma$, the three non-remainder costs in the reduced column are

$$
e\rho^{-1/4}=e^{1-\gamma/4},\qquad
e^{3/2}\rho^{-1/2}=e^{(3-\gamma)/2},\qquad
e^{1/2}.
$$

Thus at $\gamma=3$ the first and third costs remain strict. The second requires information beyond the source's bounded reduced primitive modulus. With
$\rho=e^3\ell(e)$, its factor instead equals $\ell(e)^{-1/2}$, while the first equals
$e^{1/4}\ell(e)^{-1/4}$.

For the full zero kernel, the second factor is multiplied by
$\kappa_n(e)=\|\mathbf1_{(0,e]}(H_n)fP_{0,n}\|\to0$.
The whole-parent zero block therefore is strict even at $\rho=e^3$.
For the rank-two choice $\rho_2=e^3(e+\kappa_2)$, its squared zero-input factor obeys the exact positive inequality

$$
\frac{\kappa_2^2}{e+\kappa_2}\le\kappa_2,
\qquad
\kappa_2(e+\kappa_2)-\kappa_2^2=e\kappa_2\ge0.
$$

## Exact hard normal form

For any suitable self-adjoint $Q$ and $J$,

$$
[Q,\{Q,J\}]
=Q^2J+QJQ-QJQ-JQ^2
=[Q^2,J].
$$

Starting from the original identities

$$
M=i[Q,D]+R,\qquad
3\mathcal T_P(M)=-i[Q^2,J]+L,
$$

and using $CMC=M-\mathcal T_P(M)$, the exact result is

$$
CMC=i[Q,D+\{Q,J\}/3]+R-L/3.
$$

In particular the bounded even correction has a **plus** sign and the bounded odd soft remainder has a **minus** sign. No $[P,H]=0$ relation occurs.

## Grading and the projection order

For two distinct child factors, their odd graded remainders satisfy
$R_aR_b+R_bR_a=0$ after the individual low-window cutoffs.
Hence the square of their finite sum is the sum of their squares.
For an arbitrary orthogonal projection $\Pi$ afterward,

$$
(\Pi S\Pi)^2=\Pi S\Pi S\Pi\le\Pi S^2\Pi.
$$

This contraction inequality, rather than preservation of anticommutators by $\Pi$, is the step used for total-energy compression.
No anticommutation of different physical charge components of a curvature is required.

## The sixteen commuting charge flows

For distinct charge labels $\alpha,\beta$, put
$\mathcal A_\alpha=T_\alpha\mathsf R_\alpha$.
The left and right actions commute with each other, and each family has its own Clifford sign. Therefore

$$
\mathcal A_\beta\mathcal A_\alpha
=(T_\beta T_\alpha)(\mathsf R_\beta\mathsf R_\alpha)
=(-T_\alpha T_\beta)(-\mathsf R_\alpha\mathsf R_\beta)
=\mathcal A_\alpha\mathcal A_\beta.
$$

Also $\mathcal A_\alpha^2=H_{\rm tot}$.
For a bounded even left operator $D_\alpha$,

$$
i[T_\alpha,D_\alpha]\mathsf R_\alpha
=i[\mathcal A_\alpha,D_\alpha].
$$

In the normalized sixteen-component average, integrating each matching
$t_\alpha$ derivative gives a boundary norm at most
$2\|D_\alpha\|/\mathcal T$.
The factor $1/16$ cancels the sum of the sixteen uniform bounds.

## Natural-window orders

The following are symbolic substitutions of
$e\asymp N^{-1}$, $q\asymp N^{-1/2}$,
$p\le N/2$, $\tau=N^{-3}$ and $\mathcal T=N^2$.

| Quantity | Absolute order | Order relative to $q$ |
|---|---:|---:|
| Previous count term $pe^2$ in the square | $N^{-1}$ | This is an energy, not a current |
| New count term $pe^3\log(2/e)$ in the square | $N^{-2}\log N$ | This is an energy, not a current |
| Bounded-current time boundary $p/\mathcal T$ | $N^{-1}$ | $N^{-1/2}$ |
| Soft odd remainder $\sqrt{p\tau}$ | $N^{-1}$ | $N^{-1/2}$ |
| Actual bounded-current source debit $p\,r_N$, for $r_N=O(N^{-13/4})$ | $N^{-9/4}$ | $N^{-7/4}$ |
| Pure remainder energy contribution | $\vartheta_{\le m}(e)\sqrt e$ | $O(\vartheta_{\le m}(2B/N))$ |

The last modulus tends to zero only at each fixed child cutoff under the cited source theorem. No numerical rate in the growing cutoff is encoded by these identities.

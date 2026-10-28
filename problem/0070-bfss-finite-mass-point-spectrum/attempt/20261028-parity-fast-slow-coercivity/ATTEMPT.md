# Parity coercivity and coherent fast-line observation

**Goal.** Decide whether exact positive square-integrable eigenvalues of the original relative SU(N) BFSS operators can have a finite strictly positive accumulation value under the scaling 2N epsilon along increasing ranks.

**Route.** Control the negative fast/slow cross form by fast fermion parity and the actual frozen gap; estimate the noncommuting missing-momentum derivative through a contracted Clifford-Casimir column; combine the resulting energy separation with the previous physical source; observe compatibility of all sixteen frozen lines through their finite Gram operator.

**Status.** Two new analytical derivations are recorded on the stated original slice and domain interfaces. No separate independent proof review or numerical experiment was commissioned. The original point-spectrum target remains unresolved.

**One-sentence conclusion.** The cancellation between the retained binary fast and slow charges is now controlled by a positive fast-energy term and an explicit inverse-square remainder, yielding separated slow energy and coherent fast-line norm capture at R>>N^(17/2), without differentiating a moving fast projection.

## 1. The fast/slow sum has an actual coercive form

On an ordered binary slice, let b be the complete block-diagonal tuple, including its relative center, and put s=|b|. Let g be its ordered gap in the slicing direction and assume g>=s/(16N^(3/2)). Retain the exact frozen fast charges E_alpha and canonical slow charges D_alpha, including the missing momentum in its original order. Define

\[
 \mathfrak k[v]=\frac1{16}\sum_\alpha\|E_\alpha v\|^2,\qquad
 \mathfrak s[v]=\frac1{16}\sum_\alpha\|D_\alpha v\|^2,
\]
\[
 \mathfrak q_{\rm lin}[v]
 =\frac1{16}\sum_\alpha\|(E_\alpha+D_\alpha)v\|^2.
\]

The [parity-coercivity theorem](work/parity-coercivity.md) proves, with universal constants,

\[
 \boxed{
 \mathfrak q_{\rm lin}[v]
 \ge\mathfrak s[v]+\tfrac12\mathfrak k[v]
       -C N^{16}\|s^{-1}v\|^2,
 \qquad \operatorname{supp}_b v\subset\{s\ge cN^{7/2}\}.
 }
\]

This is a form inequality on the closure of the actual common chart core, not a new operator realization or a restriction to a fast vacuum. It retains the full slow energy with coefficient one.

The new mechanism is the exact fiberwise identity

\[
 G_v=\{E_v,D_v\}
 =-i\sum_{i,a}\theta_s^a(\gamma^iv)\partial_{b_i^a}E_v.
\]

No slow derivative remains in G_v. Its fast fermion parity is odd, whereas the selected frozen ground line P has definite even parity, so PGP=0. The selected gap pays the complementary norm. The resulting local estimate is

\[
 |\langle w,G(b)w\rangle|
 \le C N^{21/4}s^{-3/2}k_b[w]
       +C N^8s^{-1}k_b[w]^{1/2}\|w\|.
\]

Absorbing only fast energy gives the displayed inverse-square remainder. No Berry derivative or [D,P] estimate is used.

The kinetic cross term is controlled by a new contracted Clifford-Casimir column argument, rather than a sum of norms over color labels. The frozen quadratic multiplier is estimated by trace norm and the adjoint Hilbert--Schmidt Casimir. All rank powers are explicit; no earlier intrinsic threshold or primitive constants enter this theorem.

## 2. Separated energy at a smaller sufficient radius

Use the unchanged physical map A_{R,L} from the previous shrinking-tube attempt. It already satisfies the full sixteen-charge source estimate

\[
 d_{N,R,L}\le C_B\left(N^5/R+N^{23/4}/R^{5/2}+N^2e^{-L/4}\right)
\]

on P_{N,B}=1_[0,B/(2N)](H_N), and captures existing exterior norm with loss at most 2e^(-L/2). Its axis support implies s>=r/4>=R/4, so the new coercivity applies to the same coefficient.

The [exterior-energy theorem](work/coherent-fast-observation.md) proves on the entire input spectral band

\[
 \mathfrak s[Au]+\tfrac12\mathfrak k[Au]
 \le\left[(\sqrt{B/(2N)}+d_{N,R,L})^2+CN^{16}/R^2\right]\|u\|^2.
\]

For an actual normalized point multiplet of energy epsilon_N<=B/(2N), the sharper output-mass statement at

\[
 R_N=N^{17/2}\ell_N,\qquad \ell_N\longrightarrow\infty,
 \qquad L_N=16\log N
\]

is

\[
 \boxed{
 \mathfrak s[A\Psi]+\tfrac12\mathfrak k[A\Psi]
 \le\varepsilon_N\|A\Psi\|^2
        +C_B(N^{-1}\ell_N^{-2}+N^{-5/2}).
 }
\]

Thus both the slow energy and fast excitation are controlled separately. The older sufficient R>>N^(23/2) scale for these separate conclusions is reduced to R>>N^(17/2). The previous R>>N^(11/2) result concerned only the first-order defect and remains a different, weaker assertion.

The derivation never differentiates the first-order source. It combines its norm with a separately proved exact quadratic-form coercivity.

## 3. A quantitative all-charge coherence condition

Choose a fixed perpendicular spin axis and an orthonormal basis of its eight positive and eight negative spinors. The selected-line theorem applies to all sixteen; write their actual rank-one ground projections as P_beta(b). They share a lower gap nu(b)>=c s N^(-9/2).

Their average

\[
 \mathcal B(b)=\frac1{16}\sum_\beta P_\beta(b)
\]

has fast trace one and rank at most sixteen. Define the phase-independent mismatch

\[
 \Delta(b)=1-\operatorname{Tr}_{\rm fast}\mathcal B(b)^2
 =\frac1{256}\sum_{\beta,\gamma}
       \left(1-|\langle\chi_\beta,\chi_\gamma\rangle|^2\right).
\]

The averaged fast operator obeys

\[
 \boxed{K_b\ge\nu(b)(I-\mathcal B(b))
                   \ge\tfrac12\nu(b)\Delta(b)I.}
\]

This is a nonnegative frozen-background barrier from actual oscillator overlaps. It is not an assumed effective potential. Delta=0 is precisely coincidence of the sixteen selected lines, equivalently existence of their common fast zero line. No quantitative relation to internal matrix commutators is asserted.

Let

\[
 P_{\rm coh}(b)=\mathbf1_{(3/4,1]}(\mathcal B(b)).
\]

It has rank one where the top eigenvalue exceeds 3/4 and is zero elsewhere. The theorem gives both the positive-radius weighted estimate

\[
 \int s\left[\|(1-P_{\rm coh})v(b)\|^2
                  +\Delta(b)\|v(b)\|^2\right]db
 \le C N^{9/2}\mathfrak k[v]
\]

and, at the stated exterior scale,

\[
 \boxed{
 \|(1-P_{\rm coh})A P_{N,B}\|^2\le C_BN^{-5}\ell_N^{-1}.
 }
\]

In particular, for every u in the original low spectral band,

\[
 \|P_{\rm coh}Au\|^2
 \ge\|\eta_{R_N}u\|^2
       -(2N^{-8}+C_BN^{-5}\ell_N^{-1})\|u\|^2.
\]

The coherent line may be a linear combination of different Gaussian vectors. It is not declared Gaussian or an exact common kernel. Its projection is used only as an observable, not applied to a slow differential equation.

## Remaining target

The formerly uncontrolled cancellation of the retained E+D sum is closed at the displayed scale, with an explicit rank cost. The exterior coefficient must also concentrate where the sixteen frozen lines nearly agree.

Two decisive issues remain. First, norm capture does not prove that a hypothetical point state has nonzero exterior norm at those radii. Second, the controlled unprojected slow energy does not automatically control the slow form after P_coh; its moving derivative, connection, and actual source still require analysis. The shrinking spatial tube is not asserted to survive a nonlocal fast projection.

The original finite-mass positive point-spectrum existence question therefore remains open. No exact eigenstate sequence or uniform massive-window exclusion is claimed.

## Record

The two work notes contain the full frozen-symbol, Clifford contraction, parity, domain, rank, and Gram arguments. The [source ledger](source.md) pins every inherited map and separates the original form statement from the projected observation. Only this new attempt directory is written. There is no numerical example, rank scan, routine executable certificate, or separately commissioned independent review in this batch.

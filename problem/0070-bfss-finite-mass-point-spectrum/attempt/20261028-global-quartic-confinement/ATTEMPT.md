# Global quartic confinement and exponentially weighted fast-tail source

**Goal.** Decide the finite strictly positive accumulation question for the exact positive point spectrum of the original relative SU(N) BFSS Hamiltonian under the scaling 2N epsilon.

**Route.** Replace annular potential observation by a globally damped exponential estimate on the complete spectral range; convert it into positive-radius and differential control of actual bad fast coordinates; use the resulting quartic moment to improve the true spectral-window graph budget.

**Status.** New analytical derivations recorded, without a separate independent review. The interrupted proposed attempt was absent from the inspected remote main; this is a new publication, not a claim that its missing blob was recovered. The original point-spectrum question remains open.

**One-sentence conclusion.** The entire low spectral window is exponentially confined in the global scalar V/sqrt(1+r^2), with no upper position moment or radius cutoff; this yields exponentially small actual fast-gate source rows with every fixed radial weight and a rank-explicit O(N^(3/2)) damped graph budget.

## Main result: no annulus and no position moment

For the original physical Hamiltonian, or a canonical product with total rank budget at most N, set

\[
 \rho=(1+r^2)^{1/2},\quad
 \kappa_N=4\sqrt{2N(N^2-1)},\quad
 P_E=\mathbf1_{[0,E]}(H),\quad C=\kappa_N+E+\tfrac1{32}.
\]

Let I_C(t)=0 for t<=C and I_C(t)=integral_C^t sqrt(1-C/s) ds for t>C. The [global observation theorem](work/global-quartic-observation.md) gives

\[
 \boxed{
 \left\|\exp\!\left(\frac{I_C(V/\rho)}{2\sqrt2}\right)P_E\right\|^2
 \le e^{2/(3\sqrt2)}(1+2C^{2/3}).
 }
\]

Its explicit upper-tail consequence is

\[
 \|\mathbf1_{\{V/\rho\ge C+s\}}P_E\|^2
 \le e^{2/(3\sqrt2)}(1+2C^{2/3})
 \exp\!\left[-\frac{\sqrt2}{3}\frac{s^{3/2}}{\sqrt{C+s}}\right],\qquad s>0.
\]

A second version has constant prefactor:

\[
 \left\|e^{(V/\rho-8C/3)_+/4}P_E\right\|^2\le2.
\]

These are operator estimates on the entire spectral range, including continuous packets, all rotation types, and both parities. They use neither a selected zero state nor any intrinsic fixed-rank threshold constant.

For E=B/(2N), every fixed tau>1 consequently satisfies

\[
 \|\mathbf1_{\{V\ge\tau\kappa_N r\}}P_E\|
 \le C_{B,\tau}e^{-c_\tau\sqrt{N(N^2-1)}}
\]

at large rank, over the whole configuration space. The source's corresponding upper-potential theorem was restricted to a fixed natural-radius annulus. This extension is the main advance of the batch. It confines a quartic-to-radius variable, not the position radius itself.

## Actual fast-tail source and derivative

For the original ordered root split, the actual gap g_j>=r/(16N^(3/2)) and off-block radius tau_j imply V>=g_j^2 tau_j^2/2. On r>=1 and tau_j>=b this gives

\[
 r\le A_{N,b}(V/\rho),\qquad A_{N,b}=512\sqrt2 N^3/b^2.
\]

With T=8C/3 and L=R/A_{N,b}, the [fast-tail theorem](work/fast-tail-source.md) proves, for s>=0 and L>=max(T,4s),

\[
 \left\|\left(r^s\mathbf1_{\{r\ge R,\tau_j\ge b\}}a_jP_E\right)_j\right\|^2
 \le2R^{2s}e^{-(L-T)/2}.
\]

The original scalar partition is summed before taking norms, so there is no chart-count loss. Differentiating the actual ordered spectral projection also pays the new fast-gate row:

\[
 \left\|\left(r^s\mathbf1_{\{r\ge R\}}
 [Q_\alpha,\zeta(\tau_j)]a_jP_E\right)_j\right\|^2
 \le4(1+4096N^3)R^{2s}
 e^{-(R/A_{N,1}-T)/2}.
\]

The [differential tail theorem](work/differential-fast-tail.md) additionally proves

\[
 \|\rho^{-1/2}e^{(V/\rho-T)_+/4}\nabla P_E\|\le4\sqrt C,
\]

and, on the same bad-fast region with L>=max(T,4s+2),

\[
 \left\|\left(r^s\mathbf1_{\{r\ge R,\tau_j\ge b\}}a_j\nabla P_E\right)_j\right\|^2
 \le16\sqrt2 C R^{2s+1}e^{-(L-T)/2}.
\]

This gives every fixed positive radial moment of the removed norm and gradient without a positive input moment. The unprojected local curvature tail is also integrable with an explicit exponential bound.

At the mass scale, this particular root fast-tail mechanism is exponentially small above a sufficiently large fixed multiple of N^(9/2). The spectator-adapted version, with delta=1/(8 sqrt(N)), has scale N^(11/2) on a genuine low spectral subspace of the entire product. These are not new floors for all terms of the complete forest construction; its good-fast, connection, and propagation terms remain separate.

## A better true-window graph budget

The [spectral graph theorem](work/spectral-graph-budget.md) gives the explicit bounds

\[
 \|(V/\rho)P_E\|\le\tfrac{19}{6}C,
 \qquad \|\Delta(\rho^{-1}P_E)\|\le12C,
\]
\[
 \|\Delta(\rho^{-1}u)\|^2+4\|(V/\rho)u\|^2
 \le(16C)^2\|u\|^2,\qquad u\in\operatorname{Ran}P_E.
\]

The apparent ambient-dimension cost from differentiating rho^(-1) is paid by Hardy applied to rho^(-1/2)u, not by an assumed position moment. At E=O(N^-1), this improves the previous O(N^2) graph budget to O(N^(3/2)).

For the unchanged common-radius quartic gate Phi_epsilon of the preceding attempt, the new input budget gives

\[
 \|\rho[H,\Phi_\epsilon]P_E\|\le\tfrac83\epsilon C,
 \qquad
 \|\rho^2(1-\Phi_\epsilon)P_E\|
 \le2^{-11}\epsilon^2 C/N^2.
\]

Thus its weighted Hamiltonian error is O(epsilon N^(3/2)), and its two-radius norm loss is O(epsilon^2 N^-1/2), on a true mass window. Its source remains exactly Phi h+[H,Phi]u; the changed vector is not declared to keep exact spectral support.

## What remains

The retained set contains the unbounded commuting valleys and the good-fast interacting channels. The global theorem applies to both atoms and continuum and therefore does not, by itself, distinguish them. It supplies no new upper growth estimate for the earlier intrinsic curvature calibrations.

The next concrete use is to replace the actual polynomial bad-fast rows in a complete source calculation by these exponential norm and differential bounds. The other source rows, root-core capture, nonlocal hard-current order, and good-channel propagation still have to be controlled. No complete massive-window exclusion or exact positive eigenstate sequence has been established.

The standalone global observation and fast-tail proofs do not depend on the preceding exact cubic-endpoint argument. Only the displayed improvement for the earlier quartic gate uses that gate's separate analytic interface.

## Record

The four proof notes and [source ledger](source.md) contain the full scalar absorption, domain, derivative, and rank accounting. This batch has no numerical matrix example, rank scan, executable certificate, or separately commissioned independent audit. Publication checks are operational, not mathematical certification.

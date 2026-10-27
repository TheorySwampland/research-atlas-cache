# Batch 015: an explicit quantum lower threshold, not another unevaluated test

Date: 2026-10-28. Continue the existing attempt from remote main `2d2bfc3e3546dbc78fc9fd1231966ae08b6742a0`, retaining its already published batch 014. Source main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is changed.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** This batch evaluates, analytically and uniformly in angular weight, one of the two inputs needed for the binding comparison: a lower sector threshold. It does not obtain a trial below that threshold or construct a positive SU(3) eigenstate.

## A model-specific estimate with no unspecified child constant

The [new proof](../work/su2-color-averaged-threshold.md) works with the full physical SU(2) form, all 48 Majoranas, both parities and every allowed ordinary rotation type. The finite fermionic slice-weight bound is 6. Its complete fermionic Spin(9) Casimir is bounded by 78. The previously proved full Yukawa bound gives the explicit coefficient c=8 sqrt(3).

For a child ordinary weight mu, let L=8+max(0,ceil(mu_2-6)). Averaging the transverse oscillator inequality over **every** color direction yields

\[
\boxed{q_2[\psi]\ge\left(\frac12-\frac23z^2\right)\|\nabla\psi\|^2
+(Lz-8\sqrt3)\int |X||\psi|^2,\qquad 0<z<\frac{\sqrt3}{2}.}
\]

The new resource accounting is exact: the mean transverse derivative projection is at most two-thirds of the full kinetic gradient, while the mean length of Xn over the color sphere is at least |X|/2. No largest-color chart, omitted derivative of a chosen direction, or selected Clifford state is used. Both coefficients can be positive whenever mu_2>14, giving an explicit complete-sector confinement statement.

Combining the radial Hardy constant 625/4 with the independent angular estimate gives

\[
\|\nabla\psi\|^2\ge\left[\frac{625}{4}+
\bigl(\sqrt{C_2(\mu)}-\sqrt{78}\bigr)_+^2\right]
\int |X|^{-2}|\psi|^2.
\]

Only the radial derivative pays the Hardy term; the angular derivative pays the Casimir term, so the kinetic form is not double counted.

The proof then explicitly optimizes the remaining scalar kinetic split. For t>14, define

\[
\begin{gathered}
c=8\sqrt3,\quad L_t=8+\max(0,\lceil t-6\rceil),\quad
z_t=\frac{c+\sqrt{c^2+6L_t^2}}{4L_t},\\
A_t=\frac12-\frac23z_t^2,\quad B_t=L_tz_t-c,\quad
D_t=\frac{625}{4}+\bigl(\sqrt{2t^2+12t}-\sqrt{78}\bigr)_+^2,\\
\mathcal T(t)=\left(\frac{27}{4}A_tD_tB_t^2\right)^{1/3}>0.
\end{gathered}
\]

For **every** complete physical child sector with mu_2>=t, one has e_2(mu)>=T(t). The estimate is valid at finite weight and is uniform over unbounded mu_1. Its large-t coefficient is 3^(4/3)/4 times t^(4/3); the exact displayed formula, not an asymptotic without an error bound, is the usable threshold input. The proof also gives an explicit upper bound on mu_1 for all such child labels below a prescribed energy, making that angular candidate set finite without an unspecified cutoff constant.

## Transfer to the actual high-superspin SU(3) problem

The source exterior comparison is a separate inherited premise. Its ordinary-sector equality identifies the full SU(3) essential bottom with the infimum over complete 2+1 child channels. Orthogonal branching forces mu_2>=rho_3-2 for an ordinary parent type rho. A positive superspin lambda sector has ordinary constituents in F_16 tensor V_lambda, each with rho_3>=lambda_3-2.

Using these two distinct finite Clifford shifts, the new bound gives

\[
\boxed{\inf\sigma_{\rm ess}(h_{3,\lambda})
\ge\mathcal T(\lambda_3-4)>0,\qquad\lambda_3>18.}
\]

This is a lower bound for the actual superspin multiplicity operator, conditional on the **full-operator** exterior theorem, not a replacement of that theorem by a channel-model threshold. Its value is now given by radicals and one integer ceiling. There is no unknown C, c, C_0 or whole-band moment C_M in that value. The source exterior proof has not been independently re-audited.

The exact-sector trial families from batches 010 and 013 now have a specific comparison number in these labels. What remains is the noncircular upper inequality: a genuinely nonzero physical trial whose complete Rayleigh quotient is below T(lambda_3-4). This batch does not satisfy it. The lower bound is not sharp, so a failed comparison against it would not rule out binding below the true threshold.

## Research decision and boundary

This closes a quantitative lower-threshold input rather than adding a further generic detection interface. The next priority is a model-specific compact-core trial upper bound, with exact physical labels and nonzero normalization. The source's principal-embedding and four-color leading-order failures are recorded and should not simply be rerun. The global SU(3) moment constant, source-input complement, core-tail incidence, and allowed threshold-flux blocks remain separate open obligations.

There was no new example, numerical spectral calculation, research script or independent audit. Targeted internal checks were restricted to the new color averaging, derivative allocation, fermionic weight/Casimir normalization, scalar optimization, domain closure and two label shifts. The old reports, scripts and source repository were not modified. The planned publication is a leased main update, with no new temporary branch; no branch deletion is claimed.

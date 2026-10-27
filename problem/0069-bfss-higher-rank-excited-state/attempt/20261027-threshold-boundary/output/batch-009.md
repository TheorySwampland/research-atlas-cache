# Batch 009: complete-multiplet alignment and a finite positive binding test

Date: 2026-10-28. Continue the existing attempt after [batch 008](batch-008.md), published at `3829b8a45a863b7fc1aec96371b5248f61be640d`. The BFSS source is read-only and pinned at `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is modified.

**The original all-rank positive point-spectrum assertion remains unresolved. No trial satisfying the new binding inequality, numerical sector threshold, physical exclusion interval, or new higher-rank eigenvalue is obtained.** This batch is analytic; it adds no illustrative spectral calculation or physical numerical example.

## A local residual retaining all sixteen supercharges

The [complete-charge note](../work/complete-charge-matching.md) replaces a single-spinor residual by a Hilbert--Schmidt map U from a fixed irreducible 256-dimensional Clifford module F into the full physical Hilbert space. The auxiliary form is

\[
\mathfrak l_a[U]=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_\alpha U-aU\gamma_\alpha\|_{\rm HS}^2,\qquad a>0.
\]

The auxiliary factor organizes whole multiplet maps; it is not a change to the physical BFSS Hamiltonian. The form is local, closed, and invariant under the diagonal Spin(9) action R_N(g)U V_F(g)^*. Every physical Clifford component and every auxiliary column is retained.

After the canonical positive-energy factorization H=1_256 tensor h, the exact extended operator is

\[
\boxed{\mathcal L_a\simeq
\bigoplus_{k=0}^{16}
\left[(\sqrt h-a)^2+\frac{ak}{4}\sqrt h\right]^{\oplus\binom{16}{k}},}
\]

with the separate physical ground contribution equal to a^2. The k=0 branch is the exact normalized-charge intertwiner space. All other branches obey the explicit universal lower bound

\[
\boxed{\mathcal L_a\ge\frac{15a^2}{64}(1-P_{\rm match}).}
\]

This is an algebraic alignment gap, not a claim that the original Hamiltonian has a gap at a^2. The matching branch may still carry continuum spectrum.

On that branch, the local diagonal Spin(9) representation is exactly the physical superspin representation. Thus a sufficiently low extended residual spectral vector in a specified diagonal label has the correct physical superspin, although an arbitrary finite trial vector need not. This avoids inserting H^{-1/2} into the trial-space construction; the nonlocal matching projector is used only in the proof and is not commuted through cutoffs.

The entire sixteen-charge residual of a finite Hermite trial fits in two extra output shells. A stack of sixteen full rectangular matrices, scaled by 1/4, gives its exact Gram. The averaged scalar IMS identity and the finite-ball high-frequency estimates from batch 008 retain their constants. Diagonal symmetry can be imposed before forming the finite trial Gram; its whole output must still be included. The unadapted auxiliary fiber is 256 times larger, so no computational speedup is claimed.

## A finite positive certificate, conditional on an actual sector essential gap

The [binding note](../work/multiplet-binding-certificate.md) assumes an independently valid full-operator threshold

\[
\inf\sigma_{\rm ess}(h|_{\mathcal M[\lambda]})\ge T_\lambda>0
\]

in the actual physical superspin sector lambda. For 0<a<sqrt(T_lambda), the local extended problem in the corresponding diagonal label has essential spectrum above

\[
b_a(T_\lambda)=
\min\{15a^2/64,(\sqrt{T_\lambda}-a)^2\}.
\]

Consequently, if an actual normalized full physical trial map in that diagonal sector has a certified residual bound

\[
\boxed{\mathfrak l_a[U]\le q<b_a(T_\lambda),}
\]

then the original BFSS Hamiltonian has a positive eigenvalue in

\[
\boxed{[(a-\sqrt q)^2,(a+\sqrt q)^2]\subset(0,T_\lambda).}
\]

Both ingredients are essential: the alignment gap removes the unwanted auxiliary branches, and the physical sector threshold removes the matching continuum. A purely channel-model threshold cannot replace the full-operator input. An r-dimensional trial space below this threshold produces at least 256r physical eigenvectors in the displayed energy interval, not necessarily at one energy.

This is a finite positive test once its inequalities are actually certified. It does not require the unevaluated whole-band moment C_M or a shrinking-penalty limit. It is not a universal finite test for embedded eigenvalues without a sector gap.

The best analytic choice of center for a fixed valid T is

\[
a=\frac{8\sqrt T}{8+\sqrt{15}},\qquad
b_a(T)=\frac{15T}{(8+\sqrt{15})^2}.
\]

No BFSS matrix or threshold number was substituted into this expression.

For rank three, source `low-rank-superspin-channel.md`, equation (11a), supplies an inherited qualitative full-operator threshold for lambda_3>6. That research proof is not independently revalidated here, and its constants have not been made numerical. Its distinct channel-model equation (11) is not used as a substitute. At ranks without a positive sector threshold this finite positive route does not apply; a uniformly compact full-multiplet residual sequence remains a separate sufficient route. Neither a successful finite trial nor such a sequence has been produced.

## Verification and remaining task

Internal analytical checks covered the average and cross-term factors, the reversal of the right Clifford action, the dimension-one joint characters on End(F), the gap minimum, the physical zero-energy contribution, the exact diagonal/superspin identification, proper spectral preimages below the threshold, two-shell full outputs, form-domain zero extensions, and the 256-fold conversion between multiplicity maps and physical states. No numerical example, independent audit, or formal proof verification was performed.

The immediate mathematical target is now a quantitative full-operator sector lower threshold and an explicit symmetry-adapted variational upper bound below the displayed margin. The older core-tail, full-source-complement, and allowed threshold-flux questions remain open. An unevaluated certificate is not an eigenvalue result.

## Branch cleanup status

The eight temporary branches for this attempt were matched to merged PRs #1--#8, and their current heads agree with the recorded merged PR heads. The current connector exposes branch creation/update but no deletion action; the available browser is read-only, and a direct read-only Git transport test failed because the container cannot resolve github.com. **No branch deletion was performed.**

The exact pending inventory is in [branch-cleanup-pending.json](branch-cleanup-pending.json). The operational [cleanup script](../script/cleanup-branch.sh) verifies that each squash merge is retained by current main, checks every expected branch SHA, and uses one atomic leased deletion transaction. Its default is a dry run; `--apply` requests deletion. Only shell syntax was checked in this session; the remote operation was not run. This is repository maintenance, not a research example.

This batch is prepared for a leased update of main without creating another temporary branch. The final conversation reports the actual publication result separately.
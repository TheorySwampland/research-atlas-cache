# Batch 014: variational threshold separation and a noncircularity test

Date: 2026-10-28. Status: analytic research direction and exact variational deduction, not a BFSS binding theorem.

## The decisive inequality

Fix a reducing positive superspin sector with self-adjoint multiplicity Hamiltonian h_lambda and actual full-operator essential threshold T_lambda>0. Let E_lambda be the matching projection from the exact Clifford filter. The preceding graph-core result establishes that the filtered finite Hermite images are form-dense in this sector. Therefore their variational infimum is exactly inf sigma(h_lambda|positive spectral space), provided the latter is interpreted on the positive spectral sector. This density assertion is a completeness theorem, **not** an independent estimate that this infimum lies below T_lambda.

If one can produce any physical gauge-singlet, exact-sector trial with
0 < ||u||^2, <u,H u> < T_lambda ||u||^2,
and u orthogonal to the kernel, then the min-max principle supplies a positive discrete eigenvalue below T_lambda. The trial may be a filtered finite seed, but need not be; a simpler intrinsic sector trial is preferable because H^8 filtering amplifies high energy.

## A useful quantitative split

For any normalized trial u and any exterior radius R, let chi_R and xi_R be a scalar IMS pair with chi_R^2+xi_R^2=1. For the Hamiltonian form the kinetic localization cost is (1/2) int (|grad chi_R|^2+|grad xi_R|^2)|u|^2. If an actual exterior lower bound q[xi_R u]>= (T_lambda-epsilon_R)||xi_R u||^2 holds and a core lower estimate q[chi_R u]>= E_core(R)||chi_R u||^2 is available, then

q[u] >= E_core(R)||chi_R u||^2+(T_lambda-epsilon_R)||xi_R u||^2-IMS_R[u].

This is a lower bound, not a variational upper bound. It cannot prove binding. A proof of binding requires an explicit upper trial construction with a strictly negative energy difference to T_lambda. The gap cannot be obtained by reversing this inequality or by replacing the full threshold with a channel-model threshold.

## An intrinsic trial target

One possible noncircular mechanism is an attractive effective interaction in a 2+1 channel after retaining the complete fast-mode projection and its Berry connection. In relative radius r, a normalized channel ansatz with internal state phi and radial envelope f has an energy comparison of the form

q_3[I(phi f)] - e_2(phi)||I(phi f)||^2
= (1/2)||grad f||^2 + <f,V_eff f> + Err_fast[f].

For this identity to be useful, all omitted fast states, color gauge constraints, rotation labels and the actual physical metric must be included in Err_fast. A negative right-hand side **relative to the actual sector threshold** is sufficient for binding only when e_2(phi) equals or exceeds a certified lower bound on that threshold in the appropriate direction. A negative comparison with an arbitrary child energy does not suffice.

The centrifugal contribution is positive and may dominate any weak attractive tail. A trial family supported at r~R has kinetic/centrifugal cost of order R^-2, so a potential correction of order R^-3 with bounded coefficient cannot alone force binding as R tends to infinity. This scaling obstruction is an immediate reason to seek either a compact-core well, a genuine R^-2 attractive coefficient overcoming the angular barrier, or an independent mechanism.

## Research decision

The complete Clifford/superspin filtering algebra and finite matrix certification are now adequate as *detection interfaces*. Further generic finite-dimensional certificates are deprioritized. The next substantive target is a model-specific, signed variational estimate in an actual SU(3) high-superspin sector together with a quantitative full-operator essential lower threshold. A secondary route is to study the core-tail amplitude for a genuinely nonzero overlap, without confusing that overlap with positive binding. Independent audit of inherited proofs is deferred unless a specific inconsistency emerges.

No new eigenvalue, certified threshold, or physical numerical example is asserted.

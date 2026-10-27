# Batch 011: bounded spectral regularization of the exact superspin filter

Date: 2026-10-28. This is an analytic continuation of batch 010. No physical positive eigenvalue is proved.

## The new observation

The batch-010 polynomial filter is Z=H^8 E on the extended physical multiplet-map space, where E is the orthogonal projection onto the two extreme even-Clifford characters, with zero action on the physical ground space. Z is local but unbounded and strongly weights high energies. The operator E itself is bounded, commutes with H and the diagonal Spin(9) action, and can be approximated strongly without requiring a polynomially growing spectral weight.

For s>0 define the bounded regularized filter

R_s = (s/(H+s))^8 Z = (sH/(H+s))^8 E.

The equality holds first on a polynomial core and then by bounded extension via the joint spectral calculus. Its norm is at most s^8. It preserves exactly the same two extreme Clifford characters, kills all nonmatching characters and physical zero modes, and intertwines diagonal Spin(9). Unlike Z it is not local: this is a bounded conceptual/variational filter, not a new finite-band matrix formula.

To recover E itself, use the alternative regularization

E_{epsilon,s} = ((H+epsilon)/(H+s))^8 E, 0<epsilon<=s.

For fixed epsilon,s it is bounded, commutes with H and symmetries, and its action on a matched spectral vector is the scalar ((t+epsilon)/(t+s))^8. If epsilon=s it equals E exactly, which is only a tautological spectral definition, not a computational construction. More usefully, for a compact energy window 0<delta<=H<=M, the bounded R_s filter has strictly positive scalar weight (st/(t+s))^8, so it does not lose any spectral atom in that window. This does not establish a uniform lower bound without a positive delta.

## Energy quotient and the fundamental obstruction

Let U be any finite-norm extended seed, v=EU and let mu_v be its nonnegative H-spectral measure. Then

||R_s U||^2 = int (st/(t+s))^16 dmu_v(t),
< R_s U,H R_s U > = int t(st/(t+s))^16 dmu_v(t).

The normalized energy is their ratio whenever the denominator is nonzero. The weight w_s(t)=(st/(t+s))^16 is increasing in t, hence Chebyshev's covariance inequality gives

< R_s U,H R_s U >/||R_s U||^2 >= <v,Hv>/||v||^2

whenever both sides exist. Thus bounded resolvent regularization alone does not remove the upward-energy bias. This explicitly rules out treating R_s as an automatic binding mechanism.

A genuinely decreasing bounded spectral multiplier, such as exp(-t/T), could lower the energy quotient, but constructing it from the local polynomial filter entails nonlocal functional calculus and an independently certified physical energy bound. The projection E is also nonlocal. No finite-computation shortcut follows.

## A stronger abstract no-go for a symmetry-only binding proof

On a fixed matched superspin multiplicity space, the full BFSS Hamiltonian is 1_F tensor h, with h an arbitrary nonnegative self-adjoint operator as far as the Clifford and rotation algebra alone is concerned. For any threshold T>0, one may take h to be multiplication by t on L2([T,infinity)) with a fixed Spin(9) representation, and define all 16 supercharges as gamma_alpha tensor sqrt(h). This representation has the exact charge algebra, all the symmetry covariance and the same even-Clifford filter, yet has no spectral value below T and no point spectrum. Hence neither the exact filter nor the algebraic alignment gap can, by itself, force a bound state. The missing input must be a model-specific dynamical estimate comparing the actual sector energy with its genuine essential threshold.

This is a logical countermodel, not a BFSS numerical example or an approximation of the BFSS operator.

## Next research target

Return to a model-specific variational inequality in a high-superspin SU(3) sector, with a certified full-operator essential threshold and an explicit trial energy. A proof of the strict inequality, rather than further algebraic filtering, is required. No extra numerical examples are introduced.

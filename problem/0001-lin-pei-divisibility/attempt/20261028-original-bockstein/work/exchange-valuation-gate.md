# Quartic exchange: exact dyadic valuation gate

Continuation, 2026-10-30. This is a new arithmetic reformulation of the already proved full Ward identity in exchange-trace.md; it is not a proof of its missing congruence.

Retain the original dyadic DVR R, its fraction field K, the original physical dual and clearing, and the hard branch n odd, D=2d with d odd. Put e=v_pi(2), A_n=sum_{m=1}^n sigma_1(m)dim V_{n-m}, d_i=dim V_i, and Z=Z_n(Xi_4). The original selected cap requirement is

 (1/2)Z + nD(d_2-d_1)/12 + d_1 A_n - d_1D/24 - nD^2/4 in 4R.

Substituting D=2d and multiplying by 2 (as an equivalence in K, **without** replacing the original cap threshold) gives the exact condition

 Z + nd(d_2-d_1)/3 + 2d_1 A_n - d_1d/6 - 2nd^2 in 8R.       (1)

Equivalently, the single actual quartic trace must lie in the affine coset

 Z in d_1d/6 - nd(d_2-d_1)/3 - 2d_1 A_n + 2nd^2 + 8R.       (2)

The right-hand side has dyadic valuation -e unless d_1 is divisible by 2: all other displayed terms are in R, while d_1d/6 has valuation v_pi(d_1)-e. Thus if d_1 is odd, the original exchange requires Z to have precisely the same fractional leading class as d_1d/6; **integrality of Z would contradict the selected cap**, rather than prove it. If d_1 is even, the right side is integral but the full 8R residue remains to be computed. For ramified R, “odd” here means d_1 is a 2-adic unit, and 8R means valuation at least 3e.

The state Xi_4 is obtained from the original weight-two coevaluation by integral modes, so if its actual original coevaluation clearing has valuation h, then Z lies in pi^{-h}R. In the d_1 odd case (2) forces h>=e. This is a necessary conductor bound, not permission to enlarge the original clearing. In the d_1 even case, no universal divisibility follows merely from this conductor bound.

This makes the next calculation sharply testable: compute the *actual* original trace Z_n(Xi_4) modulo 8R, including its fractional leading term, from the full physical dual. Neither the current Casimir trace alone nor a generic quasiprimary one-point modular argument determines that residue. The skew linear landing Y-K(Y) in 2o(P) and all incoming correction rows remain independent requirements. The scalar sphere identity W_n=beta_n q_omega+d_2 Bsel remains an obstruction to the desired ordinary-sphere half-character. Universal T_2 integrality and 12|nD remain open.

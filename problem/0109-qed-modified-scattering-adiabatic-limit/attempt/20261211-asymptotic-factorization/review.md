# Review record

Working, 2026-12-12 UTC. The review is mathematical and internal to the attempt. A search for a counterexample and a consistency check have weaker force than proof verification. No formal verification has been performed.

## Version and convention

* The [version ledger](source.md) separates the merged official entry from two superseded statements. The counterexample in the previous local unit depends on a support condition the merged entry excludes.
* The explicit fermionic convention is (S1) and its extraction exponent in [scheme.md](scheme.md). The prescription immediately following (2.3) in Duch v2 identifies the signs by ordinary Wick expansion. The sentence on even arguments at that point cannot in general be used to drop extraction signs after taking separate left derivatives. The separated-point test at the end of the scheme proof documents the distinction. The main result uses the graded product compatible with A.1, A.4 and ordinary contraction.
* The algebraic sign checks use the Krein commutator, both positive cutoff Coulomb signs, opposite intertwiner Coulomb signs, the positive scalar Weyl exponent and the corrected Dirac and ghost conventions. The Ward coefficient in the question is used rather than the prefactor of N.W in Duch v2.

## First review pass

The draft at `2e21a08` covered all four clauses. The first pass assigned separate readers to the normalization and single line, photon bounds, large-position estimates and final comparison. The points below identify the requested checks and the subsequent changes.

| Interface | Review finding and response |
| --- | --- |
| A.5, A.9 and A.10 | Expanded the Grassmann translation formula into an explicit sign for ordered left derivatives. Recorded the scalar contact cancellation in the next Ward step. No new mass-shell derivative is used. |
| (L3) and (L7) | Fixed the positive exponent independently of the finite derivative orders, recorded center-frequency decay, and placed the symmetric replacement of the cross contraction **after** recombination on the causal patch. Parity at fixed rest momentum and two transfer derivatives control the apparent finite local term in (L8). |
| (N1) | [The joint-test proof](photon.md#joint-tests-and-positivity-of-the-envelope) specifies a positive envelope after contraction, the order of taking suprema, choice of centers and dimensions of the windows. Fixed-total Schur is applied to that envelope. A family of bounds on signed operators alone would be insufficient. The optional stronger angular estimates in neutral.md after (13) are not dependencies. |
| (P1)–(P3) | The charged endpoints within a cell must remain a summed two-ended kernel. Isolated fermion contractions were excluded from the assertion. In the detection refinement the first edge uses the full coarse cell's lower depth, since this cell can be much wider than the auxiliary boxes. |
| (P4)–(P6) | Gave a second argument fixing the internal positions of each final group and dilating only centers. It keeps the numerical distribution order \(N_0\) independent of the number of integrations by parts. The large massive terms in this proof retain their true phases and never see Schur spectator replacements. |
| (T2) | Ordinary coarse derivative bounds are stipulated for full Schwartz rapid tails. On the main terms all time parameters are independent and give simultaneous Fourier decay, permitting absolute integration in the exposed transfers and removal of the energy windows. The proof records the inverse-product order, the finite receiving seminorms and the slack between producing and receiving momentum cutoffs. A point-ray Coulomb multiplier never acts on a bad packet. |
| (T4)–(T6), (V2)–(V7) | Separate sign recomputation gives \(W-W^{\rm op}=-2i\,\mathrm{sgn}(x^0)D\). The logarithmic derivatives involve the future and past halves, respectively. The two commutators with the sector pulse cancel the two classical insertions in (V6). The free BRST commutator gives the plus \(e\) in (V7). |

These checks have not supplied external validation. The interfaces most sensitive to an error are the uniformity of the photon induction in all of the relative apertures, the retention of the actual massive terms in the dilation argument, and propagation of packet errors on the one-sided timelike comparison. A final check should track the same kernels through all three steps.

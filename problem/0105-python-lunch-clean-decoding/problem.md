# 105. Python's Lunch and optimal clean decoding

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-105) · [Operational formulation and audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-python-lunch-2026-10-25.md) · [Admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/susskind-atlas-admission-audit-2026-10-25.md)

Stable problem ID: 105. Refined, reviewed and admitted 2026-10-25. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

## Selected target

For an independently specified microscopic family with one semiclassical Python's Lunch, establish the optimal gate cost of clean, state-independent decoding of the chosen whole code from the accessible boundary:

\[
\log C_N^{\mathrm{clean}}=\frac12\Delta S_N+o(N)
\quad\text{in probability}.
\]

The complete chosen operational contract is [PL-clean in the formulation record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-python-lunch-2026-10-25.md#fixed-operational-contract). It fixes logical, constriction and bulge registers \(a_N<c_N<b_N=O(N)\), a known subexponential-size encoder over \(\{H,T,T^\dagger,\mathrm{CNOT}\}\), the exact polar isometry of its postselected block, a polynomial budget of initially clean ancillas, and uniform operator-norm decoding error \(10^{-2}\). Work qubits must be returned to zero on the code. Each use of the encoder is charged gate by gate; classical preprocessing is free. The decoder has no complementary boundary, quantum advice or postselection.

The target requires high-probability near-isometry and a matching leading exponent, with \(\Delta S_N=(b_N-c_N)\log2+o(N)\) established independently from the geometry. It also fixes a margin below general isometry-synthesis saturation. These conventions select a coherent isometry task; they do not assert equivalence to arbitrary CPTP recovery.

**Scope:** conditional single-lunch version / candidate formalization of the physical reconstruction conjecture. A microscopic family must be supplied without defining it by decoder hardness.

## Why the statement remains B

**Precision B.** Five choices still affect truth and physical scope:

1. The microscopic theory or regulated model, states, energy/code windows and ordered limits.
2. The physical code basis and effective boundary register, including the charged cost of compression and exterior transformations.
3. The actual encoder ensemble and an independent geometry/entropy assignment for the same realizations.
4. Uniform factorization errors relating the physical encoding to the stated polar isometry.
5. The physical typicality prescription and validity of the selected single-lunch surfaces.

The known amplitude-amplification construction gives an upper-bound route. The new content would include a matching lower bound against all allowed circuits exploiting the known encoder. An oracle search bound or exclusion of polynomial time does not establish the required exponent. The optional exact random-postselection test in the linked record is **unnumbered**; its A-grade toy formulation is not transferred to this physical entry.

## Baseline and literature status

[Brown–Gharibyan–Penington–Susskind, 1912.00228, §§4.1–4.4](https://arxiv.org/html/1912.00228) supplies the construction and identifies the missing optimality argument. [Twirled Perfect Tensor Networks, 2605.23670v2](https://arxiv.org/html/2605.23670v2), §§3–6 and Appendix A, supplies useful factorization conditions and limitations involving local costs and maximal isometry complexity. These are included in the contract and receive no credit as a future advance.

The [October 25 audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-python-lunch-2026-10-25.md#current-literature-baseline-and-status-audit) also separates refined QES selection, correlation tests and Wigner-negativity calculations from this clean-decoder lower bound. The source-supported parent remains open, while the selected physical family is incomplete. The canonical status is therefore **Open in source; formulation incomplete**.

## Current significance

These estimates assume a complete affirmative result for the same independently justified physical family and charged dictionary. **†** marks dependence on the remaining formulation.

**Pure theoretical physics: Tier 2, lower†.** This would give a controlled physical example in which a geometric entropy barrier predicts optimal coherent recovery cost. The restricted task and single-family scope reduce the advance from a full reconstruction principle. **Plausible range: Tier 3 upper–Tier 2 upper; low confidence.**

**Mathematics: Tier 2, lower†.** A matching nonuniform circuit lower bound would establish substantive information beyond the known amplification upper bound. Its strength depends on the eventual model and assumptions. **Plausible range: Tier 3 upper–Tier 2 upper; low confidence.**

A faster decoder in a family meeting the independently fixed physical conditions would constrain the exponent at that scope. Failure to construct an admissible family, an easy stabilizer example or a toy-model counterexample alone would not have that consequence. The record separately assesses negative and toy-only outcomes.

The next step is to select and verify one physical encoder/dictionary family before seeking its lower bound. Existing [holographic entropy-cone entry #46](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/46-covariant-holographic-entropy-cone.md) addresses entropy inequalities, not this operational cost.

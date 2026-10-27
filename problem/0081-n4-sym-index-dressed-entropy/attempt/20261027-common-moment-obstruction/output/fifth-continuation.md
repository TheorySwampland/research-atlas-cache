# Fifth continuation: computable convex dual and full-force certificate

Date: 2026-10-28. The original local coefficient-window dressed-entropy proposition remains unresolved. This batch changes only the existing attempt.

## Result

On the unchanged closed box of four independent physical phases of half-width $10^{-6}$ around $(0.3209109977740863,-1.6732632256093569,-1.6732632256093569,-1.6732632256093569)$, with the original fixed one-nome moduli, the complete real pressure now satisfies
\[
2.06147<V(\omega)<2.06176.
\]
Every actual eigenvalue measure with complete energy $E\ge2.06$ has $|z_1|\in[0.923,0.938]$ and complete imaginary-force square $L>16$. These statements do not assume the measure is an equilibrium or even.

Using the existing admissible contour at $\epsilon=10^{-5}$, including the full remainder and SU scalar, gives
\[
\boxed{|\mathcal I_N(\omega)|\le
\exp\{N^2[V(\omega)-8\times10^{-5}]+187N+185\},\qquad N\ge2.}
\]
The combined numerical signed pressure cap is $2.06168$. The previous real-pressure cap was $2.0712$, and the previous conservative signed decrement was $6.7\times10^{-8}$. The new decrement is more than one thousand times larger. These are fixed-modulus canonical statements, not an improvement of the original coefficient-window upper benchmark $8.133312$.

## Mechanism

A finite nonnegative trigonometric dual polynomial supplies more than a lower bound on the fixed-first-moment penalty: exact square completion controls the weighted distance of **every** trial moment sequence from a finite reference sequence, including the infinite positive tail. This converts the previously structural one-dimensional reduction into an evaluated certificate.

The verifier uses 23 degree-48 rational dual polynomials. Each is certified on the entire eigenangle circle by an outward grid calculation plus a second-derivative interpolation remainder. It then covers the entire first-moment interval by 1000 rational panels; only 15 panels can have energy at least 2.06. An all-mode nearest-neighbor bound controls the full imaginary force on those panels.

A separate manifestly positive degree-254 Jackson-kernel mixture supplies the real-pressure lower bound. Its higher moments vanish exactly, so its energy uses the complete physical source with no discarded tail. This is not a lower bound for the signed integral.

The accompanying theorem also proves equality of each finite convex dual with its finite moment minimization, monotone convergence to the full fixed-first-moment penalty, and uniform convergence on compact first-moment intervals. The executed bounds require only feasible dual polynomials, not numerical optimality of a solver.

## Verification

[Full proof](../work/fiber-dual-force.md), [source and limitation record](../work/fiber-dual-source.md), [integer data](../script/fiber-dual-data.json), [verifier](../script/fiber_dual_certificate.py), and [executed output](fiber-dual-certificate.json) are preserved. The exact verifier completed with PASS using the unchanged interval source module, whose Git blob is checked at runtime. Reproduction:

```sh
uv run --no-project python script/fiber_dual_certificate.py
```

No floating result enters a proof assertion. The finite arithmetic certificate does not replace the analytic proof of the dual inequality or the inherited contour theorem. No external independent review is claimed.

## Remaining target

The canonical bound is still above the gravitational comparison near 0.306827, and the phase box does not cover the whole physical fugacity torus. The universal dressed coefficient-window equality is neither proved nor refuted. Next useful work is to combine this certified high-energy moment localization with sharper finite-displacement contour energy, rather than treating the much improved infinitesimal decrement as sufficient by itself.

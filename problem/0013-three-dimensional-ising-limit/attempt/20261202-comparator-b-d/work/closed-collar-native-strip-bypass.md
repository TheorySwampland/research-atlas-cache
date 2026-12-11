# Native bypasses of fixed cap strips

A literal division into narrow coordinate strips does not produce the [strip phase quotient](closed-collar-strip-phase-transfer.md): a single native cluster cannot be assigned separate phases in two strips. Here the probability of this obstruction is estimated under the actual tilted endpoint, without needing an odd-cluster tail bound for the compensated reference.

## Logarithmic scale lower bound for the global test

In a flat part of a cap, take a rectangular patch with order \(R\) rows and order \(R\) columns. Divide columns into fixed coordinate strips of integer width \(w\). Assume the native \(V\) path can run one layer inside the representative half at undeformed native strength, with a positive-strength native edge to each of its two end sites on the cap. This is available for the compensated flat-cap path: only first-layer in-plane edges are weakened, not the bonds used in this detour. Work away from the facet boundary. For any interior strip and any one row, prescribe a path of length at most \(w+O(1)\) from a cap site on one side to a cap site on the other, with the middle part in the undeformed layer. Thus the endpoint contacts are in nonadjacent strips.

Prescribe the two physical spins at every representative path vertex to be \((+,-)\); this puts the entire path in the \(V\) label with one common sign. Bounded physical degree and interaction strengths give conditional probability at least \(c_0^{\,2(w+O(1))}\), even after fixing all exterior physical spins. Given the physical spins, the required native bonds are independent, each open with probability at least \(p_0>0\): the endpoint tilt multiplies the spin law, not these conditional native trials. These claims apply before grouping auxiliary links. Equivalently use independent uniform seeds for the native trials. The event of the prescribed spins and small seeds therefore has conditional probability at least \(c_1e^{-C_1w}\) given exterior data off the row support. It implies an actual \(V\) component bypass of the strip. No closures at its boundary are needed.

Use \(c_2R\) disjoint rows for each tested strip. For any strip, conditional lower bounds can be iterated after failures in earlier rows, since each prescribed event uses only that row's spins and seeds. Hence
\[
    \mathbb P_*(\text{some interior strip has no such native bypass})
    \le C R\,\exp[-c R e^{-C_1 w}].
\]
This is uniform in the finite hosts containing the displayed supports. In particular for \(w\le (1-\delta)\log R/C_1\), every interior strip of the fixed mesh has a native bypass with probability at least \(1-C R e^{-cR^\delta}\). Taking a union over even polynomially many predetermined meshes only changes the prefactor. This rules out a literal global decomposition keeping all native contacts and requiring no returns across a whole strip. It does not rule out source-dependent cuts or show that the bypassing clusters carry window weight; a path in a strip of \(O(\log R)\) can remain entirely away from both buffered windows.

## What can survive arbitrary bypasses elsewhere

In an actual phase quotient, it is enough that one source strip \(u\) lies inside a chord-free interval whose only exit phase vertices are \(l,r\); the other window is outside. The rest of the quotient may have arbitrary chords of arbitrary signed strength. Conditional on those exterior phases, let \(A,B\) be the signed \(\tanh h\) products from \(u\) to \(l,r\). Summing the interior one-dimensional chain gives
\[
    \mathbb E[\epsilon_u\mid\epsilon_{\rm ext},\omega,\eta]
       =\frac{A\epsilon_l+B\epsilon_r}{1+AB\epsilon_l\epsilon_r}.
\]
This follows by reducing the two half-chains to the effective couplings \(\operatorname{atanh}A,\operatorname{atanh}B\) and evaluating the resulting field at \(u\). Its absolute value is at most \(|A|+|B|\), by the signed product inequality in the ring case. Thus on any orbit event with these two transfers small, the physical moment bound gives Ward cost at most \(2Rs_Fs_G\sup(|A|+|B|)\), regardless of how the exterior is wired. The finite-energy estimate above means the interval must be chosen in a quotient that is already adapted to the *native clusters carrying the source*, not merely by demanding two clean geometric cuts across all contacts.

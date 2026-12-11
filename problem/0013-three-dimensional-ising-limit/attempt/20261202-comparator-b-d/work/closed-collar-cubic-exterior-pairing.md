# A cubic port term needs a paired exterior connection

The [three-port counterexample](closed-collar-three-port-hidden-dipole.md) leaves a cubic term even after exact matching of all three linear coefficients. For an isolated such patch and a zero-field ferromagnetic exterior, the response of this term can nevertheless be paid using exterior two-point functions: in addition to reaching a port, the exterior must pair the other two. This is a criterion on the actual separation *outside* the eliminated patch.

## An exact exterior formula

Let the traced patch weights be \(W_\pm(s)=E(s)\pm b\,s_1s_2s_3\), with \(E\) positive and invariant under simultaneous spin flip. Use the free exterior law \(\mu\), including its couplings between the ports if present, but not \(E\). Let \(G=\sum_y g_y V_y\) be a magnetic window off the patch. Spin flip makes the partition factors at the two endpoints equal to \(\mu(E)\), hence
\[
   \langle G\rangle_+-\langle G\rangle_-
    =\frac{2b}{\mu(E)}
       \sum_y g_y\,\mu(V_yV_{x_1}V_{x_2}V_{x_3}).
\]
This keeps the full traced even factor in the denominator and does not require it to be a ferromagnetic reweighting on the ports. Only the exterior before multiplication by the traced weight must be ferromagnetic and zero field.

Write \(A_i=\{y\leftrightarrow x_i,\ x_j\leftrightarrow x_k\}\) in its free FK graph, where \(j,k\) are the other two ports. The four-spin expectation is precisely \(\phi_\mu(\bigcup_i A_i)\): the four marked sites must occur with even multiplicity in each FK component. The three events can overlap only when all four sites are in one component. Thus the formula equals \(\sum_i\phi_\mu(A_i)-2\phi_\mu(\text{all four joined})\). In particular an exterior where its three ports are always in three different components transmits **no** cubic magnetic response, regardless of the strength of the one-port response.

## A two-point budget in the exterior

Put \(C_\mu(x,z)=\mu(V_xV_z)\) and \(M_i=\sum_y |g_y|C_\mu(y,x_i)\). The finite-volume zero-field switching identity writes the connected four-spin function (four-spin expectation minus the three Wick products) as \(-2C_\mu(y,x_1)C_\mu(x_2,x_3)\) times the probability that the two paired-source currents intersect. It is nonpositive; for absent paired-source weights the inequality follows by positive-bond approximation. This yields
\[
 \big|\langle G\rangle_+-\langle G\rangle_-\big|
 \le \frac{2|b|}{\mu(E)}
        \sum_{i=1}^3 M_i C_\mu(x_j,x_k).
\]
The factors demand both a route into the window and a second port-to-port route: estimating only the largest \(M_i\) discards the gain. With \(g_y\ge0\) one also has the lower test for any \(i\), by the second Griffiths inequality:
\[
 \big|\langle G\rangle_+-\langle G\rangle_-\big|
 \ge \frac{2|b|}{\mu(E)}
     C_\mu(x_j,x_k)\sum_y g_y C_\mu(y,x_i).
\]
So a strongly joined pair genuinely leaves an order-one conversion factor, rather than just weakening this upper bound. For fixed labels/even spins and an exterior even probe \(F\) measurable in those data, the bounds may be averaged with \(|F|\) in the same actual outer law whenever the conditional exterior really is zero-field ferromagnetic. This is an isolated insertion test; it does not assume the hybrids of a simultaneous reversal of other patches retain that property. At Ward scale the needed small quantity is the magnetic-mass-weighted exterior pairing budget, not just a low density of cubic patches.

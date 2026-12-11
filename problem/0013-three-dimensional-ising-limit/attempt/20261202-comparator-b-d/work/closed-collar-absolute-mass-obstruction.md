# A local obstruction to absolute paired mass matching

Opposite cap contacts give a difference of source masses in the [paired-leaf transfer](closed-collar-signed-native-shortcut.md). The smoothness of the physical window does not give a small **absolute** difference of the two native cluster masses. A local wiring argument in the actual tilted law shows why: either cap contact can be made to carry the accessible exterior window mass while the other is isolated, at a uniformly bounded price.

## Exterior mass and two local wirings

Fix a bounded lattice half-box \(D\) at a flat cap. On its cap face take the consecutive sites \(x_-,v,x_+\) away from its lateral corners. The half-box can be chosen so removing the other two of these sites leaves each \(x_\pm\) connected by native \(U\) edges to every interior boundary entrance. For example a rectangular half-box of depth at least two has this property: from \(x_\pm\) first go one layer inward, then route in the intact interior layers, and exit at the desired boundary vertex. The excluded cap sites are not entrances to the exterior of \(D\). This uses the uniform positive \(U\) coupling of the flat compensated path, including its bonds on the cap face. Let \(f\ge0\) be the underlying site weight of an even magnetic window supported off \(D\). Set \(M_\pm=\sum_{z\in C^U(x_\pm)} f_z\), with an empty cluster for the wrong label.

Reveal exterior physical spins and native bonds with both endpoints exterior. For the outside \(U\) graph, let \(H\) be the largest \(f\)-mass of an exterior component touching an entrance to \(D\), or zero if none. The number \(N\) of exterior entrances is bounded independently of \(R\) and the host. Any native component from a root in \(D\) consists, outside \(D\), only of exterior components touching these entrances, including when it exits and returns to \(D\) repeatedly. Thus \(M_-+M_+\le 2NH\) for every completion.

If \(H>0\), choose an entrance to a maximizing exterior component by a fixed rule. Make \(x_-\) and \(x_+\) both \(U\) and the middle site \(v\) a \(V\). Prescribe the physical spins on a short \(U\) path from \(x_-\) to the entrance, with the same sign as the exterior entrance. Open its bonds; close every other native edge with an endpoint in \(D\). The resulting masses are exactly \((H,0)\). The mirror choice of active root, using a new path to the **same** exterior entrance and the same middle label, gives \((0,H)\). No reflection symmetry of the exterior or of its probability law is required. Bounded physical interactions make the prescribed spin patterns uniformly likely given the exterior spins. Revealing exterior native bonds does not change the interior conditional spin law, since their trial probabilities depend only on the already revealed exterior spins. Given the spin assignment, all prescribed interior and crossing bond openings and closures have a uniform joint lower probability by independent native Edwards–Sokal trials. Thus each wiring has conditional probability at least \(c>0\) in the actual tilted endpoint.

## Consequence for the Ward estimate

Write \(L=\{x_-,x_+\in U,\ v\in V\}\). Conditional on the exterior, both positive and negative parts of \((M_--M_+){\bf1}_L\) have expectation at least \(cH\). In particular
\[
    \mathbb E_*[|M_--M_+|{\bf1}_L\mid{\rm ext}]
    \ge 2cH
    \ge (c/N)\,\mathbb E_*[M_-+M_+\mid{\rm ext}].
\]
Here the comparison concerns the raw native cluster masses, not the total auxiliary response after all other contacts are integrated. It holds for a window at arbitrary macroscopic depth because the rewirings preserve the selected exterior component. Consequently even a nearest-neighbor pair of cap roots on opposite sides of the same \(V\) port has no extra \(R^{-1}\) gain in this absolute mass bound. The paired transfer can still be small **after signed averaging**: both signs can occur without changing the accessible external mass. The next estimate should keep the signed covariance with the odd-window transfer, or identify a symmetry matching the weights of the two local wirings. Neither follows from the uniform lower bounds on their probabilities.

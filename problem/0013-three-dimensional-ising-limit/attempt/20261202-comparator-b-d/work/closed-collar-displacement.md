# Sharp transport cost of a spherical Ward collar

The [thin-collar energy test](closed-collar-mixture-energy.md) permits long return jumps. They are not just a feature of the cyclic-string example: the optimal jump scale is of order \(R/w\) when the collar has lattice width \(w\). There is also a sharp bound on the **aggregate** displacement through the collar, not just on its maximum.

In lattice units prescribe \(\pi(x)=x+e_1\) on \(|x|\le R\) and \(\pi(x)=x\) on \(|x|\ge R+w\) for a bijection of the cubic lattice, \(1\le w\le cR\). Put \(C=\{x:R<|x|<R+w\}\). For any such bijection and \(p\ge1\),
\[
 \sum_{x\in C}|\pi(x)-x| \ge cR^3,\qquad
 \sum_{x\in C}|\pi(x)-x|^p \ge c_p R^{2+p}w^{1-p}.
 \tag{1}
\]
In particular \(\max_C|\pi(x)-x|\ge cR/w\). These lower bounds hold for every realization and therefore after averaging any mixture of admissible rewires.

For each of at least \(cR\) half-integer planes \(x_1=s+1/2\) with \(|s|\le R/4\), at least \(cR^2\) interior sites cross forward by the prescribed shift. Finite-support bijectivity forces equal forward and backward counts at each plane. Every backward mover starts in \(C\). A point that moves backwards by \(d\) in the first coordinate pays for at most \(d\) of the selected planes. Sum the reverse counts, then apply Hölder on the \(O(R^2w)\) possible collar starts. This gives (1) without any restriction on individual jump lengths.

## Matching upper bound and exact separated Ward probe

For \(w\) larger than a fixed lattice constant we can attain \(\max_C|\pi(x)-x|\le C_0 R/w\) with the same prescriptions. In continuous lattice units take a radial cutoff \(u\) equal to one on the ball of radius \(R+4\), zero outside radius \(R+w-4\), with \(\|\nabla u\|_\infty\le C/w\). Set
\[
 v(x)=\tfrac12\nabla\times\big(u(x)(e_1\times x)\big).
\]
This field is divergence free, \(v=e_1\) in the inner region, zero in the exterior, and \(\|v\|_\infty\le C(1+R/w)\). The time-one flow sends each unit cube centered at \(|x|\le R\) exactly to its translate, and leaves cubes at \(|x|\ge R+w\) fixed. The flow preserves volume. As in the [exact collar construction](closed-collar-rewire-ward.md), intersections of flowed cubes with target cubes form a doubly stochastic matrix on a large finite box, identity near its boundary. By Hall's condition it has a support matching. Each matched pair of cube centers has distance at most \(\|v\|_\infty+\sqrt3\), giving the claimed displacement. Exactly prescribed rows have a single nonzero entry and so are enforced by every matching. Together with \(|C|=O(R^2w)\) this gives the matching upper order in (1). The inverse and the negative translation have the same displacement bounds, and the removed and added bond endpoints stay in the collar with a fixed lattice margin. At bounded widths admitting the cyclic-string construction, thickening by a fixed number of lattice spacings gives the same order \(O(R)\).

In physical units with mesh \(1/R\), the optimal displacement scale is \(1/w\). Hence a mesoscopic \(1\ll w\ll R\) permits an exact microscopic Ward reference with vanishing physical interaction range, unlike fixed-width cyclic strings. Nevertheless its range in lattice units must diverge. The [energy separation](closed-collar-mixture-energy.md) still applies to raw densities; the construction does not bound their signed difference or the mixed response of their linearized energy insertion. In particular a proof using a fixed-range native shear cannot obtain that operator merely by taking this thin-collar rewire literally.

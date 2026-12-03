# The 23 fusion and 6789 interval residues agree at their corner

The physical 6789 interval wall meets the already normalized 23 fusion wall at a transverse corner. This gives a consistency check between two boundary constructions, rather than another normalization using only the interval side. In the reduced contour gauge the ordered \(H\)-then-\(F\) scalar is \(+1/660960\); reversing the ordered normal wedges reverses the sign.

## Geometry of the overlap

In the [interval fixture](exterior-physical-interval-wall.md) replace \(c_3\) by \((1-\delta)c_2+\delta c_3\) and, for the second normal, change the fourth entry of \(c_1\) to \(-h\). Let \(F\) be the target 23 quotient minor with the normalization of \([2369]\) on this reference section. The exterior \(69\) minor there is a positive unit, so \(F\) is a smooth local defining function for the same quotient wall. The exact slice has \(H|_{\delta=0}=216h\) and \(F=87\delta\). Thus \(H,F\) are independent at the corner. Along the slice positive small \(h,\delta\) have nonnegative lifts: the four-inside minors are zero or \(h\) times nonnegative inside triples; mixed minors are either strict at the corner or \(\delta\) times functions strict there. At \(F=0\) the [two-sided-anchor theorem](interior-pair-fusion.md) forces literal positive fusion for every nonnegative lift and gives degree one.

On \(H=0\) the reference inside rank is three and the exterior rank is two. The fiber line moves in their intersection, generated at the fixture by \(W=3E-V\). In the inside basis \(c_1,c_2,c_4\) the coefficients of \(W\) at \(c_1,c_4\) are \(6,17/2\), so the oriented quotient determinant of \(23\) is a positive combination of the inside triple determinants \(123,234\). The other vanishing triple \(235\) is also redundant: the \(c_1,c_4\) coefficients of \(c_5\) are \(1,2\). These are strict coefficient tests, stable under small changes on the rank-three wall. Every other nonstructural inequality is strict at the corner. The interval therefore collapses precisely at \(F=0\) on this patch.

## Cancellation at the singular affine root

Use \(A=D_1,\ B=D_2,\ T=D_9\). On \(H=0\) the inside row block modulo the fixed row \(\kappa_I\) has rank three near the fixture. Its unique row relation lifts to one affine condition for the inside rank to remain three. All four-inside minors are multiples of this affine function, with neither \(A\) nor \(B\) identically zero as a function of the fiber. Hence the \((1,2)\) affine determinant and its Cramer numerators vanish along the whole \(H=0\) hypersurface. The normal test gives
\[
 \det\partial(A,B)/\partial(t_1,t_2)=-279936h\quad(\delta=0),
 \qquad \left.\frac{\det\partial(A,B)}{H}\right|_{\rm corner}=-1296 .
\]
The determinant is \(H\) times a unit, so both canceled Cramer quotients are regular near the corner. For \(F=0,H\ne0\) this is the unique fusion lift: proportionality forces \(A=B=0\) and those equations have a unique affine root. It follows that \(T\) at the extended affine root is divisible by \(F\). At the corner \(T/F=5/9\), a unit. The passive factors \(Q,D_3,D_4,D_8\) there are \(1,6,3,51\).

The remaining five affine determinants are units. Only terms \((1,4)\) and \((2,8)\) have a zero passive factor, \(B\) and \(A\) respectively. On \(H=0\) this factor vanishes identically by the common inside affine condition, and its quotient by \(H\) is a unit at the fixture, as checked in the replay. Thus the sum has only the two simple divisors \(H,F\) there, with its double coefficient coming solely from \((1,2)\).

## Comparison with the fusion form

The 23 residue agrees with the transported normalized source fusion form on the previously proved open fusion patch. This equality of rational forms extends on the same fusion component: its source is parameterized by the fusion ratio and retained planes with exterior rank two (an irreducible rank-stratum chart), and the map is degree one. On the fusion locus \(c_3=t c_2\) with \(t>0\), the augmented \(H\) is a positive unit times the retained minor \([1245]\). After deleting the fused label it is a single cyclic facet of the retained Grassmannian; the exterior insertion factors are strict. Consequently the \(F\)-first second residue is the normalized retained source residue transported through the degree-one map. Because the two target divisors are transverse and simple, the two normal orders anticommute, so this supplies the normalized \(H\)-first second residue as well.

In the pinned reduced gauge the \((1,2)\) term gives the reciprocal of \(1296(5/9)\cdot1\cdot6\cdot3\cdot51\). Independently on the \(H=0\) line, the slopes at the two colliding factors \(T,s\) are \(6120,-2\) and \(|A_2|=648\); their gap divided by \(F\) tends to \((20/6120+2/432)/87\). The [exact check](../script/check-fusion-interval.py) derives both values \(1/660960\) and checks all other affine terms for the stated local pole orders. No complete list of 6789 boundaries is inferred from this overlap.

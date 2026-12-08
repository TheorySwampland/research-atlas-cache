# Fixed-range Ward rewiring changes a positive fraction of a minimal collar

The [optimal-width construction](closed-collar-displacement.md) gives a fixed-range spherical rewire with \(w\asymp\sqrt R\). At that width, it cannot be implemented by changing only an area-order set of bonds. For every fixed maximum bond length \(L\), a rewire at that width must remove \(\Omega_L(R^{5/2})\) original bonds, as seen by counting just the image of the axial edge family. Thus the fixed-range rewire at its thinnest width changes a positive fraction of the collar volume.

## Axial counting

Let \(\pi\) be as in the displacement estimate, and take \(L\) to bound the image length of every original nearest-neighbor edge. Write \(d(x)=\pi(x)_1-x_1\). Outside the collar and the inner ball the displacement is zero, and an outward nearest-neighbor path of length \(O(w+1)\) from a collar site to the fixed exterior gives
\[
  |d(x)|\le C(L+1)(w+1)
\]
there. Assume \(C(L+1)(w+1)\le R/16\), increasing \(C\) if necessary. For each integer \(s\) in \([R/4,R/2]\), at least \(cR^2\) inner sites with \(x_1=s\) cross the plane \(s+1/2\) forward. Bijection and finite support require just as many backward crossings. Each backward origin is in the collar with \(R/4\le x_1\le 9R/16\). Summing the crossing counts over \(s\) gives
\[
 cR^3\ \le\ \sum_{\substack{x\text{ in collar}\\R/4\le x_1\le9R/16}}(-d(x))_+ .
 \tag{1}
\]
The restriction to a band away from the equator matters. On each axial line with transverse coordinate \(x_\perp\), the part of the collar in this band contains at most \(C(w+1)\) sites. Indeed any two of its axial coordinates \(t<t'\) satisfy \((t'-t)(t'+t)\le(R+w)^2-R^2\), with \(t'+t\ge R/2\).

Along the same line run forward from a site with \(d(x)<0\) to the fixed exterior. A step \(x\to x+e_1\) whose image is still nearest-neighbor has \(d(x+e_1)-d(x)\le0\). A step whose image is not nearest-neighbor has upward increment at most \(L-1\). Thus \((-d(x))_+\le(L-1)N(x_\perp)\), where \(N(x_\perp)\) counts all axial steps on that line with non-nearest-neighbor image. Combining this with (1) proves, for \(L>1\),
\[
 \sum_{x_\perp}N(x_\perp)\ \ge\ \frac{cR^3}{(L-1)(w+1)}.
 \tag{2}
\]
The argument also rules out \(L=1\). These are distinct **added non-nearest-neighbor edges**, by injectivity. In a finite box containing the rewire, total edge count is unchanged, so at least the same number of original nearest-neighbor bonds are removed, though the removed bonds need not all be axial. For \(w\asymp\sqrt R\), (2) matches the collar-volume upper bound in order. To count lost axial bonds in the original labeling, apply the same argument to \(\pi^{-1}\) in the reflected coordinate direction, provided its bond range is also bounded. The optimal-width construction bounds both ranges.

## A uniform cost along the ferromagnetic interpolation

Let \(A\) be the plus log-bond score, and \(f(t)=\log\langle e^{tA}\rangle_0\) for the straight coupling path in the [folded curvature test](closed-collar-folded-curvature.md). Any constant in \(A\) is immaterial here. On the union of the original and rewired bond graphs, degree is at most twelve. From the non-nearest-neighbor added edges select an induced matching of size at least \(c\sum N\) in this union graph: greedily retaining one edge removes only the edges touching its endpoints or their neighbors, a bounded number. Conditional on all spins except the chosen endpoints, the pairs are independent at each \(t\in[0,1]\). For each pair the part of \(A\) depending on its two spins \(s_1,s_2\) is \(\beta_c s_1s_2+b_1s_1+b_2s_2\) up to a constant. Every one of the four pair states has conditional probability at least a uniform constant, since the degree and couplings are bounded. With the uniform distribution on the four states the variance of this polynomial is at least \(\beta_c^2\), by orthogonality of the three nonconstant monomials. Taking the infimum over constants in the squared-deviation formula for variance therefore gives a positive uniform lower bound for each actual conditional variance. Total variance yields
\[
 f''(t)=\operatorname{Var}_t(A)\ \ge\ \frac{c_\beta R^3}{(L-1)(w+1)}
 \qquad(0\le t\le1).
\]
The bound survives free exhaustion at each \(R\), since the score depends on finitely many spins. In particular the Hellinger log-affinity, \(f(1/2)-(f(0)+f(1))/2\), is bounded above by minus one eighth of this uniform curvature. At the minimum fixed-range width this strengthens the area-order affinity obstruction to \(\exp(-cR^{5/2})\) for each rewire of fixed range. It also identifies why the folded path cannot be treated as a small perturbation using the undifferentiated pressure: every configuration of this geometry has an extensive microscopic score variance even in the middle of the path. The remaining target is a signed **mixed** cumulant with buffered sources; this pressure estimate gives neither its sign nor its size.

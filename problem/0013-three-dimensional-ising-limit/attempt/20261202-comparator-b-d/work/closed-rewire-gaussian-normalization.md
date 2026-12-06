# The area-order closed rewire has the correct free-field stress response

The [area-optimal cubical rewire](area-optimal-closed-collar.md) has an exact continuum linear response in the lattice free-field comparator. In particular the corners, caps and diagonal return faces cause **no residual term** at the \(1/a\) normalization. The same geometric argument evaluates the entire leading Wick coefficient for the original Ising log-density score on a subsequence with a two-point limit. This checks the geometry before tackling the interacting connected response.

## A signed Dirichlet-form comparison

Let \(d(x)=\pi(x)-x\) denote the displacement in lattice units, as an integer constant on each cell of the fixed polyhedral partition after scaling. The actual boundaries can differ from the macroscopic ones by \(O(a)\). Each rectangular-loop corner belongs to one of its two incident sides according to the clockwise successor (it is not a third phase along a diagonal face). The boundaries including the two caps are a fixed finite list of planar faces, with integer normals, and \(O(a)\)-neighborhoods of their intersections contain \(O(a^{-1})\) sites. This follows directly from the four side inequalities in the loop construction. Write \(D\) for the resulting macroscopic, piecewise-constant displacement, equal to \(e_1\) on the inner cube and zero outside. For smooth functions \(u,v\) put
\[
 {\cal D}_a(u,v)=a\sum_{x,i}(u(a(x+e_i))-u(ax))(v(a(x+e_i))-v(ax)).
\]
The following limit also holds for \(a\)-dependent functions tending in \(C^3\) near the bounded support of the permutation:
\[
 \lim_{a\downarrow0}
 \frac{{\cal D}_a(u\circ\pi,v\circ\pi)-{\cal D}_a(u\circ\pi^{-1},v\circ\pi^{-1})}{2a}
 =
 \int [(-\Delta u)D\cdot\nabla v+(-\Delta v)D\cdot\nabla u]\,dx .
 \tag{1}
\]
Here \(u\circ\pi\) at \(ax\) denotes \(u(a\pi(x))\); the difference of forms only uses a bounded set.

Set \(w_\pm^u=u\circ\pi^{\pm1}-u\). The terms linear in \(w_\pm\) give (1) by discrete summation by parts: \((w_+^u-w_-^u)/(2a)\to D\cdot\nabla u\) almost everywhere, uniformly bounded, and \(-\Delta_a v\to-\Delta v\). This argument does not differentiate \(D\) pointwise at its jumps.

It remains to check the signed difference of the terms quadratic in \(w\). Away from face strips all gradients of \(w_\pm\) are \(O(a^2)\) by fixed translation, and their contribution after dividing the form by \(a\) is \(O(a)\). At an intersection of faces or an endpoint of a face, the gradients are \(O(a)\) on \(O(a^{-1})\) edges, again giving \(O(a)\). Consider the remaining flat part of one face with adjacent displacements \(d_l,d_r\) and primitive lattice normal \(n\). On that part, the actual two regions are separated at one integer threshold of \(n\cdot x\) (the boundary convention can put the threshold layer on either side). The scalar shifts satisfy
\[
 n\cdot d_l=n\cdot d_r.
\]
Otherwise the images of the two integer half-spaces overlap or leave an empty layer, contradicting bijectivity, as can be checked away from all other faces where bounded displacement prevents any outside preimage. For the inverse the threshold is therefore moved by that common shift and the two displacements are \(-d_l,-d_r\). Match positive and negative crossing edges by translating them by \(d_l\), which moves the threshold exactly. Discard the \(O(a^{-1})\) edges within fixed lattice distance of face endpoints. On each matched pair the leading gradient of \(w_+^u\) is \(a(d_r-d_l)\cdot\nabla u\), with sign set by edge orientation, and that of \(w_-^u\) has the opposite sign and \(O(a^2)\) error, since the pair is only \(O(a)\) apart. The two products thus differ by \(O(a^3)\) per crossing edge; \(O(a^{-2})\) edges give \(O(a)\) after the factor \(a\) in the form is canceled by its normalization. Noncrossing edges have \(O(a^2)\) gradients as before. This proves (1).

The argument also gives \(\operatorname{div}D=0\) distributionally (normal displacement agrees across every face, including the exterior boundary). Consequently one can add \(m^2u\) and \(m^2v\) to the Laplacians on the right of (1): the added terms integrate to \(m^2\int D\cdot\nabla(uv)=0\). This agrees with exact invariance of the lattice mass term under both permutations.

## Exact normalization for a lattice Klein–Gordon field

Use the lattice Gaussian of covariance \((-\Delta_a+m^2)^{-1}\) as an operator with the weighted counting measure \(a^3\), and action \(({\cal D}_a(\phi,\phi)+m^2a^3\sum_x\phi_x^2)/2\). Set \(u_a=(-\Delta_a+m^2)^{-1}f\) and \(v_a=(-\Delta_a+m^2)^{-1}g\) for sampled smooth compact tests. In dimension three this holds for \(m=0\) as well. For instance \(C^3\) convergence on compact sets for smooth extensions of these potentials follows by discrete Fourier inversion: periodize the Schwartz source transform and use the symbol \(4a^{-2}\sum_i\sin^2(ap_i/2)+m^2\) on the first Brillouin zone, bounded below by \(c|p|^2+m^2\); the latter inverse is integrable at zero and Schwartz decay gives convergence with any fixed number of derivatives. With \(L_\pm\) the exact Gaussian log-density changes, Wick gives the response of \((L_+-L_-)/(2a)\) as the negative of the left side of (1) evaluated at \(u_a,v_a\). By (1) this tends to
\[
 -\int (fD\cdot\nabla v+gD\cdot\nabla u)
   =\int (vD\cdot\nabla f+uD\cdot\nabla g),
 \qquad u=(-\Delta+m^2)^{-1}f,\quad v=(-\Delta+m^2)^{-1}g .
\]
For buffered probes the last expression is exactly the sum of the inner-source translation derivatives with the outer sources held fixed, with the same sign as the density rewire. For all higher smooth buffered Gaussian products, Wick inserts the same covariance derivative in every pairing, so the same result holds. This is a convergence of mixed responses; it does not assert sharp Euclidean flux \(L^2\) tightness.

## The original Ising Wick coefficient

Along an actual two-point convergent normalized subsequence define \(u_a^f(ax)=\chi_R^{-1}\sum_y G(x-y)f(ay)\), \(R=1/a\). Smooth extensions use \(u_a^f(z)=\chi_R^{-1}\sum_y G(y)f(z-ay)\) by translation invariance and reflection symmetry. Nonnegativity and the fixed-factor local susceptibility bound uniformly bound all derivatives on compact sets. The two-point limit identifies the distributional limit of each such convolution by testing against another smooth source (the lattice Riemann error is \(O(a)\) by the derivative bound). Thus the extensions converge in \(C^3\) on compact sets to \(u=K*f\), where \(K\) is the original normalized covariance distribution. With \(v=K*g\), the Ising log-density score's mixed Wick term has the exact asymptotic
\[
 \mathrm{Wick}_R(f,g)=
 -\beta_c\,\frac{\chi_R}{R^2}
 \left[\int ((-\Delta u) D\cdot\nabla v+(-\Delta v)D\cdot\nabla u)+o(1)\right].
\]
Indeed the signed graph form of the preceding note is \(-\beta_c(\chi_R/R^2)\) times the normalized form difference in (1). On a Coulomb tangent with \(K=c(-\Delta)^{-1}\), the bracket with its minus sign is \(c\) times the true Ward target. The factor \(\beta_c c\,\chi_R/R^2\) is explicit, not assumed to be one in the interacting model. On the branch \(\chi_R/R^2\to0\) this recovers the vanishing of the entire Wick coefficient. The free comparator passes with no dynamical remainder; the original model still requires the signed connected response at microscopic seam separation. This neither proves a separated four-point defect nor constructs an Ising stress tensor.

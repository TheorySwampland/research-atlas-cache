# The complete companion difference is a two-pin magnetization contrast

In the [centered bridge identity](centered-ward-bridge-weights.md), the same-side, opposite-side, and neutral contributions of an **even** transverse companion can be combined before estimating them. The resulting magnetization difference lives on one Ising graph and uses opposite pin values on the two sides of the candidate bridge. The only extra term is an explicit local parity difference. The reduction avoids conditioning on the exposed cluster \(U\).

## Exact signed reduction

Fix the original total odd support \(\omega\) of the finite two-current law with sources \((yz,\varnothing)\), and an odd candidate \(e=uv\) with anchor \(u\). The contribution is zero unless deleting \(e\) separates the forced odd source path. In that case remove \(e\), collapse the remaining odd components, and let \(K\) be the resulting optional quotient, retaining all other edges. Set
\[
 c=\cosh(2\beta_c),\qquad p=1-c^{-1},\qquad J=\tfrac12\log c .
\]
The support law conditional on the actual event \(\mathcal B_e\) is precisely FK on \(K\) conditioned on \(u\not\leftrightarrow v\): restoring \(e\) costs the constant cluster factor \(1/2\) on this event. Equivalently it is the Edwards–Sokal bond marginal of the Ising model on \(K\) with spins fixed to \(\sigma_u=+1,\sigma_v=-1\). Indeed the two pins have probability \(1/4\) of receiving their chosen colors if in distinct clusters and zero otherwise. Write \(m(w)\) for the pinned spin mean at a companion endpoint \(w\), identifying raw labels with their quotient vertices.

For an even companion \(f=uw\) let \(X_f\) be its centered excess from the bridge identity. Conditional on \(\omega,\mathcal B_e\), in the same-side case the edge off \(f\) already connects \(u,w\); hence opening \(f\) has probability \(p\) and leaves the bridge intact. This converts its excess \(-p\) to \(-(c-1)\) times the conditional probability of that case with \(f\) closed. In the opposite-side case \(f\) must be closed on \(\mathcal B_e\) and its excess is \(c-1\). The neutral case contributes zero. On the event \(f\) closed, the conditional cluster color expectation at \(w\) is \(+1\) on the same side, \(-1\) on the opposite side, and zero otherwise. Consequently
\[
 E[X_f\mid\omega,\mathcal B_e]=-(c-1)E_{+,-}[\sigma_w\mathbf1_{\{f\text{ closed}\}}]
 =-\frac{c-1}{2}\big[(2-p)m(w)-p\big].
 \tag{1}
\]
For the last step, \(f\) is closed with probability \(1-p\) if \(\sigma_w=+1\), and with probability one if \(\sigma_w=-1\), by Edwards–Sokal. Optional self-loops after collapse obey the same equality with \(m(w)=1\). For an odd companion \(f\), the displayed expression with \(m(w)=1\) equals \(-p\), whereas the true excess is \(-1\). The entire correction is therefore \(-c^{-1}\mathbf1_{\{f\in\omega\}}\).

For transverse companions \(f_\pm=uw_\pm\), put \(\lambda=(c-c^{-1})/2\). Constants cancel and the conditional complete signed difference is
\[
 E[X_+-X_-\mid\omega,\mathcal B_e]
  =-\lambda\,[m(w_+)-m(w_-)]
   -c^{-1}\,[\mathbf1_{\{f_+\in\omega\}}-\mathbf1_{\{f_-\in\omega\}}].
 \tag{2}
\]
This includes mixed inside/outside and mixed parity features, with no conditioning on the realized \(U\). Exchanging the sign convention for the anchor sends the pinned means to their negatives; the anchor here is always the \(+1\) pin.

Write \(G\) for the isolated zero-field pair function on \(K\), and \(g=G(u,v)\). Spin-flip symmetry gives \(m(w)=[G(u,w)-G(v,w)]/(1-g)\). Meanwhile the query-deleted FK comparison gives \(P(\mathcal B_e\mid\omega)=(1-g)/(1+g)\). Thus after multiplying (2) by the actual bridge weight, the spin contrast is priced by the mixed **difference of differences** of \(G\), divided by \(1+g\), not \(1-g\); the parity term still has the original bridge factor. These are well-defined on the forced-separated records, including where the optional coupling almost always rejoins the two sides.

## Local stability of the signed contrast

As an application of the pinned-spin formulation, suppose the two leaves have isomorphic radius-\(m\) rooted neighborhoods in \(K\) carrying the same pin values and the same parity term. It is enough that every nonpinned departure site at depth \(<m\) is a singleton forced component, of degree at most six; fixed pins can be deleted from the influence paths. Then the contribution in (2) is at most \(2\lambda(6\tanh J)^m\) in absolute value. To see this, condition on all spins outside the interiors of the two rooted neighborhoods separately and identify the interiors. With common pinned sites, changing one adjacent spin alters a heat-bath Bernoulli law at most by \(\tanh J\), uniformly in the other fields (the difference of the two shifted logistic curves is maximal at zero midpoint field). Couple the two stationary heat-bath samplers with a common uniform at every update. The stationary site-disagreement probabilities satisfy the sum-of-influences inequality at every nonpinned interior site and vanish at common pins. Iterate it \(m\) times from the root: a boundary discrepancy cannot be reached in fewer steps, and at each step the row sum along nonpinned sites is at most \(6\tanh J\). The remaining probabilities are at most one. This bound is uniform in the exterior spin conditions, so it applies to the pinned means of the original quotient by averaging. Here \(\tanh J=\tanh^2\beta_c\) and \(6\tanh J<1\) from the same critical-coupling upper bound already used for the [even exploration cutoff](ward-bridge-even-exploration.md).

The formula is valid for every original forced-separated bridge record; the exponential estimate needs the stated local geometry. It matches the two directions before estimating but does not show that typical records have paired neighborhoods, or that the projected parity term cancels across macroscopic cuts.

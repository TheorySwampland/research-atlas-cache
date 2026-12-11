# Exact removal of balanced cap branches in the actual conditional law

A [pendant end](closed-collar-conditional-pendant-imbalance.md) can leave a fixed fraction of a nominal dipole as a source field. There is also a class that can be removed exactly, at finite contrast and with no constraint on the magnetic mass attached to it: two field-bearing branches with the same native transmission to a common interior spin. The deletion must keep their scalar conditional partition factor.

## Two branches into one interior spin

Fix the actual labels and even spins. Assume two disjoint paths of native odd spins meet the remaining graph only at a common root \(z\), with no other odd edges out of the paths. Put fields \(t_+,t_-\) at the tips, no fields at internal path sites, and allow an arbitrary field and arbitrary further edges at \(z\). Set \(P_\pm=\prod_{e\in\mathrm{path}_\pm}\tanh J_e\). For either path, its zero-field interior law pinned at \(V_z=\sigma\) has tip mean \(P_\pm\sigma\), by the two-state transition for each bond. Multiplying by the tip field and summing its path spins therefore supplies the root factor
\[
    C_\pm\cosh(t_\pm)\bigl(1+P_\pm\tanh(t_\pm)\sigma\bigr),
    \qquad C_\pm=\prod_{e\in\mathrm{path}_\pm}2\cosh J_e.
\]
For \(t_\pm=\pm\theta b\), the effective root field is
\[
    k_z(\theta)=\operatorname{atanh}(P_+\tanh(\theta b))-
                \operatorname{atanh}(P_-\tanh(\theta b)).
\]
It vanishes identically at equal transmission, and in general obeys
\[
 |k_z(\theta)|\le
 \frac{|P_+-P_-|\,|\tanh(\theta b)|}
      {1-\max(P_+,P_-)^2\tanh^2(\theta b)} .
\]
Thus for the balanced patch the entire conditional law outside the branch sites, including the root, is independent of the fields of this pair, with the other fields held fixed. This also makes its own signed contribution to the derivative with a window off the branches exactly zero at each \(\theta\), even with arbitrary simultaneous fields elsewhere.

## A realized lattice pattern and its normalization

On a flat uniformly oriented cap take an odd-label row run of three sites, with equal bounding even spins. Require all native neighbors of either tip except the center to have even label. There is no constraint on the center's inward connections. The center has zero run field, both tip couplings to it coincide by translation along the flat patch, and the tip fields from this row are opposite; use a patch without a second oriented contrast at either tip. Prescribing this finite spin-pair pattern is uniformly positive conditional on exterior physical spins by finite energy. Hence it can occur even in a region chosen in advance without imposing any condition on the magnetic window or a connection to it.

More precisely, setting the two opposite fields to zero changes the conditional partition function by the factor \(\cosh^2(\theta b)(1-P^2\tanh^2(\theta b))\), which is independent of the remaining odd spins. Several disjoint balanced tip sets can be integrated simultaneously, even when their roots are connected. In the joint law with the actual even probe, keep the product of the scalar factors in the weight of each realized label and even-spin configuration, or work directly at the unchanged outer marginal. Dropping these factors and replacing that marginal by a newly normalized law is not the same reduction.

The geometric filter is a balance of path transmissions, not proximity of the ends or whether their component has a small window mass. The filter removes one class with no error but gives no suppression of the unbalanced contribution; that part still needs an estimate in the joint law.

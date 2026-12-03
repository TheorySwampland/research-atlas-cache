# Mixed-cut elimination at external corank one

At external corank one the [exterior reduction](exterior-amplituhedron-fiber.md) leaves only \(d=k-b\) real lift coordinates on either smooth ridge branch. This gives a finite target-only wall test. For the rank-four nine-point five-span branch, an actual generic wall must be detected by **one**, **two**, or **three** source minor inequalities. Merely finding a singular pairwise intersection of fiber lines is insufficient.

## Exact test and algebraic wall candidate

Choose a smooth rational local section through the exact-intersection incidence chart, not necessarily a nonnegative section. Keep only the \(d\) affine fiber coordinates that leave the \(b\) inside rows fixed. Write the sorted maximal-minor conditions as
\[
                    D_j(Y,t)=h_j(Y)+g_j(Y)t\ge0.
\]
Remove structural zero equations (identically zero throughout the chart, not only at a given \(Y\)). Include all other sorted source maximal minors; replacing them by cyclic minors at a degenerate fiber requires a separate argument. Fix the row-frame orientation on a chart by an inside minor and an exterior minor that have positive product at the point, and use that same orientation for the inequalities. Equivalently first use both orientations separately, then retain the one agreeing with the chosen positive lift. A different rational section just translates \(t\), changing \(h\) by a column combination of the \(g_j\)'s.

For **every** set \(J\) of at most \(d+1\) rows whose gradients have a minimal nonnegative linear dependence, write its unique normalized coefficients as \(\lambda_j>0\) with \(\sum_{j\in J}\lambda_j=1\). Require
\[
                       H_J(Y)=\sum_{j\in J}\lambda_j h_j(Y)\ge0.
\]
A zero gradient is a singleton with test \(h_j\ge0\). These conditions are necessary and sufficient for a nonnegative lift in the oriented chart. Necessity follows by summation. For sufficiency, if the inequalities are infeasible, Farkas gives a nonnegative normalized \(\lambda\) with \(\sum\lambda_jg_j=0\) and \(\sum\lambda_jh_j<0\). Minimize the last expression over the compact polytope of such normalized \(\lambda\)'s. An extreme minimizer has support whose columns \((g_j,1)\) are linearly independent, since a dependence permits perturbations in opposite directions within the support. On that support the matrix of the gradients has a one-dimensional kernel, and its positive generator is this minimizer. This gives the asserted witness of size at most \(d+1\). Translation invariance of the tests is immediate.

On an open chart where a tested set \(J\) has persistent rank \(|J|-1\) and constant coefficient signs, the relation is given by cofactors. Hence \(H_J=0\) is a determinantal target wall candidate, with no fiber variables. Choose any \(|J|-1\) independent gradient-coordinate columns and adjoin the column \(h_J\); its determinant vanishes exactly when \(H_J=0\). If all reduced tests at a point are strict, their finite minimum permits replacing every inequality by \(D_j\ge\epsilon\) for one positive \(\epsilon\). This follows from the same Farkas test, since every relation has coefficients summing to one; if there are no relations any positive epsilon works. A lift with all nonstructural minors strict fills an open target neighborhood by continuity in the rational section. Hence every reached boundary point has a zero-slack minimal relation, even when ranks jump there. The rank-drop locus alone does not establish a boundary: the newly available relations must still have zero slack.

In the two-dimensional case the three types are:
- **Singleton:** the gradient has become zero on the wall. For the 45 patch the minor vanishes identically on the wall as a function of the fiber, and the known positive exterior pair factor gives the separating target scalar.
- **Pair:** two opposite gradients bound a strip. The wall test is weighted strip width, not the determinant of the two gradients alone. At width zero, the corresponding coordinate is fixed.
- **Triple:** the cyclic minors of the \(3\times2\) gradient matrix have one strict common orientation for a positive relation. The test is the oriented \(3\times3\) determinant with \(h\) as last column. At zero slack the three lines concur and the lift is unique, as on the two [interior fusion patches](projected-proportional-wall.md).

## Local fiber collapse and which checks are still required

If a reached target has \(H_J=0\), **each** row in the positive relation vanishes on the entire nonnegative fiber. Indeed summands \(\lambda_jD_j\) are all nonnegative. Thus its affine dimension is at most \(d-|J|+1\). If the other nonstructural inequalities are strict at some lift, equality holds by varying inside the common affine zero set. This applies without requiring that the active equations visible at one vertex account for every fiber constraint.

This produces a finite exact computation for the next rank-four step: retain one representative per translated minimal relation, compute its target cofactor, and test which zero loci actually intersect the reached relative interior with other inequalities strict. It separates full-fiber, interval-collapse and point-collapse candidates before taking target residues. In particular an interval-collapse wall, if present, needs a normalization argument distinct from both the full-fiber 45 case and the point-collapse 23/34 cases. This reduction does not claim that all three types occur at generic walls or that the cofactor locus itself is always a real face.

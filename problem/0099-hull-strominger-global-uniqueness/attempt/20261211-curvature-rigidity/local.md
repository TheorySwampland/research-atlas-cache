# Local branch in the prescribed normalization

This note supplies the precise local input for [the gap theorem](gap.md), following [Wu, Section 4](https://arxiv.org/abs/2607.15804v1) and the [mixed regularities of the earlier attempt](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/local-boundary.md). There is a small target-space issue in the displayed definition of \(V(E)\) in v1. Its prose says tracefree, while the displayed integral condition would allow scalar multiples of the identity with a nonconstant mean-zero coefficient. The bundle block on pointwise tracefree inputs cannot be onto that larger space. The Atlas determinant condition gives a direct choice of the smaller target.

## Map

Use the notation of [the statement check](source.md). Fix \(0<\gamma<1\). Write \(\mathcal E\) for the real bundle of \(h_0\)-Hermitian, pointwise tracefree endomorphisms of \(E\). Let \(u\) be a real \(C^{2,\gamma}\) form of type \((1,1)\), \(\xi\) a real \(C^{3,\gamma}\) coexact one-form, and \(v\in C^{2,\gamma}(\mathcal E)\). Coexactness uses \(\omega_0\). Put
\[
 \omega_u=\omega_0+u,\quad h_v=h_0e^v,\quad
 \chi=\omega_0+(1+J)d\xi+aB_0(\operatorname{Tr}R_{\omega_u}^2-\operatorname{Tr}F_{h_v}^2).
\]
Here \(1+J\) on real two-forms is twice the \((1,1)\) projection. The curvature difference is exact by the fixed Chern classes. The background \(B_0\) is of order \(-2\) by its fourth order elliptic Green construction. All formulas extend to these Hölder spaces, for instance by smoothing in slightly lower exponents and using the elliptic estimates at exponent \(\gamma\).

Use the map
\[
 \left(\omega_u-\chi,\quad
 *_0 d(\|\Omega\|_\chi\chi^2),\quad
 e^{v/2}(i\Lambda_\chi F_{h_v})e^{-v/2}\right).
\]
On the open set where both forms are positive it is smooth into \(C^{2,\gamma}\) real \((1,1)\)-forms, coexact real \(C^{1,\gamma}\) one-forms, and \(C^{0,\gamma}(\mathcal E)\), respectively. Indeed, the determinant metric is fixed by construction with identically zero curvature. Conjugation identifies the two notions of self-adjointness. At a zero the first component enforces both anomaly and the prescribed class because \((1+J)d\xi\) is Aeppli-exact.

## Inverse at zero coupling

At \(a=0,u=\xi=v=0\) the three diagonal blocks are \(1\), \(2f_0\Delta_d\), and \(i\Lambda_0\bar\partial_E\partial_{h_0}\), with off-diagonal dependence only on \(\xi\). For the middle block put \(\beta=d\dot\xi\), \(w=(1+J)\beta\). The variation of the balanced four-form is \(f_0 *_0(-2w+(\Lambda_0w)\omega_0)\). On a Kähler threefold
\[
 *_0(J\beta-(\Lambda_0\beta)\omega_0)=-\omega_0\wedge\beta,
\]
as follows on primitive \((1,1)\)-forms, their trace part, and \((2,0)+(0,2)\) separately. The right hand side is closed. Applying \(*_0d\) to the variation thus gives \(2f_0 d^*d\dot\xi=2f_0\Delta_d\dot\xi\) on coexact forms. This block is invertible by Hodge theory, even with nonzero first Betti number. The last block is the connection Laplacian up to a positive constant by the Kähler identities and HYM. Its kernel on \(\mathcal E\) is zero by stability and simplicity. Both inverses act between the indicated Hölder spaces by Schauder theory.

The implicit function theorem gives solutions with distance \(O(|a|)\) from the reference in these spaces. They are smooth in space. Indeed they satisfy the contracted metric equation (5) of [comparison](comparison.md) with \(D_c\omega\) replaced by the anomaly expression, together with HYM. After raising or lowering indices and fixing the common sign, the second-order diagonal principal parts of these equations at \(a=0\) are scalar complex Laplacians on both metric matrices. The torsion square is first order in the metric, and HYM contains no derivatives of the base metric. The derivative of the quadratic curvature correction in the second jets is \(O(|a|)\) in \(C^{0,\gamma}\) along this branch. Thus this local second-order system is strongly elliptic in the relevant jet neighborhood. One may use the full metric on \(E\) in these local equations, including its scalar component. Applying interior Schauder estimates to difference quotients, with coefficients averaged along the segment of nearby jets, first gains a derivative and then iterates. This regularity argument concerns only the bounded local branch.

For the converse near the reference, \(P_0=1-B_0D_c\) is of order zero. A normalized solution gives \(P_0\omega-\omega_0\) real and Aeppli-exact, hence equal to \(2(d\xi)^{1,1}\) for a real one-form. Subtracting its closed Hodge summands makes \(\xi\) coexact. The calculation of the middle block recovers \(\xi\) uniquely with a gain of one derivative. Thus nearby normalized solutions are captured by the map. Local uniqueness and invariance under the compact background isometries and unitary lifts imply that the local pair is fixed by \(\mathcal G_D\), by taking a common invariant neighborhood in background norms. Consequently any other normalized pair for the same small \(a\) would give a distinct orbit.

# Lower-\(m\) exterior fibers on both ridge branches

The five-span and common-triple branches of the outer intersection contain lower-\(m\) amplituhedra in their actual geometry. On the exact-intersection strata there is a surjective projection to a product of an inside positive Grassmannian and an exterior amplituhedron. More importantly, a lift of a **fixed** target point has no remaining mixing parameters once its exterior lift is specified. The only freedom is a subset of the fibers of an \(m'=1\) projection on the five-span branch, or an \(m'=2\) projection on the common-triple branch. The subset is cut out by mixed minors; it need not equal the whole exterior fiber.

## Product projection and exact lift criterion

Let \(q:\mathbb R^n\to V=\mathbb R^{k+4}\) be positive external data. Use the two setups in the table; for the triple, rotate with the usual signs so the inside labels are first.

| Branch | Inside size \(a\) | Exact intersection \(b=\dim(Y\cap S)\) | Exterior rank \(d=k-b\) | Exterior \(m'=4-a+b\) |
| --- | ---: | ---: | ---: | ---: |
| Five-span | 5 | 2 | \(k-2\) | 1 |
| Common-triple | 3 | 1 | \(k-1\) | 2 |

Here \(S_0=\mathbb R^I,\ S=qS_0,\ J=I^c\), and \(\bar q:\mathbb R^J\to V/S\) is the exterior map with strictly positive maximal minors in the quotient orientation. On either exact stratum the [rank argument](common-ridge.md) and its [triple version](common-triple-ridge.md) give, for every nonnegative lift \(W\), the exterior row space \(U=\operatorname{pr}_J W\) of rank \(d\) in \(\operatorname{Gr}_{\ge0}(d,J)\), on which \(\bar q\) is injective. The inside plane is \(P=W\cap S_0=(q|_{S_0})^{-1}(Y\cap S)\). It is nonnegative: split the rows into a basis of \(P\) followed by lifts of a basis of \(U\). A sorted source maximal minor taking \(b\) inside labels and \(d\) exterior labels is their product minor, independent of the inside components of the lifted \(U\) rows. Fix one nonzero exterior minor to see the signs of all \(P\)-minors. This also explains the common orientation convention.

Consequently \(Y\mapsto(P,\bar Y)\), with \(\bar Y\) its quotient in \(V/S\), maps the exact-intersection stratum onto
\[
 \operatorname{Gr}_{\ge0}(b,a)\ \times\
 \mathcal A_{|J|,d,m'}(\bar q).
\]
To see surjectivity, take any pair \(P,\bar Y\), choose a nonnegative \(U\) with \(\bar q U=\bar Y\), and use the block sum \(W=P\oplus U\). Its maximal minors are products of nonnegative minors or zero; \(qW\cap S=qP\) by exterior injectivity. The rank-zero exterior factor, when it occurs, is the point.

Now fix the entire target plane \(Y\). For **each** nonnegative exterior lift \(U\) of \(\bar Y\), \(q|_{S_0\oplus U}\) is an isomorphism onto \(\pi^{-1}(\bar Y)\), where \(\pi:V\to V/S\). Indeed its kernel is zero by exterior injectivity followed by injectivity on \(S_0\), and it is onto because its image contains \(S\) and projects onto \(\bar Y\). Thus the unique candidate is
\[
          W_U=\big(q|_{S_0\oplus U}\big)^{-1}Y.
\]
To test it, use the block matrix
\[
 C_U=\begin{pmatrix}P&0\\ B_U&U\end{pmatrix}.
\]
Here \(B_U\) is obtained by lifting the image under \(q\) of each exterior basis row, subtracting its chosen exterior lift and inverting the resulting displacement in \(S\). Equivalently for any \(u\in U\), choose \(y\in Y\) with \(\pi y=\bar q u\), and set the corresponding inside row to \((q|_{S_0})^{-1}(y-q u)\) modulo \(P\). The test on \(C_U\) is independent of these choices. Minors using exactly \(b\) inside labels are nonnegative automatically, and those using fewer vanish; only minors using **more** inside labels constrain the exterior fiber. This describes the actual nonnegative fiber bijectively; the projection and inverse are continuous and algebraic in local row charts.

## Corank one and the product obstruction

If \(n=k+5\), the exterior map \(\bar q\) has a one-dimensional kernel, just as \(q\) does. In a fixed target row frame every lift is obtained by adding a rank-one matrix with rows in \(\ker q\). At fixed exterior rank \(d\), the allowed affine translations form a \(d\)-dimensional affine space: the fixed \(b\) source rows in \(P\subset S_0\) are unchanged, and each of the \(d\) remaining rows can move independently in the kernel. All maximal-minor inequalities are affine in these \(d\) variables, by the rank-one determinant expansion. The allowed set is a compact convex polytope (possibly of smaller dimension); compactness follows from compactness of the nonnegative Grassmannian and the continuous inverse identifying the fixed-frame lifts. In this chart the projection to the full exterior fiber is affine, since the exterior kernel is the restriction of the full kernel to \(J\). Thus the real problem is exactly which additional half-spaces trim a lower-\(m\) fiber.

In the rank-four nine-point model, each generic 23 or 34 wall has a singleton nonnegative lift by [interior fusion](interior-pair-fusion.md). At the exhibited wall fixtures the exterior rank-two lift is strictly positive in all of its exterior two-minors. Its exterior \(m'=1\) fiber has a full two-dimensional neighborhood of positive points: choose a section over its fixed rank-two target frame and vary each frame row in the single exterior kernel direction, keeping the strict minors. Hence the additional half-spaces genuinely collapse a full-dimensional exterior fiber to a point. At the [45 fixture](projected-exterior-quotient-wall.md) they leave a full-dimensional set. So even consecutive cyclic walls over the same positive inside base require different normalization arguments. In particular, the available \(m'=2\) positive-geometry theorem for the projected exterior factor of the common-triple branch cannot by itself normalize that entire branch; the mixed-minor cut is the concrete remaining object.

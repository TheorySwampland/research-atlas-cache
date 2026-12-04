# The physical fusion edge is an interval contour

On each of the three fusion edges of the anchored nine-point common-triple chart, the exact physical form is recovered from a one-dimensional source contour. It encloses the lower endpoint and the two negative roots of the exterior determinant pencil. The endpoint on its own is normalized to one but misses part of the actual coefficient.

## Direct source reduction

Write the edge target as (D=w v_i), (w>0), where (v_i) is (e_1,e_6), or (v) in the fusion cone basis. Any positive lift must have (T,D-T) in the same pointed simplicial cone, so (T=uD), (0le ule1). Conversely for sufficiently small (w), every such lift is allowed: all (det(T,D,e_j)) are zero, the two differences obey the pair tests, and the shifted exterior frame remains strict. This is the exact positive edge interval.

The [full small source tetrahedron](common-triple-fiber-simplex.md) with coordinates (y_1,y_2,y_3) becomes the standard barycentric simplex after rescaling (z_1=y_1, z_2=(1+A)y_2, z_3=(1+B)y_3, z_4=1-sum_{i=1}^3z_i), using (A,B) for the two coefficients of the upper inequality. On the (e_1) edge the surviving (u) is (z_1); on the (e_6) edge it is (z_1+z_2+z_3) because (A=B=0) there; on the (v) edge it is (z_1+z_2) because (A=0) there. These assertions follow by taking the edge limit in (x_1=y_1, x_2=y_1+y_2+y_3, x_3=y_1+y_2). The source weight depends only on (T=uD) in that limit.

If (u) is the sum of a nonempty proper subset of the barycentric coordinates, write the coordinates on that subset as (u) times a normalized simplex and those on the complement as ((1-u)) times another. The Jacobian has one fewer (u) and one fewer (1-u) than the denominator, yielding (du/[u(1-u)]) times the two unit relative simplex forms. Taking unit vertex residues of those forms gives the independently normalized edge integrand
[
 omega_i=rac{du}{u(1-u)prod_{j=1}^{4}(1+ell_{ij}wu)}.
]
Indeed the weight from the [source wedge](common-triple-source-volume.md) is the ratio of the four consecutive exterior triple minors at the anchor to those at (T). The pivot determinant is the first such ratio in the denominator. The shifted columns are (e_j-eta_jwu v_i), a rank-one pencil, so each normalized minor is exactly (1+ell_{ij}wu). This source reduction holds for arbitrary strict exterior anchors in the same chart. It **does not** choose the physical contour.

## Exact contour comparison at the rational anchor

At the anchor of the [three edge calculation](common-triple-physical-poles.md), the four slopes, listed without order, are:
[
egin{array}{c|rrrr}
v_i & ell_{i1}&ell_{i2}&ell_{i3}&ell_{i4}\ hline
e_1&56&584&-406&-406\
e_6&164&1946&-1&-826\
v&452/3&518/3&-43/3&-868/3
end{array}
]
In each case the two positive slopes are distinct and give negative poles. The [exact replay](../script/check-common-triple-edge-contour.py) computes the slopes directly from the exterior determinants, and verifies the identity of rational functions
[
 H_i(w)=
 operatorname{Res}_{u=0}omega_i+
 sum_{ell_{ij}>0}operatorname{Res}_{u=-1/(ell_{ij}w)}omega_i,
]
with (H_i) the corresponding physical edge coefficient obtained from the full fan. This is equivalently minus the contour enclosing (u=1) and the exterior poles on the positive side above 1 (a double pole for (e_1)). There is no residue at infinity. The nearby rational-source endpoint alone gives 1, while the actual coefficient is nonconstant. The nonlocal poles of the source form are required even though the true positive interval and its unit endpoint are exact.

This fixes an independently normalized source contour on all three edges at the rational anchor. The next test is whether the same pole selection persists for genuinely varying exterior anchors and how it changes when an exterior pencil slope crosses zero.

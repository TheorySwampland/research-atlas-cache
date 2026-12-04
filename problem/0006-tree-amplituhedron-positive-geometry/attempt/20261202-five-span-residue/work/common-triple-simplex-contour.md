# Physical simplex contours on the fusion chart

At the rational anchor of the [small octant](common-triple-octant.md), the exact physical double ridge coefficient is recovered directly from the source tetrahedron with its four exterior determinant factors. The contour has ten pole triples. Each of the three coordinate faces likewise matches a six-pair residue of a source triangle. These are identities of rational functions on the corresponding target regions, not checks on particular scaling directions.

## Tetrahedron contour

Use (a,b,c) for the target coordinates in the cone basis ((e_1,e_6,v)). Set (A=-eta_1a), (B=seta_2c-eta_1(a+c)), where (s=[156]/[256]). In the [standardized source simplex](common-triple-fiber-simplex.md) let (z=(y_1,(1+A)y_2,(1+B)y_3)). Then the participating source vector is
[
 T=a z_1 e_1+
 bleft(z_1+rac{z_2}{1+A}+rac{z_3}{1+B}ight)e_6+
 cleft(z_1+rac{z_2}{1+A}ight)v.
]
The unit source form, after removing the base density and three target logarithms, is the relative simplex form divided by the four normalized exterior minors, as in the [source wedge](common-triple-source-volume.md). Write the normalized exterior minors as (P_j(T)=1+ell_j(T)), where (ell_j) is linear by rank one. The eight affine factors, numbered from zero, are (z_1,z_2,z_3,1-sum z_i,P_1,P_2,P_3,P_4). For their gradients use the cone containing ((1,1,1)): include a triple of independent normals precisely when that vector is a strictly positive linear combination of them. For each included root multiply the local ordered residue by the sign of its gradient determinant, using the same orientation throughout. The scalar summand is therefore (1/|det|) times the reciprocal of the unincluded factors at the root.

The [exact replay](../script/check-common-triple-tetra-contour.py) verifies that the cone criterion picks the same ten triples across all positive component ratios. The nonzero determinants used in the cone test have a fixed sign because their reduced numerator and denominator separately have common coefficient signs. The triples are
[
 012, 045, 047, 067, 124, 126, 245, 247, 267, 456 .
]
Their sum in (mathbb Q(a,b,c)) equals the physical normalized scalar (H=54067200000000000,abc,F) previously calculated from the original four-dimensional fan in both normal orders. Any singularities of individual terms not in the reduced physical sum are treated by continuous extension of the sum. This matches the full normalized coefficient near fusion at this anchor, including the direction-dependent correction; the residue at the single positive vertex (012) would only give the unit leading term.

## Source triangle on each coordinate face

The actual lift on a coordinate face reduces to a triangle. Put (x_i=T_i/D_i) for the two surviving components and order them as in (x_1le x_3le x_2). For (c=0), the tests give (x_1le x_2) and (x_2+A(x_2-x_1)le1); these are the triple sign and the surviving upper ((1,2)) pair test. For (b=0) they give (x_1le x_3) and (x_3+A(x_3-x_1)le1), using the ((1,6)) upper test. For (a=0) they give (x_3le x_2) and (x_2+B(x_2-x_3)le1), using the ((1,2)) upper test with (A=0). In each case the smaller surviving coordinate is nonnegative by (Tin K_0). For sufficiency extend with the missing ordered coordinate: choose (x_2=x_3) on (b=0), (x_1=x_3) on (a=0), and any (x_3in[x_1,x_2]) on (c=0). These choices satisfy the limiting tetrahedron inequality. Interior points are limits of feasible tetrahedron lifts with small positive missing component, by strictness of the upper inequality there, and boundary points follow by closure. This proves exactness locally for arbitrary strict anchors.

In the triangle let (U=x_{m smaller}), (V=(1+G)(x_{m larger}-x_{m smaller})) with (G=A,A,B) for (c,b,a=0), respectively. Then the three faces are (U,V,1-U-V). It is also the projection of the source tetrahedron merging (z_2,z_3) for (c=0), (z_3,z_4) for (b=0), and (z_1,z_2) for (a=0), where (z_4=1-sum_{i=1}^3 z_i). Splitting the merged coordinate into a normalized interval and taking its unit residue gives the unit triangle form, still weighted by the four factors (P_j(T)).

Use ((1,1)) to select positive cones of pairs from the seven normalized gradients, numbered from zero, with the same orientation convention. The [face replay](../script/check-common-triple-face-contour.py) verifies the six pairs (01,13,15,34,36,56) on all three faces at the rational anchor and proves that the sum is the exact physical (H) restricted to that face. This agrees with the independent interval controls on the edges, since both are compared to the same physical form. General-anchor contour identification and global recursion are still open.

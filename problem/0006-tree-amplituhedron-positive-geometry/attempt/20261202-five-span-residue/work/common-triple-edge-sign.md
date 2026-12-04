# The negative-pole contour does not switch sides

The alternating kernel fixes the side of each pole in the [edge determinant pencil](common-triple-edge-contour.md) for arbitrary strict exterior anchors. For one symbolic exterior-column rescaling family, the resulting contour matches all four ordered physical residues on each of the three edges. This checks a varying family, not just the original point.

## A sign theorem for the source contour

For any nonzero (v) in the strict anchor cone (K_0), shift the exterior columns by (e_imapsto e_i-eta_i wu v). For the consecutive triple (j,j+1,j+2), the coefficient of (wu) in the shifted determinant is exactly
[
 -eta_j L_{j+1,j+2}(v)
 +eta_{j+1} L_{j,j+2}(v)
 -eta_{j+2} L_{j,j+1}(v),
 qquad L_{rs}(v)=det(v,e_r,e_s).
]
All quadratic and cubic terms vanish by rank one. The three (L)'s are nonnegative by the definition of (K_0), and not all zero since the three exterior columns are independent. The alternating kernel has (eta_1<0), so after dividing by the positive unshifted bracket, the four consecutive slopes have signs (+,-,+,-). This holds for any positive external corank-one data in this orientation. For all three edge rays, the candidate contour contains (u=0) and the two poles from the first and third consecutive triple, with multiplicity if they coincide. No slope can cross zero while this chart stays strict. A collision of two same-side poles does not change the contour: take a single small enclosing loop before and after the collision.

## Exact physical comparison in a one-parameter family

Keep the rational setup of the octant, but multiply its sixth exterior anchor column by (1+q). This alters the anchor at fixed external (Z). For each edge take its coordinate to be (w>0), and keep the two other fusion coordinates as independent variables (t,z). Expand the 15 terms of the fan pulled from label 3 in the rational ring (mathbb Q(w,q)[x,y,t,z]). In each order, first take the two outer normal residues (x,y) and then the two fusion residues (t,z). The [exact replay](../script/check-common-triple-edge-varying.py) proves that exactly three terms contribute to the four-fold residue and that their sum (F_i(w,q)) is the same in all four orders in the common scalar orientation. No step uses higher-than-simple normal poles. The determinant sign is fixed in the sector of small positive (q), followed by sufficiently small positive (w) at that (q); the four normal limits precede those two variables. The signs follow from the first nonzero monomials in the corresponding lexicographic order. This is a nonempty open sector of reached data with a strict exterior anchor.

Normalize the edge log coefficient by the fused apex, (H_i(w,q)=wF_i(w,q)/lim_{s	o0}sF_i(s,q)). On the three edges the positive source slopes in the new anchor are respectively
[
 (56,584),qquad (1946(1+q),164(1+q)),qquad (518/3,452/3).
]
The other two slopes remain negative by the sign theorem. The replay takes the lower endpoint residue and the two negative exterior residues in the source pencil, and verifies their sum equals (H_i(w,q)) as an identity of rational functions, not sampled values of (q) or (w). In particular the moving roots on the (e_6) edge occur at the determinant slopes of the moving source, rather than at the frozen rational fixture.

The sign theorem applies to general strict anchors but does not on its own select the physical contour. The exact matching here covers only this symbolic family in the reached sector, not all exterior frames or higher-dimensional faces. Run the replay with edge index 0, 1, and 2.

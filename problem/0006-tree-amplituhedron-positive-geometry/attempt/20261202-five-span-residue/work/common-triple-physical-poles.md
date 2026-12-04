# Physical bracket support and ordered edge residues at triple fusion

The three non-coordinate linear factors in the [anchored-octant residue](common-triple-octant.md) are physical brackets. They are not extra faces of the local positive octant: two vanish on its edges and one only at the apex. On the anchored family, the actual double ridge form has commuting further residues along all three octant edges, with the usual sign from ordering normal differentials.

## Bracket identification for strict exterior data

Keep the rotated common triple at labels 123, and write the six exterior anchor columns locally as (e_1,dots,e_6) (rotated labels 4 through 9). The exterior top row is zero at the ridge. Use the fusion anchor (T=0) with inside columns having top masses (p_i>0) and bottom normalized entries (0,0,BD). Put (L_{ij}(D)=det(D,e_i,e_j)).

A physical bracket with four external indices (I) outside the common triple leaves exactly two exterior indices (i,j) in its complement. In its Cauchy–Binet expansion, the only nonzero source four-minors are ({1,3,i,j}) and ({2,3,i,j}) in rotated notation. Three inside columns have rank at most two, and columns 1 and 2 are proportional. The two minors are (p_1p_3B L_{ij}(D)) and (p_2p_3B L_{ij}(D)), respectively. The corresponding external maximal determinants have the same sign: swapping 1 for 2 does not change the parity of the shuffle past (I). The physical bracket is therefore a positive constant times (L_{ij}(D)) in its positive orientation. This uses arbitrary strictly positive external data of corank one and arbitrary strict exterior anchor data.

The six adjacent-pair brackets not meeting 123, with exterior-pair subscripts local to (e_1,ldots,e_6), are:
[
egin{array}{c|cccccc}
I&4567&5678&6789&4578&5689&4589\ hline
L_{ij}&L_{56}&L_{16}&L_{12}&L_{36}&L_{14}&L_{34}
end{array}
]
For (D=a e_1+b e_6+c v) in the [three-pair cone](common-triple-mixed-test.md), the first three are positive multiples of (a,c,b). In (L_{36}), the (b) coefficient vanishes and the other two are positive. For the (c) coefficient this follows from the strict Plücker ratio inequality ([136]/[236]>[156]/[256]). In (L_{14}), the (a) coefficient vanishes and the other two are positive, since (L_{14}(v)=([156]/[256])[124]>0). In (L_{34}) all three are positive, again by the strict ratio test for (v). Thus the last three brackets vanish on the (b)-axis, the (a)-axis and the apex, respectively, throughout this chart. Their analytic divisors can occur in the rational form even though they do not define additional real facets of the local cone.

At the rational anchor of the octant calculation, the [replay](../script/check-common-triple-physical-poles.py) checks that **all ten** reduced denominator factors of the scalar double ridge coefficient are precisely restrictions of physical brackets up to positive constants. Besides the six in the table, the smooth factors are (1569,1679,1789,1459). The other non-identically-zero brackets are constant there.

## Normalization at the three edges

At fixed (b>0) on the (b)-axis, write the scalar coefficient as a constant times (H/(abc)), as in the octant calculation. The reduced numerator and denominator of (H) each vanish to order one in the transverse variables (a,c). The initial terms share (3a+c); their ratio is independent of the approach direction. This gives the uniform transverse limit at fixed (b), since every monomial of higher transverse order is bounded by (O((a+c)^2)) and (3a+cge a+c). Similarly the (a)-axis has a common (3b+c) factor at the first transverse order, while the (c)-axis has a nonzero denominator without cancellation.

The three edge values of (H), in the same normalization as the octant:
[
egin{aligned}
H_b(b)&=rac{37898393403584b^2+296444045404b+477063675}
 {477063675(164b+1)(1946b+1)},\
H_a(a)&=rac{14824690496a^2+305286016a+735075}
 {735075(56a+1)(584a+1)},\
H_c(c)&=rac{4644513921656c^2+73530733926c+412377075}
 {45819675(452c+3)(518c+3)}.
end{aligned}
]
Explicitly restricting the rational (H) to the two coordinate faces in either order gives the same respective value. These are the normalized coefficients of the further ordered residues; the smooth common target density and the order sign are as before. All three functions tend to one at the apex. In particular the edge bracket degeneracies do not add another pole to the ordered real-edge residues on this family. This is a compatibility check of the exact physical form, not yet an independent recursive identification of the full edge geometries for varying anchors.

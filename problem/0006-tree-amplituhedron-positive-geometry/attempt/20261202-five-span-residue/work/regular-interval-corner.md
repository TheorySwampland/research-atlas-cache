# Realization and normalization of the seven regular interval corners

Each of the seven finite-root boundary types in the [regular gap test](interval-fiber-gap-test.md) occurs with exactly two active endpoint factors and a transverse target bracket. A single calculation on the rank-three inside source stratum normalizes all seven. This includes the middle-inside case, where the opening factor itself is zero.

## Source residue on the rank-three stratum

Use the [independently normalized source ridge form](five-span-source-form.md) before projection. In the rank-two fiber chart use \(A=D_1\) and \(u=t_1\), with \(B=D_2=aA+Hs\). Near a strictly positive rank-three inside lift, \(A,B\) are independent source boundary normals and the common source face is \(A=H=0\). In the ordered residues, changing \(B\) to \(H\) on \(A=0\) leaves the factor \(1/s\) in the tangential form. The fiber chart Jacobian supplies \(1/|A_2|\), and the other five factors survive unchanged. Thus, with the same common tangential volume and orientation, the normalized source form on that rank-three stratum is the effective relative form
\[
 \frac{du}{|A_2|s\,Q\,D_3D_4D_8D_9}.
\]
This is an equality of rational forms on the rank-three inside source component, so it continues to its endpoint faces. The stratum is taken with its inside rank still three; the subset of full-source normals \(A,B,234\) need not be independent at its boundary. In particular a vanishing \(s\) is an intrinsic boundary factor on this stratum, not a justification for changing full-source normal coordinates there.

## One normalization for an isolated collision

Call the two vanishing affine factors \(L(u),R(u)\), with slopes \(b_L>0>b_R\). All four passive factors are strict. The exact all-minor test on this stratum reduces locally to \(L,R\ge0\). Their differentials are independent at the fixtures: one can vary the inside ordinate and an exterior ratio separately for a mixed pair, or two independent exterior ratio differences for an exterior pair. The signed physical normal is \(P=\mu L+\nu R\) with positive \(\mu,\nu\) constant along the fiber, by the cofactor calculation. This gives the reached side \(P\ge0\), with \(R=0\) supplying a local section. At \(P=0\) the two tests force the single affine lift \(L=R=0\), so the map on this boundary has degree one.

In coordinates \((R,P,z)\) with tangential \(z\), the \(1/\mu\) from the normal volume cancels the \(\mu\) from \(1/L\) on \(R=0\). Thus the residue pushed from the source corner \(L=R=0\) equals the contribution of the right-root contour term to the \(P\) residue; no other term has a pole at this isolated gap. In the order \(dP\wedge du\), the source normal wedge obeys \(dL\wedge dR=(b_R/\mu)dP\wedge du\) modulo tangential terms. Its negative sign is the clockwise right-closure sign, so the positive stripped coefficient has the source-normal order \(L,R\). This comparison keeps the common oriented tangential form throughout.

At \(234/78\), \(R=s\) and \(L=Q\). Hence it is the \((1,2)\) term, not an exterior-root term, that gives the second residue. The argument on the rank-three source avoids a singular choice of full-source normals at this collision.

## Exact fixture family

Start from the [original interval source](exterior-physical-interval-wall.md). For a mixed pair consisting of \(m-1,m,m+1\) and \(j,j+1\), change the third entry of \(c_m\) to \(m^2+1-\delta\) and set \(c_j=E+(j-5-\delta)V\). All other columns stay fixed. At \(\delta=0\) precisely the chosen consecutive triple and pair vanish among the six factors. Their inside quotient order, exterior heights, and augmented inside pivots stay strict or nonvanishing as required. For exterior triple \(678\) use the [prior fixture](exterior-678-pinch.md); for \(789\) set \(c_7=E+(3-2\delta)V\), \(c_8=E+(3-\delta)V\), keeping \(c_6,c_9\) fixed.

The [exact replay](../script/check-regular-interval-corners.py) checks all 126 source minors at each limiting fixture, strictness of the inside quotient pairs and passive factors, nonzero pivots, sign of both active slopes, and the target bracket and gap derivatives. In the fixed reduced gauge the resulting coefficients are:

| Active source tests | Physical representative | \(P'(0)\) | Gap derivative | \(P\) times contour |
|---|---:|---:|---:|---:|
| 123, 67 | 4589 | 2337 | \(779/62160\) | \(1/26640\) |
| 123, 89 | 4567 | 1845 | \(41/1110\) | \(1/13320\) |
| 234, 78 | 1569 | 2664 | \(37/2520\) | \(1/27540\) |
| 345, 67 | 1289 | 1722 | \(41/2800\) | \(1/61200\) |
| 345, 89 | 1267 | 1230 | \(41/1050\) | \(1/30600\) |
| 67, 78 | 9123 | 360 | \(5/294\) | \(1/199920\) |
| 78, 89 | 3456 | 2295 | \(1/24\) | \(1/7200\) |

These are positive signed augmented representatives, not bare bracket values in an arbitrary external normalization. The first mixed family uses a different fixture from the [earlier \(1/13920\) calculation](exterior-mixed-pinch.md). For the middle row \(234/78\) the active slopes are \(84,-2\), the \(A\) chart Jacobian is 1080, and the passive product is \(3\cdot6\cdot51\cdot30\), so the above coefficient also follows directly from the isolated-pinch rule.

The coverage here is of the seven *isolated regular types*, not the boundary of the entire 6789 wall. In particular the proof does not cross a vanishing slope or pivot, nonstrict inside quotient order, vanishing exterior height, or a multiple collision.

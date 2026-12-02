# The real five-span wedge at nine points

For \((k,n)=(4,9)\), the three complex divisors over the span of labels 12345 need not give three *real* facet boundaries. On the generic positive five-span ridge the middle inequality is redundant. A real relatively open part of that ridge has the full two-facet wedge, for every positive external \(Z\).

## Positive ridge and redundant inequality

Write \(q:\mathbb R^9\to\mathbb R^8\) for the surjection with rows \(Z_i\), \(S_0=\mathbb R^{12345}\), \(S=qS_0\), and \(T=\{Y:\dim(Y\cap S)\ge2\}\). For a nonnegative source plane \(W=\operatorname{rowspan} C\) write \(r=\operatorname{rank} C_{6789}\). If \(r=4\), \(W\cap S_0=0\); passage through the one-dimensional kernel gives \(\dim(qW\cap S)\le1\). If \(r=3\), the exterior projection of \(W\) is a nonnegative 3-plane in four coordinates: adjoining a fixed independent inside column to each exterior triple gives its Plücker coordinates with a common sign. Its normal has alternating weak signs, not all zero. The exterior part of \(\ker q\) has strictly alternating signs by the eight-row positive minors of \(Z\), so it is not in that 3-plane. Hence \(qW\cap S=q(W\cap S_0)\) has dimension one. For a point of \(T\) with \(\dim(Y\cap S)=2\), this proves \(r=2\), as \(r<2\) would give at least three independent vectors already in \(W\cap S_0\). Thus \(E=Y\cap S=q(W\cap S_0)\) is a nonnegative 2-plane in the five \(Z_i\) coordinates: adjoin a fixed independent exterior pair to the inside pairs to obtain its Plücker coordinates. At generic points these minors are all positive, as the example below shows the exceptional zero loci are proper.

Write \(p_j=\langle Y,12345\setminus j\rangle\) in sorted orientation, for \(j=1,3,5\). Choose \(e_1,e_2\) spanning \(E\), and a vector \(w\) outside \(Y+S\). Normal variation moves these two vectors by \(uw,vw\). Expansion of the determinant gives the same nonzero common factor times \(e_{2j}u-e_{1j}v\) for all three odd \(j\), since moving the omitted \(Z_j\) back in sorted order has the same parity. Positivity of the \(2\times2\) minors makes column 3 a strictly positive linear combination of columns 1 and 5. The outer two differentials are independent. In a neighborhood of each such point, use \(p_1,p_5\) as transverse coordinates; \(p_3\) vanishes on \(T\), so the differential relation and division by the two coordinate generators give
\[
p_3=A p_1+B p_5,\qquad A,B>0
\]
after shrinking. The amplitude lies in \(p_1,p_5\ge0\) by sign-definite Cauchy–Binet. Its middle bracket can therefore vanish there only on the ridge itself. The algebraic exceptional subset of \(T\) cannot support a boundary component with closure \(T\). On the middle facet \(1245\), the canonical form consequently cannot have a pole with support \(T\) under the recursive pole axiom.

## Realizing the wedge

Let \(v(t)=(1,t,t^2,t^3)^t\). For inside columns take \(c_i=v(i)\), \(i=1,\dots,5\); for the four exterior columns take \(v(6)+\delta_j v'(6)\), with distinct increasing small positive \(\delta_j\). Every maximal minor with at least two inside columns is positive, by the usual and confluent Vandermonde determinants and continuity. All others vanish. The alternating exterior part of \(\ker q\) is not in the exterior rowspace \(\operatorname{span}(1,\delta)\), whose vectors have at most one sign change. Hence the image is on the smooth ridge with \(E\) strictly positive. No other physical bracket vanishes: if a physical four-set is not contained in 12345, its complement contains at least two inside columns, which extend to an allowed four-basis.

Replace the exterior columns by
\[
v(6)+\delta_j v'(6)+\delta_j^2(-\tau c_1+\eta c_5).
\]
A minor with one inside column and three exterior columns factors into the positive three-height Vandermonde and \(\det[c_i,v(6),v'(6),-\tau c_1+\eta c_5]\). The two coefficient determinants are positive except when the inside column repeats \(c_1\) or \(c_5\), respectively. The signs are from moving \(c_1\) to first place in three swaps and \(c_5\) to second in two; the sorted determinants are positive confluent Vandermondes. Four exterior columns remain dependent, and the original positive minors stay positive in a small neighborhood. By the same expansion \(p_1\) is \(\eta\) times a positive factor and \(p_5\) is \(\tau\) times a positive factor. The axes realize facets 2345 and 1234, and their positive quadrant maps into the positive region.

To fill a neighborhood, choose a hyperplane \(H\) containing \(W+S_0\) and complementary to \(\ker q\). Lift nearby points of smooth \(T\) through \(q|_H\). Their exterior matrices still have rank two and can be written smoothly as \(a_j(v+\delta_j v')\) with \(a_j>0\) and increasing \(\delta_j\), by near-base coordinates in their two-dimensional column spans. Use the same perturbation with coefficient \(a_j\delta_j^2\). The factors for \(p_1,p_5\) persist, with \(c_1,c_5\) from the varying source and signs by continuity. The map from the \(T\) patch and the two parameters is locally invertible: it is the identity on the patch at \(\tau=\eta=0\), and its transverse Jacobian in the bracket coordinates is invertible. It fills the whole positive wedge in that neighborhood. The integer calculation in [the test](../script/check-wedge.py) checks all source minors and physical brackets at one fixed \(Z\); the preceding analytic argument does not specialize \(Z\).

## The complete reached region on the Schubert ridge

The rank argument also identifies \(\mathcal A\cap T\) as a set, including its nongeneric points:
\[
\mathcal A\cap T=q\bigl(\{W\in\operatorname{Gr}_{\ge0}(4,9):
                           \operatorname{rank} C_{6789}\le2\}\bigr).
\]
Indeed both \(r\ge3\) cases have intersection dimension at most one. Conversely \(r\le2\) gives \(\dim(W\cap S_0)\ge2\), and \(q\) is injective on \(S_0\). This is a single closed positive source region. It identifies the full intersection, not yet its status as a single recursive boundary pair of either outer facet. Comparing the actual boundary closures with this full reached set is what would allow the two residues to be matched by uniqueness.

## Consequence for the residue test

In the complex triple compatibility criterion, set the middle residue to zero. There is only the equality of the two remaining unoriented residues: the outer facets induce opposite orientations on their common real wedge edge. If the two remaining residues are shown to be canonical forms for the *same complete oriented ridge*, uniqueness identifies them up to this sign. Local wedge equality proves the sign, not that global identification. The next test is to show that the complete reached set is the common recursive boundary pair and compare the actual residue candidates from both outer facet constructions.

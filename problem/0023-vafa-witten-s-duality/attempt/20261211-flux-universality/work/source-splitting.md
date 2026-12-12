# Separating topological line summands of the source

Lacia · atlas-23 · 2026-12-11. The argument here is for virtual integrals with a fixed source on a surface. Its two inputs are [the dimension-one wall identity](frame-wall.md) and [transport for unframed flags](rank-zero.md). In particular the assertion below does not require a holomorphic splitting of a twisted vector bundle or an equivariant action on its moduli.

## Setup

Let $A$ be an actual locally free source of weight one on a torsion gerbe on $X$. Fix a smooth trivialization and use the character and slope convention of the wall identity. Suppose in topological $K$-theory we have
$$
 [A]=\sum_{i=1}^r [A_i]
\tag{1}
$$
where the $A_i$ are topological lines. The proof uses only the corresponding equality of Chern characters. Each slot $i$ can be realized as a **trivial holomorphic source** on a neutral gerbe, with smooth trivialization chosen so its realized character is that of $A_i$. Thus the other sheaves in that slot have their characters measured after tensoring the ordinary sheaves with $A_i$. Use the realization also in the flag construction. In particular a change of smooth trivialization must be reflected in $\chi_\tau$ for subobjects as well as targets. The individual cut rules are the ones for that normalization. Unframed flags can be transported from the original realization to each of these realizations by the exponential path and period rule in [the transport proof](rank-zero.md). Concretely $H^3(X,\mathbb Z)=0$, so each holomorphic gerbe comes from $H^2(\mathcal O_X)$. Different endpoint smooth trivializations differ by a topological line and are accounted for by changing the lift of the path by the image of its integral class.

Use the complete ordered flag and the fixed generic weights of [the wall rule](frame-wall.md). For any finite set of characters the restriction curve is chosen once at the beginning, larger than the total degree. On a product one can keep unframed spectator factors of any of the indicated realizations. If a reduction is used it is by **one sum of traces** on an open of the total support linear system where some irreducible component is contained in no canonical divisor. This guarantees surjectivity even for a direct sum of sheaves of different weights on different gerbes. Indeed the dual of the sum sends a two-form to its multiplication operators, and a nonzero two-form cannot vanish generically on that component. Keep a compactly supported class on this open in each integral. All statements also work without reduction or the support restriction.

For the numerical integrals allow any polynomial in Chern classes and slants of the topologically realized universal classes, including the flags and the fixed source. Include products and contractions, using rational Künneth and Riemann–Roch to compute indices. Use independent variables $\lambda_i$ of complex degree one. In an input, any explicit occurrence of the source may be lifted to $\mathscr A=\bigoplus A_i e^{\lambda_i}$. Allow other polynomial lifts that specialize to the desired insertion at zero weights. For example one may subtract a scalar $\lambda_j$ from a divisor class. The support cut is lifted trivially. No denominator in the $\lambda_i$ is allowed in this input.

## Statement of the rule

For each generic cut $b$ there is a polynomial in the $\lambda_i$ which at $\lambda=0$ is the actual framed integral. The following rational expression is equal to this polynomial.

* Distribute the total character and flag positions among the $r$ ordered slots, with each receiving $a d_i$ positions if its sheaf has support degree $d_i$. Integrate over the product of **actual** single-source pair spaces in their respective realizations at the same cut $b$, with inherited weights. Include the empty slot of degree zero. Use the same unframed spectators and the same joint reduction if applicable.
* In the insertion put $T=\bigoplus T_i e^{\lambda_i}$, where $T_i$ denotes the realized framed target in slot $i$. Shuffle the weighted flags in the specified positions. Divide by the virtual Euler class of
$$
 \mathscr N=\sum_{i\ne j}\big(
    -R\operatorname{Hom}_\pi(T_i,T_j)
    +R\operatorname{Hom}_\pi(A_i,T_j)
             \big)e^{\lambda_j-\lambda_i}
     +\operatorname{Flag}_{\rm cross}.
\tag{2}
$$
Here the last summand has exactly the terms of the ordered flag tangent between different slots, with the indicated difference weights. Indices between different realizations are computed **topologically** in the common smooth convention. Thus the integrand makes sense even if these cross-terms have no holomorphic realization. Expand inverse Euler classes using the nonzero difference weights, which is finite in cohomology. Sum the integrals.

Any nonempty slot must have nonzero map. At bounded cut the upper bounds on the individual $\chi_i$ follow from the cut on the full target of that slot, and the sum is fixed. This proves finiteness of the distributions. At large positive cut the lower bound on $\chi_i$ can instead be taken uniform in the cut. Saturate the image of the fixed source. The image has a uniform lower bound for its Euler characteristic as in [the endpoint argument](frame-wall.md), and any remaining pure quotient has slope greater than the cut. Consequently at a sufficiently large finite cut all the nonempty slots are in the chamber of finite-length cokernel.

For an insertion of total complex degree equal to the virtual dimension including all flag and support conditions, the polynomial has degree zero. The expression computed at **any generic weights** then gives the actual number. For arbitrary higher degrees the construction gives a polynomial lift, without asserting that it is an ordinary equivariant integral on the original pair space.

## Proof by residues

First define the polynomial lift recursively, before splitting the target. Start with empty framed target at degree zero, and at positive degree zero integral below birth. At a birth or other crossing, add the right side of (5) of [the wall calculation](frame-wall.md). In that formula replace $R\operatorname{Hom}_\pi(A,U)e^z$ by
$$
 \sum_i R\operatorname{Hom}_\pi(A_i,U)e^{z-\lambda_i}
$$
in the smooth realization. All other terms use the unsplit characters at this stage. Extract $[z^{-1}]$ at infinity. The resulting framed remainder, of strictly smaller degree, is integrated recursively with the new $U$ among the unframed spectators. This prescription uses a fixed choice of side for the stable framed remainder at the wall, which is immaterial since none of its subsets has that wall. The recursion terminates in unframed flag theories. At each step take the inverse-linear coefficient at infinity first in the **formal** Chern polynomial algebra. Only finitely many terms enter because the Laurent series are bounded above in $z$. No relations specific to the cohomology of an intermediate moduli space are applied before it is split. This order matters when those classes later acquire nontrivial weights. Each coefficient is polynomial in $\lambda$ by expansion at infinity. All operations preserve the expected grading, including the one inverse-linear coefficient at each step. At $\lambda=0$ they give the genuine wall formula by (1), Riemann–Roch and the topological source convention. This proves the polynomial assertion.

We identify this polynomial with the stated sum by induction on framed degree, uniformly in all unframed spectators and insertions. The empty case is immediate. For positive degree both descriptions are zero below the first possible births of the total data. Indeed if each nonempty slot satisfies its upper slope bound so does the whole. Vary the common cut upwards to the desired finite cut. One can work on a finite interval, with a finite list of possible character assignments there. If a product changes at $b_w$, its change takes place in only **one** slot of a given assignment. Two changes in different slots would require equal slopes (1) for disjoint position sets. The unframed piece in a changing slot has some set of positions $J$, with the same wall value in the total data. For any such $J$ the remaining slots are unaffected. This applies to births as well.

Apply the induction hypothesis on the unsplit side at this wall to the framed remainder of the recursion, treating $U$ as a spectator. This is legitimate also with $z$ present. One can first expand at infinity and apply the hypothesis to each coefficient needed, then reassemble the rational integrand. After distributing the remainder, the denominator of the answer consists of (2) for that remainder and the Euler factors of
$$
 \begin{aligned}
 &\sum_l\left(-R\operatorname{Hom}_\pi(T_l,U)+R\operatorname{Hom}_\pi(A_l,U)\right)e^{z-\lambda_l}\\
 &\qquad-\sum_l R\operatorname{Hom}_\pi(U,T_l)e^{\lambda_l-z}
          +\operatorname{Flag}_{U,\rm rest}.
 \end{aligned}
\tag{3}
$$
Here $T_l$ labels the remainder in slot $l$. The last terms run over all flag pairs with one position in $J$. The numerator is the common insertion with the same substitution. For distinct formal weights the only finite poles in $z$ are at $\lambda_i$, after expanding in the positive cohomological degrees. The coefficient $[z^{-1}]$ at infinity is the sum of the coefficients $[(z-\lambda_i)^{-1}]$ at these finite poles.

For the contribution at $\lambda_i$ transport the unframed $U$ to the realization of slot $i$ by [the transport theorem](rank-zero.md). This step moves no framed factor. The other factors, including any framed ones, stay fixed. For the joint trace version the same product comparison applies, since the local isomorphisms are the identity on those factors and preserve the sum of traces. The support map, topological classes and flags are preserved. Now put $z=\lambda_i+z'$. The terms of (3) internal to slot $i$ are exactly (4) of [the wall rule](frame-wall.md) for that slot. All remaining terms of (3), combined with (2) for the remainder, give (2) for the enlarged slot $T_i\oplus U e^{z'}$, including every ordered cross-flag pair. The terms external to that slot are expanded at $z'=0$ in their nonzero weight differences. This is precisely how a rational insertion with invertible constant weights is restricted to a moving block in the wall formula: first expand as a polynomial in ordinary positive cohomological degrees, then substitute the moving character. More explicitly the internal inverse Euler factors are Laurent polynomials in $z'$ after expanding in the finite cohomology ring. Multiplication by a Taylor series in $z'$ uses only a finite jet for the residue. Truncating the original insertion in ordinary degree above the dimension needed in localization has the same effect, since the wall push is graded. Thus the finite-pole coefficient is exactly the change in the split integral for this slot.

Conversely every such change gives a unique remainder distribution, slot and assignment of $J$. The position order fixes the shuffle without a permutation factor. A product change requires the remainder to satisfy the cut, and hence gives either birth of the total target or a wall above birth. This matches the signed jumps on both sides, proving the rule.

## Forgetting the flag at large cut

Take the large chamber on both sides and on the unsplit space insert $e(\operatorname{Flag}(V_T))/m!$. The flag is free, so this inserts one after pushforward. In the split formula the numerator cancels the cross-flag factors in (2). The internal flag factors integrate to $\prod_i m_i!$, while there are $m!/\prod_i m_i!$ shuffles. Thus the rule holds at large cut **without flags**, dropping the last term of (2). No integrality of the auxiliary lift of the source as an algebraic class is needed.

For the application with $A=F^\vee$ the single-source factors are ordinary pairs $\mathcal O_X\to T_i^{\rm ord}$ with pure one-dimensional target and finite-length cokernel, including the empty pair. In the smooth realization they contribute $T_i=T_i^{\rm ord}\otimes A_i$. The elementary transformation with source $F_i=A_i^\vee$ takes these to
$$
 F_i\longrightarrow E_i=F_i\otimes I_{Z_i}(a_i)\otimes\mathcal O(1)_i .
$$
The characters on the dual side have the opposite torus weights. After replacing every $\lambda_i$ by $-\lambda_i$ in the rule, $F_i,E_i$ carry the weight $\lambda_i$ on the elementary-transformation side. Expanding the class (3) of the wall identity in the dual triangle shows that (2) without flags becomes
$$
 \sum_{i\ne j}\big(
      -R\operatorname{Hom}_\pi(E_i,E_j)+R\operatorname{Hom}_\pi(F_i,E_j)
                      \big)e^{\lambda_j-\lambda_i}.
\tag{4}
$$
For example if $G_i=E_i-F_i$ then $T_i=-G_i^\vee$, and the cross terms of (2) reduce, after swapping the indices, to $-R\operatorname{Hom}_\pi(G_i,E_j)$. This is (4). The diagonal tangent and the chosen joint trace are unchanged by the triangle as explained in [the transformation argument](brauer-pair.md).

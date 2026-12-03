# The residue at the 6789 interval wall needs roots outside the interval

Use the [interval fixture](exterior-physical-interval-wall.md) and the [vertex-6 six-term expression](five-span-source-form.md). Along \(c_1\mapsto c_1-h(0,0,0,1)^{\mathsf T}\), with \(h>0\) small, the exact wall normal is \(H=660h\) in the integer-kernel gauge. On this transverse slice the reduced expression has a nonzero simple pole. Exactly three terms contribute to its residue. Only one has its limiting root in the actual positive interval, so retaining only positive lifting roots fails at this wall too.

## Exact endpoint and root calculation

In the lift frame \((e,v)\) of the old fixture, write the displacement parameter as \(t=(t_1,t_2)\). The wall line at \(h=0\) is \(t_2=-t_1/3\), by either of the opposed gradients. The exact all-minor cut gives
\[
               -\frac{2}{683}\le t_1\le\frac1{456}.
\]
At the left endpoint the new active bases are \(123j\) for \(j=6,7,8,9\); at the right endpoint they are \(234j\) for those same labels. This uses all source minors, not just the six arrangement lines.

For each contributing pair \((i,j)\) solve \(D_i=D_j=0\) at \(h\ne0\), use the sign of its affine gradient determinant on the \(h>0\) side, and take the leading term. In the common stripped gauge of the previous six-term calculation (remove its overall orientation factor), the results are:
\[
\begin{array}{c|c|c}
(i,j)&\lim_{h\downarrow0} t_1 & [h^{-1}]\text{ term}\\\hline
(1,2)&1/456& 54872/1482030727051875\\
(1,4)&1/84& -7/1627971510000\\
(2,8)&1/29& 707281/6376864247994240000
\end{array}
\]
The three other terms are regular. For \((1,2)\) the gradient determinant is \(-1805760h\), but both root coordinates extend to \(h=0\) by cancellation in Cramer's rule. For \((1,4)\) and \((2,8)\) the gradient determinant is a unit and the pole is in the passive \(D_2\) or \(D_1\) respectively. \(Q=1+(2\kappa_7-\kappa_8)t_1+(\kappa_8-\kappa_7)t_2\) is the \(78\) exterior pair coefficient in this lift frame; it is included in every summand. The [exact replay](../script/check-interval-residue.py) checks each coefficient and their sum without approximate extrapolation:
\[
             [H^{-1}]\text{ reduced sum}
                =\frac{931852691201}{42998533545423456000}.
\]

The pole orders are stable on a neighborhood of this wall point. On the reached smooth \(H=0\) patch the affine \(D_1,D_2\) both vanish on a nontrivial interval, hence their zero lines coincide in the whole affine fiber. The determinant and both Cramer numerators for \((1,2)\) therefore vanish along \(H=0\); their ratios extend because the first transverse derivative of the determinant is nonzero at the fixture. For the other two polar terms the passive denominator also vanishes identically on \(H=0\), by this same coincidence of lines, and its first transverse derivative on the slice is nonzero. All remaining denominators tested on the slice are units in a neighborhood. Thus the simple pole is a property of the rational form, not just an upper bound on its order on one slice. The nonzero coefficient gives a genuine local residue candidate.

The positive-interval geometry determines neither this signed sum term-by-term nor its recursively normalized value. Two of its three summands come from outside the right endpoint of the actual interval, and dropping them changes the residue. A comparison with a separately normalized target form, or an exact global contour argument accounting for those roots, is still needed.
